# Dossiê — Etapa 11 · 2ª avaliação (correções da 1ª, nota 5,0 por falha grave)

## Correções
1. **Falha grave corrigida:** os fluxos do B0 agora usam a regra derivada na escala em que é aplicada (1º turno × aptos2/aptos1). Conferências automáticas para B0 **e** M3: linhas = totais do 1º turno, colunas = totais oficiais do 2º (±1), sem negativos. Abstenção → abstenção do B0 = 28.655.095 ≤ 30.509.005. A previsão do B0 continua reproduzindo 3,508%.
2. **Validação sem vazamento:** em cada parte, só margens do treino; os limites do 07 (e os de identificação) saíram da validação e só entram no ajuste final. Tabela por parte publicada (seções de treino/teste, aptos do 2º turno do treino, erro de cada modelo): M3 vence nas 5 partes (2,88%–3,06%); B0 3,45%–3,63%. Resultado: B0 3,508%; M1 3,206%; M2 3,040%; M3 2,956% → M3 selecionado de novo.
3. **Limites de identificação como restrição:** os 50 fluxos nacionais do ajuste final ficam dentro de [LO, HI] (conferência: 0 fora no M3). O B0 tem 9 fluxos fora (registrado: referência de previsão, não descrição admissível).
4. **Retenção na decomposição** + identidade conferida (retenção + entradas = 2º turno; retenção + saídas = 1º turno) para B0 e M3.
5. **Universos quantificados:** diferença máxima origem × destino no "só 1º turno" ≈ 0,56 mi (transferidos que votaram: 560.236 / 549.184) — 30% do piso, 2% do teto.
6. Cifras da metodologia reconciliadas com o JSON final; sementes (2026, 7) e dicionário registrados.
7. **Seu conselho:** M3 no piso apresentado como resultado principal (solução de fronteira); θ = 10 como cenário de referência na sensibilidade, ao lado: Lula de abstencionistas 3,41 mi (principal) × 8,25 mi (θ = 10).

## Resultados finais (M3)
Lula: retenção 53,29 mi; de outros candidatos 3,87 mi; de brancos/nulos 3,56 mi; de abstencionistas 3,39 mi; de Flávio 0,14 mi (não interpretável); saídas 0,59 mi. Flávio: retenção 55,25 mi; de outros candidatos 3,51 mi; de abstencionistas 0,96 mi; de brancos/nulos 0,10 mi; saídas 0,85 mi. Sensibilidade: Lula de abstencionistas 3,41 → 17,56 mi; de outros 3,93 → 2,69 mi; Flávio de outros 3,45 → 2,28 mi.

## Arquivos
`relatorios/matriz_transicao/matriz_transicao.md`, `docs/METODOLOGIA.md` (seção 11), `dados.tratados/11_transicao/transicao.json`, `scripts/transicao11.py`.
