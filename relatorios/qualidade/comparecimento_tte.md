# Qualidade dos dados: comparecimento_tte

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao_eleitor_tte/perfil_comparecimento_abstencao_eleitor_tte_2026.zip |
| Versão no TSE (Last-Modified) | Fri, 27 Nov 2026 17:13:04 GMT |
| Baixado em (UTC) | 2026-12-02T00:05:32+00:00 |
| SHA-256 registrado no download | b044329544e2a528889a812ce4f8c807e0a1200b34bc6ef0ed25d4562b9ece89 |
| Tamanho do ZIP | 21,0 MB |
| Analisado em | 2026-12-01T21:05:55 |
| Cada linha representa | uma combinação de características de eleitores transferidos, entre duas zonas, em um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_comparecimento_abstencao_eleitor_tte_2026.csv (1 CSV(s) no ZIP) |
| Linhas | 989.878 |
| Colunas | 25 |
| Base dos percentuais (eleitores) | 1.179.273 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 22 | NR_TURNO, SG_UF_ORIGEM, CD_MUNICIPIO_ORIGEM, NM_MUNICIPIO_ORIGEM, NR_ZONA_ORIGEM, SG_UF_DESTINO, CD_MUNICIPIO_DESTINO, NM_MUNICIPIO_DESTINO, NR_ZONA_DESTINO, CD_GENERO, DS_GENERO, CD_ESTADO_CIVIL, DS_ESTADO_CIVIL, CD_FAIXA_ETARIA, DS_FAIXA_ETARIA, CD_GRAU_INSTRUCAO, DS_GRAU_INSTRUCAO, CD_TIPO_TRANSFERENCIA, DS_TIPO_TRANSFERENCIA, QT_APTOS_EM_TTE, QT_COMPARECIMENTO_TTE, QT_ABSTENCAO_TTE |
| Sem variação | 1 | ANO_ELEICAO |
| Técnica | 2 | DT_GERACAO, HH_GERACAO |

## Conferências

**ERRO:** deveria ter zero casos. **ATENÇÃO:** precisa ser avaliado, mas não é necessariamente um erro.

| Conferência | Casos | Resultado |
|---|---|---|
| Diferença entre linhas do texto e registros lidos (pode vir de quebra de linha dentro de um campo) | 0 | OK |
| UFs ausentes no arquivo (27 e o exterior) | 0 | OK |
| Há dados dos turnos 1 e 2, e nenhum outro | 0 | OK |
| Quantidades inválidas ou negativas | 0 | OK |
| Aptos diferente de comparecimento + abstenção | 0 | OK |
| Chave territorial incompleta | 0 | OK |
| Linhas sem eleitores aptos | 0 | OK |
| Zona de origem igual à de destino | 181.232 | ATENÇÃO |
| Linhas excedentes com a mesma combinação (devem ser somadas, não apagadas) | 0 | OK |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 27/11/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 13:44:05 | Técnica |
| ANO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| SG_UF_ORIGEM | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| CD_MUNICIPIO_ORIGEM | 0 | 0,00% | 0 | 5.660 |  | 00019 | Pode usar |
| NM_MUNICIPIO_ORIGEM | 0 | 0,00% | 0 | 5.378 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA_ORIGEM | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| SG_UF_DESTINO | 0 | 0,00% | 0 | 27 |  | AC | Pode usar |
| CD_MUNICIPIO_DESTINO | 0 | 0,00% | 0 | 5.093 |  | 10006 | Pode usar |
| NM_MUNICIPIO_DESTINO | 0 | 0,00% | 0 | 4.857 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA_DESTINO | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| CD_GENERO | 20 | <0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 20 | <0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 60 | <0,01% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 60 | <0,01% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 2 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 2 | <0,01% | 0 | 23 | Inválido | 100 anos ou mais | Pode usar |
| CD_GRAU_INSTRUCAO | 22 | <0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_INSTRUCAO | 22 | <0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_TIPO_TRANSFERENCIA | 0 | 0,00% | 0 | 8 |  | 1 | Pode usar |
| DS_TIPO_TRANSFERENCIA | 0 | 0,00% | 0 | 8 |  | Acessibilidade | Pode usar |
| QT_APTOS_EM_TTE | 0 | 0,00% | 0 | 51 |  | 1 | Pode usar |
| QT_COMPARECIMENTO_TTE | 0 | 0,00% | 0 | 53 |  | 0 | Pode usar |
| QT_ABSTENCAO_TTE | 0 | 0,00% | 0 | 12 |  | 0 | Pode usar |

## Observação

Mostra o comparecimento dos eleitores transferidos temporariamente, por zona de origem e de destino e por perfil. Não chega à seção e não mostra o voto. Se houver os dois turnos, os percentuais somam os aptos de ambos. A comparação com as outras bases será feita em outra etapa.
