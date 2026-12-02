**Etapa:** 08 · Compatibilizar as bases por zona  
**Avaliação:** 1ª

**C1 · Correção e conferências — 0,80.** O relatório registra 18/18 testes, identidades fechadas e seções dentro da capacidade. A conferência do ajuste usa o total alocável `v`, já limitado pela capacidade dos pares de seções, e deixa 61 votantes da base zonal sem alocação.  
**C2 · Aderência aos requisitos — 0,90.** Chaves, produtos distintos, fluxos nacionais e resíduos estão documentados. O impacto sobre a etapa 07 é medido no universo de origem, mas a conclusão deixa em aberto o uso das margens nas 295 combinações zona-turno divergentes.  
**C3 · Separação epistêmica — 0,75.** O relatório distingue o oficial da estimativa por seção. O dossiê chama o intervalo de exato, embora seus extremos possam ser inalcançáveis sob os totais fixos por par de zonas.  
**C4 · Auditabilidade e reprodutibilidade — 0,65.** O relatório identifica os Parquets e os testes usam as mesmas funções da etapa. Nas evidências consultadas, faltou rastrear os totais às células e às versões das dependências. A conferência foi estática.  
**C5 · Divergências e pendências — 0,70.** Os resíduos foram quantificados. O fechamento municipal em Santarém deixa a divergência zonal em aberto, e a tolerância dos resíduos carece de justificativa para o IPF.  
**C6 · Clareza — 0,90.** As tabelas são legíveis. A expressão “total exato” precisa indicar se refere ao total da fonte ou ao total efetivamente alocável.

**Falha grave:** não identificada. O relatório registra capacidade respeitada no comparecimento reconciliado e explicita o ajuste residual de um eleitor.  
**Nota final:** 7,9 / 10  
**Aprovada:** não

### Correções prioritárias

1. Identificar as 295 combinações zona-turno e registrar a discrepância, a margem que será usada e o efeito sobre a aplicação dos limites da etapa 07.
2. Publicar, por par de zonas, o total da fonte, o alocável e o não distribuído. Descrever o intervalo como limite externo e qualificar o resíduo de um eleitor conforme o escopo e o status do solver.
3. Vincular as conferências do relatório às células do notebook e registrar as versões das dependências.

### Conselho técnico

O ajuste inteiro é adequado. Para seções especiais com cadastro zero e sem saídas, imponha `entrou_votou = comparecimento oficial` no próprio modelo quando viável. Se houver incompatibilidade, minimize primeiro a folga e depois o desvio da alocação proporcional. A penalidade fixa não garante essa prioridade.

Mantenha o exterior como estrato separado e teste a viabilidade do IPF por zona-turno, considerando totais, capacidades e zeros estruturais. Em Santarém, a concordância municipal justifica testar uma agregação municipal como cenário de sensibilidade, com os limites da etapa 07 recalculados nesse universo.