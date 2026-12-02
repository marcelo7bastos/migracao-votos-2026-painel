# Qualidade dos dados: comparecimento

**Resultado: Pode usar, com ressalvas**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao/perfil_comparecimento_abstencao_2026.zip |
| Versão no TSE (Last-Modified) | Fri, 27 Nov 2026 19:34:09 GMT |
| Baixado em (UTC) | 2026-12-01T23:56:56+00:00 |
| SHA-256 registrado no download | ff7d7fba60ddbf7faa1ee5b9324981fa844968f2441c5738354d14b1750ac0fd |
| Tamanho do ZIP | 450,5 MB |
| Analisado em | 2026-12-01T20:57:55 |
| Cada linha representa | uma combinação de características dos eleitores, em um município, uma zona e um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | perfil_comparecimento_abstencao_2026_BRASIL.csv (29 CSV(s) no ZIP) |
| Linhas | 22.121.816 |
| Colunas | 45 |
| Base dos percentuais (eleitores) | 317.490.926 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 28 | NR_TURNO, SG_UF, CD_MUNICIPIO, NM_MUNICIPIO, NR_ZONA, CD_GENERO, DS_GENERO, CD_ESTADO_CIVIL, DS_ESTADO_CIVIL, CD_FAIXA_ETARIA, DS_FAIXA_ETARIA, CD_GRAU_INSTRUCAO, DS_GRAU_INSTRUCAO, QT_APTOS, QT_COMPARECIMENTO, QT_ABSTENCAO, QT_COMPARECIMENTO_DEFICIENCIA, QT_ABSTENCAO_DEFICIENCIA, QT_COMPARECIMENTO_TTE, QT_ABSTENCAO_TTE, QT_COMPAREC_FACULTATIVO, QT_ABST_FACULTATIVO, QT_COMPAREC_OBRIGATORIO, QT_ABST_OBRIGATORIO, QT_COMPAREC_DEFIC_FACULTATIVO, QT_ABST_DEFIC_FACULTATIVO, QT_COMPAREC_DEFIC_OBRIGATORIO, QT_ABST_DEFIC_OBRIGATORIO |
| Não usar | 14 | CD_COR_RACA, DS_COR_RACA, CD_QUILOMBOLA, DS_QUILOMBOLA, CD_INTERPRETE_LIBRAS, DS_INTERPRETE_LIBRAS, CD_IDENTIDADE_GENERO, DS_IDENTIDADE_GENERO, CD_IDIOMA_INDIGENA, DS_IDIOMA_INDIGENA, CD_GRUPO_INDIGENA, DS_GRUPO_INDIGENA, CD_IDIOMA_QUILOMBOLA, DS_IDIOMA_QUILOMBOLA |
| Sem variação | 1 | ANO_ELEICAO |
| Técnica | 2 | DT_GERACAO, HH_GERACAO |

## Conferências

**ERRO:** deveria ter zero casos. **ATENÇÃO:** precisa ser avaliado, mas não é necessariamente um erro.

| Conferência | Casos | Resultado |
|---|---|---|
| Diferença entre linhas do texto e registros lidos (pode vir de quebra de linha dentro de um campo) | 0 | OK |
| UFs ausentes no arquivo (27 e o exterior) | 0 | OK |
| Há dados dos turnos 1 e 2, e nenhum outro | 0 | OK |
| Quantidades inválidas ou negativas | 0 | OK |
| Aptos diferente de comparecimento + abstenção | 0 | OK |
| Deficiência ou transferência temporária (TTE) maior que o total | 0 | OK |
| Comparecimento diferente de facultativo + obrigatório | 0 | OK |
| Abstenção diferente de facultativo + obrigatório | 0 | OK |
| Linhas sem eleitores aptos | 0 | OK |
| Chave territorial incompleta | 0 | OK |
| Linhas excedentes com a mesma combinação de características (devem ser somadas, não apagadas) | 28.126 | ATENÇÃO |
| Aptos com idade inválida (soma dos turnos) | 2.424 | ATENÇÃO |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 27/11/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 13:50:18 | Técnica |
| ANO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| SG_UF | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 5.757 |  | 00019 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 5.471 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| CD_GENERO | 46.672 | 0,01% | 0 | 3 | 0 | 2 | Pode usar |
| DS_GENERO | 46.672 | 0,01% | 0 | 3 | NÃO INFORMADO | FEMININO | Pode usar |
| CD_ESTADO_CIVIL | 65.970 | 0,02% | 0 | 6 | 0 | 1 | Pode usar |
| DS_ESTADO_CIVIL | 65.970 | 0,02% | 0 | 6 | NÃO INFORMADO | CASADO | Pode usar |
| CD_FAIXA_ETARIA | 2.424 | <0,01% | 0 | 23 | -3 | 1600 | Pode usar |
| DS_FAIXA_ETARIA | 2.424 | <0,01% | 0 | 23 | Inválido | 100 anos ou mais | Pode usar |
| CD_GRAU_INSTRUCAO | 39.988 | 0,01% | 0 | 9 | 0 | 1 | Pode usar |
| DS_GRAU_INSTRUCAO | 39.988 | 0,01% | 0 | 9 | NÃO INFORMADO | ANALFABETO | Pode usar |
| CD_COR_RACA | 252.009.312 | 79,38% | 0 | 6 | -1 | 1 | Não usar |
| DS_COR_RACA | 252.009.312 | 79,38% | 0 | 6 | NÃO INFORMADO | Amarela | Não usar |
| CD_QUILOMBOLA | 252.009.296 | 79,38% | 0 | 3 | -1 | 1 | Não usar |
| DS_QUILOMBOLA | 252.009.296 | 79,38% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_INTERPRETE_LIBRAS | 252.009.516 | 79,38% | 0 | 3 | -1 | 1 | Não usar |
| DS_INTERPRETE_LIBRAS | 252.009.516 | 79,38% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_IDENTIDADE_GENERO | 252.009.240 | 79,38% | 0 | 4 | -1 | 1 | Não usar |
| DS_IDENTIDADE_GENERO | 252.009.240 | 79,38% | 0 | 4 | NÃO INFORMADO | Cisgênero | Não usar |
| CD_IDIOMA_INDIGENA | 308.557.802 | 97,19% | 0 | 3 | -1 | 1 | Não usar |
| DS_IDIOMA_INDIGENA | 308.557.802 | 97,19% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| CD_GRUPO_INDIGENA | 316.916.616 | 99,82% | 0 | 305 | -1 | 1 | Não usar |
| DS_GRUPO_INDIGENA | 316.916.616 | 99,82% | 0 | 305 | Não informado | Aconã | Não usar |
| CD_IDIOMA_QUILOMBOLA | 308.711.440 | 97,23% | 0 | 3 | -1 | 1 | Não usar |
| DS_IDIOMA_QUILOMBOLA | 308.711.440 | 97,23% | 0 | 3 | NÃO INFORMADO | NÃO | Não usar |
| QT_APTOS | 0 | 0,00% | 0 | 2.818 |  | 1 | Pode usar |
| QT_COMPARECIMENTO | 0 | 0,00% | 0 | 2.610 |  | 0 | Pode usar |
| QT_ABSTENCAO | 0 | 0,00% | 0 | 895 |  | 0 | Pode usar |
| QT_COMPARECIMENTO_DEFICIENCIA | 0 | 0,00% | 0 | 145 |  | 0 | Pode usar |
| QT_ABSTENCAO_DEFICIENCIA | 0 | 0,00% | 0 | 92 |  | 0 | Pode usar |
| QT_COMPARECIMENTO_TTE | 0 | 0,00% | 0 | 80 |  | 0 | Pode usar |
| QT_ABSTENCAO_TTE | 0 | 0,00% | 0 | 11 |  | 0 | Pode usar |
| QT_COMPAREC_FACULTATIVO | 0 | 0,00% | 0 | 865 |  | 0 | Pode usar |
| QT_ABST_FACULTATIVO | 0 | 0,00% | 0 | 481 |  | 0 | Pode usar |
| QT_COMPAREC_OBRIGATORIO | 0 | 0,00% | 0 | 2.610 |  | 0 | Pode usar |
| QT_ABST_OBRIGATORIO | 0 | 0,00% | 0 | 893 |  | 0 | Pode usar |
| QT_COMPAREC_DEFIC_FACULTATIVO | 0 | 0,00% | 0 | 131 |  | 0 | Pode usar |
| QT_ABST_DEFIC_FACULTATIVO | 0 | 0,00% | 0 | 90 |  | 0 | Pode usar |
| QT_COMPAREC_DEFIC_OBRIGATORIO | 0 | 0,00% | 0 | 107 |  | 0 | Pode usar |
| QT_ABST_DEFIC_OBRIGATORIO | 0 | 0,00% | 0 | 36 |  | 0 | Pode usar |

## Onde a ausência é maior

Para cada coluna, até 5 UFs com o maior percentual.

| Coluna | UF | Ausentes | % ausente na UF |
|---|---|---|---|
| CD_GENERO | RJ | 15.504 | 0,06% |
| CD_GENERO | SP | 21.076 | 0,03% |
| CD_GENERO | MG | 7.966 | 0,02% |
| CD_GENERO | ES | 1.052 | 0,02% |
| CD_GENERO | PE | 644 | <0,01% |
| DS_GENERO | RJ | 15.504 | 0,06% |
| DS_GENERO | SP | 21.076 | 0,03% |
| DS_GENERO | MG | 7.966 | 0,02% |
| DS_GENERO | ES | 1.052 | 0,02% |
| DS_GENERO | PE | 644 | <0,01% |
| CD_ESTADO_CIVIL | RJ | 23.072 | 0,09% |
| CD_ESTADO_CIVIL | SP | 25.266 | 0,04% |
| CD_ESTADO_CIVIL | MG | 10.642 | 0,03% |
| CD_ESTADO_CIVIL | ES | 1.712 | 0,03% |
| CD_ESTADO_CIVIL | RS | 2.958 | 0,02% |
| DS_ESTADO_CIVIL | RJ | 23.072 | 0,09% |
| DS_ESTADO_CIVIL | SP | 25.266 | 0,04% |
| DS_ESTADO_CIVIL | MG | 10.642 | 0,03% |
| DS_ESTADO_CIVIL | ES | 1.712 | 0,03% |
| DS_ESTADO_CIVIL | RS | 2.958 | 0,02% |
| CD_FAIXA_ETARIA | AL | 132 | <0,01% |
| CD_FAIXA_ETARIA | RO | 66 | <0,01% |
| CD_FAIXA_ETARIA | RN | 102 | <0,01% |
| CD_FAIXA_ETARIA | PI | 102 | <0,01% |
| CD_FAIXA_ETARIA | MS | 76 | <0,01% |
| DS_FAIXA_ETARIA | AL | 132 | <0,01% |
| DS_FAIXA_ETARIA | RO | 66 | <0,01% |
| DS_FAIXA_ETARIA | RN | 102 | <0,01% |
| DS_FAIXA_ETARIA | PI | 102 | <0,01% |
| DS_FAIXA_ETARIA | MS | 76 | <0,01% |
| CD_GRAU_INSTRUCAO | RJ | 21.284 | 0,08% |
| CD_GRAU_INSTRUCAO | MG | 14.142 | 0,04% |
| CD_GRAU_INSTRUCAO | ES | 1.442 | 0,02% |
| CD_GRAU_INSTRUCAO | RS | 1.708 | 0,01% |
| CD_GRAU_INSTRUCAO | PE | 668 | <0,01% |
| DS_GRAU_INSTRUCAO | RJ | 21.284 | 0,08% |
| DS_GRAU_INSTRUCAO | MG | 14.142 | 0,04% |
| DS_GRAU_INSTRUCAO | ES | 1.442 | 0,02% |
| DS_GRAU_INSTRUCAO | RS | 1.708 | 0,01% |
| DS_GRAU_INSTRUCAO | PE | 668 | <0,01% |
| CD_COR_RACA | SP | 57.454.584 | 84,23% |
| CD_COR_RACA | RS | 14.309.212 | 83,91% |
| CD_COR_RACA | DF | 3.743.070 | 83,06% |
| CD_COR_RACA | RJ | 21.328.570 | 82,95% |
| CD_COR_RACA | PR | 14.212.526 | 82,54% |
| DS_COR_RACA | SP | 57.454.584 | 84,23% |
| DS_COR_RACA | RS | 14.309.212 | 83,91% |
| DS_COR_RACA | DF | 3.743.070 | 83,06% |
| DS_COR_RACA | RJ | 21.328.570 | 82,95% |
| DS_COR_RACA | PR | 14.212.526 | 82,54% |
| CD_QUILOMBOLA | SP | 57.454.578 | 84,23% |
| CD_QUILOMBOLA | RS | 14.309.216 | 83,91% |
| CD_QUILOMBOLA | DF | 3.743.068 | 83,06% |
| CD_QUILOMBOLA | RJ | 21.328.570 | 82,95% |
| CD_QUILOMBOLA | PR | 14.212.520 | 82,54% |
| DS_QUILOMBOLA | SP | 57.454.578 | 84,23% |
| DS_QUILOMBOLA | RS | 14.309.216 | 83,91% |
| DS_QUILOMBOLA | DF | 3.743.068 | 83,06% |
| DS_QUILOMBOLA | RJ | 21.328.570 | 82,95% |
| DS_QUILOMBOLA | PR | 14.212.520 | 82,54% |
| CD_INTERPRETE_LIBRAS | SP | 57.454.614 | 84,23% |
| CD_INTERPRETE_LIBRAS | RS | 14.309.222 | 83,91% |
| CD_INTERPRETE_LIBRAS | DF | 3.743.072 | 83,06% |
| CD_INTERPRETE_LIBRAS | RJ | 21.328.640 | 82,95% |
| CD_INTERPRETE_LIBRAS | PR | 14.212.526 | 82,54% |
| DS_INTERPRETE_LIBRAS | SP | 57.454.614 | 84,23% |
| DS_INTERPRETE_LIBRAS | RS | 14.309.222 | 83,91% |
| DS_INTERPRETE_LIBRAS | DF | 3.743.072 | 83,06% |
| DS_INTERPRETE_LIBRAS | RJ | 21.328.640 | 82,95% |
| DS_INTERPRETE_LIBRAS | PR | 14.212.526 | 82,54% |
| CD_IDENTIDADE_GENERO | SP | 57.454.560 | 84,23% |
| CD_IDENTIDADE_GENERO | RS | 14.309.212 | 83,91% |
| CD_IDENTIDADE_GENERO | DF | 3.743.070 | 83,06% |
| CD_IDENTIDADE_GENERO | RJ | 21.328.566 | 82,95% |
| CD_IDENTIDADE_GENERO | PR | 14.212.522 | 82,54% |
| DS_IDENTIDADE_GENERO | SP | 57.454.560 | 84,23% |
| DS_IDENTIDADE_GENERO | RS | 14.309.212 | 83,91% |
| DS_IDENTIDADE_GENERO | DF | 3.743.070 | 83,06% |
| DS_IDENTIDADE_GENERO | RJ | 21.328.566 | 82,95% |
| DS_IDENTIDADE_GENERO | PR | 14.212.522 | 82,54% |
| CD_IDIOMA_INDIGENA | MA | 10.208.492 | 98,41% |
| CD_IDIOMA_INDIGENA | MG | 32.164.216 | 98,20% |
| CD_IDIOMA_INDIGENA | PA | 12.304.442 | 98,19% |
| CD_IDIOMA_INDIGENA | AL | 4.790.622 | 98,10% |
| CD_IDIOMA_INDIGENA | ES | 5.863.308 | 98,03% |
| DS_IDIOMA_INDIGENA | MA | 10.208.492 | 98,41% |
| DS_IDIOMA_INDIGENA | MG | 32.164.216 | 98,20% |
| DS_IDIOMA_INDIGENA | PA | 12.304.442 | 98,19% |
| DS_IDIOMA_INDIGENA | AL | 4.790.622 | 98,10% |
| DS_IDIOMA_INDIGENA | ES | 5.863.308 | 98,03% |
| CD_GRUPO_INDIGENA | RJ | 25.708.886 | 99,98% |
| CD_GRUPO_INDIGENA | SP | 68.193.468 | 99,98% |
| CD_GRUPO_INDIGENA | SE | 3.479.410 | 99,98% |
| CD_GRUPO_INDIGENA | GO | 10.158.932 | 99,97% |
| CD_GRUPO_INDIGENA | PI | 5.414.584 | 99,97% |
| DS_GRUPO_INDIGENA | RJ | 25.708.886 | 99,98% |
| DS_GRUPO_INDIGENA | SP | 68.193.468 | 99,98% |
| DS_GRUPO_INDIGENA | SE | 3.479.410 | 99,98% |
| DS_GRUPO_INDIGENA | GO | 10.158.932 | 99,97% |
| DS_GRUPO_INDIGENA | PI | 5.414.584 | 99,97% |
| CD_IDIOMA_QUILOMBOLA | AC | 1.214.796 | 98,86% |
| CD_IDIOMA_QUILOMBOLA | RO | 2.489.502 | 98,24% |
| CD_IDIOMA_QUILOMBOLA | MT | 5.178.616 | 98,15% |
| CD_IDIOMA_QUILOMBOLA | AL | 4.792.058 | 98,13% |
| CD_IDIOMA_QUILOMBOLA | PA | 12.291.576 | 98,09% |
| DS_IDIOMA_QUILOMBOLA | AC | 1.214.796 | 98,86% |
| DS_IDIOMA_QUILOMBOLA | RO | 2.489.502 | 98,24% |
| DS_IDIOMA_QUILOMBOLA | MT | 5.178.616 | 98,15% |
| DS_IDIOMA_QUILOMBOLA | AL | 4.792.058 | 98,13% |
| DS_IDIOMA_QUILOMBOLA | PA | 12.291.576 | 98,09% |

## Raça/cor informada, por idade

Se os percentuais mudam muito com a idade, a ausência não é aleatória, e usar só quem informou pode distorcer os resultados.

| Idade | Eleitores | Com raça/cor | % com raça/cor | % de todos os eleitores | % dos que têm raça/cor |
|---|---|---|---|---|---|
| 16-17 | 3.268.488 | 3.268.488 | 100,00% | 1,03% | 4,99% |
| 18-24 | 35.176.506 | 21.265.364 | 60,45% | 11,08% | 32,48% |
| 25-44 | 122.851.338 | 19.512.280 | 15,88% | 38,69% | 29,80% |
| 45-59 | 81.277.096 | 12.232.388 | 15,05% | 25,60% | 18,68% |
| 60-69 | 40.411.244 | 6.229.058 | 15,41% | 12,73% | 9,51% |
| 70+ | 34.503.830 | 2.973.870 | 8,62% | 10,87% | 4,54% |
| inválida | 2.424 | 166 | 6,85% | <0,01% | <0,01% |

## Observação

Mostra quem compareceu ou se absteve, mas só até município e zona, não por seção, e não mostra o voto. Os percentuais **somam os aptos dos dois turnos**, se houver dados de ambos. Só foi analisado o CSV `_BRASIL`. A comparação com os totais oficiais e entre os turnos será feita em outra etapa. Nas colunas de grupo indígena e idiomas, `-1` foi contado como ausência, mas pode significar que a pergunta não se aplica.
