# Compatibilização das bases: AC, RR

Gerado em 01/12/2026 23:57 · **sem votos em candidatos**

## Conferências

| Conferência | Itens | Diferentes | Resultado |
|---|---:|---:|---:|
| Transferidos que saíram, por zona e grupo: base dos transferidos = base de comparecimento | 2.549 | 0 | OK |
| Transferidos por zona = por seção (origem) | 78 | 0 | OK |
| Transferidos por zona = por seção (destino) | 78 | 0 | OK |
| Matriz origem-destino: aptos = comparecimento + abstenção | 9.652 | 0 | OK |
| Zona e grupo na origem: aptos = comparecimento + abstenção | 22.124 | 0 | OK |
| Zona e grupo no destino: aptos = comparecimento + abstenção | 12.546 | 0 | OK |
| Zona e grupo no destino: nenhuma contagem negativa | 12.546 | 0 | OK |
| Zona e turno: aptos no destino = aptos oficiais (seções instaladas) | 78 | 0 | OK |
| Zona e turno: comparecimento no destino = comparecimento oficial | 78 | 1 | ATENÇÃO |
| Transferidos que votaram, sem par de seções para distribuir | 13.140 | 0 | OK |
| Pares de seções com mais votantes estimados que transferidos | 14.173 | 0 | OK |
| Ajuste inteiro: componentes sem solução | 2 | 0 | OK |
| Total de cada par de zonas preservado depois do ajuste | 4.179 | 0 | OK |
| Seção: comparecimento na origem entre 0 e o cadastro | 7.578 | 0 | OK |
| Seção: comparecimento na origem dentro do intervalo possível | 7.578 | 0 | OK |
| Zona: soma das seções na origem = base de comparecimento | 78 | 1 | ATENÇÃO |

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
| 1 | 39 | 39 | 1.902 | 1.658 | 1 | 0 | 1 | 0 | -1 |
| 2 | 39 | 39 | 1.874 | 1.600 | 0 | 0 | 0 | 0 | 0 |

**Motivos**

| Turno | Motivo | Situação | Zonas | Saldo aptos | Saldo comparecimento |
|---|---:|---:|---:|---:|---:|
| 1 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) | pendente, tolerada | 1 | 0 | -1 |

**Concentração das diferenças de comparecimento**

| Turno | Zonas com dif. de comparecimento | Σ|dif.| | Σ|dif.| nas 10 maiores | Saldo no exterior | Saldo total |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 0 | -1 |

**Maiores resíduos**

| Turno | UF | Município | Zona | Dif. aptos | Dif. comp. | Motivo |
|---|---:|---:|---:|---:|---:|---:|
| 1 | AC | 1473 | 5 | 0 | -1 | aptos: seções não instaladas; comparecimento: não explicada (irrisória) |

Cadastro (origem): 1.015.871 aptos; oficial nas seções instaladas: 1.015.263; seções do cadastro sem resultado oficial: 0, com 0 aptos.

## Impacto sobre o notebook 07

Os limites do 07 usam o cadastro por seção e a base de comparecimento por zona e grupo, ambos no critério da origem. A soma das seções na origem reproduz a base de comparecimento em 77 de 78 combinações de zona e turno. Os limites valem, portanto, para o universo da origem, que é o do IPF da etapa 09. Para comparar com votos (destino), é preciso converter com a matriz origem-destino.

## Resultado

| Turno | Comparecimento oficial (destino) | Transferidos que votaram na UF (entraram) | Transferidos da UF que votaram (saíram) | Comparecimento na origem | Cadastro |
|---|---:|---:|---:|---:|---:|
| 1 | 821.102 | 5.052 | 5.603 | 821.653 | 1.015.871 |
| 2 | 762.251 | 4.705 | 5.293 | 762.839 | 1.015.871 |

- Seções especiais (sem cadastro próprio, com comparecimento oficial): 10; no critério da origem, somam 0.
- Tipos de transferência usados na distribuição: sim.

## Arquivos

- `zona_grupos_destino_AC_RR.parquet`: por turno, município, zona e grupo, aptos, comparecimento e abstenção na origem, saídas, entradas e destino (conta exata).
- `secoes_origem_AC_RR.parquet`: por turno e seção, comparecimento oficial, transferidos que entraram e saíram (quantidade e votantes estimados), comparecimento na origem e seu intervalo possível.
- `matriz_od_AC_RR.parquet`: transferidos por turno, par de zonas, tipo e grupo, com aptos, comparecimento e abstenção.
- `residuos_AC_RR.parquet`: resíduos por zona e turno, antes e depois da conversão, com motivo e situação.

## Limites

- Por seção, quantos transferidos votaram é **estimado**. O total de cada par de zonas é exato; a distribuição entre seções é proporcional.
- O intervalo possível de cada seção (mínimo e máximo) não depende dessa estimativa.
- Ajuste inteiro nas seções que a divisão proporcional deixava fora de 0 a cadastro: 9 seções-turno violadas antes, 48 pares alterados (de 2.469 reotimizados), 0 violadas depois.
