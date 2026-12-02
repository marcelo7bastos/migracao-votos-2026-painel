# Dossiê para avaliação — Etapa 10 · Mudanças de comparecimento entre os turnos (1ª avaliação)

## Resumo do que foi feito
- Usa as células seção × grupo da etapa 09 (estimativa principal I1; universo da origem): N observado, c1 e c2 estimados (observados quando somados por zona × grupo).
- Por célula: estados A (dois turnos), O1 (só 1º), O2 (só 2º), X (nenhum), com `A + O1 = c1`, `A + O2 = c2`, soma = N e o limite de Fréchet `max(0, c1 + c2 − N) ≤ A ≤ min(c1, c2)` [L].
- **Cenários [E]:** razão de chances θ constante entre comparecer no 1º e no 2º turno (tabela 2×2 de Plackett; raiz estável da quadrática, sempre dentro de Fréchet). θ = 1 independência condicional; θ → ∞ menor movimento; θ → 0 maior.
- **Restrição obrigatória [L]:** total nacional de O1 entre 1.853.910 e 25.931.252 (etapa 07, Parte A, mesmo universo). Mínimo/máximo admissíveis por bisseção em log θ.
- Cenários fixados antes dos resultados: mínimo admissível; alta persistência (θ = 50); intermediária (θ = 10); independência (θ = 1); máximo admissível. Referência para a etapa 11: θ = 10, marcada como decisão do executor a revisar (não há evidência externa local para calibrar θ).
- Incerteza estatística separada do intervalo de identificação: diferença entre as duas inicializações do IPF para o mesmo θ.
- Testes sintéticos (20): estados somam N e reproduzem margens para θ ∈ {0; 0,3; 1; 10; 50; ∞}, não negatividade, θ = 1 ⇒ independência, limites θ → ∞ e θ = 0, razão de chances recuperada, exemplo do handoff (100, 80, 85 ⇒ saídas de 0 a 15), monotonicidade, busca de θ e identificação de θ comum em simulação.

## Dificuldades
- Nenhum dado local permite calibrar θ; a escolha da referência é uma hipótese explícita, e a etapa 11 mostrará a sensibilidade a todos os cenários admissíveis.

## Resultados (Brasil + exterior)
| Cenário | θ | Só 1º | Só 2º | Dois turnos | Nenhum |
|---|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.048 | 1.853.910 | 4.815.118 | 123.422.522 | 28.653.913 |
| Alta persistência | 50 | 6.113.746 | 9.074.954 | 119.162.686 | 24.394.077 |
| Intermediária (referência) | 10 | 11.600.325 | 14.561.533 | 113.676.107 | 18.907.498 |
| Independência | 1 | 21.338.336 | 24.299.544 | 103.938.096 | 9.169.487 |
| Máximo admissível | 0,187 | 25.931.252 | 28.892.460 | 99.345.180 | 4.576.571 |

- θ → ∞ (O1 = 1.129.602) e θ ≤ 0,1 são inadmissíveis.
- Intervalo de identificação: 1.853.910 a 25.931.252; incerteza do IPF: até 23.703 pessoas.
- Por idade: 70+ com entrada líquida de +1.295.975 em qualquer cenário (margem); brutos variam com θ (70+, só 2º: 1,39 mi a 5,78 mi).
- Conferências: estados somam N e reproduzem c1 e c2 nas 37.413.013 células em todos os cenários.

## Arquivos
`relatorios/transicoes_comparecimento/transicoes_comparecimento.md`, `scripts/transicoes10.py`, `docs/METODOLOGIA.md` (seção 10), `dados.tratados/10_transicoes/cenarios.json`.

## Pedido de conselho técnico
1. A família de Plackett com θ constante é uma parametrização razoável para cenários de persistência, ou seria melhor permitir θ por faixa etária (por exemplo, menor persistência entre 70+, onde o voto é facultativo)?
2. Há algum modo de, com estes dados, estreitar o intervalo de identificação ou dar algum suporte empírico à escolha de θ?
