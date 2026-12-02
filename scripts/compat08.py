"""Etapa 08 — funções de compatibilização entre origem cadastral e destino eleitoral.

Usadas pelo notebook `08_compatibilizacao.ipynb` e pelos testes sintéticos
(`scripts/testes_08_sinteticos.py`), para que os dois executem exatamente o mesmo código.

Todas as funções recebem uma conexão DuckDB que já contém as tabelas:

- `tte_z`  (turno, uo, mo, zo, ud, md, zd, tipo, <grupos>, aptos, comp, abst): transferidos por par de zonas e grupo;
- `tte_s`  (turno, tipo, uo, mo, zo, so, ud, md, zd, sd, n): transferidos por par de seções;
- `zg`     (turno, uf, mun, zona, <grupos>, qt_aptos, qt_comparecimento, qt_abstencao, ...): comparecimento por zona e grupo (origem);
- `cad_s`  (uf, mun, zona, secao, aptos): cadastro por seção (origem);
- `ofi`    (uf, mun, zona, secao, aptos1, abstencao1, aptos2, abstencao2): resultado oficial por seção (destino).

`em` é a lista SQL das UFs do recorte, por exemplo `'AC', 'RR'`.
"""

G4 = "genero, idade, escolaridade, estado_civil"


def converter_destino(con, em, g=G4):
    """Zona × grupo no critério do destino (conta exata): destino = origem − saídas + entradas.

    Aplica a identidade separadamente a aptos, comparecimento e abstenção.
    """
    con.execute(f"""create or replace table zona_destino as
        with o as (select turno, uf, mun, zona, {g}, sum(qt_aptos) aptos, sum(qt_comparecimento) comp, sum(qt_abstencao) abst
                   from zg group by all),
        s as (select turno, uo uf, mo mun, zo zona, {g}, sum(aptos) aptos, sum(comp) comp, sum(abst) abst
              from tte_z where uo in ({em}) group by all),
        e as (select turno, ud uf, md mun, zd zona, {g}, sum(aptos) aptos, sum(comp) comp, sum(abst) abst
              from tte_z where ud in ({em}) group by all)
        select turno, uf, mun, zona, {g},
            coalesce(o.aptos, 0)::bigint aptos_origem, coalesce(s.aptos, 0)::bigint aptos_saiu, coalesce(e.aptos, 0)::bigint aptos_entrou,
            (coalesce(o.aptos, 0) - coalesce(s.aptos, 0) + coalesce(e.aptos, 0))::bigint aptos_destino,
            coalesce(o.comp, 0)::bigint comp_origem, coalesce(s.comp, 0)::bigint comp_saiu, coalesce(e.comp, 0)::bigint comp_entrou,
            (coalesce(o.comp, 0) - coalesce(s.comp, 0) + coalesce(e.comp, 0))::bigint comp_destino,
            coalesce(o.abst, 0)::bigint abst_origem, coalesce(s.abst, 0)::bigint abst_saiu, coalesce(e.abst, 0)::bigint abst_entrou,
            (coalesce(o.abst, 0) - coalesce(s.abst, 0) + coalesce(e.abst, 0))::bigint abst_destino
        from o full join s using (turno, uf, mun, zona, {g}) full join e using (turno, uf, mun, zona, {g})""")


def alocar(con, usa_tipo=True):
    """Distribui, entre os pares de seções, quantos transferidos votaram em cada par de zonas.

    O total de cada (turno, tipo, par de zonas) vem da base dos transferidos e é exato; a divisão entre
    pares de seções é proporcional ao número de transferidos, com arredondamento pelos maiores restos.
    """
    tp = "tipo" if usa_tipo else "'todos'"
    con.execute(f"""create or replace table alocacao as
        with pares as (select turno, {tp} tipo, uo, mo, zo, so, ud, md, zd, sd, sum(n) n from tte_s group by all),
        tot as (select turno, {tp} tipo, uo, mo, zo, ud, md, zd, sum(comp) v from tte_z group by all),
        base as (select p.*, least(coalesce(t.v, 0), sum(p.n) over w) v, coalesce(t.v, 0) v_base, sum(p.n) over w ntot,
                 least(coalesce(t.v, 0), sum(p.n) over w) * p.n / sum(p.n) over w quota
                 from pares p left join tot t using (turno, tipo, uo, mo, zo, ud, md, zd)
                 window w as (partition by p.turno, p.tipo, p.uo, p.mo, p.zo, p.ud, p.md, p.zd)),
        r as (select *, floor(quota)::bigint piso,
              row_number() over (partition by turno, tipo, uo, mo, zo, ud, md, zd order by quota - floor(quota) desc, so, sd) ordem,
              v - sum(floor(quota)) over (partition by turno, tipo, uo, mo, zo, ud, md, zd) resto from base)
        select turno, tipo, uo, mo, zo, so, ud, md, zd, sd, n, v, v_base, ntot,
               (piso + (ordem <= resto)::int)::bigint votou from r""")
    # votantes sem par de seções (par de zonas ausente na base por seção) + excedente quando a base por zona tem
    # mais votantes que transferidos na base por seção (inconsistência entre as bases, como em Santarém-PA)
    nao_alocado = con.execute(f"""select coalesce(sum(t.v), 0) from
        (select turno, {tp} tipo, uo, mo, zo, ud, md, zd, sum(comp) v from tte_z group by all) t
        anti join (select distinct turno, tipo, uo, mo, zo, ud, md, zd from alocacao) a
        using (turno, tipo, uo, mo, zo, ud, md, zd)""").fetchone()[0]
    excedente = con.execute("""select coalesce(sum(v_base - v), 0) from
        (select distinct turno, tipo, uo, mo, zo, ud, md, zd, v, v_base from alocacao)""").fetchone()[0]
    return int(nao_alocado + excedente)


def ajustar_alocacao(con, em, limite_s=900):
    """Corrige a divisão proporcional quando ela deixa alguma seção fora de 0 <= comparecimento na origem <= cadastro.

    Caso típico: seções especiais (voto em trânsito, presos provisórios) não têm cadastro próprio; todo o seu
    comparecimento é de transferidos que entraram, logo `entrou_votou` tem de ser igual ao comparecimento oficial.

    Só os pares de zonas que tocam seções violadas são reotimizados, por programação inteira:
        min Σ |x_p − r_p|  sujeito a  Σ_{p ∈ par de zonas} x_p = total exato,  0 <= x_p <= n_p,
        0 <= oficial_s − Σ_entra x + Σ_sai x <= cadastro_s  para toda seção tocada.
    r_p é a divisão proporcional arredondada. Devolve um dicionário com o diagnóstico.
    """
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import coo_matrix

    con.execute(f"""create or replace temp table _sec as
        with todas as (select uf, mun, zona, secao from cad_s union select uf, mun, zona, secao from ofi)
        select t.turno, s.uf, s.mun, s.zona, s.secao, coalesce(c.aptos, 0) cad,
            coalesce(case t.turno when 1 then o.aptos1 - o.abstencao1 else o.aptos2 - o.abstencao2 end, 0) ofi
        from todas s cross join (select 1 turno union all select 2) t
        left join cad_s c using (uf, mun, zona, secao) left join ofi o using (uf, mun, zona, secao)""")
    con.execute(f"""create or replace temp table _viol as
        with ent as (select turno, ud uf, md mun, zd zona, sd secao, sum(votou) v from alocacao where ud in ({em}) group by all),
        sai as (select turno, uo uf, mo mun, zo zona, so secao, sum(votou) v from alocacao where uo in ({em}) group by all)
        select s.*, s.ofi - coalesce(e.v, 0) + coalesce(a.v, 0) comp from _sec s
        left join ent e using (turno, uf, mun, zona, secao) left join sai a using (turno, uf, mun, zona, secao)
        where s.uf in ({em}) and (s.ofi - coalesce(e.v, 0) + coalesce(a.v, 0) < 0 or s.ofi - coalesce(e.v, 0) + coalesce(a.v, 0) > s.cad)""")
    n_viol = con.execute("select count(*) from _viol").fetchone()[0]
    diag = {"secoes_violadas_antes": int(n_viol), "pares_reotimizados": 0, "mudancas": 0, "componentes": 0,
            "falhas": 0, "secoes_violadas_depois": None}
    if n_viol == 0:
        diag["secoes_violadas_depois"] = 0
        return diag
    con.execute("alter table alocacao add column if not exists votou_prop bigint")
    con.execute("update alocacao set votou_prop = votou where votou_prop is null")
    # grupos (turno, tipo, par de zonas) que tocam alguma seção violada
    con.execute(f"""create or replace temp table _grp as select distinct a.turno, a.tipo, a.uo, a.mo, a.zo, a.ud, a.md, a.zd from alocacao a
        join _viol v on a.turno = v.turno and ((a.ud = v.uf and a.md = v.mun and a.zd = v.zona and a.sd = v.secao)
                                            or (a.uo = v.uf and a.mo = v.mun and a.zo = v.zona and a.so = v.secao))""")
    pares = con.execute("""select row_number() over () - 1 i, a.turno, a.tipo, a.uo, a.mo, a.zo, a.so, a.ud, a.md, a.zd, a.sd, a.n, a.votou, a.v
        from alocacao a semi join _grp g using (turno, tipo, uo, mo, zo, ud, md, zd)""").fetchall()
    ufs = {u.strip().strip("'") for u in em.split(",")}
    # seções tocadas e contribuição fixa dos pares que não variam
    tocadas = {}
    for p in pares:
        t = p[1]
        if p[7] in ufs:
            tocadas.setdefault((t, p[7], p[8], p[9], p[10]), None)
        if p[3] in ufs:
            tocadas.setdefault((t, p[3], p[4], p[5], p[6]), None)
    con.execute("create or replace temp table _toc (turno int, uf varchar, mun int, zona int, secao int)")
    con.executemany("insert into _toc values (?,?,?,?,?)", list(tocadas))
    con.execute("create or replace temp table _var as select turno, tipo, uo, mo, zo, so, ud, md, zd, sd from alocacao semi join _grp using (turno, tipo, uo, mo, zo, ud, md, zd)")
    fixo = {}
    for t, uf, mun, zona, secao, cad, ofi, ent_fixo, sai_fixo, existe in con.execute("""
        with e as (select a.turno, a.ud uf, a.md mun, a.zd zona, a.sd secao, sum(a.votou) v from alocacao a
                   anti join _grp g using (turno, tipo, uo, mo, zo, ud, md, zd) group by all),
             s as (select a.turno, a.uo uf, a.mo mun, a.zo zona, a.so secao, sum(a.votou) v from alocacao a
                   anti join _grp g using (turno, tipo, uo, mo, zo, ud, md, zd) group by all)
        select k.turno, k.uf, k.mun, k.zona, k.secao, coalesce(x.cad, 0), coalesce(x.ofi, 0), coalesce(e.v, 0), coalesce(s.v, 0),
               x.uf is not null
        from _toc k left join _sec x using (turno, uf, mun, zona, secao)
        left join e using (turno, uf, mun, zona, secao) left join s using (turno, uf, mun, zona, secao)""").fetchall():
        fixo[(t, uf, mun, zona, secao)] = (cad, ofi - ent_fixo + sai_fixo, existe)
    # componentes conexos (grupos ligados por seções compartilhadas): resolve cada um separadamente
    pai = {}

    def raiz(a):
        while pai.setdefault(a, a) != a:
            pai[a] = pai[pai[a]]
            a = pai[a]
        return a

    def une(a, b):
        pai[raiz(a)] = raiz(b)

    for p in pares:
        g = ("g",) + tuple(p[1:6]) + tuple(p[7:10])
        if p[7] in ufs:
            une(g, ("s", p[1], p[7], p[8], p[9], p[10]))
        if p[3] in ufs:
            une(g, ("s", p[1], p[3], p[4], p[5], p[6]))
    comp_de = {}
    for p in pares:
        comp_de.setdefault(raiz(("g",) + tuple(p[1:6]) + tuple(p[7:10])), []).append(p)
    novos = []
    for lista in comp_de.values():
        diag["componentes"] += 1
        m = len(lista)
        r = np.array([p[12] for p in lista], float)
        n = np.array([p[11] for p in lista], float)
        grupos, secs = {}, {}
        for j, p in enumerate(lista):
            grupos.setdefault(tuple(p[1:6]) + tuple(p[7:10]), []).append(j)
            if p[7] in ufs:
                secs.setdefault((p[1], p[7], p[8], p[9], p[10]), []).append((j, -1.0))
            if p[3] in ufs:
                secs.setdefault((p[1], p[3], p[4], p[5], p[6]), []).append((j, 1.0))
        lin, col, val, lo, hi = [], [], [], [], []
        k = 0
        for gk, js in grupos.items():
            for j in js:
                lin.append(k); col.append(j); val.append(1.0)
            tot = lista[js[0]][13]
            lo.append(tot); hi.append(tot); k += 1
        k_grupos = k
        for sk, js in secs.items():
            cad, base, existe = fixo[sk]
            if not existe:   # seção citada só nas transferências (sem cadastro nem resultado): sem restrição
                continue
            for j, sinal in js:
                lin.append(k); col.append(j); val.append(sinal)
            lo.append(-base); hi.append(cad - base); k += 1
        ns = k - k_grupos
        # variáveis: x (m), u (m), w (m) com x - u + w = r; folgas das seções fl (ns) e fh (ns), penalizadas
        # (restrição flexível: se os dados tornarem a seção impossível, a violação mínima fica registrada)
        nv = 3 * m + 2 * ns
        S = np.arange(ns)
        A1 = coo_matrix((np.r_[val, np.ones(ns), -np.ones(ns)],
                         (np.r_[lin, k_grupos + S, k_grupos + S], np.r_[col, 3 * m + S, 3 * m + ns + S])), shape=(k, nv))
        I = np.arange(m)
        A2 = coo_matrix((np.r_[np.ones(m), -np.ones(m), np.ones(m)], (np.r_[I, I, I], np.r_[I, I + m, I + 2 * m])), shape=(m, nv))
        from scipy.sparse import vstack
        A = vstack([A1, A2]).tocsr()
        # Ordem lexicográfica (conselho do revisor, 02/12/2026): 1º) menor violação total das seções;
        # 2º) com a violação fixada no mínimo, menor desvio da divisão proporcional.
        integ = np.r_[np.ones(m), np.zeros(2 * m + 2 * ns)]
        lim = Bounds(np.zeros(nv), np.r_[n, np.full(2 * m + 2 * ns, np.inf)])
        restr = LinearConstraint(A, np.r_[lo, r], np.r_[hi, r])
        opc = {"time_limit": limite_s, "mip_rel_gap": 0.0}
        c_folga = np.r_[np.zeros(3 * m), np.ones(2 * ns)]
        r1 = milp(c=c_folga, constraints=restr, integrality=integ, bounds=lim, options=opc)
        if r1.x is None:
            diag["falhas"] += 1
            continue
        folga_min = float(np.round(c_folga @ r1.x, 6))
        restr2 = [restr, LinearConstraint(c_folga.reshape(1, -1), -np.inf, folga_min + 1e-6)]
        res = milp(c=np.r_[np.zeros(m), np.ones(2 * m), np.zeros(2 * ns)], constraints=restr2, integrality=integ,
                   bounds=lim, options=opc)
        if res.x is None:
            res = r1
            diag["segunda_etapa_sem_solucao"] = diag.get("segunda_etapa_sem_solucao", 0) + 1
        diag["violacao_irredutivel"] = diag.get("violacao_irredutivel", 0) + folga_min
        diag.setdefault("status_solver", []).append(int(res.status))
        if res.status != 0 or r1.status != 0:
            diag["nao_otimos"] = diag.get("nao_otimos", 0) + 1
        x = np.rint(res.x[:m]).astype(int)
        for j, p in enumerate(lista):
            if x[j] != p[12]:
                diag["mudancas"] += 1
                novos.append((*p[1:11], int(x[j])))
        diag["pares_reotimizados"] += m
    if novos:
        con.execute("""create or replace temp table _novo (turno int, tipo varchar, uo varchar, mo int, zo int, so int,
            ud varchar, md int, zd int, sd int, votou bigint)""")
        con.executemany("insert into _novo values (?,?,?,?,?,?,?,?,?,?,?)", novos)
        con.execute("""update alocacao a set votou = n.votou from _novo n where a.turno = n.turno and a.tipo = n.tipo
            and a.uo = n.uo and a.mo = n.mo and a.zo = n.zo and a.so = n.so and a.ud = n.ud and a.md = n.md and a.zd = n.zd and a.sd = n.sd""")
    diag["secoes_violadas_depois"] = int(con.execute(f"""
        with ent as (select turno, ud uf, md mun, zd zona, sd secao, sum(votou) v from alocacao where ud in ({em}) group by all),
        sai as (select turno, uo uf, mo mun, zo zona, so secao, sum(votou) v from alocacao where uo in ({em}) group by all)
        select count(*) from _sec s left join ent e using (turno, uf, mun, zona, secao) left join sai a using (turno, uf, mun, zona, secao)
        where s.uf in ({em}) and (s.ofi - coalesce(e.v, 0) + coalesce(a.v, 0) < 0 or s.ofi - coalesce(e.v, 0) + coalesce(a.v, 0) > s.cad)""").fetchone()[0])
    return diag


def secoes_origem(con, em):
    """Seção × turno no critério da origem: oficial − transferidos que votaram nela + transferidos dela que votaram fora.

    Também devolve o intervalo possível, que não depende da distribuição estimada. Se, mesmo depois do ajuste
    inteiro, alguma seção ficar fora de [max(0, mínimo), min(máximo, cadastro)] por inconsistência irredutível entre
    as bases, o valor é limitado a esse intervalo; o valor bruto e o ajuste ficam registrados (`comp_origem_bruto`,
    `ajuste_residual`).
    """
    comp_of = "coalesce(case t.turno when 1 then o.aptos1 - o.abstencao1 else o.aptos2 - o.abstencao2 end, 0)"
    con.execute(f"""create or replace table secoes_origem as
        with todas as (select uf, mun, zona, secao from cad_s union select uf, mun, zona, secao from ofi),
        ent as (select turno, ud uf, md mun, zd zona, sd secao, sum(n) n, sum(votou) v from alocacao where ud in ({em}) group by all),
        sai as (select turno, uo uf, mo mun, zo zona, so secao, sum(n) n, sum(votou) v from alocacao where uo in ({em}) group by all),
        t as (select 1 turno, * from todas union all select 2, * from todas),
        b as (select t.turno, t.uf, t.mun, t.zona, t.secao, coalesce(c.aptos, 0)::bigint aptos_cadastro,
            ({comp_of})::bigint comp_oficial,
            coalesce(e.n, 0)::bigint entrou, coalesce(e.v, 0)::bigint entrou_votou,
            coalesce(s.n, 0)::bigint saiu, coalesce(s.v, 0)::bigint saiu_votou,
            ({comp_of} - coalesce(e.v, 0) + coalesce(s.v, 0))::bigint comp_origem_bruto,
            greatest(0, {comp_of} - coalesce(e.n, 0))::bigint comp_origem_min,
            ({comp_of} + coalesce(s.n, 0))::bigint comp_origem_max
        from t left join cad_s c using (uf, mun, zona, secao) left join ofi o using (uf, mun, zona, secao)
        left join ent e using (turno, uf, mun, zona, secao) left join sai s using (turno, uf, mun, zona, secao))
        select turno, uf, mun, zona, secao, aptos_cadastro, comp_oficial, entrou, entrou_votou, saiu, saiu_votou,
            least(greatest(comp_origem_bruto, comp_origem_min), least(comp_origem_max, aptos_cadastro))::bigint comp_origem,
            comp_origem_min, comp_origem_max, comp_origem_bruto,
            (least(greatest(comp_origem_bruto, comp_origem_min), least(comp_origem_max, aptos_cadastro)) - comp_origem_bruto)::bigint ajuste_residual
        from b""")


def residuos_zona(con):
    """Tabela de resíduos por zona e turno, antes (origem × oficial) e depois (destino × oficial) da conversão."""
    con.execute("""create or replace table residuos as
        with d as (select turno, uf, mun, zona, sum(aptos_origem) ap_o, sum(comp_origem) cp_o,
                          sum(aptos_destino) ap_d, sum(comp_destino) cp_d from zona_destino group by all),
        f as (select 1 turno, uf, mun, zona, sum(aptos1) ap, sum(aptos1 - abstencao1) cp from ofi group by all
              union all select 2, uf, mun, zona, sum(aptos2), sum(aptos2 - abstencao2) from ofi group by all)
        select turno, uf, mun, zona,
            coalesce(f.ap, 0)::bigint aptos_oficial, coalesce(f.cp, 0)::bigint comp_oficial,
            (coalesce(d.ap_o, 0) - coalesce(f.ap, 0))::bigint dif_aptos_antes,
            (coalesce(d.cp_o, 0) - coalesce(f.cp, 0))::bigint dif_comp_antes,
            (coalesce(d.ap_d, 0) - coalesce(f.ap, 0))::bigint dif_aptos_depois,
            (coalesce(d.cp_d, 0) - coalesce(f.cp, 0))::bigint dif_comp_depois
        from d full join f using (turno, uf, mun, zona)""")
