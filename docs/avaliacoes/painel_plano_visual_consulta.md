# Consulta ao Codex — plano para melhorar a qualidade visual do painel (v1)

Você é especialista em design de informação, UX e visualização de dados para o público geral. Avalie criticamente o plano abaixo. Pode abrir `painel/index.html` (somente leitura; não execute nada pesado). Responda em português, no máximo 450 palavras: (1) o que manter; (2) o que falta ou está mal priorizado; (3) riscos; (4) a ordem que você recomendaria, com uma estimativa de esforço.

## Contexto do painel v1
Página única, sem bibliotecas: cabeçalho com aviso de leitura; 7 cartões com números oficiais; botões de 5 hipóteses de comparecimento; quadro "o que depende da hipótese" (faixa 3,39–17,56 mi de votos de Lula vindos de quem não votou) com uma barra sem escala; Sankey SVG (10 origens → 5 destinos) com dica ao passar o mouse (estimativa + faixa compatível); texto "o filme" (oficial × estimado) para Lula, Flávio, abstenção, branco/nulo; tabela e método recolhidos; filtros à direita (região → UF → município → zona → seção; Sankey só até UF). Paleta: 3 matizes validados para todos os pares + 2 cinzas; modo escuro.

## Skills disponíveis para mim (Claude)
dataviz (forma, cor com validador, marcas, interação, acessibilidade, anti-padrões); artifact-design (hierarquia, tipografia, espaçamento, revisão); artifact-diagramming (diagramas SVG explicativos); artifact-capabilities (só se publicar).

## Plano
1. Diagnóstico com dataviz: linhas de ligação para rótulos de nós pequenos (Zema, Outros 6); legenda direta nas faixas grossas; escala na barra do quadro de hipótese; dica acessível por teclado; destaque do fluxo e vizinhos ao passar o mouse.
2. Design com artifact-design: encurtar o topo (frase + "saiba mais"); grade dos cartões (4+3 ou destaque); escala tipográfica e de espaçamento; mais peso ao seletor de hipóteses; celular com filtros recolhidos no topo.
3. Diagrama com artifact-diagramming: "números do TSE (certo) → modelo por estado → fluxos (estimado) → sua hipótese muda isto".
4. Interação: clicar num nó destaca seus fluxos; mini-barras empilhadas no "filme"; copiar/baixar tabela do recorte; URL com lugar e hipótese.
5. Verificação: validador de cores; capturas no Edge (claro/escuro, largo/celular, filtros em UF e seção); teste JS em Node.
6. Opcional: publicar (roteiro da ferramenta de publicação; avaliar tipo pronto de dashboard × página própria).
Esforço estimado: 2–4 h (+30–60 min do diagrama). Ordem: dataviz → design → interação → diagrama → verificação.
