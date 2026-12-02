# Dossiê para avaliação — Etapa 09 · Perfil de quem compareceu em cada seção (1ª avaliação)

## Resumo do que foi feito
- Estima o comparecimento por célula seção × grupo (gênero × idade 7 × escolaridade 4 × estado civil 4; 359 combinações observadas) em cada turno, no critério da origem.
- **IPF com capacidade** por zona e turno na tabela seção × grupo × {compareceu, absteve}, com margens [seção, grupo] = cadastro (07), [seção, situação] = comparecimento por seção na origem (08) e [grupo, situação] = base de comparecimento por zona × grupo. Forma da solução: `c/(N − c) = exp(α_s + β_g) × semente` ⇒ `0 ≤ c ≤ N`, zeros estruturais preservados. Parada: erro máx. de margem < 0,001 eleitor.
- **Harmonização** das margens de seção à soma observada da zona (proporcional, dentro de 0 ≤ C ≤ N): 148/147 zonas, 987/1.785 eleitores (maior parte no exterior).
- **Inicializações:** I1 proporcional (única para sementes de forma produto — testado); I3 estatística: `logit r_g = a_g + b_g·logit R_local` (WLS entre zonas, por grupo; b médio 1,10 e 1,02) aplicada às seções.
- **Validação com verdade conhecida em dados reais (pseudo-seções):** 190 municípios com 2+ zonas (725 zonas): zona = "seção", município = "zona"; verdade = comparecimento observado por zona × grupo. Relação da I3 estimada entre municípios (sem vazamento).
- **Critérios definidos antes:** I3 principal só se reduzir o erro por célula ≥ 5% nos dois turnos; aceite se convergência ≥ 99,9% das zonas-turno do Brasil; capacidade como ERRO; exterior estrato separado.
- Testes sintéticos (12): recuperação exata sem interação, capacidade, unicidade com semente produto, zeros estruturais, grupos com 0% e 100%, ganho sobre regras ingênuas com interação (IPF 6,7% × 16,3% e 12,7%), semente verdadeira preservada, margens inviáveis detectadas, harmonização, recuperação de a e b.

## Dificuldades
- A inicialização estatística não trouxe ganho na validação — mantida só como sensibilidade.
- Sem `pandas`/`sklearn`: tudo em NumPy/SciPy/DuckDB (escrita via `con.register` de dicionários de arrays).

## Resultados
- Validação (erro por célula zona × grupo): I1 1,528% / 1,432%; I3 1,535% / 1,429%; taxa da zona 10,9% / 9,5%; taxa do grupo no município 1,8% / 1,7%. → **principal: I1**.
- Convergência: 100% das 12.212 zonas-turno do Brasil e das 372 do exterior; máx. 23 iterações (I1); capacidade respeitada em 74,8 mi células-turno; aptos zona × grupo do cadastro = base de comparecimento em todas as UFs.
- Perfil (margem observada): 70+ de 50,86% para 58,38% (+7,52 p.p.); demais faixas +0,69 a +1,62 p.p.
- Sensibilidade I1 × I3: 0,66% / 0,45% por célula; 0,34% / 0,24% por seção × faixa etária; 5,2% na variação entre turnos por seção × faixa.
- Compatibilidade com o 07: mínimo implícito de quem votou só no 1º turno = 1.129.602 (≥ 515.855 seção, 841.418 zona × 4, 854.204 LP; < 1.853.910 da Parte A com 11 colunas, que a etapa 10 imporá). Máximo implícito 28.633.436.

## Arquivos
`relatorios/perfil_comparecimento/perfil_comparecimento.md`, `scripts/ipf09.py`, `scripts/perfil09.py`, `docs/METODOLOGIA.md` (seção 09).

## Pedido de conselho técnico
1. A validação por pseudo-seções (zonas dentro de municípios) é um bom substituto para a validação dentro da zona, ou há um teste melhor com os dados disponíveis?
2. Vale manter a I3 como sensibilidade ou substituí-la por outra semente com interação (por exemplo, composição etária da seção × grupo)?
