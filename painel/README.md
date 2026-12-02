# Para onde foram os votos? · Painel eleitoral 2026

**[Acesse o painel no GitHub Pages](https://marcelo7bastos.github.io/migracao-votos-2026-painel/)**

Painel interativo sobre o 1º e o 2º turno da eleição presidencial de 2026. Ele apresenta resultados oficiais do TSE, limites garantidos pelos dados e estimativas de fluxos sob cinco hipóteses de comparecimento. A [página de metodologia](metodologia.html) explica a origem e a interpretação de cada número.

## Como usar

- **Fluxos entre os turnos.** Selecione uma hipótese e explore o Sankey para o Brasil e exterior, uma região ou uma UF. As estimativas aparecem junto aos limites compatíveis com os dados.
- **Escolha do lugar.** Filtre por região ou UF e busque o município pelo nome. Município, zona e seção exibem apenas números oficiais.
- **O filme entre os turnos.** Os cartões de Lula, Flávio Bolsonaro, Abstenções e Brancos e nulos mostram os totais oficiais por turno. **Ver detalhes** abre as estimativas e os limites garantidos quando disponíveis.
- **Compare e compartilhe.** Abra **Comparar duas hipóteses** para conferir os cenários lado a lado. Baixe a tabela de fluxos em CSV ou use **Copiar endereço desta visão** para compartilhar o recorte e a hipótese.

Para abrir pelo disco, mantenha a pasta `dados/` ao lado de `index.html` e abra o arquivo no navegador.

## Regeneração no projeto de análise

O notebook `15_painel.ipynb` gera `painel/dados/` e copia os modelos `scripts/painel_template.html` e `scripts/metodologia_template.html` para a pasta de publicação. Execute na raiz do projeto de análise.

```powershell
.venv\Scripts\python -X utf8 scripts\executar_notebook.py 15_painel.ipynb
```

## Publicação no GitHub Pages

Use um repositório dedicado com `index.html`, `metodologia.html`, `README.md`, `.nojekyll` e `dados/` na raiz. Em **Settings → Pages**, configure **Deploy from a branch**, branch `main` e pasta `/ (root)`. Os notebooks, as notas internas e as bases de trabalho pertencem ao projeto de análise.
