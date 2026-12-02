# Qualidade dos dados: perfil_MS

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_MS.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:26:56+00:00 |
| SHA-256 registrado no download | 35439838918cdf3ec90dba798f78532a9656635f06b43fd9b9d6e230b5414f28 |
| Tamanho do ZIP | 34,9 MB |
| Analisado em | 2026-12-01T19:02:27 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_MS.csv (1 CSV(s) no ZIP) |
| Linhas | 1.298.400 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 2.024.884 |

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
| Eleitores com idade inválida | 38 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 1.587.112 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 4.390 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | MS | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 79 |  | 55000 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 79 |  | ALCINÓPOLIS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 49 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 694 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 111 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 1.023 |  |  COLEGIO ABC | Pode usar |
| CD_GENERO | 0 | 0,00% | 0 | 2 |  | 2 | Pode usar |
| DS_GENERO | 0 | 0,00% | 0 | 2 |  | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | 1 | Pode usar |
| DS_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 38 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 38 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | ANALFABETO | Pode usar |
| CD_RACA_COR | 1.587.112 | 78,38% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 1.587.112 | 78,38% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 1.587.113 | 78,38% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 1.587.113 | 78,38% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 1.587.113 | 78,38% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 1.587.113 | 78,38% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 1.587.117 | 78,38% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 1.587.117 | 78,38% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 43 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 43 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 6 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 22.747 | 22.747 | 100,00% | 1,12% | 5,20% |
| 18-24 | 228.012 | 142.797 | 62,63% | 11,26% | 32,62% |
| 25-44 | 794.220 | 137.017 | 17,25% | 39,22% | 31,30% |
| 45-59 | 519.782 | 79.708 | 15,33% | 25,67% | 18,21% |
| 60-69 | 257.760 | 38.444 | 14,91% | 12,73% | 8,78% |
| 70+ | 202.325 | 17.056 | 8,43% | 9,99% | 3,90% |
| inválida | 38 | 3 | 7,89% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
