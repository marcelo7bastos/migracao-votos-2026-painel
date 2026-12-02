**Etapa:** 08 · Compatibilizar as bases por zona  
**Avaliação:** 2ª

**C1 · Correção e conferências — 0,95.** A decomposição fecha nas 12.584 combinações zona-turno, e a igualdade entre alocado e alocável fecha nos 427.867 pares. O relatório mantém os 18 testes aprovados, e o código explicita a tolerância do ajuste lexicográfico.  
**C2 · Aderência aos requisitos — 0,90.** A revisão identifica as 295 divergências e define as margens do IPF na origem. O teto de 2.772 para o impacto sobre a etapa 07 ainda precisa ser demonstrado na granularidade dos limites por zona e grupo.  
**C3 · Separação epistêmica — 0,90.** O intervalo por seção agora é descrito como limite externo, e o relatório distingue os votantes da fonte dos alocáveis. A folga de um eleitor é mínima no conjunto de pares reotimizados.  
**C4 · Auditabilidade e reprodutibilidade — 0,85.** O relatório indica as seções do notebook, as versões e os produtos, e o prefixo do SHA-256 confere. Na revisão estática, a metodologia ainda registra 1.172 pares alterados, enquanto o relatório registra 1.177.  
**C5 · Divergências e pendências — 0,90.** Os 61 votantes sem alocação foram identificados em 51 pares. A estratégia para o exterior foi definida, e a sensibilidade municipal de Santarém ficou registrada como pendência.  
**C6 · Clareza — 0,90.** O relatório distingue os saldos nacionais de +597 e +1.566 dos saldos do exterior de +606 e +1.646. O resumo do dossiê ainda atribui ao exterior os valores nacionais.

**Falha grave:** não identificada. O relatório registra que as 998.496 seções-turno respeitam a capacidade após a reconciliação e explicita o ajuste residual.  
**Nota final:** 9,1 / 10 (1ª avaliação: 7,9)  
**Aprovada:** sim

### Correções prioritárias

1. Demonstrar o teto de 2.772 com as fórmulas da etapa 07 e explicitar quais margens mudariam no cenário de comparação. Diferenças entre grupos podem se cancelar no total da zona.
2. Qualificar a folga de um eleitor como mínima para os pares reotimizados e registrar o status das duas fases do solver.
3. Conciliar as contagens de pares alterados entre metodologia e relatório e corrigir a atribuição dos saldos no dossiê.