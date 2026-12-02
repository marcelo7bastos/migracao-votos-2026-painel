"""Etapa 09 — processamento por UF: monta as margens alinhadas, roda o IPF (I1 e I3) e grava as células.

Requer na conexão: tabela `grupos(gid, genero, idade, escolaridade, estado_civil)` e tabela `zg(turno, uf, mun, zona, gid, n, c)`.
"""
import time

import numpy as np

import ipf09 as m


def processar_uf(con, uf, cad, secoes, rel_zona, tol, max_iter, destino):
    con.execute(f"""create or replace temp table cel as
        select c.mun, c.zona, c.secao, g.gid, c.n::double n,
            (dense_rank() over (order by c.mun, c.zona, c.secao) - 1)::bigint s,
            (dense_rank() over (order by c.mun, c.zona) - 1)::bigint z,
            (dense_rank() over (order by c.mun, c.zona, g.gid) - 1)::bigint gz
        from '{cad}' c join grupos g using (genero, idade, escolaridade, estado_civil) where c.n > 0""")
    a = con.execute("select mun, zona, secao, gid, n, s, z, gz from cel order by s, gid").fetchnumpy()
    if len(a["n"]) == 0:
        return [], 0
    N, s_idx, g_idx, gi = a["n"], a["s"].astype(np.int64), a["gz"].astype(np.int64), a["gid"].astype(np.int64)
    S, G = int(s_idx.max()) + 1, int(g_idx.max()) + 1
    z_s = con.execute("select any_value(z) from cel group by s order by s").fetchnumpy()
    z_s = list(z_s.values())[0].astype(np.int64)
    gzt = con.execute("select gz, any_value(z) z, any_value(gid) gid, any_value(mun) mun, any_value(zona) zona from cel group by gz order by gz").fetchnumpy()
    z_g = gzt["z"].astype(np.int64)
    Z = int(z_s.max()) + 1
    Ns = np.bincount(s_idx, N, S)
    Ng_cad = np.bincount(g_idx, N, G)
    saida = {"mun": a["mun"], "zona": a["zona"], "secao": a["secao"], "gid": gi, "n": N}
    diag, zres = [], []
    zmap = con.execute("select any_value(mun) mun, any_value(zona) zona from cel group by z order by z").fetchnumpy()
    for t in (1, 2):
        Cs0 = list(con.execute(f"""select coalesce(o.comp_origem, 0)::double from (select s, any_value(mun) mun, any_value(zona) zona, any_value(secao) secao
            from cel group by s) c left join '{secoes}' o on o.uf = '{uf}' and o.turno = {t} and o.mun = c.mun and o.zona = c.zona and o.secao = c.secao
            order by c.s""").fetchnumpy().values())[0]
        zgm = con.execute(f"""select coalesce(z.n, 0)::double n, coalesce(z.c, 0)::double c from (select gz, any_value(mun) mun, any_value(zona) zona,
            any_value(gid) gid from cel group by gz) k left join zg z on z.uf = '{uf}' and z.turno = {t} and z.mun = k.mun and z.zona = k.zona and z.gid = k.gid
            order by k.gz""").fetchnumpy()
        Ng_zg, Cg = zgm["n"], zgm["c"]
        sem_cad = con.execute(f"""select count(*), coalesce(sum(z.n), 0) from zg z where z.uf = '{uf}' and z.turno = {t} and z.n > 0 and not exists
            (select 1 from cel k where k.mun = z.mun and k.zona = z.zona and k.gid = z.gid)""").fetchall()[0]
        alvo_z = np.bincount(z_g, Cg, Z)
        Cs, nz_h, tot_h = m.harmonizar_secoes(np.minimum(Cs0, Ns), Ns, z_s, alvo_z)
        t0 = time.time()
        c1, d1 = m.ipf(N, s_idx, g_idx, Cs, Cg, tol=tol, max_iter=max_iter)
        aa, bb = rel_zona[t]
        Rs = np.divide(Cs, Ns, out=np.full(S, 0.5), where=Ns > 0)
        p3 = m.sigmoide(aa[gi] + bb[gi] * m.logit(Rs[s_idx]))
        c3, d3 = m.ipf(N, s_idx, g_idx, Cs, Cg, p0=p3, tol=tol, max_iter=max_iter)
        errz = np.zeros(Z)
        np.maximum.at(errz, z_s, np.abs(np.bincount(s_idx, c1, S) - Cs))
        np.maximum.at(errz, z_g, np.abs(np.bincount(g_idx, c1, G) - Cg))
        errz3 = np.zeros(Z)
        np.maximum.at(errz3, z_s, np.abs(np.bincount(s_idx, c3, S) - Cs))
        np.maximum.at(errz3, z_g, np.abs(np.bincount(g_idx, c3, G) - Cg))
        saida[f"c{t}_prop"], saida[f"c{t}_est"] = c1, c3
        zres.append((np.full(Z, t), errz.copy(), errz3.copy()))
        diag.append(dict(uf=uf, turno=t, celulas=len(N), secoes=S, zonas=Z,
                         dif_aptos_cad_zg=float(np.abs(Ng_cad - Ng_zg).sum()), grupos_zg_sem_cadastro=int(sem_cad[0]),
                         aptos_zg_sem_cadastro=float(sem_cad[1]), secoes_acima_cadastro=int((Cs0 > Ns + 1e-9).sum()),
                         zonas_harmonizadas=nz_h, eleitores_harmonizados=tot_h, it1=d1["iteracoes"], it3=d3["iteracoes"],
                         zonas_nao_conv_i1=int((errz >= tol).sum()), zonas_nao_conv_i3=int((errz3 >= tol).sum()),
                         erro_max_i1=float(errz.max()), erro_max_i3=float(errz3.max()),
                         cap=int(((c1 < -1e-9) | (c1 > N + 1e-9) | (c3 < -1e-9) | (c3 > N + 1e-9)).sum()),
                         dif_i1_i3=float(np.abs(c1 - c3).sum()), comparecimento=float(Cg.sum()), segundos=time.time() - t0))
    saida["uf"] = np.full(len(N), uf)
    con.register("_saida", saida)
    con.execute(f"copy (select uf, mun, zona, secao, gid, n, c1_prop, c2_prop, c1_est, c2_est from _saida) to '{destino}' (format parquet)")
    con.unregister("_saida")
    residuos = {"uf": np.full(2 * Z, uf), "mun": np.r_[zmap["mun"], zmap["mun"]], "zona": np.r_[zmap["zona"], zmap["zona"]],
                "turno": np.r_[zres[0][0], zres[1][0]], "erro_max_i1": np.r_[zres[0][1], zres[1][1]], "erro_max_i3": np.r_[zres[0][2], zres[1][2]]}
    return diag, len(N), residuos
