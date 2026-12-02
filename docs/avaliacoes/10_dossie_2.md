# Dossiê — Etapa 10 · 2ª avaliação (correções da 1ª, nota 5,0 por falha grave)

## Correções
1. **Falha grave corrigida.** Relatório, notebook e metodologia: c1 e c2 são estimados; somados por **zona × grupo** reproduzem o **observado**; somados por **seção**, a **margem harmonizada**, parcialmente estimada na etapa 08. A frase "somadas por seção ou por zona e grupo, c1 e c2 são observados" foi removida.
2. **Cenários-limite do lado admissível:** a bisseção devolve θ com Σ O1 ≥ piso (mínimo) e ≤ teto (máximo); resíduos publicados sem arredondamento: 0,005555 (mínimo) e 0,003291 (máximo); conferência automática (0 ≤ resíduo < 0,01). Bisseção com valores das pontas guardados; 2 testes novos (lados acima/abaixo) e 1 de θ por célula — 22/22 OK.
3. **Rótulo:** "incerteza" → **sensibilidade à inicialização do IPF** (não é intervalo de confiança), quantificada por recorte no cenário de referência: UF Σ|I1 − I3| = 681 (0,006%; maior relativa ZZ 0,05%); faixa etária 4.038 (0,035%; maior 16–17 0,15%); seção 22.581 (0,195%).
4. **Seu conselho aplicado — θ por idade com o mesmo total nacional (11.600.325):** θ(70+) = θ(demais) × 1/4: só 1º turno dos 70+ = 2.229.318; × 1: 1.380.169; × 4: 735.251 (demais: 9,37 mi a 10,87 mi). A hipótese de θ comum redistribui fortemente os fluxos por idade — registrado como limite e pendência (calibração exigiria contagem conjunta de comparecimento nos dois turnos).
5. Estreitar com as restrições conjuntas das 11 colunas da Parte A: registrado como pendência.

## Resultados (inalterados)
Mínimo admissível θ = 1.048 (O1 = 1.853.910); alta 50 (6.113.746); intermediária/referência 10 (11.600.325); independência 1 (21.338.336); máximo admissível θ = 0,187 (25.931.252). Estados fecham nas 37.413.013 células em todos os cenários.

## Arquivos
`relatorios/transicoes_comparecimento/transicoes_comparecimento.md`, `docs/METODOLOGIA.md` (seção 10), `scripts/transicoes10.py`.

## Conselho técnico
Nenhum novo pedido.
