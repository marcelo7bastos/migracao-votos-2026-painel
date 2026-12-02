**Etapa:** 09 · Perfil de quem compareceu em cada seção  
**Avaliação:** 2ª

- **C1 — Correção e conferências: 1,00.** Os 12 testes sintéticos e os diagnósticos registram capacidade respeitada e resíduos de margem abaixo de 0,001 eleitor.
- **C2 — Aderência: 1,00.** Os seis requisitos foram atendidos. A nova simulação em 300 zonas mede o erro com verdade conhecida, de 0,00% a 9,27% conforme a intensidade da interação.
- **C3 — Separação epistêmica: 0,80.** Relatório e metodologia corrigiram a classificação da margem de seção e passaram a apresentar limites condicionais. O notebook ainda chama de observada a taxa usada na I3.
- **C4 — Auditabilidade e reprodutibilidade: 0,90.** O notebook registra semente, caminhos e saídas. O dicionário dos diagnósticos continua parcial. A conferência foi feita por leitura, sem reexecução.
- **C5 — Divergências e pendências: 0,90.** Os resíduos agora são registrados por zona e turno, e a diferença frente aos limites da etapa 07 está quantificada. Os novos limites mantêm fixa a margem de seção estimada na etapa 08.
- **C6 — Clareza: 0,90.** A fórmula do erro, as unidades e o tempo agora estão explícitos. Alguns detalhes dos testes sintéticos continuam truncados.

**Falha grave:** Sim. A classificação foi corrigida no relatório, na metodologia e na definição inicial do notebook. A descrição da I3 ainda diz “taxa observada da seção” para a taxa derivada da margem harmonizada. A simulação também chama de “taxa real da seção” a taxa obtida de `comp_origem`, parcialmente estimada. A mesma falha da primeira avaliação persiste em dois trechos. [Descrição da I3](C:/dados/migracao-votos-2026/09_perfil_comparecimento.ipynb:22), [descrição da simulação](C:/dados/migracao-votos-2026/09_perfil_comparecimento.ipynb:353).

**Nota final:** 5,0 / 10, após aplicação do teto da rubrica.  
**Aprovada:** Não.

**Correções prioritárias**

1. Corrigir os dois trechos do notebook. Identificar a taxa da I3 como derivada da margem harmonizada e a taxa da simulação como derivada do comparecimento estimado na origem.
2. Calcular os limites diretamente com as margens de entrada. O notebook atual recupera essas margens das células ajustadas, incorporando os resíduos do IPF ao cálculo.
3. Explicitar que a avaliação da I3 mede reconstrução condicionada às margens municipais. Como o ajuste inclui os municípios avaliados, a generalização para municípios fora do ajuste permanece sem teste.