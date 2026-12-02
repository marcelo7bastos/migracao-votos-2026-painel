# 13 · Agrupamento das seções

Gerado em 02/12/2026 02:34 pelo notebook `13_agrupamento.ipynb` · 498.818 seções · amostra de ajuste de 60.000 seções ponderada pelos aptos

## Testes sintéticos (§0)

| Teste sintético | Resultado | Detalhe |
|---|---:|---:|
| Base de Helmert ortonormal e ortogonal ao vetor de uns | OK |  |
| ILR é invertível em composições sem zeros | OK |  |
| Zeros substituídos: ILR finito | OK |  |
| BIC + regra de escolha recuperam k = 3 | OK | k escolhido 3; BIC [97101, 85355, 81854, 81965, 82080, 82189 |
| Mistura gaussiana recupera os grupos (ARI > 0,95) | OK | ARI 0.999 |
| ARI = 1 para partições iguais com rótulos trocados | OK |  |
| ARI ≈ 0 para partições independentes | OK |  |
| V de Cramér = 1 para partições iguais e ≈ 0 para independentes | OK |  |

## (a) Perfil — escolha de k e estabilidade (§2)

k pela regra do BIC: 11; k final: **3** (estável).

| k | BIC |
|---|---:|
| 2 | 1.749.817 |
| 3 | 1.711.438 |
| 4 | 1.694.048 |
| 5 | 1.684.698 |
| 6 | 1.671.072 |
| 7 | 1.661.081 |
| 8 | 1.656.068 |
| 9 | 1.653.030 |
| 10 | 1.645.399 |
| 11 | 1.642.206 |
| 12 | 1.640.843 |

| k testado | ARI médio entre sementes | ARI médio bootstrap | ARI médio | Estável (≥ 0,8)? |
|---|---:|---:|---:|---:|
| 11 | 0,613 | 0,514 | 0,563 | não |
| 10 | 0,654 | 0,666 | 0,660 | não |
| 9 | 0,488 | 0,588 | 0,538 | não |
| 8 | 0,794 | 0,755 | 0,775 | não |
| 7 | 0,494 | 0,592 | 0,543 | não |
| 6 | 0,337 | 0,330 | 0,333 | não |
| 5 | 0,365 | 0,361 | 0,363 | não |
| 4 | 0,641 | 0,719 | 0,680 | não |
| 3 | 0,827 | 0,900 | 0,863 | sim |

## (b) Mudança eleitoral — escolha de k e estabilidade (§2)

k pela regra do BIC: 7; k final: **3** (estável).

| k | BIC |
|---|---:|
| 2 | -30.815 |
| 3 | -34.023 |
| 4 | -35.856 |
| 5 | -36.567 |
| 6 | -36.660 |
| 7 | -36.841 |
| 8 | -36.827 |
| 9 | -36.792 |
| 10 | -36.624 |
| 11 | -36.431 |
| 12 | -36.349 |

| k testado | ARI médio entre sementes | ARI médio bootstrap | ARI médio | Estável (≥ 0,8)? |
|---|---:|---:|---:|---:|
| 7 | 0,337 | 0,385 | 0,361 | não |
| 6 | 0,347 | 0,350 | 0,349 | não |
| 5 | 0,674 | 0,609 | 0,642 | não |
| 4 | 0,309 | 0,404 | 0,356 | não |
| 3 | 1,000 | 0,739 | 0,869 | sim |

## Descrição dos grupos (§3) [I]

### (a) Perfil

| Grupo | Seções | % dos aptos | % mulheres | % 16–24 | % 60+ | % sem fundamental | % superior | % casados | % seções no exterior |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 291.073 | 59,9% | 53,2 | 10,2 | 26,6 | 29,8 | 12,0 | 34,6 | 0,1 |
| 1 | 83.184 | 16,9% | 53,3 | 7,6 | 22,9 | 24,2 | 17,9 | 32,3 | 1,2 |
| 2 | 124.561 | 23,2% | 51,5 | 20,4 | 16,3 | 37,8 | 5,1 | 24,3 | 0,1 |

### (b) Mudança eleitoral

| Grupo | Seções | % dos aptos | Δ Lula (p.p.) | Δ Flávio (p.p.) | Δ branco+nulo (p.p.) | Δ abstenção (p.p.) | Outros candidatos no 1º (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 29.267 | 5,0% | 3,70 | -1,36 | -1,80 | 2,79 | 3,32 |
| 1 | 368.714 | 74,1% | 6,80 | 1,78 | -1,36 | -2,05 | 5,17 |
| 2 | 100.837 | 20,8% | 6,28 | 5,26 | -0,24 | -2,32 | 8,98 |

### Cruzamento (a) × (b)

| Perfil \ Mudança | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 2,4% | 75,0% | 22,6% |
| 1 | 2,2% | 68,8% | 29,1% |
| 2 | 13,8% | 76,0% | 10,2% |

V de Cramér: 0,191.

## Limites

- Agrupamentos descrevem padrões; não implicam causalidade nem comportamento individual.
- (a) usa só o cadastro (sem votos); (b) usa só votos (sem perfil): são independentes por construção.
- Sem componente espacial explícito (vizinhança entre seções): pendência.
- Mistura gaussiana sobre coordenadas padronizadas; grupos instáveis não são interpretados.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- agrupamento13.py (sha256): 4ce72a39a19bfeca
