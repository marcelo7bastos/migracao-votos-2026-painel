**Etapa:** 13 — Agrupamento das seções  
**Avaliação:** 1ª

- **C1 — 0,75.** O relatório registra 8 testes sintéticos aprovados. Falta testar o fechamento na base real. Quando as parcelas fecham, a soma dos quatro deltas em (b) reproduz a participação de outros candidatos no 1º turno, tornando redundante a quinta variável da mistura gaussiana.
- **C2 — 1,00.** Os agrupamentos usam entradas distintas, aplicam ILR às composições cadastrais com tratamento de zeros, declaram a regra de escolha de *k*, medem estabilidade e consideram o tamanho das seções. A interpretação segue o limiar predefinido.
- **C3 — 0,65.** O relatório explicita o limite ecológico, mas a interpretação de (b) carece de medidas de incerteza. Em *k* = 3, o ARI médio de 0,869 agrega 1,000 entre sementes e 0,739 no bootstrap.
- **C4 — 0,80.** Metodologia, semente, versões e referências às seções do notebook estão registradas. O material consultado não apresenta dicionário do Parquet. A execução integral ficou sem verificação nesta avaliação.
- **C5 — 0,55.** A divergência entre BIC e estabilidade está quantificada. Falta avaliar como a ausência de componente espacial e a sensibilidade à reamostragem afetam as conclusões da etapa 14.
- **C6 — 0,80.** As tabelas são legíveis. O cruzamento precisa explicitar a unidade de ponderação do V de Cramér, pois os percentuais da tabela usam aptos e a função conta observações.

**Falha grave:** não identificada.  
**Nota final:** 7,9 / 10  
**Aprovada:** não

**Correções prioritárias**

1. Testar o fechamento das parcelas na base real com tolerância explícita. Confirmada a dependência, reajustar (b) com quatro variáveis e verificar quanto mudam a escolha de *k*, os grupos e o cruzamento.
2. Reportar a dispersão do ARI por protocolo e a concordância por grupo. Verificar se o contraste de 13,8% contra cerca de 2% persiste nas reamostragens antes de levá-lo à etapa 14.
3. Documentar o Parquet e explicitar os denominadores e a ponderação do cruzamento e do V de Cramér.

**Conselho técnico**

Mantenha a regra predefinida e reporte *k* = 8 em (a) como sensibilidade exploratória. Com ARI de 0,775, essa partição fica abaixo do limiar. Mostre se ela subdivide os três grupos principais e se preserva o contraste no cruzamento. Em (b), dê destaque ao ARI de 0,739 no bootstrap, pois a estabilidade entre sementes e a estabilidade à reamostragem respondem a perguntas diferentes.