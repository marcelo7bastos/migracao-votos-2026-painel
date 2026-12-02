"""Etapa 10 — mudanças de comparecimento entre os turnos, por célula seção × grupo.

Em cada célula com N aptos, c1 comparecimentos no 1º turno e c2 no 2º, os quatro estados são
    A = compareceu aos dois, O1 = só ao 1º, O2 = só ao 2º, X = a nenhum,
com A + O1 = c1, A + O2 = c2, A + O1 + O2 + X = N. As margens não identificam A; vale só o limite de Fréchet
    max(0, c1 + c2 − N) <= A <= min(c1, c2).
Os cenários fixam a **razão de chances** θ entre comparecer no 1º e no 2º turno, igual em todas as células
(tabela 2×2 de Plackett): θ = A·X / (O1·O2). θ = 1 é independência; θ → ∞, a maior permanência possível
(menor movimento); θ → 0, a maior renovação possível. Para θ dado, A é a raiz da equação quadrática de Plackett,
que sempre fica dentro do limite de Fréchet.
"""
import numpy as np


def a_plackett(N, c1, c2, theta):
    """Comparecimento aos dois turnos (A) com razão de chances θ, por célula (vetorizado)."""
    N = np.asarray(N, float)
    lo = np.maximum(0.0, c1 + c2 - N)
    hi = np.minimum(c1, c2)
    if np.isinf(theta):
        return hi.copy()
    if theta == 0:
        return lo.copy()
    with np.errstate(divide="ignore", invalid="ignore"):
        p1, p2 = np.where(N > 0, c1 / N, 0.0), np.where(N > 0, c2 / N, 0.0)
        if abs(theta - 1.0) < 1e-12:
            p11 = p1 * p2
        else:
            S = 1.0 + (theta - 1.0) * (p1 + p2)
            disc = np.maximum(S * S - 4.0 * theta * (theta - 1.0) * p1 * p2, 0.0)
            # forma numericamente estável da menor raiz
            p11 = (2.0 * theta * p1 * p2) / (S + np.sqrt(disc))
    A = np.clip(p11 * N, lo, hi)
    return A


def estados(N, c1, c2, theta):
    A = a_plackett(N, c1, c2, theta)
    O1, O2 = c1 - A, c2 - A
    X = N - A - O1 - O2
    return A, O1, O2, X


def theta_para_total(N, c1, c2, alvo_O1, lado="acima", lo=-12.0, hi=12.0, tol=0.01, theta_por_celula=None):
    """θ (busca em log θ) para que Σ O1 fique no alvo, do lado admissível.

    Σ O1 diminui quando θ cresce. lado = "acima": devolve θ com Σ O1 ≥ alvo (piso); "abaixo": Σ O1 ≤ alvo (teto).
    theta_por_celula: função (θ) -> vetor de θ por célula (para variantes com θ diferente por grupo).
    """
    def soma(lt):
        th = float(np.exp(lt))
        if theta_por_celula is None:
            return (c1 - a_plackett(N, c1, c2, th)).sum()
        return (c1 - a_plackett_vetor(N, c1, c2, theta_por_celula(th))).sum()
    f = lambda lt: soma(lt) - alvo_O1
    flo, fhi = f(lo), f(hi)
    if flo < 0:
        return 0.0, False
    if fhi > 0:
        return float("inf"), False
    for _ in range(300):
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm >= 0:
            lo, flo = mid, fm
        else:
            hi, fhi = mid, fm
        if hi - lo < 1e-12 or (flo - fhi) <= tol:
            break
    return (float(np.exp(lo)) if lado == "acima" else float(np.exp(hi))), True


def a_plackett_vetor(N, c1, c2, theta):
    """Como a_plackett, com θ por célula (vetor finito e positivo)."""
    N = np.asarray(N, float)
    lo = np.maximum(0.0, c1 + c2 - N)
    hi = np.minimum(c1, c2)
    with np.errstate(divide="ignore", invalid="ignore"):
        p1, p2 = np.where(N > 0, c1 / N, 0.0), np.where(N > 0, c2 / N, 0.0)
        S = 1.0 + (theta - 1.0) * (p1 + p2)
        disc = np.maximum(S * S - 4.0 * theta * (theta - 1.0) * p1 * p2, 0.0)
        p11 = (2.0 * theta * p1 * p2) / (S + np.sqrt(disc))
    return np.clip(np.nan_to_num(p11) * N, lo, hi)
