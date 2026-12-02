-- Modelo relacional: eleição presidencial de 2026, 1º e 2º turnos (DuckDB).
-- id_zona  = UF-zona                      ex.: AC-9
-- id_secao = UF-município-zona-seção      ex.: AC-1392-9-70
-- id_local = UF-município-zona-local      ex.: AC-1392-9-1554
-- Município é o código do TSE sem zeros à esquerda (não é o código do IBGE).

create table turno (
  turno       integer primary key check (turno in (1, 2)),
  cd_eleicao  integer not null unique,
  dt_eleicao  date not null
);

create table municipio (
  cd_municipio integer primary key,
  uf           varchar not null,          -- inclui ZZ (exterior)
  nome         varchar not null
);

create table zona (
  id_zona varchar primary key,
  uf      varchar not null,
  nr_zona integer not null,
  unique (uf, nr_zona)
);

-- Uma zona pode atender vários municípios, e um município pode ter várias zonas.
create table municipio_zona (
  cd_municipio integer references municipio (cd_municipio),
  id_zona      varchar references zona (id_zona),
  primary key (cd_municipio, id_zona)
);

-- O cadastro do local pode mudar entre os turnos: turno faz parte da chave.
create table local_turno (
  turno        integer references turno (turno),
  id_local     varchar,
  cd_municipio integer not null,
  id_zona      varchar not null,
  nr_local     integer not null,
  nome         varchar,
  endereco     varchar,
  bairro       varchar,
  cep          varchar,
  latitude     double,                    -- nulo quando o TSE informa -1, 0 ou vazio
  longitude    double,
  primary key (turno, id_local),
  foreign key (cd_municipio, id_zona) references municipio_zona (cd_municipio, id_zona)
);

-- Identidade da seção, independente do turno.
create table secao (
  id_secao     varchar primary key,
  cd_municipio integer not null,
  id_zona      varchar not null,
  nr_secao     integer not null,
  no_cadastro  boolean not null,          -- falso: citada só nas transferências
  foreign key (cd_municipio, id_zona) references municipio_zona (cd_municipio, id_zona)
);

-- Situação da seção em cada turno. Agregada aponta para a principal, onde é apurada.
create table secao_turno (
  turno              integer references turno (turno),
  id_secao           varchar references secao (id_secao),
  id_local           varchar not null,
  tipo               varchar not null check (tipo in ('Principal', 'Agregada')),
  id_secao_principal varchar,
  eleitores_secao    integer,
  eleitores_federal  integer,
  primary key (turno, id_secao),
  foreign key (turno, id_local) references local_turno (turno, id_local),
  foreign key (turno, id_secao_principal) references secao_turno (turno, id_secao),
  check ((tipo = 'Agregada') = (id_secao_principal is not null))
);

-- Só seções principais têm apuração (regra conferida na carga; a chave sozinha não a garante).
create table apuracao (
  turno          integer,
  id_secao       varchar,
  aptos          integer not null,
  comparecimento integer not null,
  abstencoes     integer not null,
  nominais       integer not null,
  brancos        integer not null,
  nulos          integer not null,        -- coluna original do TSE; no AC, não inclui nulos técnicos
  instalada      varchar,
  anulada        varchar,
  primary key (turno, id_secao),
  foreign key (turno, id_secao) references secao_turno (turno, id_secao)
);

create table opcao_voto (
  turno      integer references turno (turno),
  nr_votavel integer,
  nome       varchar not null,
  categoria  varchar not null check (categoria in ('candidato', 'branco', 'nulo', 'nulo_tecnico')),
  primary key (turno, nr_votavel)
);

-- Brancos e nulos também estão em apuracao: use para conferir, nunca some as duas tabelas.
create table voto (
  turno      integer,
  id_secao   varchar,
  nr_votavel integer,
  votos      integer not null check (votos >= 0),
  primary key (turno, id_secao, nr_votavel),
  foreign key (turno, id_secao) references apuracao (turno, id_secao),
  foreign key (turno, nr_votavel) references opcao_voto (turno, nr_votavel)
);

-- Cadastro de julho, sem turno. Linhas com a mesma combinação são somadas na carga.
create table perfil_eleitorado (
  id_secao             varchar references secao (id_secao),
  cd_genero            integer,
  cd_estado_civil      integer,
  cd_faixa_etaria      integer,
  cd_escolaridade      integer,
  cd_raca_cor          integer,
  cd_identidade_genero integer,
  cd_quilombola        integer,
  cd_interprete_libras integer,
  eleitores            integer not null,
  com_biometria        integer not null,
  com_deficiencia      integer not null,
  com_nome_social      integer not null,
  primary key (id_secao, cd_genero, cd_estado_civil, cd_faixa_etaria, cd_escolaridade,
               cd_raca_cor, cd_identidade_genero, cd_quilombola, cd_interprete_libras)
);

-- Descrições dos códigos do perfil (ligação lógica: atributo + código).
create table dominio_perfil (
  atributo  varchar,
  codigo    integer,
  descricao varchar not null,
  primary key (atributo, codigo)
);

-- Duas ligações com secao: origem e destino. Mostra eleitores deslocados, não votos.
create table transferencia (
  turno            integer references turno (turno),
  tipo             varchar,
  id_secao_origem  varchar references secao (id_secao),
  id_secao_destino varchar references secao (id_secao),
  abrangencia      varchar not null,
  eleitores        integer not null check (eleitores > 0),
  primary key (turno, tipo, id_secao_origem, id_secao_destino)
);
