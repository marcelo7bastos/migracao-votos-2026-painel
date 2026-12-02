"""Monta o tabelão do Acre: uma linha por seção principal, com os dois turnos lado a lado.

Cada base é resumida por seção principal ANTES da junção. Isso evita multiplicar os votos.
Os arquivos só são gravados se todas as conferências passarem.
Entrada: dados/tratado/ac_*.parquet (gerados por 03_montar_acre.py) e JSONs da API.
"""
import json, sys
from pathlib import Path
import duckdb
from openpyxl import Workbook
from openpyxl.styles import Font

RAIZ = Path(__file__).resolve().parents[1]
TRAT = RAIZ / "dados" / "tratado"
man = json.loads((RAIZ / "dados/bruto/manifesto.json").read_text("utf-8"))
con = duckdb.connect()
for t in ("votos", "secoes", "locais", "perfil", "tte"):
    con.execute(f"create view {t} as select * from '{(TRAT / f'ac_{t}.parquet').as_posix()}'")

CAND = {13: "lula", 22: "flavio", 70: "cury", 14: "renan", 55: "caiado", 30: "zema", 80: "samara",
        16: "hertz", 27: "clariana", 21: "edmilson", 35: "grassi", 29: "pimenta"}
FINALISTAS = (13, 22)


def achar(o):
    if isinstance(o, dict):
        if "vap" in o and "n" in o and "nm" in o:
            yield int(o["n"]), int(o["vap"])
        for v in o.values():
            yield from achar(v)
    elif isinstance(o, list):
        for v in o:
            yield from achar(v)


api = {t: json.loads((RAIZ / man[f"api_{t}t"]["arquivo"].replace("\\", "/")).read_text("utf-8")) for t in (1, 2)}
cands = {t: dict(achar(api[t]["carg"])) for t in (1, 2)}
if set(cands[1]) != set(CAND) or set(cands[2]) != set(FINALISTAS):
    sys.exit("Candidatos da API diferentes dos esperados")

# Colunas: (nome, expressão SQL, descrição)
COLS = [
    ("id_secao", "concat_ws('-', b.uf, b.cd_municipio, b.zona, b.secao)", "Chave: UF-município (TSE)-zona-seção principal"),
    ("uf", "b.uf", "UF"), ("cd_municipio", "b.cd_municipio", "Código do município no TSE (não é o do IBGE)"),
    ("municipio", "b.municipio", "Nome do município"), ("zona", "b.zona", "Zona eleitoral"),
    ("secao", "b.secao", "Seção principal"),
    ("n_agregadas", "coalesce(g.n, 0)", "Seções agregadas a esta principal (cadastro do 1º turno)"),
    ("id_local", "concat_ws('-', b.uf, b.cd_municipio, b.zona, l.nr_local)", "Local no 1º turno: UF-município-zona-local"),
    ("local", "l.nm_local", "Nome do local no 1º turno"), ("bairro", "l.bairro", "Bairro do local (não da residência do eleitor)"),
    ("latitude", "l.latitude", "Latitude do local no 1º turno"), ("longitude", "l.longitude", "Longitude do local no 1º turno"),
    ("mudou_local", "(b.nr_local <> b2.nr_local)::int", "1 se o número do local mudou no 2º turno"),
]
for t, a in ((1, "b"), (2, "b2")):
    COLS += [(f"aptos_{t}t", f"{a}.aptos", f"Eleitores aptos no {t}º turno"),
             (f"comparecimento_{t}t", f"{a}.comparecimento", f"Comparecimento no {t}º turno")]
    COLS += [(f"{n}_{t}t", f"coalesce(v{t}.c{k}, 0)", f"Votos no candidato {k} no {t}º turno")
             for k, n in CAND.items() if t == 1 or k in FINALISTAS]
    COLS += [(f"branco_{t}t", f"coalesce(v{t}.c95, 0)", f"Votos em branco no {t}º turno"),
             (f"nulo_{t}t", f"coalesce(v{t}.c96, 0) + coalesce(v{t}.tecnico, 0)", f"Nulos no {t}º turno, incluindo os técnicos"),
             (f"abstencao_{t}t", f"{a}.abstencoes", f"Abstenções no {t}º turno")]
PERFIL = {
    "perfil_total": ("true", "Eleitores no cadastro de julho"),
    "perfil_feminino": ("genero='FEMININO'", "Gênero feminino"),
    "perfil_masculino": ("genero='MASCULINO'", "Gênero masculino"),
    "perfil_16_24": ("idade between 16 and 24", "De 16 a 24 anos"),
    "perfil_25_44": ("idade between 25 and 44", "De 25 a 44 anos"),
    "perfil_45_59": ("idade between 45 and 59", "De 45 a 59 anos"),
    "perfil_60_mais": ("idade >= 60", "60 anos ou mais"),
    "perfil_idade_invalida": ("idade is null", "Faixa etária inválida"),
    "perfil_ate_fundamental": ("escolaridade in ('ANALFABETO','LÊ E ESCREVE','ENSINO FUNDAMENTAL INCOMPLETO','ENSINO FUNDAMENTAL COMPLETO')",
                               "Até o ensino fundamental completo"),
    "perfil_medio": ("escolaridade in ('ENSINO MÉDIO INCOMPLETO','ENSINO MÉDIO COMPLETO')", "Ensino médio, completo ou não"),
    "perfil_superior": ("escolaridade in ('SUPERIOR INCOMPLETO','SUPERIOR COMPLETO')", "Ensino superior, completo ou não"),
    "perfil_raca_branca": ("raca_cor='Branca'", "Raça/cor branca"),
    "perfil_raca_preta": ("raca_cor='Preta'", "Raça/cor preta"),
    "perfil_raca_parda": ("raca_cor='Parda'", "Raça/cor parda"),
    "perfil_raca_amarela": ("raca_cor='Amarela'", "Raça/cor amarela"),
    "perfil_raca_indigena": ("raca_cor='Indígena'", "Raça/cor indígena"),
    "perfil_raca_nao_informada": ("raca_cor='NÃO INFORMADO'", "Raça/cor não informada: considere sempre esta coluna ao usar as demais de raça/cor"),
}
COLS += [(n, f"pf.{n}", d + " (perfil, agregadas somadas)") for n, (_, d) in PERFIL.items()]
for t in (1, 2):
    COLS += [(f"entradas_{t}t", f"coalesce(e{t}.n, 0)", f"Eleitores recebidos por transferência temporária no {t}º turno (inclui trocas dentro do grupo agregado)"),
             (f"saidas_{t}t", f"coalesce(o{t}.n, 0)", f"Eleitores enviados por transferência temporária no {t}º turno (inclui trocas dentro do grupo agregado)")]

CH = "uf,cd_municipio,zona,secao"
ctes = [f"""mapa as (select turno,uf,cd_municipio,zona,l.secao,
   case when l.secao_principal>0 then l.secao_principal else l.secao end principal from locais l)""",
        f"""g as (select uf,cd_municipio,zona,principal secao,count(*) n from mapa
   where turno=1 and mapa.secao<>principal group by all)""",
        f"""px as (select *, try_cast(nullif(regexp_extract(faixa_etaria,'\\d+'),'') as int) idade from perfil)""",
        f"""pf as (select m.uf,m.cd_municipio,m.zona,m.principal secao,
   {', '.join(f'coalesce(sum(eleitores) filter(where {f}),0) {n}' for n, (f, _) in PERFIL.items())}
   from px join mapa m using({CH}) where m.turno=1 group by all)"""]
for t in (1, 2):
    nums = [k for k in CAND if k in cands[t]] + [95, 96]
    ctes.append(f"""v{t} as (select {CH}, {', '.join(f'sum(votos) filter(where nr_votavel={k}) c{k}' for k in nums)},
   sum(votos) filter(where nr_votavel not in ({','.join(map(str, nums))})) tecnico
   from votos where turno={t} group by all)""")
    for a, lado in (("e", "destino"), ("o", "origem")):
        ctes.append(f"""{a}{t} as (select m.uf,m.cd_municipio,m.zona,m.principal secao,sum(x.eleitores) n
   from tte x join mapa m on m.turno=x.turno and m.uf=x.uf_{lado} and m.cd_municipio=x.cd_municipio_{lado}
    and m.zona=x.zona_{lado} and m.secao=x.secao_{lado} where x.turno={t} group by all)""")


def liga(alias, tabela, tipo="left join", extra=""):
    on = " and ".join(f"{alias}.{k}=b.{k}" for k in CH.split(","))
    return f"{tipo} {tabela} {alias} on {on}{extra}"


juncoes = [liga("b2", "secoes", "join", " and b2.turno=2"), liga("l", "locais", extra=" and l.turno=1"),
           liga("g", "g"), liga("pf", "pf"), *(liga(f"{a}{t}", f"{a}{t}") for t in (1, 2) for a in "veo")]
TEXTO = {"id_secao", "uf", "municipio", "id_local", "local", "bairro", "latitude", "longitude"}
sel = ",\n ".join(f"{e} as {n}" if n in TEXTO else f"({e})::int as {n}" for n, e, _ in COLS)
con.execute(f"create table tabelao as with {', '.join(ctes)} select {sel} from secoes b {' '.join(juncoes)} "
            "where b.turno=1 order by b.cd_municipio, b.zona, b.secao")


def um(s):
    return con.execute(s).fetchone()


# Conferências
v1 = [f"{n}_1t" for n in CAND.values()]
res1, res2 = v1 + ["branco_1t", "nulo_1t", "abstencao_1t"], ["lula_2t", "flavio_2t", "branco_2t", "nulo_2t", "abstencao_2t"]
testes = [("uma linha por seção (2.270)", um("select count(*)=2270 and count(distinct id_secao)=2270 from tabelao")[0])]
nulos = [n for n, _, _ in COLS if um(f"select count(*) from tabelao where {n} is null")[0]]
testes.append((f"nenhum valor ausente {nulos or ''}", not nulos))
for t in (1, 2):
    e, v = api[t]["e"], api[t]["v"]
    esp = {f"aptos_{t}t": e["te"], f"comparecimento_{t}t": e["c"], f"abstencao_{t}t": e["a"],
           f"branco_{t}t": v["vb"], f"nulo_{t}t": v["tvn"], **{f"{CAND[k]}_{t}t": q for k, q in cands[t].items()}}
    dif = {n: (um(f"select sum({n}) from tabelao")[0], int(q)) for n, q in esp.items()
           if um(f"select sum({n}) from tabelao")[0] != int(q)}
    testes.append((f"{len(esp)} totais do {t}º turno = API {dif or ''}", not dif))
    testes.append((f"{t}º turno: votos + abstenções = aptos em cada seção",
                   um(f"select count(*)=0 from tabelao where {'+'.join(res1 if t == 1 else res2)}<>aptos_{t}t")[0]))
    testes.append((f"{t}º turno: perfil + entradas - saídas = aptos em cada seção",
                   um(f"select count(*)=0 from tabelao where perfil_total+entradas_{t}t-saidas_{t}t<>aptos_{t}t")[0]))
testes.append(("perfil total = base de perfil", um("select (select sum(perfil_total) from tabelao)=(select sum(eleitores) from perfil)")[0]))
testes.append(("gênero, idade, escolaridade e raça/cor somam o perfil em cada seção", um("""select count(*)=0 from tabelao
 where perfil_feminino+perfil_masculino<>perfil_total
  or perfil_16_24+perfil_25_44+perfil_45_59+perfil_60_mais+perfil_idade_invalida<>perfil_total
  or perfil_ate_fundamental+perfil_medio+perfil_superior<>perfil_total
  or perfil_raca_branca+perfil_raca_preta+perfil_raca_parda+perfil_raca_amarela+perfil_raca_indigena
     +perfil_raca_nao_informada<>perfil_total""")[0]))
for nome, ok in testes:
    print("OK   " if ok else "FALHA", nome)
if not all(ok for _, ok in testes):
    sys.exit("Conferência falhou: nada foi gravado.")

pq = TRAT / "ac_tabelao_secao.parquet"
con.execute(f"copy tabelao to '{pq.as_posix()}' (format parquet)")
wb = Workbook()
ws = wb.active
ws.title = "tabelao"
ws.append([n for n, _, _ in COLS])
for l in con.execute("select * from tabelao").fetchall():
    ws.append(list(l))
ws.freeze_panes, ws.auto_filter.ref = "B2", ws.dimensions
wd = wb.create_sheet("dicionario")
wd.append(["coluna", "descrição"])
for n, _, d in COLS:
    wd.append([n, d])
wd.column_dimensions["A"].width, wd.column_dimensions["B"].width = 26, 90
for w in (ws, wd):
    for c in w[1]:
        c.font = Font(bold=True)
wb.save(RAIZ / "saidas" / "acre_tabelao.xlsx")
print(f"\n{um('select count(*) from tabelao')[0]} linhas x {len(COLS)} colunas | Parquet: {pq.stat().st_size/1e3:.0f} KB")
print([n for n, _, _ in COLS])
