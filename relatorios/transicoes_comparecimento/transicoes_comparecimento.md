# 10 · Mudanças de comparecimento entre os turnos

Gerado em 02/12/2026 00:56 pelo notebook `10_transicoes_comparecimento.ipynb` · universo: origem · estimativa por célula da etapa 09: I1

## Testes sintéticos (§0)

| Teste sintético | Resultado | Detalhe |
|---|---:|---:|
| θ = 0.0: estados somam N e reproduzem as margens | OK |  |
| θ = 0.0: estados não negativos e dentro de Fréchet | OK |  |
| θ = 0.3: estados somam N e reproduzem as margens | OK |  |
| θ = 0.3: estados não negativos e dentro de Fréchet | OK |  |
| θ = 1.0: estados somam N e reproduzem as margens | OK |  |
| θ = 1.0: estados não negativos e dentro de Fréchet | OK |  |
| θ = 10.0: estados somam N e reproduzem as margens | OK |  |
| θ = 10.0: estados não negativos e dentro de Fréchet | OK |  |
| θ = 50.0: estados somam N e reproduzem as margens | OK |  |
| θ = 50.0: estados não negativos e dentro de Fréchet | OK |  |
| θ = inf: estados somam N e reproduzem as margens | OK |  |
| θ = inf: estados não negativos e dentro de Fréchet | OK |  |
| θ = 1 é independência: A = c1·c2/N | OK |  |
| θ → ∞ dá min(c1, c2) e θ = 0 dá max(0, c1 + c2 − N) | OK |  |
| θ muito grande converge para o limite de permanência máxima (convergência O(θ^-1/2) quando c1 = c2) | OK | 1.95e-03 |
| A razão de chances A·X/(O1·O2) é igual a θ | OK | 12.000000 |
| Exemplo do handoff (100, 80, 85): saídas entre 0 e 15 | OK |  |
| Σ O1 diminui quando θ cresce | OK |  |
| Busca de θ (lado acima): total ≥ alvo e a menos de 0,01 | OK | θ = 2.932; resíduo 0.0051 |
| Busca de θ (lado abaixo): total ≤ alvo e a menos de 0,01 | OK | resíduo 0.0039 |
| θ por célula constante = θ escalar | OK |  |
| Com θ verdadeiro comum às células, o total de saídas identifica θ | OK | θ estimado 15.0000 |

## Total nacional em função da razão de chances θ (§1)

| θ | Só 1º turno (O1) | Só 2º turno (O2) | Dois turnos (A) | Nenhum (X) | Dentro de [1.853.910; 25.931.252]? |
|---|---:|---:|---:|---:|---:|
| 0,0 | 28.633.436 | 31.594.644 | 96.642.996 | 1.874.387 | **não** |
| 0,1 | 26.877.688 | 29.838.896 | 98.398.744 | 3.630.135 | **não** |
| 0,3 | 24.954.933 | 27.916.141 | 100.321.499 | 5.552.890 | sim |
| 1,0 | 21.338.336 | 24.299.544 | 103.938.096 | 9.169.487 | sim |
| 3,0 | 16.828.164 | 19.789.372 | 108.448.268 | 13.679.659 | sim |
| 10,0 | 11.600.325 | 14.561.533 | 113.676.107 | 18.907.498 | sim |
| 30,0 | 7.587.141 | 10.548.349 | 117.689.291 | 22.920.682 | sim |
| 50,0 | 6.113.746 | 9.074.954 | 119.162.686 | 24.394.077 | sim |
| 100,0 | 4.525.236 | 7.486.444 | 120.751.196 | 25.982.587 | sim |
| 300,0 | 2.851.712 | 5.812.920 | 122.424.720 | 27.656.111 | sim |
| 1.000,0 | 1.879.040 | 4.840.248 | 123.397.392 | 28.628.783 | sim |
| ∞ | 1.129.602 | 4.090.810 | 124.146.830 | 29.378.221 | **não** |

## Cenários (§2)

| Cenário | θ | Dois turnos | Só 1º turno | Só 2º turno | Nenhum | Admissível (limites do 07)? | Só 1º turno com a outra inicialização do IPF (sensibilidade) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.048,099 | 123.422.522 | 1.853.910 | 4.815.118 | 28.653.913 | sim | 1.863.952 |
| Alta persistência | 50,000 | 119.162.686 | 6.113.746 | 9.074.954 | 24.394.077 | sim | 6.120.252 |
| Persistência intermediária **(referência)** | 10,000 | 113.676.107 | 11.600.325 | 14.561.533 | 18.907.498 | sim | 11.600.248 |
| Independência condicional | 1,000 | 103.938.096 | 21.338.336 | 24.299.544 | 9.169.487 | sim | 21.325.156 |
| Máximo admissível | 0,187 | 99.345.180 | 25.931.252 | 28.892.460 | 4.576.571 | sim | 25.907.549 |

- **Intervalo de identificação** [L+E]: de 1.853.910 a 25.931.252 pessoas votaram só no 1º turno (cenários admissíveis; o piso e o teto vêm da etapa 07).
- **Sensibilidade à inicialização do IPF:** até 23.703 pessoas no total nacional (I1 × I3 para o mesmo θ); por recorte, ver abaixo.

| Cenário-limite | Resíduo do lado admissível (Σ O1 − piso ou teto − Σ O1), sem arredondamento |
|---|---:|
| Mínimo admissível | 0.005555 |
| Máximo admissível | 0.003291 |
- **Cenário de referência para a etapa 11:** Persistência intermediária [decisão do executor — revisar].
- Nenhum cenário é o valor verdadeiro; θ é uma hipótese de comportamento, igual em todas as células.

## Sensibilidade à inicialização do IPF por recorte (§3b)

| Recorte | Σ|I1 − I3| em só 1º turno (Persistência intermediária) | Relativo ao total | Maior diferença relativa |
|---|---:|---:|---:|
| UF | 681 | 0,006% | ZZ: 0,05% |
| Faixa etária | 4.038 | 0,035% | 16-17: 0,15% |
| Seção | 22.581 | 0,195% | — |

## Variante com θ diferente para 70+, mesmo total nacional (§3b)

| Variante | θ demais | θ 70+ | Só 1º — total | Só 1º — 70+ | Só 1º — demais | Só 2º — 70+ |
|---|---:|---:|---:|---:|---:|---:|
| θ(70+) = 0,25 × θ(demais) | 12,851 | 3,213 | 11.600.325 | 2.229.318 | 9.371.007 | 3.525.293 |
| θ(70+) = 1,00 × θ(demais) | 10,000 | 10,000 | 11.600.325 | 1.380.169 | 10.220.155 | 2.676.144 |
| θ(70+) = 4,00 × θ(demais) | 8,313 | 33,253 | 11.600.325 | 735.251 | 10.865.074 | 2.031.226 |

## Por faixa etária (§3)

| Faixa etária | Aptos | Só 1º — Mínimo admissível | Só 2º — Mínimo admissível | Só 1º — Persistência intermediária | Só 2º — Persistência intermediária | Só 1º — Máximo admissível | Só 2º — Máximo admissível |
|---|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 1.212 | 36 | 97 | 39 | 100 | 47 | 108 |
| 16-17 | 1.634.244 | 28.526 | 40.043 | 98.371 | 109.888 | 182.497 | 194.014 |
| 18-24 | 17.588.253 | 309.024 | 432.440 | 1.548.997 | 1.672.413 | 3.501.326 | 3.624.742 |
| 25-34 | 30.168.463 | 467.051 | 779.310 | 2.621.336 | 2.933.595 | 5.977.445 | 6.289.704 |
| 35-44 | 31.257.206 | 381.509 | 763.736 | 2.297.870 | 2.680.097 | 4.804.759 | 5.186.986 |
| 45-59 | 40.638.548 | 396.929 | 904.090 | 2.507.425 | 3.014.586 | 4.808.641 | 5.315.802 |
| 60-69 | 20.205.622 | 178.206 | 506.798 | 1.146.117 | 1.474.709 | 2.172.140 | 2.500.732 |
| 70+ | 17.251.915 | 92.629 | 1.388.604 | 1.380.169 | 2.676.144 | 4.484.397 | 5.780.372 |

## Por UF, cenário de referência (§3)

| UF | Aptos | Compareceu 1º | Compareceu 2º | Só 1º (Persistência intermediária) | Só 2º (Persistência intermediária) | Só 1º / compareceu 1º |
|---|---:|---:|---:|---:|---:|---:|
| AC | 614.375 | 488.896 | 454.268 | 76.288 | 41.660 | 15,60% |
| AL | 2.441.794 | 1.938.177 | 1.951.359 | 196.432 | 209.614 | 10,13% |
| AM | 2.801.182 | 2.236.887 | 2.194.341 | 266.059 | 223.513 | 11,89% |
| AP | 577.534 | 477.057 | 430.545 | 78.116 | 31.604 | 16,37% |
| BA | 11.321.005 | 9.061.403 | 9.429.686 | 738.679 | 1.106.962 | 8,15% |
| CE | 6.998.494 | 5.912.281 | 6.026.645 | 436.635 | 550.999 | 7,39% |
| DF | 2.253.132 | 1.826.344 | 1.862.590 | 161.838 | 198.084 | 8,86% |
| ES | 2.990.490 | 2.351.242 | 2.408.324 | 219.268 | 276.350 | 9,33% |
| GO | 5.080.755 | 3.971.642 | 4.047.566 | 399.624 | 475.548 | 10,06% |
| MA | 5.186.562 | 4.163.474 | 4.130.963 | 452.758 | 420.247 | 10,87% |
| MG | 16.377.659 | 12.642.220 | 13.049.485 | 1.185.330 | 1.592.595 | 9,38% |
| MS | 2.024.884 | 1.541.694 | 1.594.893 | 153.789 | 206.988 | 9,98% |
| MT | 2.638.230 | 2.052.599 | 2.085.693 | 214.016 | 247.110 | 10,43% |
| PA | 6.265.355 | 5.069.148 | 4.992.518 | 561.426 | 484.796 | 11,08% |
| PB | 3.247.397 | 2.682.877 | 2.742.508 | 209.760 | 269.391 | 7,82% |
| PE | 7.225.744 | 5.913.206 | 6.128.830 | 433.506 | 649.130 | 7,33% |
| PI | 2.708.160 | 2.244.047 | 2.243.083 | 206.007 | 205.043 | 9,18% |
| PR | 8.609.026 | 6.837.247 | 7.055.181 | 591.883 | 809.817 | 8,66% |
| RJ | 12.857.000 | 9.859.141 | 10.076.847 | 982.065 | 1.199.771 | 9,96% |
| RN | 2.660.565 | 2.171.762 | 2.233.535 | 172.898 | 234.671 | 7,96% |
| RO | 1.267.105 | 992.157 | 989.528 | 112.230 | 109.601 | 11,31% |
| RR | 401.496 | 332.756 | 308.571 | 48.260 | 24.075 | 14,50% |
| RS | 8.526.233 | 6.706.294 | 6.893.352 | 592.075 | 779.133 | 8,83% |
| SC | 5.725.753 | 4.640.135 | 4.754.327 | 386.280 | 500.472 | 8,32% |
| SE | 1.740.124 | 1.439.018 | 1.466.682 | 114.008 | 141.672 | 7,92% |
| SP | 34.104.226 | 26.414.714 | 27.346.190 | 2.428.968 | 3.360.444 | 9,20% |
| TO | 1.182.307 | 965.475 | 955.024 | 100.993 | 90.542 | 10,46% |
| ZZ | 918.876 | 344.539 | 385.106 | 81.134 | 121.701 | 23,55% |

## Conferências

| Conferência | Seção | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Células com c1 ou c2 fora de [0, N] | §1 | 37.413.013 | 0 | OK |
| Mínimo admissível: estados somam N e reproduzem c1 e c2 em todas as células | §2 | 37.413.013 | 0 | OK |
| Alta persistência: estados somam N e reproduzem c1 e c2 em todas as células | §2 | 37.413.013 | 0 | OK |
| Persistência intermediária: estados somam N e reproduzem c1 e c2 em todas as células | §2 | 37.413.013 | 0 | OK |
| Independência condicional: estados somam N e reproduzem c1 e c2 em todas as células | §2 | 37.413.013 | 0 | OK |
| Máximo admissível: estados somam N e reproduzem c1 e c2 em todas as células | §2 | 37.413.013 | 0 | OK |
| Cenários-limite do lado admissível (resíduo ≥ 0 e < 0,01) | §2 | 2 | 0 | OK |

## Arquivos

- `dados.tratados/10_transicoes/secoes_estados.parquet`: por seção e cenário, A, O1, O2 e X.
- `dados.tratados/10_transicoes/cenarios.json`: θ, totais e admissibilidade de cada cenário.

## Limites

- θ igual em todas as células é uma simplificação; a persistência real pode variar por perfil e lugar.
- As células vêm da etapa 09 (estimadas). Somados por zona × grupo, c1 e c2 reproduzem o **observado**; somados por seção, reproduzem a **margem harmonizada**, parcialmente estimada na etapa 08.
- Universo da origem: os transferidos contam na seção do cadastro.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- transicoes10.py (sha256): bbfabbd00ed4e879
