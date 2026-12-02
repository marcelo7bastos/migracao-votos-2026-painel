"""Testes sintéticos da etapa 10. Uso: python -X utf8 scripts/testes_10_sinteticos.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import transicoes10 as t10  # noqa: E402


def testes():
    res = []

    def ok(nome, cond, det=""):
        res.append((nome, bool(cond), det))

    rng = np.random.default_rng(10)
    N = rng.integers(0, 40, 20000).astype(float)
    c1 = np.floor(N * rng.uniform(0.5, 1.0, N.size))
    c2 = np.floor(N * rng.uniform(0.5, 1.0, N.size))
    for th in (0.0, 0.3, 1.0, 10.0, 50.0, np.inf):
        A, O1, O2, X = t10.estados(N, c1, c2, th)
        ok(f"θ = {th}: estados somam N e reproduzem as margens", np.allclose(A + O1 + O2 + X, N) and np.allclose(A + O1, c1) and np.allclose(A + O2, c2))
        ok(f"θ = {th}: estados não negativos e dentro de Fréchet", (np.minimum.reduce([A, O1, O2, X]) >= -1e-9).all())
    A1 = t10.a_plackett(N, c1, c2, 1.0)
    ok("θ = 1 é independência: A = c1·c2/N", np.allclose(A1[N > 0], (c1 * c2 / np.where(N > 0, N, 1))[N > 0]))
    Ainf, A0 = t10.a_plackett(N, c1, c2, np.inf), t10.a_plackett(N, c1, c2, 0.0)
    ok("θ → ∞ dá min(c1, c2) e θ = 0 dá max(0, c1 + c2 − N)", np.allclose(Ainf, np.minimum(c1, c2)) and np.allclose(A0, np.maximum(0, c1 + c2 - N)))
    A_big = t10.a_plackett(N, c1, c2, 1e8)
    ok("θ muito grande converge para o limite de permanência máxima (convergência O(θ^-1/2) quando c1 = c2)", np.abs(A_big - Ainf).max() < 1e-2, f"{np.abs(A_big - Ainf).max():.2e}")
    # razão de chances recuperada numa célula sem estados nulos
    n_, a_, b_ = np.array([100.0]), np.array([80.0]), np.array([85.0])
    A, O1, O2, X = t10.estados(n_, a_, b_, 12.0)
    ok("A razão de chances A·X/(O1·O2) é igual a θ", abs(A[0] * X[0] / (O1[0] * O2[0]) - 12.0) < 1e-6, f"{A[0] * X[0] / (O1[0] * O2[0]):.6f}")
    # exemplo do handoff: 100 aptos, 80 e 85 -> saídas de 0 a 15
    _, O1i, _, _ = t10.estados(n_, a_, b_, np.inf)
    _, O10, _, _ = t10.estados(n_, a_, b_, 0.0)
    ok("Exemplo do handoff (100, 80, 85): saídas entre 0 e 15", abs(O1i[0]) < 1e-9 and abs(O10[0] - 15) < 1e-9)
    # monotonicidade e busca de θ para um total
    tot = [(c1 - t10.a_plackett(N, c1, c2, th)).sum() for th in (0.1, 1, 10, 100)]
    ok("Σ O1 diminui quando θ cresce", all(x > y for x, y in zip(tot, tot[1:])))
    alvo = (tot[1] + tot[2]) / 2
    th, achou = t10.theta_para_total(N, c1, c2, alvo, lado="acima")
    v_ = (c1 - t10.a_plackett(N, c1, c2, th)).sum()
    ok("Busca de θ (lado acima): total ≥ alvo e a menos de 0,01", achou and 0 <= v_ - alvo <= 0.01, f"θ = {th:.3f}; resíduo {v_ - alvo:.4f}")
    th2, _ = t10.theta_para_total(N, c1, c2, alvo, lado="abaixo")
    v2 = (c1 - t10.a_plackett(N, c1, c2, th2)).sum()
    ok("Busca de θ (lado abaixo): total ≤ alvo e a menos de 0,01", 0 <= alvo - v2 <= 0.01, f"resíduo {alvo - v2:.4f}")
    thv = np.full(N.size, 7.0)
    ok("θ por célula constante = θ escalar", np.allclose(t10.a_plackett_vetor(N, c1, c2, thv), t10.a_plackett(N, c1, c2, 7.0)))
    # verdade simulada: indivíduos com persistência conhecida; o θ verdadeiro recupera A no agregado
    Nn = np.full(3000, 50.0)
    p1 = rng.uniform(0.6, 0.9, 3000); th_v = 15.0
    # gera tabela 2x2 esperada com θ verdadeiro e margens p1, p2
    p2 = np.clip(p1 + rng.normal(0.02, 0.03, 3000), 0.05, 0.95)
    Av = t10.a_plackett(Nn, Nn * p1, Nn * p2, th_v)
    th_est, _ = t10.theta_para_total(Nn, Nn * p1, Nn * p2, (Nn * p1 - Av).sum(), tol=1e-7)
    ok("Com θ verdadeiro comum às células, o total de saídas identifica θ", abs(th_est - th_v) / th_v < 1e-3, f"θ estimado {th_est:.4f}")
    return res


if __name__ == "__main__":
    r = testes()
    for nome, p, d in r:
        print("OK   " if p else "FALHA", nome, d)
    sys.exit(0 if all(p for _, p, _ in r) else 1)
