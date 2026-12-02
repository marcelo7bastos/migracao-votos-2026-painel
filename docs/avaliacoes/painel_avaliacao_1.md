**Etapa:** 15 — Painel público v2  
**Avaliação:** 1ª

**C1 — 0,80.** O dossiê relata conferência das margens do 2º turno em 175 combinações. A diferença entre as margens oficiais e harmonizadas do 1º turno tem explicação, mas falta quantificá-la por recorte e categoria.

**C2 — 0,65.** As cinco hipóteses, os recortes e a decomposição de entradas e saídas estão implementados. A margem esquerda do Sankey usa a escala do modelo, e o destaque dos nós de origem só funciona por clique. [Painel](/C:/dados/migracao-votos-2026/painel/index.html:301)

**C3 — 0,55.** A metodologia distingue oficial, garantido e estimado. No painel, a legenda chama as duas barras de oficiais, embora a altura da barra do 1º turno venha da soma dos fluxos do modelo. [Legenda do Sankey](/C:/dados/migracao-votos-2026/painel/index.html:271)

**C4 — 0,80.** O README identifica o notebook 15, os modelos e os arquivos públicos. A regeneração foi relatada no dossiê e ficou sem verificação independente nesta avaliação. [README](/C:/dados/migracao-votos-2026/painel/README.md)

**C5 — 0,65.** O dossiê registra a diferença de 521 entre universos e a lacuna de testes em 360–400 px. O painel arredonda a diferença sem explicitar seu efeito sobre os saldos exibidos.

**C6 — 0,80.** Os selos e os nomes dos lugares ajudam a leitura. O título “Novos eleitores” pode sugerir novos inscritos no cadastro, embora o bloco trate de quem votou só no 2º turno.

**Falha grave:** Sim. A legenda apresenta uma margem calculada pelo modelo como dado observado.  
**Nota final:** 5,0 / 10 (7,1 ponderada, antes do teto).  
**Aprovada:** Não.

**Correções prioritárias**

1. Corrigir a legenda e os rótulos do Sankey. Exibir o total oficial e a margem harmonizada do 1º turno com identificação própria e diferença explícita.
2. Registrar, no notebook 15, as diferenças por recorte e categoria. Conferir as margens contra seus respectivos universos e verificar se as estimativas ficam dentro dos limites publicados.
3. Permitir o destaque dos nós por teclado e validar filtros, dicas e tabela em navegador real, com leitor de tela e larguras de 360 e 400 px.

**Conselho técnico:** Dimensione os nós pela soma dos fluxos na mesma escala e mostre o total oficial do 1º turno em um rótulo separado. Assim o diagrama conserva a proporcionalidade, e o leitor consegue conferir a diferença entre os universos.