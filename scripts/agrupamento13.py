"""Etapa 13 — agrupamento das seções: transformação ILR, mistura gaussiana (EM), BIC e estabilidade (ARI).

Implementado em NumPy/SciPy (sem scikit-learn), para não instalar pacotes.
"""
import numpy as np
from scipy.cluster.vq import kmeans2
from scipy.special import logsumexp


def base_helmert(D):
    """Base ortonormal (D × D−1) do hiperplano Σ = 0 (contrastes de Helmert)."""
    V = np.zeros((D, D - 1))
    for j in range(1, D):
        V[:j, j - 1] = 1.0 / j
        V[j, j - 1] = -1.0
        V[:, j - 1] *= np.sqrt(j / (j + 1.0))
    return V


def ilr(P, delta):
    """ILR de composições (linhas de P somam 1), com substituição multiplicativa de zeros por `delta` (por linha)."""
    P = np.asarray(P, float)
    D = P.shape[1]
    z = P <= 0
    nz = z.sum(1, keepdims=True)
    Q = np.where(z, delta[:, None], P * (1 - nz * delta[:, None]))
    L = np.log(Q)
    clr = L - L.mean(1, keepdims=True)
    return clr @ base_helmert(D)


def ilr_inv(Z):
    D = Z.shape[1] + 1
    clr = Z @ base_helmert(D).T
    E = np.exp(clr)
    return E / E.sum(1, keepdims=True)


class GMM:
    """Mistura gaussiana com covariância completa, por EM, iniciada por k-means++."""

    def __init__(self, k, seed=0, reg=1e-6, max_iter=300, tol=1e-6):
        self.k, self.seed, self.reg, self.max_iter, self.tol = k, seed, reg, max_iter, tol

    def _logdens(self, X):
        n, d = X.shape
        out = np.empty((n, self.k))
        for j in range(self.k):
            L = np.linalg.cholesky(self.cov[j])
            Y = np.linalg.solve(L, (X - self.mu[j]).T)
            out[:, j] = -0.5 * (Y * Y).sum(0) - np.log(np.diag(L)).sum() - 0.5 * d * np.log(2 * np.pi)
        return out + np.log(self.w)

    def fit(self, X):
        n, d = X.shape
        rng = np.random.default_rng(self.seed)
        _, lab = kmeans2(X, self.k, minit="++", seed=int(rng.integers(1 << 31)))
        R = np.eye(self.k)[lab]
        ll_old = -np.inf
        for it in range(self.max_iter):
            nk = R.sum(0) + 1e-12
            self.w = nk / n
            self.mu = (R.T @ X) / nk[:, None]
            self.cov = np.empty((self.k, d, d))
            for j in range(self.k):
                Xc = X - self.mu[j]
                self.cov[j] = (R[:, j, None] * Xc).T @ Xc / nk[j] + self.reg * np.eye(d)
            lp = self._logdens(X)
            ll = logsumexp(lp, axis=1)
            R = np.exp(lp - ll[:, None])
            if ll.sum() - ll_old < self.tol * abs(ll.sum()):
                break
            ll_old = ll.sum()
        self.loglik, self.iter = float(ll.sum()), it + 1
        return self

    def bic(self, X):
        n, d = X.shape
        p = self.k * (d + d * (d + 1) / 2) + self.k - 1
        return -2 * float(logsumexp(self._logdens(X), axis=1).sum()) + p * np.log(n)

    def predict(self, X, lote=200_000):
        return np.concatenate([np.argmax(self._logdens(X[i:i + lote]), 1) for i in range(0, len(X), lote)])


def ari(a, b):
    """Índice de Rand ajustado entre duas partições."""
    a, b = np.asarray(a), np.asarray(b)
    _, ia = np.unique(a, return_inverse=True)
    _, ib = np.unique(b, return_inverse=True)
    M = np.zeros((ia.max() + 1, ib.max() + 1))
    np.add.at(M, (ia, ib), 1)
    c2 = lambda x: x * (x - 1) / 2
    s_ij, s_a, s_b, n = c2(M).sum(), c2(M.sum(1)).sum(), c2(M.sum(0)).sum(), c2(len(a))
    esp = s_a * s_b / n
    return float((s_ij - esp) / (0.5 * (s_a + s_b) - esp))


def escolher_k(bics):
    """Menor k cujo BIC está a até 2% da amplitude da grade acima do melhor BIC (regra definida antes)."""
    ks = sorted(bics)
    b = np.array([bics[k] for k in ks])
    lim = b.min() + 0.02 * (b.max() - b.min())
    return next(k for k in ks if bics[k] <= lim)


def cramer_v(a, b):
    _, ia = np.unique(a, return_inverse=True)
    _, ib = np.unique(b, return_inverse=True)
    M = np.zeros((ia.max() + 1, ib.max() + 1))
    np.add.at(M, (ia, ib), 1)
    E = M.sum(1, keepdims=True) * M.sum(0, keepdims=True) / M.sum()
    chi2 = ((M - E) ** 2 / np.where(E > 0, E, 1)).sum()
    return float(np.sqrt(chi2 / (M.sum() * (min(M.shape) - 1))))
