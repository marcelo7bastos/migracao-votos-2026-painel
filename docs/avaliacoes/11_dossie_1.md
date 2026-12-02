# Dossiê para avaliação — Etapa 11 · Matriz de transição de votos (1ª avaliação)

## Resumo
- 10 estados no 1º turno × 5 no 2º; 499.207 seções instaladas (destino). Camadas: [O] totais; [L] limites de cada fluxo nacional (soma dos limites de Duncan–Davis por seção); [E] matrizes.
- Modelos: B0 (referência, etapa 06); M1 LP nacional; M2 LP por região; M3 LP por UF. LP = P ≥ 0, linhas somam 1, min Σ|previsto − real| (mesma perda da medida de erro, estilo lphom), **colunas = totais do 2º turno da unidade** (exatas, sobre a unidade inteira) e fluxo "votou no 1º → absteve no 2º" dentro dos limites do 07 (proporcionais à parte de ajuste).
- Avaliação idêntica à etapa 06 (5 partes fixas de municípios; previsto × aptos2/aptos1; erro = Σ|·|/2/Σ aptos2). B0 reproduz 3,508% (conferência automática).
- Simulação com fluxos conhecidos **neutra**: matriz por município sorteada (Dirichlet, concentração 40) em torno da matriz nacional + ruído por seção (150). (A 1ª execução gerava a verdade a partir das matrizes regionais do M2 — circular; corrigi antes desta avaliação.)
- Seleção definida antes: menor erro fora do ajuste entre os que vencem o B0 nas duas provas.
- Amostras de ajuste (decisão do executor): M1 40 mil; M2 25 mil/região; M3 10 mil/UF; conjunto com restrição ativa: 12 mil/região, 2 mil/UF. Restrições de total normalizadas para o método de pontos interiores (o ajuste conjunto caiu de ~300 s para ~4 s nas amostras pequenas).
- Sensibilidade: M3 reajustado com o "só 1º turno" fixado em cada cenário admissível da etapa 10.
- Testes sintéticos 8/8 (recuperação exata, erro ~0, B0 válido, limites contêm a verdade, LP > B0 com heterogeneidade, restrição respeitada, decomposição fecha).

## Resultados
| Modelo | Erro fora do ajuste | Erro nos fluxos simulados |
|---|---:|---:|
| B0 | 3,508% | 4,386% |
| M1 | 3,233% | 0,603% |
| M2 | 3,040% | 0,462% |
| M3 (selecionado) | 2,956% | 0,512% |

- Ajuste final do M3: separado, a saída nacional para abstenção ficou abaixo do piso do 07 → ajuste conjunto com a restrição ativa, que coloca o modelo no piso (≈1,85 mi) — a estimativa principal coincide com o mínimo movimento admissível.
- Decomposição (M3): Lula +10.377.063 = outros candidatos 3,93 mi + brancos/nulos 3,52 mi + abstencionistas 3,40 mi + Flávio 0,11 mi − saídas 0,59 mi; Flávio +3.721.632 = outros candidatos 3,32 mi + abstencionistas 1,01 mi + brancos/nulos 0,12 mi − saídas 0,72 mi. B0: Lula 6,86 / 1,34 / 2,18 mi; Flávio 2,46 / 0,48 / 0,78 mi.
- Sensibilidade (M3 por cenário): Lula de abstencionistas 3,39 mi (mínimo) a 17,65 mi (máximo); Lula de outros candidatos 3,94 a 2,70 mi; Flávio de outros 3,46 a 2,18 mi; Flávio nunca recebe de Lula; Lula de Flávio 37 mil a 135 mil.
- Conferências: linhas = totais do 1º turno; colunas = totais oficiais do 2º (±1); saída dentro do 07; 49/50 fluxos dentro dos limites (Lula → Flávio = 0 com limite inferior de 24).
- Na simulação, M3 gera Flávio → Lula espúrio de 93 mil (verdade 1,2 mil) → o fluxo Flávio → Lula estimado (113 mil) é declarado não interpretável.

## Arquivos
`relatorios/matriz_transicao/matriz_transicao.md`, `scripts/transicao11.py`, `docs/METODOLOGIA.md` (seção 11), `dados.tratados/11_transicao/transicao.json`.

## Conselho técnico
1. O fato de o ajuste livre ficar no piso do 07 sugere que o LP de desvio absoluto tende ao menor movimento. Vale apresentar como principal o M3 no piso, ou o M3 no cenário de referência θ = 10 da etapa 10?
