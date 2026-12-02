# Qualidade dos dados: perfil_BA

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_BA.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:03 GMT |
| Baixado em (UTC) | 2026-12-01T21:25:28+00:00 |
| SHA-256 registrado no download | ca663930c9595ed238a6477ccde4aa786f8009254417dd5f32cd4db76ac4adcb |
| Tamanho do ZIP | 207,1 MB |
| Analisado em | 2026-12-01T18:59:06 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_BA.csv (1 CSV(s) no ZIP) |
| Linhas | 6.405.905 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 11.321.005 |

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
| Eleitores com idade inválida | 90 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 9.205.475 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 18.560 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | BA | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 417 |  | 30007 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 417 |  | ABARÉ | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 199 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 954 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 182 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 8.583 |  |  APAE - ASSOCIAÇÃO DE PAIS E AMIGOS DOS  | Pode usar |
| CD_GENERO | 49 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 49 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 181 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 181 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 90 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 90 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 106 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 106 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 9.205.481 | 81,31% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 9.205.481 | 81,31% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 9.205.476 | 81,31% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 9.205.476 | 81,31% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 9.205.484 | 81,31% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 9.205.484 | 81,31% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 9.205.494 | 81,31% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 9.205.494 | 81,31% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 65 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 65 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 6 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 138.270 | 138.270 | 100,00% | 1,22% | 6,54% |
| 18-24 | 1.317.781 | 770.104 | 58,44% | 11,64% | 36,40% |
| 25-44 | 4.458.842 | 597.914 | 13,41% | 39,39% | 28,26% |
| 45-59 | 2.965.727 | 372.601 | 12,56% | 26,20% | 17,61% |
| 60-69 | 1.361.938 | 167.726 | 12,32% | 12,03% | 7,93% |
| 70+ | 1.078.357 | 68.903 | 6,39% | 9,53% | 3,26% |
| inválida | 90 | 6 | 6,67% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
