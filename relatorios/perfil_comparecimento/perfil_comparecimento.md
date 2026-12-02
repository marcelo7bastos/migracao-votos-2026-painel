# 09 · Perfil de quem compareceu em cada seção (IPF)

Gerado em 02/12/2026 00:44 pelo notebook `09_perfil_comparecimento.ipynb` · universo: critério da origem · **sem votos em candidatos**

## Testes sintéticos (§0)

| Teste sintético | Resultado | Detalhe |
|---|---:|---:|
| Verdade sem interação: IPF recupera as células (erro máx. < 1e-5 pessoa) | OK | 2.28e-09 |
| IPF converge e reproduz as margens de seção e de grupo | OK | {'iteracoes': 16, 'erro_max_secao': 8.144496632667142e-09, 'erro_max_grupo': 1.71024794326 |
| 0 <= comparecimento <= cadastro em todas as células | OK |  |
| Semente só por grupo (forma produto) = semente constante (solução única) | OK | 7.07e-10 |
| Grupo em que ninguém compareceu fica com zero em todas as seções | OK |  |
| Grupo em que todos compareceram fica com abstenção zero | OK |  |
| Com interação seção × grupo: IPF erra menos que taxa da seção e que taxa do grupo (média de 30 zonas) | OK | IPF 0.0671, seção 0.1634, grupo 0.1274 |
| Semente igual à verdade é preservada pelo IPF (erro ~ 0) | OK | 2.13e-14 |
| Semente com a interação verdadeira erra menos que a proporcional | OK |  |
| Margens inviáveis: o diagnóstico acusa falta de convergência | OK | {'iteracoes': 300, 'erro_max_secao': 190.0, 'erro_max_grupo': 28.988833223532197, 'converg |
| Harmonização: soma das seções = total da zona e 0 <= Cs <= Ns | OK |  |
| Ajuste da relação grupo × taxa local recupera a e b conhecidos | OK | [0.5 1.  1.6] |

## Relação grupo × taxa local usada na inicialização estatística (§1)

| Turno | Grupo (8 maiores) | Aptos | b (inclinação) | a |
|---|---:|---:|---:|---:|
| 1 | Feminino · 25-34 · 3. Médio completo · Solteiro | 6.566.308 | 1,00 | 0,09 |
| 1 | Masculino · 25-34 · 3. Médio completo · Solteiro | 5.711.748 | 0,93 | 0,03 |
| 1 | Masculino · 45-59 · 1. Sem fundamental completo · Solteiro | 5.256.586 | 0,84 | 0,35 |
| 1 | Masculino · 25-34 · 2. Fundamental completo · Solteiro | 5.129.571 | 0,97 | -0,28 |
| 1 | Masculino · 18-24 · 2. Fundamental completo · Solteiro | 4.575.391 | 1,21 | -0,58 |
| 1 | Feminino · 25-34 · 2. Fundamental completo · Solteiro | 4.574.170 | 1,14 | -0,22 |
| 1 | Feminino · 18-24 · 2. Fundamental completo · Solteiro | 4.412.019 | 1,28 | -0,30 |
| 1 | Feminino · 35-44 · 3. Médio completo · Solteiro | 4.242.946 | 1,16 | 0,15 |
| 1 | **média ponderada de b** |  | 1,10 |  |
| 2 | Feminino · 25-34 · 3. Médio completo · Solteiro | 6.566.308 | 0,93 | 0,16 |
| 2 | Masculino · 25-34 · 3. Médio completo · Solteiro | 5.711.748 | 0,93 | -0,02 |
| 2 | Masculino · 45-59 · 1. Sem fundamental completo · Solteiro | 5.256.586 | 0,86 | 0,38 |
| 2 | Masculino · 25-34 · 2. Fundamental completo · Solteiro | 5.129.571 | 0,97 | -0,34 |
| 2 | Masculino · 18-24 · 2. Fundamental completo · Solteiro | 4.575.391 | 1,14 | -0,60 |
| 2 | Feminino · 25-34 · 2. Fundamental completo · Solteiro | 4.574.170 | 1,04 | -0,15 |
| 2 | Feminino · 18-24 · 2. Fundamental completo · Solteiro | 4.412.019 | 1,21 | -0,30 |
| 2 | Feminino · 35-44 · 3. Médio completo · Solteiro | 4.242.946 | 1,04 | 0,28 |
| 2 | **média ponderada de b** |  | 1,02 |  |

## Validação com verdade conhecida: zonas como pseudo-seções (§2)

| Turno | Método | Erro por célula zona × grupo (Σ|est. − verd.| / Σ verd.) | Erro zona × faixa etária (mesma fórmula) |
|---|---:|---:|---:|
| 1 | I1 | 1,528% | 0,769% |
| 1 | I3 | 1,535% | 0,769% |
| 1 | taxa da zona | 10,914% | 9,696% |
| 1 | taxa do grupo no município | 1,828% | 1,231% |
| 1 | _(725 zonas em 190 municípios; I1 convergiu: True; I3: True)_ |  |  |
| 2 | I1 | 1,432% | 0,730% |
| 2 | I3 | 1,429% | 0,725% |
| 2 | taxa da zona | 9,472% | 8,411% |
| 2 | taxa do grupo no município | 1,673% | 1,109% |
| 2 | _(725 zonas em 190 municípios; I1 convergiu: True; I3: True)_ |  |  |

Redução do erro por célula da I3 em relação à I1: 1º turno -0,5%, 2º turno 0,2%. Critério definido antes (≥ 5% nos dois turnos) → **estimativa principal: I1**.

## Simulação sobre cadastros reais, com interação conhecida dentro da zona (§2b)

| Intensidade da interação γ | IPF (I1): erro por célula | IPF (I1): erro por seção × faixa etária | Taxa da seção: erro por célula |
|---|---:|---:|---:|
| 0,00 | 0,00% | 0,00% | 12,60% |
| 0,25 | 2,37% | 2,36% | 12,94% |
| 0,50 | 4,77% | 4,75% | 13,82% |
| 1,00 | 9,27% | 9,22% | 16,41% |

## Conferências e aceite (§3, §4, §6)

| Conferência | Seção | Itens | Diferentes | Resultado |
|---|---:|---:|---:|---:|
| Capacidade 0 ≤ c ≤ N em todas as células (I1 e I3) | §3 | 74.826.026 | 0 | OK |
| Aptos por zona e grupo: cadastro somado = base de comparecimento | §3 | 56 | 0 | OK |
| Grupos da base de comparecimento sem célula no cadastro | §3 | 56 | 0 | OK |
| Brasil: zonas-turno sem convergência (I1, erro ≥ 0,001) | §3 | 12.212 | 0 | OK |
| Brasil: zonas-turno sem convergência (I3, erro ≥ 0,001) | §3 | 12.212 | 0 | OK |
| Exterior: zonas-turno sem convergência (I1) | §3 | 372 | 0 | OK |
| Seções com comparecimento na origem acima do cadastro (limitadas) | §3 | 997.718 | 0 | OK |
| Mínimo implícito ≥ mínimo da programação linear (seção + zona × 4) | §6 | 1 | 0 | OK |
| Máximo implícito ≥ mínimo garantido e mínimo implícito ≤ máximo garantido | §6 | 1 | 0 | OK |

Convergência da estimativa principal no Brasil: 100,000% das zonas-turno → **aceito**. O exterior é estrato separado.

## Perfil por faixa etária e sensibilidade (§5)

| Faixa etária | Aptos | Compareceu 1º t. | Taxa 1º t. | Compareceu 2º t. | Taxa 2º t. | Variação (p.p.) |
|---|---:|---:|---:|---:|---:|---:|
| (sem informação) | 1.209 | 681 | 56,33% | 742 | 61,37% | 5,05 |
| 16-17 | 1.631.813 | 1.425.749 | 87,37% | 1.437.224 | 88,08% | 0,70 |
| 18-24 | 17.491.115 | 13.487.898 | 77,11% | 13.607.744 | 77,80% | 0,69 |
| 25-34 | 29.991.729 | 23.174.488 | 77,27% | 23.477.757 | 78,28% | 1,01 |
| 35-44 | 31.017.380 | 25.603.853 | 82,55% | 25.973.243 | 83,74% | 1,19 |
| 45-59 | 40.364.382 | 34.931.805 | 86,54% | 35.428.013 | 87,77% | 1,23 |
| 60-69 | 20.115.255 | 17.552.345 | 87,26% | 17.877.821 | 88,88% | 1,62 |
| 70+ | 17.213.704 | 8.755.074 | 50,86% | 10.049.990 | 58,38% | 7,52 |

| Medida (Brasil, sem exterior) | 1º turno | 2º turno |
|---|---:|---:|
| Diferença I1 × I3 por célula seção × grupo (Σ|dif.| / comparecimento) | 0,66% | 0,45% |
| Diferença I1 × I3 por seção × faixa etária | 0,34% | 0,24% |
| Diferença na variação entre turnos, por seção × faixa etária (Σ|dif.| / Σ|variação|) | 5,23% |  |

## Limites de identificação por seção × faixa etária (§5b)

| Turno | Faixa etária | Estimado (soma) | Soma dos limites inferiores | Soma dos limites superiores | Largura média relativa |
|---|---:|---:|---:|---:|---:|
| 1 | (sem informação) | 681 | 0 | 815 | 119,7% |
| 1 | 16-17 | 1.425.749 | 52.128 | 1.631.650 | 110,8% |
| 1 | 18-24 | 13.487.898 | 1.877.175 | 17.490.325 | 115,8% |
| 1 | 25-34 | 23.174.488 | 5.356.582 | 29.991.582 | 106,3% |
| 1 | 35-44 | 25.603.853 | 5.883.556 | 31.017.368 | 98,2% |
| 1 | 45-59 | 34.931.805 | 11.058.585 | 40.364.279 | 83,9% |
| 1 | 60-69 | 17.552.345 | 645.691 | 20.115.255 | 110,9% |
| 1 | 70+ | 8.755.074 | 564.540 | 17.210.727 | 190,1% |
| 2 | (sem informação) | 742 | 0 | 863 | 116,3% |
| 2 | 16-17 | 1.437.224 | 50.889 | 1.631.655 | 110,0% |
| 2 | 18-24 | 13.607.744 | 2.028.237 | 17.490.219 | 113,6% |
| 2 | 25-34 | 23.477.757 | 6.297.388 | 29.991.385 | 100,9% |
| 2 | 35-44 | 25.973.243 | 7.070.505 | 31.017.352 | 92,2% |
| 2 | 45-59 | 35.428.013 | 13.145.580 | 40.364.290 | 76,8% |
| 2 | 60-69 | 17.877.821 | 1.146.188 | 20.115.252 | 106,1% |
| 2 | 70+ | 10.049.990 | 1.014.761 | 17.212.243 | 161,2% |

Limites externos condicionados às margens adotadas; a margem de seção contém a parte estimada na etapa 08.

## Resíduos de convergência por zona e turno (§4)

| Turno | Zonas | Mediana do erro máx. de margem | Percentil 99 | Máximo |
|---|---:|---:|---:|---:|
| 1 | 6.292 | 5.6e-08 | 0.00028 | 0.00097 |
| 2 | 6.292 | 3.5e-08 | 0.00024 | 0.00099 |

Detalhe em `dados.tratados/09_perfil/residuos_zona.parquet` (erro máximo de margem por zona, I1 e I3).

## Compatibilidade com os limites da etapa 07 (§6)

| Medida implícita nas células (Brasil + exterior) | I1 | I3 |
|---|---:|---:|
| Mínimo de quem votou só no 1º turno: Σ max(0, c1 − c2) | 1.129.602 | 1.139.238 |
| Mínimo de quem votou só no 2º turno: Σ max(0, c2 − c1) | 4.090.810 | 4.100.446 |
| Máximo de quem votou só no 1º turno: Σ min(c1, N − c2) | 28.633.436 | 28.601.197 |

| Limite da etapa 07 | Valor |
|---|---:|
| mín. só por seção (intervalo dos transferidos) | 515.855 |
| mín. zona × 4 agrupadas | 841.418 |
| mín. programação linear (seção + zona × 4) | 854.204 |
| mín. Parte A, 11 colunas (garantido) | 1.853.910 |
| máx. Parte A, 11 colunas (garantido) | 25.931.252 |

## Diagnóstico por UF e turno (§4)

| UF | Turno | Células | Seções | Zonas | Zonas harmon. | Eleitores harmon. | Iter. I1 | Iter. I3 | Zonas não conv. I1 | Erro máx. de margem I1 (eleitores) | Σ|I1 − I3| (eleitores) | Tempo (segundos) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AC | 1 | 153.267 | 2.270 | 23 | 1 | 1 | 9 | 10 | 0 | 0.00046 | 3.065 | 0 |
| AC | 2 | 153.267 | 2.270 | 23 | 0 | 0 | 9 | 11 | 0 | 0.00082 | 2.768 | 0 |
| AL | 1 | 505.005 | 7.097 | 107 | 3 | 3 | 16 | 127 | 0 | 0.00068 | 10.134 | 3 |
| AL | 2 | 505.005 | 7.097 | 107 | 4 | 4 | 15 | 41 | 0 | 0.00069 | 6.743 | 1 |
| AM | 1 | 563.073 | 8.155 | 74 | 4 | 5 | 10 | 14 | 0 | 0.00082 | 12.894 | 1 |
| AM | 2 | 563.073 | 8.155 | 74 | 7 | 11 | 10 | 17 | 0 | 0.00073 | 10.476 | 1 |
| AP | 1 | 127.716 | 1.911 | 18 | 1 | 6 | 9 | 12 | 0 | 0.00052 | 2.510 | 0 |
| AP | 2 | 127.716 | 1.911 | 18 | 0 | 0 | 9 | 12 | 0 | 0.00039 | 2.386 | 0 |
| BA | 1 | 2.494.912 | 35.457 | 450 | 2 | 13 | 13 | 43 | 0 | 0.00052 | 51.416 | 6 |
| BA | 2 | 2.494.912 | 35.457 | 450 | 3 | 3 | 12 | 30 | 0 | 0.00058 | 32.559 | 4 |
| CE | 1 | 1.641.569 | 23.754 | 205 | 4 | 5 | 10 | 14 | 0 | 0.00049 | 28.942 | 2 |
| CE | 2 | 1.641.569 | 23.754 | 205 | 2 | 3 | 9 | 13 | 0 | 0.00039 | 19.221 | 2 |
| DF | 1 | 526.411 | 6.961 | 19 | 2 | 2 | 13 | 11 | 0 | 0.00061 | 9.968 | 0 |
| DF | 2 | 526.411 | 6.961 | 19 | 2 | 2 | 13 | 10 | 0 | 0.00045 | 7.116 | 0 |
| ES | 1 | 746.539 | 9.828 | 85 | 0 | 0 | 14 | 49 | 0 | 0.00046 | 16.457 | 2 |
| ES | 2 | 746.539 | 9.828 | 85 | 1 | 1 | 13 | 11 | 0 | 0.00063 | 11.388 | 1 |
| GO | 1 | 1.271.965 | 15.676 | 259 | 7 | 85 | 11 | 28 | 0 | 0.00074 | 25.982 | 2 |
| GO | 2 | 1.271.965 | 15.676 | 259 | 7 | 28 | 11 | 22 | 0 | 0.00046 | 18.115 | 2 |
| MA | 1 | 1.140.704 | 18.051 | 223 | 3 | 3 | 12 | 52 | 0 | 0.00051 | 23.901 | 3 |
| MA | 2 | 1.140.704 | 18.051 | 223 | 3 | 3 | 10 | 18 | 0 | 0.00062 | 17.340 | 1 |
| MG | 1 | 3.976.999 | 52.048 | 898 | 19 | 28 | 23 | 59 | 0 | 0.00093 | 89.288 | 13 |
| MG | 2 | 3.976.999 | 52.048 | 898 | 14 | 21 | 22 | 183 | 0 | 0.00099 | 60.870 | 33 |
| MS | 1 | 557.276 | 7.095 | 88 | 1 | 1 | 12 | 51 | 0 | 0.00087 | 12.260 | 1 |
| MS | 2 | 557.276 | 7.095 | 88 | 1 | 1 | 12 | 12 | 0 | 0.00053 | 7.882 | 1 |
| MT | 1 | 665.212 | 8.282 | 147 | 0 | 0 | 12 | 30 | 0 | 0.00075 | 14.117 | 1 |
| MT | 2 | 665.212 | 8.282 | 147 | 1 | 1 | 11 | 23 | 0 | 0.00051 | 9.612 | 1 |
| PA | 1 | 1.408.085 | 20.817 | 160 | 14 | 39 | 10 | 35 | 0 | 0.00074 | 31.922 | 2 |
| PA | 2 | 1.408.085 | 20.817 | 160 | 10 | 31 | 9 | 29 | 0 | 0.00092 | 23.653 | 2 |
| PB | 1 | 777.023 | 10.690 | 230 | 0 | 0 | 12 | 57 | 0 | 0.00076 | 13.020 | 2 |
| PB | 2 | 777.023 | 10.690 | 230 | 1 | 1 | 12 | 40 | 0 | 0.00072 | 8.774 | 2 |
| PE | 1 | 1.597.954 | 21.377 | 209 | 1 | 1 | 11 | 35 | 0 | 0.00059 | 30.817 | 3 |
| PE | 2 | 1.597.954 | 21.377 | 209 | 4 | 4 | 10 | 33 | 0 | 0.00068 | 19.492 | 3 |
| PI | 1 | 651.116 | 10.208 | 230 | 0 | 0 | 13 | 43 | 0 | 0.00075 | 11.819 | 1 |
| PI | 2 | 651.116 | 10.208 | 230 | 2 | 3 | 12 | 12 | 0 | 0.00053 | 8.751 | 1 |
| PR | 1 | 2.161.899 | 27.139 | 421 | 4 | 34 | 12 | 18 | 0 | 0.00058 | 44.776 | 3 |
| PR | 2 | 2.161.899 | 27.139 | 421 | 2 | 2 | 12 | 48 | 0 | 0.00074 | 30.399 | 5 |
| RJ | 1 | 2.876.506 | 37.675 | 183 | 3 | 4 | 14 | 506 | 0 | 0.00051 | 87.454 | 59 |
| RJ | 2 | 2.876.506 | 37.675 | 183 | 2 | 4 | 13 | 365 | 0 | 0.00064 | 64.421 | 42 |
| RN | 1 | 599.195 | 8.113 | 172 | 0 | 0 | 11 | 39 | 0 | 0.00072 | 10.897 | 1 |
| RN | 2 | 599.195 | 8.113 | 172 | 0 | 0 | 11 | 17 | 0 | 0.00059 | 7.013 | 1 |
| RO | 1 | 353.870 | 4.693 | 56 | 0 | 0 | 8 | 16 | 0 | 0.00024 | 6.993 | 0 |
| RO | 2 | 353.870 | 4.693 | 56 | 1 | 2 | 8 | 20 | 0 | 0.00031 | 5.030 | 0 |
| RR | 1 | 102.831 | 1.514 | 16 | 0 | 0 | 8 | 16 | 0 | 0.00039 | 1.996 | 0 |
| RR | 2 | 102.831 | 1.514 | 16 | 0 | 0 | 8 | 19 | 0 | 0.00035 | 1.704 | 0 |
| RS | 1 | 2.130.570 | 27.517 | 522 | 2 | 2 | 15 | 16 | 0 | 0.00081 | 44.517 | 3 |
| RS | 2 | 2.130.570 | 27.517 | 522 | 1 | 3 | 15 | 301 | 0 | 0.0005 | 31.765 | 27 |
| SC | 1 | 1.388.170 | 17.304 | 315 | 3 | 3 | 12 | 38 | 0 | 0.00069 | 28.728 | 3 |
| SC | 2 | 1.388.170 | 17.304 | 315 | 0 | 0 | 11 | 14 | 0 | 0.00095 | 19.706 | 1 |
| SE | 1 | 385.175 | 5.908 | 77 | 1 | 1 | 15 | 14 | 0 | 0.00051 | 7.095 | 0 |
| SE | 2 | 385.175 | 5.908 | 77 | 0 | 0 | 14 | 14 | 0 | 0.0005 | 4.609 | 0 |
| SP | 1 | 8.180.405 | 103.594 | 779 | 17 | 111 | 20 | 200 | 0 | 0.00097 | 202.276 | 71 |
| SP | 2 | 8.180.405 | 103.594 | 779 | 10 | 11 | 20 | 116 | 0 | 0.00085 | 142.218 | 45 |
| TO | 1 | 313.208 | 4.374 | 140 | 0 | 0 | 13 | 20 | 0 | 0.00067 | 5.121 | 0 |
| TO | 2 | 313.208 | 4.374 | 140 | 0 | 0 | 15 | 28 | 0 | 0.00055 | 3.873 | 1 |
| ZZ | 1 | 116.358 | 1.351 | 186 | 56 | 640 | 9 | 35 | 0 | 0.00035 | 9.037 | 0 |
| ZZ | 2 | 116.358 | 1.351 | 186 | 69 | 1.646 | 8 | 25 | 0 | 0.00077 | 7.261 | 0 |

## Arquivos

- `dados.tratados/09_perfil/perfil_<UF>.parquet`: por célula seção × grupo (`gid`), cadastro `n` e comparecimento estimado `c1_prop`, `c2_prop` (I1) e `c1_est`, `c2_est` (I3).
- `dados.tratados/09_perfil/grupos.parquet`: tradução de `gid` para gênero, idade, escolaridade e estado civil.
- `dados.tratados/09_perfil/diagnostico_ipf.parquet`: diagnóstico por UF e turno.
- `dados.tratados/09_perfil/residuos_zona.parquet`: erro máximo de margem por zona e turno (I1 e I3).

## Limites

- O comparecimento por célula é **estimado** sob a hipótese do modelo (sem interação de terceira ordem seção × grupo × situação, além da semente). Somado por zona e grupo, reproduz o **observado**; somado por seção, reproduz a **margem harmonizada**, que contém a parte estimada na etapa 08 (transferidos).
- Com cerca de 1,5 eleitor por célula na seção mediana, as estimativas por célula devem ser lidas somadas.
- O IPF por turno **não** identifica quem compareceu nos dois turnos (etapa 10).
- O comparecimento por seção na origem contém a distribuição estimada dos transferidos (etapa 08).

## Versões

- python: 3.12.4
- duckdb: 2.0.1
- numpy: 2.5.5
- scipy: 1.18.1
- ipf09.py (sha256): 5feb786bcf43b9c3
