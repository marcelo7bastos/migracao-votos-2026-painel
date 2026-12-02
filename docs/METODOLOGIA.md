# Metodologia — etapas 08 a 14

**Projeto:** dinâmica eleitoral entre o 1º turno (04/10/2026) e o 2º turno (25/10/2026) da eleição presidencial.
**Documento vivo.** Cada etapa registra: pergunta, dados, método, hipóteses, conferências, resultados, limites, decisões e a avaliação do revisor (Codex, pela `docs/RUBRICA_AVALIACAO.md`). Todo número citado aqui sai de um notebook com as saídas salvas; o caminho está indicado.

**Convenções**
- **Origem** = critério do cadastro (seção/zona onde o eleitor está inscrito). **Destino** = onde votou (resultado oficial por seção).
- Quatro covariáveis (decisão do usuário, etapa 03): gênero, idade (7 faixas), escolaridade (4 níveis concluídos), estado civil (4 grupos); 359 combinações observadas, incluindo "(sem informação)".
- Classificação epistêmica usada em todo o documento: **[O]** dado observado ou identidade contábil; **[L]** limite matemático garantido; **[E]** estimativa sob hipótese explícita; **[I]** interpretação/associação.
- Decisões tomadas pelo executor (Claude) sem consulta prévia, por autorização do usuário em 01/12/2026, estão marcadas **[decisão do executor — revisar]**.

---

## 08 · Compatibilizar as bases por zona

**Notebook:** `08_compatibilizacao.ipynb` (UFS = 27 UFs + ZZ) · **Código:** `scripts/compat08.py` · **Testes:** `scripts/testes_08_sinteticos.py` (18 testes) · **Relatório:** `relatorios/compatibilizacao/compatibilizacao_BR.md`

### Pergunta
Como converter as bases entre os critérios de origem e destino sem dupla contagem dos transferidos temporários?

### Dados
Cadastro por seção (perfil, origem), comparecimento por zona e grupo (origem), comparecimento dos transferidos (par de zonas × tipo × grupo, origem e destino), transferências por seção (par de seções × tipo) e resultado oficial por seção (destino). Todas lidas do `dados.raw` com hash conferido contra o manifesto.

### Método
1. **[O] Zona × grupo no destino**, conta exata, separadamente para aptos, comparecimento e abstenção:
   `destino(z) = origem(z) − fluxos de z para outras zonas + fluxos de outras zonas para z`.
2. **[E dentro de L] Seção no critério da origem:** `comp_origem = oficial − transferidos que votaram nela + transferidos dela que votaram fora`. O número de transferidos que votaram é exato por (turno, tipo, par de zonas) e é distribuído entre os pares de seções proporcionalmente ao número de transferidos, com arredondamento pelos maiores restos. Cada seção tem um **limite externo** `[max(0, oficial − entraram), oficial + saíram]`, independente da distribuição (os extremos podem não ser alcançáveis com os totais por par de zonas fixos).
3. **Ajuste inteiro [decisão do executor — revisar].** A divisão proporcional não respeita `0 ≤ comp_origem ≤ cadastro`. Nas seções especiais (voto em trânsito, presos provisórios), o cadastro é zero e todo o comparecimento é de transferidos; nelas a proporcionalidade gerou valores negativos (até −11). Correção: nos pares de zonas que tocam seções violadas, programação inteira (HiGHS) em **ordem lexicográfica** (conselho do revisor): 1º) menor violação total de `0 ≤ comp_origem ≤ cadastro`; 2º) com essa violação fixada, menor `Σ|x − proporcional|`; o total alocável de cada par de zonas é mantido. Seções citadas só nas transferências (sem cadastro nem resultado oficial, todas em Santarém) não recebem restrição. A violação que resta é inconsistência irredutível entre as bases; nessa seção o valor é limitado ao intervalo e o ajuste fica em `ajuste_residual`. Status do solver: ótimo nas duas fases, nos 4 componentes.
4. **Excedente de Santarém [decisão do executor — revisar].** Quando a base por zona informa mais votantes num par de zonas do que transferidos existentes na base por seção, distribui-se no máximo o número de transferidos; o excedente é contado como "não distribuído".
5. **Resíduos por zona e turno** antes e depois da conversão, com motivo atribuído por regra verificável (seções não instaladas = diferença de aptos igual ao cadastro das seções sem resultado oficial).
6. **[O] Decomposição das divergências na origem.** Para cada zona e turno: `soma das seções na origem − base de comparecimento = (não distribuídos na entrada − na saída) + (votantes em seções inexistentes, entrada − saída) + ajuste residual − resíduo da conversão para o destino`. Identidade conferida nas 12.584 combinações zona-turno.
7. **Total por par de zonas** publicado em `pares_zonas_BR.parquet`: votantes na fonte, alocáveis (fonte limitada aos transferidos da base por seção), alocados e não distribuídos.

### Conferências (todas no notebook)
- Testes sintéticos com verdade conhecida: transferência interna, entre zonas, para fora e de fora da UF, transferido que se absteve, categoria sem informação, maiores restos, seção especial sem cadastro, registro inconsistente, recorte com duas UFs e recorte fechado. **18/18 OK.**
- Transferidos que saíram por zona e grupo: base dos transferidos = base de comparecimento em 331.488 combinações (0 diferenças).
- Identidade aptos = comparecimento + abstenção na origem (3.452.126 linhas), na matriz origem-destino (888.459) e no destino (1.981.579): 0 diferenças. Nenhuma contagem negativa no destino.
- Transferidos por município = por seção, na origem e no destino: 0 diferenças. Por zona: 6 diferenças, todas em Santarém (ver abaixo).
- Seção na origem: 998.496 seções-turno; todas entre 0 e o cadastro e dentro do intervalo possível depois do ajuste.

### Resultados (Brasil e exterior)
| Turno | Comparecimento oficial (destino) | Transferidos que votaram | Comparecimento na origem | Cadastro |
|---|---:|---:|---:|---:|
| 1 | 125.275.835 | 560.236 (entraram) / 560.286 (saíram) | 125.275.885 | 158.745.463 |
| 2 | 128.236.074 | 549.184 / 549.226 | 128.236.117 | 158.745.463 |

- **[O] Resíduos:** antes da conversão, 6.184 de 6.292 zonas diferiam do oficial no 1º turno (Σ|dif. comparecimento| = 325.893); depois, 123 zonas (Σ = 997). No 2º turno, de 319.388 para 1.788.
- **[O] Onde estão as diferenças nacionais de 597 e 1.566 (comparecimento):** saldo de **+606 e +1.646 no exterior**; no Brasil, −9 e −80. As maiores zonas são do exterior (até 155 eleitores numa zona) e uma de São Paulo (92) e uma de Goiás (−54) no 1º turno.
- **[O] Onde estão os 39 aptos (cadastro 158.745.463 × oficial 158.745.502):** RN −38 (Natal −24 em 5 zonas) e PB −1. No exterior, as 41 seções não instaladas somam 426 aptos no cadastro e 423 no oficial; a diferença de 3 é compensada em outras zonas do exterior.
- **[O] Santarém (PA, 5355):** as bases atribuem alguns transferidos a zonas diferentes do mesmo município (zonas 20, 83 e 104; ±36 no máximo); o total do município fecha.
- **Ajuste inteiro:** 371 seções-turno violadas antes; 1.177 pares alterados (de 113.261 reotimizados); 1 seção-turno com inconsistência de 1 eleitor — mínima **dentro dos pares reotimizados** (fase 1 do solver, status ótimo; fase 2, status ótimo, nos 4 componentes) (PI, município 12190, zona 2, seção 570, 2º turno), limitada ao intervalo.
- **Transferidos que votaram e não puderam ser distribuídos:** 61, em 51 pares de zonas (Santarém e pares de zonas sem par de seções), de 1.109.596.
- **Seções citadas só nas transferências:** em Santarém, 18 como destino (115 votantes alocados) e 33 como origem (23).
- **[O] As 295 divergências zona-turno na origem (2.772 eleitores em módulo):** exterior 125 combinações (2.286, todas do resíduo da conversão); resíduo da conversão no Brasil 116 (379); transferidos não distribuídos 47 (60); Santarém 6 (46); ajuste residual 1 (1).

### Impacto sobre o notebook 07
Os limites do 07 usam cadastro por seção e comparecimento por zona e grupo, ambos na origem — o mesmo universo de `secoes_origem` e do IPF da etapa 09. A soma das seções na origem reproduz a base de comparecimento em 12.289 de 12.584 combinações de zona e turno. **Quais limites do 07 poderiam mudar:** os limites por zona × grupo — inclusive o intervalo garantido de 1.853.910 a 25.931.252 (Parte A, 11 colunas) — são calculados **só com a base de comparecimento por zona e grupo**, que a etapa 08 não altera; portanto **não mudam**. Só os cálculos que usam o comparecimento por seção (mínimo por seção com intervalo dos transferidos, 515.855, e a programação linear seção + zona, 854.204) dependem das seções. Para esses, a soma das divergências em módulo (2.772) é um teto **para o total da zona**; como diferenças de sinais opostos entre seções podem se compensar, não é uma demonstração na granularidade seção × grupo — fica registrado como ordem de grandeza (0,3% do mínimo de 854.204). **Os limites usados como restrição nas etapas seguintes são os da Parte A, que não mudam.** Comparações com votos (destino) exigem a matriz origem-destino.

**Margens que a etapa 09 usará:** por zona e grupo, a base de comparecimento (observada); por seção, `comp_origem` harmonizado à soma da zona (diferença distribuída proporcionalmente dentro de `0 ≤ C ≤ cadastro`). O exterior é estrato separado.

### Limites
- A distribuição por seção dos transferidos que votaram é estimada; o intervalo de cada seção não é.
- O perfil é o cadastro de julho; transferidos temporários têm perfil conhecido só por par de zonas.
- As diferenças residuais (exterior, RN, PB, Santarém) não foram explicadas por documentação do TSE; o usuário as classificou como irrisórias (registro 05).

### Rastreabilidade
Cada conferência do relatório indica a seção do notebook (§0 testes, §2 bases, §3 seções, §4 divergências). Versões: Python 3.12.4, DuckDB 2.0.1, NumPy 2.5.5, SciPy 1.18.1; hash do `compat08.py` no relatório.

### Avaliação do revisor
- **1ª avaliação (02/12/2026): 7,9 — não aprovada.** Críticas: identificar as 295 divergências e a margem do IPF; publicar fonte/alocável/não distribuído por par de zonas e chamar o intervalo de limite externo; ligar conferências às células e registrar versões. Conselho: ajuste lexicográfico (folga antes do desvio); exterior como estrato separado; Santarém como sensibilidade municipal. **Todas aplicadas**, exceto a sensibilidade municipal de Santarém, registrada como pendência (6 zonas-turno, 46 eleitores).
- **2ª avaliação (02/12/2026): 9,1 — aprovada.** Correções finais pedidas e aplicadas: explicitar que o teto de 2.772 não é demonstrado na granularidade seção × grupo (e que os limites da Parte A não dependem das seções); qualificar a folga como mínima nos pares reotimizados, com status das duas fases; conciliar a contagem de pares alterados (1.177). O dossiê da 2ª avaliação atribuiu por engano os saldos nacionais (+597/+1.566) ao exterior; os do exterior são +606/+1.646.

---

## 09 · Perfil de quem compareceu em cada seção

**Notebook:** `09_perfil_comparecimento.ipynb` · **Código:** `scripts/ipf09.py`, `scripts/perfil09.py` · **Testes:** `scripts/testes_09_sinteticos.py` (12) · **Relatório:** `relatorios/perfil_comparecimento/perfil_comparecimento.md`

### Pergunta
Quantos eleitores de cada grupo (gênero × idade × escolaridade × estado civil; 359 combinações) compareceram em cada seção, em cada turno?

### Dados
- **[O]** Cadastro por seção × grupo (`dados.tratados/07_minimos/cadastro_*.parquet`, 37.413.013 células, 158.745.463 aptos) e comparecimento por zona × grupo (base de comparecimento). Universo da origem.
- **[E dentro de L] Margem de seção — não observada.** Comparecimento oficial da seção (destino, observado) − transferidos que votaram nela + transferidos dela que votaram fora; os dois últimos termos são estimados na etapa 08 (1º turno: 504.182 e 560.286 de 125,3 milhões; 337.836 das 498.859 seções têm algum termo estimado), dentro de um limite externo exato (largura total de 1,13 milhão), e depois harmonizados à soma observada da zona. *(Correção após a 1ª avaliação: a versão anterior rotulava esta margem como observada.)*

### Método
1. **IPF com capacidade [E].** Em cada zona e turno, tabela seção × grupo × {compareceu, absteve} ajustada às margens [seção, grupo] = cadastro, [seção, situação] e [grupo, situação]. A solução é `comparecimento/abstenção = exp(α_seção + β_grupo) × semente`, com `0 ≤ c ≤ N` e zeros estruturais preservados. Critério de parada: erro máximo de margem < 0,001 eleitor (até 5.000 iterações).
2. **Harmonização das margens de seção.** O comparecimento por seção na origem (parcialmente estimado na etapa 08) é ajustado à soma observada da zona, distribuindo a diferença proporcionalmente dentro de `0 ≤ C ≤ N`: 148 zonas e 987 eleitores no 1º turno; 147 zonas e 1.785 eleitores no 2º (a maior parte no exterior: 640 e 1.646).
3. **Duas inicializações.** I1 proporcional (máxima entropia; única para sementes de forma produto — teste sintético). I3 estatística: `logit r_g = a_g + b_g·logit R_local`, estimada entre zonas (WLS por grupo; b médio ponderado 1,10 no 1º turno e 1,02 no 2º) e aplicada às seções com a taxa derivada da margem harmonizada (não observada).
4. **Validação com verdade real (pseudo-seções).** Em 190 municípios com 2+ zonas (725 zonas), zona = "seção" e município = "zona"; o comparecimento por zona × grupo observado é a verdade. A relação da I3 é estimada com totais por município de todos os municípios do país (sem o exterior); os totais por zona × grupo nunca entram no ajuste; o teste mede a reconstrução condicionada às margens municipais (a generalização para municípios fora do ajuste não é testada). Medida: erro por célula = Σ|estimado − verdade| / Σ verdade sobre as células zona × grupo com aptos > 0.
4b. **Simulação sobre cadastros reais (dentro da zona; conselho do revisor).** 300 zonas sorteadas (semente 2026), cadastro real; verdade `logit p = α_s + β_g + γ·u_s·v_g` (α da taxa real da seção, β da taxa real do grupo na zona, v = faixa etária padronizada, u ~ N(0,1)), γ ∈ {0; 0,25; 0,5; 1}.
4c. **Limites de identificação por seção × faixa etária**, condicionados às margens adotadas: `max(0, C_s − (N_s − N_sa)) ≤ c_sa ≤ min(N_sa, C_s, C_za)`.
5. **Critérios definidos antes dos resultados:** I3 só seria a principal se reduzisse o erro por célula em ≥ 5% nos dois turnos; aceite com convergência ≥ 99,9% das zonas-turno do Brasil; capacidade como ERRO.

### Resultados
- **Validação [O vs E]:** erro por célula zona × grupo — I1 1,528% (1º turno) e 1,432% (2º); I3 1,535% e 1,429%; regra ingênua "taxa da zona" 10,9% e 9,5%; "taxa do grupo no município" 1,8% e 1,7%. Redução da I3: −0,5% e +0,2% → **estimativa principal: I1**.
- **Ajuste:** convergência em 100% das 12.212 zonas-turno do Brasil e nas 372 do exterior; no máximo 23 iterações (I1); capacidade respeitada nas 74.826.026 células-turno; aptos por zona × grupo do cadastro = base de comparecimento em todas as UFs.
- **Perfil [O nas margens]:** o comparecimento de quem tem 70 anos ou mais subiu de 50,86% para 58,38% (+7,52 p.p.); nas outras faixas, +0,69 a +1,62 p.p.
- **Sensibilidade à inicialização:** I1 × I3 diferem 0,66% (1º turno) e 0,45% (2º) do comparecimento por célula; 0,34% e 0,24% por seção × faixa etária; 5,2% na variação entre turnos por seção × faixa etária.
- **Simulação dentro da zona:** erro por célula do IPF de 0,00% (γ = 0), 2,37% (0,25), 4,77% (0,5) e 9,27% (1,0); taxa da seção: 12,6% a 16,4%. O erro cresce com a interação não modelada.
- **Limites de identificação [L]:** largos — a soma das larguras por seção × faixa vai de 77% (45–59, 2º turno) a 190% (70+, 1º turno) do estimado. As margens restringem pouco o valor por seção × faixa: ele depende do modelo, e deve ser lido somado.
- **Compatibilidade com o 07 [L]:** mínimo implícito de quem votou só no 1º turno (Σ max(0, c1 − c2) nas células) = 1.129.602 — acima dos mínimos das partições que o IPF reproduz (seção 515.855; zona × 4 grupos 841.418; programação linear 854.204) e abaixo do piso da Parte A (1.853.910), que usa 11 colunas que o IPF não tem. A etapa 10 impõe esse piso.

### Limites
- O valor por célula é estimado sob a hipótese de ausência de interação de 3ª ordem (além da semente). Somado por zona × grupo, reproduz o observado; somado por seção, reproduz a margem harmonizada (que contém a parte estimada na etapa 08).
- Cerca de 1,5 eleitor por célula na seção mediana: ler as estimativas somadas.
- O IPF por turno não identifica quem compareceu nos dois turnos (etapa 10).
- A validação por pseudo-seções avalia o método um nível acima (zonas dentro de municípios); dentro da zona, a heterogeneidade entre seções pode ser diferente.

### Avaliação do revisor
- **1ª avaliação: 5,0 (falha grave)** — margem de seção rotulada como observada. Corrigido; acrescentados limites de identificação, simulação sobre cadastros reais, resíduos por zona e documentação da métrica.
- **2ª avaliação: 5,0 (falha grave remanescente)** — duas frases do notebook ainda chamavam de "observada/real" a taxa da seção usada na I3 e na simulação. Esgotadas as duas avaliações, corrigi as duas frases (sem mudança de números), registrei que os limites usam margens recuperadas das células (resíduo < 0,001 eleitor) e que a validação da I3 é condicionada às margens municipais. Etapa seguida com essas correções, conforme a regra do fluxo.

---

## 10 · Mudanças de comparecimento entre os turnos

**Notebook:** `10_transicoes_comparecimento.ipynb` · **Código:** `scripts/transicoes10.py` · **Testes:** `scripts/testes_10_sinteticos.py` (22) · **Relatório:** `relatorios/transicoes_comparecimento/transicoes_comparecimento.md`

### Pergunta
Quantas pessoas votaram nos dois turnos (A), só no 1º (O1), só no 2º (O2) ou em nenhum (X)?

### Dados
Células seção × grupo da etapa 09 (estimativa principal I1): N [O]; c1 e c2 [E]. Somados por zona × grupo, c1 e c2 reproduzem o observado; somados por seção, a margem harmonizada (parcialmente estimada na etapa 08).

### Método
- **[L] Identidades e limites por célula:** `A + O1 = c1`, `A + O2 = c2`, soma = N; `max(0, c1 + c2 − N) ≤ A ≤ min(c1, c2)`.
- **[E] Cenários por razão de chances θ** constante entre comparecer no 1º e no 2º turno (tabela 2×2 de Plackett; A é a raiz estável da quadrática, sempre dentro de Fréchet). θ = 1: independência condicional; θ → ∞: menor movimento; θ → 0: maior.
- **[L] Restrição obrigatória:** total nacional de O1 entre 1.853.910 e 25.931.252 (etapa 07, Parte A, mesmo universo da origem). Mínimo e máximo admissíveis: θ resolvido por bisseção em log θ para atingir o piso e o teto.
- **Cenários fixados antes dos resultados:** mínimo admissível; alta persistência θ = 50; intermediária θ = 10; independência θ = 1; máximo admissível. **Referência para a etapa 11: θ = 10 [decisão do executor — revisar].** Não há evidência externa local para calibrar θ; o valor é uma hipótese, e a etapa 11 mostra a sensibilidade a todos os cenários admissíveis.
- **Sensibilidade à inicialização do IPF** (I1 × I3 para o mesmo θ), separada do intervalo de identificação; não é intervalo de confiança. Quantificada no total nacional e por UF, faixa etária e seção.
- **Cenários-limite do lado admissível:** a bisseção devolve θ com Σ O1 ≥ piso (mínimo) e Σ O1 ≤ teto (máximo); resíduo publicado sem arredondamento.
- **Variante por idade (conselho do revisor):** θ(70+) = θ(demais) × 1/4 e × 4, com θ(demais) ajustado para o mesmo total nacional do cenário de referência.

### Resultados (Brasil + exterior)
| Cenário | θ | Só 1º turno | Só 2º turno | Dois turnos | Nenhum |
|---|---:|---:|---:|---:|---:|
| Mínimo admissível | 1.048 | 1.853.910 | 4.815.118 | 123.422.522 | 28.653.913 |
| Alta persistência | 50 | 6.113.746 | 9.074.954 | 119.162.686 | 24.394.077 |
| **Intermediária (referência)** | 10 | 11.600.325 | 14.561.533 | 113.676.107 | 18.907.498 |
| Independência condicional | 1 | 21.338.336 | 24.299.544 | 103.938.096 | 9.169.487 |
| Máximo admissível | 0,187 | 25.931.252 | 28.892.460 | 99.345.180 | 4.576.571 |

- θ → ∞ (1.129.602) e θ ≤ 0,1 (≥ 26,9 milhões) são **inadmissíveis** pelos limites do 07.
- **Intervalo de identificação:** faixa de **totais compatíveis com as margens I1 da etapa 09 e com a restrição nacional da etapa 07** — 1.853.910 a 25.931.252 pessoas que teriam votado só no 1º turno. **Sensibilidade à inicialização do IPF:** até 23.703 pessoas no total nacional.
- **Por idade:** os 70+ concentram a entrada líquida (só 2º turno − só 1º turno = +1.295.975 em qualquer cenário, porque o saldo é margem); a quantidade bruta de entradas e saídas varia com θ (70+, só 2º turno: 1,39 milhão no mínimo e 5,78 milhões no máximo admissível).
- Conferências: estados somam N e reproduzem c1 e c2 nas 37.413.013 células, em todos os cenários.

### Dicionário dos artefatos
- `dados.tratados/10_transicoes/secoes_estados.parquet`: chave `uf, mun, zona, secao` (seção do cadastro, origem) e `cenario`; campos `A` (dois turnos), `O1` (só 1º), `O2` (só 2º), `X` (nenhum), em eleitores (fracionários, somas de células estimadas).
- `dados.tratados/10_transicoes/cenarios.json`: por cenário, `theta`, totais `A`, `O1`, `O2`, `X`, `adm` (admissível), `O1_alt` (com a I3), `O1_ext` (exterior); `referencia`, `intervalo_identificacao`, `sensibilidade_inicializacao_ipf`, piso e teto.
- Conferências de fechamento por célula usam `numpy.isclose` (tolerância relativa 1e-5, absoluta 1e-8) e não negatividade com tolerância de 1e-9; as tabelas mostram valores arredondados ao inteiro, por isso subtotais podem diferir do total em 1.

### Limites
- θ igual em todas as células é simplificação; persistência pode variar por perfil e lugar — a variante por idade (θ dos 70+ × 1/4 a × 4) muda o "só 1º turno" dos 70+ de 2,23 milhões a 0,74 milhão com o mesmo total nacional.
- **Pendências:** impor conjuntamente as restrições das 11 colunas da Parte A (hoje só o intervalo nacional) para tentar estreitar o intervalo; calibrar θ exigiria contagem conjunta de comparecimento nos dois turnos.
- Os cenários não são estimativas pontuais da verdade; nenhum dado público identifica θ.
- Universo da origem.

### Avaliação do revisor
- **1ª avaliação: 5,0 (falha grave)** — c1/c2 somados por seção chamados de observados. Corrigido; bisseção do lado admissível; sensibilidade por recorte; variante por idade.
- **2ª avaliação: 9,4 — aprovada.** Ajustes finais aplicados: contagem de testes, dicionário dos artefatos, tolerâncias, redação do intervalo e pendência das 11 colunas.

---

## 12 · Perfil eleitoral e índices de exposição

**Notebook:** `12_exposicao.ipynb` · **Código:** `scripts/exposicao12.py` · **Testes:** `scripts/testes_12_sinteticos.py` (8) · **Relatório:** `relatorios/exposicao/exposicao.md`

### Pergunta
Em que tipo de seção estavam os votos de cada opção, em cada turno, e os ganhos e perdas entre turnos? **[I] Associação contextual — não é como cada grupo votou (falácia ecológica).**

### Dados
Votos por seção instalada (destino, [O]); perfil por seção (origem): cadastral [O] e de quem compareceu [E, etapa 09 I1; sensibilidade com I3]. Universo: 498.818 seções com cadastro próprio; 389 seções especiais sem cadastro ficam fora (52.985 votos em Lula + Flávio no 2º turno, 0,04%).

### Método
- `E_v = Σ_i (V_ci/V_c)·p_ik` (exposição dos votos ao perfil) e `E_p = Σ_i (F_ik/F_k)·(V_ci/D_i)` (exposição do perfil à votação), com denominadores explícitos: cadastro — `p = N_ik/N_i`, `D` = aptos oficiais; comparecimento — `p = C_ik/C_i`, `D` = comparecimento oficial (abstenção usa o perfil de quem se absteve).
- Ganhos/perdas: pesos `max(V2 − V1, 0)` / `max(V1 − V2, 0)`; indefinido se a soma for zero.
- Decomposição simétrica exata `E2 − E1` = pesos eleitorais + composição; no cadastro, composição = 0 por construção.
- Opções: Lula e Flávio (1º, 2º, ganhos, perdas), outros candidatos (1º), branco/nulo e abstenção (1º e 2º). Raça/cor não usada.

### Conferências
Testes 8/8 (exemplo manual, assimetria, ausência de associação, indefinido, decomposição exata, casos-limite). Perfil: categorias somam o total da seção (1.995.272 seção-variável); exposições somam 100% por variável e opção (desvio máximo 0,004 p.p.); decomposição exata em 28 casos. Sensibilidade I1 × I3 (exposição dos votos, versão de comparecimento, todas as opções e categorias): no máximo 0,008 p.p. Tolerâncias: soma 100% com 0,1 p.p.; decomposição exata com 1e-12. Seções com denominador zero (sem comparecimento ou sem abstenção) entram com proporção 0 (`nullif` + `coalesce`); o efeito aparece no desvio máximo da soma (0,004 p.p.).

**Erros encontrados e corrigidos na execução:** (1) a comparação I1 × I3 pareava linhas por posição (a ordem do DuckDB não é garantida), dando 77 p.p. espúrios — corrigido para parear por (opção, variável, categoria); (2) a primeira versão dividia pelos votos só das seções que tinham a categoria (em vez de todas), o que inflava categorias raras (ex.: idade "sem informação" aparecia com 0,3% em vez de 0,0%). Corrigido e coberto pela conferência de soma 100%.

### Resultados principais [I] (perfil cadastral, salvo indicação)
- **Escolaridade:** votos de Lula no 1º turno em seções com 33,4% sem fundamental completo e 10,0% com superior (cadastro do país: 30,7% e 11,4%); Flávio, 28,5% e 12,5%. **Ganhos:** de Lula, 30,1% e 10,9%; de Flávio, 26,5% e 14,5% — os ganhos de Flávio vieram de seções mais escolarizadas que sua base; os de Lula, de seções próximas à média.
- **Idade:** os ganhos de Flávio concentram-se em seções mais velhas (70+: 11,9%; 60–69: 13,7%; cadastro 10,9% e 12,7%). As **perdas** dos dois (votos que caíram) estão em seções mais jovens (16–24: 21,4% Lula, 17,9% Flávio; cadastro 12,1%) — são volumes pequenos e concentrados, o que pesa pouco no agrupamento (etapa 13), que usa variações por seção.
- **Gênero:** diferenças pequenas (ganhos de Lula 53,2% feminino; cadastro 52,8%).
- **Decomposição (comparecimento):** a variação da exposição dos votos a 70+ entre turnos (+0,86 p.p. Lula; +0,83 Flávio) vem quase toda da **mudança da composição de quem compareceu** (+0,87 e +0,76), não da redistribuição dos votos entre seções (−0,00 e +0,06) — coerente com o aumento do comparecimento de 70+ (etapa 09).

### Limites
Associação contextual; votos no destino × perfil na origem; perfil de comparecimento estimado (limites largos por seção, etapa 09 §5b); perdas são volumes pequenos e concentrados.

### Artefatos
`dados.tratados/12_exposicao/exposicao_votos.parquet`: `versao` (cad, comp, comp3), `opcao`, `variavel`, `categoria`, `exposicao_votos` (fração 0–1). Tabelas do relatório = saídas das seções §2 (E_v), §3 (E_p), §4 (decomposição) do notebook.

### Avaliação do revisor
- **1ª avaliação: 8,4 — aprovada.** Ajustes aplicados: números conferidos com a saída corrigida (10,0%; perdas 21,4% e 17,9%), registro do erro de pareamento, tolerâncias, denominadores zero e dicionário. **Pendências:** E_p para ganhos e perdas; índice de dissimilaridade territorial `D = ½ Σ|g_i − f_i|` sugerido pelo revisor.

---

## 13 · Agrupamento das seções

**Notebook:** `13_agrupamento.ipynb` (55 min) · **Código:** `scripts/agrupamento13.py` (ILR, mistura gaussiana por EM, BIC, ARI, V de Cramér; NumPy/SciPy) · **Testes:** `scripts/testes_13_sinteticos.py` (8) · **Relatório:** `relatorios/agrupamento/agrupamento.md`

### Método
- **(a) Perfil, sem votos:** composição do cadastro por variável (gênero 2, idade 7, escolaridade 4, estado civil 4) → ILR por variável (base de Helmert; zeros substituídos multiplicativamente com δ = 0,5/aptos) → 13 coordenadas padronizadas.
- **(b) Mudança eleitoral, sem perfil:** Δ participação nos aptos de Lula, Flávio, branco+nulo e abstenção; não composicional → só padronização. *(Revisado após a 1ª avaliação: a versão anterior incluía a participação dos outros candidatos no 1º turno, que é exatamente a soma das quatro variações; fechamento conferido nos dados com desvio < 1e-9.)*
- Mistura gaussiana com covariância completa; ajuste numa amostra de 60 mil seções sorteadas com probabilidade ∝ aptos (semente 2026); classificação de todas as 498.818 seções.
- **Regras definidas antes:** k = menor k com BIC a até 2% da amplitude da grade acima do mínimo (2 a 12); estabilidade = ARI médio (5 sementes + 5 bootstrap) ≥ 0,8, reduzindo k até atingir. Reportados: dispersão do ARI por protocolo, concordância por grupo (rótulos alinhados por permutação de máxima sobreposição) e o contraste principal em cada um dos 10 ajustes alternativos.
- Cruzamento ponderado pelos aptos do 2º turno; V de Cramér contando seções e ponderado.

### Resultados
- **(a):** BIC → k = 11 (instável); **k = 3 estável** (ARI 0,86). Grupos: **0** — 59,9% dos aptos, perfil médio; **1** — 16,9%, mais escolarizado (superior 17,9%); **2** — 23,2%, jovem e menos escolarizado (16–24 20,4%; sem fundamental 37,8%; superior 5,1%). Concordância média por grupo 91–95%.
- **(b):** BIC → k = 9 (instável); **k = 3 estável** (ARI médio 0,84: 0,92 entre sementes, 0,75 no bootstrap). **0** — 4,4% dos aptos: abstenção subiu (+3,22 p.p.), Flávio caiu (−1,53), Lula +3,38; **1** — 26,5%: mais voto em outros candidatos no 1º (8,56%), os dois crescem (Lula +6,28; Flávio +4,93); **2** — 69,1%: padrão geral (Lula +6,84; Flávio +1,60; abstenção −2,01). Concordância média 89–98%.
- **Cruzamento [I]:** o grupo de mudança 0 pesa **12,3%** dos aptos no perfil jovem/menos escolarizado e ~2% nos demais; nos 10 ajustes alternativos, **9,0% a 15,6%** contra **1,1% a 2,9%** — contraste robusto à reamostragem. V de Cramér 0,19 (seções) e 0,18 (ponderado). Descritivo; não causal.
- **Sensibilidade exploratória (a) com k = 8** (ARI 0,775, abaixo do limiar): os 8 grupos subdividem os 3 principais (ex.: grupo 4 = 91,5% do perfil 2 e 19,5% em mudança 0), preservando o contraste.

### Dicionário
`dados.tratados/13_agrupamento/grupos_secoes.parquet`: chave `uf, mun, zona, secao`; `grupo_perfil` e `grupo_mudanca` (rótulos da partição de referência, semente 2026).

### Limites
Sem componente espacial explícito (pendência) — a etapa 14 usa os grupos só como descrição; em **(b)**, estabilidade ao bootstrap (0,75) menor que entre sementes (0,92) — em (a) é o contrário (0,90 e 0,83); (b) mistura efeitos de comparecimento e de voto. A solução k = 8 de (a) é sobreposição **parcial** dos 3 grupos (o grupo 3 divide-se 46% / 53% entre os perfis 0 e 1).

### Rastreabilidade e tolerâncias
Fechamento de (b) em §1 (assert, tolerância 1e-9); composições do cadastro: contagens não negativas e soma por variável = total da seção conferidas na etapa 12 (§1, 1.995.272 seção-variável, 0 diferenças); proporções somam 1 por construção. Tabelas de estabilidade em §2; descrição, cruzamento, robustez, concordância e k = 8 em §3. Concordância por grupo = fração das seções do grupo de referência que recebem o mesmo rótulo (após alinhamento) em cada ajuste alternativo, sem ponderação; média e mínimo dos 10 ajustes.

### Avaliação do revisor
- **1ª avaliação: 7,9 — não aprovada.** Variável redundante em (b), falta de dispersão do ARI, robustez do contraste e ponderação do cruzamento. Corrigido.
- **2ª avaliação: 9,4 — aprovada.** Ajustes finais aplicados: rastreabilidade das tabelas, tolerâncias, ressalva do bootstrap restrita a (b), k = 8 como sobreposição parcial. Comparação seção a seção com a versão anterior de (b) não feita (pendência menor).

---

## 11 · Matriz de transição de votos

**Notebook:** `11_matriz_transicao.ipynb` (40 min) · **Código:** `scripts/transicao11.py` · **Testes:** `scripts/testes_11_sinteticos.py` (8) · **Relatório:** `relatorios/matriz_transicao/matriz_transicao.md` · **Artefato:** `dados.tratados/11_transicao/transicao.json`

### Pergunta
De onde vieram os ganhos líquidos de Lula (+10.376.694) e de Flávio (+3.721.538)?

### Dados e camadas
Seções instaladas nos dois turnos (destino, 499.207). [O] totais de cada turno; [L] limites de cada fluxo nacional pela soma dos limites de Duncan–Davis por seção; [E] matrizes estimadas.

### Modelos, validação e seleção (regra definida antes)
- B0 (etapa 06) — referência; M1 LP nacional; M2 LP por região; M3 LP por UF. LP: P ≥ 0, linhas somam 1, minimiza Σ|previsto − real| (mesma perda da medida de erro); colunas reproduzem os totais do 2º turno da unidade.
- **Validação (5 partes fixas de municípios, idêntica à etapa 06): só dados do treino** — margens do 2º turno das seções de treino; nenhum limite externo. Erros por parte publicados. *(Revisado após a 1ª avaliação: a versão anterior aplicava também os limites do 07, calculados com todos os municípios.)*
- **Ajuste final:** restrições do 07 (1.853.910 a 25.931.252 para "votou no 1º → absteve no 2º") e dos **limites de identificação de cada um dos 50 fluxos**; ajuste conjunto por UF com amostra de 2 mil seções por UF.
- Simulação com fluxos conhecidos **neutra** (matriz por município sorteada em torno da nacional + ruído por seção).
- **Fluxos do B0 publicados** com a regra derivada na escala em que é aplicada (1º turno × aptos2/aptos1), garantindo colunas iguais aos totais oficiais; a previsão (3,508%) usa a regra original. *(Corrige a falha grave da 1ª avaliação: abstenção → abstenção do B0 passava do total oficial.)*
- **[decisão do executor — revisar]** amostras de ajuste (M1 40 mil; M2 25 mil/região; M3 10 mil/UF na validação; 2 mil/UF no ajuste final); sementes 2026 (amostras) e 7 (simulação).

### Resultados
| Modelo | Erro fora do ajuste | Erro nos fluxos simulados |
|---|---:|---:|
| B0 | 3,508% | 4,386% |
| M1 | 3,206% | 0,603% |
| M2 | 3,040% | 0,462% |
| **M3 (selecionado)** | **2,956%** (melhor nas 5 partes: 2,88% a 3,06%) | 0,512% |

- **Ajuste principal do M3 = solução de fronteira:** a restrição do piso do 07 fica ativa (saída para a abstenção ≈ 1,85 mi). θ = 10 da etapa 10 é o cenário de referência na sensibilidade.
- **Decomposição (M3, ajuste principal) [E]:** Lula 53,88 mi → 64,26 mi: retenção 53,29 mi; entradas: outros candidatos 3,87 mi, brancos e nulos 3,56 mi, abstencionistas 3,39 mi, Flávio 0,14 mi; saídas 0,59 mi (abstenção 0,50 mi). Flávio 56,10 → 59,83 mi: retenção 55,25 mi; entradas: outros candidatos 3,51 mi, abstencionistas 0,96 mi, brancos e nulos 0,10 mi; saídas 0,85 mi (abstenção 0,54 mi; Lula 0,14 mi).
- **Por candidato derrotado (M3):** Cury → Lula 1,76 mi, → Flávio 0,97 mi; Caiado → Flávio 1,34 mi, → Lula 0,87 mi; Renan → Lula 1,04 mi, → Flávio 0,91 mi; Zema → Flávio 0,25 mi.
- **Sensibilidade ao comparecimento** (M3 reajustado com o total fixado em cada cenário; o cenário mínimo, 3,41 mi, difere do ajuste principal, 3,39 mi, porque fixa o total exatamente no piso em vez de deixá-lo livre acima dele): Lula "de abstencionistas" 3,41 mi (mínimo) → 8,25 mi (θ = 10) → 17,56 mi (máximo); "de outros candidatos" 3,93 → 3,46 → 2,69 mi. Flávio "de abstencionistas" 0,94 → 4,51 → 8,32 mi; "de outros candidatos" 3,45 → 2,77 → 2,28 mi.
- **Universos (corrigido após a 2ª avaliação):** "votou só no 1º turno" é atributo das **pessoas**, não do local; no total nacional, origem e destino contam as mesmas pessoas. A única diferença de universo é o conjunto de aptos fora das seções instaladas nos dois turnos: 158.745.463 (cadastro, origem) − 158.745.079 (matriz) = **384 aptos**. O piso do 07 vale, portanto, para a matriz nacional com folga de no máximo 384 pessoas. (O relatório da etapa 11 e a 1ª versão deste texto citavam um limite conservador de 0,56 mi, baseado nos transferidos; esse limite não é necessário e fica substituído.)
- **Conferências:** margens exatas (B0 e M3), sem fluxos negativos, decomposição fecha (retenção + entradas = 2º turno; retenção + saídas = 1º turno), M3 com os 50 fluxos dentro dos limites de identificação; **B0 tem 9 fluxos fora dos limites** — é referência de previsão, não descrição admissível dos fluxos.

### Dicionário de `transicao.json`
`selecionado` (M3); `erros_fora_do_ajuste` e `erro_fluxos_simulacao` (fração 0–1, por modelo); `fluxos` (por modelo, matriz 10 × 5 de eleitores, linhas = `origens`, colunas = `destinos`, escala dos aptos do 2º turno); `limites.lo` / `limites.hi` (10 × 5, eleitores); `matrizes` (por modelo e unidade: proporções 10 × 5, linhas somam 1); `sensibilidade_cenarios` (por cenário da etapa 10: `O1_imposto`, `fluxos` 10 × 5); `nota_ajuste`.

### Limites
- **B0 publicado tem 9 fluxos fora dos limites de identificação** (ex.: abstenção → abstenção 30.509.005 contra o máximo possível de 29.850.307): a regra B0 não é uma reconstrução admissível. Ela é mantida como referência preditiva (decisão do usuário); a etapa 14 apresenta também o **B0 projetado** (matriz mais próxima do B0 que respeita margens e limites).
- Matriz comum dentro de cada UF; heterogeneidade interna absorvida no erro.
- Na simulação, o M3 cria trocas espúrias pequenas entre finalistas: o fluxo Flávio → Lula (0,14 mi) **não deve ser interpretado**.
- O piso aplicado ao destino difere do da origem em no máximo 384 pessoas (aptos fora das seções instaladas).

### Avaliação do revisor
- **1ª avaliação: 5,0 (falha grave)** — fluxos do B0 publicados acima do total oficial; vazamento dos limites do 07 na validação; retenção ausente; universos não quantificados. Corrigido e rerodado.
- **2ª avaliação: 5,0 (falha grave; 8,5 antes do teto)** — o B0 publicado ainda tem fluxos acima da capacidade de identificação. Esgotadas as avaliações, decidi: manter o B0 original (referência do usuário) com aviso explícito e apresentar na etapa 14 o B0 projetado nos limites; corrigir o argumento dos universos (diferença de 384 aptos, não 0,56 mi); documentar o JSON e conciliar 3,39 × 3,41 mi. Etapa seguida conforme a regra do fluxo.

---

## 14 · Diagrama de Sankey e relatório final

**Notebook:** `14_sankey_relatorio.ipynb` · **Código:** `scripts/sankey14.py` (SVG sem bibliotecas externas) · **Produtos:** `relatorios/relatorio_final.md` e `relatorios/relatorio_final.html`

### Método
- Lê apenas artefatos salvos (`transicao.json`, `cenarios.json`, `secoes_turnos.parquet` e relatórios das etapas 09–13); nenhum número é digitado no código, exceto os do resumo de leitura (conferidos com os artefatos).
- **Sankey:** três painéis com as **mesmas margens observadas** (conferido): **B0 projetado** (o B0 original fica só como referência preditiva; como matriz de fluxos tem 9 fluxos inadmissíveis e não é publicado) (matriz mais próxima do B0, por desvio absoluto, que respeita as margens e os 50 limites de identificação — LP de 150 variáveis; a restrição de coluna redundante é retirada para evitar inviabilidade numérica), M3 no ajuste principal (fronteira no piso do 07) e M3 no cenário de referência θ = 10; limites exatos na projeção, conferidos com 1e-6. Cada diagrama é uma matriz completa e coerente; nenhum combina extremos.
- **Gráfico de limites:** para 14 fluxos-chave, limites de identificação [L], B0 projetado, M3 principal e faixa do M3 nos cenários admissíveis.
- **Classificação das conclusões:** para cada componente, "o volume varia de X a Y" entre B0 projetado e M3 em todos os cenários; "a direção aparece em todos os cenários testados" quando não cruza zero; "depende muito da hipótese" quando maior/menor > 3 (não aplicável abaixo de 0,1 mi). "Garantido pelos dados" só para limites de identificação. O resumo das direções é gerado pelo notebook a partir de `transicao.json`.
- **Escala:** o ganho decomposto difere do observado (Lula +369; Flávio +94) porque o 1º turno é aplicado na escala dos aptos do 2º turno; explicado no relatório.
- Cores: três matizes categóricos validados para todos os pares (validador da skill de visualização) + dois cinzas neutros; rótulos diretos em todos os nós (afastados para não colidir), dicas com valores, tabelas equivalentes; modo escuro com passos próprios.

### Conferências
Colunas = totais oficiais do 2º turno (±1), linhas iguais às do B0 e nenhum fluxo negativo para B0, M3 e os 5 cenários; B0 original com 9 fluxos fora dos limites (ATENÇÃO, registrado); B0 projetado dentro dos limites.

### Avaliação do revisor
- **1ª avaliação: 5,0 (falha grave)** — fluxos inadmissíveis do B0 original publicados; resumo com afirmação não testada (Caiado); 0,56 mi desatualizado; diferença de escala sem explicação. Corrigido.
- **2ª avaliação: 8,9 — aprovada.** Ajustes finais aplicados: três painéis e margens reescaladas explicadas, resíduos máximos da projeção (≤ 7,2e-7 eleitor), faixas que incluem zero descritas como "de zero a X". Pendência menor: teste sintético dedicado da projeção do B0.
