**Etapa:** 13 — Agrupamento das seções  
**Avaliação:** 2ª

- **C1 — 0,95.** A revisão registra oito testes sintéticos aprovados, confirma o fechamento na base real com desvio máximo inferior a 10⁻⁹ e remove de (b) a variável redundante. Falta documentar a validação das composições reais antes da ILR.
- **C2 — 1,00.** Cumpre os cinco requisitos. Os agrupamentos usam entradas distintas, a ILR é restrita ao cadastro, os critérios de escolha e estabilidade são explícitos, e o tamanho das seções entra no ajuste. A análise de *k* = 8 está identificada como exploratória.
- **C3 — 0,90.** A dispersão do ARI e a concordância por grupo respondem à crítica anterior. O contraste de referência passou de 13,8% para 12,3% no perfil jovem e menos escolarizado, ante cerca de 2% nos demais, e persistiu nos dez ajustes. Em (b), a estabilidade pelo critério agregado convive com ARI médio de 0,754 no bootstrap.
- **C4 — 0,90.** A metodologia atualizada inclui o dicionário do Parquet, e o relatório registra versões e semente de referência. Faltam referências às células que geram as novas tabelas. A execução integral ficou sem verificação nesta avaliação.
- **C5 — 0,90.** O reajuste de (b) mudou o *k* indicado pela regra do BIC de 7 para 9 e manteve o *k* final em 3. A etapa 14 limita os grupos ao uso descritivo. Falta quantificar quantas seções mudaram de grupo entre as duas versões.
- **C6 — 0,90.** O cruzamento explicita os aptos do 2º turno e distingue os dois valores de V de Cramér. A ressalva sobre menor estabilidade no bootstrap vale para (b). Em (a), o ARI médio no bootstrap foi 0,900, acima dos 0,827 entre sementes.

**Falha grave:** não identificada.  
**Nota final:** 9,4 / 10, ante 7,9 na primeira avaliação.  
**Aprovada:** sim.

**Correções prioritárias**

1. Referenciar as células do teste de fechamento e das novas tabelas. Explicitar o denominador e a ponderação da concordância por grupo.
2. Restringir a ressalva sobre menor estabilidade no bootstrap a (b) e descrever *k* = 8 como sobreposição parcial. O grupo 3 dessa solução se divide em 46,1% no perfil 0 e 53,0% no perfil 1.
3. Registrar as checagens de não negatividade e soma unitária das composições reais antes da ILR, com tolerâncias explícitas.

**Conselho técnico**

Mantenha *k* = 3 pela regra predefinida e *k* = 8 como sensibilidade exploratória. Na etapa 14, acompanhe o contraste principal das faixas observadas nos dez ajustes, 9,0%–15,6% contra 1,1%–2,9%, e identifique-as como faixas empíricas desses ajustes.