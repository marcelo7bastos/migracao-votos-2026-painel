# Dossiê para avaliação — Etapa 13 · Agrupamento das seções (1ª avaliação)

## Resumo
- Dois agrupamentos independentes por construção: (a) perfil do cadastro (sem votos): composições por variável → ILR (Helmert), zeros com substituição multiplicativa δ = 0,5/aptos, 13 coordenadas padronizadas; (b) mudança eleitoral (sem perfil): Δ participação de Lula, Flávio, branco+nulo, abstenção + outros candidatos no 1º turno; não composicional → só padronização (sem ILR).
- Mistura gaussiana com covariância completa (EM, início k-means++), implementada em NumPy/SciPy; ajuste em amostra de 60 mil seções sorteadas ∝ aptos (ponderação pelo tamanho), classificação de todas as 498.818 seções.
- Regras definidas antes: k pelo BIC (menor k até 2% da amplitude acima do mínimo, grade 2–12); estabilidade = ARI médio de 5 sementes + 5 bootstrap ≥ 0,8, reduzindo k até atingir; só grupos estáveis são interpretados.
- Testes sintéticos 8/8 (Helmert ortonormal, ILR invertível, zeros, BIC recupera k = 3, GMM com ARI 0,999, propriedades do ARI e do V de Cramér).

## Resultados
- (a) BIC → k = 11 (ARI 0,56, instável); k = 9..4 instáveis; **k = 3 estável (ARI 0,86)**: 0 perfil médio (59,9% dos aptos); 1 mais escolarizado (16,9%; superior 17,9%); 2 jovem e menos escolarizado (23,2%; 16–24 20,4%; sem fundamental 37,8%).
- (b) BIC → k = 7 (ARI 0,36); **k = 3 estável (ARI 0,87)**: 0 (5,0%) abstenção +2,79 p.p., Flávio −1,36, Lula +3,70; 1 (74,1%) padrão geral (Lula +6,80; Flávio +1,78; abstenção −2,05); 2 (20,8%) mais voto em outros candidatos no 1º (8,98%), os dois crescem (Lula +6,28; Flávio +5,26).
- Cruzamento: grupo de mudança 0 = 13,8% dos aptos do perfil 2 contra ~2% nos demais; V de Cramér 0,19.

## Dificuldades
- BIC continua caindo até k = 12 (n grande); por isso a regra de estabilidade decide. Sem componente espacial (pendência).

## Arquivos
`relatorios/agrupamento/agrupamento.md`, `scripts/agrupamento13.py`, `docs/METODOLOGIA.md` (seção 13), `dados.tratados/13_agrupamento/grupos_secoes.parquet`.

## Conselho técnico
1. A regra "reduzir k até ARI ≥ 0,8" é razoável, ou seria melhor reportar também um k intermediário (ex.: 8 em (a), ARI 0,775) como sensibilidade?
