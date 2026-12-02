# 11 · Matriz de transição de votos

Gerado em 02/12/2026 02:32 pelo notebook `11_matriz_transicao.ipynb` · seções instaladas nos dois turnos (destino)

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
| **Verdade** |  | 2.984.063 | 580.621 | 1.848.228 | 959.994 | 1.040.913 | 1.348.677 | 358 | 333 | 295.871 | 415.598 |
| B0 · regra proporcional | 4,831% | 2.178.490 | 781.454 | 2.538.111 | 910.455 | 706.446 | 687.785 | 0 | 0 | 0 | 0 |
| M1 · LP nacional | 1,644% | 2.857.257 | 50.344 | 1.854.182 | 628.573 | 1.391.552 | 1.412.127 | 0 | 0 | 0 | 116.101 |
| M2 · LP por região | 0,185% | 2.979.387 | 526.704 | 1.843.635 | 946.916 | 1.025.340 | 1.339.497 | 8.268 | 13.480 | 274.885 | 343.149 |
| M3 · LP por UF | 0,182% | 2.958.213 | 535.475 | 1.840.686 | 956.917 | 1.035.382 | 1.346.717 | 30.957 | 6.929 | 270.348 | 355.765 |

## Seleção (§4)

| Modelo | Erro fora do ajuste | Melhor que B0? | Erro nos fluxos simulados | Melhor que B0? | Selecionado |
|---|---:|---:|---:|---:|---:|
| B0 · regra proporcional | 3,508% | — | 4,831% | — |  |
| M1 · LP nacional | 3,233% | sim | 1,644% | sim |  |
| M2 · LP por região | 3,040% | sim | 0,185% | sim |  |
| M3 · LP por UF | 2,956% | sim | 0,182% | sim | **sim** |

## Fluxos nacionais estimados — M3 · LP por UF (§5)

| 1º turno → 2º turno | Flávio | Lula | Branco | Nulo | Abstenção | Total 1º turno |
|---|---:|---:|---:|---:|---:|---:|
| Flávio | 55.348.404 | 110.571 | 72.887 | 80.908 | 491.639 | 56.104.409 |
| Lula | 0 | 53.296.716 | 13.308 | 81.793 | 487.352 | 53.879.169 |
| Cury | 963.933 | 1.805.914 | 230.862 | 273.637 | 174.220 | 3.448.566 |
| Renan | 873.743 | 1.057.284 | 107.245 | 315.296 | 322.265 | 2.675.833 |
| Caiado | 1.334.897 | 784.928 | 116.568 | 181.729 | 187.028 | 2.605.151 |
| Zema | 245.272 | 23.309 | 6.418 | 38.951 | 12.533 | 326.482 |
| Outros 6 | 20.733 | 172.190 | 2.093 | 23.256 | 42.375 | 260.648 |
| Branco | 39.493 | 1.455.142 | 632.920 | 98.091 | 75.175 | 2.300.821 |
| Nulo | 71.085 | 2.094.111 | 60.360 | 1.387.427 | 61.323 | 3.674.307 |
| Abstenção | 928.480 | 3.456.067 | 187.835 | 242.216 | 28.655.095 | 33.469.693 |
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
| M3 · LP por UF | Lula | 110.571 | 3.843.624 | 3.549.253 | 3.456.067 | -0 | -95.101 | -487.352 | **10.377.063** |
| M3 · LP por UF | Flávio | 0 | 3.438.578 | 110.578 | 928.480 | -110.571 | -153.795 | -491.639 | **3.721.632** |

## Sensibilidade aos cenários de comparecimento da etapa 10 (§6)

| Cenário (etapa 10) | Só 1º turno imposto | Lula: de abstencionistas | Lula: de outros candidatos | Lula: de Flávio | Lula: para abstenção | Flávio: de abstencionistas | Flávio: de outros candidatos | Flávio: de Lula | Flávio: para abstenção |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.853.910 | 3.475.347 | 3.891.857 | 138.750 | 496.568 | 943.506 | 3.412.756 | 0 | 438.860 |
| Alta persistência | 6.113.746 | 5.320.052 | 3.755.611 | 73.729 | 1.914.237 | 2.479.987 | 3.081.038 | 0 | 1.721.906 |
| Persistência intermediária | 11.600.325 | 8.547.585 | 3.264.471 | 85.619 | 4.182.001 | 4.187.671 | 2.788.914 | 0 | 3.187.400 |
| Independência condicional | 21.338.336 | 14.953.331 | 2.929.208 | 64.596 | 9.504.918 | 6.690.055 | 2.548.916 | 0 | 5.433.474 |
| Máximo admissível | 25.931.252 | 17.639.756 | 2.612.331 | 55.383 | 11.649.818 | 8.254.874 | 2.289.445 | 0 | 6.766.056 |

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
