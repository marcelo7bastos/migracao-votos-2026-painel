# Modelo entidade-relacionamento: presidente 2026, 1º e 2º turnos

Esquema em SQL: `sql/modelo.sql` · Teste: `scripts/04_validar_modelo.py`

## Diagrama

```mermaid
erDiagram
  MUNICIPIO ||--|{ MUNICIPIO_ZONA : "tem"
  ZONA ||--|{ MUNICIPIO_ZONA : "atende"
  MUNICIPIO_ZONA ||--o{ SECAO : "contém"
  MUNICIPIO_ZONA ||--o{ LOCAL_TURNO : "contém"
  TURNO ||--o{ LOCAL_TURNO : "em"
  TURNO ||--o{ SECAO_TURNO : "em"
  TURNO ||--o{ OPCAO_VOTO : "em"
  TURNO ||--o{ TRANSFERENCIA : "em"
  SECAO ||--o{ SECAO_TURNO : "situação por turno"
  LOCAL_TURNO ||--o{ SECAO_TURNO : "recebe"
  SECAO_TURNO |o--o{ SECAO_TURNO : "principal de agregadas"
  SECAO_TURNO ||--o| APURACAO : "é apurada em"
  APURACAO ||--o{ VOTO : "detalha"
  OPCAO_VOTO ||--o{ VOTO : "recebe"
  SECAO ||--o{ PERFIL_ELEITORADO : "tem perfil"
  DOMINIO_PERFIL }o..o{ PERFIL_ELEITORADO : "descreve códigos"
  SECAO ||--o{ TRANSFERENCIA : "origem"
  SECAO ||--o{ TRANSFERENCIA : "destino"

  TURNO {
    int turno PK
    int cd_eleicao UK
    date dt_eleicao
  }
  MUNICIPIO {
    int cd_municipio PK
    string uf
    string nome
  }
  ZONA {
    string id_zona PK
    string uf
    int nr_zona
  }
  MUNICIPIO_ZONA {
    int cd_municipio PK, FK
    string id_zona PK, FK
  }
  LOCAL_TURNO {
    int turno PK, FK
    string id_local PK
    int cd_municipio FK
    string id_zona FK
    int nr_local
    string nome
    string endereco
    string bairro
    string cep
    double latitude
    double longitude
  }
  SECAO {
    string id_secao PK
    int cd_municipio FK
    string id_zona FK
    int nr_secao
    boolean no_cadastro
  }
  SECAO_TURNO {
    int turno PK, FK
    string id_secao PK, FK
    string id_local FK
    string tipo
    string id_secao_principal FK
    int eleitores_secao
    int eleitores_federal
  }
  APURACAO {
    int turno PK, FK
    string id_secao PK, FK
    int aptos
    int comparecimento
    int abstencoes
    int nominais
    int brancos
    int nulos
    string instalada
    string anulada
  }
  OPCAO_VOTO {
    int turno PK, FK
    int nr_votavel PK
    string nome
    string categoria
  }
  VOTO {
    int turno PK, FK
    string id_secao PK, FK
    int nr_votavel PK, FK
    int votos
  }
  PERFIL_ELEITORADO {
    string id_secao PK, FK
    int cd_genero PK
    int cd_estado_civil PK
    int cd_faixa_etaria PK
    int cd_escolaridade PK
    int cd_raca_cor PK
    int cd_identidade_genero PK
    int cd_quilombola PK
    int cd_interprete_libras PK
    int eleitores
    int com_biometria
    int com_deficiencia
    int com_nome_social
  }
  DOMINIO_PERFIL {
    string atributo PK
    int codigo PK
    string descricao
  }
  TRANSFERENCIA {
    int turno PK, FK
    string tipo PK
    string id_secao_origem PK, FK
    string id_secao_destino PK, FK
    string abrangencia
    int eleitores
  }
```

Leitura: `||` = exatamente um; `o|` = zero ou um; `|{` = um ou mais; `o{` = zero ou mais.
Linha pontilhada = ligação lógica, sem chave estrangeira no banco.

## Entidades

| Entidade | Uma linha representa | Arquivo do TSE |
|---|---|---|
| TURNO | um turno | locais (o código da eleição, 6257 ou 6258, é fixado na carga) |
| MUNICIPIO | um município ou localidade no exterior (UF ZZ) | locais |
| ZONA | uma zona eleitoral de uma UF | locais |
| MUNICIPIO_ZONA | um município atendido por uma zona | locais |
| LOCAL_TURNO | um local de votação em um turno | locais |
| SECAO | uma seção, sem considerar o turno | locais e transferências |
| SECAO_TURNO | a situação de uma seção em um turno | locais |
| APURACAO | a apuração de uma seção principal em um turno | detalhe |
| OPCAO_VOTO | uma opção de voto em um turno | votos e API (categoria) |
| VOTO | os votos de uma opção em uma seção e um turno | votos |
| PERFIL_ELEITORADO | uma combinação de características em uma seção | perfil |
| DOMINIO_PERFIL | a descrição de um código do perfil | perfil |
| TRANSFERENCIA | eleitores deslocados entre duas seções, por turno e tipo | transferências |

## Identificadores

| Campo | Composição | Exemplo |
|---|---|---|
| `id_zona` | UF-zona | `AC-9` |
| `id_secao` | UF-município-zona-seção | `AC-1392-9-70` |
| `id_local` | UF-município-zona-local | `AC-1392-9-1554` |

O município usa o código do TSE, sem zeros à esquerda. **Não é o código do IBGE**; para incluir dados do IBGE, será preciso uma tabela de correspondência.

## Decisões e evidências

| Decisão | Evidência | Alcance |
|---|---|---|
| Município e zona têm relação N:N | 1.639 das 2.641 zonas atendem mais de um município; 190 dos 5.757 municípios (incluindo localidades no exterior) têm mais de uma zona | Nacional |
| A chave do local inclui município e zona | Só com município e número do local, 26 das 646 chaves representam locais diferentes | Acre |
| O local depende do turno | Entre turnos, mudam o nome em 108 chaves de local, o endereço em 131, o CEP em 24 e o bairro em 2; com o turno na chave, não há conflitos. Além disso, 431 seções mudam de local | Nacional |
| Seção agregada aponta para a principal | As 17.931 agregadas de cada turno têm uma principal válida; tipo e principal não mudam entre turnos | Nacional |
| Só seções principais têm apuração | 2.270 de 2.270 em cada turno | Acre |
| SECAO é separada de SECAO_TURNO | 39 seções citadas nas transferências não estão no cadastro | Nacional |
| As linhas do perfil são somadas | 1.643 combinações se repetem; a carga passa de 380.863 para 379.169 linhas sem mudar o total de eleitores | Acre |
| A chave da transferência não inclui abrangência | Não há repetições com turno, tipo, origem e destino | Nacional |
| OPCAO_VOTO tem categoria | A opção 28 (1º turno) é nulo técnico no Acre: 23 votos, iguais ao `vnt` da API | Acre |

## Cuidados nas consultas

1. **Não junte VOTO, PERFIL_ELEITORADO e TRANSFERENCIA diretamente.** Cada seção tem várias linhas em cada uma, e a junção multiplicaria votos e eleitores. Primeiro, resuma cada tabela por seção (e por turno, quando houver).
2. **Some as agregadas à principal.** Para comparar perfil ou transferências com a apuração, use `coalesce(id_secao_principal, id_secao)`. O perfil não tem turno: escolha um turno em SECAO_TURNO antes da junção.
3. **Não some brancos e nulos de APURACAO e VOTO.** Eles aparecem nas duas para conferência. No Acre, `APURACAO.nulos` não inclui os nulos técnicos.
4. **Opção sem voto pode não ter linha em VOTO.** Ao comparar opções, trate a ausência como zero.
5. **O perfil é o cadastro de julho.** Não mostra quem compareceu nem em quem votou.
6. **TRANSFERENCIA mostra eleitores deslocados, não migração de votos.** A migração será estimada em tabelas separadas, para não misturar dado oficial e estimativa.

## Pendências

- **Santarém (PA):** 39 seções das zonas 20 (21) e 83 (18) não estão no cadastro de locais. Aparecem em 270 linhas de transferência (274 eleitores). A causa não foi identificada. As linhas foram mantidas, e as seções têm `no_cadastro = false`.
- **Apuração, votos e perfil:** validados só no Acre. Outros estados podem ter situações ainda não vistas, como seções não instaladas ou anuladas.
- **Coordenadas:** 1.299 locais estão sem coordenadas (valor ausente, 0 ou -1) em pelo menos um turno. Na carga, ficam nulas. A posição das demais não foi conferida.

## O que o teste carrega

O teste roda em memória, com as chaves e ligações ativas, e **não grava o banco**. Estrutura e transferências são nacionais; apuração, votos e perfil são só do Acre.

| Tabela | Linhas | Alcance |
|---|---:|---|
| turno | 2 | Nacional |
| municipio | 5.757 | Nacional |
| zona | 2.641 | Nacional |
| municipio_zona | 6.292 | Nacional |
| local_turno | 191.116 | Nacional |
| secao | 517.218 | Nacional |
| secao_turno | 1.034.358 | Nacional |
| transferencia | 1.154.903 | Nacional |
| apuracao | 4.540 | Acre |
| opcao_voto | 19 | Acre |
| voto | 24.842 | Acre |
| perfil_eleitorado | 379.169 | Acre |
| dominio_perfil | 54 | Acre |
