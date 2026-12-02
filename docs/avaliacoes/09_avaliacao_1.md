**Etapa:** 09 · Perfil de quem compareceu em cada seção  
**Avaliação:** 1ª

- **C1 — Correção e conferências: 1,00.** O relatório registra 12 testes sintéticos, capacidade respeitada e convergência com tolerância inferior a 0,001 eleitor.
- **C2 — Aderência: 1,00.** O ajuste reproduz as margens harmonizadas, preserva os zeros estruturais, distingue-os dos extremos da semente, compara I1 e I3 e explicita que o ajuste por turno não identifica trajetórias.
- **C3 — Separação epistêmica: 0,60.** As células são identificadas como estimativas, mas a margem por seção recebe o rótulo de observada. A comparação I1–I3 mede sensibilidade a duas sementes e deixa em aberto a amplitude da incerteza.
- **C4 — Auditabilidade: 0,80.** O relatório registra versões, hash do IPF, arquivos e seções do notebook. O esquema do diagnóstico e a composição dos conjuntos de ajuste e avaliação não estão documentados nos arquivos conferidos. A execução integral ficou sem verificação nesta revisão.
- **C5 — Divergências e pendências: 0,85.** A harmonização e a divergência frente aos limites da etapa 07 são quantificadas. Os diagnósticos agregados dificultam localizar as zonas afetadas.
- **C6 — Clareza: 0,80.** A tabela de validação omite a fórmula e o denominador do erro por célula, e a tabela de diagnóstico traz a coluna `s` sem definição.

**Falha grave:** Sim. A metodologia rotula como `[O]` o comparecimento por seção na origem, parcialmente estimado na etapa 08. O relatório também afirma que a soma por seção reproduz o observado, embora o código ajuste essa soma ao alvo harmonizado.  
**Nota final:** 5,0 / 10, após aplicação do teto da rubrica.  
**Aprovada:** Não.

**Correções prioritárias**

1. Corrigir a classificação da margem de seção no relatório e na metodologia. Identificar a estimativa herdada da etapa 08, o alvo harmonizado e a margem observada por zona × grupo.
2. Reportar limites de identificação para agregados usados nas etapas seguintes, condicionados às margens adotadas.
3. Documentar o conjunto de ajuste e avaliação da I3, a métrica de erro e os resíduos por zona e turno.

**Conselho técnico**

1. As pseudo-seções fornecem evidência indireta. Complemente-as com simulações sobre cadastros reais de seção × grupo, impondo interações conhecidas de intensidades variadas e avaliando a recuperação das células após ocultá-las. O erro empírico dentro da zona exige observações nessa resolução.
2. Mantenha I3 como sensibilidade comparável. Teste composição etária da seção × grupo como cenário adicional, com intensidade predefinida e avaliação em blocos geográficos reservados. Compare também o efeito sobre a variação entre turnos, onde a escolha da semente já mostrou maior impacto.