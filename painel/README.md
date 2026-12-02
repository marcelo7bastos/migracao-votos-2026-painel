# Painel "Para onde foram os votos" (v2)

Página estática: `index.html` (painel), `metodologia.html` e `dados/` (resumo + um arquivo por UF). Gerada pelo notebook `15_painel.ipynb`; os modelos ficam em `scripts/painel_template.html` e `scripts/metodologia_template.html`.

## Publicar no GitHub Pages (só esta pasta)

Recomendado publicar **somente a pasta `painel/`** num repositório próprio (o projeto inteiro contém notas internas e dados de trabalho):

1. Crie um repositório novo no GitHub (ex.: `migracao-votos-2026-painel`).
2. Copie o conteúdo desta pasta (`index.html`, `metodologia.html`, `.nojekyll`, `dados/`) para a raiz do repositório e faça o push.
3. Em *Settings → Pages*, escolha *Deploy from a branch*, branch `main`, pasta `/ (root)`.
4. O endereço será `https://<usuario>.github.io/migracao-votos-2026-painel/`.

Tamanho: cerca de 32 MB (maior arquivo: `dados/uf_SP.js`, 6,5 MB), dentro dos limites do GitHub Pages. A página também abre direto do disco (dois cliques em `index.html`).
