# Qualidade dos dados: perfil_MG

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_MG.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:26:48+00:00 |
| SHA-256 registrado no download | 1bb6052e377808055846e69c7e7f5bb3332385299d558f7603f0979c0e2e9a6f |
| Tamanho do ZIP | 314,5 MB |
| Analisado em | 2026-12-01T19:01:14 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_MG.csv (1 CSV(s) no ZIP) |
| Linhas | 9.668.420 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 16.377.659 |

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
| Eleitores com idade inválida | 132 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 12.760.991 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 27.461 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | MG | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 853 |  | 40002 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 853 |  | ABADIA DOS DOURADOS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 304 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 759 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 185 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 9.768 |  |  E. M. MARIA AUGUSTA RAMOS FIGUEIREDO | Pode usar |
| CD_GENERO | 3.983 | 0,02% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 3.983 | 0,02% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 5.321 | 0,03% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 5.321 | 0,03% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 132 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 132 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 7.071 | 0,04% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 7.071 | 0,04% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 12.760.997 | 77,92% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 12.760.997 | 77,92% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 12.760.993 | 77,92% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 12.760.993 | 77,92% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 12.760.995 | 77,92% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 12.760.995 | 77,92% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 12.761.000 | 77,92% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 12.761.000 | 77,92% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 73 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 66 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 10 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 133.077 | 133.077 | 100,00% | 0,81% | 3,68% |
| 18-24 | 1.631.359 | 965.117 | 59,16% | 9,96% | 26,69% |
| 25-44 | 6.065.117 | 974.344 | 16,06% | 37,03% | 26,94% |
| 45-59 | 4.208.509 | 778.928 | 18,51% | 25,70% | 21,54% |
| 60-69 | 2.256.446 | 495.492 | 21,96% | 13,78% | 13,70% |
| 70+ | 2.083.019 | 269.691 | 12,95% | 12,72% | 7,46% |
| inválida | 132 | 13 | 9,85% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
