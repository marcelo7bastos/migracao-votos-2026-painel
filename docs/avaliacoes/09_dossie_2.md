# Dossiê — Etapa 09 · 2ª avaliação (correções da 1ª, nota 5,0 por falha grave)

## Correções
1. **Falha grave corrigida (classificação).** A margem de seção agora é **[E dentro de L], não observada**, no notebook, no relatório e na metodologia: comparecimento oficial da seção (destino, observado) − transferidos que votaram nela + transferidos dela que votaram fora; esses dois termos são estimados na etapa 08 (1º turno: 504.182 e 560.286 de 125,3 mi; 337.836 das 498.859 seções têm termo estimado), dentro de limite externo exato (largura 1,13 mi), depois harmonizados à soma observada da zona. O relatório diz agora: somado por zona × grupo, reproduz o **observado**; somado por seção, a **margem harmonizada** (parcialmente estimada).
2. **Limites de identificação por seção × faixa etária** (§5b), condicionados às margens adotadas: `max(0, C_s − (N_s − N_sa)) ≤ c_sa ≤ min(N_sa, C_s, C_za)`. Resultado: largos — Σ(superior − inferior)/Σ estimado de 77% (45–59, 2º turno) a 190% (70+, 1º turno). Conclusão explícita: o valor por seção × faixa depende do modelo e deve ser lido somado.
3. **Documentação:** métrica de erro escrita nas tabelas (Σ|est − verd| / Σ verd sobre células zona × grupo com aptos > 0); I3 da validação estimada com totais por município de todos os municípios (sem exterior), sem usar a verdade zona × grupo; resíduos por zona e turno salvos (`residuos_zona.parquet`: mediana 5,6e-08, p99 2,8e-04, máximo 9,7e-04 eleitor no 1º turno; 3,5e-08 / 2,4e-04 / 9,9e-04 no 2º); coluna `s` → "Tempo (segundos)"; colunas de erro com unidade.
4. **Seu conselho aplicado:** simulação sobre cadastros reais (300 zonas sorteadas, semente 2026) com interação seção × grupo de intensidade conhecida (`logit p = α_s + β_g + γ·u_s·v_g`, v = idade padronizada). Erro por célula do IPF: 0,00% (γ = 0), 2,37% (0,25), 4,77% (0,5), 9,27% (1,0); taxa da seção: 12,6% a 16,4%. I3 mantida como sensibilidade; a semente "composição etária × grupo" ficou como pendência.

## Resultados inalterados
Validação por pseudo-seções: I1 1,528%/1,432%, I3 1,535%/1,429%, taxa da zona 10,9%/9,5% → principal I1. Convergência 100% (12.212 zonas-turno Brasil, 372 exterior); capacidade em 74,8 mi células-turno; 70+ +7,52 p.p.; mínimo implícito 1.129.602.

## Arquivos
`relatorios/perfil_comparecimento/perfil_comparecimento.md`, `docs/METODOLOGIA.md` (seção 09), `09_perfil_comparecimento.ipynb`.

## Conselho técnico
Nenhum novo pedido.
