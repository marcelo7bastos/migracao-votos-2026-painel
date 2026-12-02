**1. O que manter**

Mantenha os totais do TSE, o seletor de hipóteses junto do resultado que ele altera e a distinção entre “oficial” e “estimado” no Sankey, no “filme” e na tabela. Encurte o topo, mas preserve à vista a frase que explica que os fluxos são estimativas agregadas. Deixe os detalhes do método em “Saiba mais”. Use linhas de ligação onde os rótulos se afastam dos nós e rotule diretamente só os fluxos que ajudam a responder à pergunta principal.

**2. O que falta ou está mal priorizado**

- **Explicitar os dois recortes.** Ao selecionar município, zona ou seção, o Sankey, o quadro de hipótese e a tabela continuam usando a UF. Identifique o lugar em cada bloco e mantenha o recorte selecionado visível quando os filtros estiverem recolhidos no celular. [HTML do painel](/C:/dados/migracao-votos-2026/painel/index.html:213)
- **Corrigir a escala antes de polir o Sankey.** O código usa escalas diferentes nas duas pontas, então a mesma faixa muda de espessura ao atravessar o gráfico. Use uma escala comum. No quadro da hipótese, marque as cinco estimativas num eixo em votos e destaque a selecionada. Nomeie essa amplitude “faixa entre as cinco hipóteses” e reserve “faixa compatível com os dados” para os limites de cada fluxo. [HTML do painel](/C:/dados/migracao-votos-2026/painel/index.html:241)
- **Resolver o acesso além do mouse.** Trocar a hipótese recria os botões e perde o foco. Preserve-o, anuncie o resultado atualizado e ofereça as faixas em texto na tabela. No celular, teste a leitura do Sankey no tamanho real e ofereça acesso direto à tabela. [HTML do painel](/C:/dados/migracao-votos-2026/painel/index.html:228)

**3. Riscos**

O texto atual sugere que as entradas estimadas de Lula repartem seu ganho líquido. Mostre entradas e saídas separadamente. No diagrama explicativo, use “totais oficiais do TSE” em vez de “certo” e mostre a hipótese como entrada do modelo. Teste a paleta nas faixas renderizadas. A transparência e as sobreposições mudam as cores que o leitor vê.

**4. Ordem e esforço**

1. **1–1,5 h** — acertar recortes, textos, intervalos e escala do Sankey.
2. **1,5–2 h** — reorganizar a hierarquia, os filtros móveis e o quadro das hipóteses.
3. **2–3 h** — corrigir foco, acesso por toque e leitura da tabela.
4. **1,5–2 h** — verificar no Edge, em claro/escuro, com teclado, celular, UF e seção. Use Node para testar os cálculos.

**6–8,5 h** para essa rodada. Deixe o diagrama, o destaque por clique, as mini-barras, a exportação, a URL e a publicação para depois. A estimativa vem da leitura do HTML, sem executar o painel.