# Mínimos de quem deixou e de quem passou a votar

**Escopo:** Brasil e exterior · gerado em 01/12/2026 23:40 · **sem votos em candidatos**

> São **limites**, não estimativas. A movimentação real está entre o mínimo e o máximo. Os resultados devem ser divulgados agregados.

## Parte A · Mínimos por divisão

| Divisão | Células | Células com aptos diferentes | Pelo menos deixaram de votar | Pelo menos passaram a votar |
|---|---:|---:|---:|---:|
| Município e zona | 6.292 | 0 | 381.740 | 3.342.948 |
| Seção (aproximado) | 499.207 | 55.722 | 662.709 | 3.622.948 |
| Zona × 4 variáveis agrupadas | 990.605 | 0 | 841.418 | 3.802.626 |
| Zona × 4 variáveis originais | 4.337.215 | 0 | 1.325.618 | 4.286.826 |
| Zona × 4 originais + raça/cor | 8.797.194 | 0 | 1.746.256 | 4.707.464 |
| Zona × 11 colunas de perfil | 11.046.845 | 0 | 1.853.910 | 4.815.118 |

Na seção, os aptos mudam entre os turnos por causa das transferências. Por isso, o mínimo por seção é aproximado.

## Parte B · Programação linear (seção + zona × 4 variáveis agrupadas)

**Pessoas que votaram no 1º turno e não votaram no 2º**

| Medida | Pessoas |
|---|---:|
| Mínimo só pelas seções (com intervalo dos transferidos) | 515.855 |
| Mínimo só por zona × 4 variáveis agrupadas | 841.418 |
| **Mínimo combinado (programação linear, arredondado para cima em cada zona)** | **854.204** |
| **Máximo combinado (programação linear, arredondado para baixo em cada zona)** | **28.753.583** |
| Saldo do comparecimento (base de comparecimento) | 2.961.208 |
| Pelo menos passaram a votar (mínimo combinado + saldo) | 3.815.412 |

## Conferências

| Conferência | Resultado | Detalhe |
|---|---:|---:|
| Teste com 300 zonas simuladas | OK |  |
| Divisões da parte A com os mesmos aptos nos dois turnos (exceto seção) | OK |  |
| Cadastro por seção igual à base de comparecimento, por zona e grupo | OK | 0 |
| Mínimo combinado ≥ mínimo de cada divisão separada, em cada zona | OK |  |
| Mínimo ≤ máximo, em cada zona | OK |  |
| Zonas com solução fracionária (limites arredondados de forma conservadora) | OK | 0 |
| Zonas com folga (dados que não fecham) | ATENÇÃO | 70 de 6.292; folga total 2.294 |

## Por UF

| UF | Mínimo combinado | Máximo combinado | Mínimo só seções | Mínimo só grupos | Saldo |
|---|---:|---:|---:|---:|---:|
| AC | 36.092 | 156.395 | 29.473 | 36.090 | -34.628 |
| AL | 29.479 | 461.794 | 19.311 | 29.285 | 13.182 |
| AM | 61.121 | 600.718 | 42.352 | 60.942 | -42.546 |
| AP | 46.884 | 143.823 | 42.618 | 46.882 | -46.512 |
| BA | 28.995 | 1.872.219 | 9.125 | 28.537 | 368.283 |
| CE | 33.488 | 964.201 | 19.391 | 32.668 | 114.364 |
| DF | 1.931 | 386.512 | 1.526 | 1.559 | 36.246 |
| ES | 6.554 | 552.128 | 3.166 | 5.922 | 57.082 |
| GO | 24.651 | 1.008.091 | 12.214 | 23.513 | 75.924 |
| MA | 91.087 | 1.045.406 | 64.006 | 90.530 | -32.511 |
| MG | 47.281 | 3.089.732 | 13.843 | 46.145 | 407.265 |
| MS | 7.187 | 415.423 | 3.188 | 7.065 | 53.199 |
| MT | 15.132 | 541.164 | 7.956 | 14.907 | 33.094 |
| PA | 125.367 | 1.253.127 | 100.188 | 124.629 | -76.630 |
| PB | 19.263 | 487.407 | 5.262 | 19.149 | 59.631 |
| PE | 11.304 | 1.057.270 | 3.529 | 11.005 | 215.624 |
| PI | 39.321 | 458.336 | 21.732 | 39.320 | -964 |
| PR | 19.013 | 1.500.055 | 6.381 | 18.355 | 217.934 |
| RJ | 52.939 | 2.431.996 | 34.103 | 52.289 | 217.706 |
| RN | 13.689 | 414.002 | 4.867 | 13.582 | 61.773 |
| RO | 13.616 | 271.478 | 7.956 | 13.559 | -2.629 |
| RR | 24.536 | 92.129 | 22.238 | 24.527 | -24.185 |
| RS | 21.406 | 1.517.581 | 6.019 | 21.187 | 187.058 |
| SC | 14.371 | 942.148 | 3.991 | 14.144 | 114.192 |
| SE | 8.769 | 261.757 | 3.412 | 8.607 | 27.664 |
| SP | 37.068 | 6.300.463 | 14.290 | 33.382 | 931.476 |
| TO | 21.138 | 223.790 | 13.253 | 21.138 | -10.451 |
| ZZ | 2.522 | 304.438 | 465 | 2.500 | 40.567 |

## Como foi calculado

- **Parte A:** em cada célula, a queda (ou o aumento) do comparecimento é um mínimo garantido. As células são somadas separadamente para quedas e aumentos.
- **Parte B:** em cada município e zona, as incógnitas são as pessoas de cada seção e grupo que votaram nos dois turnos, só no 1º ou só no 2º. As restrições são o cadastro de cada célula, o comparecimento de cada grupo (base de comparecimento) e um intervalo para o comparecimento de cada seção (oficial, ± transferidos). O resolvedor (HiGHS, pelo `scipy`) encontra o menor e o maior total de quem votou só no 1º turno.
- O método foi testado em 300 zonas simuladas com resposta conhecida.
- Arredondamento: a programação linear aceita frações. Em cada zona, o mínimo é arredondado para cima e o máximo para baixo (tolerância de 0,000001) antes de somar, o que mantém os limites válidos para pessoas inteiras.
- Folgas: quando um grupo não fecha com as seções, a diferença entra como folga penalizada, e o limite daquela zona fica aproximado.

## Limites

- O cadastro é de julho, e a base de comparecimento conta os transferidos na origem. A seção usa um intervalo para isso, o que deixa o limite mais largo, mas correto.
- A divisão da parte B usa as 4 variáveis agrupadas. As categorias originais e outras colunas podem aumentar o mínimo, mas tornam o cálculo mais pesado.
- Mínimos e máximos são sobre **comparecimento**, não sobre voto em candidato.
