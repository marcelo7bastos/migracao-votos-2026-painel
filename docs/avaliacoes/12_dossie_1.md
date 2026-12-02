# Dossiê para avaliação — Etapa 12 · Perfil eleitoral e índices de exposição (1ª avaliação)

## Resumo
- Índices contextuais (falácia ecológica explicitada no notebook e no relatório): `E_v = Σ (V_ci/V_c)·p_ik` e `E_p = Σ (F_ik/F_k)·(V_ci/D_i)`; denominadores explícitos (cadastro: p = N_ik/N_i, D = aptos oficiais; comparecimento: p = C_ik/C_i da etapa 09 I1, D = comparecimento oficial; abstenção usa o perfil de quem se absteve).
- Opções: Lula e Flávio (1º, 2º, ganhos, perdas), outros candidatos, branco/nulo, abstenção. Ganhos/perdas com pesos max(±Δ, 0); indefinido (NaN) se soma zero.
- Duas versões (cadastral [O] e de quem compareceu [E], com sensibilidade I3).
- Decomposição simétrica exata da variação de E_v entre turnos (pesos + composição; composição = 0 no cadastro).
- Universo: 498.818 seções com cadastro; 389 especiais fora (52.985 votos Lula+Flávio no 2º turno). Raça/cor não usada.

## Dificuldades / erro corrigido
- 1ª execução: o denominador de E_v somava só as seções que tinham a categoria → categorias raras infladas (idade "sem informação" 0,3% em vez de 0,0%). Corrigido (denominador = todas as seções) e criada conferência "categorias somam 100% por variável e opção" (desvio máx. 0,004 p.p.).
- A comparação I1 × I3 pareava linhas por posição (ordem do DuckDB não é garantida) → 77 p.p. espúrios; corrigido para parear por chave: 0,008 p.p.

## Resultados
- Conferências: testes 8/8; perfil soma o total da seção (1.995.272); soma 100% (104 combinações, 0 falhas); decomposição exata (28).
- Escolaridade (cadastral): Lula 1º turno 33,4% sem fundamental / 10,1% superior; Flávio 28,5% / 12,5% (país 30,7% / 11,4%). Ganhos: Lula 30,1% / 10,9%; Flávio 26,5% / 14,5%.
- Idade: ganhos de Flávio em seções mais velhas (70+ 11,9%; país 10,9%); perdas dos dois em seções jovens (16–24: Lula 21,9%, Flávio 18,5%; país 12,1%).
- Decomposição (comparecimento, 70+): variação de +0,86 p.p. (Lula) e +0,83 (Flávio), quase toda efeito de composição (+0,87; +0,76) e não dos pesos eleitorais (−0,00; +0,06).

## Arquivos
`relatorios/exposicao/exposicao.md`, `scripts/exposicao12.py`, `docs/METODOLOGIA.md` (seção 12).

## Conselho técnico
1. Há algum índice complementar (por exemplo, índice de dissimilaridade ou correlação ponderada) que valha incluir para reforçar a leitura contextual sem convidar à falácia ecológica?
