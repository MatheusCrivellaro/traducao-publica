"""Desenha a TP Sans a partir da Hanken Grotesk (OFL).

A forma da casa é a pétala do azulejo: dois cantos redondos, dois em ponta. Toda ponta de traço
arredonda o canto de cima à esquerda ou o de baixo à direita, e todo pingo vira uma pétala.

    pip install fonttools brotli skia-pathops
    python3 gerar.py normal.woff2 italic.woff2 pasta_de_saida
"""
import math, sys
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

PINGOS = {"i", "j", "period", "colon", "semicolon", "exclam", "exclamdown", "question", "questiondown",
          "periodcentered", "ellipsis", "dieresis", "adieresis", "udieresis", "edieresis", "idieresis", "odieresis",
          "Adieresis", "Udieresis", "Edieresis", "Idieresis", "Odieresis", "divide"}
INTEIROS = {"one", "comma", "quotesingle", "quotedbl", "quoteleft", "quoteright", "quotedblleft", "quotedblright", "quotesinglbase", "quotedblbase"}
K = .5523                                           # cúbica que imita o quarto de círculo


def contornos(fonte, nome):
    gs = fonte.getGlyphSet(); rec = DecomposingRecordingPen(gs); gs[nome].draw(rec)
    p = pathops.Path(); rec.replay(p.getPen(glyphSet=gs)); p.simplify(fix_winding=True, keep_starting_points=False)
    fora = []
    for c in p.contours:
        segs, ini, at = [], None, None
        for op, pts in c.segments:
            if op == "moveTo": ini = at = pts[0]
            elif op == "lineTo":
                if math.dist(at, pts[0]) > .5: segs.append([at, pts[0]])
                at = pts[0]
            elif op == "qCurveTo":
                pts = list(pts)
                if pts[-1] is None:                 # contorno só de curvas, sem ponto de partida
                    pts.pop(); ini = at = ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2); pts.append(ini)
                for i, q in enumerate(pts[:-1]):
                    fim = pts[-1] if i == len(pts) - 2 else ((q[0] + pts[i + 1][0]) / 2, (q[1] + pts[i + 1][1]) / 2)
                    segs.append([at, q, fim]); at = fim
            elif op == "curveTo": segs.append([at, *pts]); at = pts[-1]
        if ini and at and math.dist(at, ini) > .5: segs.append([at, ini])
        if segs: fora.append(segs)
    return fora


def area(segs):
    pts = [p for s in segs for p in s[:-1]]
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2


def corta(s, t):
    """Divide a curva ou reta em t."""
    esq, dir_, p = [s[0]], [s[-1]], s
    while len(p) > 1:
        p = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(p, p[1:])]
        esq.append(p[0]); dir_.insert(0, p[-1])
    return esq, dir_


def comp(s): return sum(math.dist(a, b) for a, b in zip(s, s[1:]))
def uni(a, b): d = math.dist(a, b) or 1; return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)


def apara(segs, haste, forca, sinal):
    n = len(segs); quina = []
    for i in range(n):                              # quina entre segs[i-1] e segs[i]
        a, b = segs[i - 1], segs[i]; u, v = uni(a[-2], a[-1]), uni(b[0], b[1])
        giro = (u[0] * v[1] - u[1] * v[0]) * sinal; cos = u[0] * v[0] + u[1] * v[1]
        quina.append((giro > .72 and abs(cos) < .42, (u[0] - v[0], u[1] - v[1])))
    ini, fim = [None] * n, [None] * n
    for i in range(n):
        ok, (dx, dy) = quina[i]
        if not ok or dx * dy >= -.12: continue      # só cima-esquerda e baixo-direita
        a, b = segs[i - 1], segs[i]
        ta = len(a) == 2 and .45 * haste < comp(a) < 1.75 * haste and quina[i - 1][0]
        tb = len(b) == 2 and .45 * haste < comp(b) < 1.75 * haste and quina[(i + 1) % n][0]
        if not (ta or tb): continue
        r = forca * min(comp(a) if ta else 9e9, comp(b) if tb else 9e9); r = min(r, comp(a) * .9, comp(b) * .9)
        fim[i - 1] = min(.95, r / comp(a)); ini[i] = min(.95, r / comp(b))
    novo = []
    for i, s in enumerate(segs):
        t0, t1 = ini[i] or 0, 1 - (fim[i] or 0)
        if t1 - t0 < .02: t1 = t0 + .02
        s1 = corta(s, t1)[0] if t1 < 1 else s; s2 = corta(s1, t0 / t1)[1] if t0 else s1
        novo.append((s2, s[-1] if fim[i] else None))
    saida = []
    for i, (s, q) in enumerate(novo):
        saida.append(s)
        if q:
            f = novo[(i + 1) % n][0][0]; a = s[-1]
            saida.append([a, (a[0] + (q[0] - a[0]) * K, a[1] + (q[1] - a[1]) * K), (f[0] + (q[0] - f[0]) * K, f[1] + (q[1] - f[1]) * K), f])
    return saida


def petala(segs, cresce, ponta):
    xs, ys = [p[0] for s in segs for p in s], [p[1] for s in segs for p in s]
    cx, cy, l = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, max(max(xs) - min(xs), max(ys) - min(ys)) / 2 * cresce
    base = min(ys); cy = base + l if abs(base) < 12 else cy
    x0, x1, y0, y1, r = cx - l, cx + l, cy - l, cy + l, 2 * l * ponta
    return [[(x0, y0), (x0, y1 - r)], [(x0, y1 - r), (x0, y1 - r + r * K), (x0 + r - r * K, y1), (x0 + r, y1)], [(x0 + r, y1), (x1, y1)],
            [(x1, y1), (x1, y0 + r)], [(x1, y0 + r), (x1, y0 + r - r * K), (x1 - r + r * K, y0), (x1 - r, y0)], [(x1 - r, y0), (x0, y0)]]


def faz(origem, peso, saida, estilo, forca):
    f = instantiateVariableFont(TTFont(origem), {"wght": peso}); glyf, hmtx = f["glyf"], f["hmtx"]
    xs = [p[0] for s in contornos(f, "l")[0] for p in s]; ys = [p[1] for s in contornos(f, "l")[0] for p in s]
    haste = (max(xs) - min(xs)) if "Italic" not in estilo else (max(xs) - min(xs)) * .5
    xis = max(p[1] for s in contornos(f, "x") for q in s for p in q)
    novos = {}
    for nome in f.getGlyphOrder():
        cs = contornos(f, nome)
        if not cs: continue
        pen = TTGlyphPen(None); from_cu = Cu2QuPen(pen, .6)
        maior = max(cs, key=lambda s: abs(area(s))); sinal = 1 if area(maior) > 0 else -1
        for s in cs:
            px, py = [p[0] for q in s for p in q], [p[1] for q in s for p in q]; w, h = max(px) - min(px), max(py) - min(py)
            if nome == "semicolon" and min(py) < -5: pass
            elif nome in PINGOS and w < haste * 2.1 and .75 < w / max(h, 1) < 1.33: s = petala(s, 1.0, .36 if nome in ("i", "j") else .22)          # mais pontudo que isso, o i parece í
            elif nome not in INTEIROS and not (len(nome) > 1 and min(py) > xis * 1.02): s = apara(s, haste, forca, sinal)   # acento fica inteiro
            if nome == "iacute" and min(py) > xis * 1.02: s = [[(x - 42, y) for x, y in q] for q in s]                     # longe da letra seguinte
            from_cu.moveTo(s[0][0])
            for q in s:
                if len(q) == 2: from_cu.lineTo(q[1])
                elif len(q) == 3: from_cu.qCurveTo(*q[1:])
                else: from_cu.curveTo(*q[1:])
            from_cu.closePath()
        g = pen.glyph(); novos[nome] = g
    for nome, g in novos.items():
        larg, _ = hmtx[nome]; glyf[nome] = g; g.recalcBounds(glyf); hmtx[nome] = (larg, g.xMin)
    for t in ("fpgm", "prep", "cvt ", "gasp", "STAT", "HVAR", "MVAR"):
        if t in f: del f[t]
    nm = f["name"]; antes = nm.getDebugName(0) or "Copyright 2021 The Hanken Grotesk Project Authors (https://github.com/marcologous/hanken-grotesk)"; nm.names = []
    for i, t in {0: antes + ". TP Sans: alterada em 2026 para a Tradução Pública.", 1: "TP Sans", 2: estilo, 3: f"TP Sans {estilo} 1.0", 4: f"TP Sans {estilo}", 5: "Version 1.000", 6: f"TPSans-{estilo}",
                 13: "This Font Software is licensed under the SIL Open Font License, Version 1.1.", 14: "https://openfontlicense.org"}.items():
        nm.setName(t, i, 3, 1, 0x409)
    f["OS/2"].usWeightClass = peso; f.flavor = "woff2"; f.save(f"{saida}/TPSans-{estilo}.woff2")


if __name__ == "__main__":
    normal, italico, pasta = sys.argv[1:4]
    # no texto corrido o corte é leve; no título, bem visível
    for origem, peso, estilo, forca in ((normal, 400, "Regular", .55), (normal, 600, "SemiBold", .62), (normal, 700, "Bold", .72), (italico, 400, "Italic", .5)):
        faz(origem, peso, pasta, estilo, forca)
