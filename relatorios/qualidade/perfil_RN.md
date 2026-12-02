# Qualidade dos dados: perfil_RN

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_RN.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:05 GMT |
| Baixado em (UTC) | 2026-12-01T21:28:13+00:00 |
| SHA-256 registrado no download | 524cd0efc6b7a3d313190a32cccd22f013cda4dd2385c5807ae7f4d70ae42968 |
| Tamanho do ZIP | 42,8 MB |
| Analisado em | 2026-12-01T19:08:49 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_RN.csv (1 CSV(s) no ZIP) |
| Linhas | 1.521.213 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 2.660.565 |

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
| Eleitores com idade inválida | 51 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 2.140.391 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 5.545 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | RN | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 167 |  | 16004 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 167 |  | ACARI | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 60 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 636 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 155 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 1.554 |  | 4ª DRAE - DIRETORIA REGIONAL DE ALIMENTA | Pode usar |
| CD_GENERO | 6 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 6 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 9 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 9 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 51 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 51 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 8 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 8 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_RACA_COR | 2.140.396 | 80,45% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 2.140.396 | 80,45% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 2.140.392 | 80,45% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 2.140.392 | 80,45% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 2.140.392 | 80,45% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 2.140.392 | 80,45% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 2.140.400 | 80,45% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 2.140.400 | 80,45% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 59 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 59 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 4 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 37.243 | 37.243 | 100,00% | 1,40% | 7,16% |
| 18-24 | 306.042 | 182.055 | 59,49% | 11,50% | 35,00% |
| 25-44 | 1.054.252 | 143.484 | 13,61% | 39,63% | 27,58% |
| 45-59 | 665.222 | 91.090 | 13,69% | 25,00% | 17,51% |
| 60-69 | 321.653 | 45.716 | 14,21% | 12,09% | 8,79% |
| 70+ | 276.102 | 20.577 | 7,45% | 10,38% | 3,96% |
| inválida | 51 | 4 | 7,84% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
