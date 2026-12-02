# Compatibilização das bases: AC, RR

Gerado em 02/12/2026 00:15 · **sem votos em candidatos**

## Conferências

| Conferência | Seção do notebook | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Transferidos que saíram, por zona e grupo: base dos transferidos = base de comparecimento | §2 | 2.549 | 0 | OK |
| Transferidos por zona = por seção (origem) | §2 | 78 | 0 | OK |
| Transferidos por município = por seção (origem) | §2 | 74 | 0 | OK |
| Transferidos por zona = por seção (destino) | §2 | 78 | 0 | OK |
| Transferidos por município = por seção (destino) | §2 | 74 | 0 | OK |
| Matriz origem-destino: aptos = comparecimento + abstenção | §2 | 9.652 | 0 | OK |
| Zona e grupo na origem: aptos = comparecimento + abstenção | §2 | 22.124 | 0 | OK |
| Zona e grupo no destino: aptos = comparecimento + abstenção | §2 | 12.546 | 0 | OK |
| Zona e grupo no destino: nenhuma contagem negativa | §2 | 12.546 | 0 | OK |
| Zona e turno: aptos no destino = aptos oficiais (seções instaladas) | §2 | 78 | 0 | OK |
| Zona e turno: comparecimento no destino = comparecimento oficial | §2 | 78 | 1 | ATENÇÃO |
| Transferidos que votaram, sem par de seções para distribuir | §3 | 13.140 | 0 | OK |
| Pares de seções com mais votantes estimados que transferidos | §3 | 14.173 | 0 | OK |
| Ajuste inteiro: componentes sem solução | §3 | 2 | 0 | OK |
| Total de cada par de zonas preservado depois do ajuste | §3 | 4.179 | 0 | OK |
| Seção: comparecimento na origem entre 0 e o cadastro | §3 | 7.578 | 0 | OK |
| Seção: comparecimento na origem dentro do intervalo possível | §3 | 7.578 | 0 | OK |
| Zona: soma das seções na origem = base de comparecimento | §3 | 78 | 1 | ATENÇÃO |
| Seções com ajuste residual (inconsistência irredutível entre as bases) | §3 | 7.578 | 0 | OK |
| Pares de zonas: alocado = alocável | §4 | 4.179 | 0 | OK |
| Divergências zona-turno: componentes contábeis somam a diferença | §4 | 78 | 0 | OK |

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
| 1 | comparecimento: não explicada (irrisória) | pendente, tolerada | 1 | 0 | -1 |

**Concentração das diferenças de comparecimento**

| Turno | Zonas com dif. de comparecimento | Σ|dif.| | Σ|dif.| nas 10 maiores | Saldo no exterior | Saldo total |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 0 | -1 |

**Maiores resíduos**

| Turno | UF | Município | Zona | Dif. aptos | Dif. comp. | Motivo |
|---|---:|---:|---:|---:|---:|---:|
| 1 | AC | 1473 | 5 | 0 | -1 | comparecimento: não explicada (irrisória) |

Cadastro (origem): 1.015.871 aptos; oficial nas seções instaladas: 1.015.263; seções do cadastro sem resultado oficial: 0, com 0 aptos.

## Divergências entre a soma das seções na origem e a base de comparecimento

| Classe | Zona-turno | Σ|dif.| | Saldo | Σ|resíduo da conversão| | Σ|não distribuídos| | Σ|seções inexistentes| | Σ|ajuste residual| |
|---|---:|---:|---:|---:|---:|---:|---:|
| resíduo da conversão para o destino | 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Total: 1 combinações zona-turno, 1 eleitores em módulo. Identidade contábil conferida em todas as combinações (ver §4).

**Seções citadas só nas transferências**

| Lado | UF | Município | Seções | Transferidos | Votantes alocados |
|---|---:|---:|---:|---:|---:|
| destino | SP | 70971 | 7 | 21 | 19 |
| destino | RO | 132 | 1 | 2 | 1 |
| destino | DF | 97012 | 145 | 399 | 369 |
| destino | SC | 80390 | 20 | 49 | 41 |
| destino | MT | 89850 | 6 | 16 | 15 |
| destino | RJ | 58475 | 2 | 4 | 4 |
| destino | SC | 80470 | 9 | 27 | 23 |
| destino | PA | 5355 | 11 | 32 | 28 |
| destino | MS | 90735 | 3 | 16 | 16 |
| destino | SP | 64750 | 1 | 2 | 2 |
| destino | SP | 66192 | 3 | 6 | 6 |
| destino | MA | 7579 | 2 | 11 | 7 |
| destino | BA | 39659 | 2 | 3 | 3 |
| destino | SP | 66818 | 1 | 2 | 2 |
| destino | MG | 48658 | 1 | 2 | 2 |
| destino | PE | 24910 | 2 | 7 | 7 |
| destino | RJ | 58190 | 2 | 3 | 3 |
| destino | SP | 70777 | 2 | 4 | 4 |
| destino | MT | 91677 | 3 | 8 | 8 |
| destino | PA | 4472 | 1 | 2 | 2 |
| destino | PR | 77771 | 2 | 6 | 5 |
| destino | SP | 71579 | 1 | 2 | 2 |
| destino | MG | 46256 | 3 | 6 | 6 |
| destino | MG | 50911 | 2 | 4 | 4 |
| destino | PA | 4154 | 1 | 2 | 0 |
| destino | MG | 44458 | 2 | 4 | 4 |
| destino | RN | 17795 | 10 | 16 | 16 |
| destino | SC | 83275 | 12 | 47 | 41 |
| destino | PR | 75353 | 54 | 112 | 97 |
| destino | SP | 69299 | 3 | 8 | 7 |
| destino | MG | 47333 | 3 | 10 | 9 |
| destino | ES | 56235 | 1 | 2 | 2 |
| destino | SP | 65897 | 1 | 2 | 2 |
| destino | SC | 80551 | 1 | 2 | 1 |
| destino | MG | 40029 | 1 | 2 | 2 |
| destino | PB | 19810 | 7 | 20 | 18 |
| destino | ES | 57053 | 4 | 7 | 7 |
| destino | MG | 41238 | 16 | 34 | 28 |
| destino | SP | 67130 | 1 | 2 | 2 |
| destino | BA | 38490 | 12 | 27 | 26 |
| destino | CE | 13730 | 3 | 6 | 6 |
| destino | SP | 71455 | 1 | 4 | 4 |
| destino | AM | 2674 | 1 | 2 | 2 |
| destino | PR | 75833 | 2 | 4 | 4 |
| destino | SP | 64254 | 2 | 5 | 5 |
| destino | PE | 24570 | 3 | 6 | 6 |
| destino | ES | 56472 | 1 | 2 | 0 |
| destino | SC | 82333 | 5 | 28 | 24 |
| destino | GO | 92274 | 7 | 18 | 12 |
| destino | MT | 91510 | 3 | 7 | 7 |
| destino | ES | 57037 | 10 | 25 | 25 |
| destino | PA | 5835 | 2 | 4 | 2 |
| destino | PR | 79278 | 4 | 8 | 7 |
| destino | RJ | 59250 | 3 | 6 | 6 |
| destino | PR | 75132 | 4 | 16 | 13 |
| destino | RJ | 58971 | 3 | 5 | 4 |
| destino | GO | 94455 | 2 | 5 | 4 |
| destino | BA | 33634 | 4 | 8 | 8 |
| destino | MG | 49590 | 1 | 2 | 2 |
| destino | PA | 4642 | 1 | 2 | 2 |
| destino | RS | 89630 | 1 | 2 | 2 |
| destino | SP | 71072 | 90 | 187 | 167 |
| destino | MT | 90670 | 12 | 40 | 28 |
| destino | SC | 80810 | 3 | 14 | 10 |
| destino | PA | 4022 | 1 | 2 | 2 |
| destino | AM | 98418 | 1 | 2 | 2 |
| destino | MA | 9377 | 1 | 3 | 3 |
| destino | SP | 69698 | 6 | 12 | 11 |
| destino | SP | 69213 | 1 | 2 | 2 |
| destino | PE | 25135 | 1 | 2 | 0 |
| destino | GO | 93343 | 1 | 2 | 2 |
| destino | RJ | 60011 | 52 | 110 | 104 |
| destino | PI | 12190 | 6 | 15 | 12 |
| destino | PR | 76678 | 10 | 21 | 18 |
| destino | RJ | 58637 | 1 | 2 | 1 |
| destino | RJ | 58653 | 10 | 22 | 21 |
| destino | MS | 90514 | 6 | 23 | 19 |
| destino | PR | 76910 | 13 | 52 | 46 |
| destino | CE | 15598 | 4 | 6 | 2 |
| destino | BA | 36854 | 1 | 2 | 2 |
| destino | RO | 51 | 1 | 6 | 6 |
| destino | RJ | 58394 | 2 | 4 | 4 |
| destino | RS | 85111 | 1 | 2 | 2 |
| destino | MG | 43710 | 1 | 2 | 2 |
| destino | AM | 98477 | 1 | 2 | 2 |
| destino | RJ | 58076 | 1 | 4 | 4 |
| destino | SP | 70718 | 4 | 6 | 5 |
| destino | MG | 54135 | 1 | 1 | 0 |
| destino | PA | 4251 | 3 | 6 | 6 |
| destino | PI | 11533 | 2 | 4 | 4 |
| destino | TO | 92410 | 1 | 2 | 2 |
| destino | AM | 2550 | 121 | 286 | 247 |
| destino | BA | 35971 | 1 | 2 | 2 |
| destino | SP | 70572 | 3 | 7 | 7 |
| destino | PA | 4278 | 27 | 66 | 58 |
| destino | GO | 93734 | 45 | 132 | 113 |
| destino | MA | 8303 | 2 | 2 | 2 |
| destino | PE | 25216 | 2 | 5 | 5 |
| destino | SC | 81612 | 12 | 67 | 58 |
| destino | CE | 13056 | 1 | 2 | 2 |
| destino | SP | 70750 | 3 | 4 | 4 |
| destino | SP | 62499 | 1 | 2 | 0 |
| destino | RN | 17590 | 2 | 5 | 5 |
| destino | CE | 14478 | 6 | 15 | 11 |
| destino | BA | 38075 | 4 | 5 | 3 |
| destino | SP | 63118 | 1 | 1 | 1 |
| destino | CE | 13692 | 1 | 2 | 2 |
| destino | SP | 61727 | 1 | 2 | 2 |
| destino | SC | 83674 | 1 | 2 | 2 |
| destino | RS | 86835 | 1 | 2 | 2 |
| destino | MT | 98310 | 1 | 2 | 1 |
| destino | SC | 81795 | 20 | 63 | 51 |
| destino | CE | 13897 | 43 | 135 | 123 |
| destino | SC | 81051 | 33 | 86 | 78 |
| destino | PA | 4839 | 6 | 12 | 10 |
| destino | RS | 88013 | 20 | 44 | 35 |
| destino | BA | 35734 | 2 | 6 | 6 |
| destino | BA | 33596 | 1 | 2 | 1 |
| destino | SP | 66397 | 4 | 9 | 8 |
| destino | BA | 35157 | 1 | 4 | 4 |
| destino | PB | 20516 | 47 | 334 | 303 |
| destino | BA | 39934 | 2 | 6 | 3 |
| destino | SP | 62910 | 10 | 21 | 18 |
| destino | SP | 64777 | 5 | 20 | 17 |
| destino | SP | 70998 | 9 | 19 | 17 |
| destino | SP | 62510 | 1 | 4 | 4 |
| destino | SC | 80896 | 10 | 38 | 38 |
| destino | GO | 95710 | 1 | 2 | 2 |
| destino | MA | 8893 | 1 | 4 | 4 |
| destino | SP | 65110 | 5 | 8 | 7 |
| destino | PB | 21750 | 1 | 2 | 2 |
| destino | MA | 8036 | 3 | 10 | 9 |
| destino | RS | 88153 | 1 | 2 | 2 |
| destino | ES | 56995 | 2 | 6 | 6 |
| destino | SP | 70793 | 2 | 4 | 4 |
| destino | RJ | 58530 | 4 | 10 | 10 |
| destino | SE | 31054 | 7 | 34 | 29 |
| destino | RJ | 59153 | 1 | 2 | 2 |
| destino | RJ | 58130 | 3 | 8 | 8 |
| destino | GO | 96253 | 1 | 2 | 2 |
| destino | GO | 92215 | 7 | 18 | 15 |
| destino | RS | 87718 | 4 | 10 | 8 |
| destino | BA | 34134 | 2 | 3 | 3 |
| destino | AL | 27855 | 21 | 43 | 40 |
| destino | RS | 87858 | 2 | 4 | 4 |
| destino | MA | 9210 | 8 | 19 | 17 |
| destino | RS | 85898 | 1 | 2 | 2 |
| destino | SP | 61310 | 1 | 4 | 4 |
| destino | SP | 67890 | 4 | 4 | 4 |
| destino | SP | 65455 | 1 | 4 | 4 |
| destino | RJ | 58335 | 3 | 5 | 5 |
| destino | SE | 31631 | 1 | 2 | 2 |
| destino | SP | 62197 | 3 | 6 | 6 |
| destino | MG | 54038 | 11 | 26 | 21 |
| destino | PE | 23817 | 3 | 8 | 6 |
| destino | PE | 25313 | 12 | 54 | 48 |
| destino | SC | 81752 | 2 | 14 | 11 |
| destino | PR | 74934 | 9 | 21 | 20 |
| destino | RS | 88412 | 3 | 17 | 12 |
| destino | SP | 62138 | 2 | 4 | 4 |
| destino | CE | 15857 | 4 | 13 | 12 |
| destino | SP | 67156 | 2 | 4 | 4 |
| destino | SP | 65790 | 1 | 4 | 4 |
| destino | MG | 53430 | 1 | 2 | 2 |
| destino | RO | 19 | 1 | 2 | 2 |
| destino | PE | 23574 | 1 | 4 | 2 |
| destino | SP | 71838 | 2 | 6 | 6 |
| destino | RS | 89010 | 2 | 6 | 6 |
| destino | PR | 75639 | 18 | 66 | 54 |
| destino | MG | 45535 | 2 | 3 | 3 |
| destino | MG | 45217 | 1 | 2 | 2 |
| destino | MG | 50490 | 2 | 4 | 3 |
| destino | SP | 69795 | 1 | 2 | 2 |
| destino | MG | 54011 | 1 | 2 | 2 |
| destino | TO | 73440 | 3 | 9 | 7 |
| destino | RO | 35 | 53 | 146 | 115 |
| destino | PR | 78859 | 9 | 28 | 28 |
| destino | RJ | 58696 | 5 | 14 | 14 |
| destino | RN | 17612 | 17 | 46 | 42 |
| destino | AP | 6050 | 3 | 6 | 5 |
| destino | PE | 26298 | 1 | 2 | 2 |
| destino | RS | 87912 | 4 | 6 | 6 |
| destino | SC | 81833 | 4 | 14 | 14 |
| destino | PE | 30015 | 1 | 2 | 1 |
| destino | RJ | 58378 | 1 | 2 | 2 |
| destino | RJ | 58670 | 1 | 2 | 2 |
| origem | CE | 13730 | 1 | 2 | 2 |
| origem | MS | 90999 | 1 | 2 | 2 |
| origem | ES | 57053 | 3 | 5 | 4 |
| origem | MG | 41238 | 14 | 22 | 21 |
| origem | PB | 19810 | 10 | 20 | 20 |
| origem | PE | 23833 | 1 | 2 | 2 |
| origem | PE | 24570 | 2 | 4 | 2 |
| origem | RS | 85073 | 3 | 6 | 6 |
| origem | BA | 38490 | 15 | 28 | 28 |
| origem | MT | 90506 | 1 | 2 | 2 |
| origem | PI | 10570 | 1 | 2 | 2 |
| origem | PI | 10103 | 1 | 2 | 2 |
| origem | PR | 75833 | 2 | 4 | 3 |
| origem | SP | 71455 | 1 | 1 | 0 |
| origem | MG | 52493 | 3 | 5 | 5 |
| origem | RS | 86290 | 1 | 2 | 2 |
| origem | PR | 74950 | 4 | 6 | 6 |
| origem | RN | 17655 | 1 | 2 | 2 |
| origem | RO | 574 | 1 | 2 | 2 |
| origem | TO | 73130 | 1 | 2 | 2 |
| origem | PR | 75655 | 1 | 2 | 2 |
| origem | RS | 88234 | 1 | 2 | 2 |
| origem | AM | 2410 | 5 | 8 | 7 |
| origem | SP | 62715 | 1 | 1 | 1 |
| origem | RO | 396 | 2 | 4 | 0 |
| origem | SC | 82597 | 1 | 1 | 0 |
| origem | MG | 40290 | 1 | 2 | 2 |
| origem | PI | 10910 | 1 | 2 | 2 |
| origem | SC | 81183 | 1 | 2 | 2 |
| origem | MA | 8478 | 1 | 2 | 0 |
| origem | MG | 49212 | 1 | 2 | 2 |
| origem | SC | 83399 | 1 | 2 | 2 |
| origem | BA | 35459 | 1 | 1 | 1 |
| origem | BA | 38393 | 1 | 1 | 1 |
| origem | PA | 4278 | 17 | 33 | 24 |
| origem | AM | 2550 | 141 | 283 | 237 |
| origem | BA | 38636 | 1 | 2 | 2 |
| origem | GO | 93734 | 20 | 35 | 31 |
| origem | MT | 98310 | 1 | 2 | 0 |
| origem | PA | 4456 | 1 | 2 | 2 |
| origem | MA | 8613 | 1 | 2 | 2 |
| origem | AM | 2810 | 4 | 7 | 6 |
| origem | BA | 36510 | 1 | 2 | 2 |
| origem | RN | 17590 | 4 | 7 | 7 |
| origem | SC | 81612 | 6 | 13 | 8 |
| origem | SP | 68535 | 1 | 2 | 2 |
| origem | BA | 35971 | 3 | 6 | 6 |
| origem | MG | 41548 | 1 | 4 | 4 |
| origem | PR | 74250 | 1 | 2 | 2 |
| origem | TO | 93858 | 1 | 2 | 1 |
| origem | SP | 70750 | 1 | 2 | 0 |
| origem | PE | 25216 | 4 | 8 | 8 |
| origem | RS | 87378 | 2 | 2 | 2 |
| origem | SP | 61727 | 2 | 4 | 3 |
| origem | SP | 64157 | 1 | 2 | 2 |
| origem | SP | 61379 | 1 | 2 | 0 |
| origem | PA | 4111 | 2 | 4 | 3 |
| origem | SP | 61492 | 1 | 2 | 2 |
| origem | PB | 19755 | 1 | 2 | 2 |
| origem | AP | 6122 | 1 | 2 | 2 |
| origem | MA | 8133 | 1 | 2 | 2 |
| origem | SP | 64270 | 1 | 2 | 2 |
| origem | AM | 2232 | 3 | 6 | 6 |
| origem | RS | 87955 | 1 | 2 | 2 |
| origem | SC | 83674 | 1 | 2 | 0 |
| origem | PE | 24198 | 1 | 2 | 2 |
| origem | SP | 70475 | 2 | 3 | 3 |
| origem | PB | 21091 | 2 | 4 | 4 |
| origem | SP | 71072 | 33 | 61 | 49 |
| origem | AM | 98353 | 2 | 4 | 2 |
| origem | MA | 7315 | 1 | 2 | 2 |
| origem | MT | 90670 | 8 | 14 | 12 |
| origem | PA | 5770 | 1 | 2 | 0 |
| origem | PE | 25135 | 2 | 3 | 3 |
| origem | RS | 88692 | 2 | 4 | 4 |
| origem | AM | 2518 | 3 | 5 | 3 |
| origem | MG | 49190 | 1 | 2 | 2 |
| origem | PB | 19658 | 3 | 6 | 5 |
| origem | AM | 2690 | 4 | 8 | 8 |
| origem | RO | 159 | 2 | 4 | 4 |
| origem | CE | 13854 | 3 | 5 | 3 |
| origem | CE | 14214 | 1 | 2 | 2 |
| origem | AM | 2712 | 2 | 4 | 4 |
| origem | SP | 69213 | 1 | 1 | 1 |
| origem | ZZ | 30473 | 1 | 1 | 1 |
| origem | AM | 98418 | 9 | 17 | 13 |
| origem | MT | 91855 | 1 | 2 | 2 |
| origem | RS | 86193 | 1 | 2 | 2 |
| origem | GO | 93890 | 1 | 1 | 1 |
| origem | ES | 56979 | 1 | 1 | 1 |
| origem | ZZ | 30457 | 1 | 1 | 1 |
| origem | MS | 90654 | 1 | 2 | 1 |
| origem | AL | 27855 | 11 | 20 | 17 |
| origem | MT | 98930 | 3 | 6 | 6 |
| origem | MA | 9210 | 14 | 27 | 25 |
| origem | PE | 24171 | 1 | 2 | 1 |
| origem | SC | 82210 | 1 | 2 | 2 |
| origem | GO | 93025 | 1 | 2 | 2 |
| origem | PR | 74322 | 1 | 2 | 1 |
| origem | RS | 87858 | 1 | 2 | 2 |
| origem | RS | 89451 | 1 | 2 | 2 |
| origem | SE | 32514 | 1 | 2 | 2 |
| origem | GO | 92215 | 2 | 3 | 3 |
| origem | RS | 88102 | 1 | 2 | 2 |
| origem | RJ | 58335 | 4 | 8 | 8 |
| origem | BA | 34134 | 1 | 2 | 2 |
| origem | TO | 92045 | 1 | 2 | 2 |
| origem | PA | 4952 | 1 | 2 | 2 |
| origem | BA | 36676 | 1 | 1 | 1 |
| origem | RS | 85898 | 1 | 2 | 2 |
| origem | SP | 66214 | 1 | 2 | 2 |
| origem | SP | 61310 | 1 | 2 | 2 |
| origem | GO | 93599 | 2 | 4 | 4 |
| origem | MA | 8494 | 1 | 2 | 2 |
| origem | RS | 87718 | 1 | 2 | 2 |
| origem | RS | 88919 | 1 | 2 | 2 |
| origem | BA | 37818 | 3 | 6 | 6 |
| origem | RS | 98256 | 2 | 3 | 2 |
| origem | DF | 97012 | 95 | 168 | 133 |
| origem | PA | 4715 | 1 | 2 | 2 |
| origem | PI | 10774 | 1 | 1 | 0 |
| origem | PI | 12076 | 3 | 5 | 5 |
| origem | RO | 132 | 2 | 4 | 3 |
| origem | BA | 39390 | 2 | 4 | 4 |
| origem | MG | 48658 | 3 | 6 | 5 |
| origem | PA | 4804 | 1 | 2 | 2 |
| origem | PA | 5355 | 2 | 4 | 4 |
| origem | MA | 9059 | 1 | 2 | 2 |
| origem | RS | 84956 | 1 | 2 | 2 |
| origem | SC | 80390 | 3 | 6 | 6 |
| origem | SP | 67237 | 1 | 2 | 0 |
| origem | CE | 13404 | 1 | 1 | 0 |
| origem | SP | 66192 | 6 | 10 | 9 |
| origem | SP | 66818 | 3 | 4 | 4 |
| origem | SP | 68870 | 4 | 7 | 7 |
| origem | MA | 9652 | 1 | 2 | 2 |
| origem | CE | 13285 | 1 | 2 | 1 |
| origem | MA | 7579 | 2 | 4 | 4 |
| origem | PA | 5010 | 1 | 2 | 1 |
| origem | MS | 90735 | 2 | 4 | 4 |
| origem | RJ | 59013 | 1 | 1 | 1 |
| origem | MT | 89850 | 1 | 2 | 2 |
| origem | RN | 16454 | 1 | 2 | 2 |
| origem | MG | 48151 | 1 | 2 | 2 |
| origem | SC | 80470 | 1 | 1 | 1 |
| origem | CE | 13897 | 28 | 54 | 54 |
| origem | RJ | 59218 | 1 | 2 | 2 |
| origem | SC | 81051 | 10 | 14 | 14 |
| origem | RS | 89516 | 1 | 2 | 2 |
| origem | AM | 2259 | 2 | 4 | 4 |
| origem | RJ | 58149 | 1 | 2 | 2 |
| origem | SC | 81795 | 4 | 8 | 6 |
| origem | BA | 35734 | 4 | 7 | 7 |
| origem | CE | 15679 | 1 | 2 | 2 |
| origem | RN | 16098 | 1 | 2 | 2 |
| origem | RS | 88013 | 11 | 20 | 13 |
| origem | RN | 17213 | 1 | 2 | 2 |
| origem | PA | 4839 | 3 | 6 | 6 |
| origem | CE | 13218 | 1 | 2 | 2 |
| origem | RJ | 59030 | 1 | 2 | 2 |
| origem | MA | 7692 | 3 | 6 | 4 |
| origem | PI | 11070 | 1 | 2 | 2 |
| origem | SC | 80454 | 3 | 5 | 3 |
| origem | CE | 14931 | 1 | 2 | 2 |
| origem | MG | 42226 | 1 | 2 | 2 |
| origem | GO | 93300 | 9 | 18 | 12 |
| origem | PE | 23396 | 1 | 1 | 1 |
| origem | MS | 91731 | 2 | 2 | 2 |
| origem | MG | 41114 | 1 | 3 | 3 |
| origem | RO | 94 | 1 | 1 | 1 |
| origem | BA | 34959 | 1 | 2 | 2 |
| origem | SC | 82333 | 2 | 4 | 4 |
| origem | MA | 7072 | 1 | 2 | 2 |
| origem | AM | 2020 | 8 | 18 | 8 |
| origem | PE | 23370 | 2 | 2 | 2 |
| origem | ES | 57037 | 4 | 8 | 8 |
| origem | SC | 83550 | 1 | 2 | 2 |
| origem | PI | 12114 | 1 | 2 | 2 |
| origem | GO | 94455 | 2 | 4 | 3 |
| origem | PR | 79278 | 1 | 2 | 0 |
| origem | RJ | 58718 | 1 | 2 | 2 |
| origem | MT | 91510 | 2 | 4 | 3 |
| origem | PA | 5835 | 1 | 2 | 2 |
| origem | PR | 79359 | 1 | 2 | 2 |
| origem | RJ | 58050 | 1 | 1 | 1 |
| origem | AL | 27812 | 1 | 2 | 2 |
| origem | BA | 33634 | 1 | 2 | 2 |
| origem | RJ | 59250 | 2 | 3 | 3 |
| origem | PA | 4642 | 1 | 2 | 2 |
| origem | RJ | 58971 | 2 | 4 | 2 |
| origem | RN | 16195 | 1 | 2 | 2 |
| origem | BA | 35750 | 1 | 2 | 2 |
| origem | CE | 13501 | 1 | 2 | 2 |
| origem | RS | 86371 | 2 | 6 | 6 |
| origem | BA | 35912 | 1 | 2 | 2 |
| origem | MG | 52736 | 3 | 5 | 4 |
| origem | PA | 5673 | 1 | 2 | 0 |
| origem | PB | 19496 | 1 | 2 | 2 |
| origem | SP | 63134 | 2 | 4 | 4 |
| origem | AM | 2615 | 2 | 4 | 1 |
| origem | MS | 90212 | 2 | 4 | 4 |
| origem | GO | 95575 | 2 | 4 | 4 |
| origem | PR | 78794 | 1 | 2 | 2 |
| origem | RS | 87491 | 1 | 2 | 2 |
| origem | ES | 56294 | 1 | 2 | 2 |
| origem | PI | 10944 | 1 | 2 | 2 |
| origem | RS | 87556 | 1 | 2 | 2 |
| origem | MG | 51330 | 3 | 6 | 6 |
| origem | MS | 90492 | 1 | 2 | 2 |
| origem | RS | 85618 | 1 | 2 | 2 |
| origem | PE | 25194 | 1 | 2 | 1 |
| origem | SP | 72370 | 2 | 3 | 3 |
| origem | RS | 88137 | 1 | 2 | 2 |
| origem | PI | 11533 | 1 | 2 | 2 |
| origem | PE | 24759 | 1 | 2 | 2 |
| origem | ZZ | 29807 | 1 | 2 | 1 |
| origem | PA | 4251 | 2 | 4 | 4 |
| origem | MG | 54135 | 1 | 2 | 2 |
| origem | RS | 84859 | 1 | 2 | 2 |
| origem | SP | 70718 | 1 | 2 | 2 |
| origem | MA | 9717 | 1 | 2 | 2 |
| origem | BA | 38334 | 1 | 2 | 2 |
| origem | MT | 90484 | 1 | 2 | 2 |
| origem | TO | 92410 | 1 | 2 | 2 |
| origem | RS | 85014 | 2 | 3 | 3 |
| origem | AL | 27278 | 1 | 2 | 2 |
| origem | BA | 39934 | 1 | 2 | 1 |
| origem | PA | 4073 | 1 | 2 | 2 |
| origem | PB | 20516 | 29 | 57 | 51 |
| origem | TO | 96296 | 2 | 4 | 4 |
| origem | MS | 91316 | 1 | 2 | 0 |
| origem | SP | 62910 | 5 | 9 | 9 |
| origem | PA | 5290 | 1 | 2 | 2 |
| origem | SP | 70998 | 3 | 5 | 5 |
| origem | SP | 64777 | 3 | 6 | 5 |
| origem | MA | 9555 | 1 | 2 | 2 |
| origem | AM | 2895 | 2 | 4 | 4 |
| origem | MA | 8710 | 1 | 2 | 2 |
| origem | BA | 39012 | 1 | 2 | 2 |
| origem | BA | 36250 | 1 | 2 | 2 |
| origem | MA | 8893 | 1 | 2 | 2 |
| origem | RJ | 58424 | 1 | 2 | 2 |
| origem | SC | 80896 | 2 | 4 | 4 |
| origem | GO | 92762 | 1 | 2 | 2 |
| origem | SP | 65110 | 1 | 2 | 0 |
| origem | AM | 2534 | 4 | 8 | 8 |
| origem | SP | 71692 | 1 | 2 | 2 |
| origem | AP | 6092 | 1 | 2 | 1 |
| origem | CE | 13188 | 1 | 2 | 2 |
| origem | RS | 87661 | 1 | 4 | 4 |
| origem | RS | 88536 | 2 | 4 | 4 |
| origem | BA | 36692 | 3 | 6 | 5 |
| origem | RN | 16390 | 3 | 6 | 4 |
| origem | SP | 61638 | 3 | 4 | 4 |
| origem | PR | 75639 | 6 | 11 | 8 |
| origem | RS | 88510 | 1 | 2 | 2 |
| origem | PA | 4081 | 1 | 2 | 2 |
| origem | RJ | 58467 | 2 | 4 | 2 |
| origem | MG | 45217 | 1 | 2 | 2 |
| origem | PR | 78239 | 1 | 2 | 2 |
| origem | CE | 15016 | 1 | 2 | 0 |
| origem | MG | 50490 | 1 | 2 | 2 |
| origem | MG | 45535 | 1 | 1 | 1 |
| origem | MG | 48950 | 1 | 2 | 1 |
| origem | MG | 46477 | 1 | 2 | 2 |
| origem | RS | 89214 | 1 | 2 | 2 |
| origem | SE | 31771 | 1 | 2 | 2 |
| origem | RS | 85910 | 1 | 2 | 2 |
| origem | PE | 25712 | 1 | 1 | 0 |
| origem | AM | 2933 | 1 | 2 | 2 |
| origem | PR | 75043 | 1 | 2 | 2 |
| origem | PE | 23280 | 1 | 1 | 0 |
| origem | AM | 2178 | 2 | 4 | 4 |
| origem | PA | 4472 | 3 | 6 | 6 |
| origem | RO | 78 | 2 | 4 | 2 |
| origem | PA | 4154 | 2 | 4 | 4 |
| origem | SP | 70777 | 3 | 6 | 6 |
| origem | MG | 46256 | 1 | 2 | 2 |
| origem | PR | 77771 | 1 | 2 | 2 |
| origem | RS | 85316 | 5 | 10 | 9 |
| origem | MG | 41947 | 1 | 2 | 2 |
| origem | PI | 11550 | 1 | 2 | 2 |
| origem | SP | 68756 | 4 | 8 | 8 |
| origem | SP | 72095 | 1 | 1 | 1 |
| origem | MA | 7617 | 1 | 2 | 1 |
| origem | RJ | 58777 | 1 | 2 | 1 |
| origem | PE | 23035 | 3 | 6 | 6 |
| origem | PE | 24910 | 5 | 8 | 6 |
| origem | MA | 7110 | 1 | 2 | 0 |
| origem | MA | 8974 | 1 | 2 | 2 |
| origem | AM | 2658 | 1 | 2 | 0 |
| origem | MG | 45950 | 1 | 2 | 2 |
| origem | MT | 99015 | 1 | 2 | 2 |
| origem | CE | 15695 | 1 | 2 | 1 |
| origem | RN | 16519 | 2 | 4 | 4 |
| origem | PR | 77518 | 3 | 3 | 3 |
| origem | MG | 40690 | 1 | 2 | 1 |
| origem | MG | 42455 | 1 | 2 | 2 |
| origem | TO | 92185 | 2 | 4 | 4 |
| origem | SC | 83275 | 3 | 6 | 6 |
| origem | AM | 2313 | 7 | 16 | 12 |
| origem | CE | 13951 | 1 | 2 | 2 |
| origem | MA | 7234 | 1 | 2 | 2 |
| origem | AM | 2054 | 2 | 4 | 4 |
| origem | MA | 7277 | 2 | 4 | 4 |
| origem | MG | 47333 | 8 | 15 | 13 |
| origem | PI | 12629 | 2 | 4 | 4 |
| origem | PR | 75353 | 13 | 23 | 18 |
| origem | AM | 2399 | 2 | 4 | 3 |
| origem | MT | 90077 | 1 | 2 | 2 |
| origem | ES | 56235 | 2 | 4 | 4 |
| origem | PI | 12157 | 1 | 2 | 2 |
| origem | SP | 69299 | 2 | 6 | 5 |
| origem | SC | 81655 | 1 | 2 | 1 |
| origem | AM | 2097 | 3 | 6 | 2 |
| origem | RJ | 58831 | 5 | 10 | 10 |
| origem | SE | 31690 | 1 | 2 | 2 |
| origem | AM | 2356 | 2 | 4 | 4 |
| origem | MG | 46752 | 1 | 2 | 2 |
| origem | PR | 77259 | 7 | 7 | 7 |
| origem | RN | 17795 | 2 | 4 | 4 |
| origem | SP | 64696 | 1 | 1 | 1 |
| origem | BA | 36455 | 1 | 1 | 1 |
| origem | PE | 23019 | 1 | 1 | 1 |
| origem | AP | 6050 | 7 | 14 | 10 |
| origem | RN | 17612 | 19 | 38 | 30 |
| origem | RO | 35 | 40 | 80 | 68 |
| origem | RJ | 58670 | 3 | 6 | 6 |
| origem | PA | 5177 | 1 | 2 | 2 |
| origem | TO | 95290 | 1 | 2 | 2 |
| origem | AM | 2798 | 1 | 2 | 2 |
| origem | RS | 87912 | 2 | 4 | 2 |
| origem | RJ | 58017 | 1 | 2 | 2 |
| origem | RJ | 58696 | 4 | 8 | 8 |
| origem | AP | 6130 | 1 | 2 | 2 |
| origem | AM | 2070 | 2 | 4 | 3 |
| origem | MA | 7633 | 2 | 4 | 4 |
| origem | ZZ | 29661 | 1 | 2 | 2 |
| origem | RS | 86240 | 1 | 2 | 1 |
| origem | MA | 9393 | 1 | 2 | 2 |
| origem | ES | 57010 | 1 | 2 | 2 |
| origem | GO | 93254 | 1 | 2 | 2 |
| origem | SC | 80489 | 1 | 2 | 1 |
| origem | SC | 80985 | 1 | 2 | 2 |
| origem | TO | 73440 | 3 | 6 | 6 |
| origem | MS | 91880 | 1 | 2 | 2 |
| origem | AL | 28339 | 1 | 2 | 2 |
| origem | PA | 4294 | 1 | 2 | 1 |
| origem | MG | 48178 | 2 | 4 | 4 |
| origem | MA | 8117 | 1 | 2 | 1 |
| origem | BA | 34452 | 1 | 1 | 0 |
| origem | MA | 7463 | 1 | 2 | 2 |
| origem | PR | 78859 | 2 | 2 | 2 |
| origem | RO | 51 | 3 | 6 | 4 |
| origem | MS | 90514 | 14 | 24 | 20 |
| origem | MT | 90743 | 1 | 2 | 2 |
| origem | RJ | 60011 | 55 | 103 | 96 |
| origem | AM | 2151 | 4 | 8 | 7 |
| origem | MG | 43710 | 1 | 2 | 2 |
| origem | PR | 76678 | 2 | 4 | 0 |
| origem | CE | 15598 | 5 | 10 | 10 |
| origem | MT | 90409 | 1 | 2 | 2 |
| origem | BA | 36854 | 3 | 6 | 5 |
| origem | PE | 24058 | 1 | 2 | 2 |
| origem | PI | 12190 | 10 | 18 | 16 |
| origem | SP | 63878 | 1 | 2 | 2 |
| origem | RN | 16225 | 1 | 2 | 2 |
| origem | PI | 10855 | 1 | 2 | 2 |
| origem | CE | 15377 | 1 | 2 | 2 |
| origem | RN | 18236 | 1 | 2 | 2 |
| origem | RS | 85111 | 1 | 2 | 1 |
| origem | MA | 7897 | 1 | 2 | 2 |
| origem | MG | 43877 | 1 | 2 | 2 |
| origem | MA | 7560 | 1 | 2 | 1 |
| origem | PE | 24953 | 1 | 2 | 2 |
| origem | AM | 2011 | 3 | 6 | 2 |
| origem | GO | 92894 | 1 | 2 | 2 |
| origem | RJ | 58653 | 6 | 12 | 12 |
| origem | PE | 24899 | 1 | 2 | 2 |
| origem | RS | 86134 | 1 | 2 | 2 |
| origem | RS | 88404 | 1 | 2 | 0 |
| origem | PR | 76910 | 11 | 19 | 18 |
| origem | MA | 7099 | 1 | 2 | 2 |
| origem | BA | 36137 | 1 | 2 | 2 |
| origem | PA | 4006 | 1 | 1 | 1 |
| origem | AM | 98477 | 2 | 4 | 4 |
| origem | SC | 80870 | 1 | 1 | 1 |
| origem | PE | 25313 | 22 | 48 | 43 |
| origem | RS | 88412 | 10 | 19 | 19 |
| origem | ZZ | 30341 | 2 | 3 | 1 |
| origem | CE | 15857 | 2 | 2 | 2 |
| origem | MG | 47635 | 1 | 2 | 1 |
| origem | RO | 299 | 3 | 6 | 6 |
| origem | SC | 81752 | 12 | 15 | 14 |
| origem | SP | 71838 | 5 | 10 | 10 |
| origem | PE | 23817 | 8 | 16 | 16 |
| origem | SP | 67377 | 1 | 2 | 2 |
| origem | AM | 2836 | 4 | 8 | 7 |
| origem | MG | 43613 | 1 | 2 | 2 |
| origem | RS | 86177 | 1 | 2 | 2 |
| origem | PI | 12220 | 2 | 4 | 4 |
| origem | MT | 90476 | 1 | 2 | 2 |
| origem | RN | 18376 | 1 | 2 | 2 |
| origem | AL | 27898 | 1 | 2 | 2 |
| origem | MG | 54038 | 1 | 2 | 2 |
| origem | RO | 19 | 3 | 6 | 6 |
| origem | MG | 54070 | 1 | 2 | 2 |
| origem | PR | 74934 | 1 | 2 | 2 |
| origem | AL | 27936 | 1 | 2 | 1 |
| origem | PA | 4405 | 1 | 2 | 2 |
| origem | PB | 19801 | 1 | 2 | 2 |
| origem | RJ | 58041 | 3 | 5 | 4 |
| origem | RJ | 59153 | 2 | 4 | 4 |
| origem | MS | 91650 | 1 | 2 | 2 |
| origem | SE | 31054 | 7 | 13 | 11 |
| origem | SP | 70793 | 1 | 2 | 1 |
| origem | RJ | 58530 | 3 | 6 | 3 |
| origem | SP | 62170 | 1 | 2 | 0 |
| origem | PI | 11592 | 1 | 2 | 2 |
| origem | RS | 87386 | 1 | 2 | 2 |
| origem | MA | 8036 | 1 | 2 | 2 |
| origem | MG | 54275 | 3 | 5 | 5 |
| origem | PI | 12319 | 1 | 2 | 2 |
| origem | BA | 33138 | 1 | 2 | 2 |
| origem | GO | 94331 | 1 | 2 | 2 |
| origem | BA | 30759 | 1 | 2 | 2 |
| origem | PA | 4774 | 1 | 2 | 2 |
| origem | GO | 93955 | 1 | 2 | 2 |
| origem | PB | 21172 | 1 | 2 | 2 |
| origem | RJ | 58130 | 1 | 2 | 2 |
| origem | BA | 35130 | 3 | 6 | 2 |
| origem | RS | 88153 | 1 | 2 | 2 |
| origem | SP | 70270 | 1 | 2 | 2 |
| origem | ES | 56995 | 2 | 3 | 2 |
| origem | CE | 13480 | 1 | 2 | 2 |
| origem | PA | 5754 | 1 | 1 | 0 |
| origem | SP | 63037 | 2 | 4 | 4 |
| origem | PR | 78719 | 1 | 2 | 2 |
| origem | PA | 4910 | 1 | 1 | 0 |

Votantes da base por par de zonas não distribuídos por seção: 0, em 0 pares de zonas (detalhe em `pares_zonas_AC_RR.parquet`).

**Uso no IPF (etapa 09):** margens por zona e grupo observadas; comparecimento por seção harmonizado à soma da zona; exterior como estrato separado.

## Impacto sobre o notebook 07

Os limites do 07 usam o cadastro por seção e a base de comparecimento por zona e grupo, ambos no critério da origem. A soma das seções na origem reproduz a base de comparecimento em 77 de 78 combinações de zona e turno. Os limites valem, portanto, para o universo da origem, que é o do IPF da etapa 09. Para comparar com votos (destino), é preciso converter com a matriz origem-destino. Como cada eleitor de diferença muda o mínimo ou o máximo de uma zona em no máximo 1, a mudança dos limites do 07 neste universo é de no máximo 1 eleitores (de 1.853.910 a 25.931.252).

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- compat08.py (sha256): b894cab1c98349da

Cada conferência indica a seção do notebook (§0 testes, §2 bases, §3 seções, §4 divergências) onde é calculada; os números deste relatório são as saídas salvas dessas células.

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
- `pares_zonas_AC_RR.parquet`: por turno, tipo e par de zonas, votantes na fonte, alocáveis, alocados e não distribuídos.
- `divergencias_origem_AC_RR.parquet`: por zona e turno, a diferença entre a soma das seções e a base de comparecimento e seus componentes contábeis.

## Limites

- Por seção, quantos transferidos votaram é **estimado**. O total alocável de cada par de zonas é respeitado; a distribuição entre seções é proporcional, com ajuste inteiro lexicográfico (1º menor violação, 2º menor desvio).
- O intervalo de cada seção (mínimo e máximo) é um limite externo e não depende dessa estimativa.
- Ajuste inteiro nas seções que a divisão proporcional deixava fora de 0 a cadastro: 9 seções-turno violadas antes, 48 pares alterados (de 2.469 reotimizados), 0 violadas depois; nessas, o valor foi limitado ao intervalo possível e o ajuste está em `ajuste_residual` (soma: 0).
