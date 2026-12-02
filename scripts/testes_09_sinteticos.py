"""Testes sintéticos da etapa 09 (IPF com capacidade). Uso: python -X utf8 scripts/testes_09_sinteticos.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ipf09 as m  # noqa: E402


def zona_sintetica(rng, S=40, G=12, interacao=0.0, zeros=0.3):
    """Uma zona com S seções e G grupos; verdade p_sg = σ(α_s + β_g + interacao · u_s · v_g)."""
    N = rng.poisson(rng.gamma(2.0, 6.0, (S, G)))
    N[rng.random((S, G)) < zeros] = 0
    alfa, beta = rng.normal(1.2, 0.5, S), rng.normal(0, 0.8, G)
    u, v = rng.normal(0, 1, S), rng.normal(0, 1, G)
    p = m.sigmoide(alfa[:, None] + beta[None, :] + interacao * u[:, None] * v[None, :])
    ss, gg = np.nonzero(N)
    n = N[ss, gg]
    verdade = n * p[ss, gg]
    return n, ss, gg, verdade, S, G


def margens(n, ss, gg, c, S, G):
    return np.bincount(ss, c, S), np.bincount(gg, c, G)


def testes():
    res = []

    def ok(nome, cond, det=""):
        res.append((nome, bool(cond), det))

    rng = np.random.default_rng(20261202)
    # 1. verdade sem interação: o IPF recupera exatamente
    n, ss, gg, v, S, G = zona_sintetica(rng)
    Cs, Cg = margens(n, ss, gg, v, S, G)
    c, d = m.ipf(n, ss, gg, Cs, Cg, tol=1e-8)
    ok("Verdade sem interação: IPF recupera as células (erro máx. < 1e-5 pessoa)", np.abs(c - v).max() < 1e-5, f"{np.abs(c - v).max():.2e}")
    ok("IPF converge e reproduz as margens de seção e de grupo", d["convergiu"] and d["erro_max_secao"] < 1e-8 and d["erro_max_grupo"] < 1e-8, str(d))
    # 2. capacidade e não negatividade
    ok("0 <= comparecimento <= cadastro em todas as células", (c >= -1e-12).all() and (c <= n + 1e-9).all())
    # 3. sementes de forma produto dão a mesma solução (unicidade)
    taxa_g = Cg / np.bincount(gg, n, G)
    c2, _ = m.ipf(n, ss, gg, Cs, Cg, p0=taxa_g[gg], tol=1e-8)
    ok("Semente só por grupo (forma produto) = semente constante (solução única)", np.abs(c - c2).max() < 1e-5, f"{np.abs(c - c2).max():.2e}")
    # 4. zeros estruturais e grupos extremos
    Cg0 = Cg.copy(); Ng = np.bincount(gg, n, G)
    Cg0[0] = 0.0; Cg0[1] = Ng[1]
    Cs0 = Cs.copy()
    # ajusta seções para manter a soma igual (verdade modificada: grupo 0 ninguém vota, grupo 1 todos votam)
    v0 = v.copy(); v0[gg == 0] = 0; v0[gg == 1] = n[gg == 1]
    Cs0, Cg0 = margens(n, ss, gg, v0, S, G)
    c0, d0 = m.ipf(n, ss, gg, Cs0, Cg0, tol=1e-6, max_iter=5000)
    ok("Grupo em que ninguém compareceu fica com zero em todas as seções", np.abs(c0[gg == 0]).max(initial=0) < 1e-9)
    ok("Grupo em que todos compareceram fica com abstenção zero", np.abs(c0[gg == 1] - n[gg == 1]).max(initial=0) < 1e-6)
    # 5. verdade com interação: margens exatas; IPF erra menos que as regras ingênuas
    e_ipf, e_sec, e_grp = [], [], []
    for _ in range(30):
        n, ss, gg, v, S, G = zona_sintetica(rng, interacao=0.6)
        Cs, Cg = margens(n, ss, gg, v, S, G)
        c, d = m.ipf(n, ss, gg, Cs, Cg, tol=1e-7)
        Ns, Ng = np.bincount(ss, n, S), np.bincount(gg, n, G)
        e_ipf.append(np.abs(c - v).sum() / v.sum())
        e_sec.append(np.abs(n * (Cs / Ns)[ss] - v).sum() / v.sum())
        e_grp.append(np.abs(n * (Cg / Ng)[gg] - v).sum() / v.sum())
    ok("Com interação seção × grupo: IPF erra menos que taxa da seção e que taxa do grupo (média de 30 zonas)",
       np.mean(e_ipf) < min(np.mean(e_sec), np.mean(e_grp)),
       f"IPF {np.mean(e_ipf):.4f}, seção {np.mean(e_sec):.4f}, grupo {np.mean(e_grp):.4f}")
    # 6. semente estatística correta melhora quando a interação existe e é conhecida
    n, ss, gg, v, S, G = zona_sintetica(np.random.default_rng(7), S=80, interacao=0.8)
    Cs, Cg = margens(n, ss, gg, v, S, G)
    c_prop, _ = m.ipf(n, ss, gg, Cs, Cg, tol=1e-7)
    p_verd = v / n
    c_semente, _ = m.ipf(n, ss, gg, Cs, Cg, p0=p_verd, tol=1e-7)
    ok("Semente igual à verdade é preservada pelo IPF (erro ~ 0)", np.abs(c_semente - v).max() < 1e-4, f"{np.abs(c_semente - v).max():.2e}")
    ok("Semente com a interação verdadeira erra menos que a proporcional", np.abs(c_semente - v).sum() < np.abs(c_prop - v).sum())
    # 7. margens inviáveis (seção com mais comparecimento que cadastro): não converge e o diagnóstico acusa
    Cs_inv = Cs.copy(); Ns = np.bincount(ss, n, S); k = int(np.argmax(Ns)); Cs_inv[k] = Ns[k] + 5; Cs_inv[(k + 1) % S] -= 5
    _, d_inv = m.ipf(n, ss, gg, Cs_inv, Cg, max_iter=300)
    ok("Margens inviáveis: o diagnóstico acusa falta de convergência", not d_inv["convergiu"], str(d_inv))
    # 8. harmonização das seções com a zona
    zona_s = np.repeat([0, 1], [S // 2, S - S // 2])
    alvo = np.bincount(zona_s, Cs, 2) + np.array([7.0, -3.0])
    Ch, nz, tot = m.harmonizar_secoes(Cs, Ns, zona_s, alvo)
    ok("Harmonização: soma das seções = total da zona e 0 <= Cs <= Ns",
       np.allclose(np.bincount(zona_s, Ch, 2), alvo) and (Ch >= -1e-9).all() and (Ch <= Ns + 1e-9).all() and nz == 2 and abs(tot - 10) < 1e-9)
    # 9. transferência zona -> seção recupera b conhecido
    rng = np.random.default_rng(3)
    U, Gk = 400, 3
    Ru = rng.uniform(0.6, 0.9, U)
    b_v, a_v = np.array([0.5, 1.0, 1.6]), np.array([-0.3, 0.0, 0.4])
    grupo = np.repeat(np.arange(Gk), U); xr = np.tile(Ru, Gk)
    r = m.sigmoide(a_v[grupo] + b_v[grupo] * m.logit(xr))
    a_e, b_e = m.ajustar_transferencia(r, xr, np.ones_like(r), grupo, Gk)
    ok("Ajuste da relação grupo × taxa local recupera a e b conhecidos", np.allclose(b_e, b_v, atol=1e-6) and np.allclose(a_e, a_v, atol=1e-6), f"{b_e}")
    return res


if __name__ == "__main__":
    r = testes()
    for nome, p, d in r:
        print("OK   " if p else "FALHA", nome, d if (not p or d) else "")
    sys.exit(0 if all(p for _, p, _ in r) else 1)
