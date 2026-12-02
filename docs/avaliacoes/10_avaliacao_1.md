Etapa: 10 — Mudanças de comparecimento entre os turnos  
Avaliação: 1ª

C1 — 0,9. O relatório registra 20 testes sintéticos e fechamento em 37.413.013 células por cenário. A bisseção aceita erro de ±0,5 eleitor, e os totais arredondados ocultam de que lado do limite a solução caiu.  
C2 — 0,9. Os quatro estados e os cinco cenários exigidos estão documentados. A diferença I1–I3 mede sensibilidade à inicialização do IPF, embora seja chamada de incerteza estatística.  
C3 — 0,4. Os cenários são tratados como hipóteses. O relatório classifica como observado o comparecimento agregado por seção de origem, cuja margem é parcialmente estimada e harmonizada.  
C4 — 0,8. O relatório registra versões, caminhos e seções do notebook. A documentação dos campos dos artefatos é parcial. A verificação foi documental.  
C5 — 0,8. A diferença nacional de até 23.703 eleitores foi quantificada, e a referência θ = 10 está marcada para revisão. Falta quantificar a sensibilidade ao IPF nos recortes usados pela etapa 11.  
C6 — 0,9. As tabelas permitem comparar os cinco cenários. A expressão “incerteza da estimativa por célula” acompanha uma diferença entre totais nacionais.

Falha grave: sim — um agregado parcialmente estimado foi apresentado como observado. [Relatório, linha 127](/C:/dados/migracao-votos-2026/relatorios/transicoes_comparecimento/transicoes_comparecimento.md:127) · [Metodologia, seção 09](/C:/dados/migracao-votos-2026/docs/METODOLOGIA.md:83)  
Nota final: 5,0 / 10  
Aprovada: não

**Correções prioritárias**

1. Corrigir a classificação no relatório. Zona × grupo reproduz margens observadas. Seção de origem reproduz margens harmonizadas, parcialmente estimadas na etapa 08.
2. Publicar os resíduos sem arredondamento nos dois extremos e fazer a bisseção retornar o lado admissível de cada limite.
3. Rotular I1–I3 como sensibilidade à inicialização e quantificá-la nos recortes que alimentarão a etapa 11.

**Conselho técnico**

1. Mantenha Plackett com θ comum como referência de sensibilidade. Explore θ distinto para 70+ mantendo o mesmo O1 nacional, quando viável, para medir quanto a hipótese redistribui os fluxos por idade. O voto facultativo motiva testar θ maior e menor nessa faixa.
2. Com as margens I1 e as restrições impostas, os cenários já alcançam os extremos da etapa 07 à precisão reportada. Para verificar se os dados existentes permitem estreitá-los, tente impor conjuntamente as restrições compatíveis das 11 colunas da Parte A, hoje representadas apenas pelo intervalo nacional. Para calibrar θ empiricamente, seria necessária informação conjunta, como uma contagem de comparecimento aos dois turnos no mesmo universo, idealmente por faixa etária. [Wakefield et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3178414/)