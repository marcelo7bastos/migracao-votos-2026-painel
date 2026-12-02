# 11 · Matriz de transição de votos

Gerado em 02/12/2026 04:20 pelo notebook `11_matriz_transicao.ipynb` · seções instaladas nos dois turnos (destino)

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
| M1 · LP nacional | **3,206%** | 0,821 | 0,899 | 0,206 | 0,311 | 0,969 |
| M2 · LP por região | **3,040%** | 0,775 | 0,851 | 0,204 | 0,304 | 0,906 |
| M3 · LP por UF | **2,956%** | 0,761 | 0,836 | 0,203 | 0,284 | 0,872 |

**Por parte** (só dados do treino entram no ajuste de cada parte; nenhum limite externo na validação)

| Parte testada | Seções de treino | Seções de teste | Aptos do 2º turno no treino (margem usada) | Erro B0 | Erro M1 | Erro M2 | Erro M3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 405.992 | 93.215 | 129.246.241 | 3,514% | 3,177% | 3,007% | 2,960% |
| 1 | 387.208 | 111.999 | 122.613.671 | 3,459% | 3,208% | 3,095% | 3,056% |
| 2 | 403.253 | 95.954 | 128.498.528 | 3,447% | 3,177% | 3,017% | 2,883% |
| 3 | 385.902 | 113.305 | 122.446.326 | 3,513% | 3,165% | 2,978% | 2,914% |
| 4 | 414.473 | 84.734 | 132.175.550 | 3,633% | 3,321% | 3,115% | 2,954% |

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
| M1 · LP nacional | 3,206% | sim | 0,603% | sim |  |
| M2 · LP por região | 3,040% | sim | 0,462% | sim |  |
| M3 · LP por UF | 2,956% | sim | 0,512% | sim | **sim** |

## Fluxos nacionais estimados — M3 · LP por UF (§5)

| 1º turno → 2º turno | Flávio | Lula | Branco | Nulo | Abstenção | Total 1º turno |
|---|---:|---:|---:|---:|---:|---:|
| Flávio | 55.251.151 | 138.841 | 93.825 | 79.560 | 541.034 | 56.104.409 |
| Lula | 783 | 53.292.437 | 1.076 | 84.523 | 500.350 | 53.879.169 |
| Cury | 972.703 | 1.764.468 | 226.494 | 301.471 | 183.429 | 3.448.566 |
| Renan | 914.382 | 1.035.107 | 96.395 | 331.416 | 298.532 | 2.675.833 |
| Caiado | 1.343.397 | 873.045 | 119.548 | 159.413 | 109.748 | 2.605.151 |
| Zema | 249.316 | 11.829 | 8.621 | 34.968 | 21.749 | 326.482 |
| Outros 6 | 33.268 | 189.139 | 5.224 | 17.836 | 15.181 | 260.648 |
| Branco | 27.329 | 1.443.190 | 607.985 | 98.684 | 123.634 | 2.300.821 |
| Nulo | 73.550 | 2.115.401 | 59.808 | 1.365.294 | 60.254 | 3.674.307 |
| Abstenção | 960.161 | 3.392.776 | 211.520 | 250.140 | 28.655.095 | 33.469.693 |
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

| Modelo | Candidato | 1º turno | Retenção | do outro finalista | de outros candidatos | de brancos e nulos | de abstencionistas | para o outro finalista | para branco/nulo | para abstenção | 2º turno | **Ganho líquido** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0 · regra proporcional | Lula | 53.879.169 | 53.879.169 | 0 | 6.857.356 | 1.340.551 | 2.179.155 | -0 | -0 | -0 | 64.256.232 | **10.377.063** |
| B0 · regra proporcional | Flávio | 56.104.409 | 56.104.409 | 0 | 2.459.323 | 480.776 | 781.533 | -0 | -0 | -0 | 59.826.041 | **3.721.632** |
| M3 · LP por UF | Lula | 53.879.169 | 53.292.437 | 138.841 | 3.873.588 | 3.558.591 | 3.392.776 | -783 | -85.600 | -500.350 | 64.256.232 | **10.377.063** |
| M3 · LP por UF | Flávio | 56.104.409 | 55.251.151 | 783 | 3.513.067 | 100.879 | 960.161 | -138.841 | -173.384 | -541.034 | 59.826.041 | **3.721.632** |

## Sensibilidade aos cenários de comparecimento da etapa 10 (§6)

**Universos.** Os limites do 07 e os cenários do 10 contam quem votou só no 1º turno na **origem** (seção do cadastro); a matriz usa as seções do **destino**. Só os transferidos temporários podem ser contados de forma diferente: 560.236 votaram como transferidos no 1º turno e 549.184 no 2º (etapa 08). A diferença entre os dois universos no total de quem votou só no 1º turno é, portanto, de no máximo cerca de 0,56 milhão — 30% do piso e 2% do teto; o piso aplicado ao destino é uma aproximação dessa ordem.

| Cenário (etapa 10) | Só 1º turno imposto | Lula: de abstencionistas | Lula: de outros candidatos | Lula: de Flávio | Lula: para abstenção | Flávio: de abstencionistas | Flávio: de outros candidatos | Flávio: de Lula | Flávio: para abstenção |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.853.910 | 3.408.063 | 3.932.000 | 157.705 | 514.377 | 936.097 | 3.454.286 | 1.936 | 466.270 |
| Alta persistência | 6.113.746 | 5.501.414 | 3.496.161 | 118.502 | 1.782.435 | 2.387.458 | 3.016.850 | 24 | 1.507.321 |
| Persistência intermediária | 11.600.325 | 8.253.079 | 3.462.721 | 80.622 | 4.167.209 | 4.506.541 | 2.770.709 | 1.970 | 3.475.992 |
| Independência condicional | 21.338.336 | 14.681.285 | 2.873.251 | 66.123 | 9.279.814 | 6.917.810 | 2.226.039 | 24 | 5.346.625 |
| Máximo admissível | 25.931.252 | 17.564.788 | 2.689.399 | 45.872 | 11.679.405 | 8.323.511 | 2.276.897 | 24 | 6.832.713 |

Nota do ajuste final: {'M3': 'ajuste conjunto (amostra de 2.000 seções por unidade) com a restrição nacional do 07 e os limites de identificação de cada fluxo'}

## Conferências

| Conferência | Seção | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Categorias do 1º turno somam os aptos em cada seção | §1 | 499.207 | 0 | OK |
| Categorias do 2º turno somam os aptos em cada seção | §1 | 499.207 | 0 | OK |
| Totais de Lula e Flávio iguais aos da etapa 04 | §1 | 4 | 0 | OK |
| B0 reproduz o erro de referência da etapa 06 (3,508%, ±0,0005 p.p.) | §1 | 1 | 0 | OK |
| B0: linhas da matriz de fluxos = totais do 1º turno (escala dos aptos do 2º) | §5 | 10 | 0 | OK |
| B0: colunas = totais oficiais do 2º turno (±1 eleitor) | §5 | 5 | 0 | OK |
| B0: nenhum fluxo negativo | §5 | 50 | 0 | OK |
| B0: fluxos dentro dos limites de identificação (±1 eleitor) | §5 | 50 | 9 | ATENÇÃO |
| M3: linhas da matriz de fluxos = totais do 1º turno (escala dos aptos do 2º) | §5 | 10 | 0 | OK |
| M3: colunas = totais oficiais do 2º turno (±1 eleitor) | §5 | 5 | 0 | OK |
| M3: nenhum fluxo negativo | §5 | 50 | 0 | OK |
| M3: fluxos dentro dos limites de identificação (±1 eleitor) | §5 | 50 | 0 | OK |
| Modelo selecionado: quem votou no 1º turno e se absteve no 2º dentro dos limites da etapa 07 | §5 | 1 | 0 | OK |
| B0 · Lula: 2º turno = retenção + entradas e 1º turno = retenção + saídas | §5 | 1 | 0 | OK |
| B0 · Flávio: 2º turno = retenção + entradas e 1º turno = retenção + saídas | §5 | 1 | 0 | OK |
| M3 · Lula: 2º turno = retenção + entradas e 1º turno = retenção + saídas | §5 | 1 | 0 | OK |
| M3 · Flávio: 2º turno = retenção + entradas e 1º turno = retenção + saídas | §5 | 1 | 0 | OK |

## Limites

- Os fluxos são **estimativas** sob a hipótese de que a matriz é comum dentro da unidade ajustada (país, região ou UF); a heterogeneidade dentro da unidade é absorvida no erro.
- Bom desempenho nos totais por seção não garante fluxos corretos; por isso a simulação com fluxos conhecidos.
- Universo do destino (resultado oficial); os limites do 07 e os cenários do 10 estão no universo da origem (diferença máxima de cerca de 0,56 milhão no total de quem votou só no 1º turno).
- Os fluxos do B0 publicados usam a regra derivada na escala dos aptos do 2º turno (colunas exatas); a previsão do B0 (3,508%) usa a regra original da etapa 06.
- Sementes: amostras de ajuste com `numpy.random.default_rng(2026)`; simulação com semente 7.
- O voto é secreto: nenhuma trajetória individual é observada.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- transicao11.py (sha256): 4ebcbac4c159229c
