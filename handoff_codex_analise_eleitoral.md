# Handoff para Codex — Reconstrução da dinâmica eleitoral entre turnos

**Data:** 01/12/2026  
**Finalidade:** transferir o contexto da discussão metodológica para o agente que opera no repositório local.  
**Status:** planejamento e revisão metodológica; os resultados numéricos abaixo foram relatados durante a discussão, não auditados neste documento contra os arquivos originais do TSE.

## 1. Instruções ao Codex

Leia este documento e, antes de modificar o projeto, inspecione `agentes.md`, os notebooks existentes, `scripts/lp_movimento.py`, os dados intermediários, os testes e o estado do Git. Identifique divergências entre este handoff e o estado real do repositório. Preserve os resultados já homologados e não sobrescreva checkpoints nem interrompa processos em execução sem necessidade. Não presuma que uma execução relatada como ativa ainda esteja rodando.

A prioridade imediata é construir e homologar o **Notebook 08 com os dados do Acre**, considerando as transferências que envolvam o estado. A execução nacional do Notebook 07 foi autorizada pelo usuário; verificar seu estado real antes de tomar providências adicionais. As melhorias metodológicas propostas aqui devem ser incorporadas de forma rastreável, distinguindo decisões aprovadas de recomendações ainda não implementadas.

## 2. Objetivo científico

Caracterizar a virada eleitoral entre o primeiro e o segundo turno, investigando a origem territorial e sociodemográfica dos ganhos líquidos de votos de Lula e Flávio Bolsonaro, incluindo mobilização de abstencionistas, votos anteriormente brancos/nulos, votos de outros candidatos e eventuais trocas entre finalistas. Há interesse especial na análise do campo, da agricultura familiar e dos assentamentos.

A pergunta não é apenas onde ocorreram os ganhos, mas quais histórias de transição são compatíveis com os dados e quais podem ser estimadas com hipóteses explícitas. O voto individual é secreto: dados agregados não identificam diretamente trajetórias individuais.

Os números eleitorais oficiais, datas e versões das bases devem ser confirmados nos dados locais e nas fontes oficiais antes da divulgação. Os números discutidos anteriormente para os candidatos não são tratados neste documento como resultados independentemente verificados.

### Princípio da fotografia e do filme

Os dois turnos são fotografias observadas. As matrizes de transição são reconstruções possíveis do filme entre elas. B0 é a narrativa de referência mais simples, não uma afirmação de que aquela trajetória seja verdadeira. Preserve B0 e compare os modelos seguintes com ela, explicitando quais restrições adicionais cada modelo respeita.

Separar sempre:

1. Dados observados e identidades contábeis.
2. Limites matemáticos de identificação parcial, condicionados à compatibilidade dos universos.
3. Estimativas, cenários e hipóteses comportamentais.
4. Associações territoriais e interpretações substantivas, sem confundi-las com causalidade ou comportamento individual observado.

## 3. Contribuição do Ernesto: desagregação e movimentos ocultos

O saldo líquido do comparecimento pode esconder entradas e saídas simultâneas. Somar separadamente os aumentos e as reduções de grupos disjuntos permite obter limites inferiores mais informativos.

Exemplo: grupo A passa de 100 para 80 comparecimentos; grupo B passa de 200 para 320. O saldo da zona é +100, mas houve pelo menos 20 saídas e 120 entradas, ou 140 mudanças de comportamento.

Raça/cor pode ser utilizada para refinar a partição, inclusive com a categoria “não informado”, desde que as categorias sejam estáveis e comparáveis. Isso não implica que seja adequada para interpretar comportamento racial: foi relatada incompletude de aproximadamente 79%, associada à idade, que precisa ser confirmada.

### Formulação analítica

Para cada grupo disjunto i, com N_i aptos, C1_i comparecimentos no primeiro turno e C2_i no segundo, supondo população estável:

```text
Saídas mínimas_i  = max(0, C1_i - C2_i)
Saídas máximas_i  = min(C1_i, N_i - C2_i)
Entradas mínimas_i = max(0, C2_i - C1_i)
Entradas máximas_i = min(N_i - C1_i, C2_i)
Saldo_i = C2_i - C1_i = entradas_i - saídas_i
Movimento mínimo_i = abs(C2_i - C1_i)
```

Somar os limites sobre células disjuntas. A desigualdade triangular garante que refinar uma partição estável não reduz o mínimo; o máximo também não aumenta sob refinamento consistente. Trata-se de limites de Fréchet para tabelas de contingência, não de intervalos de confiança. Totais iguais de aptos entre turnos não bastam para provar identidade da população.

### Resultados nacionais relatados na Parte A

| Divisão | Mínimo de saídas | Mínimo de entradas |
|---|---:|---:|
| Brasil sem divisão | 0 | 2.960.239 |
| Município e zona | 381.740 | 3.342.948 |
| Seção | 662.709 | 3.622.948 |
| Município e zona × 4 variáveis originais | 1.325.618 | 4.286.826 |
| 4 originais + raça/cor | 1.746.256 | 4.707.464 |
| Município e zona × 11 colunas | 1.853.910 | 4.815.118 |

**Pendência:** a última linha implica saldo de 2.961.208, diferente em 969 do saldo nacional informado de 2.960.239. As linhas intermediárias também devem ser auditadas. Verificar universos, filtros, transferências, registros sem correspondência, exterior e versões das bases. Não corrigir silenciosamente nem publicar os mínimos como definitivos sem resolver a divergência.

A soma dos mínimos da última linha é 6.669.028 mudanças de comparecimento, condicionada à validade das partições e dos dados. Não significa que se conheçam os indivíduos nem a quantidade exata de mudanças.

### Covariáveis disponíveis (relatadas)

- Comuns às duas bases (8): gênero, faixa etária, escolaridade, estado civil, raça/cor, identidade de gênero, quilombola e intérprete de Libras.
- Adicionais na base por zona (3): idioma indígena, grupo indígena, idioma quilombola.
- Quatro principais com categorias originais: gênero (3), faixa etária (23), escolaridade (9), estado civil (6). Confirmar códigos, categorias e significado no dicionário oficial.
- O modelo inicial agrupa essas quatro variáveis em 224 combinações possíveis. Não descartar categorias ausentes; distinguir ausência estrutural e informação não declarada.
- As três variáveis não comuns podem, em princípio, ser incorporadas como margens de maior granularidade em uma formulação latente mais complexa. Não é prioridade sem evidência de ganho.

## 4. Notebook 07 — Limites de movimentação

### Parte A — Limites por divisão

Calcular os mínimos por seção, município/zona e combinações de perfil. **Acrescentar também os máximos analíticos** com as mesmas divisões, especialmente as 11 covariáveis originais. Isso foi recomendado na discussão e não está confirmado como implementado.

### Parte B — Programação linear

Por município e zona, combinar:

- Cadastro eleitoral por seção e perfil (capacidade N_sg).
- Comparecimento por seção em cada turno, com intervalos que considerem transferências quando necessário.
- Comparecimento por perfil na zona em cada turno.

Uma formulação possível define quatro variáveis não negativas por célula seção × perfil: compareceu aos dois turnos, somente ao primeiro, somente ao segundo, nenhum. A soma das quatro é N_sg. Impor as margens de comparecimento por seção e perfil. Minimizar e maximizar a soma de “somente primeiro turno”. Conferir a formulação efetivamente implementada no código.

Se a programação linear for contínua, seus extremos são limites externos válidos para soluções inteiras sob as mesmas restrições. Para contagens inteiras, usar teto no mínimo e piso no máximo, com tolerância numérica explícita para evitar erros de ponto flutuante. Verificar status do solver, resíduos e viabilidade. A ausência de soluções fracionárias nos testes não comprova integralidade geral.

### Testes relatados

- 300 zonas simuladas: valor verdadeiro dentro dos limites; mínimo combinado não inferior aos mínimos isolados nos cenários testados.
- Acre e Roraima: compatibilidade cadastral relatada; nenhuma folga necessária; nenhuma solução fracionária observada.
- Mínimo apenas por seção: 51.711; mínimo por zona/perfil (4 agrupadas): 60.617.

| Configuração LP — AC e RR | Células ocupadas | Mínimo | Máximo | Amplitude | Tempo |
|---|---:|---:|---:|---:|---:|
| 4 agrupadas | 256.098 | 60.628 | 248.524 | 187.896 | 37 s |
| + raça/cor | 371.571 | 61.922 | 245.845 | 183.923 | 95 s |
| 8 comuns, mantendo agrupamentos | 379.658 | 62.169 | 245.009 | 182.840 | 79 s |

A versão de 8 colunas reduz a amplitude em aproximadamente 2,69%, com aumento de tempo de 113,5% frente às quatro agrupadas. O ganho adicional da LP sobre a partição equivalente por zona foi relatado como apenas 6 a 11 pessoas. O mínimo por zona com 11 colunas foi 66.468, superior ao mínimo LP com 8 agrupadas; com 4 originais foi 63.123; com 4 originais + raça/cor foi 65.776.

**Interpretação:** adicionar variáveis às categorias agrupadas teve baixo ganho nesses dois estados; não demonstra que o efeito seja igual no país nem que categorias originais na LP sejam inúteis. O máximo continua aproximadamente quatro vezes o mínimo. Não utilizar o ponto médio como estimativa sem justificativa.

### Estado operacional relatado e decisão do usuário

O usuário autorizou retomar o Notebook 07 nacional com quatro variáveis agrupadas. Foi relatado que 17 unidades de processamento estavam salvas e faltavam PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO e exterior. São 27 UFs mais exterior, não 28 UFs federativas. A execução foi relatada como retomada com 6 processos por haver aproximadamente 6 GB livres. `highs-ipm` foi mais rápido em teste; a função foi movida para `scripts/lp_movimento.py`.

Verificar se a execução terminou, se os checkpoints correspondem à versão atual e se os limites brutos das unidades antigas permitem aplicar o novo arredondamento sem recálculo. Não assumir a estimativa anterior de duração como garantia.

### Melhorias recomendadas (sem invalidar a execução autorizada)

1. Calcular máximos analíticos nacionais com 11 covariáveis.
2. Comparar com LP por município/zona e agregar depois. Para métodos referentes à mesma população, tomar L_z = max(limites inferiores) e U_z = min(limites superiores). Se L_z > U_z, investigar incompatibilidade; não forçar uma solução. A interseção é um limite válido, mas não necessariamente o intervalo ótimo de um modelo conjunto.
3. Comparar amplitude e tempo. Métrica: R = 1 - amplitude_nova/amplitude_base (quando amplitude_base > 0).
4. Não expandir LP de 8 colunas nacionalmente por padrão. Se necessário, testar categorias originais em amostra heterogênea de zonas, incluindo grandes zonas urbanas, rurais e diferentes regiões.
5. Usar matrizes esparsas e somente células ocupadas; eliminar células fixas; registrar memória, resíduos, tempo e status do solver. Investigar estrutura de fluxo em redes se aplicável, sem pressupor equivalência.
6. Registrar folgas, zonas inviáveis e transferências separadamente; limites com folga exigem interpretação explícita.

## 5. Notebook 08 — Compatibilização das bases (prioridade imediata)

**Decisão:** começar pelo Acre. Não nacionalizar automaticamente antes de homologar o piloto. O objetivo é criar dados reconciliados e reutilizáveis, e não estimar comportamento eleitoral nesta etapa.

### 5.1. Preservar origem e destino

As bases, conforme relatado, contabilizam os eleitores transferidos de formas diferentes: origem cadastral versus destino eleitoral. Confirmar isso nos metadados e nos dados efetivos. Preservar três produtos:

- Base por origem cadastral, útil para acompanhar populações estáveis.
- Base por destino eleitoral, útil para cruzamento com resultados oficiais das urnas.
- Matriz origem-destino das transferências, por turno e perfil, com os níveis territoriais efetivamente disponíveis.

Exemplo ilustrativo: zona A com 1.000 aptos e zona B com 800; 50 aptos transferidos de A para B, sendo 30 mulheres e 20 homens. Se a transferência se aplicar à população apta, os totais de destino passam a 950 e 850. Mas nem todos os transferidos necessariamente comparecem. A matriz de aptos e a matriz de comparecimento devem ser distinguidas. Nunca subtrair transferidos de uma tabela que já os exclui, nem somá-los a outra que já os inclui.

Quando a definição das fontes permitir o ajuste, para cada turno e perfil:

```text
Quantidade_destino(z) = Quantidade_origem(z)
                       - fluxos_de_z_para_outras_zonas
                       + fluxos_de_outras_zonas_para_z
```

Aplicar a identidade separadamente a aptos, comparecimentos e abstenções quando houver dados suficientes. Não presumir que a base de transferidos contenha o perfil completo ou a seção de destino: inspecionar os campos. Caso algum cruzamento não seja observado, explicitar as margens disponíveis e manter a incerteza, em vez de inventar uma distribuição exata.

### 5.2. Procedimento proposto para o Acre

1. Inventariar arquivos de entrada, versões, origem, dicionários, colunas, granularidades, filtros e regras do TSE. Verificar as chaves e códigos de município, UF, zona, seção, turno e perfil.
2. Auditar unicidade, registros sem correspondência, valores nulos, categorias não informadas, agregações de seções e mudanças de unidade entre turnos.
3. Construir os totais de referência de aptos, comparecimento e abstenção por origem e destino, separadamente por turno.
4. Ler a matriz nacional de transferências antes de filtrar o Acre. Incluir fluxos de entrada e saída interestaduais e, quando aplicável, do exterior. Não utilizar apenas transferências internas ao estado.
5. Aplicar a reconciliação na granularidade máxima realmente suportada pelas fontes. Conferir códigos e estabilidade das quatro variáveis principais e das demais disponíveis.
6. Comparar os totais harmonizados com as bases oficiais por zona e turno. Produzir uma tabela de resíduos, incluindo motivo conhecido, hipótese e status de resolução.
7. Verificar o cadastro por seção × perfil em relação à população de destino. A reconciliação exata por zona não garante que a composição por seção esteja conhecida exatamente.
8. Reavaliar os limites do Notebook 07 para o mesmo universo harmonizado. Não aplicar automaticamente limites por origem a uma matriz por destino sem demonstrar a correspondência.
9. Investigar a diferença relatada de 39 aptos: 158.745.463 na base de perfil/comparecimento versus 158.745.502 no total oficial. Se não for solucionável no piloto do Acre, registrar a pendência nacional e seus impactos. Investigar também os 969 comparecimentos mencionados anteriormente.
10. Persistir produtos intermediários, relatório de qualidade, dicionário e testes automatizados, segundo as convenções do repositório.

### 5.3. Critérios de homologação

- [ ] Identificação inequívoca das chaves e da unidade de observação de cada base.
- [ ] Totais nacionais preservados quando o universo inclui todos os fluxos; no Acre, entradas e saídas externas contabilizadas.
- [ ] Identidade aptos = comparecimento + abstenção quando as definições e o universo forem equivalentes.
- [ ] Não negatividade e coerência das contagens por categoria e turno.
- [ ] Correspondência entre origem e destino auditável, sem dupla contagem de transferidos.
- [ ] Resíduos de reconciliação discriminados por zona/turno, com divergências explicadas ou claramente sinalizadas.
- [ ] Margens sociodemográficas preservadas no nível em que são observadas.
- [ ] Limites do Notebook 07 compatíveis com o universo utilizado nas próximas etapas.
- [ ] Testes sintéticos cobrindo transferências internas, externas, abstenção de transferidos, categorias ausentes e registros inconsistentes.
- [ ] Execução reprodutível; saídas versionadas; atualização do `agentes.md` com evidências e decisões.

Não declarar homologação apenas porque os totais agregados fecham: validar também as definições das populações e a granularidade necessária aos modelos. Se houver discrepância residual, indicar se ela impede a etapa seguinte ou se é possível tratá-la por intervalos explícitos.

## 6. Notebook 09 — Perfil de quem compareceu por seção

Estimar comparecimento por seção × perfil × turno usando IPF (Iterative Proportional Fitting) ou outro ajuste restrito equivalente. As margens vêm das bases harmonizadas, mas as células não são observadas diretamente.

### Requisitos

- Estimar comparecimento e abstenção conjuntamente ou utilizar ajuste com limites de capacidade: 0 <= comparecimento_sg <= aptos_sg.
- Respeitar os zeros estruturais; não introduzir eleitores em células impossíveis. Distinguir zeros estruturais de zeros apenas na inicialização.
- Reproduzir as margens observadas de seção e perfil, considerando o tratamento de transferências. Definir tolerância numérica e testar viabilidade.
- Comparar inicializações: proporcional ao cadastro; taxas por perfil na zona; modelo estatístico de comparecimento; eventualmente informações de territórios semelhantes, com validação.
- Registrar convergência, resíduos, sensibilidade às inicializações e erros em dados simulados.

O IPF por turno não identifica quem compareceu em ambos. Não exigir uma movimentação implícita do IPF sem especificar um acoplamento longitudinal; é a etapa 10 que deve introduzir esse acoplamento. Verificar se as margens estimadas admitem uma trajetória compatível com os limites globais do Notebook 07; quando a estimativa não respeitar as restrições conjuntas, investigar a formulação e o universo, não tratar a discrepância automaticamente como simples erro do IPF.

## 7. Notebook 10 — Transições de comparecimento

Estimar, por perfil e território, quatro estados longitudinais: ambos os turnos; apenas primeiro; apenas segundo; nenhum. Conhecer as margens de comparecimento em cada turno não identifica as trajetórias individuais.

Exemplo: 100 mulheres aptas, 80 comparecimentos no primeiro turno e 85 no segundo. As saídas podem variar de 0 a 15; as entradas são saídas + 5. O total de mudanças pode variar de 5 a 35.

Trabalhar com cenários explícitos, respeitando os limites matemáticos e margens compatíveis:

| Cenário | Hipótese |
|---|---|
| Mínimo | Maior permanência compatível com dados |
| Alta persistência | Comparecimento nos turnos fortemente associado |
| Persistência intermediária | Renovação maior, parametrizada explicitamente |
| Independência condicional | Comparecimento independente entre turnos dado o perfil; referência, não hipótese comprovada |
| Máximo | Maior renovação matematicamente admissível |

Usar evidências externas, se disponíveis, para calibrar a persistência. Não assumir que o ponto médio do intervalo ou qualquer cenário seja o valor verdadeiro. Preservar múltiplas estimativas plausíveis e a distinção entre intervalo de identificação e incerteza estatística. Incorporar as restrições do Notebook 07 e os limites analíticos refinados quando forem comparáveis.

## 8. Notebook 11 — Matriz de transição eleitoral

É o núcleo do estudo. Construir uma matriz com linhas correspondendo aos estados do primeiro turno (cada candidato ou agrupamento justificado, branco, nulo, abstenção) e colunas aos estados do segundo turno (finalistas, branco, nulo, abstenção). Se possível, preservar candidatos não finalistas separadamente. As somas de linhas e colunas reproduzem os resultados oficiais harmonizados.

Para um candidato c:

```text
Ganho líquido_c = entradas de outros estados - saídas para outros estados
```

Distinguir retenção da base original, mobilização de abstencionistas, transferência de votos de outras candidaturas, conversão de brancos/nulos e troca direta entre finalistas. Não inferir que todo ganho líquido corresponda a novos eleitores.

### Métodos propostos

Regressão ecológica com restrições, `lphom`, modelos probabilísticos de transição (inclusive hierárquicos, se justificado) e programação linear para limites dos fluxos relevantes. Avaliar a literatura de inferência ecológica (Gary King), matrizes de transferência de votos e integração de pesquisas amostrais. Verificar referências e documentação dos pacotes antes de citar ou implementar.

### Restrições versus estimativas

| Informação | Tratamento |
|---|---|
| Votos e comparecimentos oficiais harmonizados | Margens obrigatórias |
| Aptos e capacidades efetivamente conhecidos | Restrições obrigatórias |
| Limites matemáticos válidos do Notebook 07 | Restrições obrigatórias, no mesmo universo |
| Perfil estimado no Notebook 09 | Covariável estimada; propagar incerteza |
| Cenários do Notebook 10 | Hipótese, cenário ou informação probabilística; não verdade observada |

Evitar usar os resultados estimados de uma etapa como restrições exatas da seguinte. Pode ser útil considerar uma formulação conjunta ou múltiplas imputações/cenários para evitar falsa precisão.

### Validação contra B0

O erro de 3,508% em municípios fora do ajuste, com as mesmas cinco partes, foi relatado como referência de B0. Confirmar a definição da métrica, os conjuntos de treino/teste e o protocolo original no repositório. Preservar o mesmo procedimento para comparação justa; evitar vazamento de informação das margens do conjunto de teste para a previsão avaliada.

Avaliar também erro de reconstrução dos fluxos em simulações com verdade conhecida, respeito às restrições, estabilidade sob mudanças de covariáveis, sensibilidade a hipóteses de persistência e validação externa com pesquisas quando disponíveis. Uma boa previsão de totais agregados não demonstra que os fluxos individuais tenham sido corretamente estimados.

## 9. Notebook 12 — Perfil eleitoral e índices de exposição

Recuperar a proposta original de caracterização sociodemográfica dos votos por turno. Os indicadores abaixo medem associações contextuais, não votos individuais observados por grupo.

Para seção i, candidato c, turno t, votos V_cit, total de votos V_ct, quantidade F_i de mulheres e N_i aptos:

```text
Exposição dos votos ao perfil feminino = soma_i[(V_cit / V_ct) * (F_i / N_i)]
Exposição do perfil feminino à votação = soma_i[(F_i / F_total) * (V_cit / N_i)]
```

Esses indicadores são assimétricos. O primeiro mede a composição média das seções ponderada pelos votos do candidato; o segundo, a taxa de votos por apto ponderada pela distribuição territorial das mulheres. Não são estimativas diretas da proporção de mulheres que votou no candidato. Escolher denominadores coerentes e explicitar quando se utiliza aptos, comparecimento ou votos válidos.

Calcular separadamente exposição da base eleitoral, dos ganhos e das perdas. Para ganhos, usar pesos max(V_ci2 - V_ci1, 0); para perdas, max(V_ci1 - V_ci2, 0). Normalizar pela soma dos pesos correspondentes; caso seja zero, retornar indicador indefinido, não zero. Replicar para idade, escolaridade, território e outras dimensões pertinentes. Utilizar raça/cor para interpretação substantiva somente se houver justificativa e tratamento da incompletude.

Manter duas versões dos indicadores: perfil cadastral dos aptos e perfil estimado de quem compareceu. Se usar perfil de comparecimento, propagar a incerteza do Notebook 09. Para exposição E_t = soma_i w_it p_it, decompor a variação entre turnos em efeito da mudança dos pesos eleitorais e da composição das seções, por exemplo pela decomposição simétrica exata:

```text
E_2 - E_1 = soma_i [(w_i2 - w_i1) * (p_i1 + p_i2)/2]
          + soma_i [(p_i2 - p_i1) * (w_i1 + w_i2)/2]
```

Esta é uma decomposição descritiva, não causal. Para estimar votação por grupo, utilizar inferência ecológica, reportar incerteza e comparar com pesquisas disponíveis. Evitar falácia ecológica.

## 10. Notebook 13 — Agrupamento das seções

Dois agrupamentos independentes: (a) perfil sociodemográfico sem usar votação; (b) padrão de mudança eleitoral entre turnos. Avaliar métodos simples como referência e modelos de mistura gaussiana, com transformação composicional (por exemplo ILR) quando apropriada, tratamento explícito de zeros e padronização de variáveis. Não aplicar transformação composicional a variáveis que não constituam uma composição válida.

Avaliar estabilidade, sensibilidade a inicialização e escolha de número de grupos, ponderação por tamanho da seção e eventual complemento espacial. Interpretar apenas padrões estáveis e explicitar que agrupamento não implica causalidade.

## 11. Notebook 14 — Sankey e relatório

Apresentar B0 e o modelo selecionado lado a lado, com margens observadas idênticas e fluxos intermediários explicitamente classificados como estimados. Incluir limites de identificação, cenários e incerteza probabilística quando disponível. Evitar construir um único diagrama que combine extremos de diferentes fluxos incompatíveis entre si.

Relatório final: resultados observados, identidades contábeis, associações territoriais, limites matemáticos, estimativas e análise de sensibilidade. Destacar as conclusões robustas e as que dependem fortemente de hipóteses. Avaliar integração com o método espacial do colega somente após conhecer sua formulação, unidade de análise e dados.

## 12. Governança, decisões e entregas esperadas

| Item | Status / encaminhamento |
|---|---|
| Preservar B0 | Decisão metodológica do usuário |
| Retomar Notebook 07 com 4 agrupadas | Autorizado; verificar estado real |
| Expandir LP nacional com 8 covariáveis | Não priorizar, dados os testes disponíveis |
| Máximos analíticos com 11 covariáveis e interseção por zona | Recomendação pendente de verificação/implementação |
| Notebook 08 no Acre | Prioridade solicitada pelo usuário |
| Notebooks 09–14 | Roteiro proposto, sujeito à homologação das etapas anteriores |
| Propagação de incerteza | Requisito metodológico recomendado |
| Escolaridade e estado civil | Verificar estabilidade e regras de atualização cadastral |
| Pesquisas eleitorais e método espacial | Pendências de validação externa |

### Primeira entrega solicitada ao Codex

Inspecionar o repositório e executar o piloto do Notebook 08 no Acre, dentro das permissões disponíveis, documentando: (1) diagnóstico das fontes; (2) reconciliação origem/destino; (3) tabela de divergências antes/depois; (4) testes e resultados; (5) artefatos persistidos; (6) pendências e impacto sobre o Notebook 07; (7) atualização do `agentes.md`. Informar o que foi efetivamente executado e validado, sem prometer resultados futuros ou declarar homologação sem evidências. Não avançar automaticamente à estimação nacional ou ao Notebook 09 se os critérios essenciais de compatibilização não forem atendidos.

## 13. Referências conceituais para verificação bibliográfica

- Bell (1954), *A Probability Model for the Measurement of Ecological Segregation*.
- Massey e Denton (1988), *The Dimensions of Residential Segregation*.
- Gary King (1997), *A Solution to the Ecological Inference Problem: Reconstructing Individual Behavior from Aggregate Data*.
- Limites de Fréchet–Hoeffding, identificação parcial, programação linear, tabelas de contingência e problemas de transporte.
- IPF, inferência ecológica, modelos de transição eleitoral, análise composicional e documentação de SciPy/HiGHS e `lphom`.

As referências acima são pontos de partida conceituais discutidos na conversa. Confirmar dados bibliográficos e adequação ao método implementado antes de utilizá-las em publicação.
