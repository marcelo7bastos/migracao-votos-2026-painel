# Qualidade dos dados: perfil_ES

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_ES.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:25:47+00:00 |
| SHA-256 registrado no download | 963fbe0a3e52a9e5b6a9fb594a83024e79679c96aee13a35ba5d0004ac2dbb9a |
| Tamanho do ZIP | 50,4 MB |
| Analisado em | 2026-12-01T19:00:16 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_ES.csv (1 CSV(s) no ZIP) |
| Linhas | 1.775.846 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 2.990.490 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 18 | CD_MUNICIPIO, NM_MUNICIPIO, NR_ZONA, NR_SECAO, NR_LOCAL_VOTACAO, NM_LOCAL_VOTACAO, CD_GENERO, DS_GENERO, CD_ESTADO_CIVIL, DS_ESTADO_CIVIL, CD_FAIXA_ETARIA, DS_FAIXA_ETARIA, CD_GRAU_ESCOLARIDADE, DS_GRAU_ESCOLARIDADE, QT_ELEITORES, QT_ELEITORES_BIOMETRIA, QT_ELEITORES_DEFICIENCIA, QT_ELEITORES_NOME_SOCIAL |
| Não usar | 8 | CD_RACA_COR, DS_RACA_COR, CD_IDENTIDADE_GENERO, DS_IDENTIDADE_GENERO, CD_QUILOMBOLA, DS_QUILOMBOLA, CD_INTERPRETE_LIBRAS, DS_INTERPRETE_LIBRAS |
| Sem variação | 2 | AA_ELEICAO, SG_UF |
| Técnica | 2 | DT_GERACAO, HH_GERACAO |

## Conferências

**ERRO:** deveria ter zero casos. **ATENÇÃO:** precisa ser avaliado, mas não é necessariamente um erro.

| Conferência | Casos | Resultado |
|---|---|---|
| Diferença entre linhas do texto e registros lidos (pode vir de quebra de linha dentro de um campo) | 0 | OK |
| Quantidades inválidas ou negativas | 0 | OK |
| Linhas sem eleitores | 0 | OK |
| Biometria, deficiência ou nome social maior que o total de eleitores | 0 | OK |
| Linhas de UF diferente da indicada no arquivo | 0 | OK |
| Eleitores com idade inválida | 33 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 2.259.178 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 5.927 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | ES | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 78 |  | 56006 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 78 |  | AFONSO CLÁUDIO | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 50 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 933 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 181 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 1.755 |  | ACADEMIA MSPORTS | Pode usar |
| CD_GENERO | 526 | 0,02% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 526 | 0,02% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 856 | 0,03% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 856 | 0,03% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 33 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 33 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 721 | 0,02% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 721 | 0,02% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 2.259.180 | 75,55% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 2.259.180 | 75,55% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 2.259.178 | 75,55% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 2.259.178 | 75,55% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 2.259.179 | 75,55% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 2.259.179 | 75,55% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 2.259.178 | 75,55% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 2.259.178 | 75,55% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 57 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 55 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 8 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 20.302 | 20.302 | 100,00% | 0,68% | 2,78% |
| 18-24 | 301.216 | 187.338 | 62,19% | 10,07% | 25,62% |
| 25-44 | 1.144.043 | 208.365 | 18,21% | 38,26% | 28,49% |
| 45-59 | 784.526 | 162.845 | 20,76% | 26,23% | 22,27% |
| 60-69 | 403.495 | 97.230 | 24,10% | 13,49% | 13,30% |
| 70+ | 336.875 | 55.228 | 16,39% | 11,26% | 7,55% |
| inválida | 33 | 2 | 6,06% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
