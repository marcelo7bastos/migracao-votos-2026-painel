# Qualidade dos dados: perfil_SP

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_SP.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:09 GMT |
| Baixado em (UTC) | 2026-12-01T21:29:46+00:00 |
| SHA-256 registrado no download | db539a7bea8804c9013999a226962d26d095e9f0d9dde79c27478783fbe5d853 |
| Tamanho do ZIP | 630,7 MB |
| Analisado em | 2026-12-01T19:12:57 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_SP.csv (1 CSV(s) no ZIP) |
| Linhas | 18.678.629 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 34.104.226 |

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
| Eleitores com idade inválida | 147 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 28.727.278 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 84.415 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | SP | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 645 |  | 61000 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 645 |  | ADAMANTINA | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 393 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 1.060 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 169 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 10.933 |  |  E.E. PROFª MARIA CECÍLIA FERRAZ DE FREI | Pode usar |
| CD_GENERO | 10.538 | 0,03% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 10.538 | 0,03% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 12.633 | 0,04% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 12.633 | 0,04% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 147 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 147 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 2 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 2 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 28.727.292 | 84,23% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 28.727.292 | 84,23% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 28.727.280 | 84,23% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 28.727.280 | 84,23% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 28.727.289 | 84,23% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 28.727.289 | 84,23% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 28.727.307 | 84,23% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 28.727.307 | 84,23% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 81 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 71 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 22 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 3 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 180.229 | 180.229 | 100,00% | 0,53% | 3,35% |
| 18-24 | 3.458.921 | 1.932.769 | 55,88% | 10,14% | 35,95% |
| 25-44 | 12.862.617 | 1.570.662 | 12,21% | 37,72% | 29,21% |
| 45-59 | 9.077.484 | 975.249 | 10,74% | 26,62% | 18,14% |
| 60-69 | 4.627.074 | 491.774 | 10,63% | 13,57% | 9,15% |
| 70+ | 3.897.754 | 226.247 | 5,80% | 11,43% | 4,21% |
| inválida | 147 | 4 | 2,72% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
