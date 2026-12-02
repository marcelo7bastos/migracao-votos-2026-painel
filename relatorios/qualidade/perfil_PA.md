# Qualidade dos dados: perfil_PA

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_PA.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:27:09+00:00 |
| SHA-256 registrado no download | 50f891ad064c62fe05b9a31ac323488b66095b26cd1890f3e00c936db444cb6c |
| Tamanho do ZIP | 106,4 MB |
| Analisado em | 2026-12-01T19:03:12 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_PA.csv (1 CSV(s) no ZIP) |
| Linhas | 3.634.518 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 6.265.355 |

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
| Eleitores com idade inválida | 43 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 4.343.192 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 10.757 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | PA | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 144 |  | 04006 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 144 |  | ABAETETUBA | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 101 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 969 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 283 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 5.389 |  | ABC ATLÉTICO BELTERRA CLUBE | Pode usar |
| CD_GENERO | 6 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 6 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 22 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 22 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 43 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 43 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 15 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 15 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 4.343.198 | 69,32% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 4.343.198 | 69,32% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 4.343.199 | 69,32% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 4.343.199 | 69,32% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 4.343.197 | 69,32% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 4.343.197 | 69,32% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 4.343.197 | 69,32% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 4.343.197 | 69,32% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 55 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 55 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 5 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 107.066 | 107.066 | 100,00% | 1,71% | 5,57% |
| 18-24 | 918.716 | 617.675 | 67,23% | 14,66% | 32,13% |
| 25-44 | 2.671.879 | 632.711 | 23,68% | 42,65% | 32,92% |
| 45-59 | 1.474.047 | 340.728 | 23,12% | 23,53% | 17,73% |
| 60-69 | 604.912 | 153.469 | 25,37% | 9,65% | 7,98% |
| 70+ | 488.692 | 70.500 | 14,43% | 7,80% | 3,67% |
| inválida | 43 | 8 | 18,60% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
