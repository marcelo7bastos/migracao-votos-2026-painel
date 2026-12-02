# Compatibilização das bases: AC

Gerado em 01/12/2026 23:09 · **sem votos em candidatos**

## Conferências

| Conferência | Itens | Diferentes | Resultado |
|---|---:|---:|---:|
| Transferidos que saíram, por zona e grupo: base dos transferidos = base de comparecimento | 1.544 | 0 | OK |
| Transferidos por zona = por seção (origem) | 46 | 0 | OK |
| Transferidos por zona = por seção (destino) | 46 | 0 | OK |
| Zona e turno: aptos no destino = aptos oficiais (seções instaladas) | 46 | 0 | OK |
| Zona e turno: comparecimento no destino = comparecimento oficial | 46 | 1 | ATENÇÃO |
| Transferidos que votaram, sem par de seções para distribuir | 8.451 | 0 | OK |
| Pares de seções com mais votantes estimados que transferidos | 8.995 | 0 | OK |
| Seção: comparecimento na origem entre 0 e o cadastro | 4.540 | 0 | OK |
| Seção: comparecimento na origem dentro do intervalo possível | 4.540 | 0 | OK |
| Zona: soma das seções na origem = base de comparecimento | 46 | 1 | ATENÇÃO |

**Zonas com diferença na conversão para o destino**

| Turno | UF | Município | Zona | Aptos (conversão) | Aptos (oficial) | Comparecimento (conversão) | Comparecimento (oficial) | Diferença |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | AC | 1473 | 5 | 29.970 | 29.970 | 22.602 | 22.603 | -1 |

## Resultado

| Turno | Comparecimento oficial (destino) | Transferidos que votaram na UF (entraram) | Transferidos da UF que votaram (saíram) | Comparecimento na origem | Cadastro |
|---|---:|---:|---:|---:|---:|
| 1 | 488.330 | 3.419 | 3.986 | 488.897 | 614.375 |
| 2 | 453.654 | 3.172 | 3.786 | 454.268 | 614.375 |

- Seções especiais (sem cadastro próprio, com comparecimento oficial): 0; no critério da origem, somam 0.
- Tipos de transferência usados na distribuição: sim.

## Arquivos

- `zona_grupos_destino_AC.parquet`: por turno, município, zona e grupo, aptos e comparecimento na origem, saídas, entradas e destino (conta exata).
- `secoes_origem_AC.parquet`: por turno e seção, comparecimento oficial, transferidos que entraram e saíram (quantidade e votantes estimados), comparecimento na origem e seu intervalo possível.

## Limites

- Por seção, quantos transferidos votaram é **estimado**. O total de cada par de zonas é exato; a distribuição entre seções é proporcional.
- O intervalo possível de cada seção (mínimo e máximo) não depende dessa estimativa.
