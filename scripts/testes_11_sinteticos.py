"""Testes sintéticos da etapa 11. Uso: python -X utf8 scripts/testes_11_sinteticos.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import transicao11 as m  # noqa: E402


def secoes(rng, S=3000):
    a1 = rng.integers(150, 450, S).astype(float)
    pr = rng.dirichlet([30, 28, 2, 1.5, 1.5, .3, .2, 1.5, 2, 20], S)
    X = pr * a1[:, None]
    return X, a1


def P_base():
    P = np.array([[.95, .01, .005, .005, .03],
                  [.01, .95, .005, .005, .03],
                  [.40, .40, .05, .05, .10],
                  [.55, .20, .08, .07, .10],
                  [.60, .25, .04, .03, .08],
                  [.50, .30, .05, .05, .10],
                  [.30, .50, .05, .05, .10],
                  [.15, .25, .40, .05, .15],
                  [.10, .20, .05, .45, .20],
                  [.04, .08, .005, .005, .87]])
    return P / P.sum(1, keepdims=True)


def testes():
    res = []

    def ok(nome, cond, det=""):
        res.append((nome, bool(cond), det))

    rng = np.random.default_rng(11)
    X, a1 = secoes(rng)
    a2 = a1.copy()
    P = P_base()
    Y = X @ P
    Pe, r = m.ajustar_lp(X, Y, a1, a2)
    ok("Matriz comum a todas as seções e margens exatas: o LP recupera P", np.abs(Pe - P).max() < 1e-4, f"erro máx. {np.abs(Pe - P).max():.2e}")
    e, _ = m.erro(X, Y, a1, a2, Pe)
    ok("Erro de previsão ~ 0 quando o modelo é verdadeiro", e < 1e-6, f"{e:.2e}")
    B = m.matriz_b0(X, Y)
    ok("Matriz B0: linhas somam 1 e não há fluxos negativos", np.allclose(B.sum(1), 1) and (B >= 0).all())
    # heterogeneidade por seção: limites de Duncan–Davis contêm a verdade
    Ps = np.clip(P[None] + rng.normal(0, 0.03, (X.shape[0], 10, 5)), 1e-6, None)
    Ps /= Ps.sum(2, keepdims=True)
    Yh = np.einsum("si,sij->sj", X, Ps)
    Fv = np.einsum("si,sij->ij", X, Ps)
    lo, hi = m.limites_fluxos(X, Yh, a1, a2)
    ok("Limites de identificação de cada fluxo contêm o fluxo verdadeiro", ((Fv >= lo - 1e-6) & (Fv <= hi + 1e-6)).all())
    Ph, _ = m.ajustar_lp(X, Yh, a1, a2)
    Fh = m.fluxos(X, a1, a2, Ph)
    Fb = m.fluxos(X, a1, a2, m.matriz_b0(X, Yh))
    eh, eb = np.abs(Fh - Fv).sum() / 2 / X.sum(), np.abs(Fb - Fv).sum() / 2 / X.sum()
    ok("Com heterogeneidade moderada, o LP recupera os fluxos melhor que o B0", eh < eb, f"LP {100 * eh:.2f}% × B0 {100 * eb:.2f}%")
    # restrição de saída para a abstenção
    Xn = X.sum(0)
    L = 1.2 * sum(Xn[i] * Ph[i, m.J_ABS] for i in range(10) if i != m.I_ABS)
    Pr, _ = m.ajustar_lp(X, Yh, a1, a2, lim_saida=(L, L * 1.0001), X_nac=Xn)
    sai = sum(Xn[i] * Pr[i, m.J_ABS] for i in range(10) if i != m.I_ABS)
    ok("Restrição sobre quem votou no 1º turno e se absteve no 2º é respeitada", abs(sai - L) / L < 1e-3, f"{sai:.0f} × {L:.0f}")
    # decomposição: ganho líquido = total do 2º turno − total do 1º turno do candidato
    F = m.fluxos(X, a1, a2, Pe)
    for c in (0, 1):
        ent, sai_, g = m.decompor(F, c)
        ok(f"Decomposição do ganho de {'Flávio' if c == 0 else 'Lula'} fecha com a diferença entre os turnos",
           abs(g - (F[:, c].sum() - F[c, :].sum())) < 1e-6)
    return res


if __name__ == "__main__":
    r = testes()
    for nome, p, d in r:
        print("OK   " if p else "FALHA", nome, d)
    sys.exit(0 if all(p for _, p, _ in r) else 1)
