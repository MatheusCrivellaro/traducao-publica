"""Ornamento: faixa pintada de ramo, romãs e flores que se repete sem emenda, para barra de página, borda ou papel de parede.

Uso: python3 faixa_ramos.py saida.png [largura de uma repetição]"""
import _caminho
import numpy as np
from cena import *

saida, larg = argumentos(1000); U = 1.5                                                                  # pinta uma repetição e meia; o ramo sai igual em todas
ALT = .30; c = Cena(int(larg * U), ALT / U, dict(luz="#fff3d6", sombra="#5b4a52", escuro="#2d2a26", cal="#f1e3c6", areia="#e4cda2", oliva="#5f6d3a", folha="#8a9650", ramo="#6d4a30", romã="#b23a2e", rubi="#7c2230", brasa="#e2814a", anil="#3d5f86", nuvem="#8fb0c4"), fundo="areia", semente=2)
X, Y = c.X * U, c.Y * U                                                                                  # agora x=1 é uma repetição
v = c.ruido(.05, 4, 1, (2, 1)); ref = c.rampa(.25 + .6 * v, ("areia", "cal", "luz")); c.pinta(ref, .25 * (c.ruido(.12, 3, 2) - .5) + .35 * np.sin(X * 9), np.full_like(X, .3), solto=.8)


def uma(dx, r):
    k_ = lambda p: (np.asarray(p, float) + [dx, 0]) / U; T = lambda pts, w, *k, **q: c.toque(k_(pts), w / U, *k, **q); eixo = lambda x: ALT / 2 + .047 * np.sin(2 * np.pi * x)
    for y, s in ((.022, 1), (ALT - .022, -1)):                                                           # filetes: traços que se emendam, à mão
        for x in np.arange(0, 1, 1 / 9): T([(x - .012, y), (x + .06, y + r.normal(0, .0010)), (x + .123, y)], .0075, "anil", "nuvem", seca=.35)
        for x in np.arange(0, 1, 1 / 24): T([(x + .012, y + s * .014), (x + .030, y + s * .0155)], .0062, "brasa", "romã", forma=1)
    def folha(p, g, l, luz):
        w = np.array([np.cos(g), np.sin(g)]); n = np.array([-w[1], w[0]]); p = np.asarray(p)
        for s, k in ((.13, "oliva"), (-.13, "folha" if luz else c.c("oliva") * .75)): T([p, p + w * l * .5 + n * l * s, p + w * l], l * .24, k, "luz" if luz and s < 0 and r.random() < .5 else None, forma=1, seca=.1)
        T([p, p + w * l * .85], .0022, c.c("oliva") * .6, forma=2)
    for x0 in np.arange(0, 1, 1 / 8): x = np.linspace(x0 - .012, x0 + .137, 6); T(np.stack([x, eixo(x) + r.normal(0, .0008)], 1), .0085, "ramo", "escuro", seca=0, molha=.02)      # em trechos: num traço só, a tinta do pincel acaba
    for i, x in enumerate(np.arange(.03, 1, 1 / 14)):
        s = 1 if i % 2 else -1; g = np.arctan(.047 * 2 * np.pi * np.cos(2 * np.pi * x)); folha((x, eixo(x)), g + s * r.uniform(.55, .95), r.uniform(.052, .072), s < 0)
        if i % 2 == 0: folha((x + .02, eixo(x + .02)), g - s * r.uniform(.7, 1.1), r.uniform(.036, .050), s > 0)
    for x, s in ((.25, -1), (.75, 1)):                                                                    # romãs penduradas na barriga da curva
        o = np.array([x, eixo(x) + s * .058]); T([(x - .006, eixo(x)), (x + .004, eixo(x) + s * .015), o - [0, s * .022]], .0045, "ramo", seca=0)
        for g in np.linspace(-1, 1, 9): h = .031 * np.sqrt(1 - .8 * g * g); T([o + [g * .026, -h], o + [g * .034, 0], o + [g * .026, h]], .011, c.rampa(np.array(np.clip(.60 - .50 * g + r.normal(0, .06), 0, 1)), ("rubi", "romã", "romã", "brasa")), forma=1, seca=.05, molha=.2)
        T([o + [-.013, -.014], o + [-.016, -.004]], .0075, "luz", "brasa", forma=1, relevo=1.8, molha=.3)
        for g in (-.5, 0, .5): T([o + [g * .010, s * .028], o + [g * .026, s * .043]], .0065, "rubi", "romã", forma=2)
    for x, s in ((.01, 1), (.50, -1), (.135, 1), (.365, 1), (.635, -1), (.885, -1)):                     # flores de cinco toques
        o = np.array([x, eixo(x) + s * (.040 if x in (.01, .50) else .055)]); T([(x, eixo(x)), o], .0030, "oliva", seca=0)
        for g in np.arange(5) * 1.2566 + r.uniform(0, 1): T([o, o + .0085 * np.array([np.cos(g), np.sin(g)]), o + .0165 * np.array([np.cos(g), np.sin(g)])], .0105, "nuvem", "anil" if r.random() < .5 else "luz", forma=1, molha=.1)
        T([o - [.002, 0], o + [.002, 0]], .0070, "brasa", forma=1, relevo=1.9)


base = c.T.id
for dx in (-1, 0, 1): c.T.id, c.r = base, np.random.default_rng(7); uma(dx, np.random.default_rng(5))      # mesmos sorteios: cada repetição sai igual
L = int(larg); emenda(c.fim(), L // 5, L, L // 8).save(saida); print(saida, "uma repetição de", L, "px")
