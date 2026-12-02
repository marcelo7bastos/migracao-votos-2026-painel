"""Limites (mínimo e máximo) de quem votou no 1º turno e não votou no 2º, por programação linear.

Usado pelo notebook 07_minimos_movimento.ipynb. Fica em um arquivo próprio para que o cálculo
possa rodar em vários processos ao mesmo tempo (no Windows, os processos precisam importar a função).
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

PENALIDADE = 1000.0   # uma folga custa mais que qualquer movimento


def limites(a, L1, U1, L2, U2, C1, C2, metodo="highs-ipm"):
    """Mínimo e máximo de pessoas que votaram no 1º turno e não no 2º.

    a: matriz seções x grupos com os cadastrados.
    L1, U1, L2, U2: intervalo do comparecimento de cada seção no 1º e no 2º turno.
    C1, C2: comparecimento de cada grupo no 1º e no 2º turno.
    Incógnitas por célula: v11 (votou nos dois), v10 (só no 1º), v01 (só no 2º), com v11 + v10 + v01 <= a.
    As igualdades dos grupos têm folgas penalizadas: se a folga for positiva, os dados não fecham e o limite é aproximado.
    """
    a = np.asarray(a, float)
    S, G = a.shape
    cel = np.argwhere(a > 0)
    n = len(cel)
    s_, g_, k = cel[:, 0], cel[:, 1], np.arange(n)
    nv = 3 * n + 4 * G
    linhas, colunas, valores, b_ub = [np.repeat(k, 3)], [(3 * k[:, None] + np.arange(3)).ravel()], [np.ones(3 * n)], [a[s_, g_]]
    base = n
    for t, (L, U) in enumerate(((L1, U1), (L2, U2))):
        j = 1 if t == 0 else 2               # 1º turno: v11 + v10; 2º turno: v11 + v01
        for sinal, lim in ((1.0, np.asarray(U, float)), (-1.0, -np.asarray(L, float))):
            linhas.append(np.concatenate([base + s_, base + s_]))
            colunas.append(np.concatenate([3 * k, 3 * k + j]))
            valores.append(np.full(2 * n, sinal))
            b_ub.append(lim)
            base += S
    A_ub = csr_matrix((np.concatenate(valores), (np.concatenate(linhas), np.concatenate(colunas))), shape=(base, nv))
    linhas, colunas, valores = [], [], []
    gg = np.arange(G)
    for t in range(2):
        j = 1 if t == 0 else 2
        linhas += [t * G + g_, t * G + g_, t * G + gg, t * G + gg]
        folga = 3 * n + 4 * gg + 2 * t
        colunas += [3 * k, 3 * k + j, folga, folga + 1]
        valores += [np.ones(n), np.ones(n), np.ones(G), -np.ones(G)]
    A_eq = csr_matrix((np.concatenate(valores), (np.concatenate(linhas), np.concatenate(colunas))), shape=(2 * G, nv))
    b_eq = np.concatenate([np.asarray(C1, float), np.asarray(C2, float)])
    saida = {}
    for nome, sinal in (("min", 1.0), ("max", -1.0)):
        c = np.zeros(nv)
        c[1:3 * n:3] = sinal
        c[3 * n:] = PENALIDADE
        res = linprog(c, A_ub=A_ub, b_ub=np.concatenate(b_ub), A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method=metodo)
        if res.status != 0:
            raise RuntimeError(f"resolvedor falhou: {res.message}")
        saida[nome] = float(res.x[1:3 * n:3].sum())
        saida[f"folga_{nome}"] = float(res.x[3 * n:].sum())
    return saida


def resolver_zona(tarefa):
    """Recebe os dados de um município e zona e devolve uma linha de resultado."""
    uf, m, z, a, L1, U1, L2, U2, C1, C2 = tarefa
    r = limites(a, L1, U1, L2, U2, C1, C2)
    return (uf, m, z, a.shape[0], a.shape[1], int((a > 0).sum()), r["min"], r["max"], r["folga_min"], r["folga_max"],
            float(np.maximum(0, np.asarray(L1) - np.asarray(U2)).sum()), float(np.maximum(0, np.asarray(C1) - np.asarray(C2)).sum()),
            float(np.sum(C1)), float(np.sum(C2)))
