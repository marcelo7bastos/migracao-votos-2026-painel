# Dossiê — Etapa 08 · 2ª avaliação (correções da 1ª, nota 7,9)

## O que mudou em resposta às suas críticas
1. **As 295 combinações zona-turno divergentes** foram identificadas e decompostas por uma identidade contábil, conferida nas 12.584 combinações (0 falhas, §4 do notebook):
   `soma das seções na origem − base de comparecimento = (não distribuídos entrada − saída) + (votantes em seções inexistentes entrada − saída) + ajuste residual − resíduo da conversão para o destino`.
   Classes: exterior 125 (2.286 eleitores em módulo, todos resíduo da conversão); resíduo da conversão no Brasil 116 (379); transferidos não distribuídos 47 (60); Santarém 6 (46); ajuste residual 1 (1). Total 2.772. Arquivo `divergencias_origem_BR.parquet`.
   **Margem do IPF (09):** zona × grupo observada (base de comparecimento); seção harmonizada à soma da zona (proporcional, dentro de 0 ≤ C ≤ cadastro); exterior como estrato separado.
   **Efeito sobre o 07:** cada eleitor de diferença muda o mínimo ou o máximo de uma zona em no máximo 1 → teto de 2.772 eleitores (0,15% do mínimo de 1.853.910).
2. **Por par de zonas** (`pares_zonas_BR.parquet`): votantes na fonte, alocáveis (fonte limitada aos transferidos da base por seção), alocados e não distribuídos; conferência alocado = alocável em 427.867 pares (0 diferenças). 61 não distribuídos em 51 pares. O intervalo por seção agora é descrito como **limite externo**; "total exato" virou "total alocável".
3. **Rastreabilidade:** cada conferência do relatório indica a seção do notebook (§0, §2, §3, §4); versões (Python 3.12.4, DuckDB 2.0.1, NumPy 2.5.5, SciPy 1.18.1) e hash do `compat08.py` no relatório e no notebook.
4. **Seu conselho aplicado:** ajuste inteiro em ordem lexicográfica (1º menor folga, 2º menor desvio); status do solver ótimo nos 4 componentes. Descobri ao fazer isso que **seções citadas só nas transferências** (Santarém: 18 de destino com 115 votantes alocados, 33 de origem com 23) estavam recebendo restrição de capacidade indevida; agora ficam sem restrição e são listadas no relatório. A folga mínima passou a 1 eleitor, igual à violação efetiva (1 seção-turno, PI), limitada ao intervalo e registrada em `ajuste_residual`.

## Dificuldades / pendências
- Sensibilidade municipal de Santarém (agregar as 3 zonas): não feita; registrada como pendência (46 eleitores em 6 zona-turno).
- Causa das diferenças do exterior e de RN/PB não documentada pelo TSE (tratadas como irrisórias pelo usuário).

## Resultados inalterados
Testes 18/18; identidades aptos = comp + abst com 0 diferenças; 998.496 seções-turno em [0, cadastro]; resíduos 325.893 → 997 (1º turno) e 319.388 → 1.788 (2º); 597/1.566 no exterior; 39 aptos em RN (−38) e PB (−1).

## Arquivos
`relatorios/compatibilizacao/compatibilizacao_BR.md`, `docs/METODOLOGIA.md` (seção 08), `scripts/compat08.py`.

## Conselho técnico
Nenhum novo pedido.
