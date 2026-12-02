"""Testa sql/modelo.sql em memória, com chaves e ligações ativas.

Nacional: turno, município, zona, local, seção e transferências.
Acre: apuração, votos e perfil. Qualquer violação interrompe o script; nada é gravado.
"""
import csv, io, json, tempfile, zipfile
from pathlib import Path
import duckdb

RAIZ = Path(__file__).resolve().parents[1]
man = json.loads((RAIZ / "dados/bruto/manifesto.json").read_text("utf-8"))
con = duckdb.connect()
con.execute((RAIZ / "sql/modelo.sql").read_text("utf-8"))


def arq(b):
    return RAIZ / man[b]["arquivo"].replace("\\", "/")


def bruto(base, fim, cols, uf=None):
    """Carrega em r_<base> só as colunas usadas, como texto."""
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "x.csv"
        with zipfile.ZipFile(arq(base)) as z:
            nome = next(n for n in z.namelist() if n.endswith(fim))
            with z.open(nome) as f, open(p, "w", encoding="utf-8", newline="") as s:
                r = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""), delimiter=";")
                cab = next(r)
                ix = [cab.index(c) for c in cols]
                iuf = cab.index("SG_UF") if uf else None
                w = csv.writer(s, quoting=csv.QUOTE_ALL)
                w.writerow(cols)
                w.writerows([l[i] for i in ix] for l in r if uf is None or l[iuf] == uf)
        con.execute(f"""create temp table r_{base} as select * from read_csv('{p.as_posix()}',
            header=true, all_varchar=true, delim=',', quote='"', escape='"')""")


def um(s):
    return con.execute(s).fetchone()


bruto("locais", "_BRASIL.csv", """NR_TURNO DT_ELEICAO SG_UF CD_MUNICIPIO NM_MUNICIPIO NR_ZONA NR_SECAO
 DS_TIPO_SECAO_AGREGADA NR_SECAO_PRINCIPAL NR_LOCAL_VOTACAO NM_LOCAL_VOTACAO DS_ENDERECO NM_BAIRRO NR_CEP
 NR_LATITUDE NR_LONGITUDE QT_ELEITOR_SECAO QT_ELEITOR_ELEICAO_FEDERAL""".split())
bruto("tte", ".csv", """NR_TURNO TP_TTE TP_ABRANGENCIA_TTE SG_UF_ORIGEM CD_MUNICIPIO_ORIGEM NR_ZONA_ORIGEM
 NR_SECAO_ORIGEM SG_UF_DESTINO CD_MUNICIPIO_DESTINO NR_ZONA_DESTINO NR_SECAO_DESTINO QT_ELEITOR""".split())
CHAVE = "SG_UF CD_MUNICIPIO NR_ZONA NR_SECAO".split()
bruto("detalhe", "_BR.csv", ["NR_TURNO", *CHAVE, "CD_CARGO", "QT_APTOS", "QT_COMPARECIMENTO", "QT_ABSTENCOES",
      "QT_VOTOS_NOMINAIS", "QT_VOTOS_BRANCOS", "QT_VOTOS_NULOS", "ST_SECAO_INSTALADA", "ST_SECAO_ANULADA"], "AC")
bruto("votos", "_BR.csv", ["NR_TURNO", *CHAVE, "CD_CARGO", "NR_VOTAVEL", "NM_VOTAVEL", "QT_VOTOS"], "AC")
ATR = {"CD_GENERO": "DS_GENERO", "CD_ESTADO_CIVIL": "DS_ESTADO_CIVIL", "CD_FAIXA_ETARIA": "DS_FAIXA_ETARIA",
       "CD_GRAU_ESCOLARIDADE": "DS_GRAU_ESCOLARIDADE", "CD_RACA_COR": "DS_RACA_COR",
       "CD_IDENTIDADE_GENERO": "DS_IDENTIDADE_GENERO", "CD_QUILOMBOLA": "DS_QUILOMBOLA",
       "CD_INTERPRETE_LIBRAS": "DS_INTERPRETE_LIBRAS"}
QT = ["QT_ELEITORES", "QT_ELEITORES_BIOMETRIA", "QT_ELEITORES_DEFICIENCIA", "QT_ELEITORES_NOME_SOCIAL"]
bruto("perfil", "_AC.csv", [*CHAVE, *ATR, *ATR.values(), *QT], "AC")


def ident(num, sufixo=""):
    return (f"concat_ws('-', SG_UF{sufixo}, CD_MUNICIPIO{sufixo}::int, NR_ZONA{sufixo}::int, {num}::int)")


ZONA = "concat_ws('-', SG_UF, NR_ZONA::int)"
IDS, IDL = ident("NR_SECAO"), ident("NR_LOCAL_VOTACAO")
ORI, DES = ident("NR_SECAO_ORIGEM", "_ORIGEM"), ident("NR_SECAO_DESTINO", "_DESTINO")


def coord(c):
    return f"case when {c} in ('-1','0','') then null else replace({c},',','.')::double end"


# Estrutura nacional
con.execute("""insert into turno select distinct NR_TURNO::int,
  case NR_TURNO when '1' then 6257 else 6258 end, strptime(DT_ELEICAO,'%d/%m/%Y')::date from r_locais""")
con.execute("insert into municipio select distinct CD_MUNICIPIO::int, SG_UF, NM_MUNICIPIO from r_locais")
con.execute(f"insert into zona select distinct {ZONA}, SG_UF, NR_ZONA::int from r_locais")
con.execute(f"insert into municipio_zona select distinct CD_MUNICIPIO::int, {ZONA} from r_locais")
con.execute(f"""insert into local_turno select distinct NR_TURNO::int, {IDL}, CD_MUNICIPIO::int, {ZONA},
  NR_LOCAL_VOTACAO::int, NM_LOCAL_VOTACAO, DS_ENDERECO, NM_BAIRRO, NR_CEP,
  {coord('NR_LATITUDE')}, {coord('NR_LONGITUDE')} from r_locais""")
con.execute(f"insert into secao select distinct {IDS}, CD_MUNICIPIO::int, {ZONA}, NR_SECAO::int, true from r_locais")
for s, i in (("_ORIGEM", ORI), ("_DESTINO", DES)):
    con.execute(f"""insert into secao select distinct {i}, CD_MUNICIPIO{s}::int,
      concat_ws('-', SG_UF{s}, NR_ZONA{s}::int), NR_SECAO{s}::int, false
      from r_tte where {i} not in (select id_secao from secao)""")
# Principais antes das agregadas, por causa da ligação da tabela com ela mesma.
for tipo, pri in (("Principal", "null"), ("Agregada", ident("NR_SECAO_PRINCIPAL"))):
    con.execute(f"""insert into secao_turno select NR_TURNO::int, {IDS}, {IDL}, DS_TIPO_SECAO_AGREGADA, {pri},
      QT_ELEITOR_SECAO::int, QT_ELEITOR_ELEICAO_FEDERAL::int from r_locais where DS_TIPO_SECAO_AGREGADA='{tipo}'""")
con.execute(f"""insert into transferencia select NR_TURNO::int, TP_TTE, {ORI}, {DES}, TP_ABRANGENCIA_TTE,
  QT_ELEITOR::int from r_tte""")

# Acre
con.execute(f"""insert into apuracao select NR_TURNO::int, {IDS}, QT_APTOS::int, QT_COMPARECIMENTO::int,
  QT_ABSTENCOES::int, QT_VOTOS_NOMINAIS::int, QT_VOTOS_BRANCOS::int, QT_VOTOS_NULOS::int,
  ST_SECAO_INSTALADA, ST_SECAO_ANULADA from r_detalhe where CD_CARGO='1'""")


def achar(o):
    if isinstance(o, dict):
        if "vap" in o and "n" in o and "nm" in o:
            yield int(o["n"])
        for v in o.values():
            yield from achar(v)
    elif isinstance(o, list):
        for v in o:
            yield from achar(v)


for t in (1, 2):
    cands = ",".join(map(str, set(achar(json.loads(arq(f"api_{t}t").read_text("utf-8"))["carg"]))))
    con.execute(f"""insert into opcao_voto select distinct NR_TURNO::int, NR_VOTAVEL::int, NM_VOTAVEL,
      case when NR_VOTAVEL='95' then 'branco' when NR_VOTAVEL='96' then 'nulo'
           when NR_VOTAVEL::int in ({cands}) then 'candidato' else 'nulo_tecnico' end
      from r_votos where CD_CARGO='1' and NR_TURNO='{t}'""")
con.execute(f"""insert into voto select NR_TURNO::int, {IDS}, NR_VOTAVEL::int, QT_VOTOS::int
  from r_votos where CD_CARGO='1'""")
con.execute(f"""insert into perfil_eleitorado select {IDS}, {', '.join(f'{c}::int' for c in ATR)},
  {', '.join(f'sum({q}::int)::int' for q in QT)} from r_perfil group by all""")
for c, d in ATR.items():
    con.execute(f"insert into dominio_perfil select distinct '{c.lower()}', {c}::int, {d} from r_perfil")

print("Carga concluída sem violar chaves nem ligações.\n")
for (t,) in con.execute("select table_name from duckdb_tables() where not temporary order by table_name").fetchall():
    print(f"{t:20}{um(f'select count(*) from {t}')[0]:>10}")

TESTES = {
    "seções principais por turno = 499.248": ("select min(n)=499248 and max(n)=499248 from (select count(*) n from secao_turno where tipo='Principal' group by turno)"),
    "eleitores por turno = 158.745.502": "select min(n)=158745502 and max(n)=158745502 from (select sum(eleitores_federal) n from secao_turno group by turno)",
    "nenhuma linha de transferência perdida": "select (select count(*) from r_tte)=(select count(*) from transferencia)",
    "eleitores transferidos preservados": "select (select sum(QT_ELEITOR::int) from r_tte)=(select sum(eleitores) from transferencia)",
    "principal de agregada é sempre Principal": "select count(*)=0 from secao_turno a join secao_turno p on p.turno=a.turno and p.id_secao=a.id_secao_principal where p.tipo<>'Principal'",
    "AC: só principais têm apuração": "select count(*)=0 from apuracao join secao_turno using(turno,id_secao) where tipo<>'Principal'",
    "AC: toda principal tem apuração": "select count(*)=0 from secao_turno s join secao using(id_secao) where id_zona like 'AC-%' and tipo='Principal' and not exists (select 1 from apuracao a where a.turno=s.turno and a.id_secao=s.id_secao)",
    "AC: votos da seção = comparecimento": "select count(*)=0 from (select a.comparecimento c, sum(v.votos) n from apuracao a join voto v using(turno,id_secao) group by a.turno,a.id_secao,a.comparecimento) where c<>n",
    "AC: perfil soma igual ao original": "select (select sum(QT_ELEITORES::int) from r_perfil)=(select sum(eleitores) from perfil_eleitorado)",
}
print()
falhas = 0
for nome, sql in TESTES.items():
    ok = bool(um(sql)[0])
    falhas += not ok
    print("OK   " if ok else "FALHA", nome)

print("\nSeções fora do cadastro:", con.execute("""select m.nome, m.uf, s.id_zona, count(*) from secao s
  join municipio m using(cd_municipio) where not no_cadastro group by all order by all""").fetchall())
print("Transferências que as citam (linhas, eleitores):", um("""select count(*), sum(eleitores) from transferencia
  where id_secao_origem in (select id_secao from secao where not no_cadastro)
     or id_secao_destino in (select id_secao from secao where not no_cadastro)"""))
print("Nulos técnicos no AC:", con.execute("select turno,nr_votavel,nome from opcao_voto where categoria='nulo_tecnico'").fetchall())
raise SystemExit(1 if falhas else 0)
