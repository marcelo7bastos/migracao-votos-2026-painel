# Linha de base B0: regra proporcional

Gerado em 01/12/2026 21:46 · 499.207 seções instaladas nos dois turnos

> B0 é uma **referência**, não uma estimativa da migração real. Ele supõe que ninguém troca Lula por Flávio, ou o contrário, e que quem votou no 1º turno não deixa de votar no 2º.

## Resultado

| Modelo | Teste | **Erro total** | Flávio Bolsonaro | Lula | Brancos | Nulos (com os técnicos) | Abstenções |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0: regra nacional | todas as seções | **3,505%** | 0,869 | 1,067 | 0,235 | 0,363 | 0,970 |
| B0 por UF (mesma regra em cada UF) | todas as seções | **3,328%** | 0,879 | 1,015 | 0,232 | 0,332 | 0,870 |
| B0: regra nacional | municípios fora do ajuste | **3,508%** | 0,870 | 1,068 | 0,235 | 0,363 | 0,971 |
| B0 por UF (mesma regra em cada UF) | municípios fora do ajuste | **4,314%** | 1,356 | 1,512 | 0,233 | 0,334 | 0,880 |

No teste por UF, estas UFs não tinham municípios fora da parte testada e usaram a matriz nacional do treino: DF (parte 3).

Valores por categoria em pontos percentuais do total de aptos. **Erro de referência para os próximos modelos: 3,508%** (B0 nacional, com municípios fora do ajuste).

## Matriz B0 (nacional)

| 1º turno → 2º turno | Flávio Bolsonaro | Lula | Brancos | Nulos (com os técnicos) | Abstenções |
|---|---:|---:|---:|---:|---:|
| Flávio Bolsonaro | 100,00% | 0,00% | 0,00% | 0,00% | 0,00% |
| Lula | 0,00% | 100,00% | 0,00% | 0,00% | 0,00% |
| Augusto Cury | 26,40% | 73,60% | 0,00% | 0,00% | 0,00% |
| Renan Santos | 26,40% | 73,60% | 0,00% | 0,00% | 0,00% |
| Ronaldo Caiado | 26,40% | 73,60% | 0,00% | 0,00% | 0,00% |
| Zema | 26,40% | 73,60% | 0,00% | 0,00% | 0,00% |
| Outros 6 candidatos | 26,40% | 73,60% | 0,00% | 0,00% | 0,00% |
| Brancos | 9,99% | 27,84% | 62,17% | 0,00% | 0,00% |
| Nulos (com os técnicos) | 6,83% | 19,05% | 0,00% | 74,12% | 0,00% |
| Abstenções | 2,33% | 6,51% | 0,00% | 0,00% | 91,16% |

## Conferências

| Conferência | Resultado | Detalhe |
|---|---:|---:|
| Em cada seção, as categorias do 1º turno somam os aptos | OK |  |
| Em cada seção, as categorias do 2º turno somam os aptos | OK |  |
| Totais iguais aos do notebook 04 e da API | OK |  |
| Aptos das seções instaladas iguais aos da API (sem as seções não instaladas) | OK |  |
| Origens do saldo iguais às do simulador de Sankey | OK |  |
| As origens somam o ganho de Lula e Flávio (14.098.232) | OK |  |

## Partes de municípios para os testes

| Parte | Municípios | Seções | Aptos no 2º turno |
|---|---:|---:|---:|
| 0 | 1.115 | 93.215 | 29.498.838 |
| 1 | 1.185 | 111.999 | 36.131.408 |
| 2 | 1.151 | 95.954 | 30.246.551 |
| 3 | 1.121 | 113.305 | 36.298.753 |
| 4 | 1.145 | 84.734 | 26.569.529 |

## Como comparar um modelo novo com B0

1. Usar as mesmas seções e as mesmas 5 partes de municípios (`partes_municipios.csv`).
2. Ajustar o modelo sem a parte testada e medir o erro nela, com a mesma fórmula.
3. Comparar com a linha "B0: regra nacional · municípios fora do ajuste".
4. Testar também em simulações com fluxos conhecidos: prever bem os totais do 2º turno não garante que os fluxos estejam certos.
