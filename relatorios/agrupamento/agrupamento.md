# 13 · Agrupamento das seções

Gerado em 02/12/2026 03:32 pelo notebook `13_agrupamento.ipynb` · 498.818 seções · amostra de ajuste de 60.000 seções ponderada pelos aptos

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

| k testado | ARI médio entre sementes (mín.–máx.; desvio-padrão) | ARI médio bootstrap (mín.–máx.; desvio-padrão) | ARI médio | Estável (≥ 0,8)? |
|---|---:|---:|---:|---:|
| 11 | 0,613 (0,46–0,78; dp 0,135) | 0,514 (0,48–0,54; dp 0,023) | 0,563 | não |
| 10 | 0,654 (0,46–0,95; dp 0,172) | 0,666 (0,46–0,90; dp 0,185) | 0,660 | não |
| 9 | 0,488 (0,43–0,58; dp 0,060) | 0,588 (0,42–0,65; dp 0,083) | 0,538 | não |
| 8 | 0,794 (0,57–0,94; dp 0,180) | 0,755 (0,48–0,93; dp 0,172) | 0,775 | não |
| 7 | 0,494 (0,34–0,88; dp 0,197) | 0,592 (0,51–0,87; dp 0,140) | 0,543 | não |
| 6 | 0,337 (0,24–0,41; dp 0,066) | 0,330 (0,30–0,36; dp 0,022) | 0,333 | não |
| 5 | 0,365 (0,27–0,42; dp 0,052) | 0,361 (0,24–0,43; dp 0,070) | 0,363 | não |
| 4 | 0,641 (0,41–0,99; dp 0,286) | 0,719 (0,39–0,94; dp 0,260) | 0,680 | não |
| 3 | 0,827 (0,25–1,00; dp 0,287) | 0,900 (0,81–0,95; dp 0,047) | 0,863 | sim |

## (b) Mudança eleitoral — escolha de k e estabilidade (§2)

k pela regra do BIC: 9; k final: **3** (estável).

| k | BIC |
|---|---:|
| 2 | 595.352 |
| 3 | 592.100 |
| 4 | 590.265 |
| 5 | 589.404 |
| 6 | 589.210 |
| 7 | 589.128 |
| 8 | 589.004 |
| 9 | 588.931 |
| 10 | 588.867 |
| 11 | 589.056 |
| 12 | 589.131 |

| k testado | ARI médio entre sementes (mín.–máx.; desvio-padrão) | ARI médio bootstrap (mín.–máx.; desvio-padrão) | ARI médio | Estável (≥ 0,8)? |
|---|---:|---:|---:|---:|
| 9 | 0,481 (0,43–0,53; dp 0,033) | 0,345 (0,23–0,39; dp 0,060) | 0,413 | não |
| 8 | 0,343 (0,21–0,46; dp 0,091) | 0,259 (0,20–0,35; dp 0,058) | 0,301 | não |
| 7 | 0,319 (0,18–0,47; dp 0,101) | 0,317 (0,27–0,43; dp 0,060) | 0,318 | não |
| 6 | 0,639 (0,34–0,96; dp 0,251) | 0,515 (0,34–0,63; dp 0,103) | 0,577 | não |
| 5 | 0,402 (0,30–0,55; dp 0,092) | 0,419 (0,20–0,77; dp 0,214) | 0,411 | não |
| 4 | 0,297 (0,24–0,37; dp 0,048) | 0,319 (0,24–0,51; dp 0,101) | 0,308 | não |
| 3 | 0,921 (0,68–0,99; dp 0,120) | 0,754 (0,58–0,89; dp 0,103) | 0,838 | sim |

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
| 0 | 25.733 | 4,4% | 3,38 | -1,53 | -1,74 | 3,22 | 3,34 |
| 1 | 128.470 | 26,5% | 6,28 | 4,93 | -0,32 | -2,32 | 8,56 |
| 2 | 344.615 | 69,1% | 6,84 | 1,60 | -1,43 | -2,01 | 5,00 |

### Cruzamento (a) × (b)

| Perfil \ Mudança | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 2,0% | 29,1% | 68,9% |
| 1 | 1,8% | 35,6% | 62,6% |
| 2 | 12,3% | 13,3% | 74,3% |

V de Cramér: 0,193 (seções) e 0,184 (ponderado pelos aptos do 2º turno). Percentuais da tabela ponderados pelos aptos do 2º turno.

### Robustez do contraste nas reamostragens

| Ajuste | Grupo de mudança 0 (abstenção subiu) dentro do perfil 2 (% dos aptos) | … nos demais perfis |
|---|---:|---:|
| referência | 12,3% | 2,0% |
| semente | 10,3% | 2,8% |
| semente | 15,5% | 2,8% |
| semente | 12,5% | 2,0% |
| semente | 12,8% | 2,0% |
| semente | 12,8% | 2,0% |
| bootstrap | 15,6% | 2,6% |
| bootstrap | 15,0% | 2,9% |
| bootstrap | 12,9% | 2,1% |
| bootstrap | 14,2% | 2,4% |
| bootstrap | 9,0% | 1,1% |

### Concordância por grupo

| Agrupamento | Grupo | Concordância média com a referência (10 ajustes) | Mínima |
|---|---:|---:|---:|
| (a) perfil | 0 | 94,8% | 57,3% |
| (a) perfil | 1 | 90,7% | 53,7% |
| (a) perfil | 2 | 92,8% | 60,7% |
| (b) mudança | 0 | 96,0% | 62,5% |
| (b) mudança | 1 | 89,3% | 70,3% |
| (b) mudança | 2 | 97,6% | 84,3% |

### Sensibilidade exploratória: (a) com k = 8 (abaixo do limiar de estabilidade; não interpretado como resultado)

| Grupo (k = 8) | % dos aptos | % no grupo 0 (k = 3) | % no grupo 1 (k = 3) | % no grupo 2 (k = 3) | % em mudança 0 |
|---|---:|---:|---:|---:|---:|
| 0 | 29,4% | 92,3% | 0,5% | 7,2% | 3,6% |
| 1 | 9,0% | 93,5% | 5,4% | 1,2% | 0,5% |
| 2 | 13,2% | 17,4% | 7,5% | 75,1% | 5,2% |
| 3 | 6,5% | 46,1% | 53,0% | 0,9% | 0,3% |
| 4 | 9,6% | 6,5% | 2,0% | 91,5% | 19,5% |
| 5 | 13,0% | 80,4% | 10,7% | 8,8% | 2,0% |
| 6 | 6,4% | 7,4% | 81,3% | 11,3% | 4,6% |
| 7 | 13,0% | 57,7% | 39,4% | 2,9% | 1,0% |

## Arquivo

`dados.tratados/13_agrupamento/grupos_secoes.parquet`: chave `uf, mun, zona, secao`; `grupo_perfil` (agrupamento a) e `grupo_mudanca` (agrupamento b), rótulos da partição de referência (semente 2026).

## Limites

- Agrupamentos descrevem padrões; não implicam causalidade nem comportamento individual.
- (a) usa só o cadastro (sem votos); (b) usa só votos (sem perfil): são independentes por construção.
- Sem componente espacial explícito (vizinhança entre seções): pendência. A etapa 14 usa os grupos só como descrição.
- A estabilidade à reamostragem (bootstrap) é menor que entre sementes; por isso a concordância por grupo e o contraste são reportados em todos os ajustes.
- Mistura gaussiana sobre coordenadas padronizadas; grupos instáveis não são interpretados.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- agrupamento13.py (sha256): 4ce72a39a19bfeca
