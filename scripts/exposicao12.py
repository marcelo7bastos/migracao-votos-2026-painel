"""Etapa 12 — índices de exposição (associação contextual entre votação e perfil das seções).

Para seção i, categoria k (por exemplo, 70 anos ou mais), opção de voto c e turno t:
  exposição dos votos ao perfil      E_v = Σ_i (V_ci / V_c) · (F_ik / D_i)
  exposição do perfil à votação      E_p = Σ_i (F_ik / F_k) · (V_ci / D_i)
com D_i o denominador da seção (aptos, para o perfil cadastral; comparecimento, para o perfil de quem compareceu).
São medidas assimétricas e contextuais: não estimam a proporção do grupo que votou na opção (falácia ecológica).

Ganhos e perdas: pesos w_i = max(V_ci2 − V_ci1, 0) (ganhos) ou max(V_ci1 − V_ci2, 0) (perdas), normalizados;
se a soma dos pesos é zero, o índice é indefinido (NaN), não zero.

Decomposição simétrica exata, para E_t = Σ_i w_it p_it com Σ_i w_it = 1:
  E_2 − E_1 = Σ_i (w_i2 − w_i1)(p_i1 + p_i2)/2  +  Σ_i (p_i2 − p_i1)(w_i1 + w_i2)/2
             (mudança dos pesos eleitorais)        (mudança da composição das seções)
"""
import numpy as np


def ponderada(peso, valor):
    s = peso.sum()
    return float(np.nan) if s <= 0 else float((peso * valor).sum() / s)


def exposicao_votos(V, F, D):
    """E_v = Σ (V_i/V)·(F_i/D_i)."""
    p = np.divide(F, D, out=np.zeros_like(F, dtype=float), where=D > 0)
    return ponderada(V, p)


def exposicao_perfil(V, F, D):
    """E_p = Σ (F_i/F)·(V_i/D_i)."""
    taxa = np.divide(V, D, out=np.zeros_like(V, dtype=float), where=D > 0)
    return ponderada(F, taxa)


def decompor(w1, p1, w2, p2):
    """Decomposição simétrica exata de E2 − E1 (pesos normalizados internamente)."""
    s1, s2 = w1.sum(), w2.sum()
    if s1 <= 0 or s2 <= 0:
        return float("nan"), float("nan"), float("nan")
    w1, w2 = w1 / s1, w2 / s2
    pesos = float(((w2 - w1) * (p1 + p2) / 2).sum())
    comp = float(((p2 - p1) * (w1 + w2) / 2).sum())
    return pesos, comp, float((w2 * p2).sum() - (w1 * p1).sum())
