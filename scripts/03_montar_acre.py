"""Monta a base do Acre (Parquet + Excel) e a confere com os totais da API do TSE."""
import csv, io, json, zipfile
from pathlib import Path
import duckdb
from openpyxl import Workbook

RAIZ = Path(__file__).resolve().parents[1]
BRUTO, TRAT = RAIZ / "dados" / "bruto", RAIZ / "dados" / "tratado"
man = json.loads((BRUTO / "manifesto.json").read_text("utf-8"))
UF = "AC"


def arq(base):
    return RAIZ / man[base]["arquivo"].replace("\\", "/")


def filtrar(base, fim, manter):
    """Copia para CSV UTF-8 só as linhas do Acre, sem alterar os valores."""
    saida, n = TRAT / f"_{base}_ac.csv", 0
    with zipfile.ZipFile(arq(base)) as z:
        nome = next(x for x in z.namelist() if x.endswith(fim))
        with z.open(nome) as f, open(saida, "w", encoding="utf-8", newline="") as s:
            r = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""), delimiter=";")
            w = csv.writer(s, delimiter=";", quoting=csv.QUOTE_ALL)
            cab = next(r)
            w.writerow(cab)
            ix = {c: i for i, c in enumerate(cab)}
            for l in r:
                if len(l) != len(cab):
                    raise ValueError(f"{base}: linha com {len(l)} colunas")
                if manter(l, ix):
                    w.writerow(l)
                    n += 1
    print(f"{base}: {n} linhas do Acre", flush=True)
    return saida


con = duckdb.connect()


def da_uf(l, i):
    return l[i["SG_UF"]] == UF


def tte_da_uf(l, i):
    return UF in (l[i["SG_UF_ORIGEM"]], l[i["SG_UF_DESTINO"]])


for base, fim, f in [("votos", "_BR.csv", da_uf), ("detalhe", "_BR.csv", da_uf),
                     ("locais", "_AC.csv", da_uf), ("perfil", "_AC.csv", da_uf),
                     ("tte", ".csv", tte_da_uf)]:
    p = filtrar(base, fim, f)
    con.execute(f"""create table r_{base} as select * from read_csv('{p.as_posix()}',
        delim=';', header=true, all_varchar=true, quote='"', escape='"')""")
    p.unlink()

# Chave: UF + município (inteiro, sem zeros à esquerda) + zona + seção + turno.
K = "SG_UF uf, CD_MUNICIPIO::int cd_municipio, NR_ZONA::int zona, NR_SECAO::int secao"
con.execute(f"""
create table votos as select NR_TURNO::int turno, {K}, NM_MUNICIPIO municipio,
  NR_VOTAVEL::int nr_votavel, NM_VOTAVEL nm_votavel, QT_VOTOS::int votos
  from r_votos where CD_CARGO='1';
create table secoes as select NR_TURNO::int turno, {K}, NM_MUNICIPIO municipio,
  QT_APTOS::int aptos, QT_COMPARECIMENTO::int comparecimento, QT_ABSTENCOES::int abstencoes,
  QT_VOTOS_NOMINAIS::int nominais, QT_VOTOS_BRANCOS::int brancos, QT_VOTOS_NULOS::int nulos,
  ST_SECAO_INSTALADA instalada, ST_SECAO_ANULADA anulada, DS_ORIGEM_VOTO origem_voto,
  NR_LOCAL_VOTACAO::int nr_local from r_detalhe where CD_CARGO='1';
create table locais as select NR_TURNO::int turno, {K}, NM_MUNICIPIO municipio,
  DS_TIPO_SECAO_AGREGADA tipo_secao, NR_SECAO_PRINCIPAL::int secao_principal,
  NR_LOCAL_VOTACAO::int nr_local, NM_LOCAL_VOTACAO nm_local, DS_ENDERECO endereco,
  NM_BAIRRO bairro, NR_CEP cep, replace(NR_LATITUDE,',','.')::double latitude,
  replace(NR_LONGITUDE,',','.')::double longitude, QT_ELEITOR_SECAO::int eleitores_secao,
  QT_ELEITOR_ELEICAO_FEDERAL::int eleitores_federal from r_locais;
create table perfil as select {K}, DS_GENERO genero, DS_ESTADO_CIVIL estado_civil,
  DS_FAIXA_ETARIA faixa_etaria, DS_GRAU_ESCOLARIDADE escolaridade, DS_RACA_COR raca_cor,
  sum(QT_ELEITORES::int)::int eleitores from r_perfil group by all;
create table tte as select NR_TURNO::int turno, TP_TTE tipo, TP_ABRANGENCIA_TTE abrangencia,
  SG_UF_ORIGEM uf_origem, CD_MUNICIPIO_ORIGEM::int cd_municipio_origem,
  NR_ZONA_ORIGEM::int zona_origem, NR_SECAO_ORIGEM::int secao_origem,
  SG_UF_DESTINO uf_destino, CD_MUNICIPIO_DESTINO::int cd_municipio_destino,
  NR_ZONA_DESTINO::int zona_destino, NR_SECAO_DESTINO::int secao_destino,
  QT_ELEITOR::int eleitores from r_tte;
""")
for t in ("votos", "secoes", "locais", "perfil", "tte"):
    con.execute(f"copy {t} to '{(TRAT / f'ac_{t}.parquet').as_posix()}' (format parquet)")


def q(s):
    return con.execute(s).fetchall()


def mostra(titulo, s):
    c = con.execute(s)
    print("\n--", titulo, "\n  ", [d[0] for d in c.description])
    for l in c.fetchall():
        print("  ", tuple(int(x) if type(x).__name__ == "Decimal" else x for x in l))


def achar(o):
    if isinstance(o, dict):
        if "vap" in o and "n" in o and "nm" in o:
            yield int(o["n"]), int(o["vap"])
        for v in o.values():
            yield from achar(v)
    elif isinstance(o, list):
        for v in o:
            yield from achar(v)


# 1. Totais x API
print("\n== TOTAIS x API")
conf = []
con.execute("create table candidatos(turno int, nr int)")
for t in (1, 2):
    d = json.loads(arq(f"api_{t}t").read_text("utf-8"))
    ap, co, ab, br, nu = q(f"""select sum(aptos), sum(comparecimento), sum(abstencoes),
        sum(brancos), sum(nulos) from secoes where turno={t}""")[0]
    api = dict(achar(d["carg"]))
    # Voto em número que não está entre os candidatos da API é nulo técnico (v.vnt), não "outros".
    con.executemany("insert into candidatos values (?, ?)", [(t, n) for n in api])
    tec = int(q(f"""select coalesce(sum(votos),0) from votos where turno={t} and nr_votavel not in (95,96)
        and nr_votavel not in (select nr from candidatos where turno={t})""")[0][0])
    pares = [("nulos técnicos", tec, d["v"]["vnt"]), ("aptos", ap, d["e"]["te"]), ("comparecimento", co, d["e"]["c"]),
             ("abstenções", ab, d["e"]["a"]), ("brancos", br, d["v"]["vb"]),
             ("nulos (total, com técnicos)", nu + tec, d["v"]["tvn"])]
    soma = dict(q(f"select nr_votavel, sum(votos) from votos where turno={t} group by 1"))
    print("turno", t, "| opções na base fora da API:", {k: int(v) for k, v in soma.items() if k not in api})
    pares += [(f"candidato {n}", soma.get(n, 0), v) for n, v in sorted(api.items())]
    for nome, b, a in pares:
        b, a = int(b), int(a)
        conf.append((t, nome, b, a, b - a))
        print("  ", t, nome, b, a, "OK" if a == b else f"DIFERENÇA {b - a}")

# 2. Estrutura e junções
CH = "uf,cd_municipio,zona,secao"
mostra("chaves duplicadas", f"""
 select 'votos' base, count(*) n from (select 1 from votos group by turno,{CH},nr_votavel having count(*)>1)
 union all select 'secoes', count(*) from (select 1 from secoes group by turno,{CH} having count(*)>1)
 union all select 'locais', count(*) from (select 1 from locais group by turno,{CH} having count(*)>1)""")
mostra("linhas", " union all ".join(f"select '{t}' base, count(*) n from {t}"
       for t in ("votos", "secoes", "locais", "perfil", "tte")))
mostra("seções por turno", """select turno, count(*) n, sum((instalada='Sim')::int) instaladas,
 sum((anulada='Sim')::int) anuladas from secoes group by 1 order by 1""")
mostra("seções só em um turno", f"""select turno, count(*) n from secoes s where not exists (
 select 1 from secoes b where b.turno<>s.turno and b.uf=s.uf and b.cd_municipio=s.cd_municipio
 and b.zona=s.zona and b.secao=s.secao) group by 1""")
mostra("soma dos votos x comparecimento", f"""select s.turno, count(*) secoes,
 sum((s.comparecimento<>coalesce(v.n,0))::int) diferentes from secoes s
 left join (select turno,{CH},sum(votos) n from votos group by all) v using(turno,{CH}) group by 1 order by 1""")
mostra("aptos e local nos dois turnos", f"""select count(*) pares, sum((a.aptos<>b.aptos)::int) aptos_mudou,
 sum(abs(a.aptos-b.aptos)) soma_abs, max(abs(a.aptos-b.aptos)) maior,
 sum((a.nr_local<>b.nr_local)::int) local_mudou
 from secoes a join secoes b using({CH}) where a.turno=1 and b.turno=2""")
mostra("tipo de seção", """select turno, tipo_secao, count(*) n, sum(eleitores_federal) eleitores
 from locais group by 1,2 order by 1,2""")
mostra("agregação entre turnos", f"""select count(*) pares,
 sum((a.tipo_secao<>b.tipo_secao or a.secao_principal<>b.secao_principal)::int) mudou
 from locais a join locais b using({CH}) where a.turno=1 and b.turno=2""")
mostra("apuração x locais", f"""select s.turno, count(*) n, sum((l.nr_local is null)::int) sem_local,
 sum((l.latitude is null or l.latitude in (-1,0))::int) sem_coordenada
 from secoes s left join locais l using(turno,{CH}) group by 1 order by 1""")
mostra("aptos x locais (agregadas somadas à principal)", f"""with g as (select turno,uf,cd_municipio,zona,
 case when l.secao_principal>0 then l.secao_principal else l.secao end as secao,
 sum(eleitores_federal) e from locais l group by all)
 select s.turno, count(*) n, sum((g.e is null)::int) sem_par, sum((g.e<>s.aptos)::int) diferentes
 from secoes s left join g using(turno,{CH}) group by 1 order by 1""")
mostra("apuração x perfil", f"""select s.turno, count(*) n, sum((p.n is null)::int) sem_perfil,
 sum((p.n<>s.aptos)::int) total_diferente, sum(abs(p.n-s.aptos)) soma_abs from secoes s
 left join (select {CH},sum(eleitores) n from perfil group by all) p using({CH}) group by 1 order by 1""")
mostra("apuração x perfil (agregadas somadas à principal)", f"""with m as (select distinct {CH},
 case when l.secao_principal>0 then l.secao_principal else l.secao end as principal from locais l where turno=1),
 g as (select p.uf,p.cd_municipio,p.zona,coalesce(m.principal,p.secao) as secao,sum(p.eleitores) n
 from perfil p left join m using({CH}) group by all)
 select s.turno, count(*) n, sum((g.n is null)::int) sem_par, sum((g.n<>s.aptos)::int) diferentes,
 sum(abs(g.n-s.aptos)) soma_abs, sum(g.n) perfil, sum(s.aptos) aptos
 from secoes s left join g using({CH}) group by 1 order by 1""")
mostra("seções do perfil sem apuração própria", f"""select count(*) n from (
 select distinct {CH} from perfil except select distinct {CH} from secoes)""")
mostra("raça/cor no perfil (eleitores)", "select raca_cor, sum(eleitores) n from perfil group by 1 order by 2 desc")
mostra("transferências", """select turno, case when uf_origem='AC' and uf_destino='AC' then 'dentro do AC'
 when uf_origem='AC' then 'saiu do AC' else 'veio ao AC' end fluxo, sum(eleitores) n
 from tte group by all order by 1,2""")

# 3. Balanço por seção e município
D = ["lula", "flavio", "outros", "brancos", "nulos", "abstencoes"]
con.execute(f"""
create table base as with v as (select turno,{CH},
   sum(votos) filter(where nr_votavel=13) lula, sum(votos) filter(where nr_votavel=22) flavio,
   sum(votos) filter(where nr_votavel not in (13,22,95,96) and c.nr is not null) outros,
   sum(votos) filter(where nr_votavel not in (95,96) and c.nr is null) tecnicos
   from votos x left join (select turno t, nr from candidatos) c on c.t=x.turno and c.nr=x.nr_votavel group by all)
 select s.* replace (s.nulos+coalesce(v.tecnicos,0)::int as nulos), coalesce(v.tecnicos,0)::int nulos_tecnicos, coalesce(v.lula,0)::int lula, coalesce(v.flavio,0)::int flavio,
   coalesce(v.outros,0)::int outros from secoes s left join v using(turno,{CH});
create table balanco as select {CH}, a.municipio, a.aptos aptos_1t, b.aptos aptos_2t,
 {', '.join(f'a.{c} {c}_1t, b.{c} {c}_2t, b.{c}-a.{c} dif_{c}' for c in D)}
 from base a join base b using({CH}) where a.turno=1 and b.turno=2 order by {CH};
""")
con.execute(f"copy balanco to '{(TRAT / 'ac_balanco_secao.parquet').as_posix()}' (format parquet)")
mostra("diferenças no Acre", "select count(*) secoes, " + ", ".join(f"sum(dif_{c}) {c}" for c in D)
       + ", sum(aptos_2t-aptos_1t) aptos from balanco")
mostra("seções em que a conta não fecha", "select count(*) n from balanco where "
       + "+".join(f"dif_{c}" for c in D) + " <> aptos_2t-aptos_1t")

MUN = ("select cd_municipio, municipio, count(*) secoes, sum(aptos_1t) aptos_1t, sum(aptos_2t) aptos_2t, "
       + ", ".join(f"sum({c}_1t) {c}_1t, sum({c}_2t) {c}_2t, sum(dif_{c}) dif_{c}" for c in D)
       + " from balanco group by 1,2 order by 2")
wb = Workbook()
wb.remove(wb.active)
for nome, sql in [("municipios", MUN), ("secoes", "select * from balanco")]:
    c = con.execute(sql)
    ws = wb.create_sheet(nome)
    ws.append([d[0] for d in c.description])
    for l in c.fetchall():
        ws.append([x if isinstance(x, str) else int(x) for x in l])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
ws = wb.create_sheet("conferencia")
ws.append(["turno", "item", "base", "API TSE", "diferença"])
for l in conf:
    ws.append(list(l))
wb.save(RAIZ / "saidas" / "acre_balanco.xlsx")
print("\nArquivos gravados.")
