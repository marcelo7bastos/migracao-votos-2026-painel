# 11 · Matriz de transição de votos

Gerado em 02/12/2026 03:25 pelo notebook `11_matriz_transicao.ipynb` · seções instaladas nos dois turnos (destino)

## Testes sintéticos (§0)

| Teste sintético | Resultado | Detalhe |
|---|---:|---:|
| Matriz comum a todas as seções e margens exatas: o LP recupera P | OK | erro máx. 8.83e-13 |
| Erro de previsão ~ 0 quando o modelo é verdadeiro | OK | 8.71e-15 |
| Matriz B0: linhas somam 1 e não há fluxos negativos | OK |  |
| Limites de identificação de cada fluxo contêm o fluxo verdadeiro | OK |  |
| Com heterogeneidade moderada, o LP recupera os fluxos melhor que o B0 | OK | LP 1.60% × B0 12.23% |
| Restrição sobre quem votou no 1º turno e se absteve no 2º é respeitada | OK | 34009 × 34009 |
| Decomposição do ganho de Flávio fecha com a diferença entre os turnos | OK |  |
| Decomposição do ganho de Lula fecha com a diferença entre os turnos | OK |  |

## Erro fora do ajuste — 5 partes de municípios (§2)

| Modelo | **Erro fora do ajuste** | Flávio | Lula | Branco | Nulo | Abstenção |
|---|---:|---:|---:|---:|---:|---:|
| B0 · regra proporcional | **3,508%** | 0,870 | 1,068 | 0,235 | 0,363 | 0,971 |
| M1 · LP nacional | **3,233%** | 0,830 | 0,907 | 0,206 | 0,313 | 0,976 |
| M2 · LP por região | **3,040%** | 0,775 | 0,851 | 0,204 | 0,304 | 0,906 |
| M3 · LP por UF | **2,956%** | 0,760 | 0,836 | 0,203 | 0,284 | 0,872 |

## Simulação com fluxos conhecidos (§3)

| Modelo | Erro nos fluxos nacionais (simulação) | Abstenção→Lula | Abstenção→Flávio | Cury→Lula | Cury→Flávio | Renan→Flávio | Caiado→Flávio | Flávio→Lula | Lula→Flávio | Lula→Abstenção | Flávio→Abstenção |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Verdade** |  | 2.506.544 | 175.205 | 1.873.937 | 748.203 | 1.257.818 | 1.430.212 | 1.248 | 3.141 | 1.468 | 198.414 |
| B0 · regra proporcional | 4,386% | 2.058.497 | 749.479 | 2.528.106 | 920.459 | 714.209 | 695.343 | 0 | 0 | 0 | 0 |
| M1 · LP nacional | 0,603% | 2.539.201 | 95.583 | 1.934.346 | 716.470 | 1.285.317 | 1.481.401 | 0 | 0 | 0 | 0 |
| M2 · LP por região | 0,462% | 2.477.926 | 146.692 | 1.919.734 | 719.334 | 1.286.504 | 1.474.681 | 8.390 | 857 | 28.713 | 7.215 |
| M3 · LP por UF | 0,512% | 2.666.282 | 187.207 | 1.853.530 | 737.819 | 1.276.148 | 1.476.637 | 93.444 | 11.363 | 37.290 | 34.133 |

## Seleção (§4)

| Modelo | Erro fora do ajuste | Melhor que B0? | Erro nos fluxos simulados | Melhor que B0? | Selecionado |
|---|---:|---:|---:|---:|---:|
| B0 · regra proporcional | 3,508% | — | 4,386% | — |  |
| M1 · LP nacional | 3,233% | sim | 0,603% | sim |  |
| M2 · LP por região | 3,040% | sim | 0,462% | sim |  |
| M3 · LP por UF | 2,956% | sim | 0,512% | sim | **sim** |

## Fluxos nacionais estimados — M3 · LP por UF (§5)

| 1º turno → 2º turno | Flávio | Lula | Branco | Nulo | Abstenção | Total 1º turno |
|---|---:|---:|---:|---:|---:|---:|
| Flávio | 55.380.070 | 113.376 | 69.095 | 104.348 | 437.520 | 56.104.409 |
| Lula | 0 | 53.292.455 | 7.309 | 87.595 | 491.810 | 53.879.169 |
| Cury | 894.992 | 1.766.799 | 239.628 | 297.813 | 249.334 | 3.448.566 |
| Renan | 820.584 | 1.084.580 | 141.392 | 340.879 | 288.398 | 2.675.833 |
| Caiado | 1.315.338 | 842.835 | 130.632 | 176.498 | 139.848 | 2.605.151 |
| Zema | 264.223 | 22.067 | 2.431 | 29.869 | 7.892 | 326.482 |
| Outros 6 | 22.308 | 211.715 | 3.914 | 17.852 | 4.858 | 260.648 |
| Branco | 32.436 | 1.517.029 | 575.762 | 60.983 | 114.612 | 2.300.821 |
| Nulo | 83.349 | 2.005.698 | 77.292 | 1.388.329 | 119.639 | 3.674.307 |
| Abstenção | 1.012.740 | 3.399.677 | 183.042 | 219.139 | 28.655.095 | 33.469.693 |
| **Total 2º turno** | **59.826.041** | **64.256.232** | **1.430.496** | **2.723.305** | **30.509.005** | 158.745.079 |

## Limites de identificação de cada fluxo (§5)

| 1º turno → 2º turno | Flávio | Lula | Branco | Nulo | Abstenção |
|---|---:|---:|---:|---:|---:|
| Flávio | 2.860.912 – 55.721.821 | 28 – 43.630.511 | 0 – 1.430.468 | 0 – 2.721.568 | 1.035 – 28.781.064 |
| Lula | 24 – 39.531.058 | 5.281.369 – 53.820.538 | 0 – 1.430.487 | 0 – 2.723.299 | 2.380 – 28.973.359 |
| Cury | 0 – 3.448.457 | 0 – 3.448.559 | 0 – 1.333.384 | 0 – 2.200.415 | 0 – 3.448.200 |
| Renan | 0 – 2.675.809 | 0 – 2.675.828 | 0 – 1.208.944 | 0 – 1.860.212 | 0 – 2.675.314 |
| Caiado | 1 – 2.604.790 | 0 – 2.605.090 | 0 – 1.142.471 | 0 – 1.672.218 | 0 – 2.603.074 |
| Zema | 0 – 326.482 | 0 – 326.482 | 0 – 266.752 | 0 – 307.907 | 0 – 326.481 |
| Outros 6 | 0 – 260.645 | 0 – 260.648 | 0 – 231.244 | 0 – 253.510 | 0 – 260.648 |
| Branco | 0 – 2.300.755 | 0 – 2.300.815 | 0 – 1.268.428 | 0 – 1.777.097 | 0 – 2.300.698 |
| Nulo | 0 – 3.671.029 | 4 – 3.674.293 | 0 – 1.328.820 | 0 – 2.425.259 | 0 – 3.673.700 |
| Abstenção | 230 – 31.500.581 | 4.550 – 32.507.332 | 0 – 1.430.462 | 0 – 2.723.125 | 218.489 – 29.850.307 |

## Decomposição do ganho líquido (§5)

| Modelo | Candidato | do outro finalista | de outros candidatos | de brancos e nulos | de abstencionistas | para o outro finalista | para branco/nulo | para abstenção | **Ganho líquido** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0 · regra proporcional | Lula | 0 | 6.857.337 | 1.340.506 | 2.178.848 | -0 | -0 | -0 | **10.376.691** |
| B0 · regra proporcional | Flávio | 0 | 2.459.342 | 480.764 | 781.431 | -0 | -0 | -0 | **3.721.537** |
| M3 · LP por UF | Lula | 113.376 | 3.927.997 | 3.522.727 | 3.399.677 | -0 | -94.904 | -491.810 | **10.377.063** |
| M3 · LP por UF | Flávio | 0 | 3.317.445 | 115.785 | 1.012.740 | -113.376 | -173.443 | -437.520 | **3.721.632** |

## Sensibilidade aos cenários de comparecimento da etapa 10 (§6)

| Cenário (etapa 10) | Só 1º turno imposto | Lula: de abstencionistas | Lula: de outros candidatos | Lula: de Flávio | Lula: para abstenção | Flávio: de abstencionistas | Flávio: de outros candidatos | Flávio: de Lula | Flávio: para abstenção |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.853.910 | 3.387.439 | 3.944.581 | 134.850 | 516.557 | 942.717 | 3.458.211 | 0 | 480.061 |
| Alta persistência | 6.113.746 | 5.522.213 | 3.593.707 | 91.472 | 2.065.479 | 2.342.964 | 3.098.095 | 0 | 1.575.185 |
| Persistência intermediária | 11.600.325 | 8.334.485 | 3.534.587 | 86.224 | 4.285.764 | 4.475.939 | 2.789.276 | 0 | 3.413.419 |
| Independência condicional | 21.338.336 | 14.776.427 | 2.670.221 | 60.500 | 9.305.605 | 6.845.306 | 2.410.676 | 0 | 5.466.312 |
| Máximo admissível | 25.931.252 | 17.647.107 | 2.701.314 | 36.768 | 11.664.044 | 8.192.403 | 2.175.534 | 0 | 6.607.220 |

## Conferências

| Conferência | Seção | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Categorias do 1º turno somam os aptos em cada seção | §1 | 499.207 | 0 | OK |
| Categorias do 2º turno somam os aptos em cada seção | §1 | 499.207 | 0 | OK |
| Totais de Lula e Flávio iguais aos da etapa 04 | §1 | 4 | 0 | OK |
| B0 reproduz o erro de referência da etapa 06 (3,508%, ±0,0005 p.p.) | §1 | 1 | 0 | OK |
| Linhas da matriz de fluxos = totais do 1º turno (escala dos aptos do 2º) | §5 | 10 | 0 | OK |
| Colunas da matriz de fluxos = totais oficiais do 2º turno (±1 eleitor) | §5 | 5 | 0 | OK |
| Quem votou no 1º turno e se absteve no 2º dentro dos limites da etapa 07 | §5 | 1 | 0 | OK |
| Fluxos estimados dentro dos limites de identificação (Duncan–Davis) | §5 | 50 | 1 | ATENÇÃO |

## Limites

- Os fluxos são **estimativas** sob a hipótese de que a matriz é comum dentro da unidade ajustada (país, região ou UF); a heterogeneidade dentro da unidade é absorvida no erro.
- Bom desempenho nos totais por seção não garante fluxos corretos; por isso a simulação com fluxos conhecidos.
- Universo do destino (resultado oficial); os limites do 07 e os cenários do 10 estão no universo da origem (diferença: cerca de 0,5 milhão de transferidos por turno).
- O voto é secreto: nenhuma trajetória individual é observada.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- transicao11.py (sha256): 4d7171d8c74c9db5
