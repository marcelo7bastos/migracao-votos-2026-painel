"""Testes sintéticos da etapa 12. Uso: python -X utf8 scripts/testes_12_sinteticos.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exposicao12 as e  # noqa: E402


def testes():
    res = []

    def ok(nome, cond, det=""):
        res.append((nome, bool(cond), det))

    # exemplo manual: 2 seções
    N = np.array([100.0, 100.0]); F = np.array([80.0, 20.0]); V = np.array([30.0, 10.0])
    ok("Exposição dos votos ao perfil (exemplo manual): 0,75·0,8 + 0,25·0,2 = 0,65", abs(e.exposicao_votos(V, F, N) - 0.65) < 1e-12)
    ok("Exposição do perfil à votação (exemplo manual): 0,8·0,3 + 0,2·0,1 = 0,26", abs(e.exposicao_perfil(V, F, N) - 0.26) < 1e-12)
    ok("Os dois índices são assimétricos (medem coisas diferentes)", abs(e.exposicao_votos(V, F, N) - e.exposicao_perfil(V, F, N)) > 0.1)
    # se a votação é independente do perfil entre seções, E_v = proporção média do grupo (ponderada pelos votos)
    rng = np.random.default_rng(12)
    N = rng.integers(100, 400, 5000).astype(float); F = np.floor(N * rng.uniform(0.1, 0.6, N.size)); V = N * 0.4
    ok("Sem associação (votos proporcionais aos aptos), E_v = Σ F / Σ N", abs(e.exposicao_votos(V, F, N) - F.sum() / N.sum()) < 1e-9)
    # pesos nulos -> indefinido
    ok("Soma dos pesos igual a zero → índice indefinido (NaN), não zero", np.isnan(e.ponderada(np.zeros(3), np.ones(3))))
    # decomposição exata
    w1, w2 = rng.random(1000), rng.random(1000); p1, p2 = rng.random(1000), rng.random(1000)
    a, b, tot = e.decompor(w1, p1, w2, p2)
    ok("Decomposição simétrica: pesos + composição = E2 − E1 (exata)", abs(a + b - tot) < 1e-12, f"{a + b - tot:.1e}")
    a, b, tot = e.decompor(w1, p1, w2, p1)
    ok("Perfil igual nos dois turnos (cadastro) → efeito de composição nulo", abs(b) < 1e-15)
    a, b, tot = e.decompor(w1, p1, w1, p2)
    ok("Pesos iguais nos dois turnos → efeito dos pesos nulo", abs(a) < 1e-15)
    return res


if __name__ == "__main__":
    r = testes()
    for nome, p, d in r:
        print("OK   " if p else "FALHA", nome, d)
    sys.exit(0 if all(p for _, p, _ in r) else 1)
