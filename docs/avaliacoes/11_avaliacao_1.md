**Etapa:** 11 — Matriz de transição de votos  
**Avaliação:** 1ª

**C1 — 0,55.** Os oito testes sintéticos passaram e as margens do M3 fecham na tolerância declarada. Lula → Flávio fica em zero, abaixo do mínimo de 24.  
**C2 — 0,50.** O B0 reproduz 3,508% e há simulação com verdade conhecida. A validação precisa demonstrar que as margens impostas em cada dobra vieram apenas do treino. A tabela de decomposição omite a retenção.  
**C3 — 0,85.** Totais observados, limites e estimativas estão identificados. A troca Flávio → Lula é corretamente desaconselhada para interpretação após o erro na simulação.  
**C4 — 0,70.** Relatório, código, versões e JSON permitem rastrear os resultados agregados. Faltam, nos arquivos conferidos, as sementes, os totais usados por dobra e um dicionário do artefato.  
**C5 — 0,55.** A diferença entre os universos de origem e destino está registrada, mas seu efeito sobre o piso e os cenários permanece sem quantificação.  
**C6 — 0,85.** As tabelas são legíveis, mas a metodologia informa 1,81 milhão de Cury → Lula e a matriz publicada informa 1,77 milhão.

**Falha grave:** sim. A matriz B0 publicada no JSON atribui 30.509.414 eleitores ao fluxo abstenção → abstenção, acima do total oficial de 30.509.005 abstencionistas no segundo turno.  
**Nota final:** 5,0 / 10, após o teto da rubrica  
**Aprovada:** não

**Correções prioritárias**

1. Refazer a validação com as margens do segundo turno e qualquer restrição derivada dos resultados calculadas apenas no treino de cada dobra. Publicar as conferências por dobra e reaplicar a regra de seleção.
2. Preservar o B0 na comparação preditiva e corrigir sua apresentação como matriz de fluxos admissível. Harmonizar os universos das etapas 07, 10 e 11 e verificar os 50 limites no produto final.
3. Incluir a retenção na decomposição, mostrando como ela entra na contabilidade dos dois turnos, e reconciliar as cifras da metodologia com o JSON.

**Conselho técnico**

Se o M3 continuar selecionado e admissível após as correções, apresente o ajuste no piso como resultado principal, identificado como solução de fronteira. Use θ = 10 como cenário de referência na sensibilidade. O desvio absoluto minimiza erros nos totais previstos. Chegar ao piso neste ajuste informa onde a restrição ficou ativa, sem demonstrar uma tendência geral a minimizar movimentos. A mobilização estimada de Lula passa de 3,39 milhões no mínimo para 8,33 milhões em θ = 10, diferença que merece aparecer ao lado do resultado principal.