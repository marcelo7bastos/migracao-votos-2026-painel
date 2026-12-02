# Para onde foram os votos? · Eleição presidencial 2026

Análise da migração de votos entre o 1º turno (04/10/2026) e o 2º turno (25/10/2026) da eleição presidencial, com base nos dados públicos do TSE por seção eleitoral.

- **Painel publicado:** https://marcelo7bastos.github.io/migracao-votos-2026-painel/
- **Dados (Google Drive):** https://drive.google.com/drive/folders/1SM3w8kvAt8CK-1kPmw41-JwO5xSmo74b
- **Metodologia:** [docs/METODOLOGIA.md](docs/METODOLOGIA.md) · **Uso de IA:** [docs/USO_DE_IA.md](docs/USO_DE_IA.md)

Este repositório guarda o código, os notebooks, os relatórios e o site. Os dados (cerca de 5,5 GB) ficam no Google Drive.

## Dados de origem

Todos os arquivos vêm do TSE. URL, data de publicação, tamanho e SHA-256 de cada um estão em `manifesto.json`, na pasta `01_origem_tse/` do Drive.

| Conjunto | Arquivo | Fonte |
|---|---|---|
| Votação por seção | `votacao_secao_2026_BR.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip) |
| Detalhe da votação por seção | `detalhe_votacao_secao_2026.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip) |
| Eleitorado por local de votação | `eleitorado_local_votacao_2026.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/eleitorado_locais_votacao/eleitorado_local_votacao_2026.zip) |
| Perfil do eleitor por seção (27 UFs e exterior) | `perfil_eleitor_secao_2026_XX.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/) |
| Perfil de comparecimento e abstenção | `perfil_comparecimento_abstencao_2026.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao/perfil_comparecimento_abstencao_2026.zip) |
| Comparecimento e abstenção dos eleitores em trânsito | `perfil_comparecimento_abstencao_eleitor_tte_2026.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao_eleitor_tte/perfil_comparecimento_abstencao_eleitor_tte_2026.zip) |
| Transferências temporárias por seção | `transf_temporaria_secao_2026.zip` | [Dados abertos](https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_tte/transf_temporaria_secao_2026.zip) |
| Resultados oficiais, 1º e 2º turno (BR, UFs e exterior) | `xx-c0001-e00625{7,8}-u.json` | [API de resultados](https://resultados.tse.jus.br/oficial/ele2026/) |

## Como reproduzir

1. Clone o repositório e crie o ambiente:
   ```powershell
   python -m venv .venv
   .venv\Scripts\pip install -r requirements.txt
   ```
2. Obtenha os dados de origem de uma destas formas:
   - baixe a pasta `01_origem_tse/` do Drive e salve como `dados.raw/`; ou
   - rode `01_download_dados.ipynb`, que baixa tudo direto do TSE.
3. Confira a integridade: `.venv\Scripts\python scripts\verificar_dados.py`
4. Rode os notebooks na ordem. Para pular o reprocessamento, baixe `02_tratados/` do Drive como `dados.tratados/`.
   ```powershell
   .venv\Scripts\python -X utf8 scripts\executar_notebook.py 08_compatibilizacao.ipynb
   ```

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `01_…15_*.ipynb` | Notebooks das etapas, do download ao painel |
| `scripts/` | Funções das etapas, testes sintéticos e piloto do Acre (`01_baixar.py` a `06_qualidade_acre.py`) |
| `sql/` | Modelo de dados (DuckDB) |
| `relatorios/` | Relatórios de cada etapa e relatório final |
| `saidas/` | Planilhas do piloto e amostras |
| `docs/` | Metodologia, modelo ER, rubrica, uso de IA e avaliações do Codex |
| `painel/` | Site publicado no GitHub Pages (gerado por `15_painel.ipynb`) |
| `agentes.md`, `handoff_codex_analise_eleitoral.md` | Instruções e registro do trabalho com agentes de IA |

## Etapas

| Notebook | Pergunta |
|---|---|
| 01 | Download dos dados brutos |
| 02 | Qualidade dos dados, arquivo por arquivo |
| 03 | Variáveis do eleitor: avaliação agregada |
| 04 | Quantos votos cada candidato teve em cada turno? |
| 05 | A base de comparecimento por perfil agrega conhecimento? |
| 06 | Linha de base B0: regra proporcional |
| 07, 07b | Mínimos de quem deixou e de quem passou a votar (programação linear) |
| 08 | Compatibilizar as bases: transferidos na origem e no destino |
| 09 | Perfil de quem compareceu em cada seção (IPF) |
| 10 | Mudanças de comparecimento entre os turnos |
| 11 | Matriz de transição de votos |
| 12 | Perfil eleitoral e índices de exposição |
| 13 | Agrupamento das seções |
| 14 | Diagrama de Sankey e relatório final |
| 15 | Painel público: dados e página |

## Publicação do painel

O workflow [.github/workflows/pages.yml](.github/workflows/pages.yml) publica a pasta `painel/` no GitHub Pages a cada push em `main` que altere essa pasta. Para atualizar o site, rode `15_painel.ipynb`, faça o commit de `painel/` e envie.
