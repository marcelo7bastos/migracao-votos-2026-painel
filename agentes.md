# agentes.md: registro das análises

Registro oficial do projeto, para pessoas e agentes de IA. **Leia este arquivo antes de qualquer trabalho e atualize-o ao final de cada etapa.**

## Objetivo

Entender o que mudou entre o 1º turno (04/10/2026) e o 2º turno (25/10/2026) da eleição presidencial e estimar para onde foram os votos, com o maior nível de detalhe possível.

O voto é secreto: os dados públicos mostram totais por seção, não o voto de cada pessoa nos dois turnos. Qualquer migração de votos será uma **estimativa com margem de incerteza**.

## Regras

1. **Siga a ordem das etapas.** Não faça novas análises antes de ler os relatórios de qualidade e registrar as decisões aqui.
2. **Não altere os dados brutos.** Não edite, substitua nem extraia arquivos dentro de `dados.raw`. Resultados ficam em outras pastas.
3. **Analise a qualidade de cada arquivo separadamente** antes de juntar as bases.
4. **Não preencha dados ausentes nem apague linhas repetidas** sem evidência e sem registrar a decisão.
5. **Separe dados oficiais de estimativas.**
6. **Registre só o que foi executado e conferido.** Diferencie resultado, hipótese e pendência.
7. **Não apague registros antigos.** Se algo mudar, adicione um novo registro e explique o motivo.

## Etapas

| Etapa | Arquivo | Resultado | Situação |
|---|---|---|---|
| 01. Download | `01_download_dados.ipynb` | `dados.raw/` e `dados.raw/manifesto.json` | **Concluída em 01/12/2026** (90 arquivos; 92 com as duas bases de comparecimento, registro 05) |
| 02. Qualidade por arquivo | `02_qualidade_dados.ipynb` | `relatorios/qualidade/` | **Concluída em 01/12/2026** (32 relatórios, regras na versão 2; 34 com as duas bases de comparecimento, registro 05) |
| 03. Escolha das variáveis do eleitor, no agregado | `03_variaveis_eleitor.ipynb` | `relatorios/variaveis/` e `dados.tratados/03_variaveis/` | **Concluída; variáveis decididas pelo usuário em 01/12/2026** |
| 04. Votos em cada turno | `04_votos_por_turno.ipynb` | `relatorios/votos/` | **Concluída em 01/12/2026** (não depende da escolha das variáveis) |
| 05. A base de comparecimento por perfil agrega conhecimento? | `05_comparecimento_perfil.ipynb` | `relatorios/comparecimento/` e `dados.tratados/05_comparecimento/` | **Concluída em 01/12/2026, com uma pendência** |
| 06. Plano de análise e linha de base (B0) | `06_linha_base.ipynb` | `relatorios/linha_base/` e `dados.tratados/06_linha_base/` | **Concluída em 01/12/2026: erro de referência de 3,508%** |
| 07. Mínimos e máximos de quem deixou e de quem passou a votar | `07_minimos_movimento.ipynb` (+ teste `07b`) | `relatorios/minimos/` e `dados.tratados/07_minimos/` | **Concluída em 02/12/2026** |
| 08. Compatibilizar as bases (transferidos na origem e no destino) | `08_compatibilizacao.ipynb` | `relatorios/compatibilizacao/` e `dados.tratados/08_compatibilizacao/` | **Concluída para o Brasil em 02/12/2026** (piloto do Acre em 01/12) |
| 09. Perfil de quem compareceu em cada seção (IPF) | `09_perfil_comparecimento.ipynb` | `relatorios/perfil_comparecimento/` e `dados.tratados/09_perfil/` | **Concluída em 02/12/2026** |
| 10. Mudanças de comparecimento entre os turnos | `10_transicoes_comparecimento.ipynb` | `relatorios/transicoes_comparecimento/` | **Concluída em 02/12/2026** |
| 11. Matriz de transição de votos | `11_matriz_transicao.ipynb` | `relatorios/matriz_transicao/` e `dados.tratados/11_transicao/` | **Concluída em 02/12/2026** |
| 12. Perfil eleitoral e índices de exposição | `12_exposicao.ipynb` | `relatorios/exposicao/` | **Concluída em 02/12/2026** |
| 13. Agrupamento das seções | `13_agrupamento.ipynb` | `relatorios/agrupamento/` | **Concluída em 02/12/2026** |
| 14. Diagrama de Sankey e relatório final | `14_sankey_relatorio.ipynb` | `relatorios/relatorio_final.md` e `.html` | **Concluída em 02/12/2026** |

---

## Situação atual (atualizada em 02/12/2026)

Seção para quem continuar o trabalho. **Confira os arquivos antes de confiar nesta seção.**

- **Etapas 01 a 14 concluídas.** Produto final: `relatorios/relatorio_final.md` e `relatorios/relatorio_final.html` (Sankey, limites, decomposição, conclusões robustas × dependentes de hipóteses). Metodologia auditável e decisões a revisar em `docs/METODOLOGIA.md` (marcadas **[decisão do executor — revisar]**); rubrica em `docs/RUBRICA_AVALIACAO.md`; dossiês e avaliações do Codex em `docs/avaliacoes/`.
- **Notas do revisor (Codex):** 08 9,1 · 09 5,0 (falha de rótulo, corrigida) · 10 9,4 · 11 5,0 (fluxos do B0; corrigido com B0 projetado) · 12 8,4 · 13 9,4 · 14 8,9.
- **Decisões a revisar pelo usuário:** cenário de referência θ = 10 (etapa 10); M3 no piso do 07 como estimativa principal (etapa 11); amostras de ajuste das LPs; tratamento das seções especiais por programação inteira (etapa 08); B0 projetado como matriz de fluxos de referência.
- **Pendências:** campo, agricultura familiar e assentamentos (método espacial do colega e dados territoriais); validação externa com pesquisas; restrições conjuntas das 11 colunas; sensibilidade municipal de Santarém; índice de dissimilaridade (etapa 12); componente espacial no agrupamento.
- **Como executar:** `.venv\Scripts\python -X utf8 scripts\executar_notebook.py <notebook>`. Tempos: 09 ≈ 7 min; 10 ≈ 4 min; 11 ≈ 40 min; 13 ≈ 55 min. Não rode dois pesados juntos se a memória estiver apertada.
- **Decisões do usuário que valem para tudo:** 4 covariáveis; B0 é só a referência mais simples (3,508%); diferenças de 597 e 1.566 irrisórias; raça/cor só para limites; LP com mais variáveis não expandida; intervalo garantido de quem votou só no 1º turno: 1.853.910 a 25.931.252.

---

# Registros

## 01. Origem e download dos dados

- **Criado em:** 01/12/2026
- **Situação:** concluída em 01/12/2026
- **Notebook:** `01_download_dados.ipynb`

### Origem

A fonte é o **Tribunal Superior Eleitoral (TSE)**. O catálogo é o [Portal de Dados Abertos](https://dadosabertos.tse.jus.br); os ZIPs vêm de `cdn.tse.jus.br`, e os totais para conferência, de `resultados.tse.jus.br`.

| Base | Arquivos | Cada linha representa | Catálogo |
|---|---:|---|---|
| **Votos** | 1 | uma opção de voto, em uma seção e um turno | [Resultados 2026](https://dadosabertos.tse.jus.br/dataset/resultados-2026) |
| **Detalhe da apuração** | 1 | uma seção, em um turno (CSV `_BR`, presidente) | [Resultados 2026](https://dadosabertos.tse.jus.br/dataset/resultados-2026) |
| **Locais de votação** | 1 | uma seção, em um turno (CSV `_BRASIL`) | [Eleitorado 2026](https://dadosabertos.tse.jus.br/dataset/eleitorado-2026) |
| **Transferências temporárias** | 1 | um tipo de transferência entre duas seções, em um turno | [Eleitorado 2026](https://dadosabertos.tse.jus.br/dataset/eleitorado-2026) |
| **Perfil do eleitorado** | 28 (27 UFs + exterior, ZZ) | uma combinação de características, em uma seção | [Eleitorado 2026](https://dadosabertos.tse.jus.br/dataset/eleitorado-2026) |
| **Totais oficiais (API)** | 58 (Brasil, 27 UFs e exterior, em 2 turnos) | um JSON de conferência por abrangência e turno | API de resultados do TSE |

**Total: 90 arquivos**, sendo 32 ZIPs (3,48 GB) e 58 JSONs. Em 01/12/2026, a consulta encontrou os 90 arquivos, sem baixá-los.

Eleições do TSE: **6257** (1º turno) e **6258** (2º turno).

### Endereços

| Base | Endereço |
|---|---|
| Votos | `https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip` |
| Detalhe | `https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip` |
| Locais | `https://cdn.tse.jus.br/estatistica/sead/odsele/eleitorado_locais_votacao/eleitorado_local_votacao_2026.zip` |
| Transferências | `https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_tte/transf_temporaria_secao_2026.zip` |
| Perfil | `https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_secao/perfil_eleitor_secao_2026_{UF}.zip` |
| API | `https://resultados.tse.jus.br/oficial/ele2026/{eleição}/dados/{uf}/{uf}-c0001-e00{eleição}-u.json` |

Na API, `{uf}` é a sigla em minúsculas (`br` para o total do Brasil).

### Como os dados são baixados

1. O notebook consulta todos os endereços, os tamanhos e o espaço em disco. **Esta parte não baixa nada.**
2. Cada arquivo é baixado com a extensão `.parcial`. Falhas temporárias ao abrir a conexão têm até quatro tentativas. Se a transferência for interrompida no meio, rode a etapa 3 do notebook de novo.
3. Nos ZIPs, são conferidos o tamanho e a integridade interna (CRC). Nos JSONs, confere-se se a leitura funciona.
4. O hash SHA-256 é calculado e registrado no manifesto. Só depois disso o arquivo recebe o nome final.
5. Arquivos existentes **não são substituídos**. Se o hash local mudar, o notebook termina com erro. Nos ZIPs, se a data no TSE mudar, ele avisa e mantém a versão local.
6. No fim, todos os hashes são conferidos de novo. Qualquer problema faz o notebook terminar com erro.

Os ZIPs do teste do Acre (em `dados/bruto`) podem ser copiados para evitar novo download. Isso só ocorre se tamanho e data forem iguais aos do TSE e o hash conferir. O manifesto registra essa origem.

### Organização da pasta

```text
dados.raw/
├── manifesto.json       origem, datas, tamanho e SHA-256 de cada arquivo
├── votos/               ZIP original
├── detalhe/             ZIP original
├── locais/              ZIP original
├── transferencias/      ZIP original
├── perfil_AC/ ...       uma pasta para cada UF e para o exterior (ZZ)
└── api_BR_1t/ ...       uma pasta para cada abrangência e turno
```

### Resultado da execução nacional

**Concluída sem erros em 01/12/2026** (downloads das 21:25 às 21:30 UTC). O notebook levou 5,7 minutos, e os resultados de cada célula estão salvos nele.

| Base | Arquivos | Tamanho | Como foi obtida | Versão no TSE (Last-Modified) |
|---|---:|---:|---|---|
| Votos | 1 | 0,242 GB | cópia do teste do Acre | 26/10/2026 |
| Detalhe | 1 | 0,234 GB | cópia do teste do Acre | 26/10/2026 |
| Locais | 1 | 0,167 GB | cópia do teste do Acre | 25/10/2026 |
| Transferências | 1 | 0,023 GB | cópia do teste do Acre | 17/11/2026 |
| Perfil | 28 | 2,818 GB | 27 downloads e 1 cópia (AC) | 17/07/2026 |
| API | 58 | menos de 0,001 GB | 58 downloads | não avaliada |
| **Total** | **90** | **3,485 GB** | **85 downloads (2,809 GB) e 5 cópias** | |

As 5 cópias tinham o mesmo tamanho e a mesma data da versão do TSE, e o hash conferiu.

**Conferência feita fora do notebook:**
- Os 90 arquivos do manifesto estão na pasta, com tamanho e SHA-256 corretos. Não há arquivos extras, ausentes ou com o mesmo hash de outro.
- Os 58 JSONs correspondem à abrangência, ao turno e à eleição esperados, com 100% das seções totalizadas.
- Nos JSONs, a soma das 27 UFs e do exterior é igual ao total do Brasil nos dois turnos para aptos, comparecimento, abstenções, brancos, nulos e votos válidos.

Essa conferência **não avalia o conteúdo dos ZIPs** nem compara as bases com a API. O conteúdo será avaliado na etapa 02; a comparação com a API, em uma etapa posterior.

---

## 02. Qualidade dos dados, arquivo por arquivo

- **Criado em:** 01/12/2026
- **Situação:** concluída em 01/12/2026, com as regras na versão 2
- **Notebook:** `02_qualidade_dados.ipynb`
- **Depende de:** etapa 01 concluída sem erro

### Pergunta

Cada arquivo está íntegro, completo e consistente? Quais colunas podem ser usadas?

### Método

Cada ZIP é analisado separadamente, depois da conferência do hash. São avaliados:
- **Leitura:** linhas e colunas, sem ignorar linhas com erro.
- **Completude:** ausência em cada coluna, separada do que não se aplica. Em votos, detalhe e locais, também mostra as UFs com mais ausência.
- **Unicidade:** chaves repetidas ou incompletas. No perfil, que não tem chave única, mede as linhas idênticas.
- **Validade e consistência:** valores inválidos e contas dentro do próprio arquivo.
- **Raça/cor por idade:** no perfil, verifica se a ausência muda com a idade.

No perfil, os percentuais consideram **eleitores**; nas outras bases, **linhas**. Os JSONs da API não recebem relatório: serão usados para conferir os totais em outra etapa.

### Critérios das colunas

| Ausência | Classificação |
|---|---|
| Menos de 5% | Pode usar |
| De 5% a menos de 50% | Usar com cautela |
| 50% ou mais | Não usar |

Também existem **Sem variação** (um único valor) e **Técnica** (data e hora de geração). Se a ausência for de 50% ou mais, **Não usar** prevalece sobre **Sem variação**. Os limites são critérios de trabalho e podem ser revistos.

**"Pode usar" não significa que a coluna seja útil, correta, atualizada ou sem viés.** A escolha das variáveis dos modelos será outra decisão.

### Resultado de cada arquivo

| Resultado | Significado |
|---|---|
| Pode usar | Nenhum erro ou ponto de atenção nas conferências, e nenhuma coluna com 5% ou mais de ausência |
| Pode usar, com ressalvas | Nenhum erro, mas há pontos de atenção ou colunas com 5% ou mais de ausência |
| Não usar antes de corrigir | Pelo menos uma conferência obrigatória falhou; a causa precisa ser corrigida ou explicada |
| Não usar: erro de leitura | Arquivo ausente, alterado ou com erro durante a análise |

### Entregas

- `relatorios/qualidade/<arquivo>.md`: **um relatório para cada ZIP (32 no total)**.
- `relatorios/qualidade/resumo_qualidade.xlsx`: resumo de arquivos, colunas, conferências e raça/cor por idade. Se estiver aberto no Excel, o notebook salva uma cópia com data e hora no nome e avisa que o original está desatualizado.
- `relatorios/qualidade/_resultados/`: resultados usados para retomar a análise. Se as regras mudarem, altere `VERSAO` no notebook.

### Limites

Esta etapa **não** junta as bases, não compara os dados com a API e não garante que as coordenadas estejam corretas. Isso exige outras análises.

### Teste dos notebooks (01/12/2026)

Teste em pasta temporária, com as quatro bases nacionais e o perfil do Acre. **Não substitui a execução oficial.**

| Arquivo | Linhas | Resultado no teste |
|---|---:|---|
| votos | 5.731.614 | Pode usar |
| detalhe | 998.496 | Pode usar, com ressalvas |
| locais | 1.034.358 | Pode usar, com ressalvas |
| transferencias | 1.154.903 | Pode usar |
| perfil_AC | 380.863 | Pode usar, com ressalvas |

- Ao repetir o download, os arquivos íntegros foram mantidos.
- Um arquivo alterado de propósito foi detectado pelos dois notebooks. Depois de restaurado, só ele foi analisado de novo.
- **Não testados nesse teste:** o download e a análise dos outros 27 perfis. As duas etapas foram concluídas depois (ver os resultados nacionais nos registros 01 e 02). O maior é o de São Paulo, com 4,68 GB de CSV.

### Resultado da execução nacional

**Concluída em 01/12/2026, com as regras na versão 2.** Os 32 arquivos foram lidos, somando 99.935.175 linhas. A análise completa da versão 2 levou 20,1 minutos.

| Resultado | Arquivos |
|---|---|
| Pode usar | 2: votos e transferências |
| Pode usar, com ressalvas | 30: detalhe, locais e os 28 perfis |
| Não usar | 0 |

Foram 265 conferências: 175 com resultado **OK**, 90 com **ATENÇÃO** e nenhuma com **ERRO**.

**Pontos de atenção**
- **Detalhe:** 41 seções não instaladas em cada turno, as mesmas nos dois e todas no exterior, com 423 aptos. Nelas, falta o modelo da urna. Somando os turnos, 5.678 registros têm menos de 100 aptos.
- **Locais:** faltam coordenadas em 9.594 linhas (0,93%), incluindo todas as 5.430 do exterior. No Brasil, 16 linhas de 3 locais têm coordenadas impossíveis: Santo Antônio do Jacinto (MG), Ipixuna do Pará (PA) e São Pedro do Sul (RS). O CEP termina em 000 em 563.405 das 1.028.928 linhas do Brasil (54,8%).
- **Perfil:** 91.015.804 linhas e 158.745.463 eleitores. Há 359.055 linhas idênticas excedentes, que **não devem ser apagadas sem uma conferência com outras bases**.
- **Raça/cor, identidade de gênero, quilombola e Libras:** faltam para cerca de 79,4% dos eleitores e foram classificadas como **Não usar** nos 28 arquivos. Em raça/cor, a ausência vai de 60,6% (exterior) a 84,2% (SP). A informação existe para 100% dos eleitores de 16 e 17 anos, mas só para 8,6% dos que têm 70 anos ou mais. A ausência está, portanto, ligada à idade.

**Ausência nacional nas descrições do perfil** (Brasil e exterior, em eleitores)

| Variável | Ausentes | % | Pior UF |
|---|---:|---:|---|
| Faixa etária | 1.212 | 0,0008% | AL |
| Escolaridade | 19.994 | 0,0126% | RJ |
| Gênero | 23.336 | 0,0147% | RJ |
| Estado civil | 32.985 | 0,0208% | RJ |
| Raça/cor | 126.004.656 | 79,3753% | SP |

Esta tabela foi calculada fora do notebook, a partir dos resultados dos 28 perfis. A avaliação agregada completa será feita na etapa 03.

**Problemas encontrados e corrigidos**
1. **Regra de completude (versão 1):** quando a descrição era `NÃO INFORMADO`, a ausência não era contada nos códigos de gênero, estado civil e escolaridade. Nos casos examinados, o código era `0`. Cada coluna foi afetada em 17 perfis, e **21 perfis** tiveram pelo menos uma coluna alterada. Na versão 2, um código também é considerado ausente quando sua descrição está ausente. Na comparação entre as versões, só esses três códigos mudaram. **Nenhuma classificação, conferência ou resultado geral mudou.**
2. **Resumo em Excel:** na versão 2, as 32 análises terminaram, mas o resumo não pôde ser salvo porque estava aberto no Excel. O notebook agora salva uma cópia com outro nome. A primeira versão desse ajuste tinha um erro de sintaxe, que foi corrigido. Na execução final, as análises foram reaproveitadas, e o notebook terminou sem erros.

**Resumo válido:** `resumo_qualidade_20261201_191926.xlsx`, igual aos resultados da versão 2. O `resumo_qualidade.xlsx` ainda é da **versão 1** e não deve ser usado até ser atualizado. Para isso, feche-o no Excel e rode o notebook 2 de novo.

**Pendência para a etapa de ligação entre bases:** o perfil soma 158.745.463 eleitores, **39 a menos** que os 158.745.502 aptos oficiais. A causa não foi investigada. Não presuma ligação com as 39 seções de Santarém: um número conta eleitores, e o outro, seções.

---

## 03. Escolha das variáveis do eleitor, no agregado

- **Criado em:** 01/12/2026
- **Situação:** concluída; **variáveis decididas pelo usuário em 01/12/2026**
- **Arquivo:** `03_variaveis_eleitor.ipynb`
- **Depende de:** etapa 02 concluída

### Objetivo definido pelo usuário

Traçar o perfil do eleitor de cada candidato à Presidência no 1º e no 2º turno.

### Critério definido pelo usuário

**As análises usam dados desagregados, mas as variáveis são escolhidas pela qualidade no total**, e não separadamente para cada UF.

### Limite

As bases não ligam o voto às características de cada pessoa. Elas permitem descrever o **perfil do eleitorado das seções onde cada candidato teve votos**. Estimar como cada grupo votou exige inferência ecológica, com margem de incerteza, ou pesquisas. Uma associação entre seções não prova como cada pessoa votou (falácia ecológica).

O perfil é de julho e igual nos dois turnos. Ele inclui quem não votou e não mede mudanças nas características dos eleitores entre os turnos.

### Recomendação inicial, anterior à análise nacional (substituída pelos resultados abaixo)

| Recomendação | Variáveis |
|---|---|
| Usar | Gênero e faixa etária |
| Usar com cautela | Escolaridade e estado civil (podem estar desatualizados) |
| Só para controle ou descrição agregada | Biometria e deficiência |
| Não usar | Raça/cor, identidade de gênero, quilombola, Libras e nome social |

Na época, faltava avaliar, no total, a distribuição das categorias, a variação entre as seções, a repetição entre variáveis e as categorias raras. **Essa avaliação não deveria usar os votos**, para que o resultado eleitoral não influenciasse a escolha. Ela foi feita depois, como descrito abaixo.

### Método

- **Dados:** os 28 perfis. O arquivo de locais (1º turno) foi usado só para somar as seções agregadas à principal. **Nenhum dado de voto foi usado.**
- **Regras:** definidas no notebook antes dos resultados nacionais de variação e repetição. A ausência nacional (etapa 02) e os testes do Acre já eram conhecidos. O notebook também foi testado com AC, AP e RR antes da execução nacional, e os critérios não mudaram depois.
- **Variação entre seções:** desvio-padrão dos percentuais, dando mais peso às seções com mais eleitores e descontando o esperado pelo acaso: `raiz(variância observada - (S - 1) x P x (1 - P) / N)`. S = seções, P = percentual no total e N = eleitores com informação. Para cada variável, vale o grupo com maior variação.
- **Repetição:** V de Cramér entre eleitores (verificar a partir de 0,3) e correlação entre seções (verificar a partir de 0,7, positiva ou negativa).
- **Grupos:** idade em 7 faixas, com 16–17 e 70+ separadas por causa do voto facultativo; escolaridade em 4 níveis **concluídos**; estado civil em 4 grupos. Categorias desconhecidas interrompem o notebook.

### Resultado nacional (01/12/2026; 8,0 minutos; sem erros)

158.745.463 eleitores em 498.859 seções principais com perfil (27 UFs e exterior).

| Variável | Ausência | Maior variação além do acaso entre seções | Repetição acima do limite | Recomendação do notebook |
|---|---:|---:|---|---|
| Gênero | 0,01% | 3,5 p.p. (média) | nenhuma | **Usar** |
| Idade | menos de 0,01% | 9,4 p.p. (alta) | estado civil (V = 0,34) | **Usar** |
| Escolaridade | 0,01% | 15,9 p.p. (alta) | nenhuma (com idade, V = 0,29, perto do limite) | **Usar com cautela** |
| Estado civil | 0,02% | 12,1 p.p. (alta) | idade (V = 0,34) | **Usar com cautela** |
| Biometria | não se aplica | 12,7 p.p. (alta) | nenhuma | Só para controle |
| Deficiência registrada | não se aplica | 1,9 p.p. (baixa) | nenhuma | Só para descrição agregada |
| Nome social | não se aplica | 0,0 p.p. (baixa) | nenhuma | Não usar ("sim" em 0,02%; risco à privacidade) |
| Raça/cor, identidade de gênero, quilombola e Libras | 79,38% | não avaliada | não avaliada | **Não usar** |

Biometria, deficiência e nome social vêm como quantidades, sem a opção "não informado". Isso não garante que todos os casos tenham sido registrados.

- **Entre as seções, nenhuma correlação chegou a 0,7.** A mais forte foi entre solteiros e 60–69 anos (-0,62).
- **Escolaridade e território:** no grupo sem fundamental completo, 44% da variação observada ocorre dentro dos municípios (inclui o acaso). No superior completo, são 70%. Nas faixas de idade, vai de 85% a 97%. Modelos com controle por município perdem mais informação de escolaridade do que de idade.
- **Biometria muda muito com o território:** 24,2% no exterior, 83,6% no Sudeste e de 91,5% a 95,2% nas outras regiões. Isso reforça seu uso só para controle.
- **Raça/cor:** falta em todas as regiões, de 60,6% no exterior a 82,2% no Sul. Em 95,9% das seções, falta para pelo menos 5% dos eleitores. Quem tem de 18 a 24 anos é 11,1% do total e 32,5% de quem tem raça/cor informada.
- **Categorias raras (menos de 1%):** "separado judicialmente" (0,90%), agrupado com "divorciado". As outras estão no relatório.

### Conferências

- Linhas, eleitores e ausências são iguais aos da etapa 02, em cada UF. Todas as conferências obrigatórias passaram.
- Com código separado do notebook, foram recalculados a variação de dois grupos (feminino e superior completo), o V de Cramér entre idade e estado civil e as ausências nacionais. **Todos os resultados foram iguais.** A variação e o V foram calculados a partir dos resumos gerados pelo notebook, não dos arquivos originais.
- **389 seções principais não têm perfil: todas são especiais** (243 de presos provisórios e 146 de voto em trânsito). Elas não têm eleitores no cadastro da própria seção. No 1º turno, tinham 63.149 aptos (0,04% do total). Somadas às 498.859 seções com perfil, completam as 499.248 oficiais.

### Limites

- O perfil é de julho. Não mostra quem compareceu, e as transferências temporárias não foram consideradas.
- A variação entre seções não mede a relação com o voto. Outros agrupamentos podem mudar a variação e a repetição.
- Estar completo não garante que o dado esteja correto. **Ainda falta confirmar como o TSE atualiza escolaridade e estado civil.**
- As 389 seções especiais ficam fora das análises que usam o perfil da seção, mas continuam nos totais de votos. Isso deve ser informado nos resultados.

### Entregas

- `relatorios/variaveis/relatorio_variaveis.md` e `relatorios/variaveis/variaveis_eleitor.xlsx`
- `dados.tratados/03_variaveis/` (177 MB): resumos por seção e combinações das características, por UF.

### Proposta para a decisão do usuário

1. **Variáveis principais:** gênero, idade e escolaridade, esta com cautela.
2. **Estado civil:** só em um teste para ver se os resultados mudam, porque repete parte da informação de idade.
3. **Fora da análise por candidato:** raça/cor, identidade de gênero, quilombola, Libras, nome social, biometria e deficiência. Biometria poderia ser usada só como controle, e deficiência, só em descrições agregadas.

**Decisão do usuário (01/12/2026):** usar as **quatro covariáveis** — **gênero, idade (7 faixas), escolaridade (4 níveis) e estado civil (4 grupos)** — com os agrupamentos da etapa 03. São 224 combinações possíveis (215 existem no país), em média 1,5 eleitor por combinação em uma seção mediana. Consequências: as estimativas por seção e combinação serão muito incertas e devem ser lidas somadas (zona, município, UF, país); a repetição parcial entre idade e estado civil (V = 0,34) deve ser considerada nos modelos. Raça/cor, identidade de gênero, quilombola, Libras e nome social continuam fora. Biometria e deficiência ficam só para controle ou descrição.

### Correção: o perfil de quem compareceu pode mudar entre os turnos (01/12/2026)

**Observação do usuário:** em uma mesma seção, se uma mulher se abstém no 1º turno e um homem se abstém no 2º, o perfil de gênero de quem compareceu muda, mesmo que o total de abstenções seja igual.

**A observação está correta.** É preciso separar três perfis:
1. **Cadastrados:** a base por seção é uma só, de julho. Por isso, quando ele é ponderado pelos votos, a mudança entre turnos vem da distribuição dos votos entre as seções. **Isso vale só para essa medida.**
2. **Quem compareceu:** pode mudar entre os turnos, mas a base por seção não mostra essa mudança.
3. **Quem votou em cada candidato:** não é observado, pois o voto é secreto.

**Consequência:** o perfil cadastrado ponderado não deve ser chamado de perfil de quem votou. O total de abstenções por seção já é conhecido (base de detalhe) e não precisa ser estimado pelo perfil. O que dá para estimar é **o perfil de quem se absteve e de quem compareceu**.

**Proposta (não executada):** usar a base de comparecimento por perfil (município e zona) e estimar o perfil por seção. As estimativas devem respeitar três totais: cadastrados por grupo na seção, comparecimento da seção e comparecimento do grupo na zona (ajuste proporcional iterativo, IPF). Antes, é preciso compatibilizar as bases, pois o cadastro é de julho e há transferências temporárias. Mesmo que os totais batam, a distribuição dentro da seção dependerá de uma hipótese: depois dos ajustes, não há outras diferenças entre as seções da zona na relação entre grupo e comparecimento. O resultado será uma **estimativa** e mostrará só saldos, não quais pessoas se abstiveram.

**Base de comparecimento:** em 01/12/2026, foram lidos até 300 KB do início dos arquivos de RR, AP, AC e ZZ no servidor do TSE (1,2 MB no total, contando o índice do ZIP; nada foi salvo). Os trechos só tinham o **1º turno**, e em todas as linhas `aptos = comparecimento + abstenção`. Projetando esses trechos para cada arquivo, o número de aptos seria de 1,9 a 2,2 vezes o esperado em um turno. Isso é **indício, não prova**, de que há dois turnos. **A base não foi baixada, e falta confirmar se ela tem o 2º turno.** ~~O ZIP também traz um CSV com a sigla `IL`~~ **Correção:** não existe CSV `IL`. O código usou as duas últimas letras de `_BRASIL.csv`; esse é o arquivo nacional. A base foi baixada depois e **tem os dois turnos** (registro 05).

### Base adicional a avaliar

Comparecimento e abstenção por perfil (`perfil_comparecimento_abstencao_2026.zip`, TSE, 450 MB), por município e zona. **Não foi baixada** e depende de autorização. Falta confirmar se tem os dois turnos e avaliar sua qualidade.

---

## 04. Votos em cada turno

- **Data:** 01/12/2026
- **Situação:** concluída
- **Arquivo:** `04_votos_por_turno.ipynb`
- **Depende de:** etapas 01 e 02. Não usa o perfil nem depende da escolha das variáveis.

### Pergunta

Quantos votos cada candidato teve no 1º e no 2º turno, incluindo brancos, nulos, abstenções e os demais casos?

### Dados e método

- Os votos foram somados por seção a partir dos CSVs `_BR` das bases de votos e detalhe, na versão registrada no manifesto. A API serviu para identificar os candidatos e conferir os totais.
- Cada eleitor apto entra em uma única categoria: candidato, branco, nulo, nulo técnico, abstenção ou seção não instalada.
- Votos em números fora da lista de candidatos são nulos técnicos. Foi encontrado só o número **28**, no 1º turno. O total é igual ao `vnt` da API no Brasil, em cada UF e no exterior.
- Os 423 eleitores das 41 seções não instaladas, em cada turno, não contam como comparecimento nem abstenção.

### Resultado (Brasil, com o exterior)

| Categoria | 1º turno | 2º turno | Diferença |
|---|---:|---:|---:|
| Flávio Bolsonaro (PL) | 56.104.503 | 59.826.041 | +3.721.538 |
| Lula (PT) | 53.879.538 | 64.256.232 | +10.376.694 |
| Augusto Cury (Avante) | 3.448.569 | – | -3.448.569 |
| Renan Santos (Missão) | 2.675.887 | – | -2.675.887 |
| Ronaldo Caiado (PSD) | 2.605.148 | – | -2.605.148 |
| Zema (Novo) | 326.488 | – | -326.488 |
| Samara (UP) | 122.911 | – | -122.911 |
| Hertz Dias (PSTU) | 43.103 | – | -43.103 |
| Clariana Barão (DC) | 40.043 | – | -40.043 |
| Edmilson Costa (PCB) | 22.693 | – | -22.693 |
| Wilson Grassi (Democrata) | 16.881 | – | -16.881 |
| Rui Costa Pimenta (PCO) | 15.024 | – | -15.024 |
| Brancos | 2.300.798 | 1.430.496 | -870.302 |
| Nulos (sem os técnicos) | 3.669.003 | 2.723.305 | -945.698 |
| Nulos técnicos | 5.246 | 0 | -5.246 |
| Abstenções | 33.469.244 | 30.509.005 | -2.960.239 |
| Seções não instaladas | 423 | 423 | 0 |
| **Total de aptos** | **158.745.502** | **158.745.502** | **0** |

- Os outros 10 candidatos somaram 9.316.747 votos. Lula cresceu mais do que isso. Mesmo que tivesse recebido todos esses votos, **pelo menos 1.059.947** teriam de vir de abstenções, brancos, nulos ou eleitores de Flávio. É um limite mínimo, não uma estimativa do fluxo.
- Lula cresceu nas 27 UFs e no exterior. Flávio caiu em 6 UFs: AC, AM, AP, MA, RR e TO.
- As abstenções caíram no total, mas cresceram em 9 UFs: AC, AM, AP, MA, PA, PI, RO, RR e TO.
- O mais votado só mudou em **MG**: Flávio no 1º turno e Lula no 2º.

### Conferências

- As 9 conferências do notebook passaram. **Os 870 totais comparados são iguais aos da API** (Brasil, 27 UFs e exterior, nos dois turnos).
- As categorias somam o total de aptos em todos os locais. Em cada seção, a soma dos votos é igual ao comparecimento, e brancos e nulos são iguais nas duas bases. Nas seções instaladas, comparecimento + abstenções = aptos.
- Com outro código, os votos foram somados direto do ZIP original. Os 8 totais conferidos (Lula e Flávio nos dois turnos; Cury, número 28 e brancos no 1º; nulos no 2º) são iguais. Os destaques por UF foram calculados, também com outro código, a partir do Excel gerado.
- Duas seções do exterior foram instaladas, mas ninguém compareceu: Ciudad Guayana (72 aptos, nos dois turnos) e Trípoli (30 aptos, no 2º turno).

### Limites

- As diferenças são **saldos** e não mostram para onde foi o voto de cada pessoa.
- O total nacional de aptos é igual nos dois turnos, mas muda nas UFs e no exterior. Isso afeta a soma das diferenças em cada local.

### Entregas

- `relatorios/votos/votos_por_turno.md`
- `relatorios/votos/votos_por_turno.xlsx`: Brasil, resumo, UFs e exterior (todas as categorias), totais por local, nulos técnicos e conferências.

---

## 05. A base de comparecimento por perfil agrega conhecimento?

- **Data:** 01/12/2026
- **Situação:** concluída, com uma pendência
- **Arquivos:** `01_download_dados.ipynb` (download), `02_qualidade_dados.ipynb` (qualidade) e `05_comparecimento_perfil.ipynb` (avaliação)
- **Depende de:** etapas 01, 02 e 03. **Não usa votos.**

### Bases incluídas

Com autorização do usuário, duas bases foram acrescentadas à `dados.raw`. Os 90 registros anteriores do manifesto e os 32 resultados anteriores de qualidade não mudaram; a pasta agora tem **92 arquivos**.

| Base | Arquivo | Tamanho | Versão no TSE | Qualidade (etapa 02) |
|---|---|---:|---|---|
| Comparecimento e abstenção por perfil | `perfil_comparecimento_abstencao_2026.zip` | 450 MB | 27/11/2026 | Pode usar, com ressalvas: 22.121.816 linhas e nenhum erro obrigatório |
| Comparecimento dos transferidos | `perfil_comparecimento_abstencao_eleitor_tte_2026.zip` | 21 MB | 27/11/2026 | Pode usar, com ressalvas: 989.878 linhas e nenhum erro obrigatório |

- **Comparecimento por perfil:** analisado pelo CSV `_BRASIL`. O ZIP também traz 28 CSVs, um para cada UF e o exterior. Tem os dois turnos, e `aptos = comparecimento + abstenção` e `comparecimento = facultativo + obrigatório` em todas as linhas. Gênero, idade, escolaridade e estado civil faltam para menos de 0,1% dos aptos. Raça/cor, identidade de gênero, quilombola e Libras faltam para 79,38%; idioma indígena, 97,19%; idioma quilombola, 97,23%; grupo indígena, 99,82%. Nos quatro últimos, `-1` pode significar que a pergunta não se aplica. Há 28.126 linhas excedentes com a mesma combinação, que **devem ser somadas**.
- **Comparecimento dos transferidos:** tem os dois turnos e zona de origem e de destino. Gênero, idade, escolaridade, estado civil e tipo de transferência estão quase completos. Em 181.232 linhas, a zona de origem é a de destino (transferência dentro da mesma zona). Os totais são **1.179.273 transferidos**, iguais aos da base de transferências por seção (595.156 no 1º turno e 584.117 no 2º).
- **Regras da etapa 02:** foram acrescentadas regras para essas bases. A versão das regras das outras não mudou. Na tabela de maior ausência por UF, a contagem passou a usar o peso de cada base; nas que contam linhas, o resultado é o mesmo.

### Perguntas e critérios

As perguntas foram definidas antes da análise nacional. Os limites (1 p.p., 1 p.p. e 99%) foram definidos depois de ler a qualidade nacional e os dados de RR e AM. **Por isso, não são totalmente cegos.**

| Pergunta | Resultado | Evidência |
|---|---|---|
| 1. É confiável? (obrigatória) | **Pendente** | Nenhum erro obrigatório; aptos iguais ao cadastro nos dois turnos. O comparecimento nacional é **597** maior que o oficial no 1º turno e **1.566** maior no 2º, ainda sem explicação |
| 2. Permite comparar os turnos? (obrigatória) | Sim | Dois turnos, com os mesmos aptos em todas as combinações de zona e grupo |
| 3. Mostra algo que o cadastro não mostra? | Sim | Pessoas de 70 anos ou mais eram 10,87% dos aptos, mas 7,00% de quem compareceu no 1º turno e 7,85% no 2º. Pessoas sem fundamental completo eram 30,71% dos aptos e 28,22% de quem compareceu no 1º turno |
| 4. Mostra mudanças diferentes entre grupos? | Sim | A abstenção caiu 7,51 p.p. entre quem tem 70 anos ou mais, 5,52 p.p. entre viúvos e 3,28 p.p. entre quem não tem fundamental completo, contra cerca de 1 a 2 p.p. nos demais grupos. Entre voto facultativo e obrigatório, a queda foi de 6,53 p.p. e 1,11 p.p. Entre gêneros, a diferença foi de só 0,09 p.p. |
| 5. Pode ser combinada com o perfil por seção? | Sim | Os aptos por zona e grupo são **iguais ao perfil por seção somado em 100%** das combinações, nas quatro variáveis principais |

**Conclusão do notebook:** a base **agrega conhecimento**, com a pendência da pergunta 1, e pode ser usada nas estimativas por seção.

### Achados

- **Os aptos seguem o cadastro de julho, não o total oficial:** 158.745.463 em cada turno, 39 a menos que o total oficial. É a mesma diferença já registrada no perfil.
- **O comparecimento nesta base não bate com o oficial em nenhuma combinação de UF e turno (0 de 56).** O mais provável é que os transferidos sejam contados na zona de origem, e o comparecimento oficial, na seção de destino. **Isso ainda precisa ser confirmado.**
- **O comparecimento dos transferidos é igual nas duas bases** (560.332 no 1º turno e 549.264 no 2º). Portanto, elas são coerentes entre si.
- **A queda da abstenção foi maior entre pessoas com voto facultativo** (6,53 p.p.) do que entre as obrigadas a votar (1,11 p.p.), principalmente entre quem tem 70 anos ou mais. Esses dados mostram **comparecimento, não voto**.
- **Na mesma zona, a mudança na abstenção variou mais entre faixas etárias** (desvio de 2,25 p.p.) **e menos entre gêneros** (0,36 p.p.). A medida é descritiva, e grupos pequenos aumentam a variação por acaso.
- **Raça/cor continua sem uso:** falta para 79,38% dos aptos, 79,44% de quem compareceu no 1º turno e 79,66% no 2º.

### Correção a registros anteriores

Foi dito que só se conhecia a quantidade de transferidos, não o perfil deles. **Isso estava errado:** a base de comparecimento dos transferidos traz gênero, idade, escolaridade, estado civil e tipo de transferência, por zona de origem e de destino.

### Limites

- Os dados vão só até município e zona. Por seção, o perfil de quem compareceu terá de ser estimado, com a incerteza informada.
- A base não mostra votos. O perfil de quem compareceu não é o perfil dos eleitores de um candidato.
- Os limites dos critérios não foram totalmente definidos antes de olhar os dados.

### Pendências e próximos passos

1. **Decisão do usuário (01/12/2026):** as diferenças de 597 e 1.566 no total nacional são **irrisórias** (cerca de 0,001%) e não impedem o uso da base; a pergunta 1 passa a ser tratada como aprovada com essa tolerância. Ainda assim, **na zona**, a diferença entre contagem por origem e por destino dos transferidos precisa ser compatibilizada antes do IPF. Antes, o texto era: explicar as diferenças de 597 e 1.566 no comparecimento nacional e as diferenças por UF, usando a base dos transferidos e as seções não instaladas. Até lá, a pergunta 1 continua pendente.
2. Só depois disso, estimar o perfil de quem compareceu em cada seção, com IPF, e testar o método com simulações.

### Entregas

- `relatorios/qualidade/comparecimento.md` e `relatorios/qualidade/comparecimento_tte.md`
- `relatorios/comparecimento/avaliacao_comparecimento.md` e `avaliacao_comparecimento.xlsx`
- `dados.tratados/05_comparecimento/zona_grupos.parquet`

---

## 06. Plano de análise e linha de base (B0)

- **Data:** 01/12/2026
- **Situação:** concluída em 01/12/2026, com o notebook `06_linha_base.ipynb`
- **Depende de:** etapas 03, 04 e 05

### Plano definido pelo usuário

1. **Trabalhar com dados reais sempre que possível e estimar a "folha pela árvore" só quando necessário.**
2. **Perfil de quem compareceu por seção e turno:** estimado com as quatro covariáveis, a partir do cadastro por seção, do comparecimento por seção e do comparecimento por zona e grupo (IPF). Somadas, as estimativas **têm de reproduzir exatamente** os totais reais da seção e da zona; depois são agregadas por município, UF e país.
3. **Fluxos de comparecimento:** estimar quantos votaram só no 1º turno, só no 2º e em nenhum. Atenção: com dados agregados, só o **saldo** é observado; os fluxos brutos exigem hipóteses e serão apresentados com limites e incerteza.
4. **Agrupar as seções** pelo perfil e pelo padrão de mudança entre os turnos.
5. **Diagrama de Sankey** do 1º para o 2º turno, a partir das matrizes estimadas, com a incerteza.

### Linha de base B0: regra proporcional do HTML do usuário

Arquivo de referência: `simulador_de_diagrama_de_sankey_migra_o_de_votos.html` (fornecido pelo usuário, fora do projeto).

**Regra:** quem votou em Lula ou Flávio no 1º turno repete o voto; quem continuou se abstendo, branco ou nulo fica onde estava, até o total do 2º turno; o restante de cada origem vai **26,40% para Flávio e 73,60% para Lula**, a proporção do ganho líquido nacional.

**Conferência dos números (01/12/2026):** todas as origens batem com o notebook 04 e somam 14.098.232, o ganho conjunto de Lula e Flávio. "Outros candidatos" (260.655) são os seis menores; "nulos" (950.944) incluem os nulos técnicos.

**O que B0 supõe, e por isso é uma linha de base, não uma estimativa:**
- todas as origens se dividem igualmente entre os dois candidatos, em todo o país;
- ninguém troca de candidato e ninguém que votou no 1º turno se abstém no 2º (troca mínima: só o saldo).

**Medida de desempenho:** a matriz B0 é aplicada a cada seção instalada nos dois turnos (499.207), e o 2º turno previsto é comparado com o real. O erro é o **% de aptos do 2º turno colocados na categoria errada** (índice de dissimilaridade), somado no país.

**Resultado oficial (notebook 06):**

| Modelo | Teste | Erro total | Flávio | Lula | Brancos | Nulos | Abstenção |
|---|---|---:|---:|---:|---:|---:|---:|
| B0: regra nacional | todas as seções | 3,505% | 0,869 | 1,067 | 0,235 | 0,363 | 0,970 |
| B0 por UF | todas as seções | 3,328% | 0,879 | 1,015 | 0,232 | 0,332 | 0,870 |
| **B0: regra nacional** | **municípios fora do ajuste** | **3,508%** | 0,870 | 1,068 | 0,235 | 0,363 | 0,971 |
| B0 por UF | municípios fora do ajuste | 4,314% | 1,356 | 1,512 | 0,233 | 0,334 | 0,880 |

**Erro de referência para os próximos modelos: 3,508%** (B0 nacional, testado em municípios fora do ajuste).

- **Teste:** os municípios foram divididos em **5 partes fixas** (`dados.tratados/06_linha_base/partes_municipios.csv`), definidas pelo hash SHA-256 do código e sem relação com os votos. A matriz é calculada com quatro partes e testada na quinta. Os próximos modelos devem usar as mesmas partes.
- **Regra por UF:** erra menos quando usa todas as seções, mas **erra mais quando testada em municípios fora do ajuste** (4,314%). Isso mostra por que os modelos precisam ser testados em dados que não usaram no ajuste. O DF tem um único município; quando ele ficou fora do ajuste (parte 3), usou-se a matriz nacional.
- **Limite de 100%:** quando brancos, nulos ou abstenções aumentam de um turno para o outro, a parte que fica na mesma categoria é limitada a 100%. B0 não representa aumentos nessas categorias, e esse erro aparece na medida.

**Correção:** o primeiro cálculo, feito fora dos notebooks, deu **3,164%** para a regra por UF. **Estava errado:** em 12 UFs (AC, AM, AP, DF, ES, MA, PA, PI, RO, RR, TO e ZZ), brancos, nulos ou abstenções aumentaram, e o script deixou a parte que fica passar de 100%. Isso criou **fluxos negativos para os candidatos**. O valor nacional (3,505%) não foi afetado, porque essas categorias caíram no total do país.

Valores por categoria em pontos percentuais do total de aptos. 3,508% equivale a cerca de 5,6 milhões de eleitores alocados na categoria errada.

**Como usar B0:** um modelo novo só é melhor se (1) reduzir esse erro em seções **não usadas para ajustá-lo** (por exemplo, separando zonas ou municípios inteiros); e (2) recuperar melhor fluxos conhecidos em **simulações com resposta verdadeira**. Prever bem os totais do 2º turno não garante que os fluxos estejam certos: modelos diferentes podem reproduzir os mesmos totais com fluxos diferentes.

**Entregas:** `06_linha_base.ipynb`; `relatorios/linha_base/linha_base_b0.md` e `.xlsx`; em `dados.tratados/06_linha_base/`, `secoes_turnos.parquet` (uma linha por seção instalada, com as categorias dos dois turnos), `partes_municipios.csv` e `matriz_b0.json`.

**Conferências do notebook:** as categorias somam os aptos em cada seção, nos dois turnos; os totais batem com o notebook 04 e a API; as origens do saldo são iguais às do simulador.

---

## 07. Mínimos de quem deixou de votar e de quem passou a votar (sugestão de um colega)

- **Data:** 01/12/2026
- **Situação:** verificado com scripts **fora dos notebooks**; ainda deve virar notebook
- **Depende de:** etapas 05 e 06

### Ideia

A sugestão é de Ernesto Galindo, colega do usuário. Em cada célula fixa de eleitores, como uma seção ou uma combinação de zona e perfil, só se observa o **saldo** do comparecimento. Somando **separadamente** as quedas e os aumentos de todas as células, obtêm-se **mínimos garantidos**:
- **queda:** pelo menos esse número de pessoas votou no 1º turno e não votou no 2º;
- **aumento:** pelo menos esse número não votou no 1º turno e votou no 2º.

Quanto mais fina a divisão, maiores os mínimos. Se duas divisões dos mesmos eleitores dão mínimos diferentes, **o maior continua sendo um mínimo válido**.

**Condição:** cada célula deve ter **os mesmos aptos nos dois turnos**. A condição foi atendida em todas as divisões testadas.

### Resultado (Brasil e exterior)

| Divisão | Combinações | Mínimo dos que deixaram de votar | Mínimo dos que passaram a votar | Saldo |
|---|---:|---:|---:|---:|
| Brasil, sem divisão | 1 | 0 | 2.960.239 | +2.960.239 |
| Zona, a partir da soma das seções | – | 354.965 | 3.315.204 | +2.960.239 |
| Município e zona (base de comparecimento) | 6.292 | 381.740 | 3.342.948 | +2.961.208 |
| **Seção** | 499.207 | **662.709** | 3.622.948 | +2.960.239 |
| Município e zona × 4 variáveis (grupos da etapa 03) × raça informada ou não | – | 994.108 | 3.955.316 | +2.961.208 |
| Município e zona × 4 variáveis (categorias originais) | 4.337.215 | 1.325.618 | 4.286.826 | +2.961.208 |
| O mesmo + raça/cor, incluindo "não informado" | 8.797.194 | 1.746.256 | 4.707.464 | +2.961.208 |
| **Município e zona × as 11 colunas de perfil** | 11.046.845 | **1.853.910** | **4.815.118** | +2.961.208 |

As bases por seção e de comparecimento diferem em 969 eleitores no saldo, por causa da diferença já registrada no comparecimento nacional (registro 05).

### Leitura

- **Mínimos, não estimativas:** pelo menos **1,85 milhão** de eleitores votou no 1º turno e se absteve no 2º, e pelo menos **4,82 milhões** fizeram o contrário. Os valores reais podem ser maiores, porque trocas dentro da mesma célula continuam invisíveis.
- **B0 e os mínimos (reformulado a pedido do usuário):** B0 é só a referência mais simples. Todos os modelos partem dos mesmos totais do 1º e do 2º turno, mas podem descrever caminhos diferentes entre eles. A história de B0 é a mais simples possível: ninguém que votou no 1º turno se abstém no 2º. Os mínimos mostram que **pelo menos 1,85 milhão fez isso**, então os próximos modelos devem respeitar esses mínimos ao descrever o caminho.
- **Raça/cor:** para calcular esses mínimos, "não informado" pode ser tratado como mais uma categoria. A ausência não invalida o cálculo, e raça/cor aumenta o mínimo em cerca de 420 mil. **Mas continua sem uso para descrever como cada grupo racial se comportou**, porque falta para 79% dos aptos e a ausência depende da idade.
- **Privacidade:** a divisão mais fina tem mais de 11 milhões de combinações, muitas com pouquíssimas pessoas. Elas servem só para cálculo; resultados devem ser divulgados agregados.

### Proposta para o plano (aguarda o usuário)

1. Criar um notebook para esses mínimos, por zona, município, UF e país.
2. Combinar a divisão por seção com a divisão por zona e perfil. Uma programação linear por zona pode encontrar o menor fluxo compatível com as duas ao mesmo tempo, que será maior ou igual ao maior dos dois mínimos.
3. Usar os mínimos como **restrições** nas estimativas de fluxo e na matriz de transição, e como medida para comparar modelos com B0.
4. **Melhoria a testar (pedido do usuário, 01/12/2026):** rodar a programação linear em **AC e RR** com grupos mais detalhados, começando por **raça/cor** (com "não informado" como categoria) e depois com as **8 colunas comuns às duas bases** (gênero, idade, escolaridade, estado civil, raça/cor, identidade de gênero, quilombola e Libras). Comparar com a versão de 4 variáveis agrupadas: quanto o mínimo sobe, quanto o máximo desce e quanto tempo leva. Só depois decidir se a versão vale para o Brasil. Raça/cor entra só para dividir os eleitores no cálculo dos limites, não para interpretar o comportamento dos grupos raciais. Idioma indígena, grupo indígena e idioma quilombola não existem no cadastro por seção e só podem ser usados na Parte A.
5. Usar os resultados para calibrar outras análises, como o método espacial de outro colega para estimar o voto no campo, na agricultura familiar e nos assentamentos. Isso ainda não foi avaliado.


### Notebook 07: execução nacional interrompida (01/12/2026)

A pedido do usuário, a execução nacional do notebook 07 foi interrompida para rodar o teste 07b. Ficaram salvas **17 UFs** (AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE e PI), que serão reaproveitadas. Faltam PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO e ZZ. Nenhum processo ficou ativo, e o arquivo do notebook não foi alterado.

### Teste 07b: programação linear com mais variáveis (AC e RR, 01/12/2026)

Notebook `07b_minimos_mais_variaveis.ipynb`; relatório `relatorios/minimos_teste/teste_mais_variaveis.md`. Rodou em 4,0 minutos, com 4 processos. O cadastro bateu com a base de comparecimento em todas as versões, e nenhuma zona precisou de folga.

| Versão | Células | Mínimo inteiro | Máximo inteiro | Tempo |
|---|---:|---:|---:|---:|
| 4 variáveis agrupadas | 256.098 | 60.628 | 248.524 | 37 s |
| + raça/cor | 371.571 | 61.922 (+2,1%) | 245.845 (−1,1%) | 95 s |
| 8 colunas comuns | 379.658 | 62.169 (+2,5%) | 245.009 (−1,4%) | 79 s |

Mínimos da **Parte A** (só zona, sem programação linear), nas mesmas UFs: 4 variáveis agrupadas, 60.617; 4 com as categorias originais, 63.123; + raça/cor, 65.776; **11 colunas, 66.468**.

**Conclusões:**
- A versão de 4 variáveis repetiu o resultado anterior do notebook 07 em AC e RR (60.628 e 248.524).
- **Nenhuma zona teve solução fracionária** nas três versões; os arredondamentos conservadores não mudaram os valores.
- Mais variáveis aumentaram as células em cerca de 45%, o tempo em cerca de 2 vezes, e quase não mudaram os limites: mínimo até +2,5%, máximo até −1,4%. O teste não confirmou a expectativa de que o máximo cairia bastante.
- Para o **mínimo**, a Parte A com as categorias originais rende mais que a programação linear com grupos agrupados (66.468 com 11 colunas, contra 62.169 com 8 colunas agrupadas). A programação linear acrescenta muito pouco às divisões por zona (cerca de 6 a 11 pessoas nessas UFs).
- O **máximo** continua cerca de 4 vezes o mínimo. Os dados agregados não restringem muito a troca dentro dos grupos; reduzir esse intervalo exigirá hipóteses (modelos), não apenas mais variáveis.

**Recomendação (aguarda o usuário):** não expandir a versão com mais variáveis para o Brasil. Usar a **Parte A com 11 colunas** como mínimo nacional (1.853.910), concluir a execução do notebook 07 com 4 variáveis para obter o **máximo**, e incorporar ao notebook 07 o arredondamento conservador. Ressalva: o teste usou só AC e RR, UFs pequenas; o resultado pode ser diferente em UFs grandes.



### Resultado nacional do notebook 07 (concluído em 02/12/2026)

Execução retomada com `PROCESSOS=6`; as 17 UFs salvas foram reaproveitadas. Tempo da retomada: 36 minutos (São Paulo: 18,5 minutos). Sem erros.

**Pessoas que votaram no 1º turno e não no 2º (Brasil e exterior):**

| Cálculo | Pessoas |
|---|---:|
| Mínimo só por município e zona | 381.740 |
| Mínimo só por seção (com intervalo dos transferidos) | 515.855 |
| Mínimo por zona × 4 variáveis agrupadas | 841.418 |
| Mínimo da programação linear (seção + zona × 4 agrupadas) | 854.204 |
| **Mínimo por zona × 11 colunas de perfil (Parte A)** | **1.853.910** |
| **Máximo da programação linear (4 agrupadas)** | **28.753.583** |

- **Mínimo nacional recomendado: 1.853.910** (Parte A, 11 colunas). A programação linear acrescenta só 12.786 pessoas (1,5%) ao mínimo por zona e grupo agrupado, e fica abaixo da Parte A com categorias originais.
- **Máximo: 28.753.583**, cerca de 18% do eleitorado e 15,5 vezes o mínimo. Os dados agregados restringem pouco a troca dentro dos grupos.
- **Leitura:** entre **1,85 milhão e 28,75 milhões** de pessoas votaram no 1º turno e não no 2º. Como o saldo do comparecimento foi de +2.961.208, entre **4,82 milhões e 31,71 milhões** fizeram o contrário. Reduzir esse intervalo exige modelos com hipóteses (etapas seguintes).
- **Conferências:** cadastro por seção igual à base de comparecimento em todas as zonas e grupos; mínimo combinado ≥ mínimos separados e ≤ máximo em todas as zonas; **nenhuma solução fracionária**, portanto os arredondamentos conservadores não mudaram os valores.
- **Máximo por zona e grupo (02/12/2026, script fora dos notebooks; incorporar ao notebook 07):** em cada célula, o máximo de quem votou só no 1º turno é `min(c1, aptos − c2)`. Somando nas divisões da base de comparecimento:

  | Divisão | Mínimo | Máximo | Máximo (% dos aptos) |
  |---|---:|---:|---:|
  | Só município e zona | 381.740 | 30.305.630 | 19,1% |
  | Zona × 4 originais | 1.325.618 | 27.009.408 | 17,0% |
  | Zona × 4 originais + raça/cor | 1.746.256 | 26.283.519 | 16,6% |
  | **Zona × 11 colunas** | **1.853.910** | **25.931.252** | 16,3% |

  **Intervalo garantido atualizado: de 1.853.910 a 25.931.252** pessoas votaram no 1º turno e não no 2º (e de 4.815.118 a 28.892.460 fizeram o contrário). O máximo da programação linear (28.753.583) é válido, mas mais largo, porque usou as 4 variáveis agrupadas.
- **Folgas:** 70 das 6.292 zonas, somando 2.294 eleitores: **69 no exterior** (2.282) e 1 no Paraná (12). Nessas zonas, os limites são aproximados. A causa não foi investigada; pode estar ligada às seções não instaladas do exterior.
- **Maiores problemas:** zona 29 de Palmas (TO, 50.348 células) e zonas 374 e 372 de São Paulo (cerca de 49 mil células cada).

---

## 08. Compatibilizar as bases: transferidos na origem e no destino

- **Data:** 01/12/2026
- **Situação:** piloto do **Acre** concluído; Brasil pendente
- **Arquivo:** `08_compatibilizacao.ipynb` (variável `UFS`, padrão `AC`)
- **Depende de:** etapas 03, 05 e 06. **Não usa votos em candidatos.**

### Problema

O cadastro por seção e a base de comparecimento por zona e grupo contam os transferidos temporários na **origem**. O resultado oficial por seção conta **onde votaram** (destino). Sem compatibilizar, os totais de zona e seção não fecham.

### Método

1. **Zona e grupo no destino (conta exata):** `destino = origem − transferidos que saíram + transferidos que entraram`, por turno, zona e grupo das 4 variáveis, usando a base de comparecimento dos transferidos.
2. **Seção na origem (estimativa):** `comparecimento na origem = oficial − transferidos que votaram na seção + transferidos da seção que votaram em outro lugar`. Quantos transferidos votaram é conhecido por **turno, tipo de transferência e par de zonas**; esse total é distribuído entre os pares de seções de forma proporcional ao número de transferidos, com arredondamento pelo método dos maiores restos. A seção fica sempre dentro do intervalo possível. Foi escolhido o critério da **origem** para a seção porque é o do cadastro por seção e grupo, que será usado no IPF.

### Resultado do Acre

Todas as conferências passaram, exceto **1 eleitor** em Tarauacá, zona 5, no 1º turno:

| Conferência | Itens | Diferentes |
|---|---:|---:|
| Transferidos que saíram, por zona e grupo: base dos transferidos = base de comparecimento | 1.544 | 0 |
| Transferidos por zona = por seção (origem e destino) | 46 + 46 | 0 |
| Aptos: origem − saídas + entradas = oficial, por zona e turno | 46 | 0 |
| Comparecimento: origem − saídas + entradas = oficial, por zona e turno | 46 | **1** (−1 eleitor) |
| Seção na origem dentro do intervalo possível e entre 0 e o cadastro | 4.540 | 0 |
| Soma das seções na origem = base de comparecimento, por zona | 46 | **1** (o mesmo eleitor) |

| Turno | Comparecimento oficial (destino) | Transferidos que entraram e votaram | Transferidos que saíram e votaram | Comparecimento na origem |
|---|---:|---:|---:|---:|
| 1 | 488.330 | 3.419 | 3.986 | 488.897 |
| 2 | 453.654 | 3.172 | 3.786 | 454.268 |

- **A hipótese do registro 05 está confirmada no Acre:** a base de comparecimento conta os transferidos na origem, e a conversão reproduz os totais oficiais por zona.
- Os tipos de transferência têm os mesmos nomes nas duas bases e foram usados na distribuição.
- A diferença de 1 eleitor não foi explicada. É do mesmo tipo das diferenças nacionais de 597 e 1.566, tratadas como irrisórias pelo usuário.

### Arquivos

`dados.tratados/08_compatibilizacao/zona_grupos_destino_AC.parquet` e `secoes_origem_AC.parquet`; relatório `relatorios/compatibilizacao/compatibilizacao_AC.md`.

### Limites e próximos passos

- Por seção, quantos transferidos votaram é estimado; o intervalo possível não depende dessa estimativa.
- Rodar para o Brasil (`UFS` com todas as UFs) depois que o notebook 07 terminar, para não disputar memória. Verificar se as diferenças nacionais de 597 e 1.566 se concentram em poucas zonas.

---

## Histórico: testes anteriores a este registro

Antes deste arquivo, foram feitos testes exploratórios, quase todos só com o Acre. Os arquivos estão em `scripts/`, `sql/`, `docs/`, `saidas/` e `dados/`. Eles servem como referência, mas **não fazem parte das etapas acima nem substituem os relatórios nacionais**.

Pontos a verificar no Brasil, depois da etapa 02:
- **Nulos técnicos:** no Acre, votos na opção 28 (1º turno) são nulos técnicos, não votos em outros candidatos.
- **Linhas idênticas do perfil:** no Acre, são necessárias para o total de eleitores fechar.
- **Perfil e aptos:** no Acre, com as seções agregadas somadas à principal, `perfil + entradas - saídas = aptos` fecha em todas as seções.
- **Raça/cor:** no Acre, falta para 71,2% dos eleitores, e a ausência muda muito com a idade.
- **Santarém (PA):** 39 seções citadas nas transferências não estão no cadastro de locais. A causa é desconhecida.

---

## Modelo para novos registros

```markdown
## NN. Nome da análise

- **Data:**
- **Situação:** planejada | em andamento | concluída | interrompida
- **Arquivo:**
- **Depende de:**

### Pergunta
### Dados usados (arquivos e versões)
### Método
### Conferências
### Resultados
### Limites
### Decisões e próximos passos
```


---

## Revisão do projeto em 01/12/2026

A revisão conferiu os 92 arquivos do manifesto por tamanho e SHA-256, os 34 relatórios Markdown de qualidade e as saídas salvas dos seis notebooks. Foram refeitas consultas aos Parquets tratados e à base de transferência temporária. As bases e os relatórios existentes foram preservados.

- **Votos e comparecimento.** A tabela tratada tem 499.207 chaves únicas de seções instaladas nos dois turnos. Em todas elas, as categorias somam os aptos. Os totais nacionais de Lula, Flávio, aptos nas seções instaladas, brancos, nulos e abstenções coincidem com os dois JSONs locais da API do TSE.
- **Linha de base nacional.** Reproduzida com as cinco partes fixas por município e denominador de 158.745.079 aptos no segundo turno. O erro foi de 3,505% no ajuste completo e 3,508% fora do ajuste. A medida compara totais por seção.
- **Variante por UF.** Os erros de 3,328% e 4,314% são reproduzíveis, mas a regra do ganho líquido ainda produz coeficientes negativos. A fração do ganho conjunto atribuída a Flávio ficou fora do intervalo de 0 a 1 em seis UFs no ajuste completo e em 26 combinações de UF e parte na validação. A referência nacional passou nessa conferência. A variante estadual precisa de uma regra que preserve proporções válidas antes de ser reutilizada.
- **Compatibilização territorial.** Pela chave UF, município, zona e turno, o comparecimento em transferência na base de perfil coincide integralmente com a soma pela origem no arquivo específico. Subtrair os comparecimentos das origens e somá-los aos destinos reduziu a soma das diferenças absolutas frente à apuração de 325.893 para 997 no primeiro turno e de 319.388 para 1.788 no segundo. Restam 123 e 125 combinações de município e zona com diferenças, respectivamente. O saldo nacional de cada turno continua em +597 e +1.566. A compatibilização por grupo ainda precisa ser conferida antes do IPF.
- **Premissa dos limites de comparecimento.** A soma das quedas e dos aumentos por seção reproduziu 662.709 e 3.622.948. Em 55.722 seções o total de aptos variou entre turnos. Igualdade de contagem em uma célula também é insuficiente para demonstrar que ela contém as mesmas pessoas. Por município, zona e os grupos disponíveis no Parquet da etapa 05, os totais de aptos são iguais e as somas são 994.108 e 3.955.316. A classificação com 11 variáveis do registro 07 ficou fora do recálculo desta revisão. Os valores só servem como limites de fluxos individuais sob estabilidade da população de cada célula ou após contabilizar mudanças de composição documentadas.
- **Artefatos.** O relatório da etapa 05 conserva a condição anterior à tolerância nacional registrada pelo usuário. Os dois resumos de qualidade continuam juntos, e a versão 2 é o arquivo com data no nome. Os Parquets por seção da etapa 03 contêm margens de uma variável por vez. Para usar o perfil conjunto como ponto de partida do IPF, é preciso construir a tabela conjunta por seção a partir dos arquivos de origem.

### Resultado nacional (02/12/2026)

Notebook revisado para cumprir a rubrica: testes sintéticos no início (18, com verdade conhecida), lógica em `scripts/compat08.py`, matriz origem-destino e tabela de resíduos como produtos próprios, identidade aptos = comparecimento + abstenção em todas as bases. Tempo: 1,2 minuto.

- **Problema encontrado e corrigido:** com RR e depois com o Brasil, a divisão proporcional deixou seções especiais (voto em trânsito, presos provisórios; sem cadastro próprio) com comparecimento negativo na origem (até −11) — 371 seções-turno no Brasil. Correção: programação inteira nos pares de zonas que tocam essas seções, com o menor desvio da divisão proporcional, mantendo exato o total de cada par de zonas (1.177 pares alterados; ordem lexicográfica: menor violação, depois menor desvio). Resta 1 seção-turno com inconsistência irredutível de 1 eleitor, limitada ao intervalo possível (`ajuste_residual`).
- **Santarém (PA):** as bases atribuem alguns transferidos a zonas diferentes do município (zonas 20, 83, 104); por município, fecham. A conferência por zona virou ATENÇÃO e a por município, ERRO. 61 transferidos que votaram não puderam ser distribuídos por seção.
- **Diferenças de 597 e 1.566:** estão no **exterior** (+606 e +1.646); no Brasil, −9 e −80.
- **Os 39 aptos:** RN −38 (Natal −24) e PB −1; no exterior, as seções não instaladas têm 426 aptos no cadastro e 423 no oficial.
- **Resíduos:** Σ|diferença de comparecimento| por zona caiu de 325.893 para 997 (1º turno) e de 319.388 para 1.788 (2º turno).
- **Impacto sobre o 07:** os limites continuam válidos no universo da origem; a soma das seções na origem reproduz a base de comparecimento em 12.289 de 12.584 combinações de zona e turno.
- Arquivos: `dados.tratados/08_compatibilizacao/*_BR.parquet` (zona_grupos_destino, secoes_origem, matriz_od, residuos) e `relatorios/compatibilizacao/compatibilizacao_BR.md`. Metodologia em `docs/METODOLOGIA.md`.
- **Avaliação do Codex:** 1ª, 7,9 (não aprovada); 2ª, **9,1 (aprovada)**. Críticas e correções em `docs/avaliacoes/08_*` e `docs/METODOLOGIA.md`. Os limites da Parte A do 07 (1.853.910 a 25.931.252) usam só a base de comparecimento e não mudam com a etapa 08.

---

## 09. Perfil de quem compareceu em cada seção (IPF)

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `09_perfil_comparecimento.ipynb` (7 minutos) · **Depende de:** 07 (cadastro seção × grupo), 08 (seção na origem), 05 (zona × grupo)
- **Método:** IPF com capacidade por zona e turno (seção × grupo × compareceu/absteve), margens de seção harmonizadas à zona; inicializações proporcional (I1) e estatística (I3). Critérios definidos antes; detalhes em `docs/METODOLOGIA.md`.
- **Validação com verdade real** (725 zonas de 190 municípios como pseudo-seções): erro por célula de 1,5% (I1) contra 10,9% da taxa da zona; I3 não melhora (−0,5% e +0,2%) → **estimativa principal: I1**.
- **Ajuste:** 100% de convergência (erro < 0,001 eleitor) nas 12.212 zonas-turno; capacidade respeitada em todas as células.
- **Achado:** o comparecimento de 70+ subiu 7,52 p.p. entre os turnos (50,86% → 58,38%); nas outras faixas, de 0,69 a 1,62 p.p.
- **Compatível com o 07:** mínimo implícito de quem votou só no 1º turno = 1.129.602 (≥ mínimos das partições que o IPF reproduz; abaixo do piso de 1.853.910, que a etapa 10 impõe).
- **Arquivos:** `dados.tratados/09_perfil/perfil_<UF>.parquet` (células com `n`, `c1_prop`, `c2_prop`, `c1_est`, `c2_est`), `grupos.parquet`, `diagnostico_ipf.parquet`; relatório `relatorios/perfil_comparecimento/perfil_comparecimento.md`.
- **Avaliação do Codex (09):** 1ª 5,0 e 2ª 5,0, ambas por falha grave de rótulo (margem de seção, parcialmente estimada na etapa 08, chamada de observada). Corrigido em todos os textos; seguida pela regra do fluxo. Detalhes em `docs/avaliacoes/09_*`.

---

## 10. Mudanças de comparecimento entre os turnos

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `10_transicoes_comparecimento.ipynb` · **Depende de:** 09 (I1), 07 (limites)
- **Método:** por célula seção × grupo, tabela 2×2 de Plackett com razão de chances θ constante; cenários fixados antes; restrição obrigatória do 07 (1.853.910 a 25.931.252).
- **Resultado (só 1º turno):** mínimo admissível 1.853.910 (θ = 1.048); alta persistência 6.113.746 (θ = 50); **referência 11.600.325 (θ = 10, decisão do executor — revisar)**; independência 21.338.336; máximo admissível 25.931.252 (θ = 0,187).
- Sensibilidade à inicialização do IPF: até 23.703 no total; θ diferente para 70+ muda muito a divisão por idade.
- **Avaliação do Codex:** 1ª 5,0 (falha grave de rótulo, corrigida); 2ª **9,4 (aprovada)**.
- Arquivos: `dados.tratados/10_transicoes/` e `relatorios/transicoes_comparecimento/`.

---

## 12. Perfil eleitoral e índices de exposição

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `12_exposicao.ipynb` · **Avaliação do Codex:** 1ª **8,4 (aprovada)**
- Índices contextuais (não é como cada grupo votou). Ganhos de Flávio em seções mais escolarizadas (superior 14,5%; base 12,5%) e mais velhas (70+ 11,9%); ganhos de Lula perto da média. A variação da exposição a 70+ entre turnos vem quase toda da composição de quem compareceu.
- Erros encontrados e corrigidos durante a execução: denominador restrito às seções com a categoria; pareamento I1 × I3 por posição.

---

## 13. Agrupamento das seções

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `13_agrupamento.ipynb` · **Avaliação do Codex:** 7,9 → **9,4 (aprovada)**
- Perfil (sem votos): 3 grupos estáveis — médio (60% dos aptos), escolarizado (17%), jovem e menos escolarizado (23%). Mudança (sem perfil): 3 grupos — abstenção subiu e Flávio caiu (4,4%), onde havia mais voto em outros candidatos e os dois cresceram (26,5%), padrão geral (69,1%).
- Contraste robusto: o grupo "abstenção subiu" pesa 9–16% dos aptos no perfil jovem/menos escolarizado e 1–3% nos demais (10 reajustes).

---

## 11. Matriz de transição de votos

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `11_matriz_transicao.ipynb` (40 min)
- **Modelos:** B0 3,508%; LP nacional 3,206%; LP por região 3,040%; **LP por UF (M3, selecionado) 2,956%** fora do ajuste (melhor nas 5 partes); fluxos simulados: B0 4,4%, M3 0,5%.
- **Ganhos de Lula (M3, ajuste principal no piso do 07):** outros candidatos 3,87 mi, brancos/nulos 3,56 mi, abstencionistas 3,39 mi. **Flávio:** outros candidatos 3,51 mi, abstencionistas 0,96 mi. A parcela vinda da abstenção depende fortemente do cenário de comparecimento (Lula 3,4 a 17,6 mi).
- **Avaliação do Codex:** 5,0 e 5,0 (falhas graves ligadas aos fluxos publicados do B0). Corrigido o que vale; B0 projetado na etapa 14; universos: diferença de 384 aptos.

---

## 14. Diagrama de Sankey e relatório final

- **Data:** 02/12/2026 · **Situação:** concluída · **Arquivo:** `14_sankey_relatorio.ipynb` · **Avaliação do Codex:** 5,0 → **8,9 (aprovada)**
- Sankey com B0 projetado, M3 principal e M3 em θ = 10 (mesmas margens); gráfico de limites dos fluxos-chave; resumo gerado a partir das comparações; conclusões robustas × dependentes de hipóteses.

---

## 15. Painel público (v1)

- **Data:** 02/12/2026 · **Arquivo:** `15_painel.ipynb` → `painel/index.html` + `painel/dados/` (resumo e um arquivo por UF; reproduzível, fora do Git)
- **Desenho (recomendado pelo Codex):** Sankey só para Brasil, região e UF (somas das matrizes M3 por UF), com os 5 cenários de comparecimento em linguagem comum e a faixa compatível com os dados em cada fluxo; município, zona e seção mostram só números oficiais. Público geral.
- **Conferências:** Brasil (soma das UFs) = fluxos nacionais da etapa 11; colunas de cada Sankey = totais oficiais do 2º turno; nomes de municípios e locais para todas as seções. JavaScript testado em Node (todos os níveis e cenários) e página conferida por captura de tela.
- A etapa 11 foi rerodada para salvar as matrizes por UF de cada cenário (`matrizes_cenarios` em `transicao.json`).
- **Abrir:** dar dois cliques em `painel/index.html` (funciona direto do disco).
- **v2 (02/12/2026):** Sankey na ordem do 2º turno (Lula, Flávio…) e com a mesma escala nas duas pontas; rótulos sem colisão; "Não votou no 1º turno" / "Não votou no 2º turno"; o filme com entradas e saídas separadas e um bloco de novos eleitores do 2º turno; eixo com as cinco hipóteses; lugar escolhido sempre visível; acesso por teclado; página `metodologia.html`; pronta para GitHub Pages (`painel/README.md`). Plano visual revisado pelo Codex (`docs/avaliacoes/painel_plano_visual_*`). Conferida por captura de tela no modo claro, no escuro e em tela estreita.

