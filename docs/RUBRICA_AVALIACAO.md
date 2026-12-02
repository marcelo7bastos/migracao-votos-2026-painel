# Rubrica de avaliação das etapas 08 a 14

**Versão:** 1.0 (01/12/2026)
**Uso:** o Codex avalia cada etapa como um professor, com nota de 0 a 10. A rubrica é a mesma nas duas avaliações de uma etapa e só muda com uma nova versão registrada neste arquivo.

## Regras do processo

- Nota **>= 8,0**: a etapa é aprovada e o trabalho segue. O usuário revisa tudo depois.
- Nota **< 8,0**: a etapa é refeita com base nas críticas, e a 2ª avaliação acontece na mesma sessão do Codex.
- São **no máximo 2 avaliações por etapa**. Se a 2ª também der < 8,0, o executor decide quais correções valem a pena, aplica essas correções, registra as pendências e segue.
- O avaliador recebe um **dossiê**: resumo, dificuldades, resultados e pedidos de conselho técnico. Ele pode abrir arquivos citados no dossiê para conferir afirmações, sempre em modo só leitura, mas não executa a etapa.
- Notas, críticas e decisões ficam registradas no `agentes.md` e no `docs/METODOLOGIA.md`.

## Critérios gerais (valem para todas as etapas)

| # | Critério | Peso | O que se avalia |
|---|---|---:|---|
| C1 | Correção e conferências | 3,0 | Identidades contábeis fecham ou têm diferença explicada; testes automáticos e sintéticos com resposta conhecida; não negatividade; tolerâncias numéricas explícitas. |
| C2 | Aderência aos requisitos da etapa | 2,5 | Cumprimento da lista específica da etapa (abaixo), conforme o handoff. |
| C3 | Separação epistêmica | 1,5 | Distinção clara entre (1) dado observado, (2) limite matemático, (3) estimativa ou cenário e (4) interpretação. Incerteza e intervalos reportados; nenhuma estimativa apresentada como fato. |
| C4 | Auditabilidade e reprodutibilidade | 1,5 | O notebook roda do início ao fim; sementes, versões e caminhos estão registrados; artefatos persistidos com dicionário; `docs/METODOLOGIA.md` atualizado; números do relatório rastreáveis até uma célula. |
| C5 | Divergências e pendências | 1,0 | Diferenças e limitações identificadas, quantificadas e com impacto avaliado sobre as etapas seguintes. Nada corrigido em silêncio. |
| C6 | Clareza | 0,5 | Texto e tabelas compreensíveis para um pesquisador que não acompanhou o projeto. |
| | **Total** | **10,0** | |

Cada critério recebe nota de 0 a 1, que é multiplicada pelo peso.

### Falhas graves (limitam a nota final a 5,0)

- Identidade contábil violada sem explicação.
- Resultado que não pode ser reproduzido pelo notebook entregue.
- Estimativa ou cenário apresentado como dado observado.
- Contagem negativa, ou maior que a capacidade (por exemplo, comparecimento > aptos), nos produtos finais.
- Vazamento de informação do conjunto de teste para a avaliação de modelos.

## Requisitos específicos por etapa (alimentam o C2)

### 08 · Compatibilizar as bases por zona
1. Chaves e unidade de observação de cada base identificadas sem ambiguidade.
2. Base por origem cadastral, base por destino eleitoral e matriz origem-destino de transferências preservadas como produtos distintos.
3. Transferências lidas da base nacional, incluindo fluxos interestaduais e do exterior, sem dupla contagem.
4. Aptos = comparecimento + abstenção, onde os universos são equivalentes.
5. Tabela de resíduos por zona e turno, antes e depois da reconciliação, com motivo e status.
6. Margens sociodemográficas preservadas no nível em que são observadas.
7. Testes sintéticos: transferência interna, externa, transferido que se absteve, categoria ausente e registro inconsistente.
8. Impacto sobre os limites do Notebook 07 avaliado no mesmo universo.

### 09 · Perfil de quem compareceu em cada seção
1. IPF ou ajuste restrito reproduz as margens de seção e de perfil dentro da tolerância declarada.
2. 0 <= comparecimento <= aptos em toda célula seção × perfil.
3. Zeros estruturais respeitados e distinguidos de zeros de inicialização.
4. Pelo menos duas inicializações comparadas, com sensibilidade reportada.
5. Convergência e resíduos registrados; erro medido em dados simulados com verdade conhecida.
6. Explicitado que o IPF por turno não identifica trajetórias entre turnos.

### 10 · Mudanças de comparecimento entre os turnos
1. Quatro estados (os dois turnos, só o 1º, só o 2º, nenhum) somam os aptos em cada célula.
2. Limites de Fréchet e limites do Notebook 07 respeitados no mesmo universo.
3. Cenários: mínimo, alta persistência, persistência intermediária, independência condicional e máximo, com parâmetros explícitos.
4. Nenhum cenário ou ponto médio tratado como valor verdadeiro.
5. Intervalo de identificação distinguido de incerteza estatística.

### 11 · Matriz de transição de votos
1. Somas de linhas e colunas reproduzem os resultados oficiais harmonizados.
2. B0 preservado e reavaliado pelo mesmo protocolo (erro de 3,508% fora do ajuste, mesmas cinco partes).
3. Validação sem vazamento; avaliação em simulação com fluxos conhecidos.
4. Ganho líquido de cada finalista decomposto em: retenção, mobilização de abstencionistas, votos de outras candidaturas, brancos e nulos e troca direta entre finalistas.
5. Sensibilidade aos cenários da etapa 10 e às escolhas de modelo.
6. Estimativas da etapa 09 e cenários da etapa 10 não usados como restrições exatas.

### 12 · Perfil dos eleitores e índices de exposição
1. Os dois índices assimétricos calculados com denominadores explícitos.
2. Versões para base eleitoral, ganhos e perdas; resultado indefinido (não zero) quando a soma dos pesos é zero.
3. Duas versões: perfil cadastral e perfil estimado de comparecimento, com a incerteza da etapa 09.
4. A decomposição simétrica da variação entre turnos fecha exatamente.
5. Aviso explícito sobre a falácia ecológica; raça/cor só com tratamento da incompletude.

### 13 · Agrupamento das seções
1. Dois agrupamentos independentes: (a) só perfil, sem votos; (b) padrão de mudança eleitoral.
2. Transformação composicional (ILR) só em composições válidas; zeros tratados.
3. Escolha do número de grupos justificada por um critério declarado.
4. Estabilidade medida (sementes, reamostragem, ARI ou equivalente).
5. Ponderação pelo tamanho da seção considerada; interpretação restrita a padrões estáveis.

### 14 · Diagrama de Sankey e relatório final
1. B0 e o modelo selecionado lado a lado, com margens observadas idênticas.
2. Fluxos intermediários marcados como estimados; nenhum diagrama que combine extremos incompatíveis.
3. Relatório separa resultados observados, identidades, limites, estimativas e sensibilidade.
4. Conclusões robustas separadas das que dependem de hipóteses.
5. Todo número do relatório rastreável até um notebook ou arquivo.

## Formato da resposta do avaliador

```text
Etapa: <número e nome>
Avaliação: 1ª | 2ª
C1..C6: nota de 0 a 1 e justificativa de uma linha cada
Falha grave: sim/não (qual)
Nota final: X,X / 10
Aprovada: sim/não
Correções prioritárias (no máximo 3), em ordem de impacto na nota
Conselho técnico (só se pedido no dossiê)
```

### Painel público (v2 em diante) — acrescentado em 02/12/2026
Os critérios gerais C1–C6 valem com esta leitura: C1 = números do painel conferem com os artefatos e entre si; C3 = o leitor distingue oficial, garantido e estimado em todos os blocos; C4 = o painel é regenerado pelo notebook 15; C6 = clareza para o público geral.
1. Sankey com totais oficiais nas duas pontas, escala única, nós na ordem do 2º turno, fluxos marcados como estimados e faixa compatível com os dados acessível.
2. Hipóteses de comparecimento com nomes compreensíveis, efeito visível e explicado; nenhuma hipótese apresentada como verdade.
3. Recortes claros: fluxos só até UF; município, zona e seção só com números oficiais, e o lugar de cada número sempre identificado.
4. Textos ("o filme") coerentes com a tabela e o Sankey; entradas e saídas separadas; nenhuma afirmação que contradiga números mostrados.
5. Acessibilidade e responsividade: teclado, leitores de tela, contraste, modo escuro, celular sem rolagem lateral.
6. Página de metodologia correta e compreensível; publicação no GitHub Pages viável sem expor material interno.
