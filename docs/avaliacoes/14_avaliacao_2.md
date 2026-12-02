**Etapa:** 14 — Diagrama de Sankey e relatório final  
**Avaliação:** 2ª

- **C1 — 0,90.** O B0 projetado agora exibe 2.380 no piso Lula → abstenção e 29.850.307 no teto abstenção → abstenção. As tolerâncias estão declaradas, mas faltam resíduos máximos e um teste sintético documentado da projeção.
- **C2 — 0,85.** O HTML compara B0 projetado e M3 em matrizes completas, com fluxos marcados como estimados. O requisito literal é atendido parcialmente, pois o B0 original figura como referência preditiva e as margens comuns do 1º turno são reescaladas.
- **C3 — 0,95.** O resumo delimita a conclusão sobre Caiado aos cenários do M3, registra o resultado inverso no B0 projetado e reconhece que a direção muda para Renan.
- **C4 — 0,85.** O resumo revisado aponta para campos de `transicao.json` e a metodologia identifica os artefatos. Algumas tabelas ainda remetem à etapa, sem indicar a célula ou o campo de origem.
- **C5 — 0,95.** A revisão substitui 0,56 milhão por 384 aptos e explica por que os ganhos decompostos excedem os observados em 369 votos para Lula e 94 para Flávio.
- **C6 — 0,90.** A distinção entre direção e volume melhorou. A introdução do Sankey ainda diz “dois painéis” e “margens observadas”, embora mostre três painéis com margens reescaladas no 1º turno.

**Falha grave:** não identificada. Os fluxos inadmissíveis do B0 original foram retirados dos produtos finais. A conferência foi documental, sem executar o notebook.  
**Nota final:** 8,9 / 10  
**Aprovada:** sim

**Correções prioritárias**

1. Registre os resíduos máximos da projeção em eleitores e documente um teste sintético com solução conhecida.
2. Vincule as tabelas que ainda citam apenas a etapa ao arquivo e campo, ou à célula que as produz.
3. Corrija a introdução do Sankey para indicar três painéis e distinguir as margens reescaladas do 1º turno das oficiais do 2º.

**Conselho técnico**

A redação revisada é adequada para público não técnico. Na tabela de robustez, explicite a que extremo se aplica o corte de 0,1 mi e use valores absolutos na razão para perdas. Para “Lula → branco ou nulo”, por exemplo, o intervalo inclui zero. A formulação “varia de zero a 101 mil nos cenários testados” comunica a sensibilidade sem exigir uma razão com denominador zero.