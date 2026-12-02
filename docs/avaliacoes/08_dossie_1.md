# Dossiê para avaliação — Etapa 08 · Compatibilizar as bases por zona (1ª avaliação)

## Resumo do que foi feito
- Converte entre **origem** (cadastro; base de comparecimento por zona×grupo) e **destino** (resultado oficial por seção) os transferidos temporários, para o Brasil + exterior.
- Zona × grupo × turno no destino: conta exata `destino = origem − saídas + entradas`, separadamente para aptos, comparecimento e abstenção (base dos transferidos por par de zonas × tipo × grupo).
- Seção × turno na origem: `oficial − transferidos que votaram nela + transferidos dela que votaram fora`. Votantes exatos por (turno, tipo, par de zonas); distribuídos entre pares de seções proporcionalmente aos transferidos (maiores restos). Intervalo exato por seção `[max(0, oficial − entraram), oficial + saíram]`.
- Novo: ajuste por programação inteira (HiGHS via scipy.milp) quando a divisão proporcional deixava a seção fora de `0 ≤ comp_origem ≤ cadastro`: min Σ|x − proporcional|, total de cada par de zonas exato, restrição da seção flexível (penalidade 1000/eleitor). Valor residual limitado ao intervalo e registrado (`ajuste_residual`).
- Produtos separados: `zona_grupos_destino_BR`, `secoes_origem_BR`, `matriz_od_BR` (lida da base nacional antes do recorte), `residuos_BR` (antes/depois, com motivo e situação).
- Lógica em `scripts/compat08.py`; testes sintéticos com verdade conhecida em `scripts/testes_08_sinteticos.py` (rodam no início do notebook).

## Dificuldades
1. Seções especiais (voto em trânsito/presos provisórios, cadastro 0): a proporcionalidade gerou comparecimento negativo na origem (371 seções-turno; até −11). Corrigido pelo ajuste inteiro (1.172 pares alterados de 113.261 reotimizados). Resta 1 seção-turno com inconsistência irredutível de 1 eleitor.
2. Santarém (PA): as duas bases atribuem transferidos a zonas diferentes do mesmo município (6 combinações zona-turno; fecha por município). Conferência por zona rebaixada a ATENÇÃO, criada conferência por município (ERRO). Quando o par de zonas tem mais votantes que transferidos na base por seção, distribui-se só até o número de transferidos (61 votantes não distribuídos no total).
3. Sem `pandas`/`sklearn` no ambiente (não instalei para não baixar pacotes sem autorização); tudo em DuckDB/numpy/scipy.

## Resultados
- Testes sintéticos: 18/18 OK (internas, entre zonas, externas de/para, transferido que se absteve, sem informação, maiores restos, seção especial, registro inconsistente, recorte de 2 UFs e recorte fechado).
- Identidade aptos = comp + abst: 0 diferenças na origem (3,45 mi linhas), na matriz OD (888 mil) e no destino (1,98 mi). Nenhuma contagem negativa.
- Seções: 998.496 seções-turno, todas em `[0, cadastro]` e no intervalo possível após o ajuste.
- Resíduos por zona (Σ|dif. comparecimento|): 1º turno 325.893 → 997; 2º turno 319.388 → 1.788. Zonas com diferença: 6.184 → 123 e 6.199 → 125.
- As diferenças nacionais de 597 e 1.566 no comparecimento estão no **exterior** (+606 e +1.646); no Brasil, −9 e −80.
- Os 39 aptos (cadastro 158.745.463 × oficial 158.745.502): RN −38 (Natal −24) e PB −1; no exterior, 41 seções não instaladas com 426 aptos no cadastro e 423 no oficial.
- Impacto no 07: limites calculados na origem; a soma das seções na origem reproduz a base de comparecimento em 12.289 de 12.584 zona-turno → limites válidos no universo da origem (o do IPF da etapa 09).

## Arquivos para conferência (se quiser abrir)
- `relatorios/compatibilizacao/compatibilizacao_BR.md` (relatório completo gerado pelo notebook)
- `scripts/compat08.py`, `scripts/testes_08_sinteticos.py`
- `docs/METODOLOGIA.md` (seção 08)

## Pedido de conselho técnico
1. O ajuste inteiro com restrição flexível é uma solução adequada para as seções especiais, ou seria preferível outra abordagem (por exemplo, tratar seções especiais à parte, com `entrou_votou = comparecimento oficial` imposto antes da divisão)?
2. As diferenças residuais concentradas no exterior (+606/+1.646) e o caso de Santarém justificam alguma restrição adicional no IPF da etapa 09 (por exemplo, excluir o exterior do IPF ou harmonizar as margens das seções com a zona)?
