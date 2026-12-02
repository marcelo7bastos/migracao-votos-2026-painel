# Qualidade dos dados: perfil_RJ

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_RJ.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:05 GMT |
| Baixado em (UTC) | 2026-12-01T21:28:06+00:00 |
| SHA-256 registrado no download | 15aa6599b6d8076eac05d236a890dce0404a7ae25864e57c1bc6a40d39428f5a |
| Tamanho do ZIP | 211,7 MB |
| Analisado em | 2026-12-01T19:06:38 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_RJ.csv (1 CSV(s) no ZIP) |
| Linhas | 6.943.093 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 12.857.000 |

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
| Eleitores com idade inválida | 85 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 10.664.281 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 38.848 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | RJ | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 92 |  | 58009 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 92 |  | ANGRA DOS REIS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 165 |  | 10 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 991 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 187 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 4.892 |  | (BRIZOLINHA) ESCOLA ESTADUAL GILBERTO FR | Pode usar |
| CD_GENERO | 7.752 | 0,06% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 7.752 | 0,06% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 11.536 | 0,09% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 11.536 | 0,09% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 85 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 85 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 10.642 | 0,08% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 10.642 | 0,08% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 10.664.285 | 82,95% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 10.664.285 | 82,95% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 10.664.283 | 82,95% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 10.664.283 | 82,95% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 10.664.285 | 82,95% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 10.664.285 | 82,95% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 10.664.320 | 82,95% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 10.664.320 | 82,95% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 94 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 89 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 10 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 67.628 | 67.628 | 100,00% | 0,53% | 3,08% |
| 18-24 | 1.240.949 | 702.908 | 56,64% | 9,65% | 32,06% |
| 25-44 | 4.628.209 | 565.547 | 12,22% | 36,00% | 25,79% |
| 45-59 | 3.263.587 | 434.253 | 13,31% | 25,38% | 19,80% |
| 60-69 | 1.816.888 | 285.703 | 15,72% | 14,13% | 13,03% |
| 70+ | 1.839.654 | 136.672 | 7,43% | 14,31% | 6,23% |
| inválida | 85 | 4 | 4,71% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
