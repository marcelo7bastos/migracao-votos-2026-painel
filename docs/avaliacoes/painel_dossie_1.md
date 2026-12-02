# Dossiê — Painel público v2 (1ª avaliação)

## O que é
Página estática para o público geral, em `painel/` (abre do disco e vai para o GitHub Pages): `index.html`, `metodologia.html`, `dados/resumo.js` (Brasil, regiões, UFs: totais oficiais, fluxos de 5 hipóteses, limites por fluxo) e `dados/uf_XX.js` (município/zona/seção: só números oficiais, com nomes). Gerada por `15_painel.ipynb` a partir dos artefatos das etapas 06, 10 e 11; modelos em `scripts/painel_template.html` e `scripts/metodologia_template.html`.

## Desenho
- Título com o achado; aviso de leitura; barra fixa com o lugar escolhido; 6 cartões oficiais (Lula, Flávio, outros, branco/nulo, não votou, comparecimento).
- 5 hipóteses de comparecimento (botões; nome + descrição); eixo com as 5 estimativas de "votos de Lula vindos de quem não votou no 1º turno" (faixa entre hipóteses), destacada a escolhida.
- Sankey SVG desenhado no tamanho real: ordem do 2º turno (Lula, Flávio, …), **escala única** nas duas pontas, rótulos sem colisão com ligação aos nós pequenos, "Não votou no 1º/2º turno"; dica com estimativa e faixa compatível com os dados (mouse, toque e Tab); clique num nó destaca seus fluxos.
- "O filme": por candidato, mantidos + entradas (lista) + saídas (lista) + saldo; novos eleitores do 2º turno (e o caminho inverso) com faixa entre hipóteses; quem não votou no 2º; branco/nulo. Cada bloco com selo "oficial" (lugar escolhido) e "estimado" (Brasil/região/UF).
- Tabela recolhível com estimativa e faixa em cada célula; rótulos pedidos pelo usuário.
- Fluxos só até UF; município, zona e seção mostram só números oficiais, com aviso de que o Sankey é do estado.
- Modo escuro com passos próprios; paleta de 3 matizes validados para todos os pares + 2 cinzas; Figtree; grade de 3/2 colunas nos cartões; filtros recolhidos no celular; aria-live para mudanças de hipótese e de lugar.

## Conferências feitas
- Notebook 15: Brasil (soma das UFs) = fluxos nacionais da etapa 11; colunas de cada Sankey = totais oficiais do 2º turno (175 combinações unidade × hipótese); nomes para as 499.207 seções.
- JavaScript em Node com DOM simulado: Brasil, 5 hipóteses, região, UF, município, zona, seção, exterior — sem NaN/undefined.
- Capturas no Edge sem janela: 1200–1440 px claro e escuro, 520 px; corrigidos: cartão solitário, rótulos cortados e sobrepostos, rótulo do eixo fora da margem, texto que dizia "garantidos 4.815.118 novos eleitores" ao lado de estimativa de 4.814.597 (diferença de universo; agora "cerca de 4,8 milhões").

## Limites conhecidos
- Edge sem janela não desce abaixo de ~500 px: largura de 360–400 px não foi vista.
- Cliques reais não testados num navegador (filtros testados no Node).
- O Exterior aparece como região e como "estado".

## Pedido
Avalie pela rubrica (seção "Painel público"). Pode abrir `painel/index.html`, `painel/metodologia.html` e `painel/README.md`.
