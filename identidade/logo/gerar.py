"""Desenha a logo: um azulejo com um livro aberto, feito de duas pétalas, e o sol em cima.

    python3 gerar.py      # grava os SVG nesta pasta
"""
import os, sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
AQUI = os.path.dirname(os.path.abspath(__file__))

# quadro de 96. As páginas são pétalas: redondas por fora, em ponta na lombada
AZULEJO = "M30 4H92V66A26 26 0 0 1 66 92H4V30A26 26 0 0 1 30 4Z"
PAGINAS = "M45.5 78V56C45.5 44 36 36 24 36H16V50C16 66 28 78 45.5 78Z M50.5 78V56C50.5 44 60 36 72 36H80V50C80 66 68 78 50.5 78Z"
SOL = "M48 14A10.5 10.5 0 1 1 48 35A10.5 10.5 0 1 1 48 14Z"


def letras(texto, tam, x, y, aperto=-.03):
    f = TTFont(f"{AQUI}/../letra/TPSans-Bold.woff2"); gs, mapa = f.getGlyphSet(), f.getBestCmap(); k = tam / f["head"].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in texto:
        g = mapa[ord(c)]; gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += gs[g].width * k + aperto * tam
    return pen.getCommands(), x


def svg(nome, larg, alt, corpo):
    open(f"{AQUI}/{nome}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg:.0f} {alt}" role="img" aria-label="Tradução Pública"><title>Tradução Pública</title>{corpo}</svg>\n')


def simbolo(fundo, frente):
    return f'<path fill="{fundo}" d="{AZULEJO}"/><path fill="{frente}" d="{PAGINAS} {SOL}"/>'


AZUL, CLARO = ("#1d46b8", "#fff"), ("#fff", "#17308a")

if __name__ == "__main__":
    svg("simbolo", 96, 96, simbolo(*AZUL))
    svg("simbolo-claro", 96, 96, simbolo(*CLARO))
    a, xa = letras("Tradução", 46, 116, 43); b, xb = letras("Pública", 46, 116, 89)
    for nome, cores, letra in (("logo", AZUL, "#142c78"), ("logo-clara", CLARO, "#fff")):
        svg(nome, max(xa, xb) + 4, 96, simbolo(*cores) + f'<path fill="{letra}" d="{a}{b}"/>')
