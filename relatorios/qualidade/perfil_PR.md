# Qualidade dos dados: perfil_PR

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_PR.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:27:46+00:00 |
| SHA-256 registrado no download | dc6ee50d2b5ba60d414475741eb5856f01f1744a2d6d194c026a82069281cdd1 |
| Tamanho do ZIP | 155,5 MB |
| Analisado em | 2026-12-01T19:05:36 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_PR.csv (1 CSV(s) no ZIP) |
| Linhas | 4.949.255 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 8.609.026 |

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
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 7.106.259 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 22.250 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | PR | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 399 |  | 74004 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 399 |  | ABATIÁ | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 186 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 842 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 147 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 4.563 |  | (CAIC)ESCOLA MUNICIPAL CAPITÃO WAGNER | Pode usar |
| CD_GENERO | 23 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 23 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 89 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 89 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 33 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 33 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 90 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 90 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 7.106.263 | 82,54% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 7.106.263 | 82,54% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 7.106.261 | 82,54% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 7.106.261 | 82,54% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 7.106.260 | 82,54% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 7.106.260 | 82,54% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 7.106.263 | 82,54% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 7.106.263 | 82,54% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 53 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 53 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 11 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 77.745 | 77.745 | 100,00% | 0,90% | 5,17% |
| 18-24 | 884.143 | 531.622 | 60,13% | 10,27% | 35,38% |
| 25-44 | 3.246.021 | 439.539 | 13,54% | 37,70% | 29,25% |
| 45-59 | 2.256.263 | 262.790 | 11,65% | 26,21% | 17,49% |
| 60-69 | 1.194.912 | 133.484 | 11,17% | 13,88% | 8,88% |
| 70+ | 949.909 | 57.578 | 6,06% | 11,03% | 3,83% |
| inválida | 33 | 5 | 15,15% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
