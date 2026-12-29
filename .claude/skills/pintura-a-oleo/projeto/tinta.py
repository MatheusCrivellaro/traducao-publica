"""Motor de pintura a óleo da Tradução Pública. Requer numpy, Pillow e numba.

A tela guarda cor e relevo em separado. Cada pincelada tem cerdas com carga,
cor e altura próprias; a luz só entra no fim, em Tela.luz().
"""
import numpy as np
from numba import njit
from PIL import Image, ImageDraw


def cor(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def mistura(a, b, t):
    """Mistura de pigmentos: média geométrica da luz refletida (azul + amarelo puxa ao verde)."""
    a, b = (np.clip(x, .004, 1) ** 2.2 for x in (a, b))
    return np.exp(np.log(a) * (1 - t) + np.log(b) * t) ** (1 / 2.2)


def nuvem(h, w, escala, oitavas=5, semente=0, estica=(1, 1)):
    """Ruído suave de 0 a 1. `escala` é o tamanho da maior mancha, em pixels."""
    r, s, f = np.random.default_rng(semente), np.zeros((h, w)), 1.
    for i in range(oitavas):
        e = escala / 2 ** i
        g = r.random((max(2, int(h / e / estica[1]) + 3), max(2, int(w / e / estica[0]) + 3))).astype("f4")
        s += f * np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC))
        f *= .5
    lo, hi = np.percentile(s, (1, 99))
    return np.clip((s - lo) / (hi - lo), 0, 1)


def borra(a, r):
    """Desfoque de caixa, três passadas."""
    r = int(r)
    if r < 1:
        return a
    for _ in range(3):
        for ax in (0, 1):
            p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode="edge")
            c = np.cumsum(p, axis=ax)
            n = a.shape[ax]
            a = (np.take(c, range(2 * r + 1, 2 * r + 1 + n), ax) - np.take(c, range(n), ax)) / (2 * r + 1)
    return a


def mascara(h, w, pontos):
    im = Image.new("L", (w, h))
    ImageDraw.Draw(im).polygon([tuple(p) for p in pontos], fill=1)
    return np.asarray(im)


def curva(pontos, n=60):
    """Curva suave que passa pelos pontos (Catmull-Rom)."""
    p = np.array(pontos, float)
    if len(p) == 2:
        return p[0] + (p[1] - p[0]) * np.linspace(0, 1, n)[:, None]
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    o = []
    for i in range(len(p) - 3):
        t = np.linspace(0, 1, n)[:, None]
        a, b, c, d = p[i:i + 4]
        o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.vstack(o)


@njit(cache=True)
def _pincelada(C, A, G, M, idn, X, Y, larg, col, carga, seca, relevo, molha, var, opac, mask, usa, ponta, sem):
    H, W = A.shape
    np.random.seed(sem)
    nb = max(4, int(larg * .9))
    b = np.random.random(nb)
    for i in range(1, nb):
        b[i] = .45 * b[i - 1] + .55 * b[i]
    e0, e1 = np.random.random(nb), np.random.random(nb)
    tom, fio = np.random.normal(0, 1, nb), np.random.normal(0, 1, (nb, 3))
    # comprimento e passo regular
    L = 0.
    for i in range(1, len(X)):
        L += np.hypot(X[i] - X[i - 1], Y[i] - Y[i - 1])
    if L < 1:
        return
    ri, k, ac = min(.45, larg * .45 / L), 1, 0.
    sg = np.hypot(X[1] - X[0], Y[1] - Y[0])
    giro = 0.                                       # curva fechada pede passo menor, senão a borda de fora falha
    for i in range(2, len(X)):
        d = np.arctan2(Y[i] - Y[i - 1], X[i] - X[i - 1]) - np.arctan2(Y[i - 1] - Y[i - 2], X[i - 1] - X[i - 2])
        giro += abs(np.arctan2(np.sin(d), np.cos(d)))
    passo = .6 / (1 + giro * larg * .8 / L)
    n = int(L / passo) + 1
    for i in range(n):
        s = i * passo
        while k < len(X) - 1 and s > ac + sg:
            ac += sg
            k += 1
            sg = np.hypot(X[k] - X[k - 1], Y[k] - Y[k - 1])
        f = (s - ac) / max(sg, 1e-6)
        x, y = X[k - 1] + (X[k] - X[k - 1]) * f, Y[k - 1] + (Y[k] - Y[k - 1]) * f
        dx, dy = (X[k] - X[k - 1]) / max(sg, 1e-6), (Y[k] - Y[k - 1]) / max(sg, 1e-6)
        t = s / L
        if ponta == 1:      # redondo: afina nas duas pontas
            w = larg * .5 * np.sqrt(max(0., 1 - (2 * t - 1)**2)) ** .7
        elif ponta == 2:    # afina só no fim
            w = larg * .5 * (1 - t * .85)
        else:               # chato
            w = larg * .5
        m = int(w / .6) + 1
        for j in range(-m, m + 1):
            u = j / m
            xi, yi = int(x - dy * u * w), int(y + dx * u * w)
            if xi < 0 or yi < 0 or xi >= W or yi >= H or M[yi, xi] == idn:
                continue
            if usa and mask[yi, xi] == 0:
                continue
            q = min(nb - 1, int((u + 1) * .5 * nb))
            if ponta == 0 and (t < e0[q] * ri * .6 or t > 1 - e1[q] * ri):
                continue
            M[yi, xi] = idn
            tinta = carga * (1 - seca * t) + (b[q] - .5) * .8
            a = min(1., max(0., (tinta - G[yi, xi] * .55) * 3.2)) * opac
            if abs(u) > .86:
                a *= .55 + .45 * b[q]
            if a <= .01:
                continue
            pk = molha * (.35 + .65 * t)
            for c in range(3):
                v = col[c] + var * (tom[q] + .45 * fio[q, c])
                v = v * (1 - pk) + C[yi, xi, c] * pk
                C[yi, xi, c] += (min(1., max(0., v)) - C[yi, xi, c]) * a
            crista = .5 if abs(u) > .78 else 0.
            corpo = relevo * (.3 + b[q] + crista) * (1.25 - .5 * t)
            A[yi, xi] += (corpo - A[yi, xi]) * a * .8


@njit(cache=True)
def _traco(ref, D, x, y, raio, maxn, lim, sent):
    """Segue o campo de direção D e para quando a cor do plano deixa de combinar."""
    H, W = D.shape
    X, Y = [x], [y]
    c0 = ref[int(y), int(x)].copy()
    ux, uy = np.cos(D[int(y), int(x)]) * sent, np.sin(D[int(y), int(x)]) * sent
    for i in range(maxn):
        a = D[int(y), int(x)]
        dx, dy = np.cos(a), np.sin(a)
        if dx * ux + dy * uy < 0:
            dx, dy = -dx, -dy
        ux, uy = .5 * ux + .5 * dx, .5 * uy + .5 * dy
        m = max(1e-6, np.hypot(ux, uy))
        ux, uy = ux / m, uy / m
        x, y = x + ux * raio, y + uy * raio
        if x < 0 or y < 0 or x >= W or y >= H:
            break
        d = 0.
        for c in range(3):
            d += abs(ref[int(y), int(x), c] - c0[c])
        if d > lim and i > 0:
            break
        X.append(x)
        Y.append(y)
    return np.array(X), np.array(Y)


class Tela:
    def __init__(self, w, h, fundo, semente=1):
        self.w, self.h, self.r, self.id = w, h, np.random.default_rng(semente), 0
        self.C = np.empty((h, w, 3)); self.C[:] = fundo
        self.A = np.zeros((h, w))
        y, x = np.mgrid[0:h, 0:w]
        trama = .5 + .25 * np.sin(x * 2.1 + .6 * np.sin(y * .9)) + .25 * np.sin(y * 2.1 + .6 * np.sin(x * .9))
        self.G = np.clip(.55 * trama + .45 * nuvem(h, w, 9, 2, semente), 0, 1)
        self.M = np.zeros((h, w), "i4")
        self._z = np.zeros((1, 1), "u1")

    def pincelada(self, pontos, larg, c, carga=1.05, seca=.5, relevo=.5, molha=.15, var=.025,
                  opac=1., dentro=None, ponta=0):
        p = np.asarray(pontos, float)
        self.id += 1
        _pincelada(self.C, self.A, self.G, self.M, self.id, p[:, 0], p[:, 1], float(larg), np.asarray(c, float),
                   carga, seca, relevo, molha, var, opac, self._z if dentro is None else dentro,
                   dentro is not None, ponta, int(self.r.integers(2**31)))

    def camada(self, plano, direcao, larg, passos=8, limiar=.06, onde=None, relevo=.4, var=.03,
               molha=.2, densidade=1., tolera=.16, carga=1.05, seca=.5):
        """Pinta o plano com um pincel só, e só onde a tela ainda difere dele."""
        ref = np.ascontiguousarray(borra(plano, larg * .3))
        dif = borra(np.abs(self.C - ref).sum(2), larg * .4)
        g = max(2., larg * .62 / densidade)
        yy, xx = np.mgrid[g / 2:self.h:g, g / 2:self.w:g]
        P = np.stack([xx.ravel(), yy.ravel()], 1) + self.r.uniform(-g * .6, g * .6, (xx.size, 2))
        P = np.clip(P, 0, (self.w - 1, self.h - 1))
        self.r.shuffle(P)
        n = 0
        for x, y in P:
            i, j = int(y), int(x)
            if dif[i, j] < limiar or (onde is not None and self.r.random() > onde[i, j]):
                continue
            X, Y = _traco(ref, direcao, x, y, larg * .5, int(self.r.integers(passos // 2 + 1, passos + 1)),
                          tolera, self.r.choice((-1., 1.)))
            if len(X) < 3:
                a = direcao[i, j]
                X, Y = x + np.cos(a) * larg * np.array([-.5, 0, .5]), y + np.sin(a) * larg * np.array([-.5, 0, .5])
            c = ref[i, j] + self.r.normal(0, var, 3) * .6 + self.r.normal(0, var)
            claro = float(np.clip(c.mean() * 1.5 - .2, .25, 1.2))   # grosso na luz, fino na sombra
            self.pincelada(np.stack([X, Y], 1), larg * self.r.uniform(.7, 1.15), np.clip(c, 0, 1),
                           carga=carga, seca=seca, relevo=relevo * claro, molha=molha, var=var * .7)
            n += 1
        return n

    def placa(self, poligono, c, larg=9, angulo=None, relevo=.8, var=.018):
        """Espátula: enche um polígono com tinta grossa, sem passar da borda."""
        p = np.asarray(poligono, float)
        m = mascara(self.h, self.w, p)
        if angulo is None:
            d = p[1] - p[0]; angulo = np.arctan2(d[1], d[0])
        u, v = np.array([np.cos(angulo), np.sin(angulo)]), np.array([-np.sin(angulo), np.cos(angulo)])
        a, b = p @ u, p @ v
        for k in np.arange(b.min(), b.max() + larg * .5, larg * .6):
            q = np.array([u * s + v * (k + self.r.normal(0, .6)) for s in (a.min() - larg, a.mean(), a.max() + larg)])
            self.pincelada(q, larg, np.clip(c + self.r.normal(0, var), 0, 1), carga=1.4, seca=.15,
                           relevo=relevo, molha=.05, var=var, dentro=m)

    def luz(self, forca=1., brilho=.05, angulo=-2.3):
        """Luz rasante sobre o relevo. Devolve uma imagem do Pillow."""
        a = .5 * self.A + .5 * borra(self.A, 1) + self.G * .035
        gy, gx = np.gradient(a)
        d = -(gx * np.cos(angulo) + gy * np.sin(angulo))
        s = np.tanh(-d * 2.2) * -1
        vale = np.clip(borra(a, 3) - a, 0, 1)
        o = self.C * (1 + .20 * forca * s - .22 * forca * vale)[..., None]
        o += (brilho * np.clip(s, 0, 1) ** 3)[..., None]
        return Image.fromarray((np.clip(o, 0, 1) * 255).astype("u1"))
