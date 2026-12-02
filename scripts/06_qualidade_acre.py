"""Qualidade e completude das 5 bases e do tabelão do Acre -> saidas/acre_qualidade.xlsx.

Rode depois de 03 e 05. Critérios de trabalho:
  - "Não usar": 50% ou mais de ausência, no peso indicado (eleitores no perfil; linhas nas demais).
  - "Sem variação": um único valor no Acre (pode variar no Brasil).
  - "Com cautela" e "Agrupar" são avaliações analíticas, justificadas na coluna motivo.
Para outras UFs, revise as regras geográficas (limites de coordenadas e CEP).
"""
import csv, io, json, tempfile, zipfile
from pathlib import Path
import duckdb
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

RAIZ = Path(__file__).resolve().parents[1]
man = json.loads((RAIZ / "dados/bruto/manifesto.json").read_text("utf-8"))
con = duckdb.connect()
T = f"'{(RAIZ / 'dados/tratado/ac_tabelao_secao.parquet').as_posix()}'"


def carregar(base, fim, manter):
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "x.csv"
        with zipfile.ZipFile(RAIZ / man[base]["arquivo"].replace("\\", "/")) as z:
            nome = next(n for n in z.namelist() if n.endswith(fim))
            with z.open(nome) as f, open(p, "w", encoding="utf-8", newline="") as s:
                r = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""), delimiter=";")
                w = csv.writer(s, quoting=csv.QUOTE_ALL)
                cab = next(r)
                w.writerow(cab)
                ix = {c: i for i, c in enumerate(cab)}
                w.writerows(l for l in r if manter(l, ix))
        con.execute(f"""create table {base} as select * from read_csv('{p.as_posix()}', header=true,
            all_varchar=true, delim=',', quote='"', escape='"', nullstr='__nunca__')""")


def da_uf(l, i):
    return l[i["SG_UF"]] == "AC"


for b, fim, f in [("votos", "_BR.csv", da_uf), ("detalhe", "_BR.csv", da_uf), ("locais", "_AC.csv", da_uf),
                  ("perfil", "_AC.csv", da_uf),
                  ("tte", ".csv", lambda l, i: "AC" in (l[i["SG_UF_ORIGEM"]], l[i["SG_UF_DESTINO"]]))]:
    carregar(b, fim, f)


def um(s):
    return con.execute(s).fetchone()


def n(s):
    return int(um(s)[0] or 0)


# 1. Todas as colunas -------------------------------------------------------
NAO_SE_APLICA = {("votos", "SQ_CANDIDATO"): "NR_VOTAVEL in ('95','96')",
                 ("locais", "NR_SECAO_PRINCIPAL"): "DS_TIPO_SECAO_AGREGADA='Principal'"}
colunas = []
for b in ("votos", "detalhe", "locais", "perfil", "tte"):
    peso = "QT_ELEITORES::int" if b == "perfil" else "1"
    total = n(f"select sum({peso}) from {b}")
    for (c, *_) in con.execute(f"describe {b}").fetchall():
        falta = (f"({c} is null or trim({c})='' or {c} in ('-1','-3') or {c} ilike '#N%' "
                 f"or {c} in ('NÃO INFORMADO','Inválida')")
        falta += f" or regexp_matches({c},'^0+$'))" if c == "NR_TELEFONE_LOCAL" else ")"
        na = NAO_SE_APLICA.get((b, c), "false")
        ausente = n(f"select sum({peso}) from {b} where {falta} and not ({na})")
        nsa = n(f"select sum({peso}) from {b} where {falta} and ({na})")
        dist = n(f"select count(distinct {c}) from {b}")
        pct = 100 * ausente / (total - nsa)
        sit = ("50% ou mais ausente" if pct >= 50 else "Ausência parcial" if ausente
               else "Sem variação" if dist == 1 else "Completa")
        colunas.append([b, c, "eleitores" if b == "perfil" else "linhas", total, ausente, round(pct, 3), nsa, dist, sit])

# 2. Conferências -----------------------------------------------------------
MAPA = """(select CD_MUNICIPIO::int m, NR_ZONA::int z, NR_SECAO::int s,
  case when NR_SECAO_PRINCIPAL::int>0 then NR_SECAO_PRINCIPAL::int else NR_SECAO::int end p
  from locais where NR_TURNO='1')"""
LO = """(select distinct CD_MUNICIPIO::int m, NR_ZONA::int z, NR_LOCAL_VOTACAO::int l, NR_CEP cep, upper(NM_BAIRRO) b,
  nullif(replace(NR_LATITUDE,',','.'),'-1')::double la, nullif(replace(NR_LONGITUDE,',','.'),'-1')::double lo,
  DS_SITU_LOCAL_VOTACAO sit from locais where NR_TURNO='1')"""


def perfil_fecha(origem, t):
    return n(f"""with q as (select mp.m,mp.z,mp.p,sum(QT_ELEITORES::int) n from {origem} d
      join {MAPA} mp on mp.m=d.CD_MUNICIPIO::int and mp.z=d.NR_ZONA::int and mp.s=d.NR_SECAO::int group by all)
      select sum((q.n+entradas_{t}t-saidas_{t}t<>aptos_{t}t)::int) from q
      join {T} t on t.cd_municipio=q.m and t.zona=q.z and t.secao=q.p""")


conf = [  # (dimensão, conferência, casos, esperado zero?, leitura)
    ("Unicidade", "votos: chave repetida", n("select count(*) from (select 1 from votos group by NR_TURNO,CD_MUNICIPIO,NR_ZONA,NR_SECAO,NR_VOTAVEL having count(*)>1)"), True, ""),
    ("Unicidade", "detalhe: chave repetida", n("select count(*) from (select 1 from detalhe group by NR_TURNO,CD_MUNICIPIO,NR_ZONA,NR_SECAO having count(*)>1)"), True, ""),
    ("Unicidade", "locais: chave repetida", n("select count(*) from (select 1 from locais group by NR_TURNO,CD_MUNICIPIO,NR_ZONA,NR_SECAO having count(*)>1)"), True, ""),
    ("Unicidade", "perfil: linhas idênticas excedentes", n("select (select count(*) from perfil)-(select count(*) from (select distinct * from perfil))"), False, "Não apagar: são eleitores a somar (ver os testes abaixo)"),
    ("Consistência", "perfil + entradas - saídas <> aptos, com todas as linhas, 1º turno (seções)", perfil_fecha("perfil", 1), True, ""),
    ("Consistência", "perfil + entradas - saídas <> aptos, com todas as linhas, 2º turno (seções)", perfil_fecha("perfil", 2), True, ""),
    ("Consistência", "a mesma conta SEM as linhas idênticas, 1º turno (seções)", perfil_fecha("(select distinct * from perfil)", 1), False, "Prova que as linhas não são cópias indevidas"),
    ("Consistência", "detalhe: aptos <> comparecimento + abstenções", n("select count(*) from detalhe where QT_APTOS::int<>QT_COMPARECIMENTO::int+QT_ABSTENCOES::int"), True, ""),
    ("Consistência", "detalhe: comparecimento <> nominais + brancos + nulos", n("select count(*) from detalhe where QT_COMPARECIMENTO::int<>QT_VOTOS_NOMINAIS::int+QT_VOTOS_BRANCOS::int+QT_VOTOS_NULOS::int"), True, "Fecha porque os nominais incluem os 23 nulos técnicos do 1º turno"),
    ("Consistência", "perfil: biometria, deficiência ou nome social > eleitores", n("select count(*) from perfil where greatest(QT_ELEITORES_BIOMETRIA::int,QT_ELEITORES_DEFICIENCIA::int,QT_ELEITORES_NOME_SOCIAL::int)>QT_ELEITORES::int"), True, ""),
    ("Consistência", "seções com local diferente entre perfil (julho) e locais (1º turno)", n("select count(*) from (select distinct CD_MUNICIPIO::int m,NR_ZONA::int z,NR_SECAO::int s,NR_LOCAL_VOTACAO l from perfil) p join (select CD_MUNICIPIO::int m,NR_ZONA::int z,NR_SECAO::int s,NR_LOCAL_VOTACAO l from locais where NR_TURNO='1') x using(m,z,s) where p.l<>x.l"), False, "Usar o local da base de locais"),
    ("Validade", "detalhe: boletim recebido em data diferente da eleição", n("select count(*) from detalhe where left(DT_RECEBIMENTO_BU_HOR_TSE,10)<>DT_ELEICAO"), True, ""),
    ("Validade", "locais: coordenada fora do retângulo aproximado do Acre", n(f"select count(*) from {LO} where la is not null and not (la between -11.2 and -7.0 and lo between -74.1 and -66.5)"), True, "Não prova que o ponto está no endereço certo"),
    ("Validade", "locais sem coordenada (1º turno)", n(f"select count(*) from {LO} where la is null or lo is null"), False, "Só tem seção agregada; não afeta as 2.270 principais"),
    ("Validade", "locais com a mesma coordenada de outro (1º turno)", n(f"select sum(k) from (select count(*) k from {LO} where la is not null group by la,lo having count(*)>1)"), False, "Conferir antes de usar em mapas"),
    ("Validade", "locais com CEP fora do padrão 699xxxxx (1º turno)", n(f"select count(*) from {LO} where not regexp_matches(cep,'^699\\d{{5}}$')"), False, ""),
    ("Precisão", "locais com CEP terminado em 000 (1º turno)", n(f"select count(*) from {LO} where cep like '%000'"), False, "Provavelmente genérico; não indica a rua"),
    ("Precisão", "locais com bairro CENTRO, ZONA RURAL ou RURAL (1º turno)", n(f"select count(*) from {LO} where b in ('CENTRO','ZONA RURAL','RURAL')"), False, "Bairro pouco específico"),
    ("Validade", "locais com situação BLOQUEADO (1º turno)", n(f"select count(*) from {LO} where sit='BLOQUEADO'"), False, "Significado a confirmar no leia-me do TSE"),
    ("Validade", "perfil: eleitores com idade inválida", n("select sum(QT_ELEITORES::int) from perfil where CD_FAIXA_ETARIA='-3'"), False, "Parcela mínima"),
    ("Completude", "perfil: mesmo eleitor sem raça/cor, identidade, quilombola e Libras", n("select sum(QT_ELEITORES::int) from perfil where CD_RACA_COR='-1' and CD_IDENTIDADE_GENERO='-1' and CD_QUILOMBOLA='-1' and CD_INTERPRETE_LIBRAS='-1'"), False, "As quatro variáveis faltam em bloco"),
    ("Estabilidade", "seções cujo número de aptos mudou entre turnos", n(f"select count(*) from {T} where aptos_1t<>aptos_2t"), False, "Tratar na estimativa de migração"),
    ("Outlier", "seções com menos de 100 aptos (1º turno)", n(f"select count(*) from {T} where aptos_1t<100"), False, "Percentuais oscilam mais"),
    ("Outlier", "seções em que as entradas passam de 10% dos aptos (1º turno)", n(f"select count(*) from {T} where entradas_1t>0.1*aptos_1t"), False, "O perfil de julho representa menos essas seções"),
]
conf = [[d, t, k, ("OK" if k == 0 else "FALHA") if zero else "Informativo", txt] for d, t, k, zero, txt in conf]

# 3. Viés da raça/cor -------------------------------------------------------
ID = "try_cast(regexp_extract(DS_FAIXA_ETARIA,'\\d+') as int)"
FAIXA = (f"case when CD_FAIXA_ETARIA='-3' then 'inválida' when {ID}<=17 then '16-17' when {ID}<=24 then '18-24' "
         f"when {ID}<=44 then '25-44' when {ID}<=59 then '45-59' when {ID}<=69 then '60-69' else '70+' end")
vies = []
for nome, e in [("idade", FAIXA), ("gênero", "DS_GENERO"), ("escolaridade", "DS_GRAU_ESCOLARIDADE"),
                ("estado civil", "DS_ESTADO_CIVIL"), ("município", "NM_MUNICIPIO")]:
    for g, tot, inf in con.execute(f"""select {e} g, sum(QT_ELEITORES::int)::int,
        coalesce(sum(QT_ELEITORES::int) filter(where CD_RACA_COR<>'-1'),0)::int from perfil group by 1 order by 1""").fetchall():
        vies.append([nome, g, tot, inf, round(100 * inf / tot, 1)])
tot_g = sum(v[2] for v in vies if v[0] == "idade")
inf_g = sum(v[3] for v in vies if v[0] == "idade")
for v in vies:
    v += [round(100 * v[2] / tot_g, 1), round(100 * v[3] / inf_g, 1)]
secoes = con.execute(f"""select id_secao, municipio, perfil_total, perfil_total-perfil_raca_nao_informada informados,
  round(100.0*(perfil_total-perfil_raca_nao_informada)/perfil_total,1)::double pct from {T} order by pct, id_secao""").fetchall()

# 4. Classificação ----------------------------------------------------------
U, C, A, N, S = "Usar", "Com cautela", "Agrupar", "Não usar", "Sem variação"
pc = {(x[0], x[1]): 100 - x[5] for x in colunas}
tab = [c for c, *_ in con.execute(f"describe select * from {T}").fetchall()]


def zeros(c):
    return round(100 * float(um(f"select avg(({c}=0)::int) from {T}")[0]), 1)


final = []
PEQ = {"zema", "samara", "hertz", "clariana", "edmilson", "grassi", "pimenta"}
for c in tab:
    raiz, comp = c.rsplit("_", 1)[0], 100.0
    if n(f"select count(distinct {c}) from {T}") <= 1:
        d, m = S, "Um único valor nas seções do Acre; pode variar no Brasil"
    elif raiz in PEQ:
        d, m = A, f"Zero votos em {zeros(c)}% das seções; somar os sete menores na modelagem"
    elif raiz in ("cury", "renan", "caiado"):
        d, m = C, f"Zero votos em {zeros(c)}% das seções; poucos votos por seção aumentam a incerteza"
    elif c.startswith("perfil_raca_"):
        comp = round(pc["perfil", "DS_RACA_COR"], 1)
        d, m = ((C, "Usar só para medir a falta de informação; não é característica racial") if c.endswith("nao_informada")
                else (N, "Informação ausente em bloco e muito ligada à idade"))
    elif c == "perfil_idade_invalida":
        d, m = C, "Serve só para conferência: 8 eleitores no Acre"
    elif c.startswith("perfil_"):
        d, m = U, "Cadastro de julho: não mostra quem compareceu. Converter em % do perfil total"
        if c in ("perfil_ate_fundamental", "perfil_medio", "perfil_superior"):
            d, m = C, "Completa, mas pode estar desatualizada: verificar como e quando o TSE a atualiza"
    elif c in ("latitude", "longitude"):
        d, m = C, "Completa nas principais; indica o local de votação, não a residência; posição não conferida"
    elif c == "bairro":
        d, m = C, "Preenchido, mas muitas vezes genérico; indica o local, não a residência"
    elif c.startswith(("entradas_", "saidas_")):
        d, m = C, "Boa para controle; não mostra o perfil nem o voto de quem se deslocou"
    elif c in ("id_secao", "cd_municipio", "municipio", "zona", "secao", "id_local", "local"):
        d, m = U, "Identificação e agrupamento; não usar códigos como números em modelos"
    elif c == "n_agregadas":
        d, m = U, "Controle da estrutura da seção"
    else:
        d, m = U, "Total confere com a API; converter em % dos aptos e evitar redundância entre colunas"
    final.append([c, "No tabelão", comp, d, m])
for c, col, d, m in [
    ("estado civil", "DS_ESTADO_CIVIL", C, "Completa, mas pode estar desatualizada; verificar a regra de atualização"),
    ("biometria", "QT_ELEITORES_BIOMETRIA", C, "Completa; 94,5% têm biometria. Tratar como dado cadastral"),
    ("deficiência", "QT_ELEITORES_DEFICIENCIA", C, "Coluna preenchida, mas depende de registro no cadastro; 1,4% dos eleitores, valores pequenos por seção"),
    ("nome social", "QT_ELEITORES_NOME_SOCIAL", N, "Só 76 eleitores no Acre: sem sinal por seção e com risco à privacidade"),
    ("identidade de gênero", "DS_IDENTIDADE_GENERO", N, "Falta em bloco com raça/cor; o % inclui 'Prefere não informar' como resposta"),
    ("quilombola", "DS_QUILOMBOLA", N, "Falta em bloco; só 9 respostas 'sim', com risco à privacidade"),
    ("intérprete de Libras", "DS_INTERPRETE_LIBRAS", N, "Falta em bloco; poucas respostas 'sim'")]:
    final.append([c, "Fora do tabelão", round(pc["perfil", col], 1), d, m])
for c, b, col, d, m in [
    ("CEP do local", "locais", "NR_CEP", N, "Preenchido, mas 82% terminam em 000 e 30 locais estão fora do padrão do Acre"),
    ("acessibilidade da seção", "locais", "DS_SITU_SECAO_ACESSIBILIDADE", C, "Completa; descreve a seção, não os eleitores"),
    ("modelo da urna", "detalhe", "DS_MODELO_URNA", C, "Completa; é dado operacional, não do eleitor. Usar só como controle técnico"),
    ("hora de recebimento do boletim", "detalhe", "DT_RECEBIMENTO_BU_HOR_TSE", N, "Completa, mas ocorre depois da votação: não serve para explicar o voto"),
    ("tipo de transferência", "tte", "TP_TTE", C, "Completa; pode separar, por exemplo, convocados e voto em trânsito")]:
    final.append([c, "Fora do tabelão", round(pc[b, col], 1), d, m])

# 5. Saída ------------------------------------------------------------------
COR = {U: "C6E0B4", C: "FFE699", A: "BDD7EE", N: "F4B6B6", S: "D9D9D9", "FALHA": "F4B6B6", "OK": "C6E0B4"}
wb = Workbook()
wb.remove(wb.active)
for nome, cab, linhas in [
    ("variaveis", ["variável", "onde está", "% com informação na origem", "classificação", "motivo"], final),
    ("conferencias", ["dimensão", "conferência", "casos", "resultado", "leitura"], conf),
    ("raca_por_grupo", ["recorte", "grupo", "eleitores", "com raça/cor", "% com raça/cor", "% de todos os eleitores", "% dos que têm raça/cor"], vies),
    ("raca_por_secao", ["id_secao", "município", "eleitores no perfil", "com raça/cor", "% com raça/cor"], secoes),
    ("todas_as_colunas", ["base", "coluna", "peso", "total", "ausentes", "% ausente (sem 'não se aplica')", "não se aplica", "valores distintos", "situação"], colunas)]:
    ws = wb.create_sheet(nome)
    ws.append(cab)
    for l in linhas:
        ws.append(list(l))
    for i, c in enumerate(cab, 1):
        ws.cell(1, i).font = Font(bold=True)
        ws.column_dimensions[get_column_letter(i)].width = min(85, max([len(c)] + [len(str(l[i - 1])) for l in linhas]) + 2)
    for linha in ws.iter_rows(min_row=2):
        for cel in linha:
            if cel.value in COR:
                cel.fill = PatternFill("solid", fgColor=COR[cel.value])
    ws.freeze_panes, ws.auto_filter.ref = "A2", ws.dimensions
wb.save(RAIZ / "saidas" / "acre_qualidade.xlsx")


def conta(linhas, i):
    r = {}
    for l in linhas:
        r[l[i]] = r.get(l[i], 0) + 1
    return r


print("Colunas:", len(colunas), conta(colunas, 8))
print("Ausência (não se aplica excluído):", [(x[0], x[1], x[5]) for x in colunas if x[4]])
print("\nConferências:", conta(conf, 3))
for l in conf:
    print("  ", l[3], "|", l[1], "|", l[2])
print("\nTabelão:", conta([l for l in final if l[1] == "No tabelão"], 3), "| fora:", conta([l for l in final if l[1] != "No tabelão"], 3))
for k in (U, C, A, N, S):
    print("  ", k, [l[0] for l in final if l[3] == k])
raise SystemExit(1 if any(l[3] == "FALHA" for l in conf) else 0)
