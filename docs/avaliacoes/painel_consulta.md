# Consulta ao Codex — proposta de painel público

Você é um consultor de ciência de dados e comunicação pública de resultados eleitorais. Dê uma opinião crítica e independente (não precisa concordar com a avaliação abaixo). Modo somente leitura; não abra arquivos além de, se precisar, `docs/METODOLOGIA.md`. Responda em português, no máximo 450 palavras, com: (1) o que vale manter; (2) riscos ou erros na proposta e na avaliação; (3) o que você faria diferente; (4) resposta às três perguntas em aberto.

## Proposta do usuário
Site HTML com foco no público. À direita, como num painel de dados, filtros para selecionar seção, zona, município, UF e região. No topo, cabeçalho e explicações. Abaixo do topo, "slices" com as principais variáveis calculadas que impactam o Sankey. No centro, o Sankey do 1º para o 2º turno, que muda conforme as variáveis. Abaixo do Sankey, uma descrição para cada resultado possível (Lula, Flávio Bolsonaro, abstenção) contando "o filme": uma descrição numérica do que aconteceu entre os turnos.

## O que o estudo tem (etapas 08–14)
- Dados oficiais por seção (499.207 seções; votos de 10 opções no 1º turno e 5 no 2º) — observados.
- Comparecimento por seção na origem (08); perfil de quem compareceu por seção × grupo por IPF a partir de totais por zona (09; limites de identificação largos por seção: 77% a 190% do estimado); estados de comparecimento entre turnos por seção × grupo sob cenários de persistência θ (10).
- Matriz de transição de votos: **uma por UF** (LP de desvio absoluto; erro fora do ajuste 2,96% contra 3,51% do B0). **Não há fluxo de votos estimado por seção**; aplicada a uma seção, não fecha com o 2º turno dela.
- Limites de identificação de cada fluxo (Duncan–Davis), cenários de comparecimento (mínimo/máximo admissível, θ = 50, 10, 1); a parcela "de abstencionistas" no ganho de Lula vai de 3,4 a 17,6 mi conforme o cenário.

## Minha avaliação (Claude)
- Boa ideia: mostrar o que é certo × o que depende de hipótese.
- Controles só para hipóteses sustentadas: cenário de comparecimento (θ) e modelo (B0 projetado × M3); nada de controles livres de fluxos. Cartões com números observados.
- Precisão: fluxos razoáveis em país/região/UF; na seção, quase só o padrão da UF → aviso, faixa possível junto do valor, ou parar no município/zona. Proposta: ajustar a matriz da UF aos totais de cada recorte (até a seção) para o Sankey fechar com o oficial local.
- Dados: um arquivo por UF carregado sob demanda; cálculo no navegador; rerodar a etapa 11 salvando matrizes por UF e cenário.
- Textos gerados por modelos de frase, com verbos condicionais e distinção observado × estimado; aviso de voto secreto e falácia ecológica; neutralidade partidária.
- Esforço: ~1 dia.

## Perguntas em aberto
1. "Slices" = controles deslizantes de hipóteses, cartões de números ou os dois?
2. Detalhamento até a seção (com aviso) ou parar no município/zona?
3. Público: geral, imprensa ou pesquisadores?
