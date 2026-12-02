# Qualidade dos dados: votos

**Resultado: Pode usar**

> O resultado considera só este arquivo. Ele não garante que os dados estejam corretos, atualizados ou sem viés. A ligação com outras bases será avaliada depois.

## Identificação

| Item | Valor |
|---|---|
| Origem | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip |
| Versão no TSE (Last-Modified) | Mon, 26 Oct 2026 17:42:32 GMT |
| Baixado em (UTC) | 2026-12-01T20:39:46+00:00 |
| SHA-256 registrado no download | c928321f63f2d095706fca73d4607c048d2ada23bda6876455d6911aaf1bc9c1 |
| Tamanho do ZIP | 241,9 MB |
| Analisado em | 2026-12-01T18:58:06 |
| Cada linha representa | uma opção de voto, em uma seção e um turno |

## Estrutura

| Item | Valor |
|---|---|
| CSV analisado | votacao_secao_2026_BR.csv (1 CSV(s) no ZIP) |
| Linhas | 5.731.614 |
| Colunas | 26 |
| Base dos percentuais (linhas) | 5.731.614 |

## O que pode ser usado

Classificação pela completude e pela variação, sem avaliar a utilidade da coluna nos modelos.

| Classificação | Quantidade | Colunas |
|---|---|---|
| Pode usar | 15 | NR_TURNO, CD_ELEICAO, DT_ELEICAO, SG_UF, CD_MUNICIPIO, NM_MUNICIPIO, NR_ZONA, NR_SECAO, NR_VOTAVEL, NM_VOTAVEL, QT_VOTOS, NR_LOCAL_VOTACAO, SQ_CANDIDATO, NM_LOCAL_VOTACAO, DS_LOCAL_VOTACAO_ENDERECO |
| Sem variação | 9 | ANO_ELEICAO, CD_TIPO_ELEICAO, NM_TIPO_ELEICAO, DS_ELEICAO, TP_ABRANGENCIA, SG_UE, NM_UE, CD_CARGO, DS_CARGO |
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
| Votos inválidos ou negativos | 0 | OK |
| Linhas de cargo diferente de presidente | 0 | OK |
| Brancos ou nulos com código de candidato | 0 | OK |
| Número com mais de um nome no mesmo turno | 0 | OK |

## Completude de cada coluna

O percentual de ausência não inclui os casos em que o dado **não se aplica**.

| Coluna | Ausentes | % ausente | Não se aplica | Valores distintos | Como a ausência aparece | Exemplo | Classificação |
|---|---|---|---|---|---|---|---|
| DT_GERACAO | 0 | 0,00% | 0 | 1 |  | 26/10/2026 | Técnica |
| HH_GERACAO | 0 | 0,00% | 0 | 1 |  | 12:07:25 | Técnica |
| ANO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2026 | Sem variação |
| CD_TIPO_ELEICAO | 0 | 0,00% | 0 | 1 |  | 2 | Sem variação |
| NM_TIPO_ELEICAO | 0 | 0,00% | 0 | 1 |  | Eleição Ordinária | Sem variação |
| NR_TURNO | 0 | 0,00% | 0 | 2 |  | 1 | Pode usar |
| CD_ELEICAO | 0 | 0,00% | 0 | 2 |  | 6257 | Pode usar |
| DS_ELEICAO | 0 | 0,00% | 0 | 1 |  | Eleição Geral Federal 2026 | Sem variação |
| DT_ELEICAO | 0 | 0,00% | 0 | 2 |  | 04/10/2026 | Pode usar |
| TP_ABRANGENCIA | 0 | 0,00% | 0 | 1 |  | F | Sem variação |
| SG_UF | 0 | 0,00% | 0 | 28 |  | AC | Pode usar |
| SG_UE | 0 | 0,00% | 0 | 1 |  | BR | Sem variação |
| NM_UE | 0 | 0,00% | 0 | 1 |  | BRASIL | Sem variação |
| CD_MUNICIPIO | 0 | 0,00% | 0 | 5.716 |  | 10006 | Pode usar |
| NM_MUNICIPIO | 0 | 0,00% | 0 | 5.432 |  | ABADIA DE GOIÁS | Pode usar |
| NR_ZONA | 0 | 0,00% | 0 | 421 |  | 1 | Pode usar |
| NR_SECAO | 0 | 0,00% | 0 | 1.736 |  | 1 | Pode usar |
| CD_CARGO | 0 | 0,00% | 0 | 1 |  | 1 | Sem variação |
| DS_CARGO | 0 | 0,00% | 0 | 1 |  | Presidente | Sem variação |
| NR_VOTAVEL | 0 | 0,00% | 0 | 15 |  | 13 | Pode usar |
| NM_VOTAVEL | 0 | 0,00% | 0 | 15 |  | AUGUSTO JORGE CURY | Pode usar |
| QT_VOTOS | 0 | 0,00% | 0 | 409 |  | 1 | Pode usar |
| NR_LOCAL_VOTACAO | 0 | 0,00% | 0 | 323 |  | 1015 | Pode usar |
| SQ_CANDIDATO | 0 | 0,00% | 1.897.974 | 14 |  | 280002538811 | Pode usar |
| NM_LOCAL_VOTACAO | 0 | 0,00% | 0 | 87.979 |  |   COLÉGIO ESTADUAL CIVICO-MILITAR CARMEL | Pode usar |
| DS_LOCAL_VOTACAO_ENDERECO | 0 | 0,00% | 0 | 86.601 |  |   RUA PRINCESA IZABEL 1030 | Pode usar |

## Observação

Opção sem voto pode não ter linha. Números fora da lista oficial de candidatos serão tratados depois, na comparação com a API.
