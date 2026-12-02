"""Etapa 09 — perfil de quem compareceu em cada seção (IPF com capacidade).

Modelo: em cada zona e turno, a tabela seção (s) × grupo (g) × situação (compareceu, absteve) é ajustada por
IPF às três margens conhecidas:
    [s, g]          cadastro por seção e grupo (N_sg), no critério da origem;
    [s, situação]   comparecimento e abstenção por seção (etapa 08, critério da origem);
    [g, situação]   comparecimento e abstenção por zona e grupo (base de comparecimento, origem).
O IPF de três margens converge para o modelo sem interação de terceira ordem, isto é,
    comparecimento_sg / abstenção_sg = exp(α_s + β_g) × semente_sg,
o que garante 0 <= comparecimento_sg <= N_sg e zeros estruturais preservados (células sem cadastro não existem).

Com semente de forma produto (constante ou só por grupo), a solução é única e é a de máxima entropia relativa ao
cadastro ("proporcional"). Uma semente com interação seção × grupo muda a solução: é a inicialização "estatística".
Todas as funções são vetorizadas: processam todas as zonas de uma UF de uma vez.
"""
import numpy as np


def _fator(alvo, atual):
    f = np.ones_like(alvo, dtype=float)
    ok = atual > 0
    f[ok] = alvo[ok] / atual[ok]
    f[~ok & (alvo == 0)] = 0.0
    return f


def ipf(N, s, g, Cs, Cg, p0=None, tol=1e-6, max_iter=2000):
    """IPF com capacidade.

    N: cadastro por célula (n,); s, g: índices (0..S-1, 0..G-1) da seção e do grupo-na-zona de cada célula;
    Cs (S,), Cg (G,): comparecimento alvo por seção e por grupo-na-zona; p0: taxa inicial por célula (semente).
    As margens de abstenção são Ns - Cs e Ng - Cg. Devolve (comparecimento por célula, diagnóstico).
    """
    N = N.astype(float)
    Ns = np.bincount(s, N, len(Cs))
    Ng = np.bincount(g, N, len(Cg))
    As, Ag = Ns - Cs, Ng - Cg
    p = np.full(len(N), 0.5) if p0 is None else np.clip(p0, 1e-9, 1 - 1e-9)
    c, a = N * p, N * (1 - p)
    hist = []
    for it in range(1, max_iter + 1):
        for idx, C, A, M in ((s, Cs, As, len(Cs)), (g, Cg, Ag, len(Cg))):
            c *= _fator(C, np.bincount(idx, c, M))[idx]
            a *= _fator(A, np.bincount(idx, a, M))[idx]
            t = c + a
            r = np.divide(N, t, out=np.zeros_like(N), where=t > 0)
            c *= r
            a *= r
        es = np.abs(np.bincount(s, c, len(Cs)) - Cs).max(initial=0)
        eg = np.abs(np.bincount(g, c, len(Cg)) - Cg).max(initial=0)
        hist.append(max(es, eg))
        if hist[-1] < tol:
            break
    diag = {"iteracoes": it, "erro_max_secao": float(es), "erro_max_grupo": float(eg),
            "convergiu": bool(hist[-1] < tol), "erro_cadastro": float(np.abs(c + a - N).max(initial=0))}
    return c, diag


def logit(x):
    x = np.clip(x, 1e-6, 1 - 1e-6)
    return np.log(x / (1 - x))


def sigmoide(x):
    return 1 / (1 + np.exp(-x))


def ajustar_transferencia(taxa_grupo, taxa_unidade, peso, grupo, n_grupos, minimo=30):
    """Relação entre a taxa de cada grupo e a taxa geral da unidade: logit r_gu = a_g + b_g · logit R_u.

    Mínimos quadrados ponderados por grupo. Grupos com menos de `minimo` unidades recebem b = 1 (sem interação)
    e a_g pela média ponderada. Devolve (a, b) por grupo.
    """
    y, x = logit(taxa_grupo), logit(taxa_unidade)
    a, b = np.zeros(n_grupos), np.ones(n_grupos)
    for k in range(n_grupos):
        m = (grupo == k) & (peso > 0)
        if m.sum() >= minimo:
            w = peso[m]
            xm, ym = np.average(x[m], weights=w), np.average(y[m], weights=w)
            vx = np.average((x[m] - xm) ** 2, weights=w)
            b[k] = np.average((x[m] - xm) * (y[m] - ym), weights=w) / vx if vx > 1e-12 else 1.0
            a[k] = ym - b[k] * xm
        elif m.any():
            a[k] = np.average(y[m] - x[m], weights=peso[m])
    return a, b


def harmonizar_secoes(Cs, Ns, zona_s, alvo_zona):
    """Ajusta o comparecimento por seção para que a soma da zona seja igual ao total da zona por grupo.

    A base por zona e grupo é observada; a seção na origem é parcialmente estimada (etapa 08). A diferença de cada
    zona é distribuída proporcionalmente, respeitando 0 <= Cs <= Ns; o resto (se houver) vai às seções com folga.
    Devolve (Cs ajustado, número de zonas ajustadas, soma absoluta dos ajustes).
    """
    Cs = Cs.astype(float).copy()
    soma = np.bincount(zona_s, Cs, len(alvo_zona))
    dif = alvo_zona - soma
    zonas = np.flatnonzero(np.abs(dif) > 1e-9)
    total = 0.0
    for z in zonas:
        m = np.flatnonzero(zona_s == z)
        d = dif[z]
        for _ in range(50):
            folga = (Ns[m] - Cs[m]) if d > 0 else Cs[m]
            if folga.sum() <= 1e-12 or abs(d) < 1e-9:
                break
            passo = np.minimum(folga, abs(d) * folga / folga.sum())
            Cs[m] += np.sign(d) * passo
            d -= np.sign(d) * passo.sum()
        total += abs(dif[z])
    return Cs, len(zonas), float(total)
