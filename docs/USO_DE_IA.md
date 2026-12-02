# Uso de inteligência artificial no estudo

**Projeto:** migração de votos entre o 1º e o 2º turno da eleição presidencial de 2026.
**Versão deste registro:** 02/12/2026.

Este documento descreve, etapa por etapa, o que foi feito por ferramentas de IA, o que foi decidido pelo pesquisador e como os resultados foram conferidos. Ele complementa `agentes.md` (registro das análises), `docs/METODOLOGIA.md` (método) e `docs/avaliacoes/` (dossiês e avaliações).

## Quem fez o quê

| Papel | Quem | O que fez |
|---|---|---|
| Pesquisador (usuário) | pessoa | Definiu o objetivo, as variáveis, as regras de trabalho, o critério de aprovação e as decisões metodológicas registradas como "decisão do usuário"; aprovou a rubrica; autorizou downloads e o envio de material ao revisor. |
| Executor | Claude (Anthropic, modelo Opus 5.5), na extensão Claude Code do VS Code | Nas etapas 08 a 15: escreveu e executou o código (notebooks e scripts), fez as conferências, escreveu a metodologia, os relatórios e o painel, e preparou os dossiês para o revisor. |
| Revisor | Codex (OpenAI, via extensão do VS Code, em modo somente leitura) | Avaliou cada etapa de 08 a 15 com nota de 0 a 10, por uma rubrica fixa. Também opinou sobre o desenho do painel. Não escreveu código nem executou análises. |
| Etapas 01 a 07 | executadas antes da sessão que gerou este registro | Os registros (`agentes.md`, `handoff_codex_analise_eleitoral.md`, `prompt_continuacao_vscode.md`) mostram que foram conduzidas com agentes de IA, sob instrução e decisão do pesquisador, mas não identificam o modelo usado. Este documento não pode confirmá-lo. |

**Fluxo das etapas 08 a 14, combinado pelo pesquisador em 01/12/2026:**
- O executor faz a etapa e envia ao revisor um dossiê: resumo, dificuldades, resultados e pedidos de conselho.
- Nota a partir de 8 aprova a etapa.
- Há no máximo duas avaliações por etapa. Se a segunda ficar abaixo de 8, o executor corrige o que valer a pena, registra as pendências e segue.
- O pesquisador revisa tudo depois. As decisões tomadas pelo executor estão marcadas em `docs/METODOLOGIA.md` como **[decisão do executor — revisar]**.

## O que vale para todas as etapas

- **Nenhum número foi produzido pela IA "de cabeça".** Todos saem de código executado sobre os arquivos do TSE, com as saídas salvas nos notebooks. A IA escreveu o código; os números vêm da execução.
- **Conferências automáticas:**
  - identidades contábeis;
  - comparação com os totais oficiais do TSE;
  - testes sintéticos com resposta conhecida.

  Uma conferência com falha interrompe o notebook.
- **Erros da própria IA:** foram encontrados pela execução, pelas conferências ou pelo revisor, e estão registrados (lista abaixo).
- **Revisão humana:** nenhuma etapa de 08 em diante passou ainda por revisão humana completa. As notas do revisor são avaliações de outra IA, não validação metodológica.
- **Dados enviados ao revisor:** só dossiês escritos pelo executor. O revisor podia ler arquivos do projeto, sem alterá-los. Nenhum dado pessoal de eleitor existe nas bases (todas são agregadas).

## Etapa por etapa

### 01 a 07 (antes da sessão que gerou este registro)
Download e conferência dos arquivos do TSE, qualidade, escolha das variáveis, votos por turno, avaliação da base de comparecimento, linha de base B0 e limites de movimentação. Os registros mostram:
- execução por agente de IA;
- decisões do pesquisador explícitas: as quatro variáveis, o B0 como referência, a tolerância das diferenças de 597 e 1.566, o uso restrito de raça/cor e a interrupção do notebook 07 para o teste 07b;
- uma discussão metodológica com IA resumida no handoff, que propôs as etapas 08 a 14.

### 08 · Compatibilizar as bases
- **IA (executor):**
  - transferiu a lógica de conversão para `scripts/compat08.py`;
  - escreveu 18 testes sintéticos;
  - executou para o Brasil;
  - encontrou e corrigiu: seções especiais com comparecimento negativo (ajuste por programação inteira), zonas trocadas em Santarém, seções que só existem nas transferências e uma restrição redundante.
- **IA (revisor):** 7,9 e depois 9,1. Pediu a decomposição das 295 divergências por zona e a ligação das conferências às células, e sugeriu o ajuste em ordem de prioridade. Tudo aplicado.
- **Pesquisador:** a tolerância das diferenças nacionais (decisão anterior) e o fluxo de trabalho.

### 09 · Perfil de quem compareceu em cada seção
- **IA (executor):**
  - escreveu o IPF com capacidade e duas inicializações;
  - fez a validação com zonas como pseudo-seções e a simulação sobre cadastros reais;
  - calculou os limites de identificação;
  - fixou o critério de escolha antes de ver os resultados.
- **IA (revisor):** 5,0 nas duas avaliações. O executor tinha chamado de "observada" uma margem parcialmente estimada. Os textos foram corrigidos; os números não mudaram.
- **Pesquisador:** as quatro covariáveis (decisão anterior).

### 10 · Mudanças de comparecimento
- **IA (executor):** escreveu os cenários de persistência (θ) e os 22 testes. **Escolheu θ = 10 como referência (decisão do executor, a revisar)**, sem evidência externa.
- **IA (revisor):** 5,0 (mesmo problema de rótulo herdado da 09) e depois 9,4. Sugeriu a variante com θ diferente para os 70+, que foi aplicada.

### 11 · Matriz de transição de votos
- **IA (executor):** escreveu os modelos LP (nacional, por região e por UF), a validação idêntica à da etapa 06, a simulação com fluxos conhecidos, os limites de identificação e a decomposição. Escolheu as amostras de ajuste.
- **IA (revisor):** 5,0 e 5,0. Apontou:
  - fluxos do B0 publicados acima do possível;
  - vazamento dos limites na validação;
  - simulação circular (a verdade simulada era gerada pelo próprio modelo regional; detectada pelo executor);
  - argumento errado sobre os universos de origem e destino.

  Tudo foi corrigido. O B0 projetado substitui o B0 original como matriz de fluxos.
- **Pesquisador:** a regra de seleção do modelo foi definida pelo executor antes dos resultados, dentro do fluxo autorizado.

### 12 · Índices de exposição
- **IA (executor):** escreveu os índices e a decomposição. Encontrou e corrigiu um denominador errado e uma comparação feita pela ordem das linhas, e não pela chave.
- **IA (revisor):** 8,4, aprovada.

### 13 · Agrupamento
- **IA (executor):** implementou mistura gaussiana, ILR e testes de estabilidade em NumPy, sem instalar pacotes.
- **IA (revisor):** 7,9 e depois 9,4. Apontou uma variável redundante criada pelo executor, já corrigida.

### 14 · Sankey e relatório final
- **IA (executor):** escreveu o relatório, os diagramas e a classificação das conclusões. O resumo passou a ser gerado pelo código depois que o revisor encontrou uma afirmação não testada.
- **IA (revisor):** 5,0 e depois 8,9.

### 15 · Painel público
- **Pesquisador:** pediu o painel e definiu seu desenho geral (filtros, Sankey, "o filme"). Pediu a ordem do 2º turno, os rótulos "não votou no 1º/2º turno", o bloco de quem só votou no 2º turno, a página de metodologia e a publicação no GitHub Pages.
- **IA (revisor):** recomendou fluxos só até o nível de estado. O pesquisador aceitou.
- **IA (executor):**
  - implementou a página;
  - encontrou 84 fluxos estaduais fora da faixa compatível com os dados e os ajustou;
  - validou acessibilidade e larguras de tela por programa.
- **IA (revisor):** 5,0, 8,9 e 9,2. A 3ª avaliação foi pedida pelo pesquisador, acima do limite de duas.

## Limites deste uso de IA

1. **O executor e o revisor são modelos de linguagem.** Ambos podem errar de formas parecidas, e a concordância entre eles não substitui revisão humana nem validação externa.
2. **Decisões ainda não validadas pelo pesquisador:**
   - θ = 10 como referência;
   - estimativa principal no piso da etapa 07;
   - amostras das LPs;
   - ajustes por programação inteira;
   - B0 projetado.
3. **Testes:** os sintéticos foram escritos pela mesma IA que escreveu o código testado. Eles verificam a lógica, mas não protegem de um erro de concepção comum aos dois.
4. **Textos:** os do painel e do relatório foram redigidos pela IA. Devem ser revisados pelo pesquisador antes da divulgação.

## Sugestão de declaração curta (para artigo ou página pública)

> As análises foram programadas e executadas com apoio de ferramentas de inteligência artificial generativa (Claude, da Anthropic, como executor; Codex, da OpenAI, como revisor das etapas por uma rubrica fixa), sob definição e supervisão do pesquisador. Todos os números resultam de código executado sobre dados oficiais do TSE, com conferências automáticas e testes com resultados conhecidos; código, registros e avaliações estão disponíveis no repositório do projeto. A responsabilidade pelas decisões metodológicas e pela interpretação é do autor.
