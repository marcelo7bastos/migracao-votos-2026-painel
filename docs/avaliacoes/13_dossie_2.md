# Dossiê — Etapa 13 · 2ª avaliação (correções da 1ª, nota 7,9)

## Correções
1. **Fechamento testado na base real:** Δ Lula + Δ Flávio + Δ branco+nulo + Δ abstenção = outros candidatos no 1º turno, desvio máximo < 1e-9 (assert no notebook). **(b) refeito com as 4 variações.** Efeito: k pelo BIC passou de 7 para 9 (instável); k final continua 3 (ARI 0,84); grupos mantidos em essência — 0 (4,4% dos aptos; abstenção +3,22 p.p.; Flávio −1,53), 1 (26,5%; mais outros candidatos no 1º, 8,56%; os dois crescem), 2 (69,1%; padrão geral).
2. **Dispersão do ARI por protocolo** (mín.–máx., desvio-padrão) em todos os k testados; em (b), k = 3: sementes 0,92 (0,68–0,99; dp 0,12), bootstrap 0,75 (0,58–0,89; dp 0,10). **Concordância por grupo** (alinhamento por permutação): (a) 91–95% em média (mín. 54–61%); (b) 89–98% (mín. 63–84%).
3. **Contraste verificado nos 10 ajustes alternativos:** grupo de mudança 0 dentro do perfil jovem/menos escolarizado 9,0%–15,6% (referência 12,3%) contra 1,1%–2,9% nos demais perfis (referência 2,0%).
4. **Ponderação explícita:** tabela de cruzamento em % dos aptos do 2º turno; V de Cramér 0,193 contando seções e 0,184 ponderado pelos aptos. Dicionário do Parquet documentado.
5. **Seu conselho:** k = 8 em (a) reportado como sensibilidade exploratória (abaixo do limiar): subdivide os 3 grupos e preserva o contraste (grupo 4: 91,5% do perfil 2, 19,5% em mudança 0). Destaque ao ARI de bootstrap (0,75) no texto.

## Pendências
Componente espacial (a etapa 14 usa os grupos só como descrição).

## Arquivos
`relatorios/agrupamento/agrupamento.md`, `docs/METODOLOGIA.md` (seção 13).
