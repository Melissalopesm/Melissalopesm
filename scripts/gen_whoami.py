"""Gera assets/whoami.svg: o bloco 'whoami' em rosa e branco, sobre fundo escuro (legível no tema claro e no escuro do GitHub)."""
import os
from xml.sax.saxutils import escape

OUT = os.environ.get("OUT", "assets/whoami.svg")
KEY, STR, PUN, KW, ID = "#FFB3D6", "#FFFFFF", "#FFC9E2", "#FFB3D6", "#FFD6EA"

def s(t): return ("str", t)
def k(t): return ("key", t)
def p(t): return ("pun", t)

lines = [
    [("kw", "const "), ("id", "melissa"), p(" = {")],
    [p("  "), k("nome"), p(": "), s('"Melissa Lopes"'), p(",")],
    [p("  "), k("base"), p(": "), s('"São Paulo, Brasil 🇧🇷"'), p(",")],
    [p("  "), k("papel"), p(": ["), s('"Web Developer"'), p(", "), s('"Creative Coder"'), p("],")],
    [p("  "), k("empresa"), p(": "), s('"@Lissa.labs"'), p(",")],
    [p("  "), k("cor_favorita"), p(": "), s('"#FF69B4"'), p(",")],
    [p("  "), k("superpoder"), p(": "), s('"Transformar matemática, arte e estética em interfaces 📐🎨✨"'), p(",")],
    [p("  "), k("estudando"), p(": [")],
    [p("    "), s('"Ciência da Computação (iniciando!) 🎓"'), p(",")],
    [p("    "), s('"Arte generativa"'), p(", "), s('"Programação criativa"'), p(",")],
    [p("    "), s('"Machine Learning"')],
    [p("  ],")],
    [p("  "), k("status"), p(": "), s('"Compilando... e arrasando em produção 💅"')],
    [p("};")],
]
COL = {"str": STR, "key": KEY, "pun": PUN, "kw": KW, "id": ID}
LH, X0, Y0 = 27, 28, 44
H = Y0 + LH * (len(lines) - 1) + 28
W = 760
BG, BORDER = "#1F0F19", "#5A2342"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Quem sou eu: Melissa Lopes">']
o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{BG}" stroke="{BORDER}"/>')
for i, parts in enumerate(lines):
    y = Y0 + i * LH
    tsp = "".join('<tspan fill="%s">%s</tspan>' % (COL[kind], escape(txt)) for kind, txt in parts)
    o.append(f'<text x="{X0}" y="{y}" xml:space="preserve" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,Liberation Mono,monospace" font-size="16">{tsp}</text>')
o.append('</svg>')
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(o))
print("whoami.svg ok", W, H)
