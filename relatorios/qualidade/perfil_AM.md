# Qualidade dos dados: perfil_AM

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_AM.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:03 GMT |
| Baixado em (UTC) | 2026-12-01T21:25:11+00:00 |
| SHA-256 registrado no download | 372dbfa4676c3cd5afcc42fd111a05e4a98d841e83e46de0b42169e633d662a0 |
| Tamanho do ZIP | 39,4 MB |
| Analisado em | 2026-12-01T18:58:57 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_AM.csv (1 CSV(s) no ZIP) |
| Linhas | 1.498.257 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 2.801.182 |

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
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 2.007.322 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 11.889 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | AM | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 62 |  | 02003 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 62 |  | ALVARÃES | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 60 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 1.074 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 164 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 1.533 |  | ARENA GINÁSIO POLIESPORTIVA AMADEU TEIXE | Pode usar |
| CD_GENERO | 0 | 0,00% | 0 | 2 |  | 2 | Pode usar |
| DS_GENERO | 0 | 0,00% | 0 | 2 |  | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 2 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 2 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 6 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 6 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | ANALFABETO | Pode usar |
| CD_RACA_COR | 2.007.322 | 71,66% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 2.007.322 | 71,66% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 2.007.322 | 71,66% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 2.007.322 | 71,66% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 2.007.323 | 71,66% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 2.007.323 | 71,66% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 2.007.324 | 71,66% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 2.007.324 | 71,66% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 66 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 65 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 4 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 51.377 | 51.377 | 100,00% | 1,83% | 6,47% |
| 18-24 | 449.266 | 294.425 | 65,53% | 16,04% | 37,09% |
| 25-44 | 1.225.206 | 250.995 | 20,49% | 43,74% | 31,62% |
| 45-59 | 651.659 | 123.818 | 19,00% | 23,26% | 15,60% |
| 60-69 | 252.720 | 52.008 | 20,58% | 9,02% | 6,55% |
| 70+ | 170.948 | 21.237 | 12,42% | 6,10% | 2,68% |
| inválida | 6 | 0 | 0,00% | <0,01% | 0,00% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
