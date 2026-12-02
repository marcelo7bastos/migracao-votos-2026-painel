# Qualidade dos dados: perfil_GO

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_GO.zip |
| Versão no TSE (Last-Modified) | Fri, 17 Jul 2026 17:44:04 GMT |
| Baixado em (UTC) | 2026-12-01T21:25:55+00:00 |
| SHA-256 registrado no download | 041cd5343cc7bc4ab52ef3013f80bfbfbdd6c7992742d05240fc756815bb0545 |
| Tamanho do ZIP | 93,9 MB |
| Analisado em | 2026-12-01T19:00:26 |
| Cada linha representa | uma combinação de características dos eleitores, em uma seção |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_eleitor_secao_2026_GO.csv (1 CSV(s) no ZIP) |
| Linhas | 3.056.357 |
| Colunas | 30 |
| Base dos percentuais (eleitores) | 5.080.755 |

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
| Eleitores com idade inválida | 29 | ATENÇÃO |
| Eleitores sem raça/cor, identidade de gênero, quilombola e Libras ao mesmo tempo | 3.987.874 | ATENÇÃO |
| Linhas idênticas excedentes (não apagar; ver a observação) | 12.700 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 14/07/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 18:03:23 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 1 |  | GO | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 246 |  | 92010 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 246 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 92 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 709 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 139 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 2.469 |  |  CMEB DOM BOSCO - UE-MUN | Pode usar |
| CD_GENERO | 1 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 1 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | 1 | Pode usar |
| DS_ESTADO_CIVIL | 0 | 0,00% | 0 | 5 |  | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 29 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 29 | <0,01% | 0 | 23 | Inválida | 100 anos ou mais | Pode usar |
| CD_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | 1 | Pode usar |
| DS_GRAU_ESCOLARIDADE | 0 | 0,00% | 0 | 8 |  | ANALFABETO | Pode usar |
| CD_RACA_COR | 3.987.876 | 78,49% | 0 | 6 | -1 | 1 | Não usar |
| DS_RACA_COR | 3.987.876 | 78,49% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_IDENTIDADE_GENERO | 3.987.875 | 78,49% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 3.987.875 | 78,49% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_QUILOMBOLA | 3.987.876 | 78,49% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 3.987.876 | 78,49% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 3.987.879 | 78,49% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 3.987.879 | 78,49% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_ELEITORES | 0 | 0,00% | 0 | 56 |  | 1 | Pode usar |
| QT_ELEITORES_BIOMETRIA | 0 | 0,00% | 0 | 54 |  | 0 | Pode usar |
| QT_ELEITORES_DEFICIENCIA | 0 | 0,00% | 0 | 17 |  | 0 | Pode usar |
| QT_ELEITORES_NOME_SOCIAL | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 50.010 | 50.010 | 100,00% | 0,98% | 4,58% |
| 18-24 | 584.604 | 351.440 | 60,12% | 11,51% | 32,16% |
| 25-44 | 2.001.929 | 368.996 | 18,43% | 39,40% | 33,76% |
| 45-59 | 1.339.199 | 203.230 | 15,18% | 26,36% | 18,60% |
| 60-69 | 617.066 | 83.860 | 13,59% | 12,15% | 7,67% |
| 70+ | 487.918 | 35.341 | 7,24% | 9,60% | 3,23% |
| inválida | 29 | 2 | 6,90% | <0,01% | <0,01% |

## Observação

É uma foto do cadastro na data de geração: não mostra quem compareceu. **Não apague linhas idênticas:** no teste do Acre, elas eram necessárias para o total de eleitores fechar. Nas outras UFs, isso ainda precisa ser conferido com outras bases.
