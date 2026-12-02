# Relatório final — o que mudou entre o 1º e o 2º turno da eleição presidencial de 2026

Gerado em 02/12/2026 04:30 pelo notebook `14_sankey_relatorio.ipynb`. Metodologia completa e auditável em `docs/METODOLOGIA.md`; cada número abaixo vem do artefato indicado.

> **Como ler.** [O] dado observado ou identidade contábil · [L] limite matemático garantido · [E] estimativa sob hipótese explícita · [I] associação/interpretação. O voto é secreto: nenhuma trajetória individual é observada; os fluxos entre turnos são reconstruções compatíveis com os totais.

## Resumo da leitura

**O que é certo [O].** Entre os turnos, Lula ganhou 10.376.694 votos e Flávio Bolsonaro 3.721.538. Os outros dez candidatos somavam 9.316.747 votos no 1º turno; as abstenções caíram 2.960.239, os brancos 870.302 e os nulos 950.944. O comparecimento de quem tem 70 anos ou mais subiu 7,5 pontos (de 50,9% para 58,4%), contra 0,7 a 1,6 ponto nas outras faixas (totais: `secoes_turnos.parquet`, etapa 04; comparecimento por idade: relatório da etapa 09, §5).

**O que é garantido pelos dados [L].** Pelo menos 1,85 milhão de pessoas votaram no 1º turno e não no 2º, e pelo menos 4,82 milhões fizeram o contrário (etapa 07). Os saldos escondem, portanto, movimentos nos dois sentidos. Os limites de cada fluxo de votos são largos: os dados por seção sozinhos não identificam, por exemplo, quantos eleitores de Cury foram para Lula.

**O que aparece em todos os cenários testados [E].** Modelo selecionado: LP por UF (M3), que erra 2,96% contra 3,51% do B0 em municípios fora do ajuste e recupera fluxos simulados com erro de 0,5% contra 4,4%. Comparações geradas pelo notebook a partir de `transicao.json`:

- Os dois finalistas receberam votos dos candidatos derrotados: Lula de 2,69 mi a 3,93 mi, Flávio de 2,23 mi a 3,51 mi (M3 no ajuste principal e nos 5 cenários; campo `fluxos.M3` e `sensibilidade_cenarios` de `transicao.json`). No B0 projetado, 6,86 mi e 2,46 mi.
- Eleitores de Cury: mais para **Lula** em todos os cenários testados do M3.
- Eleitores de Renan: a direção predominante muda entre os cenários do M3.
- Eleitores de Caiado: mais para **Flávio** em todos os cenários testados do M3 (no B0 projetado, que divide todos os derrotados na mesma proporção, mais para Lula).
- Eleitores de Zema: mais para **Flávio** em todos os cenários testados do M3 (no B0 projetado, que divide todos os derrotados na mesma proporção, mais para Lula).
- Brancos e nulos do 1º turno: para Lula de 1,76 mi a 3,56 mi, para Flávio de 0,02 mi a 0,12 mi (M3, todos os cenários).
- Troca direta entre os finalistas: de 0,05 mi a 0,16 mi somando os dois sentidos — pequena, e possivelmente artefato do modelo (na simulação, o M3 criou trocas espúrias dessa ordem).

**O que depende de hipóteses [E].** Quanto dos ganhos veio de quem não tinha votado no 1º turno depende fortemente de quanto as pessoas trocaram de comportamento entre os turnos, algo que nenhum dado público mede. No ajuste principal, que fica no menor movimento admissível, Lula recebeu 3,4 milhões de abstencionistas; com persistência intermediária (θ = 10), 8,3 milhões; no máximo admissível, 17,6 milhões — e, na mesma medida, perdeu mais eleitores para a abstenção. Para Flávio, de 0,9 a 8,3 milhões (`transicao.json`: `fluxos.M3` e `sensibilidade_cenarios`; tabela 3.4). **A composição "nova mobilização × conversão" do ganho de Lula não é identificada pelos dados; o ganho líquido é.**

**Associações territoriais [I].** Os ganhos de Flávio concentraram-se em seções mais escolarizadas (14,5% com superior completo, contra 12,5% na sua base do 1º turno) e mais velhas; os de Lula ficaram próximos da média do eleitorado. Um grupo de seções (4,4% dos aptos), em que a abstenção subiu e Flávio perdeu votos, está concentrado em seções de eleitorado jovem e menos escolarizado (12% dos aptos desse perfil contra 2% nos demais; 9% a 16% contra 1% a 3% nas reamostragens). São associações entre seções, não comportamento individual (`relatorios/exposicao/exposicao.md` §2; `relatorios/agrupamento/agrupamento.md` §3).

**Pendência central do objetivo original.** O interesse especial no campo, na agricultura familiar e nos assentamentos **não pôde ser respondido** com as bases do projeto: exige o método espacial do colega e dados territoriais (classificação rural das seções, localização de assentamentos) que não estão no projeto.


## 1. Resultados observados [O]

Totais oficiais nas seções instaladas nos dois turnos (`dados.tratados/06_linha_base/secoes_turnos.parquet`; conferidos com a API do TSE na etapa 04):

| Categoria | 1º turno (oficial) | 2º turno (oficial) | Diferença |
|---|---:|---:|---:|
| Flávio | 56.104.503 | 59.826.041 | 3.721.538 |
| Lula | 53.879.538 | 64.256.232 | 10.376.694 |
| Cury | 3.448.569 | – | -3.448.569 |
| Renan | 2.675.887 | – | -2.675.887 |
| Caiado | 2.605.148 | – | -2.605.148 |
| Zema | 326.488 | – | -326.488 |
| Outros 6 | 260.655 | – | -260.655 |
| Branco | 2.300.798 | 1.430.496 | -870.302 |
| Nulo | 3.674.249 | 2.723.305 | -950.944 |
| Abstenção | 33.469.244 | 30.509.005 | -2.960.239 |

## 2. Limites matemáticos [L]

- **Quem votou no 1º turno e não no 2º:** entre **1.853.910 e 25.931.252** pessoas (etapa 07, Parte A com 11 colunas; universo da origem). Quem fez o contrário: entre 4.815.118 e 28.892.460.
- **Fluxos de votos:** limites de identificação de cada fluxo nacional (soma, nas seções, dos limites de Duncan–Davis; `dados.tratados/11_transicao/transicao.json`):

| Fluxo | Limite inferior [L] | Limite superior [L] | Leitura |
|---|---:|---:|---:|
| Abstenção → Lula | 4.550 | 32.507.332 | **garantido pelos dados: > 0** |
| Abstenção → Flávio | 230 | 31.500.581 | **garantido pelos dados: > 0** |
| Cury → Lula | 0 | 3.448.559 | os dados admitem zero |
| Cury → Flávio | 0 | 3.448.457 | os dados admitem zero |
| Renan → Flávio | 0 | 2.675.809 | os dados admitem zero |
| Renan → Lula | 0 | 2.675.828 | os dados admitem zero |
| Caiado → Flávio | 1 | 2.604.790 | **garantido pelos dados: > 0** |
| Caiado → Lula | 0 | 2.605.090 | os dados admitem zero |
| Flávio → Lula | 28 | 43.630.511 | **garantido pelos dados: > 0** |
| Lula → Flávio | 24 | 39.531.058 | **garantido pelos dados: > 0** |
| Flávio → Abstenção | 1.035 | 28.781.064 | **garantido pelos dados: > 0** |
| Lula → Abstenção | 2.380 | 28.973.359 | **garantido pelos dados: > 0** |
| Branco → Lula | 0 | 2.300.815 | os dados admitem zero |
| Nulo → Lula | 4 | 3.674.293 | **garantido pelos dados: > 0** |

## 3. Estimativas [E]

### 3.1 Comparecimento: cenários (etapa 10, `dados.tratados/10_transicoes/cenarios.json`)

| Cenário (etapa 10) | θ | Só 1º turno | Só 2º turno | Admissível |
|---|---:|---:|---:|---:|
| Mínimo admissível | 1.048,099 | 1.853.910 | 4.815.118 | sim |
| Alta persistência | 50,000 | 6.113.746 | 9.074.954 | sim |
| Persistência intermediária | 10,000 | 11.600.325 | 14.561.533 | sim |
| Independência condicional | 1,000 | 21.338.336 | 24.299.544 | sim |
| Máximo admissível | 0,187 | 25.931.252 | 28.892.460 | sim |

Referência usada adiante: **θ = 10 (persistência intermediária)** — decisão do executor, a revisar; nenhum dado público identifica θ.

### 3.2 Matriz de transição de votos (etapa 11)

Desempenho fora do ajuste e na simulação com fluxos conhecidos (B0 = referência de 3,508%):

| Modelo | Erro fora do ajuste (5 partes de municípios) | Erro nos fluxos simulados |
|---|---:|---:|
| B0 · regra proporcional | 3,508% | 4,39% |
| M1 · LP nacional | 3,206% | 0,60% |
| M2 · LP por região | 3,040% | 0,46% |
| M3 · LP por UF | 2,956% | 0,51% |

Modelo selecionado pela regra definida antes: **M3 · LP por UF**.

**Fluxos nacionais estimados — M3 · LP por UF · ajuste principal** (solução de fronteira: a restrição do piso da etapa 07 ficou ativa)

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

**B0** — a regra proporcional da etapa 06 é usada **só como referência preditiva** (erro de 3,508%). Como matriz de fluxos ela é inadmissível (9 dos 50 fluxos ficam fora dos limites de identificação), por isso **não é publicada**; em seu lugar entra o **B0 projetado**, a matriz mais próxima da regra (deslocamento de 1.560.031 eleitores) que respeita as margens e os 50 limites:

| 1º turno → 2º turno | Flávio | Lula | Branco | Nulo | Abstenção | Total 1º turno |
|---|---:|---:|---:|---:|---:|---:|
| Flávio | 55.721.821 | 58.631 | 0 | 0 | 323.958 | 56.104.409 |
| Lula | 56.251 | 53.820.538 | 0 | 0 | 2.380 | 53.879.169 |
| Cury | 910.318 | 2.538.248 | 0 | 0 | 0 | 3.448.566 |
| Renan | 706.340 | 1.969.494 | 0 | 0 | 0 | 2.675.833 |
| Caiado | 687.681 | 1.917.469 | 0 | 0 | 0 | 2.605.151 |
| Zema | 86.181 | 240.301 | 0 | 0 | 0 | 326.482 |
| Outros 6 | 68.803 | 191.844 | 0 | 0 | 0 | 260.648 |
| Branco | 229.740 | 640.586 | 1.268.428 | 0 | 162.068 | 2.300.821 |
| Nulo | 251.036 | 699.966 | 127.753 | 2.425.259 | 170.292 | 3.674.307 |
| Abstenção | 1.107.871 | 2.179.155 | 34.315 | 298.046 | 29.850.307 | 33.469.693 |
| **Total 2º turno** | **59.826.041** | **64.256.232** | **1.430.496** | **2.723.305** | **30.509.005** | 158.745.079 |

### 3.3 Fluxos-chave: limites, B0, modelo e faixa nos cenários admissíveis

| Fluxo | Limites de identificação [L] | B0 projetado [E] | M3 · ajuste principal [E] | M3 · θ = 10 [E] | Modelo nos cenários admissíveis [E] |
|---|---:|---:|---:|---:|---:|
| Abstenção → Lula | 4.550 – 32.507.332 | 2.179.155 | 3.392.776 | 8.253.079 | 3.408.063 – 17.564.788 |
| Abstenção → Flávio | 230 – 31.500.581 | 1.107.871 | 960.161 | 4.506.541 | 936.097 – 8.323.511 |
| Cury → Lula | 0 – 3.448.559 | 2.538.248 | 1.764.468 | 1.761.806 | 1.671.377 – 1.837.407 |
| Cury → Flávio | 0 – 3.448.457 | 910.318 | 972.703 | 783.859 | 577.948 – 934.832 |
| Renan → Flávio | 0 – 2.675.809 | 706.340 | 914.382 | 724.256 | 521.629 – 977.298 |
| Renan → Lula | 0 – 2.675.828 | 1.969.494 | 1.035.107 | 758.463 | 411.196 – 997.411 |
| Caiado → Flávio | 1 – 2.604.790 | 687.681 | 1.343.397 | 956.287 | 727.922 – 1.317.659 |
| Caiado → Lula | 0 – 2.605.090 | 1.917.469 | 873.045 | 735.049 | 406.907 – 859.227 |
| Flávio → Lula | 28 – 43.630.511 | 58.631 | 138.841 | 80.622 | 45.872 – 157.705 |
| Lula → Flávio | 24 – 39.531.058 | 56.251 | 783 | 1.970 | 24 – 1.970 |
| Flávio → Abstenção | 1.035 – 28.781.064 | 323.958 | 541.034 | 3.475.992 | 466.270 – 6.832.713 |
| Lula → Abstenção | 2.380 – 28.973.359 | 2.380 | 500.350 | 4.167.209 | 514.377 – 11.679.405 |
| Branco → Lula | 0 – 2.300.815 | 640.586 | 1.443.190 | 1.072.930 | 810.466 – 1.500.501 |
| Nulo → Lula | 4 – 3.674.293 | 699.966 | 2.115.401 | 1.700.303 | 934.825 – 1.996.204 |

### 3.4 Decomposição do ganho líquido

| Candidato | Modelo / cenário | do outro finalista | de outros candidatos | de brancos e nulos | de abstencionistas | para o outro finalista | para branco/nulo | para abstenção | **Ganho líquido** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lula | B0 projetado | 58.631 | 6.857.356 | 1.340.551 | 2.179.155 | -56.251 | -0 | -2.380 | **10.377.063** |
| Lula | M3 (ajuste principal) | 138.841 | 3.873.588 | 3.558.591 | 3.392.776 | -783 | -85.600 | -500.350 | **10.377.063** |
| Lula | M3 · Mínimo admissível | 157.705 | 3.932.000 | 3.496.706 | 3.408.063 | -1.936 | -101.098 | -514.377 | **10.377.063** |
| Lula | M3 · Alta persistência | 118.502 | 3.496.161 | 3.086.907 | 5.501.414 | -24 | -43.462 | -1.782.435 | **10.377.063** |
| Lula | M3 · Persistência intermediária | 80.622 | 3.462.721 | 2.773.233 | 8.253.079 | -1.970 | -23.414 | -4.167.209 | **10.377.063** |
| Lula | M3 · Independência condicional | 66.123 | 2.873.251 | 2.051.560 | 14.681.285 | -24 | -15.320 | -9.279.814 | **10.377.063** |
| Lula | M3 · Máximo admissível | 45.872 | 2.689.399 | 1.764.725 | 17.564.788 | -24 | -8.293 | -11.679.405 | **10.377.063** |
| Flávio | B0 projetado | 56.251 | 2.459.323 | 480.776 | 1.107.871 | -58.631 | -0 | -323.958 | **3.721.632** |
| Flávio | M3 (ajuste principal) | 783 | 3.513.067 | 100.879 | 960.161 | -138.841 | -173.384 | -541.034 | **3.721.632** |
| Flávio | M3 · Mínimo admissível | 1.936 | 3.454.286 | 116.064 | 936.097 | -157.705 | -162.776 | -466.270 | **3.721.632** |
| Flávio | M3 · Alta persistência | 24 | 3.016.850 | 61.495 | 2.387.458 | -118.502 | -118.373 | -1.507.321 | **3.721.632** |
| Flávio | M3 · Persistência intermediária | 1.970 | 2.770.709 | 67.663 | 4.506.541 | -80.622 | -68.637 | -3.475.992 | **3.721.632** |
| Flávio | M3 · Independência condicional | 24 | 2.226.039 | 28.754 | 6.917.810 | -66.123 | -38.246 | -5.346.625 | **3.721.632** |
| Flávio | M3 · Máximo admissível | 24 | 2.276.897 | 15.126 | 8.323.511 | -45.872 | -15.342 | -6.832.713 | **3.721.632** |

## 4. Associações territoriais [I]

### 4.1 Perfil das seções onde estavam os votos e os ganhos (etapa 12)

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| 1. Sem fundamental completo | 30,7% | 33,4% | 32,9% | 30,1% | 48,4% | 28,5% | 28,3% | 26,5% | 40,3% | 26,7% | 32,2% | 30,2% | 30,9% | 30,9% |
| 2. Fundamental completo | 24,3% | 24,3% | 24,3% | 24,6% | 26,1% | 24,2% | 24,2% | 23,3% | 27,0% | 24,3% | 24,7% | 24,4% | 24,5% | 24,6% |
| 3. Médio completo | 33,6% | 32,2% | 32,6% | 34,3% | 21,9% | 34,8% | 34,9% | 35,7% | 27,4% | 35,8% | 33,5% | 34,4% | 33,2% | 33,1% |
| 4. Superior completo | 11,4% | 10,0% | 10,2% | 10,9% | 3,6% | 12,5% | 12,7% | 14,5% | 5,3% | 13,2% | 9,6% | 11,1% | 11,4% | 11,4% |

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| 16-17 | 1,0% | 1,2% | 1,1% | 0,9% | 2,7% | 0,9% | 0,9% | 0,8% | 2,1% | 0,9% | 1,0% | 0,9% | 1,0% | 1,0% |
| 18-24 | 11,1% | 11,5% | 11,4% | 11,1% | 18,7% | 10,6% | 10,6% | 10,0% | 15,8% | 11,1% | 10,8% | 10,9% | 11,3% | 11,5% |
| 25-34 | 19,0% | 19,2% | 19,2% | 19,1% | 23,7% | 18,8% | 18,7% | 17,9% | 22,4% | 19,0% | 19,0% | 19,0% | 18,9% | 19,1% |
| 35-44 | 19,7% | 19,7% | 19,7% | 19,7% | 18,9% | 19,8% | 19,8% | 19,5% | 19,5% | 19,7% | 19,7% | 19,7% | 19,3% | 19,3% |
| 45-59 | 25,6% | 25,4% | 25,5% | 25,7% | 20,6% | 26,0% | 26,0% | 26,3% | 22,5% | 25,8% | 26,1% | 26,0% | 25,1% | 25,0% |
| 60-69 | 12,7% | 12,4% | 12,4% | 12,7% | 8,6% | 13,0% | 13,0% | 13,7% | 9,9% | 12,7% | 12,8% | 12,8% | 12,9% | 12,8% |
| 70+ | 10,9% | 10,6% | 10,6% | 10,7% | 6,8% | 10,8% | 10,9% | 11,9% | 7,9% | 10,7% | 10,6% | 10,7% | 11,5% | 11,4% |

Índices contextuais: não dizem como cada grupo votou.

### 4.2 Agrupamentos (etapa 13)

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

## 5. Sensibilidade

- **Modelo:** ver a decomposição acima para B0, o modelo selecionado e o modelo em cada cenário de comparecimento.
- **Cenário de comparecimento:** a tabela 3.4 mostra a decomposição do M3 com o total de quem votou só no 1º turno fixado em cada cenário admissível da etapa 10.
- **Universos:** "votou só no 1º turno" é atributo das pessoas; no total nacional, origem (limites do 07, cenários do 10) e destino (matriz) contam as mesmas pessoas, exceto os 384 aptos fora das seções instaladas nos dois turnos — o piso e o teto valem com folga de no máximo 384 pessoas. (O relatório da etapa 11 cita um limite mais conservador, de 0,56 milhão, substituído por este.)
- **Escala:** a matriz aplica o 1º turno de cada seção na escala dos aptos do 2º turno (× aptos2/aptos1), como na medida de erro da etapa 06. Por isso o ganho decomposto difere do observado: Lula 10.377.063 (decomposto) × 10.376.694 (observado), diferença de 369; Flávio 3.721.632 × 3.721.538, diferença de 94 — efeito das seções com aptos diferentes entre turnos (transferências temporárias).
- **Inicialização do IPF (etapa 09):** até 23.703 pessoas no total de quem votou só no 1º turno (etapa 10); até 0,008 p.p. nos índices de exposição (etapa 12).

## 6. Conclusões robustas × dependentes de hipóteses

| Candidato | Componente | O volume varia de … a … (B0 projetado e M3 em todos os cenários) | Direção | Magnitude depende muito da hipótese (maior/menor > 3, em valor absoluto)? |
|---|---:|---:|---:|---:|
| Lula | do outro finalista | 45.872 a 157.705 | direção aparece em todos os cenários testados | **sim** |
| Lula | de outros candidatos | 2.689.399 a 6.857.356 | direção aparece em todos os cenários testados | não |
| Lula | de brancos e nulos | 1.340.551 a 3.558.591 | direção aparece em todos os cenários testados | não |
| Lula | de abstencionistas | 2.179.155 a 17.564.788 | direção aparece em todos os cenários testados | **sim** |
| Lula | para o outro finalista | -56.251 a -24 | direção aparece em todos os cenários testados | valores pequenos (maior < 0,1 mi): não aplicável |
| Lula | para branco ou nulo | de zero a 101.098 | pode ser zero em algum cenário testado | inclui zero: ver a faixa |
| Lula | para abstenção | -11.679.405 a -2.380 | direção aparece em todos os cenários testados | **sim** |
| Flávio | do outro finalista | 24 a 56.251 | direção aparece em todos os cenários testados | valores pequenos (maior < 0,1 mi): não aplicável |
| Flávio | de outros candidatos | 2.226.039 a 3.513.067 | direção aparece em todos os cenários testados | não |
| Flávio | de brancos e nulos | 15.126 a 480.776 | direção aparece em todos os cenários testados | **sim** |
| Flávio | de abstencionistas | 936.097 a 8.323.511 | direção aparece em todos os cenários testados | **sim** |
| Flávio | para o outro finalista | -157.705 a -45.872 | direção aparece em todos os cenários testados | **sim** |
| Flávio | para branco ou nulo | de zero a 173.384 | pode ser zero em algum cenário testado | inclui zero: ver a faixa |
| Flávio | para abstenção | -6.832.713 a -323.958 | direção aparece em todos os cenários testados | **sim** |

## 7. Limites e pendências

- Dados agregados não identificam trajetórias individuais; os fluxos são estimativas, e a heterogeneidade dentro da unidade ajustada (país, região ou UF) não é modelada.
- O cenário de comparecimento de referência (θ = 10) é hipótese; o intervalo admissível é largo.
- Perfil por seção estimado (IPF), com limites de identificação largos por seção × faixa.
- Universos: votos no destino (resultado oficial); comparecimento, limites e perfil na origem (cadastro). No total nacional, as mesmas pessoas; a diferença é de 384 aptos fora das seções instaladas. Por seção, os transferidos (cerca de 0,55 milhão votantes por turno) contam em lugares diferentes.
- **Pendências:** campo, agricultura familiar e assentamentos (exige o método espacial do colega e dados territoriais não disponíveis no projeto); validação externa com pesquisas; restrições conjuntas das 11 colunas; sensibilidade municipal de Santarém; índice de dissimilaridade territorial; componente espacial no agrupamento.

## 8. Rastreabilidade

| Etapa | Notebook | Relatório | Avaliação do revisor |
|---|---|---|---|
| 08 | `08_compatibilizacao.ipynb` | `relatorios/compatibilizacao/compatibilizacao_BR.md` | 7,9 → 9,1 |
| 09 | `09_perfil_comparecimento.ipynb` | `relatorios/perfil_comparecimento/perfil_comparecimento.md` | 5,0 → 5,0 (falha de rótulo, corrigida) |
| 10 | `10_transicoes_comparecimento.ipynb` | `relatorios/transicoes_comparecimento/transicoes_comparecimento.md` | 5,0 → 9,4 |
| 11 | `11_matriz_transicao.ipynb` | `relatorios/matriz_transicao/matriz_transicao.md` | 5,0 → 5,0 (fluxos do B0; corrigido: B0 projetado) |
| 12 | `12_exposicao.ipynb` | `relatorios/exposicao/exposicao.md` | 8,4 |
| 13 | `13_agrupamento.ipynb` | `relatorios/agrupamento/agrupamento.md` | 7,9 → 9,4 |
| 14 | `14_sankey_relatorio.ipynb` | este relatório | ver `docs/avaliacoes/14_*` |

## Conferências desta etapa

| Conferência | Itens | Diferentes | Resultado |
|---|---:|---:|---:|
| B0 (regra, só para conferência de margens): colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| B0 (regra, só para conferência de margens): linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| B0 (regra, só para conferência de margens): nenhum fluxo negativo | 50 | 0 | OK |
| M3: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| M3: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| M3: nenhum fluxo negativo | 50 | 0 | OK |
| Mínimo admissível: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| Mínimo admissível: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| Mínimo admissível: nenhum fluxo negativo | 50 | 0 | OK |
| Alta persistência: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| Alta persistência: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| Alta persistência: nenhum fluxo negativo | 50 | 0 | OK |
| Persistência intermediária: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| Persistência intermediária: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| Persistência intermediária: nenhum fluxo negativo | 50 | 0 | OK |
| Independência condicional: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| Independência condicional: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| Independência condicional: nenhum fluxo negativo | 50 | 0 | OK |
| Máximo admissível: colunas = totais oficiais do 2º turno (±1 eleitor) | 5 | 0 | OK |
| Máximo admissível: linhas iguais às do B0 (mesma margem do 1º turno, escala dos aptos do 2º) | 10 | 0 | OK |
| Máximo admissível: nenhum fluxo negativo | 50 | 0 | OK |
| B0 original: fluxos fora dos limites de identificação (regra, não reconstrução) | 50 | 9 | ATENÇÃO |
| B0 projetado: margens exatas (1e-6 relativo) e 50 fluxos dentro dos limites (1e-6 eleitor) | 1 | 0 | OK |
| B0 projetado: resíduos máximos (eleitores) — colunas 7.19e-07, linhas 0.00e+00, abaixo do limite inferior 0.00e+00, acima do superior 0.00e+00 | 4 | 0 | OK |
