# Compatibilização das bases: AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO, ZZ

Gerado em 02/12/2026 00:06 · **sem votos em candidatos**

## Conferências

| Conferência | Itens | Diferentes | Resultado |
|---|---:|---:|---:|
| Transferidos que saíram, por zona e grupo: base dos transferidos = base de comparecimento | 331.488 | 0 | OK |
| Transferidos por zona = por seção (origem) | 12.378 | 6 | ATENÇÃO |
| Transferidos por município = por seção (origem) | 11.308 | 0 | OK |
| Transferidos por zona = por seção (destino) | 11.234 | 0 | OK |
| Transferidos por município = por seção (destino) | 10.170 | 0 | OK |
| Matriz origem-destino: aptos = comparecimento + abstenção | 888.459 | 0 | OK |
| Zona e grupo na origem: aptos = comparecimento + abstenção | 3.452.126 | 0 | OK |
| Zona e grupo no destino: aptos = comparecimento + abstenção | 1.981.579 | 0 | OK |
| Zona e grupo no destino: nenhuma contagem negativa | 1.981.579 | 0 | OK |
| Zona e turno: aptos no destino = aptos oficiais (seções instaladas) | 12.584 | 120 | ATENÇÃO |
| Zona e turno: comparecimento no destino = comparecimento oficial | 12.584 | 248 | ATENÇÃO |
| Transferidos que votaram, sem par de seções para distribuir | 1.109.596 | 61 | ATENÇÃO |
| Pares de seções com mais votantes estimados que transferidos | 1.154.384 | 0 | OK |
| Ajuste inteiro: componentes sem solução | 4 | 0 | OK |
| Total de cada par de zonas preservado depois do ajuste | 427.840 | 0 | OK |
| Seção: comparecimento na origem entre 0 e o cadastro | 998.496 | 0 | OK |
| Seção: comparecimento na origem dentro do intervalo possível | 998.496 | 0 | OK |
| Zona: soma das seções na origem = base de comparecimento | 12.584 | 295 | ATENÇÃO |
| Seções com ajuste residual (inconsistência irredutível entre as bases) | 998.496 | 1 | ATENÇÃO |

## Testes sintéticos

| Teste | Resultado |
|---|---:|
| Zona × grupo no destino = verdade (internas, entre zonas, externas, abstenção, sem informação) | OK |
| Identidade aptos = comparecimento + abstenção no destino, por grupo | OK |
| Resíduos depois da conversão = 0 em todas as zonas e turnos | OK |
| Antes da conversão há resíduos (o teste é sensível) | OK |
| Nenhum transferido sem par de seções | OK |
| Seção na origem dentro do intervalo possível | OK |
| Soma das seções na origem = verdade por zona | OK |
| Seções com alocação determinística = verdade | OK |
| Maiores restos: 3 votantes divididos 2 e 1 entre pares com 3 e 1 transferidos | OK |
| Seção especial sem cadastro: a divisão proporcional viola o limite e o ajuste detecta | OK |
| Seção especial sem cadastro: depois do ajuste, nenhuma seção fora de 0 <= comparecimento <= cadastro | OK |
| Seção especial sem cadastro: o ajuste recupera a verdade nas seções envolvidas | OK |
| Depois do ajuste, o total de cada par de zonas continua exato | OK |
| Registro inconsistente: o votante sem par de seções é contado como não distribuído | OK |
| Registro inconsistente: a conta por zona continua exata (usa a base dos transferidos) | OK |
| Registro inconsistente: a soma das seções difere da zona em exatamente 1 (a conferência do notebook acusa) | OK |
| Recorte com duas UFs: destino = verdade, sem dupla contagem | OK |
| Recorte fechado (todas as UFs): total na origem = total no destino | OK |

## Resíduos por zona e turno

| Turno | Zonas | Zonas com diferença (antes) | Σ|dif. aptos| antes | Σ|dif. comp.| antes | Zonas com diferença (depois) | Σ|dif. aptos| depois | Σ|dif. comp.| depois | Saldo aptos depois | Saldo comp. depois |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6.292 | 6.184 | 353.310 | 325.893 | 140 | 534 | 997 | 384 | 597 |
| 2 | 6.292 | 6.199 | 345.026 | 319.388 | 142 | 522 | 1.788 | 384 | 1.566 |

**Motivos**

| Turno | Motivo | Situação | Zonas | Saldo aptos | Saldo comparecimento |
|---|---:|---:|---:|---:|---:|
| 1 | comparecimento: não explicada (irrisória) | pendente, tolerada | 80 | 0 | 174 |
| 1 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) | pendente, tolerada | 38 | 387 | 387 |
| 1 | aptos e comparecimento: não explicada | pendente, tolerada | 22 | -3 | 36 |
| 2 | comparecimento: não explicada (irrisória) | pendente, tolerada | 82 | 0 | 1.143 |
| 2 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) | pendente, tolerada | 38 | 387 | 387 |
| 2 | aptos e comparecimento: não explicada | pendente, tolerada | 22 | -3 | 36 |

**Concentração das diferenças de comparecimento**

| Turno | Zonas com dif. de comparecimento | Σ|dif.| | Σ|dif.| nas 10 maiores | Saldo no exterior | Saldo total |
|---|---:|---:|---:|---:|---:|
| 1 | 123 | 997 | 427 | 606 | 597 |
| 2 | 125 | 1.788 | 635 | 1.646 | 1.566 |

**Maiores resíduos**

| Turno | UF | Município | Zona | Dif. aptos | Dif. comp. | Motivo |
|---|---:|---:|---:|---:|---:|---:|
| 2 | ZZ | 30163 | 1 | 0 | 155 | comparecimento: não explicada (irrisória) |
| 1 | SP | 71072 | 418 | 0 | 92 | comparecimento: não explicada (irrisória) |
| 2 | ZZ | 29564 | 1 | 0 | 72 | comparecimento: não explicada (irrisória) |
| 1 | PA | 5355 | 83 | 36 | 33 | aptos e comparecimento: não explicada |
| 2 | ZZ | 30325 | 1 | 0 | 64 | comparecimento: não explicada (irrisória) |
| 2 | ZZ | 39102 | 1 | 0 | 63 | comparecimento: não explicada (irrisória) |
| 1 | ZZ | 99104 | 1 | 29 | 29 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 2 | ZZ | 99104 | 1 | 29 | 29 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 2 | PA | 5355 | 83 | 30 | 26 | aptos e comparecimento: não explicada |
| 1 | ZZ | 29521 | 1 | 27 | 27 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 1 | ZZ | 29874 | 1 | 27 | 27 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 2 | ZZ | 29874 | 1 | 27 | 27 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 2 | ZZ | 29521 | 1 | 27 | 27 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |
| 1 | GO | 96334 | 50 | 0 | -54 | comparecimento: não explicada (irrisória) |
| 1 | ZZ | 99180 | 1 | 0 | 50 | comparecimento: não explicada (irrisória) |

Cadastro (origem): 158.745.463 aptos; oficial nas seções instaladas: 158.745.079; seções do cadastro sem resultado oficial: 41, com 426 aptos.

## Impacto sobre o notebook 07

Os limites do 07 usam o cadastro por seção e a base de comparecimento por zona e grupo, ambos no critério da origem. A soma das seções na origem reproduz a base de comparecimento em 12.289 de 12.584 combinações de zona e turno. Os limites valem, portanto, para o universo da origem, que é o do IPF da etapa 09. Para comparar com votos (destino), é preciso converter com a matriz origem-destino.

## Resultado

| Turno | Comparecimento oficial (destino) | Transferidos que votaram na UF (entraram) | Transferidos da UF que votaram (saíram) | Comparecimento na origem | Cadastro |
|---|---:|---:|---:|---:|---:|
| 1 | 125.275.835 | 560.236 | 560.286 | 125.275.885 | 158.745.463 |
| 2 | 128.236.074 | 549.184 | 549.226 | 128.236.117 | 158.745.463 |

- Seções especiais (sem cadastro próprio, com comparecimento oficial): 778; no critério da origem, somam 0.
- Tipos de transferência usados na distribuição: sim.

## Arquivos

- `zona_grupos_destino_BR.parquet`: por turno, município, zona e grupo, aptos, comparecimento e abstenção na origem, saídas, entradas e destino (conta exata).
- `secoes_origem_BR.parquet`: por turno e seção, comparecimento oficial, transferidos que entraram e saíram (quantidade e votantes estimados), comparecimento na origem e seu intervalo possível.
- `matriz_od_BR.parquet`: transferidos por turno, par de zonas, tipo e grupo, com aptos, comparecimento e abstenção.
- `residuos_BR.parquet`: resíduos por zona e turno, antes e depois da conversão, com motivo e situação.

## Limites

- Por seção, quantos transferidos votaram é **estimado**. O total de cada par de zonas é exato; a distribuição entre seções é proporcional.
- O intervalo possível de cada seção (mínimo e máximo) não depende dessa estimativa.
- Ajuste inteiro nas seções que a divisão proporcional deixava fora de 0 a cadastro: 371 seções-turno violadas antes, 1.172 pares alterados (de 113.261 reotimizados), 1 violadas depois; nessas, o valor foi limitado ao intervalo possível e o ajuste está em `ajuste_residual` (soma: 1).
