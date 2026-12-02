# Qualidade dos dados: perfil_RR

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_RR.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:05 GMT |
| Baixado em (UTC) | 2026-12-01T21:28:16+00:00 |
| SHA-256 registrado no download | 73c3461f94aae77d8a8e209b69497af6141e5df47d6e7930e438121c80d5dfef |
| Tamanho do ZIP | 5,5 MB |
| Analisado em | 2026-12-01T19:09:35 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_RR.csv (1 CSV(s) no ZIP) |
| Linhas | 248.807 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 401.496 |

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
| Eleitores com idade inválida | 6 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 260.426 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 2.198 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | RR | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 15 |  | 03000 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 15 |  | ALTO ALEGRE | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 9 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 761 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 181 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 385 |  | ALDEIA DO RIO ANAUA - UBS | Pode usar |
| CD_GENERO | 0 | 0,00% | 0 | 2 |  | 2 | Pode usar |
| DS_GENERO | 0 | 0,00% | 0 | 2 |  | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | 1 | Pode usar |
| DS_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 6 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 6 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | ANALFABETO | Pode usar |
| CD_RACA_COR | 260.426 | 64,86% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 260.426 | 64,86% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 260.426 | 64,86% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 260.426 | 64,86% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 260.426 | 64,86% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 260.426 | 64,86% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 260.426 | 64,86% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 260.426 | 64,86% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 44 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 44 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 4 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 11.554 | 11.554 | 100,00% | 2,88% | 8,19% |
| 18-24 | 62.552 | 42.738 | 68,32% | 15,58% | 30,30% |
| 25-44 | 174.475 | 47.621 | 27,29% | 43,46% | 33,76% |
| 45-59 | 90.472 | 24.768 | 27,38% | 22,53% | 17,56% |
| 60-69 | 36.270 | 9.902 | 27,30% | 9,03% | 7,02% |
| 70+ | 26.167 | 4.487 | 17,15% | 6,52% | 3,18% |
| inválida | 6 | 0 | 0,00% | <0,01% | 0,00% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
