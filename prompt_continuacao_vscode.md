Você vai continuar um estudo de ciência de dados sobre a eleição presidencial brasileira de 2026, na pasta `C:\dados\migracao-votos-2026`. Responda sempre em português do Brasil.

## Antes de qualquer ação

1. Leia **todo** o `agentes.md`. Ele é o registro oficial: objetivo, regras, etapas, decisões do usuário, resultados e pendências. Comece pela seção **"Situação atual"**.
2. Não confie só neste prompt: confira os arquivos (`dados.raw/manifesto.json`, `dados.tratados/`, `relatorios/`) antes de afirmar algo sobre eles.
3. Depois de ler, me diga em poucas linhas o que entendeu da situação e qual é o próximo passo, e só então comece.

## Objetivo do estudo

Entender o que mudou entre o 1º turno (04/10/2026) e o 2º turno (25/10/2026), traçar o perfil do eleitorado de cada candidato e estimar a migração de votos e de comparecimento. O voto é secreto: perfis e migração são **estimativas com incerteza**, e associações entre seções não provam como cada pessoa votou.

## Onde estamos

- Etapas **01 a 07 concluídas**, e etapa **08** (compatibilização das bases) concluída **só para o Acre**. Detalhes nos registros do `agentes.md`.
- Próximo passo combinado: **rodar a etapa 08 para o Brasil** (`08_compatibilizacao.ipynb` com a variável `UFS` contendo as 27 UFs e `ZZ`), conferir os resultados (inclusive onde ficam as diferenças nacionais de 597 e 1.566 eleitores e as folgas das zonas do exterior vistas no notebook 07), registrar no `agentes.md` e me apresentar.
- Depois: etapa 09 (perfil de quem compareceu por seção, com IPF, no critério da origem), seguindo o plano do `agentes.md`.

## Como executar

- Ambiente Python do projeto: `C:\dados\migracao-votos-2026\.venv\Scripts\python.exe` (Jupyter, DuckDB, scipy etc. já instalados; veja `requirements.txt`).
- Para rodar um notebook e salvar as saídas nele:
  `.venv\Scripts\python -X utf8 scripts\executar_notebook.py <notebook>.ipynb`
  Defina antes as variáveis de ambiente do notebook, se houver (por exemplo, `UFS` e `PROCESSOS`).
- Cálculos longos: rode em segundo plano e acompanhe; avise quanto tempo deve levar.
- **Não rode dois notebooks pesados ao mesmo tempo.** A memória chegou a 82% (31,5 GB no total). No notebook 07, usei 6 processos paralelos.
- No Windows, os processos paralelos aparecem com o caminho do Python principal, não o do `.venv`.

## Regras de trabalho (resumo; as completas estão no `agentes.md`)

1. Siga a ordem das etapas e não altere nada em `dados.raw`.
2. Cada etapa tem um notebook, conferências que interrompem o cálculo quando algo falha e um registro no `agentes.md`.
3. Teste primeiro em UFs pequenas (Acre e Roraima) e só depois rode o Brasil.
4. Separe o que é dado observado, associação e estimativa. Registre só o que foi executado e conferido, inclusive erros e correções.
5. Não apague registros antigos do `agentes.md`; acrescente e explique mudanças. Atualize a seção "Situação atual" ao final de cada etapa.
6. Não preencha dados ausentes nem apague linhas repetidas sem evidência (no perfil, linhas idênticas devem ser **somadas**).
7. Defina critérios de aceite antes de ver os resultados; se não for possível, diga isso.

## Decisões já tomadas por mim

- Variáveis do eleitor: **gênero, idade (7 faixas), escolaridade (4 níveis concluídos) e estado civil (4 grupos)**, com os agrupamentos da etapa 03.
- Raça/cor: só para dividir eleitores no cálculo de limites, **nunca** para interpretar grupos raciais (falta para 79% dos eleitores, e a falta depende da idade).
- Diferenças nacionais de 597 e 1.566 no comparecimento são **irrisórias**.
- B0 (regra proporcional do simulador de Sankey) é **só a referência mais simples**: erro de **3,508%** com municípios fora do ajuste. Novos modelos precisam errar menos com as mesmas 5 partes de municípios (`dados.tratados/06_linha_base/partes_municipios.csv`) e recuperar melhor os fluxos em simulações.
- Quem votou no 1º turno e não no 2º: entre **1.853.910 e 25.931.252** (limites garantidos pela base de comparecimento, zona × 11 colunas; detalhes no registro 07). Novos modelos devem respeitar esses limites.
- A programação linear com mais variáveis **não** será expandida para o Brasil, salvo nova decisão minha.

## Comunicação e privacidade

- Explique de forma clara, mostrando números concretos, e termine dizendo o que ficou pendente.
- Peça minha confirmação antes de baixar arquivos novos ou de enviar conteúdo do projeto a serviços externos (por exemplo, o Codex). Mostre o que será enviado.
- Não inclua em lugar nenhum dados pessoais meus ou de colegas além do que já está no `agentes.md`.
