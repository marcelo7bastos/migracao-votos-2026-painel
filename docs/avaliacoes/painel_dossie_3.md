# Dossiê — Painel público · 3ª avaliação (2ª foi 8,9, aprovada; o usuário pediu nota ≥ 9)

## Correções desde a 2ª
1. **Projeção preservando quem votou só em um turno (seu conselho).** A projeção por UF agora fixa a célula "não votou nos dois turnos"; com margens fixas, isso preserva os totais de só 1º e só 2º turno. Conferência: preservados (±1) em **115 de 115** combinações UF × hipótese compatíveis. Em **25 de 140** combinações a célula da matriz da etapa 11 já estava fora da faixa da UF; ali ela vai ao limite mais próximo e o total muda — registrado. Efeito no Brasil (só 1º turno, antes × depois): principal 1.853.910 → 1.873.826 (+1,1%, dentro do intervalo garantido de 1.853.910 a 25.931.252); pouca troca 6.113.134 → 6.123.607; intermediária 11.599.164 → 11.598.837; muita troca 21.336.202 → 21.335.438; máxima 25.928.659 → 25.927.325. Tudo publicado na metodologia (`resumo.js`: `so1_projecao`, `n_incompativeis`).
2. **Leitor de tela:** sem leitor real disponível; validei a **árvore de acessibilidade** do Edge via protocolo de depuração (`scripts/teste_acessibilidade_painel.mjs`): 5 botões de hipótese com estado "pressionado"; 5 combobox nomeados; 10 títulos; 28 fluxos com nome acessível ("Lula para Lula: 5.275.033"); 10 nós como botões ("Lula: total oficial 5.664.771, na escala do modelo 5.664.856. Enter destaca os fluxos."); Enter num nó → `aria-pressed=true`, dica visível, 5 fluxos destacados, foco mantido; troca de hipótese anunciada por `aria-live` ("Hipótese Troca máxima compatível: votos de Lula vindos de quem não votou no 1º turno, 1,63 mi."); Tab percorre fluxos com rótulos; contraste do texto secundário #5c5c5c/#fff ≈ 6,7:1. Os botões de hipótese não são mais recriados (só `aria-pressed` muda), então o foco do teclado se mantém.
3. **Selo "garantido"** separado para o mínimo nacional no bloco "Quem só votou no 2º turno" (antes estava no parágrafo "estimado").
4. **Deslocamento identificado:** "somando o Brasil, na estimativa principal: 76.568 eleitores"; nas outras hipóteses, 73.834 / 20.139 / 3.740 / 2.993.
5. **Descrições sem jargão:** "razão de chances" saiu das descrições das hipóteses (ex.: "Hipótese de referência: quem votou no 1º turno tem bem mais chance de votar no 2º, mas uma parte troca").

## Conferências (notebook 15)
Colunas = oficiais do 2º turno 175/175; 8.750 fluxos dentro da faixa da própria unidade; linhas iguais em todas as hipóteses 175/175; preservação de só 1º/só 2º 115/115 compatíveis.

## Arquivos
`painel/index.html`, `painel/metodologia.html`, `15_painel.ipynb`, `scripts/teste_acessibilidade_painel.mjs`.
