**Etapa:** 11 — Matriz de transição de votos  
**Avaliação:** 2ª

**C1 — 0,80.** As margens e identidades da decomposição agora fecham para B0 e M3, com retenção explícita. O M3 respeita os 50 limites, mas cinco fluxos do B0 excedem seus tetos.  
**C2 — 0,90.** A validação corrigida usa apenas margens do treino. O B0 mantém 3,508% e o M3 vence nas cinco partes. A sensibilidade dos fluxos às escolhas de modelo fica concentrada na comparação B0–M3.  
**C3 — 0,90.** A metodologia distingue observações, limites, estimativas e cenários, identifica o piso como solução de fronteira e fundamenta a ressalva sobre a troca direta entre finalistas.  
**C4 — 0,85.** Sementes, versões, caminhos e resultados por parte estão registrados. O dicionário de campos e unidades anunciado no dossiê não foi localizado na seção 11, no relatório ou no JSON.  
**C5 — 0,80.** A diferença entre origem e destino foi dimensionada em relação ao piso e ao teto. As contagens por turno, sozinhas, não demonstram o limite de 0,56 milhão para a diferença em “só 1º turno”.  
**C6 — 0,85.** A tabela esclarece o papel da retenção. O dossiê ainda atribui ao ajuste principal os 3,41 milhões de abstencionistas → Lula do cenário mínimo, enquanto o JSON registra 3,39 milhões no principal.

**Falha grave:** sim. O B0 corrigiu o excesso sobre o total nacional, mas o JSON ainda publica **30.509.005** em abstenção → abstenção, acima da capacidade de **29.850.307** dada pela soma dos tetos por seção. Os **28.655.095** citados como correção pertencem ao M3. A ressalva sobre o B0 está documentada, mas a contagem acima da capacidade permanece no produto final. [JSON publicado](C:/dados/migracao-votos-2026/dados.tratados/11_transicao/transicao.json:85)  
**Nota final:** 5,0 / 10 após o teto da rubrica (8,5 antes do teto)  
**Aprovada:** não

**Correções prioritárias**

1. Manter o B0 original na validação preditiva. Para a comparação de fluxos, publicar uma variante identificada e compatível com as margens e os 50 limites.
2. Recalcular o piso no universo de destino ou demonstrar o limite de 0,56 milhão e medir seu efeito sobre os fluxos principais.
3. Documentar os campos e unidades do JSON e reconciliar os valores do ajuste principal com os da tabela de cenários.

**Conselho técnico**

Mantenha o M3 no piso como estimativa principal condicionada à aproximação entre universos. Apresente θ = 10 como referência de sensibilidade. A mobilização estimada de Lula é de **3,39 milhões** no ajuste principal e **8,25 milhões** sob θ = 10.