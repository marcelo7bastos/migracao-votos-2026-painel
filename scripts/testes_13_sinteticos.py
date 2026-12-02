"""Testes sintéticos da etapa 13. Uso: python -X utf8 scripts/testes_13_sinteticos.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agrupamento13 as g  # noqa: E402


def testes():
    res = []

    def ok(nome, cond, det=""):
        res.append((nome, bool(cond), det))

    rng = np.random.default_rng(13)
    V = g.base_helmert(5)
    ok("Base de Helmert ortonormal e ortogonal ao vetor de uns", np.allclose(V.T @ V, np.eye(4)) and np.allclose(V.sum(0), 0))
    P = rng.dirichlet(np.ones(5), 1000)
    ok("ILR é invertível em composições sem zeros", np.allclose(g.ilr_inv(g.ilr(P, np.full(1000, 1e-6))), P))
    P0 = P.copy(); P0[:10, 0] = 0; P0 /= P0.sum(1, keepdims=True)
    Z = g.ilr(P0, np.full(1000, 1e-3))
    ok("Zeros substituídos: ILR finito", np.isfinite(Z).all())
    # três gaussianas bem separadas em 4 dimensões
    centros = np.array([[0, 0, 0, 0], [6, 0, 0, 0], [0, 6, 6, 0]], float)
    lab = rng.integers(0, 3, 6000)
    X = centros[lab] + rng.normal(0, 1, (6000, 4))
    bics = {k: g.GMM(k, seed=1).fit(X).bic(X) for k in range(1, 7)}
    k_ = g.escolher_k(bics)
    ok("BIC + regra de escolha recuperam k = 3", k_ == 3, f"k escolhido {k_}; BIC {[round(b) for b in bics.values()]}")
    m_ = g.GMM(3, seed=2).fit(X)
    a_ = g.ari(lab, m_.predict(X))
    ok("Mistura gaussiana recupera os grupos (ARI > 0,95)", a_ > 0.95, f"ARI {a_:.3f}")
    ok("ARI = 1 para partições iguais com rótulos trocados", abs(g.ari(lab, (lab + 1) % 3) - 1) < 1e-12)
    ok("ARI ≈ 0 para partições independentes", abs(g.ari(lab, rng.integers(0, 3, 6000))) < 0.01)
    ok("V de Cramér = 1 para partições iguais e ≈ 0 para independentes", abs(g.cramer_v(lab, lab) - 1) < 1e-9 and g.cramer_v(lab, rng.integers(0, 3, 6000)) < 0.05)
    return res


if __name__ == "__main__":
    r = testes()
    for nome, p, d in r:
        print("OK   " if p else "FALHA", nome, d)
    sys.exit(0 if all(p for _, p, _ in r) else 1)
