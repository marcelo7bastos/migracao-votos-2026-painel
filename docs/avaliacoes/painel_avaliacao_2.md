**Etapa:** 15 — Painel público v2  
**Avaliação:** 2ª

**C1 — 0,90.** As saídas salvas do notebook 15 registram 8.750 fluxos dentro das faixas locais (±1 voto) e 175 combinações com margens conferidas (±5 votos). Falta verificar se a projeção preserva a troca de comparecimento definida por cada hipótese. [Notebook 15](/C:/dados/migracao-votos-2026/15_painel.ipynb)

**C2 — 0,85.** O destaque por teclado foi implementado, e o dossiê registra capturas a 360 e 400 px. Falta testar com leitor de tela. À esquerda, o Sankey exibe o total oficial no rótulo e dimensiona a barra pela margem harmonizada, atendendo parcialmente ao requisito de totais oficiais nas duas pontas. [Painel](/C:/dados/migracao-votos-2026/painel/index.html:294)

**C3 — 0,90.** A legenda e as dicas agora identificam o total oficial e a margem do modelo. O mínimo garantido de quem só votou no 2º turno ainda aparece no mesmo parágrafo marcado como “estimado”. [Painel](/C:/dados/migracao-votos-2026/painel/index.html:421)

**C4 — 0,92.** O notebook contém a geração dos arquivos e as saídas das conferências. A avaliação foi feita em leitura, sem regeneração independente. [Notebook 15](/C:/dados/migracao-votos-2026/15_painel.ipynb)

**C5 — 0,85.** A divergência do 1º turno foi quantificada por recorte e categoria. A metodologia informa o efeito da projeção, mas omite que os 76.637 se referem à estimativa principal agregada no Brasil. [Metodologia](/C:/dados/migracao-votos-2026/painel/metodologia.html:72)

**C6 — 0,95.** “Quem só votou no 2º turno” resolve a ambiguidade de “novos eleitores”. A descrição de algumas hipóteses ainda usa “razão de chances” sem explicação para o público geral.

**Falha grave:** Não. A legenda que motivou o teto de 5,0 na primeira avaliação foi corrigida.  
**Nota final:** 8,9 / 10  
**Aprovada:** Sim.

**Correções prioritárias**

1. Conferir, antes e depois da projeção, os totais de quem votou só no 1º turno e só no 2º para cada UF e hipótese. Revisar as descrições de mínimo e máximo se esses totais mudarem.
2. Validar com leitor de tela o anúncio do foco, do estado pressionado e das faixas dos fluxos.
3. Dar ao mínimo garantido um selo próprio e identificar os 76.637 como medida da alteração agregada dos fluxos no cenário principal.

**Conselho técnico:** Com as margens fixas, preservar a célula “não votou em nenhum turno” preserva também os dois totais de quem votou em apenas um turno. Teste essa restrição no ajuste estadual e registre eventuais casos em que ela seja incompatível com os limites locais.