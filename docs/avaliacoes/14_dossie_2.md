# Dossiê — Etapa 14 · 2ª avaliação (correções da 1ª, nota 5,0 por falha grave)

## Correções
1. **Falha grave:** os fluxos do B0 original **não são mais publicados** (nem Sankey, nem tabela, nem gráfico, nem robustez). O B0 aparece só como referência preditiva (3,508%), com a nota de que, como matriz de fluxos, tem 9 de 50 fluxos fora dos limites. Em seu lugar, o **B0 projetado**, agora com limites **exatos** (sem a folga de ±1) e conferência na precisão de cálculo (margens com 1e-6 relativo; limites com 1e-6 eleitor). Sankey: B0 projetado, M3 principal e M3 em θ = 10.
2. **Resumo refeito a partir das comparações testadas**, gerado pelo notebook (não digitado), citando os campos de `transicao.json`. Ex.: "Eleitores de Caiado: mais para Flávio em todos os cenários testados do M3 (no B0 projetado, mais para Lula)"; "Renan: a direção muda entre os cenários" (antes, o texto afirmava direção robusta). Os números restantes digitados têm a fonte indicada.
3. **Universos:** texto de sensibilidade substituído — no total nacional, as mesmas pessoas, exceto 384 aptos fora das seções instaladas (o 0,56 mi da etapa 11 é declarado substituído).
4. **Escala explicada:** o ganho decomposto difere do observado porque a matriz aplica o 1º turno na escala dos aptos do 2º turno (× aptos2/aptos1, como na medida de erro da etapa 06): Lula 10.377.063 × 10.376.694 (+369); Flávio 3.721.632 × 3.721.538 (+94).
5. **Seu conselho:** "a direção aparece em todos os cenários testados" (direção) e "o volume varia de X a Y" (magnitude); "garantido pelos dados" só para limites de identificação (limite inferior ≥ 1); regra do fator 3 com tratamento explícito de valores próximos de zero (< 0,1 mi: "não aplicável").

## Arquivos
`relatorios/relatorio_final.md`, `relatorios/relatorio_final.html`, `docs/METODOLOGIA.md` (seção 14).
