# Prompt para o Codex: avaliar o painel e criar uma nova versão

Copie tudo abaixo da linha e cole no Codex (aba do VS Code), com a pasta `C:\dados\migracao-votos-2026` aberta.

---

Você vai avaliar e melhorar o painel público "Para onde foram os votos — 2026", que está em `painel/`. Responda sempre em português do Brasil.

## Contexto

O painel mostra, para o público geral, a migração de votos entre o 1º e o 2º turno da eleição presidencial de 2026. Ele tem:
- cartões com números oficiais;
- botões com 5 hipóteses de comparecimento;
- um eixo que mostra o que muda entre as hipóteses;
- um Sankey de fluxos estimados (Brasil, região e estado);
- o texto "O filme entre os turnos";
- uma tabela de fluxos;
- filtros de região, estado, município, zona e seção;
- uma página de metodologia.

A versão atual recebeu nota 9,2 na sua última revisão (`docs/avaliacoes/painel_avaliacao_3.md`, com os dossiês e avaliações anteriores em `docs/avaliacoes/painel_*`).

Antes de mudar qualquer coisa, leia:
- `painel/README.md`, `painel/index.html` e `painel/metodologia.html`;
- `scripts/painel_template.html` e `scripts/metodologia_template.html` (**os arquivos-fonte**; `painel/index.html` e `painel/metodologia.html` são cópias geradas);
- `15_painel.ipynb` (gera `painel/dados/`);
- a seção "Painel público" de `docs/RUBRICA_AVALIACAO.md` e a seção 14 de `docs/METODOLOGIA.md`.

## O que fazer

**1. Avaliação.** Antes de editar, avalie o painel do ponto de vista de um leitor comum e de um designer de informação. Liste no máximo 10 problemas ou oportunidades, em ordem de impacto, separados em:
- (a) compreensão;
- (b) visual e hierarquia;
- (c) interação e acessibilidade;
- (d) celular;
- (e) desempenho.

Para cada item, diga o que muda para o leitor.

**2. Nova versão.** Implemente as melhorias que valerem a pena, editando **somente** `scripts/painel_template.html` e `scripts/metodologia_template.html` (e, se precisar de dados novos, `15_painel.ipynb`). Depois, regenere o painel rodando:

`.venv\Scripts\python -X utf8 scripts\executar_notebook.py 15_painel.ipynb`

Sugestões que eu gostaria de ver avaliadas (implemente as que você considerar boas):
- a primeira tela de um celular deve mostrar o achado, o lugar e o Sankey sem rolagem excessiva;
- "O filme" pode ganhar barras empilhadas simples (entradas e saídas de cada candidato) além do texto;
- comparação lado a lado de duas hipóteses;
- botão para baixar a tabela do recorte em CSV;
- busca de município por digitação;
- link "copiar endereço desta visão" (o estado já fica no endereço, por exemplo `#uf=BA&mun=38490&hip=intermediaria`).

## Regras que não podem ser quebradas

1. **Não altere números nem o método.** Não mexa em `dados.raw/`, `dados.tratados/` nem nas etapas 01 a 14. Todo número exibido vem de `painel/dados/`.
2. **Separação oficial × garantido × estimado em todos os blocos**, com os selos atuais. Nada estimado pode parecer observado. No Sankey, a margem esquerda é o 1º turno na escala do modelo, com o total oficial no rótulo; a direita é oficial.
3. **Fluxos só até o nível de estado.** Município, zona e seção mostram só números oficiais, com o lugar sempre identificado.
4. **Ordem do 2º turno no Sankey** (Lula, Flávio, branco, nulo, não votou), com a mesma escala nas duas pontas. Rótulos "Não votou no 1º turno" e "Não votou no 2º turno".
5. **Sem bibliotecas externas**, exceto Google Fonts. A página precisa abrir direto do disco e no GitHub Pages: os dados são carregados por `<script src="dados/...js">`, não por `fetch`.
6. **Paleta:** Lula laranja, Flávio azul, outros candidatos verde-água, branco/nulo e abstenção em cinzas, já validadas para daltonismo. Se mudar alguma cor, justifique e verifique o contraste.
7. **Acessibilidade:** teclado em todos os controles, `aria-live` nas mudanças, contraste de pelo menos 4,5:1 no texto e modo escuro.
8. **Neutralidade:** nada de linguagem ou destaque que favoreça um candidato.
9. **Sem rolagem lateral** em 360, 400, 720 e 1440 pixels.

## Verificação obrigatória antes de dizer que terminou

1. O notebook 15 roda sem erro, e as conferências dele continuam OK.
2. `node --check` no JavaScript extraído de `painel/index.html`.
3. `node scripts/teste_acessibilidade_painel.mjs`: os botões, filtros, fluxos e nós continuam com nome acessível, e o teclado continua funcionando.
4. Capturas de tela com o Edge sem janela (`--headless=new --allow-file-access-from-files --virtual-time-budget=8000 --screenshot=...`):
   - em 1440 pixels, no modo claro e no escuro (`--force-dark-mode`);
   - em 360 e 400 pixels, usando uma página auxiliar com `<iframe>` dessas larguras, porque o Edge sem janela não desce abaixo de cerca de 500 pixels;
   - num endereço com estado e município (`index.html#uf=BA&mun=38490&hip=intermediaria`).

   Olhe as capturas e corrija sobreposições, cortes e espaços vazios.

## Entrega

- **Antes de editar:** a lista da avaliação (passo 1).
- **No fim:** o que mudou, o que você decidiu não fazer e por quê, os resultados das verificações e as capturas geradas, com o caminho de cada uma.
- **Git:** faça commit com uma mensagem descritiva. Não faça push.
