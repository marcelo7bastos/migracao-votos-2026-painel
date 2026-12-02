# Qualidade dos dados: transferencias

**Resultado: Pode usar**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_eleitor_tte/transf_temporaria_secao_2026.zip |
| Versão no TSE (Last-Modified) | Tue, 17 Nov 2026 09:32:13 GMT |
| Baixado em (UTC) | 2026-12-01T20:41:04+00:00 |
| SHA-256 registrado no download | 9059928a7de6ea431c5c7aa243efe4e1057faeff8e87a21b00a821f2d3148755 |
| Tamanho do ZIP | 23,0 MB |
| Analisado em | 2026-12-01T18:58:45 |
| Cada linha representa | um tipo de transferência entre duas seções, em um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | transf_temporaria_secao_2026.csv (1 CSV(s) no ZIP) |
| Linhas | 1.154.903 |
| Colunas | 17 |
| Base dos percentuais (linhas) | 1.154.903 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 14 | NR_TURNO, TP_TTE, TP_ABRANGENCIA_TTE, SG_UF_ORIGEM, CD_MUNICIPIO_ORIGEM, NM_MUNICIPIO_ORIGEM, NR_ZONA_ORIGEM, NR_SECAO_ORIGEM, SG_UF_DESTINO, CD_MUNICIPIO_DESTINO, NM_MUNICIPIO_DESTINO, NR_ZONA_DESTINO, NR_SECAO_DESTINO, QT_ELEITOR |
| Sem variação | 1 | AA_ELEICAO |
| Técnica | 2 | DT_GERACAO, HH_GERACAO |

## Conferências

**ERRO:** deveria ter zero casos. **ATENÇÃO:** precisa ser avaliado, mas não é necessariamente um erro.

| Conferência | Casos | Resultado |
|---|---|---|
| Diferença entre linhas do texto e registros lidos (pode vir de quebra de linha dentro de um campo) | 0 | OK |
| Chaves repetidas | 0 | OK |
| Linhas com a chave incompleta | 0 | OK |
| UFs ausentes no arquivo (27 e o exterior) | 0 | OK |
| Há dados dos turnos 1 e 2, e nenhum outro | 0 | OK |
| Quantidades inválidas, negativas ou iguais a zero | 0 | OK |
| Origem igual ao destino | 0 | OK |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 17/11/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 06:30:09 | Técnica |
| AA_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| TP_TTE | 0 | 0,00% | 0 | 8 |  | Acessibilidade | Pode usar |
| TP_ABRANGENCIA_TTE | 0 | 0,00% | 0 | 3 |  | Estadual | Pode usar |
| SG_UF_ORIGEM | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| CD_MUNICIPIO_ORIGEM | 0 | 0,00% | 0 | 5.660 |  | 00019 | Pode usar |
| NM_MUNICIPIO_ORIGEM | 0 | 0,00% | 0 | 5.379 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA_ORIGEM | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| NR_SECAO_ORIGEM | 0 | 0,00% | 0 | 1.981 |  | 1 | Pode usar |
| SG_UF_DESTINO | 0 | 0,00% | 0 | 27 |  | AC | Pode usar |
| CD_MUNICIPIO_DESTINO | 0 | 0,00% | 0 | 5.093 |  | 00019 | Pode usar |
| NM_MUNICIPIO_DESTINO | 0 | 0,00% | 0 | 4.857 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA_DESTINO | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| NR_SECAO_DESTINO | 0 | 0,00% | 0 | 1.136 |  | 1 | Pode usar |
| QT_ELEITOR | 0 | 0,00% | 0 | 34 |  | 1 | Pode usar |

## Observação

Mostra o deslocamento de eleitores, não a migração de votos. As seções serão comparadas com o cadastro em outra etapa.
