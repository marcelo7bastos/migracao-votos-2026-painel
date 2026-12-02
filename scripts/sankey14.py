"""Etapa 14 — diagramas de Sankey e gráfico de limites em SVG (sem bibliotecas externas).

Cores: três matizes categóricos validados para todos os pares (paleta de referência, slots 1–3) e dois cinzas neutros.
Identidade nunca só por cor: todos os nós têm rótulo direto; cada fluxo tem dica (<title>) com o valor; há tabela.
"""
from html import escape

ORIGENS = ["flavio", "lula", "cury", "renan", "caiado", "zema", "outros", "branco", "nulo", "abstencao"]
DESTINOS = ["flavio", "lula", "branco", "nulo", "abstencao"]
NOME = {"flavio": "Flávio", "lula": "Lula", "cury": "Cury", "renan": "Renan", "caiado": "Caiado", "zema": "Zema",
        "outros": "Outros 6", "branco": "Branco", "nulo": "Nulo", "abstencao": "Abstenção"}
GRUPO = {"flavio": "flavio", "lula": "lula", "cury": "outros", "renan": "outros", "caiado": "outros", "zema": "outros",
         "outros": "outros", "branco": "bn", "nulo": "bn", "abstencao": "abst"}

CSS = """
.viz-root { color-scheme: light; --surface-1:#ffffff; --text-primary:#191919; --text-secondary:#666666; --grid:#e5e5e5;
  --s-flavio:#257de0; --s-lula:#f47230; --s-outros:#00b894; --s-bn:#b8b8b8; --s-abst:#7a7a7a; }
@media (prefers-color-scheme: dark) { :root:where(:not([data-theme="light"])) .viz-root { color-scheme: dark; --surface-1:#191919;
  --text-primary:#efefef; --text-secondary:#9c9c9c; --grid:#333333; --s-flavio:#338ced; --s-lula:#e76624; --s-outros:#00a888; --s-bn:#5c5c5c; --s-abst:#8a8a8a; } }
:root[data-theme="dark"] .viz-root { color-scheme: dark; --surface-1:#191919; --text-primary:#efefef; --text-secondary:#9c9c9c; --grid:#333333;
  --s-flavio:#338ced; --s-lula:#e76624; --s-outros:#00a888; --s-bn:#5c5c5c; --s-abst:#8a8a8a; }
.viz-root svg text { fill: var(--text-primary); font: 12px system-ui, sans-serif; }
.viz-root svg text.sec { fill: var(--text-secondary); font-size: 11px; }
.viz-root .lk { fill-opacity: .45; } .viz-root .lk:hover { fill-opacity: .8; }
"""


def br(x, casas=0):
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mi(x):
    return br(x / 1e6, 2) + " mi"


def sankey_svg(F, titulo, largura=520, altura=560, x0=110, x1=410, gap=6, larg_no=14):
    """F: matriz 10 × 5 de fluxos nacionais. Devolve o SVG (string)."""
    tot_o = [sum(F[i]) for i in range(10)]
    tot_d = [sum(F[i][j] for i in range(10)) for j in range(5)]
    total = sum(tot_o)
    topo, util = 40, altura - 110
    esc_o = (util - gap * 9) / total
    esc_d = (util - gap * 4) / total
    y_o, y = [], topo
    for v in tot_o:
        y_o.append(y); y += v * esc_o + gap
    y_d, y = [], topo
    for v in tot_d:
        y_d.append(y); y += v * esc_d + gap
    partes = [f'<svg viewBox="0 0 {largura} {altura}" width="100%" role="img" aria-label="{escape(titulo)}">',
              f'<text x="{largura / 2}" y="18" text-anchor="middle" style="font-weight:600">{escape(titulo)}</text>',
              f'<text class="sec" x="{x0}" y="32" text-anchor="end">1º turno</text><text class="sec" x="{x1 + larg_no}" y="32">2º turno</text>']
    off_o = list(y_o)
    off_d = list(y_d)
    for i, o in enumerate(ORIGENS):
        for j, d in enumerate(DESTINOS):
            v = F[i][j]
            if v <= 0:
                continue
            ho, hd = v * esc_o, v * esc_d
            ya, yb = off_o[i], off_d[j]
            xa, xb = x0 + larg_no, x1
            xm = (xa + xb) / 2
            path = (f"M{xa:.1f},{ya:.1f} C{xm:.1f},{ya:.1f} {xm:.1f},{yb:.1f} {xb:.1f},{yb:.1f} L{xb:.1f},{yb + hd:.1f} "
                    f"C{xm:.1f},{yb + hd:.1f} {xm:.1f},{ya + ho:.1f} {xa:.1f},{ya + ho:.1f} Z")
            partes.append(f'<path class="lk" d="{path}" fill="var(--s-{GRUPO[o]})"><title>{NOME[o]} → {NOME[d]}: {br(v)} ({br(100 * v / tot_o[i], 1)}% de {NOME[o]})</title></path>')
            off_o[i] += ho; off_d[j] += hd
    def sem_colisao(centros, passo=14):
        """Afasta os rótulos para que fiquem a pelo menos `passo` px uns dos outros (ordem preservada)."""
        out = []
        for c in centros:
            out.append(max(c, out[-1] + passo) if out else c)
        return out
    rot_o = sem_colisao([y_o[i] + tot_o[i] * esc_o / 2 + 4 for i in range(10)])
    rot_d = sem_colisao([y_d[j] + tot_d[j] * esc_d / 2 + 4 for j in range(5)])
    for i, o in enumerate(ORIGENS):
        h = tot_o[i] * esc_o
        partes.append(f'<rect x="{x0}" y="{y_o[i]:.1f}" width="{larg_no}" height="{max(h, 1):.1f}" rx="2" fill="var(--s-{GRUPO[o]})"><title>{NOME[o]}: {br(tot_o[i])}</title></rect>')
        partes.append(f'<text x="{x0 - 6}" y="{rot_o[i]:.1f}" text-anchor="end">{NOME[o]} <tspan class="sec">{mi(tot_o[i])}</tspan></text>')
    for j, d in enumerate(DESTINOS):
        h = tot_d[j] * esc_d
        partes.append(f'<rect x="{x1}" y="{y_d[j]:.1f}" width="{larg_no}" height="{max(h, 1):.1f}" rx="2" fill="var(--s-{GRUPO[d]})"><title>{NOME[d]}: {br(tot_d[j])}</title></rect>')
        partes.append(f'<text x="{x1 + larg_no + 6}" y="{rot_d[j]:.1f}">{NOME[d]} <tspan class="sec">{mi(tot_d[j])}</tspan></text>')
    partes.append("</svg>")
    return "\n".join(partes)


def limites_svg(itens, titulo, largura=1000, alt_linha=34):
    """itens: lista de dicts {rotulo, lo, hi, pontos: {nome: valor}, faixa: (a, b) opcional}. Escala comum em milhões."""
    marg_e, marg_d, topo = 230, 30, 46
    altura = topo + alt_linha * len(itens) + 40
    vmax = max(max(it["hi"], *it["pontos"].values(), *(it.get("faixa") or (0, 0))) for it in itens)
    esc = (largura - marg_e - marg_d) / vmax
    X = lambda v: marg_e + v * esc
    formas = {"B0": ("circle", "var(--text-secondary)"), "Modelo": ("rect", "var(--s-flavio)")}
    p = [f'<svg viewBox="0 0 {largura} {altura}" width="100%" role="img" aria-label="{escape(titulo)}">',
         f'<text x="{largura / 2}" y="18" text-anchor="middle" style="font-weight:600">{escape(titulo)}</text>']
    passo = 10 ** len(str(int(vmax / 1e6))) * 1e6 / 10 if vmax > 1e7 else 1e6
    v = 0.0
    while v <= vmax:
        p.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{topo - 6}" y2="{altura - 34}" stroke="var(--grid)"/>'
                 f'<text class="sec" x="{X(v):.1f}" y="{altura - 18}" text-anchor="middle">{br(v / 1e6, 0)} mi</text>')
        v += passo
    for k, it in enumerate(itens):
        y = topo + k * alt_linha + alt_linha / 2
        p.append(f'<text x="{marg_e - 10}" y="{y + 4:.1f}" text-anchor="end">{escape(it["rotulo"])}</text>')
        p.append(f'<line x1="{X(it["lo"]):.1f}" x2="{X(it["hi"]):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="var(--text-secondary)" stroke-width="2"><title>Limites de identificação: {br(it["lo"])} a {br(it["hi"])}</title></line>')
        if it.get("faixa"):
            a, b = it["faixa"]
            p.append(f'<rect x="{X(a):.1f}" y="{y - 6:.1f}" width="{max(X(b) - X(a), 2):.1f}" height="12" rx="4" fill="var(--s-flavio)" fill-opacity=".25"><title>Modelo nos cenários admissíveis de comparecimento: {br(a)} a {br(b)}</title></rect>')
        for nome, val in it["pontos"].items():
            forma, cor = formas.get(nome, ("circle", "var(--text-primary)"))
            if forma == "circle":
                p.append(f'<circle cx="{X(val):.1f}" cy="{y:.1f}" r="5" fill="{cor}" stroke="var(--surface-1)" stroke-width="2"><title>{nome}: {br(val)}</title></circle>')
            else:
                p.append(f'<rect x="{X(val) - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" rx="2" fill="{cor}" stroke="var(--surface-1)" stroke-width="2"><title>{nome}: {br(val)}</title></rect>')
    p.append("</svg>")
    return "\n".join(p)
