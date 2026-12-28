"""Azulejos pintados à mão: faixa de ornamento que se repete, vinheta de capítulo e emblema.
Uso: python3 azulejos.py pasta"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
from tinta import *

pasta = pathlib.Path(sys.argv[1]); r = np.random.default_rng(3)
esmalte, escuro, medio, claro = cor("#f3f7ff"), cor("#17328a"), cor("#2f5cc4"), cor("#8fb0ec")

def gota(T, a, b, larg, c, abre=.0, dentro=None):
    """Pétala: pinceladas que saem de a, engordam e fecham em b."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; n = np.array([-d[1], d[0]]) / np.hypot(*d)
    for k in np.linspace(-1, 1, max(3, int(larg / 7))):
        q = curva([a, a + d * .5 + n * k * larg * .36, b], 14)
        T.pincelada(q, larg * .40, mistura(c, claro, max(0, k) * .35), carga=1.35, seca=.35, relevo=.4, ponta=1, var=.02, molha=.1, dentro=dentro)

def ladrilho(T, x, y, L):
    c = x + L / 2, y + L / 2
    m = np.zeros((T.h, T.w), "u1"); m[int(y) + 3:int(y + L) - 3, int(x) + 3:int(x + L) - 3] = 1
    P = lambda a, q: (c[0] + np.cos(a) * q * L, c[1] + np.sin(a) * q * L)
    for k in range(4):                                  # quartos de roseta nos cantos: fecham com o vizinho
        a = np.pi / 4 + k * np.pi / 2; ox, oy = c[0] + np.sign(np.cos(a)) * L / 2, c[1] + np.sign(np.sin(a)) * L / 2
        for q, lg, cc in ((.29, .035, escuro), (.225, .075, claro), (.12, .16, medio)):
            arco = [(ox + np.cos(t) * q * L, oy + np.sin(t) * q * L) for t in np.linspace(a + np.pi - .85, a + np.pi + .85, 16)]
            T.pincelada(arco, lg * L, cc, carga=1.3, seca=.25, relevo=.35, dentro=m, var=.02, molha=.05)
    for k in range(4):                                  # flor em cruz
        a = k * np.pi / 2
        gota(T, P(a, .06), P(a, .43), .21 * L, medio, dentro=m)
        T.pincelada([P(a, .10), P(a, .24), P(a, .36)], .022 * L, escuro, relevo=.3, ponta=1, dentro=m)
        for s in (-1, 1):
            q = curva([P(a, .10), P(a + s * .34, .27), P(a, .455)], 12)
            T.pincelada(q, .020 * L, escuro, carga=1.4, seca=.2, relevo=.3, ponta=1, dentro=m)
        b = a + np.pi / 4
        gota(T, P(b, .07), P(b, .235), .085 * L, escuro, dentro=m)
    for q, cc, k in ((.045, escuro, 40), (.022, esmalte, 16)):
        for _ in range(k):
            a, d = r.uniform(0, 7), np.sqrt(r.random()) * q
            p = np.array(P(a, d)); u = np.array([-np.sin(a), np.cos(a)]) * L * .022
            T.pincelada([p - u, p, p + u], L * .022, cc, carga=1.5, relevo=.4, molha=0, ponta=1)

def rejunte(T, x, y, L):
    for (a, b) in (((x, y), (x + L, y)), ((x + L, y), (x + L, y + L)), ((x, y + L), (x + L, y + L)), ((x, y), (x, y + L))):
        T.pincelada([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], 5, cor("#c6d4ee"), carga=1.6, seca=0, relevo=.05, var=.01, molha=0)

def fundo(T):
    plano = np.empty((T.h, T.w, 3)); plano[:] = esmalte
    plano *= (1 - .05 * nuvem(T.h, T.w, 160, 3, 9))[..., None]
    T.camada(plano, nuvem(T.h, T.w, 200, 2, 8) * 6, 40, 6, 0, relevo=.16, var=.010, carga=1.4, molha=.1)

L = 240                                                 # faixa: quatro ladrilhos diferentes, emenda no rejunte
T = Tela(L * 4, L, esmalte, 2); fundo(T)
for i in range(4): ladrilho(T, i * L, 0, L)
for i in range(4): rejunte(T, i * L, 0, L)
T.luz(.7, .03).save(pasta / "faixa.png")

T = Tela(640, 640, esmalte, 4); fundo(T); c = 320       # vinheta: moldura com centro livre para o número
for k in range(4):
    a = k * np.pi / 2; R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); g = lambda *p: [tuple(R @ np.array(q, float) + c) for q in p]
    for d, lg, cc in ((-292, 20, escuro), (-266, 9, medio)):
        T.pincelada(g((-300, d), (0, d), (300, d)), lg, cc, carga=1.5, seca=.1, relevo=.4, molha=0)
    for s in (-1, 1):                                   # ramo de oliveira saindo do canto
        ramo = curva([(-232, -232), (-150, -236), (-70, -214), (-14, -226)], 14)
        ramo = ramo if s == 1 else ramo[:, ::-1]
        T.pincelada(g(*ramo), 7, escuro, relevo=.4, ponta=2)
        for i, q in enumerate(range(8, len(ramo) - 2, 5)):
            p, d = ramo[q], ramo[q + 2] - ramo[q - 2]; d = d / np.hypot(*d); n = np.array([-d[1], d[0]]) * (1 if i % 2 else -1)
            f = p + d * 26 + n * 21
            gota(T, *g(p, f), 15, medio if i % 3 else escuro)
    gota(T, *g((-250, -250), (-196, -196)), 32, escuro)
T.luz(.7, .03).resize((420, 420), Image.LANCZOS).save(pasta / "vinheta.png")
