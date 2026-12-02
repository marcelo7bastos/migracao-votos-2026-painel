# Qualidade dos dados: locais

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/eleitorado_locais_votacao/eleitorado_local_votacao_2026.zip |
| Versão no TSE (Last-Modified) | Sun, 25 Oct 2026 18:32:19 GMT |
| Baixado em (UTC) | 2026-12-01T20:40:59+00:00 |
| SHA-256 registrado no download | 771ecfe5086b65c38943df9f694831dc5b94e0addd563517cd139fbd97642981 |
| Tamanho do ZIP | 167,5 MB |
| Analisado em | 2026-12-01T18:58:35 |
| Cada linha representa | uma seção, em um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | eleitorado_local_votacao_2026_BRASIL.csv (29 CSV(s) no ZIP) |
| Linhas | 1.034.358 |
| Colunas | 41 |
| Base dos percentuais (linhas) | 1.034.358 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 31 | DT_ELEICAO, DS_ELEICAO, NR_TURNO, SG_UF, CD_MUNICIPIO, NM_MUNICIPIO, NR_ZONA, NR_SECAO, CD_TIPO_SECAO_AGREGADA, DS_TIPO_SECAO_AGREGADA, NR_SECAO_PRINCIPAL, NR_LOCAL_VOTACAO, NM_LOCAL_VOTACAO, CD_TIPO_LOCAL, DS_TIPO_LOCAL, DS_ENDERECO, NM_BAIRRO, NR_CEP, NR_LATITUDE, NR_LONGITUDE, CD_SITU_LOCAL_VOTACAO, DS_SITU_LOCAL_VOTACAO, CD_SITU_SECAO_ACESSIBILIDADE, DS_SITU_SECAO_ACESSIBILIDADE, QT_ELEITOR_SECAO, QT_ELEITOR_ELEICAO_FEDERAL, QT_ELEITOR_ELEICAO_ESTADUAL, QT_ELEITOR_ELEICAO_MUNICIPAL, NR_LOCAL_VOTACAO_ORIGINAL, NM_LOCAL_VOTACAO_ORIGINAL, DS_ENDERECO_LOCVT_ORIGINAL |
| Usar com cautela | 1 | NR_TELEFONE_LOCAL |
| Não usar | 1 | CD_SITU_ZONA |
| Sem variação | 6 | AA_ELEICAO, DS_SITU_ZONA, CD_SITU_SECAO, DS_SITU_SECAO, CD_SITU_LOCALIDADE, DS_SITU_LOCALIDADE |
| Técnica | 2 | DT_GERACAO, HH_GERACAO |

## Conferências

**ERRO:** deveria ter zero casos. **ATENÇÃO:** precisa ser avaliado, mas não é necessariamente um erro.

| Conferência | Casos | Resultado |
|---|---|---|
| Diferença entre linhas do texto e registros lidos (pode vir de quebra de linha dentro de um campo) | 0 | OK |
| Chaves repetidas | 0 | OK |
| Linhas com a chave incompleta | 0 | OK |
| UFs ausentes no arquivo (27 e o exterior) | 0 | OK |
| Há dados dos turnos 1 e 2, e nenhum outro | 0 | OK |
| Quantidades inválidas ou negativas | 0 | OK |
| Agregadas sem uma seção principal válida | 0 | OK |
| Linhas sem coordenada | 9.594 | ATENÇÃO |
| No Brasil, linhas com coordenada fora do retângulo do país | 16 | ATENÇÃO |
| No Brasil, linhas com CEP sem 8 dígitos | 0 | OK |
| No Brasil, linhas com CEP terminado em 000 (possivelmente genérico) | 563.405 | ATENÇÃO |
| Linhas com bairro CENTRO, ZONA RURAL ou RURAL | 251.400 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 25/10/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 15:27:44 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| DT_ELEICAO | 0 | 0,00% | 0 | 2 |  | 04/10/2026 | Pode usar |
| DS_ELEICAO | 0 | 0,00% | 0 | 2 |  | 1º Turno | Pode usar |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| SG_UF | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 5.757 |  | 00019 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 5.471 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 2.840 |  | 1 | Pode usar |
| CD_TIPO_SECAO_AGREGADA | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| DS_TIPO_SECAO_AGREGADA | 0 | 0,00% | 0 | 2 |  | Agregada | Pode usar |
| NR_SECAO_PRINCIPAL | 0 | 0,00% | 998.496 | 1.452 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 327 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 89.108 |  |   COLÉGIO ESTADUAL CIVICO-MILITAR CARMEL | Pode usar |
| CD_TIPO_LOCAL | 0 | 0,00% | 0 | 4 |  | 1 | Pode usar |
| DS_TIPO_LOCAL | 0 | 0,00% | 0 | 4 |  | Convencional | Pode usar |
| DS_ENDERECO | 0 | 0,00% | 0 | 87.651 |  |   RUA PRINCESA IZABEL 1030 | Pode usar |
| NM_BAIRRO | 0 | 0,00% | 0 | 31.007 |  |  POCO DO GOVERNO | Pode usar |
| NR_CEP | 0 | 0,00% | 0 | 32.898 |  | 00000000 | Pode usar |
| NR_TELEFONE_LOCAL | 327.696 | 31,68% | 0 | 54.536 | -1, 0, 00 | (11) 2229-6066 | Usar com cautela |
| NR_LATITUDE | 9.594 | 0,93% | 0 | 93.764 | -1 | ,0013465 | Pode usar |
| NR_LONGITUDE | 9.594 | 0,93% | 0 | 93.747 | -1 | -32,41465074 | Pode usar |
| CD_SITU_LOCAL_VOTACAO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| DS_SITU_LOCAL_VOTACAO | 0 | 0,00% | 0 | 2 |  | ATIVO | Pode usar |
| CD_SITU_ZONA | 1.025.620 | 99,16% | 0 | 2 | -1 | 1 | Não usar |
| DS_SITU_ZONA | 0 | 0,00% | 0 | 1 |  | ATIVO | Sem variação |
| CD_SITU_SECAO | 0 | 0,00% | 0 | 1 |  | 1 | Sem variação |
| DS_SITU_SECAO | 0 | 0,00% | 0 | 1 |  | ATIVO | Sem variação |
| CD_SITU_LOCALIDADE | 0 | 0,00% | 0 | 1 |  | 1 | Sem variação |
| DS_SITU_LOCALIDADE | 0 | 0,00% | 0 | 1 |  | Ativo | Sem variação |
| CD_SITU_SECAO_ACESSIBILIDADE | 0 | 0,00% | 0 | 2 |  | 0 | Pode usar |
| DS_SITU_SECAO_ACESSIBILIDADE | 0 | 0,00% | 0 | 2 |  | Com acessibilidade | Pode usar |
| QT_ELEITOR_SECAO | 0 | 0,00% | 0 | 530 |  | 0 | Pode usar |
| QT_ELEITOR_ELEICAO_FEDERAL | 0 | 0,00% | 0 | 747 |  | 0 | Pode usar |
| QT_ELEITOR_ELEICAO_ESTADUAL | 0 | 0,00% | 0 | 513 |  | 0 | Pode usar |
| QT_ELEITOR_ELEICAO_MUNICIPAL | 0 | 0,00% | 0 | 11 |  | 0 | Pode usar |
| NR_LOCAL_VOTACAO_ORIGINAL | 0 | 0,00% | 0 | 328 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO_ORIGINAL | 0 | 0,00% | 0 | 89.307 |  |   COLÉGIO ESTADUAL CIVICO-MILITAR CARMEL | Pode usar |
| DS_ENDERECO_LOCVT_ORIGINAL | 0 | 0,00% | 0 | 87.836 |  |   RUA PRINCESA IZABEL 1030 | Pode usar |

## Onde a ausência é maior

Para cada coluna, até 5 UFs com o maior percentual.

| Coluna | UF | Ausentes | % ausente na UF |
|---|---|---|---|
| NR_TELEFONE_LOCAL | ZZ | 5.296 | 97,53% |
| NR_TELEFONE_LOCAL | AL | 10.628 | 73,34% |
| NR_TELEFONE_LOCAL | PA | 27.820 | 62,99% |
| NR_TELEFONE_LOCAL | AM | 9.346 | 54,48% |
| NR_TELEFONE_LOCAL | PE | 23.740 | 53,73% |
| NR_LATITUDE | ZZ | 5.430 | 100,00% |
| NR_LATITUDE | AP | 376 | 9,54% |
| NR_LATITUDE | RR | 198 | 6,08% |
| NR_LATITUDE | PA | 888 | 2,01% |
| NR_LATITUDE | PI | 387 | 1,72% |
| NR_LONGITUDE | ZZ | 5.430 | 100,00% |
| NR_LONGITUDE | AP | 376 | 9,54% |
| NR_LONGITUDE | RR | 198 | 6,08% |
| NR_LONGITUDE | PA | 888 | 2,01% |
| NR_LONGITUDE | PI | 387 | 1,72% |
| CD_SITU_ZONA | AC | 4.822 | 100,00% |
| CD_SITU_ZONA | AL | 14.492 | 100,00% |
| CD_SITU_ZONA | AM | 17.154 | 100,00% |
| CD_SITU_ZONA | AP | 3.942 | 100,00% |
| CD_SITU_ZONA | CE | 51.300 | 100,00% |

## Observação

As coordenadas são do local de votação, não da residência. O retângulo do Brasil é aproximado e não garante a posição.
