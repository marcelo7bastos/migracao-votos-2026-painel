# Qualidade dos dados: detalhe

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip |
| Versão no TSE (Last-Modified) | Mon, 26 Oct 2026 15:35:35 GMT |
| Baixado em (UTC) | 2026-12-01T20:40:40+00:00 |
| SHA-256 registrado no download | 8ef9ce3a85cde260471faf7a83a9b4f5ccf3993fdda942aacaa658574344789c |
| Tamanho do ZIP | 234,4 MB |
| Analisado em | 2026-12-01T18:58:28 |
| Cada linha representa | uma seção, em um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | detalhe_votacao_secao_2026_BR.csv (30 CSV(s) no ZIP) |
| Linhas | 998.496 |
| Colunas | 37 |
| Base dos percentuais (linhas) | 998.496 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 23 | NR_TURNO, CD_ELEICAO, DT_ELEICAO, SG_UF, CD_MUNICIPIO, NM_MUNICIPIO, NR_ZONA, NR_SECAO, QT_APTOS, QT_COMPARECIMENTO, QT_ABSTENCOES, QT_VOTOS_NOMINAIS, QT_VOTOS_BRANCOS, QT_VOTOS_NULOS, NR_LOCAL_VOTACAO, NM_LOCAL_VOTACAO, DS_LOCAL_VOTACAO_ENDERECO, DT_RECEBIMENTO_BU_HOR_TSE, DT_PRIM_TOT_PARCIAL_HOR_TSE, DS_ORIGEM_VOTO, ST_SECAO_INSTALADA, CD_MODELO_URNA, DS_MODELO_URNA |
| Sem variação | 12 | ANO_ELEICAO, CD_TIPO_ELEICAO, NM_TIPO_ELEICAO, DS_ELEICAO, TP_ABRANGENCIA, SG_UE, NM_UE, CD_CARGO, DS_CARGO, QT_VOTOS_LEGENDA, QT_VOTOS_ANULADOS_APU_SEP, ST_SECAO_ANULADA |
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
| Linhas de cargo diferente de presidente | 0 | OK |
| Seções instaladas em que aptos difere de comparecimento + abstenções | 0 | OK |
| Comparecimento maior que aptos | 0 | OK |
| Comparecimento diferente de nominais + brancos + nulos | 0 | OK |
| Seções não instaladas (soma dos turnos) | 82 | ATENÇÃO |
| Seções anuladas (soma dos turnos) | 0 | OK |
| Seções com menos de 100 aptos (soma dos turnos) | 5.678 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 26/10/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 09:49:06 | Técnica |
| ANO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| CD_TIPO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2 | Sem variação |
| NM_TIPO_ELEICAO | 0 | 0,00% | 0 | 1 |  | Eleição Ordinária | Sem variação |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| CD_ELEICAO | 0 | 0,00% | 0 | 2 |  | 6257 | Pode usar |
| DS_ELEICAO | 0 | 0,00% | 0 | 1 |  | Eleição Geral Federal 2026 | Sem variação |
| DT_ELEICAO | 0 | 0,00% | 0 | 2 |  | 04/10/2026 | Pode usar |
| TP_ABRANGENCIA | 0 | 0,00% | 0 | 1 |  | F | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| SG_UE | 0 | 0,00% | 0 | 1 |  | BR | Sem variação |
| NM_UE | 0 | 0,00% | 0 | 1 |  | BRASIL | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 5.757 |  | 10006 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 5.471 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 1.756 |  | 1 | Pode usar |
| CD_CARGO | 0 | 0,00% | 0 | 1 |  | 1 | Sem variação |
| DS_CARGO | 0 | 0,00% | 0 | 1 |  | Presidente | Sem variação |
| QT_APTOS | 0 | 0,00% | 0 | 746 |  | 1 | Pode usar |
| QT_COMPARECIMENTO | 0 | 0,00% | 0 | 515 |  | 0 | Pode usar |
| QT_ABSTENCOES | 0 | 0,00% | 0 | 672 |  | 0 | Pode usar |
| QT_VOTOS_NOMINAIS | 0 | 0,00% | 0 | 499 |  | 0 | Pode usar |
| QT_VOTOS_BRANCOS | 0 | 0,00% | 0 | 34 |  | 0 | Pode usar |
| QT_VOTOS_NULOS | 0 | 0,00% | 0 | 47 |  | 0 | Pode usar |
| QT_VOTOS_LEGENDA | 0 | 0,00% | 0 | 1 |  | 0 | Sem variação |
| QT_VOTOS_ANULADOS_APU_SEP | 0 | 0,00% | 0 | 1 |  | 0 | Sem variação |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 322 |  | 1015 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 88.184 |  |   COLÉGIO ESTADUAL CIVICO-MILITAR CARMEL | Pode usar |
| DS_LOCAL_VOTACAO_ENDERECO | 0 | 0,00% | 0 | 86.817 |  |   RUA PRINCESA IZABEL 1030 | Pode usar |
| DT_RECEBIMENTO_BU_HOR_TSE | 0 | 0,00% | 0 | 13.959 |  | 04/10/2026 17:08:44 | Pode usar |
| DT_PRIM_TOT_PARCIAL_HOR_TSE | 0 | 0,00% | 0 | 18.694 |  | 04/10/2026 17:08:57 | Pode usar |
| DS_ORIGEM_VOTO | 0 | 0,00% | 0 | 5 |  | BU gerado por RED em urna de contingênci | Pode usar |
| ST_SECAO_INSTALADA | 0 | 0,00% | 0 | 2 |  | Não | Pode usar |
| ST_SECAO_ANULADA | 0 | 0,00% | 0 | 1 |  | Não | Sem variação |
| CD_MODELO_URNA | 82 | <0,01% | 0 | 5 | -1 | 2013 | Pode usar |
| DS_MODELO_URNA | 82 | <0,01% | 0 | 5 | #NULO | UE 2013 | Pode usar |

## Onde a ausência é maior

Para cada coluna, até 5 UFs com o maior percentual.

| Coluna | UF | Ausentes | % ausente na UF |
|---|---|---|---|
| CD_MODELO_URNA | ZZ | 82 | 3,03% |
| DS_MODELO_URNA | ZZ | 82 | 3,03% |

## Observação

Só foi analisado o CSV `_BR`, com a eleição para presidente. Os outros CSVs do ZIP ficaram fora.
