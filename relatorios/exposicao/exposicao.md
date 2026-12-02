# 12 · Perfil eleitoral e índices de exposição

Gerado em 02/12/2026 01:12 pelo notebook `12_exposicao.ipynb`

> **Leitura obrigatória.** Os índices medem associações contextuais entre votação e perfil das seções. Não estimam como cada grupo votou (falácia ecológica).

## Testes sintéticos (§0)

| Teste sintético | Resultado | Detalhe |
|---|---:|---:|
| Exposição dos votos ao perfil (exemplo manual): 0,75·0,8 + 0,25·0,2 = 0,65 | OK |  |
| Exposição do perfil à votação (exemplo manual): 0,8·0,3 + 0,2·0,1 = 0,26 | OK |  |
| Os dois índices são assimétricos (medem coisas diferentes) | OK |  |
| Sem associação (votos proporcionais aos aptos), E_v = Σ F / Σ N | OK |  |
| Soma dos pesos igual a zero → índice indefinido (NaN), não zero | OK |  |
| Decomposição simétrica: pesos + composição = E2 − E1 (exata) | OK | 4.6e-17 |
| Perfil igual nos dois turnos (cadastro) → efeito de composição nulo | OK |  |
| Pesos iguais nos dois turnos → efeito dos pesos nulo | OK |  |

## Universo (§1)

| Seções | Quantidade | Votos em Lula + Flávio (2º turno) | Aptos (2º turno) |
|---|---:|---:|---:|
| com perfil (usadas) | 498.818 | 124.029.288 | 158.683.538 |
| sem cadastro próprio (fora) | 389 | 52.985 | 61.541 |

## Exposição dos votos ao perfil (§2)

### idade — perfil cadastral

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
### idade — perfil de quem compareceu (I1)

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| 16-17 | 1,0% | 1,3% | 1,3% | 1,0% | 3,1% | 1,0% | 1,0% | 0,8% | 2,3% | 1,0% | 1,0% | 1,0% | 0,6% | 0,6% |
| 18-24 | 11,1% | 11,2% | 11,0% | 10,8% | 18,1% | 10,4% | 10,2% | 9,7% | 15,4% | 10,9% | 10,6% | 10,6% | 12,2% | 13,0% |
| 25-34 | 19,0% | 18,8% | 18,6% | 18,5% | 23,2% | 18,3% | 18,1% | 17,3% | 21,9% | 18,5% | 18,6% | 18,4% | 20,7% | 21,7% |
| 35-44 | 19,7% | 20,5% | 20,3% | 20,3% | 19,6% | 20,6% | 20,4% | 20,0% | 20,3% | 20,4% | 20,5% | 20,2% | 16,6% | 17,0% |
| 45-59 | 25,6% | 27,7% | 27,4% | 27,7% | 22,2% | 28,2% | 28,0% | 28,3% | 24,3% | 28,0% | 28,4% | 28,0% | 16,7% | 16,7% |
| 60-69 | 12,7% | 13,7% | 13,6% | 14,0% | 9,1% | 14,4% | 14,3% | 15,1% | 10,6% | 14,2% | 14,1% | 14,1% | 7,8% | 7,5% |
| 70+ | 10,9% | 6,9% | 7,7% | 7,7% | 4,7% | 7,1% | 8,0% | 8,7% | 5,1% | 7,0% | 6,8% | 7,7% | 25,4% | 23,6% |
### escolaridade — perfil cadastral

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| 1. Sem fundamental completo | 30,7% | 33,4% | 32,9% | 30,1% | 48,4% | 28,5% | 28,3% | 26,5% | 40,3% | 26,7% | 32,2% | 30,2% | 30,9% | 30,9% |
| 2. Fundamental completo | 24,3% | 24,3% | 24,3% | 24,6% | 26,1% | 24,2% | 24,2% | 23,3% | 27,0% | 24,3% | 24,7% | 24,4% | 24,5% | 24,6% |
| 3. Médio completo | 33,6% | 32,2% | 32,6% | 34,3% | 21,9% | 34,8% | 34,9% | 35,7% | 27,4% | 35,8% | 33,5% | 34,4% | 33,2% | 33,1% |
| 4. Superior completo | 11,4% | 10,0% | 10,2% | 10,9% | 3,6% | 12,5% | 12,7% | 14,5% | 5,3% | 13,2% | 9,6% | 11,1% | 11,4% | 11,4% |
### escolaridade — perfil de quem compareceu (I1)

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| 1. Sem fundamental completo | 30,7% | 31,1% | 31,1% | 28,2% | 47,2% | 26,0% | 26,3% | 24,5% | 38,3% | 24,2% | 29,7% | 28,3% | 40,0% | 38,6% |
| 2. Fundamental completo | 24,3% | 24,3% | 24,1% | 24,5% | 26,1% | 24,1% | 23,9% | 23,1% | 27,2% | 24,1% | 24,6% | 24,2% | 24,8% | 25,5% |
| 3. Médio completo | 33,6% | 33,8% | 33,8% | 35,6% | 22,8% | 36,3% | 36,1% | 36,9% | 28,7% | 37,3% | 35,1% | 35,7% | 27,4% | 27,9% |
| 4. Superior completo | 11,4% | 10,9% | 10,9% | 11,7% | 3,9% | 13,6% | 13,6% | 15,5% | 5,8% | 14,3% | 10,5% | 11,9% | 7,8% | 7,9% |
### genero — perfil cadastral

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Feminino | 52,8% | 52,7% | 52,8% | 53,2% | 48,0% | 52,8% | 52,9% | 53,1% | 51,1% | 53,2% | 52,9% | 53,0% | 52,9% | 52,8% |
| Masculino | 47,1% | 47,3% | 47,2% | 46,7% | 52,0% | 47,1% | 47,1% | 46,9% | 48,9% | 46,8% | 47,0% | 47,0% | 47,1% | 47,2% |
### genero — perfil de quem compareceu (I1)

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Feminino | 52,8% | 53,5% | 53,5% | 53,9% | 49,2% | 53,4% | 53,4% | 53,5% | 52,4% | 53,7% | 53,6% | 53,6% | 50,5% | 50,2% |
| Masculino | 47,1% | 46,5% | 46,5% | 46,1% | 50,8% | 46,6% | 46,6% | 46,5% | 47,6% | 46,3% | 46,4% | 46,4% | 49,4% | 49,8% |
### estado_civil — perfil cadastral

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Casado | 31,8% | 30,3% | 30,5% | 31,5% | 18,2% | 33,2% | 33,3% | 35,0% | 23,7% | 32,4% | 31,6% | 32,1% | 31,8% | 31,5% |
| Separado ou divorciado | 5,1% | 4,7% | 4,7% | 5,2% | 1,5% | 5,5% | 5,6% | 6,0% | 3,1% | 5,5% | 5,0% | 5,2% | 5,2% | 5,2% |
| Solteiro | 60,5% | 62,5% | 62,2% | 60,7% | 78,9% | 58,7% | 58,5% | 56,3% | 71,4% | 59,5% | 60,8% | 60,1% | 60,3% | 60,7% |
| Viúvo | 2,6% | 2,5% | 2,5% | 2,6% | 1,3% | 2,6% | 2,6% | 2,8% | 1,9% | 2,5% | 2,6% | 2,6% | 2,6% | 2,6% |
### estado_civil — perfil de quem compareceu (I1)

| Categoria | Cadastro (país) | Lula · 1º | Lula · 2º | Lula · ganhos | Lula · perdas | Flávio · 1º | Flávio · 2º | Flávio · ganhos | Flávio · perdas | Outros candidatos · 1º | Branco/nulo · 1º | Branco/nulo · 2º | Abstenção · 1º | Abstenção · 2º |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (sem informação) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,1% | 0,1% |
| Casado | 31,8% | 30,9% | 31,3% | 32,3% | 18,8% | 34,0% | 34,2% | 35,8% | 24,3% | 33,2% | 32,3% | 32,9% | 29,2% | 28,1% |
| Separado ou divorciado | 5,1% | 4,7% | 4,8% | 5,2% | 1,6% | 5,5% | 5,5% | 5,9% | 3,1% | 5,5% | 5,0% | 5,2% | 5,3% | 5,2% |
| Solteiro | 60,5% | 62,5% | 61,9% | 60,4% | 78,6% | 58,5% | 58,1% | 56,0% | 71,2% | 59,4% | 60,8% | 59,8% | 60,6% | 62,1% |
| Viúvo | 2,6% | 1,9% | 2,0% | 2,1% | 1,0% | 2,0% | 2,1% | 2,2% | 1,5% | 1,9% | 2,0% | 2,1% | 4,9% | 4,6% |

Sensibilidade à inicialização do IPF (I1 × I3): diferença máxima de 0,008 p.p.

Maior desvio da soma de 100% entre categorias: 0,0040 p.p.

## Exposição do perfil à votação (§3)

| Categoria | Lula · 1º (por apto, cadastro) | Lula · 1º (por comparecimento, I1) | Lula · 2º (por apto, cadastro) | Lula · 2º (por comparecimento, I1) | Flávio · 1º (por apto, cadastro) | Flávio · 1º (por comparecimento, I1) | Flávio · 2º (por apto, cadastro) | Flávio · 2º (por comparecimento, I1) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| idade: 16-17 | 38,96% | 49,11% | 44,87% | 55,71% | 32,49% | 39,98% | 33,99% | 41,36% |
| idade: 18-24 | 35,07% | 44,75% | 41,60% | 51,99% | 33,93% | 43,07% | 35,93% | 44,80% |
| idade: 45-59 | 33,74% | 42,54% | 40,31% | 49,61% | 35,85% | 45,17% | 38,29% | 47,12% |
| idade: 70+ | 32,94% | 42,28% | 39,41% | 49,45% | 35,27% | 45,69% | 37,92% | 47,36% |
| escolaridade: 1. Sem fundamental completo | 36,96% | 47,35% | 43,35% | 54,18% | 32,80% | 41,25% | 34,71% | 42,64% |
| escolaridade: 4. Superior completo | 29,92% | 37,97% | 36,20% | 44,80% | 38,87% | 49,32% | 42,05% | 52,05% |
| genero: Feminino | 33,87% | 43,02% | 40,46% | 50,15% | 35,34% | 44,72% | 37,71% | 46,60% |

## Decomposição da variação entre turnos (§4)

| Candidato | Categoria | Variação de E_v (p.p., comparecimento) | Efeito dos pesos eleitorais | Efeito da composição das seções | Variação de E_v (p.p., cadastro; só pesos) |
|---|---:|---:|---:|---:|---:|
| Lula | idade: 16-17 | -0,054 | -0,048 | -0,006 | -0,041 |
| Lula | idade: 18-24 | -0,192 | -0,058 | -0,134 | -0,062 |
| Lula | idade: 45-59 | -0,226 | 0,056 | -0,282 | 0,046 |
| Lula | idade: 70+ | 0,863 | -0,002 | 0,865 | 0,031 |
| Lula | escolaridade: 1. Sem fundamental completo | 0,094 | -0,587 | 0,680 | -0,553 |
| Lula | escolaridade: 4. Superior completo | 0,010 | 0,161 | -0,152 | 0,145 |
| Lula | genero: Feminino | 0,036 | 0,067 | -0,032 | 0,085 |
| Flávio | idade: 16-17 | -0,022 | -0,020 | -0,002 | -0,018 |
| Flávio | idade: 18-24 | -0,162 | -0,070 | -0,093 | -0,074 |
| Flávio | idade: 45-59 | -0,209 | 0,054 | -0,263 | 0,045 |
| Flávio | idade: 70+ | 0,827 | 0,063 | 0,763 | 0,091 |
| Flávio | escolaridade: 1. Sem fundamental completo | 0,346 | -0,223 | 0,569 | -0,213 |
| Flávio | escolaridade: 4. Superior completo | 0,020 | 0,196 | -0,176 | 0,182 |
| Flávio | genero: Feminino | 0,032 | 0,013 | 0,018 | 0,029 |

## Conferências

| Conferência | Seção | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Perfil: categorias de cada variável somam o total da seção | §1 | 1.995.272 | 0 | OK |
| Exposição dos votos: categorias de cada variável somam 100% para cada opção (tolerância 0,1 p.p.) | §2 | 104 | 0 | OK |
| Decomposição: pesos + composição = variação (exata) e composição = 0 no perfil cadastral | §4 | 28 | 0 | OK |

## Limites

- Associação contextual, não comportamento individual. Para estimar votação por grupo seria preciso inferência ecológica com incerteza ou pesquisas.
- Votos no destino × perfil na origem; seções especiais sem cadastro ficam fora.
- O perfil de quem compareceu é estimado (etapa 09): somado por zona × grupo, reproduz o observado; por seção, depende do modelo (limites largos, etapa 09 §5b).
- Raça/cor não é usada.

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- exposicao12.py (sha256): d2c71aeb4ed4c4fa
