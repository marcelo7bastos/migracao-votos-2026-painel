"""Testes sintéticos da etapa 08 (compatibilização origem × destino).

Monta uma população pequena com verdade conhecida (cada eleitor tem seção de origem, seção de destino em cada
turno, grupo e comparecimento), gera a partir dela as cinco bases no mesmo formato das bases do TSE e roda as
funções de `scripts/compat08.py`. Cobre: transferência dentro da zona, entre zonas da UF, para fora da UF, de fora
para dentro da UF, transferido que se absteve, categoria "(sem informação)", divisão proporcional entre pares de
seções e registro inconsistente (transferidos sem par de seções).

Uso: `.venv\\Scripts\\python -X utf8 scripts\\testes_08_sinteticos.py` (código 0 = todos passaram).
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compat08 as c8  # noqa: E402

SEM = "(sem informação)"
# zona -> (uf, município)
ZONAS = {1: ("XA", 10), 2: ("XA", 10), 9: ("XB", 90)}


def eleitor(so, zo, grupo, votou, destino=None, tipo="TIPO A"):
    """destino: {turno: (zona, secao)} só para os turnos em que o eleitor foi transferido."""
    return dict(zo=zo, so=so, g=grupo, votou=votou, destino=destino or {}, tipo=tipo)


def populacao():
    F = ("Feminino", "25-34", "3. Médio completo", "Casado")
    M = ("Masculino", "45-59", "1. Sem fundamental completo", "Solteiro")
    S = (SEM, "70+", "2. Fundamental completo", "Viúvo")
    p = []
    # população fixa (não transferida)
    for _ in range(6):
        p.append(eleitor(1, 1, F, {1: True, 2: True}))
    for _ in range(3):
        p.append(eleitor(2, 1, M, {1: True, 2: False}))
    for _ in range(4):
        p.append(eleitor(3, 2, F, {1: False, 2: True}))
    for _ in range(2):
        p.append(eleitor(9, 9, M, {1: True, 2: True}))
    p.append(eleitor(2, 1, S, {1: True, 2: True}))                                   # categoria sem informação
    # transferências
    p.append(eleitor(1, 1, F, {1: True, 2: True}, {1: (1, 2), 2: (1, 2)}))          # dentro da mesma zona
    p.append(eleitor(1, 1, M, {1: False, 2: True}, {1: (2, 3), 2: (2, 3)}))         # entre zonas da UF, absteve no 1º
    for _ in range(2):                                                               # divisão proporcional: s1 -> s3 (3 pessoas)
        p.append(eleitor(1, 1, F, {1: True, 2: True}, {1: (2, 3)}, "TIPO B"))
    p.append(eleitor(1, 1, F, {1: False, 2: True}, {1: (2, 3)}, "TIPO B"))
    p.append(eleitor(2, 1, F, {1: True, 2: True}, {1: (2, 3)}, "TIPO B"))           # s2 -> s3 (1 pessoa)
    p.append(eleitor(3, 2, M, {1: True, 2: True}, {1: (9, 9), 2: (9, 9)}))          # para fora da UF
    p.append(eleitor(9, 9, F, {1: True, 2: False}, {1: (1, 1), 2: (1, 1)}))         # de fora para dentro da UF
    p.append(eleitor(3, 2, S, {1: False, 2: False}, {1: (1, 1), 2: (1, 1)}))        # transferido que se absteve
    # seção especial 50 (voto em trânsito, sem cadastro próprio): quem foi para ela não votou; quem foi para a seção 1 votou.
    # A divisão proporcional (empate desfeito pela ordem das seções) erra e deixa a seção 50 com comparecimento negativo.
    p.append(eleitor(31, 2, M, {1: False, 2: True}, {1: (1, 50)}, "TIPO T"))
    p.append(eleitor(32, 2, M, {1: False, 2: True}, {1: (1, 50)}, "TIPO T"))
    p.append(eleitor(33, 2, M, {1: True, 2: True}, {1: (1, 1)}, "TIPO T"))
    p.append(eleitor(34, 2, M, {1: True, 2: True}, {1: (1, 1)}, "TIPO T"))
    return p


def montar_bases(con, pop, retirar_par=None):
    zg, tz, ts, cad, ofi = Counter(), Counter(), Counter(), Counter(), Counter()
    for e in pop:
        uo, mo = ZONAS[e["zo"]]
        cad[(uo, mo, e["zo"], e["so"])] += 1
        for t in (1, 2):
            v = e["votou"][t]
            zg[(t, uo, mo, e["zo"], *e["g"], "aptos")] += 1
            zg[(t, uo, mo, e["zo"], *e["g"], "comp" if v else "abst")] += 1
            zd, sd = e["destino"].get(t, (e["zo"], e["so"]))
            ud, md = ZONAS[zd]
            ofi[(ud, md, zd, sd, t, "aptos")] += 1
            if not v:
                ofi[(ud, md, zd, sd, t, "abst")] += 1
            if t in e["destino"]:
                zg[(t, uo, mo, e["zo"], *e["g"], "comp_tte" if v else "abst_tte")] += 1
                chave = (t, uo, mo, e["zo"], ud, md, zd, e["tipo"], *e["g"])
                tz[chave + ("aptos",)] += 1
                tz[chave + ("comp" if v else "abst",)] += 1
                par = (t, e["tipo"], uo, mo, e["zo"], e["so"], ud, md, zd, sd)
                if par != retirar_par:
                    ts[par] += 1

    def junta(cont, n_chave):
        d = defaultdict(Counter)
        for k, v in cont.items():
            d[k[:n_chave]][k[n_chave]] += v
        return d

    con.execute("""create or replace table zg (turno int, uf varchar, mun int, zona int, genero varchar, idade varchar,
        escolaridade varchar, estado_civil varchar, qt_aptos bigint, qt_comparecimento bigint, qt_abstencao bigint,
        qt_comparecimento_tte bigint, qt_abstencao_tte bigint)""")
    for k, v in junta(zg, 8).items():
        con.execute("insert into zg values (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    [*k, v["aptos"], v["comp"], v["abst"], v["comp_tte"], v["abst_tte"]])
    con.execute("""create or replace table tte_z (turno int, uo varchar, mo int, zo int, ud varchar, md int, zd int, tipo varchar,
        genero varchar, idade varchar, escolaridade varchar, estado_civil varchar, aptos bigint, comp bigint, abst bigint)""")
    for k, v in junta(tz, 12).items():
        con.execute("insert into tte_z values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", [*k, v["aptos"], v["comp"], v["abst"]])
    con.execute("""create or replace table tte_s (turno int, tipo varchar, uo varchar, mo int, zo int, so int,
        ud varchar, md int, zd int, sd int, n bigint)""")
    for k, v in ts.items():
        con.execute("insert into tte_s values (?,?,?,?,?,?,?,?,?,?,?)", [*k, v])
    con.execute("create or replace table cad_s (uf varchar, mun int, zona int, secao int, aptos bigint)")
    for k, v in cad.items():
        con.execute("insert into cad_s values (?,?,?,?,?)", [*k, v])
    con.execute("""create or replace table ofi (uf varchar, mun int, zona int, secao int,
        aptos1 bigint, abstencao1 bigint, aptos2 bigint, abstencao2 bigint)""")
    sec = defaultdict(Counter)
    for (ud, md, zd, sd, t, campo), v in ofi.items():
        sec[(ud, md, zd, sd)][f"{campo}{t}"] += v
    for k, v in sec.items():
        con.execute("insert into ofi values (?,?,?,?,?,?,?,?)", [*k, v["aptos1"], v["abst1"], v["aptos2"], v["abst2"]])


def verdade(pop, em_ufs):
    """Comparecimento por zona e grupo no destino e por seção na origem, contados a partir dos indivíduos."""
    dest, orig = Counter(), Counter()
    for e in pop:
        for t in (1, 2):
            if not e["votou"][t]:
                continue
            zd, _ = e["destino"].get(t, (e["zo"], e["so"]))
            if ZONAS[zd][0] in em_ufs:
                dest[(t, zd, e["g"])] += 1
            if ZONAS[e["zo"]][0] in em_ufs:
                orig[(t, e["zo"], e["so"])] += 1
    return dest, orig


ULTIMO_AJUSTE = {}


def rodar(ufs=("XA",), retirar_par=None):
    con = duckdb.connect()
    pop = populacao()
    montar_bases(con, pop, retirar_par)
    em = ", ".join(f"'{u}'" for u in ufs)
    # o notebook filtra as bases pelo recorte; aqui o mesmo filtro
    con.execute(f"create or replace table zg as select * from zg where uf in ({em})")
    con.execute(f"create or replace table cad_s as select * from cad_s where uf in ({em})")
    con.execute(f"create or replace table ofi as select * from ofi where uf in ({em})")
    con.execute(f"create or replace table tte_z as select * from tte_z where uo in ({em}) or ud in ({em})")
    con.execute(f"create or replace table tte_s as select * from tte_s where uo in ({em}) or ud in ({em})")
    c8.converter_destino(con, em)
    nao_alocado = c8.alocar(con, True)
    viol = con.execute("""select count(*) from alocacao where tipo = 'TIPO T' and sd = 50 and votou > 0""").fetchone()[0]
    ajuste = c8.ajustar_alocacao(con, em)
    ajuste["pares_seção_especial_antes"] = viol
    c8.secoes_origem(con, em)
    c8.residuos_zona(con)
    ULTIMO_AJUSTE.clear()
    ULTIMO_AJUSTE.update(ajuste)
    return con, pop, nao_alocado


def testes():
    res = []

    def ok(nome, cond, detalhe=""):
        res.append((nome, bool(cond), detalhe))

    con, pop, nao_alocado = rodar()
    dest, orig = verdade(pop, {"XA"})
    calc = {(t, z, (g, i, e, c)): v for t, z, g, i, e, c, v in con.execute(
        "select turno, zona, genero, idade, escolaridade, estado_civil, comp_destino from zona_destino").fetchall()}
    difs = {k: (calc.get(k, 0), dest.get(k, 0)) for k in set(calc) | set(dest) if calc.get(k, 0) != dest.get(k, 0)}
    ok("Zona × grupo no destino = verdade (internas, entre zonas, externas, abstenção, sem informação)", not difs, str(difs))
    r = con.execute("select count(*) from zona_destino where aptos_destino <> comp_destino + abst_destino").fetchone()[0]
    ok("Identidade aptos = comparecimento + abstenção no destino, por grupo", r == 0)
    r = con.execute("select count(*) from residuos where dif_aptos_depois <> 0 or dif_comp_depois <> 0").fetchone()[0]
    ok("Resíduos depois da conversão = 0 em todas as zonas e turnos", r == 0)
    r = con.execute("select count(*) from residuos where dif_aptos_antes <> 0 or dif_comp_antes <> 0").fetchone()[0]
    ok("Antes da conversão há resíduos (o teste é sensível)", r > 0)
    ok("Nenhum transferido sem par de seções", nao_alocado == 0)
    s = {(t, z, sc): (v, lo, hi) for t, z, sc, v, lo, hi in con.execute(
        "select turno, zona, secao, comp_origem, comp_origem_min, comp_origem_max from secoes_origem").fetchall()}
    fora = [k for k, (v, lo, hi) in s.items() if not lo <= v <= hi]
    ok("Seção na origem dentro do intervalo possível", not fora, str(fora))
    zs = Counter()
    for (t, z, sc), (v, _, _) in s.items():
        zs[(t, z)] += v
    zo = Counter()
    for (t, z, sc), v in orig.items():
        zo[(t, z)] += v
    ok("Soma das seções na origem = verdade por zona", zs == zo, f"{dict(zs)} vs {dict(zo)}")
    # seções cuja alocação é determinística (um único par de seções por par de zonas) devem bater exatamente
    exatas = [(1, 2, 3), (2, 2, 3), (2, 1, 1), (2, 1, 2)]
    erradas = [(k, s[k][0], orig.get(k, 0)) for k in exatas if s[k][0] != orig.get(k, 0)]
    ok("Seções com alocação determinística = verdade", not erradas, str(erradas))
    # divisão proporcional: TIPO B, zona 1 -> zona 2, 3 votantes em 4 transferidos (s1: 3, s2: 1) -> 2,25 e 0,75 -> 2 e 1
    al = dict(((so,), v) for so, v in con.execute(
        "select so, votou from alocacao where tipo = 'TIPO B' and turno = 1 and zo = 1 and zd = 2").fetchall())
    ok("Maiores restos: 3 votantes divididos 2 e 1 entre pares com 3 e 1 transferidos", al == {(1,): 2, (2,): 1}, str(al))
    aj = dict(ULTIMO_AJUSTE)
    ok("Seção especial sem cadastro: a divisão proporcional viola o limite e o ajuste detecta",
       aj["pares_seção_especial_antes"] > 0 and aj["secoes_violadas_antes"] > 0, str(aj))
    ok("Seção especial sem cadastro: depois do ajuste, nenhuma seção fora de 0 <= comparecimento <= cadastro",
       aj["secoes_violadas_depois"] == 0, str(aj))
    esp = [(sc, s[(1, z, sc)][0], orig.get((1, z, sc), 0)) for z, sc in [(1, 50), (2, 31), (2, 32), (2, 33), (2, 34)]
           if s[(1, z, sc)][0] != orig.get((1, z, sc), 0)]
    ok("Seção especial sem cadastro: o ajuste recupera a verdade nas seções envolvidas", not esp, str(esp))
    tot_par = con.execute("""select count(*) from (select turno, tipo, uo, mo, zo, ud, md, zd, sum(votou) s, max(v) v
        from alocacao group by all) where s <> v""").fetchone()[0]
    ok("Depois do ajuste, o total de cada par de zonas continua exato", tot_par == 0)
    con.close()

    # registro inconsistente: o único par de seções de um par de zonas (XB z9 -> XA z1, 1º turno, 1 votante) some
    par = (1, "TIPO A", "XB", 90, 9, 9, "XA", 10, 1, 1)
    con, pop, nao_alocado = rodar(retirar_par=par)
    ok("Registro inconsistente: o votante sem par de seções é contado como não distribuído", nao_alocado == 1, str(nao_alocado))
    r = con.execute("select count(*) from residuos where dif_comp_depois <> 0").fetchone()[0]
    ok("Registro inconsistente: a conta por zona continua exata (usa a base dos transferidos)", r == 0)
    dz = con.execute("""select s.c - z.c from (select sum(comp_origem) c from secoes_origem where turno = 1 and zona = 1) s,
        (select sum(qt_comparecimento) c from zg where turno = 1 and zona = 1) z""").fetchone()[0]
    ok("Registro inconsistente: a soma das seções difere da zona em exatamente 1 (a conferência do notebook acusa)", dz == 1, str(dz))
    con.close()

    # recorte com duas UFs: transferências entre XA e XB viram internas ao recorte
    con, pop, _ = rodar(ufs=("XA", "XB"))
    dest, _ = verdade(pop, {"XA", "XB"})
    calc = {(t, z, (g, i, e, c)): v for t, z, g, i, e, c, v in con.execute(
        "select turno, zona, genero, idade, escolaridade, estado_civil, comp_destino from zona_destino").fetchall()}
    ok("Recorte com duas UFs: destino = verdade, sem dupla contagem", all(calc.get(k, 0) == dest.get(k, 0) for k in set(calc) | set(dest)))
    tot = con.execute("select turno, sum(comp_origem), sum(comp_destino) from zona_destino group by 1").fetchall()
    ok("Recorte fechado (todas as UFs): total na origem = total no destino", all(a == b for _, a, b in tot), str(tot))
    con.close()
    return res


if __name__ == "__main__":
    r = testes()
    for nome, passou, det in r:
        print(("OK   " if passou else "FALHA"), nome, ("" if passou else det))
    sys.exit(0 if all(p for _, p, _ in r) else 1)
