# Dossiê para avaliação — Etapa 14 · Diagrama de Sankey e relatório final (1ª avaliação)

## Resumo
- Notebook que só lê artefatos das etapas anteriores e gera `relatorios/relatorio_final.md` e `.html` (SVG embutidos, modo escuro, dicas com valores, tabelas equivalentes).
- **Sankey com margens observadas idênticas** (conferido): B0 original (aviso: 9 fluxos fora dos limites de identificação), **B0 projetado** (matriz mais próxima do B0 que respeita margens e os 50 limites; LP de desvio absoluto), M3 no ajuste principal (fronteira no piso do 07) e M3 em θ = 10. Cada diagrama é uma matriz completa; nenhum combina extremos.
- **Gráfico de limites** de 14 fluxos-chave: [L] limites de identificação, B0 projetado, M3 principal, faixa do M3 nos cenários admissíveis.
- **Relatório final:** resumo de leitura (O/L/E/I), resultados observados, limites, cenários de comparecimento, desempenho dos modelos, matrizes de fluxos, decomposição com B0, B0 projetado, M3 e 5 cenários, associações (etapas 12 e 13), sensibilidade, **conclusões robustas × dependentes de hipóteses** (sinal comum a todos os modelos admissíveis e cenários; magnitude dependente se máx./mín. > 3), limites e pendências, rastreabilidade (notebook, relatório e notas das avaliações por etapa).
- Pendência explícita do objetivo original: campo/agricultura familiar/assentamentos não respondível com as bases do projeto.

## Resultados principais
- Robusto: Lula e Flávio ganham de outros candidatos (Lula 2,7–6,9 mi; Flávio 2,2–3,5 mi); Lula de brancos e nulos (1,3–3,6 mi); ambos de abstencionistas (Lula 2,2–17,6 mi; Flávio 0,9–8,3 mi — sinal robusto, magnitude dependente da hipótese de comparecimento); ambos perdem para a abstenção.
- Dependente de hipótese: a composição "mobilização × conversão" do ganho de Lula (abstencionistas 3,4 mi no ajuste principal, 8,3 mi em θ = 10).
- Troca direta entre finalistas pequena e não interpretável (artefato possível).

## Dificuldades
- Projeção do B0 inviável numericamente por restrição redundante (inconsistência de 7e-7) → removida a última restrição de coluna.
- Rótulos de nós pequenos colidiam → afastamento mínimo de 14 px.
- Sem navegador para inspecionar visualmente; geometria conferida pelas coordenadas do SVG.

## Arquivos
`relatorios/relatorio_final.md`, `relatorios/relatorio_final.html`, `scripts/sankey14.py`, `docs/METODOLOGIA.md` (seção 14).

## Conselho técnico
1. A classificação "robusto / depende de hipótese" está adequada para orientar a leitura de um público não técnico?
