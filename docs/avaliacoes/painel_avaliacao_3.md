**Etapa:** 15 — Painel público v2  
**Avaliação:** Revisão complementar (3ª solicitada). A rubrica prevê até duas avaliações formais. A aprovação da 2ª, com 8,9, permanece válida.

**C1 — 0,95.** As saídas salvas confirmam as margens em 175 combinações, os limites em 8.750 fluxos e a preservação de quem votou em apenas um turno nas 115 combinações compatíveis (±1). [Notebook 15](/C:/dados/migracao-votos-2026/15_painel.ipynb)

**C2 — 0,86.** O teste da árvore de acessibilidade relatado no dossiê reforça a validação por teclado. Falta testar com leitor de tela. A barra esquerda usa a margem harmonizada e traz o total oficial no rótulo, atendendo parcialmente ao requisito de totais oficiais nas duas pontas. [Painel](/C:/dados/migracao-votos-2026/painel/index.html:294)

**C3 — 0,90.** O selo “garantido” separa o mínimo da estimativa. Persiste uma contradição: a descrição da hipótese principal diz que o modelo “fica no piso garantido”, mas a projeção elevou o total nacional de 1.853.910 para 1.873.826. [Notebook 15](/C:/dados/migracao-votos-2026/15_painel.ipynb)

**C4 — 0,92.** A geração do painel e as novas conferências são rastreáveis no notebook 15. Revisei as saídas salvas, sem executar a regeneração. [Notebook 15](/C:/dados/migracao-votos-2026/15_painel.ipynb)

**C5 — 0,94.** A metodologia registra 25 de 140 combinações com ajuste e identifica os 76.568 como a alteração agregada dos fluxos nacionais da hipótese principal. Ela mostra o antes e depois de quem votou só no 1º turno apenas para a hipótese principal. [Metodologia](/C:/dados/migracao-votos-2026/painel/metodologia.html:72)

**C6 — 0,98.** “Quem só votou no 2º turno” e as descrições sem “razão de chances” tornam o painel mais claro para o público geral.

**Falha grave:** Não. A legenda que motivou o teto na 1ª avaliação identifica corretamente a margem modelada.  
**Nota final:** 9,2 / 10 nesta revisão.  
**Aprovada:** Sim, conforme a 2ª avaliação formal.

**Correções prioritárias**

1. Descrever a estimativa principal como “próxima do piso após o ajuste estadual”. Reservar “máxima compatível” para um extremo demonstrado após a projeção.
2. Verificar com leitor de tela se o foco, o estado pressionado e os limites inferior e superior dos fluxos são anunciados.
3. Publicar, por hipótese, o antes e depois dos totais de quem votou em apenas um dos turnos.

**Conselho técnico:** Calcule o mínimo e o máximo viáveis da célula “não votou nos dois turnos” sob todas as margens e faixas estaduais. Use esse intervalo para preservar o valor original quando viável ou fixá-lo no extremo viável mais próximo.