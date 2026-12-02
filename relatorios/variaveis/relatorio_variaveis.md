# Variáveis do eleitor: avaliação agregada

**Escopo:** 27 UFs e exterior · **158.745.463 eleitores** em **498.859 seções principais** · gerado em 01/12/2026 19:47

> Esta avaliação **não usa dados de voto**. O perfil é o cadastro de julho: não mostra quem votou nem em quem. A escolha das variáveis não permite concluir como cada grupo votou.

## Recomendação

| Variável | Recomendação | Motivos | Repetição a verificar |
|---|---|---|---|
| Gênero | **Usar** | ausência de 0,01%; variação média entre seções (3,5 p.p. além do acaso) | nenhuma acima do limite |
| Idade | **Usar** | ausência de <0,01%; variação alta entre seções (9,4 p.p. além do acaso) | Estado civil (V = 0,34) |
| Escolaridade | **Usar com cautela** | ausência de 0,01%; variação alta entre seções (15,9 p.p. além do acaso); pode estar desatualizada (confirmar como o TSE atualiza o dado) | nenhuma acima do limite |
| Estado civil | **Usar com cautela** | ausência de 0,02%; variação alta entre seções (12,1 p.p. além do acaso); pode estar desatualizado (confirmar como o TSE atualiza o dado) | Idade (V = 0,34) |
| Raça/cor | **Não usar** | ausência de 79,38%; a ausência não é aleatória, pois varia com a idade | nenhuma acima do limite |
| Identidade de gênero | **Não usar** | ausência de 79,38%; ausência em bloco, parecida com a de raça/cor | nenhuma acima do limite |
| Quilombola | **Não usar** | ausência de 79,38%; ausência em bloco, parecida com a de raça/cor | nenhuma acima do limite |
| Intérprete de Libras | **Não usar** | ausência de 79,38%; ausência em bloco, parecida com a de raça/cor | nenhuma acima do limite |
| Biometria | **Só para controle** | variação alta entre seções (12,7 p.p. além do acaso); "sim" em 89,01%; é um dado do cadastro, não uma característica social | nenhuma acima do limite |
| Deficiência registrada | **Só para descrição agregada** | variação baixa entre seções (1,9 p.p. além do acaso); "sim" em 1,24%; depende de registro no cadastro; pode estar subestimada | nenhuma acima do limite |
| Nome social | **Não usar** | variação baixa entre seções (0,0 p.p. além do acaso); "sim" em 0,02%; muito rara, com risco à privacidade | nenhuma acima do limite |

## Conferências

| Conferência | Resultado | Detalhe |
|---|---|---|
| Cada variável soma todos os eleitores, em cada UF | OK |  |
| As combinações somam todos os eleitores, em cada UF | OK |  |
| A ligação com a seção principal não criou nem perdeu linhas | OK |  |
| Nenhuma quantidade negativa | OK |  |
| Linhas, eleitores e ausências iguais aos da etapa 02, em cada UF | OK |  |
| Seções do perfil fora do cadastro de locais (mantidas como principais) | OK | 0 |
| Seções principais do cadastro sem perfil | ATENÇÃO | {'AL': 4, 'AM': 2, 'AP': 3, 'BA': 19, 'CE': 11, 'DF': 8, 'ES': 16, 'GO': 10, 'MA': 42, 'MG': 14, 'MS': 11, 'MT': 5, 'PA': 10, 'PB': 22, 'PE': 41, 'PI': 17, 'PR': 3, 'RN': 2, 'RO': 5, 'RR': 5, 'RS': 30, 'SC': 22, 'SE': 15, 'SP': 62, 'TO': 10} |

## Completude

| Variável | Sem informação | % no total | Pior UF | % das seções com 5% ou mais de ausência | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Exterior |
|---|---|---|---|---|---|---|---|---|---|---|
| Gênero | 23.336 | 0,01% | RJ (0,06%) | 0,0% | <0,01% | <0,01% | <0,01% | 0,03% | <0,01% | 0,00% |
| Idade | 1.212 | <0,01% | AL (<0,01%) | 0,0% | <0,01% | <0,01% | <0,01% | <0,01% | <0,01% | <0,01% |
| Escolaridade | 19.994 | 0,01% | RJ (0,08%) | 0,0% | <0,01% | <0,01% | <0,01% | 0,03% | <0,01% | <0,01% |
| Estado civil | 32.985 | 0,02% | RJ (0,09%) | 0,0% | <0,01% | <0,01% | <0,01% | 0,05% | <0,01% | 0,00% |
| Raça/cor | 126.004.656 | 79,38% | SP (84,23%) | 95,9% | 69,80% | 78,09% | 75,81% | 82,03% | 82,23% | 60,61% |
| Identidade de gênero | 126.004.620 | 79,38% | SP (84,23%) | 95,9% | 69,80% | 78,09% | 75,81% | 82,03% | 82,23% | 60,61% |
| Quilombola | 126.004.648 | 79,38% | SP (84,23%) | 95,9% | 69,80% | 78,09% | 75,81% | 82,03% | 82,23% | 60,61% |
| Intérprete de Libras | 126.004.758 | 79,38% | SP (84,23%) | 95,9% | 69,80% | 78,09% | 75,81% | 82,03% | 82,23% | 60,61% |

Biometria, deficiência e nome social não estão na tabela porque vêm como quantidades, sem a opção "não informado". **Isso não garante que todos os casos tenham sido registrados.**

## Variação entre as seções

A **variação além do acaso** desconta a diferença esperada quando os eleitores são distribuídos aleatoriamente entre as seções. A parte dentro dos municípios, P10 e P90 **não têm esse desconto**.

| Variável | Maior variação além do acaso (p.p.) | Nível |
|---|---|---|
| Escolaridade | 15,9 | alta |
| Biometria | 12,7 | alta |
| Estado civil | 12,1 | alta |
| Idade | 9,4 | alta |
| Gênero | 3,5 | média |
| Deficiência registrada | 1,9 | baixa |
| Nome social | 0,0 | baixa |

| Variável | Grupo | % no total | Variação observada (p.p.) | Esperada pelo acaso | **Além do acaso** | Parte dentro dos municípios | P10 | Mediana | P90 | Seções com zero |
|---|---|---|---|---|---|---|---|---|---|---|
| Gênero | Feminino | 52,8% | 4,4 | 2,8 | **3,5** | 82% | 47,0% | 52,7% | 58,1% | 0,0% |
| Gênero | Masculino | 47,2% | 4,4 | 2,8 | **3,5** | 82% | 41,9% | 47,3% | 53,0% | 0,0% |
| Idade | 16-17 | 1,0% | 1,8 | 0,6 | **1,8** | 87% | 0,0% | 0,6% | 2,5% | 27,2% |
| Idade | 18-24 | 11,1% | 8,7 | 1,8 | **8,5** | 94% | 3,7% | 9,1% | 19,6% | 1,5% |
| Idade | 25-34 | 19,0% | 9,7 | 2,2 | **9,4** | 96% | 9,4% | 16,9% | 31,1% | 0,1% |
| Idade | 35-44 | 19,7% | 8,6 | 2,2 | **8,3** | 97% | 10,8% | 17,8% | 31,5% | 0,0% |
| Idade | 45-59 | 25,6% | 9,0 | 2,4 | **8,7** | 96% | 15,9% | 24,2% | 36,6% | 0,0% |
| Idade | 60-69 | 12,7% | 5,3 | 1,9 | **4,9** | 85% | 6,3% | 12,3% | 20,0% | 0,0% |
| Idade | 70+ | 10,9% | 7,6 | 1,7 | **7,4** | 85% | 3,2% | 9,2% | 21,3% | 0,2% |
| Escolaridade | 1. Sem fundamental completo | 30,7% | 16,2 | 2,6 | **15,9** | 44% | 11,0% | 30,2% | 54,9% | 0,0% |
| Escolaridade | 2. Fundamental completo | 24,3% | 7,2 | 2,4 | **6,8** | 72% | 15,6% | 23,7% | 33,8% | 0,0% |
| Escolaridade | 3. Médio completo | 33,6% | 10,5 | 2,6 | **10,1** | 41% | 18,5% | 33,4% | 46,6% | 0,0% |
| Escolaridade | 4. Superior completo | 11,4% | 11,5 | 1,8 | **11,4** | 70% | 2,0% | 7,3% | 25,5% | 0,7% |
| Estado civil | Casado | 31,8% | 10,1 | 2,6 | **9,8** | 52% | 18,6% | 31,8% | 45,4% | 0,0% |
| Estado civil | Separado ou divorciado | 5,1% | 2,6 | 1,2 | **2,3** | 49% | 1,8% | 4,9% | 8,6% | 0,9% |
| Estado civil | Solteiro | 60,5% | 12,4 | 2,7 | **12,1** | 48% | 43,9% | 60,4% | 76,9% | 0,0% |
| Estado civil | Viúvo | 2,6% | 1,7 | 0,9 | **1,4** | 78% | 0,8% | 2,3% | 4,7% | 1,6% |
| Biometria | Não | 11,0% | 12,8 | 1,8 | **12,7** | 25% | 0,5% | 5,5% | 27,7% | 8,1% |
| Biometria | Sim | 89,0% | 12,8 | 1,8 | **12,7** | 25% | 72,3% | 94,5% | 99,5% | 0,0% |
| Deficiência registrada | Não | 98,8% | 2,0 | 0,6 | **1,9** | 90% | 97,5% | 99,2% | 100,0% | 0,0% |
| Deficiência registrada | Sim | 1,2% | 2,0 | 0,6 | **1,9** | 90% | 0,0% | 0,8% | 2,5% | 12,1% |
| Nome social | Não | 100,0% | 0,1 | 0,1 | **0,0** | 97% | 100,0% | 100,0% | 100,0% | 0,0% |
| Nome social | Sim | 0,0% | 0,1 | 0,1 | **0,0** | 97% | 0,0% | 0,0% | 0,0% | 92,9% |

## Repetição entre variáveis

**Entre os eleitores**

| Variável A | Variável B | V de Cramér | Verificar repetição? |
|---|---|---|---|
| Estado civil | Idade | 0,34 | sim |
| Escolaridade | Idade | 0,29 |  |
| Escolaridade | Estado civil | 0,16 |  |
| Gênero | Estado civil | 0,12 |  |
| Gênero | Escolaridade | 0,08 |  |
| Gênero | Idade | 0,03 |  |

**Entre as seções (15 correlações mais fortes; seções com pelo menos 50 eleitores)**

| Grupo A | Grupo B | Correlação | Verificar repetição? |
|---|---|---|---|
| Estado civil: Solteiro | Idade: 60-69 | -0,62 |  |
| Estado civil: Viúvo | Idade: 70+ | 0,61 |  |
| Estado civil: Casado | Idade: 60-69 | 0,58 |  |
| Estado civil: Solteiro | Idade: 70+ | -0,53 |  |
| Escolaridade: 2. Fundamental completo | Estado civil: Solteiro | 0,52 |  |
| Estado civil: Viúvo | Idade: 60-69 | 0,52 |  |
| Escolaridade: 4. Superior completo | Estado civil: Separado ou divorciado | 0,51 |  |
| Escolaridade: 2. Fundamental completo | Estado civil: Casado | -0,51 |  |
| Estado civil: Casado | Idade: 70+ | 0,47 |  |
| Escolaridade: 1. Sem fundamental completo | Estado civil: Separado ou divorciado | -0,44 |  |
| Estado civil: Casado | Idade: 18-24 | -0,43 |  |
| Estado civil: Solteiro | Idade: 25-34 | 0,42 |  |
| Estado civil: Solteiro | Idade: 18-24 | 0,41 |  |
| Escolaridade: 2. Fundamental completo | Idade: 18-24 | 0,41 |  |
| Estado civil: Casado | Idade: 25-34 | -0,40 |  |

## Viés da ausência de raça/cor

| Variável | Grupo | Com raça/cor informada | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|
| Gênero | Feminino | 20,9% | 52,8% | 53,5% |
| Gênero | Masculino | 20,3% | 47,1% | 46,5% |
| Escolaridade | 1. Sem fundamental completo | 16,9% | 30,7% | 25,1% |
| Escolaridade | 2. Fundamental completo | 25,3% | 24,3% | 29,8% |
| Escolaridade | 3. Médio completo | 21,5% | 33,6% | 35,1% |
| Escolaridade | 4. Superior completo | 18,0% | 11,4% | 9,9% |
| Estado civil | Casado | 14,9% | 31,8% | 23,0% |
| Estado civil | Separado ou divorciado | 24,2% | 5,1% | 6,0% |
| Estado civil | Solteiro | 23,4% | 60,5% | 68,5% |
| Estado civil | Viúvo | 19,9% | 2,6% | 2,5% |
| Idade | 16-17 | 100,0% | 1,0% | 5,0% |
| Idade | 18-24 | 60,5% | 11,1% | 32,5% |
| Idade | 25-34 | 16,1% | 19,0% | 14,9% |
| Idade | 35-44 | 15,6% | 19,7% | 14,9% |
| Idade | 45-59 | 15,1% | 25,6% | 18,7% |
| Idade | 60-69 | 15,4% | 12,7% | 9,5% |
| Idade | 70+ | 8,6% | 10,9% | 4,5% |

## Distribuição (só eleitores com informação)

| Variável | Categoria | Eleitores | % | Rara | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Exterior |
|---|---|---|---|---|---|---|---|---|---|---|
| Gênero | FEMININO | 83.877.126 | 52,85% |  | 51,1% | 52,8% | 52,8% | 53,2% | 52,7% | 57,4% |
| Gênero | MASCULINO | 74.845.001 | 47,15% |  | 48,9% | 47,2% | 47,2% | 46,8% | 47,3% | 42,6% |
| Idade | 40 a 44 anos | 15.994.391 | 10,08% |  | 10,3% | 10,3% | 10,4% | 9,9% | 9,8% | 13,6% |
| Idade | 45 a 49 anos | 15.271.754 | 9,62% |  | 9,4% | 9,6% | 10,0% | 9,7% | 9,3% | 12,7% |
| Idade | 35 a 39 anos | 15.262.815 | 9,61% |  | 10,2% | 9,8% | 10,0% | 9,3% | 9,5% | 12,5% |
| Idade | 30 a 34 anos | 15.178.204 | 9,56% |  | 10,9% | 9,9% | 10,0% | 9,1% | 9,3% | 10,7% |
| Idade | 25 a 29 anos | 14.990.259 | 9,44% |  | 11,3% | 10,0% | 9,6% | 8,9% | 8,8% | 8,6% |
| Idade | 50 a 54 anos | 13.253.883 | 8,35% |  | 7,8% | 8,2% | 8,7% | 8,5% | 8,3% | 9,7% |
| Idade | 55 a 59 anos | 12.112.911 | 7,63% |  | 6,5% | 7,3% | 7,7% | 7,9% | 8,1% | 7,5% |
| Idade | 60 a 64 anos | 11.164.875 | 7,03% |  | 5,5% | 6,5% | 6,8% | 7,5% | 7,9% | 6,0% |
| Idade | 21 a 24 anos | 10.869.138 | 6,85% |  | 8,9% | 7,4% | 7,1% | 6,3% | 6,1% | 7,1% |
| Idade | 65 a 69 anos | 9.040.747 | 5,70% |  | 4,2% | 5,0% | 5,2% | 6,3% | 6,5% | 3,8% |
| Idade | 70 a 74 anos | 6.968.531 | 4,39% |  | 3,2% | 3,9% | 3,9% | 4,9% | 5,0% | 2,2% |
| Idade | 75 a 79 anos | 4.767.219 | 3,00% |  | 2,1% | 2,8% | 2,6% | 3,3% | 3,5% | 1,1% |
| Idade | 80 a 84 anos | 2.748.727 | 1,73% |  | 1,2% | 1,6% | 1,5% | 1,9% | 2,0% | 0,5% |
| Idade | 20 anos | 2.526.248 | 1,59% |  | 2,1% | 1,8% | 1,6% | 1,4% | 1,4% | 1,5% |
| Idade | 19 anos | 2.255.952 | 1,42% |  | 2,0% | 1,6% | 1,4% | 1,2% | 1,2% | 1,2% |
| Idade | 18 anos | 1.936.915 | 1,22% |  | 1,8% | 1,5% | 1,2% | 1,0% | 1,0% | 0,7% |
| Idade | 85 a 89 anos | 1.466.444 | 0,92% | sim | 0,6% | 0,9% | 0,8% | 1,0% | 1,0% | 0,2% |
| Idade | 17 anos | 1.027.641 | 0,65% | sim | 1,2% | 0,9% | 0,7% | 0,4% | 0,5% | 0,2% |
| Idade | 90 a 94 anos | 665.199 | 0,42% | sim | 0,3% | 0,3% | 0,3% | 0,5% | 0,4% | 0,1% |
| Idade | 16 anos | 606.603 | 0,38% | sim | 0,7% | 0,6% | 0,4% | 0,2% | 0,3% | 0,1% |
| Idade | 95 a 99 anos | 337.556 | 0,21% | sim | 0,1% | 0,1% | 0,1% | 0,3% | 0,2% | 0,0% |
| Idade | 100 anos ou mais | 298.239 | 0,19% | sim | 0,0% | 0,0% | 0,0% | 0,4% | 0,1% | 0,0% |
| Escolaridade | ENSINO MÉDIO COMPLETO | 44.292.209 | 27,90% |  | 27,8% | 25,9% | 28,3% | 29,6% | 26,7% | 28,6% |
| Escolaridade | ENSINO FUNDAMENTAL INCOMPLETO | 33.604.061 | 21,17% |  | 22,2% | 22,0% | 19,4% | 20,3% | 23,1% | 3,4% |
| Escolaridade | ENSINO MÉDIO INCOMPLETO | 28.891.452 | 18,20% |  | 19,7% | 18,4% | 17,2% | 18,7% | 16,4% | 9,8% |
| Escolaridade | SUPERIOR COMPLETO | 18.037.161 | 11,36% |  | 8,6% | 7,8% | 14,7% | 12,6% | 13,3% | 38,5% |
| Escolaridade | ENSINO FUNDAMENTAL COMPLETO | 9.723.908 | 6,13% |  | 5,1% | 4,7% | 5,4% | 6,7% | 8,2% | 5,1% |
| Escolaridade | LÊ E ESCREVE | 9.623.112 | 6,06% |  | 7,0% | 10,5% | 5,0% | 4,3% | 3,0% | 1,0% |
| Escolaridade | SUPERIOR INCOMPLETO | 9.033.880 | 5,69% |  | 5,4% | 4,4% | 7,7% | 5,4% | 7,7% | 13,4% |
| Escolaridade | ANALFABETO | 5.519.686 | 3,48% |  | 4,2% | 6,3% | 2,4% | 2,3% | 1,7% | 0,1% |
| Estado civil | SOLTEIRO | 95.980.421 | 60,47% |  | 71,4% | 66,3% | 57,5% | 57,3% | 54,3% | 51,5% |
| Estado civil | CASADO | 50.504.826 | 31,82% |  | 23,3% | 27,9% | 33,6% | 34,1% | 36,3% | 41,5% |
| Estado civil | DIVORCIADO | 6.727.001 | 4,24% |  | 2,9% | 3,0% | 5,5% | 4,9% | 4,7% | 5,8% |
| Estado civil | VIÚVO | 4.069.037 | 2,56% |  | 1,9% | 2,3% | 2,5% | 2,7% | 3,1% | 0,7% |
| Estado civil | SEPARADO JUDICIALMENTE | 1.431.193 | 0,90% | sim | 0,5% | 0,5% | 0,8% | 1,0% | 1,6% | 0,5% |
| Biometria | Sim | 141.301.540 | 89,01% |  | 95,2% | 94,4% | 92,8% | 83,6% | 91,5% | 24,2% |
| Biometria | Não | 17.443.923 | 10,99% |  | 4,8% | 5,6% | 7,2% | 16,4% | 8,5% | 75,8% |
| Deficiência registrada | Não | 156.775.298 | 98,76% |  | 98,6% | 98,9% | 99,0% | 98,6% | 98,9% | 99,3% |
| Deficiência registrada | Sim | 1.970.165 | 1,24% |  | 1,4% | 1,1% | 1,0% | 1,4% | 1,1% | 0,7% |
| Nome social | Não | 158.706.991 | 99,98% |  | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |
| Nome social | Sim | 38.472 | 0,02% | sim | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |

## Critérios e limites

- Ausência: cautela a partir de 5%; não usar a partir de 50%.
- Variação além do acaso: baixa, se for menor que 2 p.p.; alta, a partir de 5 p.p. Vale o grupo com maior variação em cada variável.
- Verificar repetição: V de Cramér a partir de 0,3 ou correlação a partir de 0,7 (positiva ou negativa).
- Os limites e grupos são critérios de trabalho. Outros agrupamentos podem mudar a variação e a repetição.
- Estar completo não garante que o dado esteja correto ou atualizado.
- A variação entre seções não mede a relação com o voto.
- Seções agregadas foram somadas à principal com base no cadastro do 1º turno. Transferências temporárias não foram consideradas.
