"""Etapa 11 — matriz de transição de votos entre os turnos.

Estados do 1º turno (linhas, 10): Flávio, Lula, Cury, Renan, Caiado, Zema, outros 6, branco, nulo, abstenção.
Estados do 2º turno (colunas, 5): Flávio, Lula, branco, nulo, abstenção.

Protocolo de avaliação idêntico ao da etapa 06 (B0): para cada seção, previsto = (x1 · P) × aptos2/aptos1;
erro = Σ|previsto − real| / 2 / Σ aptos2 (índice de dissimilaridade), medido nas 5 partes fixas de municípios.

Modelo LP (no espírito do `lphom`, Romero et al.): P ≥ 0 com linhas somando 1, minimizando Σ_s Σ_j |(x̃_s P)_j − y_sj|,
com x̃_s = x1_s × aptos2/aptos1 — exatamente a perda da medida de erro. Restrição opcional sobre o fluxo nacional de quem
votou no 1º turno e se absteve no 2º (limites da etapa 07 ou cenário da etapa 10).
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, identity, vstack, csr_matrix

ORIGENS = ["flavio", "lula", "cury", "renan", "caiado", "zema", "outros", "branco", "nulo", "abstencao"]
DESTINOS = ["flavio", "lula", "branco", "nulo", "abstencao"]
I_ABS = ORIGENS.index("abstencao")
J_ABS = DESTINOS.index("abstencao")
NOME = {"flavio": "Flávio", "lula": "Lula", "cury": "Cury", "renan": "Renan", "caiado": "Caiado", "zema": "Zema",
        "outros": "Outros 6", "branco": "Branco", "nulo": "Nulo", "abstencao": "Abstenção"}


def matriz_b0(X, Y):
    """Regra B0 da etapa 06 a partir dos totais (X: seções × 10; Y: seções × 5)."""
    g1, g2 = X.sum(0), Y.sum(0)
    gf, gl = g2[0] - g1[0], g2[1] - g1[1]
    pf = gf / (gf + gl)
    P = np.zeros((10, 5))
    P[0, 0] = P[1, 1] = 1.0
    for i in range(2, 7):
        P[i, 0], P[i, 1] = pf, 1 - pf
    for i, j in ((7, 2), (8, 3), (9, 4)):
        fica = min(1.0, g2[j] / g1[i]) if g1[i] else 1.0
        P[i, j], P[i, 0], P[i, 1] = fica, (1 - fica) * pf, (1 - fica) * (1 - pf)
    return P


def previsto(X, a1, a2, P):
    return (X @ P) * (a2 / a1)[:, None]


def erro(X, Y, a1, a2, P):
    pr = previsto(X, a1, a2, P)
    return np.abs(pr - Y).sum() / 2 / a2.sum(), np.abs(pr - Y).sum(0) / 2 / a2.sum()


def ajustar_lp(X, Y, a1, a2, lim_saida=None, X_nac=None, metodo="highs-ipm"):
    """LP de desvio absoluto mínimo. lim_saida = (L, U) para Σ_{i≠abst} X_nac_i · P[i, abst]."""
    Xs = X * (a2 / a1)[:, None]
    S = Xs.shape[0]
    nP, nE = 50, S * 5
    # (Xs ⊗ I5) vec(P) − e⁺ + e⁻ = vec(Y)   (vec por linha: índice i*5 + j)
    lin, col, val = [], [], []
    rows = np.repeat(np.arange(S) * 5, 50) + np.tile(np.repeat(np.arange(5)[None, :], 10, 0).ravel(), S)
    cols = np.tile(np.arange(50), S)
    vals = np.repeat(Xs, 5, axis=1).ravel()
    A_P = coo_matrix((vals, (rows, cols)), shape=(nE, nP))
    A_eq = hstack([A_P, -identity(nE), identity(nE)]).tocsr()
    b_eq = Y.ravel()
    # linhas de P somam 1
    R = coo_matrix((np.ones(50), (np.repeat(np.arange(10), 5), np.arange(50))), shape=(10, nP))
    A_eq = vstack([A_eq, hstack([R, csr_matrix((10, 2 * nE))])]).tocsr()
    b_eq = np.r_[b_eq, np.ones(10)]
    A_ub, b_ub = None, None
    if lim_saida is not None:
        v = np.zeros(nP)
        for i in range(10):
            if i != I_ABS:
                v[i * 5 + J_ABS] = X_nac[i]
        L, U = lim_saida
        A_ub = csr_matrix(np.vstack([np.r_[-v, np.zeros(2 * nE)], np.r_[v, np.zeros(2 * nE)]]))
        b_ub = np.array([-L, U])
    c = np.r_[np.zeros(nP), np.ones(2 * nE)]
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method=metodo)
    if r.status != 0:
        raise RuntimeError(f"LP: {r.message}")
    P = r.x[:nP].reshape(10, 5)
    P = np.clip(P, 0, None)
    P /= P.sum(1, keepdims=True)
    return P, r


def ajustar_lp_conjunto(blocos, lim_saida=None, metodo="highs-ipm", lim_fluxos=None):
    """Várias matrizes (uma por bloco: país, região ou UF) ajustadas num só LP.

    blocos: lista de (X_amostra, Y_amostra, a1_amostra, a2_amostra, Xtot_unidade, Ytot_unidade), em que Xtot é o
    1º turno da unidade inteira na escala dos aptos do 2º turno (Σ x1·a2/a1) e Ytot o 2º turno da unidade inteira.
    Para cada bloco: P_b ≥ 0, linhas somam 1, Xtot_b · P_b = Ytot_b (totais do 2º turno reproduzidos exatamente)
    e perda Σ|x̃ P_b − y| na amostra. Se lim_saida = (L, U): L ≤ Σ_b Σ_{i≠abst} Xtot_b,i P_b[i, abst] ≤ U.
    """
    B = len(blocos)
    nP = 50 * B
    S_tot = sum(b[0].shape[0] for b in blocos)
    nE = 5 * S_tot
    eq_blocks, b_eq = [], []
    lin_off = 0
    rows, cols, vals = [], [], []
    e_off = 0
    for k, (Xb, Yb, a1b, a2b, Xtot, Ytot) in enumerate(blocos):
        Xs = Xb * (a2b / a1b)[:, None]
        S = Xs.shape[0]
        r_ = lin_off + np.repeat(np.arange(S) * 5, 50) + np.tile(np.repeat(np.arange(5)[None, :], 10, 0).ravel(), S)
        c_ = 50 * k + np.tile(np.arange(50), S)
        rows.append(r_); cols.append(c_); vals.append(np.repeat(Xs, 5, axis=1).ravel())
        b_eq.append(Yb.ravel())
        lin_off += 5 * S
    A_P = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nE, nP))
    A_res = hstack([A_P, -identity(nE), identity(nE)]).tocsr()
    # linhas somam 1 e totais de coluna exatos, por bloco
    # restrições de total normalizadas pela soma do bloco (escala ~1, para o método de pontos interiores)
    extra_r, extra_c, extra_v, extra_b = [], [], [], []
    rr = 0
    for k, (_, _, _, _, Xtot, Ytot) in enumerate(blocos):
        sx = float(np.sum(Xtot))
        for i in range(10):
            extra_r += [rr] * 5; extra_c += [50 * k + i * 5 + j for j in range(5)]; extra_v += [1.0] * 5; extra_b.append(1.0); rr += 1
        for j in range(5):
            extra_r += [rr] * 10; extra_c += [50 * k + i * 5 + j for i in range(10)]; extra_v += list(np.asarray(Xtot) / sx); extra_b.append(Ytot[j] / sx); rr += 1
    A_ex = coo_matrix((extra_v, (extra_r, extra_c)), shape=(rr, nP + 2 * nE))
    A_eq = vstack([A_res, A_ex]).tocsr()
    b_eq = np.r_[np.concatenate(b_eq), extra_b]
    A_ub = b_ub = None
    esc = float(sum(np.sum(b[4]) for b in blocos))
    linhas_ub, b_ub_l = [], []
    if lim_saida is not None:
        v = np.zeros(nP + 2 * nE)
        for k, (_, _, _, _, Xtot, _) in enumerate(blocos):
            for i in range(10):
                if i != I_ABS:
                    v[50 * k + i * 5 + J_ABS] = Xtot[i] / esc
        linhas_ub += [-v, v]
        b_ub_l += [-lim_saida[0] / esc, lim_saida[1] / esc]
    if lim_fluxos is not None:
        # limites de identificação de cada fluxo nacional i→j: LO ≤ Σ_b Xtot_b,i P_b[i, j] ≤ HI
        LO, HI = lim_fluxos
        for i in range(10):
            for j in range(5):
                v = np.zeros(nP + 2 * nE)
                for k, (_, _, _, _, Xtot, _) in enumerate(blocos):
                    v[50 * k + i * 5 + j] = Xtot[i] / esc
                linhas_ub += [-v, v]
                b_ub_l += [-LO[i, j] / esc, HI[i, j] / esc]
    if linhas_ub:
        A_ub = csr_matrix(np.vstack(linhas_ub))
        b_ub = np.array(b_ub_l)
    c = np.r_[np.zeros(nP), np.ones(2 * nE)]
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method=metodo)
    if r.status != 0:
        raise RuntimeError(f"LP: {r.message}")
    Ps = []
    for k in range(B):
        P = np.clip(r.x[50 * k:50 * (k + 1)].reshape(10, 5), 0, None)
        Ps.append(P / P.sum(1, keepdims=True))
    return Ps


def ajustar_lp_total(X, Y, a1, a2, Xtot, Ytot, lim_saida=None, lim_fluxos=None):
    """Um bloco: matriz única com totais do 2º turno exatos (ver ajustar_lp_conjunto)."""
    return ajustar_lp_conjunto([(X, Y, a1, a2, Xtot, Ytot)], lim_saida, lim_fluxos=lim_fluxos)[0]


def fluxos(X, a1, a2, P):
    """Fluxos nacionais (10 × 5) implícitos: Σ_s x̃_s,i P_ij (escala dos aptos do 2º turno)."""
    Xs = X * (a2 / a1)[:, None]
    return Xs.sum(0)[:, None] * P


def fluxos_por_uf(X, a1, a2, uf, Ps):
    Xs = X * (a2 / a1)[:, None]
    F = np.zeros((10, 5))
    for u, P in Ps.items():
        m = uf == u
        F += Xs[m].sum(0)[:, None] * P
    return F


def limites_fluxos(X, Y, a1, a2):
    """Limites de identificação de cada fluxo nacional i→j: soma, nas seções, dos limites de Duncan–Davis (Fréchet)."""
    Xs = X * (a2 / a1)[:, None]
    T = a2
    lo = np.zeros((10, 5)); hi = np.zeros((10, 5))
    for i in range(10):
        for j in range(5):
            lo[i, j] = np.maximum(0, Xs[:, i] + Y[:, j] - T).sum()
            hi[i, j] = np.minimum(Xs[:, i], Y[:, j]).sum()
    return lo, hi


def decompor(F, c):
    """Ganho líquido do finalista c (0 = Flávio, 1 = Lula) a partir da matriz de fluxos F (10 × 5)."""
    outro = 1 - c
    ent = {"retenção (votou nele nos dois)": F[c, c],
           "do outro finalista": F[outro, c],
           "de outros candidatos": F[2:7, c].sum(),
           "de brancos e nulos": F[7:9, c].sum(),
           "de abstencionistas": F[9, c]}
    sai = {"para o outro finalista": F[c, outro], "para branco ou nulo": F[c, 2:4].sum(), "para abstenção": F[c, 4]}
    ganho = sum(v for k, v in ent.items() if not k.startswith("retenção")) - sum(sai.values())
    return ent, sai, ganho
