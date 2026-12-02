# Qualidade dos dados: perfil_RS

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_RS.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:05 GMT |
| Baixado em (UTC) | 2026-12-01T21:28:27+00:00 |
| SHA-256 registrado no download | 1d129c783b8b163001d66cd53040eb6214974ff4392ee3b4e07be6c3ef88e5d4 |
| Tamanho do ZIP | 159,6 MB |
| Analisado em | 2026-12-01T19:09:42 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_RS.csv (1 CSV(s) no ZIP) |
| Linhas | 4.956.342 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 8.526.233 |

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
| Eleitores com idade inválida | 2 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 7.154.605 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 17.201 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | RS | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 497 |  | 84735 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 497 |  | ACEGUÁ | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 165 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 774 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 176 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 7.485 |  | (APAE) CRAEE | Pode usar |
| CD_GENERO | 0 | 0,00% | 0 | 2 |  | 2 | Pode usar |
| DS_GENERO | 0 | 0,00% | 0 | 2 |  | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 1.479 | 0,02% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 1.479 | 0,02% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 2 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 2 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 854 | 0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 854 | 0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 7.154.606 | 83,91% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 7.154.606 | 83,91% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 7.154.606 | 83,91% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 7.154.606 | 83,91% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 7.154.608 | 83,91% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 7.154.608 | 83,91% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 7.154.611 | 83,91% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 7.154.611 | 83,91% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 56 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 50 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 13 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 54.702 | 54.702 | 100,00% | 0,64% | 3,99% |
| 18-24 | 752.630 | 433.030 | 57,54% | 8,83% | 31,57% |
| 25-44 | 3.046.652 | 378.110 | 12,41% | 35,73% | 27,57% |
| 45-59 | 2.129.028 | 247.524 | 11,63% | 24,97% | 18,05% |
| 60-69 | 1.305.260 | 169.169 | 12,96% | 15,31% | 12,33% |
| 70+ | 1.237.959 | 89.092 | 7,20% | 14,52% | 6,50% |
| inválida | 2 | 0 | 0,00% | <0,01% | 0,00% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
