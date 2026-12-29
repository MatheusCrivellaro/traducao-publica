"""Motor de pintura a óleo por código. Requer numpy, numba e Pillow.

A tela guarda cor e relevo em separado. Cada pincelada tem cerdas com carga, cor e altura próprias,
arrasta a tinta molhada por onde passa e falha no fim. A luz só entra no fim, em Quadro.luz().
Quase sempre se usa por meio de cena.py; aqui ficam as peças de baixo.
"""
import numpy as np
from numba import njit
from PIL import Image


def cor(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def mistura(a, b, t):
    """Mistura de pigmentos: média geométrica da luz refletida (azul + amarelo puxa ao verde)."""
    a, b = (np.clip(x, .004, 1) ** 2.2 for x in (a, b))
    return np.exp(np.log(a) * (1 - t) + np.log(b) * t) ** (1 / 2.2)


def nuvem(h, w, escala, oitavas=5, semente=0, estica=(1, 1)):
    """Ruído suave de 0 a 1. `escala` é o tamanho da maior mancha, em pixels."""
    return ruido_grade(h, w, h / escala, w / escala, oitavas, semente, estica)


def ruido_grade(h, w, nh, nw, oitavas=5, semente=0, estica=(1, 1)):
    """O mesmo ruído, contado em manchas (nh por nw) e não em pixels: o desenho não muda com o tamanho da imagem."""
    r, s, f = np.random.default_rng(semente), np.zeros((h, w), "f4"), 1.
    for i in range(oitavas):
        a, b = (max(2, int(round(n * 2 ** i / e, 6)) + 3) for n, e in ((nh, estica[1]), (nw, estica[0])))
        g = r.random((min(a, 6000), min(b, 6000))).astype("f4")
        s += f * np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC))
        f *= .5
    lo, hi = np.percentile(s, (1, 99))
    return np.clip((s - lo) / (hi - lo), 0, 1)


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


@njit(cache=True, fastmath=True)
def _caixa(a, o, r):
    """Média móvel nas linhas, com borda repetida."""
    H, W, K = a.shape
    n = 1. / (2 * r + 1)
    for i in range(H):
        for k in range(K):
            s = a[i, 0, k] * (r + 1.)
            for j in range(1, r + 1):
                s += a[i, min(W - 1, j), k]
            for j in range(W):
                o[i, j, k] = s * n
                s += a[i, min(W - 1, j + r + 1), k] - a[i, max(0, j - r), k]


def borra(a, r):
    """Desfoque suave (três caixas)."""
    r = int(round(r))
    if r < 1:
        return a
    f = a.ndim == 2
    a = np.array(a[..., None] if f else a, "f4", order="C"); o = np.empty_like(a)
    for _ in range(3):
        _caixa(a, o, r); a, o = o, a
    a = np.ascontiguousarray(a.transpose(1, 0, 2)); o = np.empty_like(a)
    for _ in range(3):
        _caixa(a, o, r); a, o = o, a
    a = np.ascontiguousarray(a.transpose(1, 0, 2))
    return a[..., 0] if f else a


@njit(cache=True)
def _semeia(s):
    np.random.seed(s)


@njit(cache=True, fastmath=True)
def _gesto(C, A, G, M, idn, X, Y, n, larg, c0, c1, carga, seca, relevo, molha, var, opac, forma, O, alvo):
    H, W = A.shape
    L = 0.
    for i in range(1, n):
        L += np.hypot(X[i] - X[i - 1], Y[i] - Y[i - 1])
    if L < 1. or larg < .6:
        return
    nb = max(3, int(larg * .75))
    bc = np.empty((nb, 3), np.float32)
    ch, al, fim, ini = np.empty(nb), np.empty(nb), np.empty(nb), np.empty(nb)
    ant = np.random.random()
    lado = np.random.random() < .5
    for q in range(nb):
        ant = .5 * ant + .5 * np.random.random()          # cerdas vizinhas se parecem
        ch[q] = ant
        al[q] = np.random.random()
        u = (q + .5) / nb * 2 - 1
        fim[q] = np.random.random() * min(.42, larg * 1.1 / L) + .25 * min(.4, larg / L) * u * u
        ini[q] = min(.35, .5 * larg / L) * (1 - np.sqrt(max(0., 1 - u * u))) + np.random.random() * min(.1, .12 * larg / L)
        if forma == 3:                                    # chata de ponta limpa: roupa, porta, janela
            fim[q] *= .22; ini[q] *= .35
        m = (u * .5 + .5) if lado else (.5 - u * .5)
        m = min(1., max(0., m * 1.5 - .25 + np.random.normal(0, .12)))
        tom = np.random.normal(0, var)
        for c in range(3):
            bc[q, c] = c0[c] * (1 - m) + c1[c] * m + tom + np.random.normal(0, var * .3)
    giro = 0.
    for i in range(2, n):
        d = np.arctan2(Y[i] - Y[i - 1], X[i] - X[i - 1]) - np.arctan2(Y[i - 1] - Y[i - 2], X[i - 1] - X[i - 2])
        giro += abs(np.arctan2(np.sin(d), np.cos(d)))
    passo = .62 / (1 + giro * larg * .6 / L)
    k, ac = 1, 0.
    sg = np.hypot(X[1] - X[0], Y[1] - Y[0])
    pega = 1 - (1 - min(.95, molha)) ** (.62 / (larg * 2.5))
    altura = relevo * larg * .085
    for i in range(int(L / passo) + 1):
        s = i * passo
        while k < n - 1 and s > ac + sg:
            ac += sg
            k += 1
            sg = np.hypot(X[k] - X[k - 1], Y[k] - Y[k - 1])
        sgm = max(sg, 1e-6)
        f = (s - ac) / sgm
        dx, dy = (X[k] - X[k - 1]) / sgm, (Y[k] - Y[k - 1]) / sgm
        x, y = X[k - 1] + (X[k] - X[k - 1]) * f, Y[k - 1] + (Y[k] - Y[k - 1]) * f
        t = s / L
        if forma == 1:
            w = larg * .5 * max(0., 4 * t * (1 - t)) ** .6
        elif forma == 2:
            w = larg * .5 * (1 - t * .9) * min(1., .5 + t * 6)
        else:
            w = larg * .5 * (.82 + .18 * min(1., t * 5)) * (1 - .22 * t * t)
        m = int(w / .62) + 1
        for j in range(-m, m + 1):
            u = j / m
            xi, yi = int(x - dy * u * w), int(y + dx * u * w)
            if xi < 0 or yi < 0 or xi >= W or yi >= H or M[yi, xi] == idn:
                continue
            if alvo >= 0 and O[yi, xi] != alvo:
                continue
            q = min(nb - 1, int((u + 1) * .5 * nb))
            if (forma == 0 or forma == 3) and (t < ini[q] or t > 1 - fim[q]):
                continue
            M[yi, xi] = idn
            tinta = carga * (.55 + .75 * al[q]) - seca * t * (.55 + .9 * (1 - ch[q])) - .5 * G[yi, xi]
            a = min(1., max(0., tinta * 2.6))
            bd = 1 - abs(u)
            if bd * w < 1.6 and larg > 3:
                a *= .35 + .4 * bd * w
            a *= opac
            if a <= .015:
                continue
            for c in range(3):
                v = C[yi, xi, c]
                C[yi, xi, c] = v + (bc[q, c] - v) * a
                bc[q, c] += (v - bc[q, c]) * pega
            borda = .55 * max(0., 1 - abs(abs(u) - .86) * 7) if larg > 5 else 0.
            h = altura * (.25 + .95 * ch[q] + borda) * (1.15 - .45 * t)
            A[yi, xi] += (h + .3 * A[yi, xi] - A[yi, xi]) * a


@njit(cache=True, fastmath=True)
def _camada(C, A, G, M, idn, ref, D, O, B, dif, P, lum, larg, cmin, cmax, limiar, tolera, relevo, molha,
            var, carga, seca, opac, recorte, RX, RY, RN, RP):
    """Uma volta de pincel pela tela toda. B é o tamanho relativo do pincel em cada ponto.
    A semente de cada gesto é o número dele: repetir as anotações (RX, RY, RN, RP) dá a mesma tinta."""
    H, W = D.shape
    X, Y = np.empty(80), np.empty(80)
    c0, c1 = np.empty(3), np.empty(3)
    feitas = 0
    for r in range(len(P)):
        x, y = P[r, 0], P[r, 1]
        i, j = int(y), int(x)
        if dif[i, j] < limiar or B[i, j] <= 0:
            continue
        w = larg * B[i, j] * (.65 + .6 * np.random.random())
        if w < 1.2:
            continue
        comp = (cmin + (cmax - cmin) * np.random.random() ** 1.3) * w
        o = O[i, j]
        rf = ref[i, j]
        a = D[i, j] + np.random.normal(0, .07)
        sn = 1. if np.random.random() < .5 else -1.
        ux, uy = np.cos(a) * sn, np.sin(a) * sn
        cx0, cy0 = x, y
        x -= ux * w * .3; y -= uy * w * .3
        ps = w * .4
        n = 0
        N = min(79, int(comp / ps) + 2)
        bamb = np.random.normal(0, .05)
        while n < N:
            if x < 0 or y < 0 or x >= W or y >= H:
                break
            ii, jj = int(y), int(x)
            if n > 1:
                if O[ii, jj] != o:
                    break
                d = abs(ref[ii, jj, 0] - rf[0]) + abs(ref[ii, jj, 1] - rf[1]) + abs(ref[ii, jj, 2] - rf[2])
                if d > tolera:
                    break
            X[n] = x; Y[n] = y; n += 1
            a = D[ii, jj] + bamb
            vx, vy = np.cos(a), np.sin(a)
            if vx * ux + vy * uy < 0:
                vx, vy = -vx, -vy
            ux, uy = .45 * ux + .55 * vx, .45 * uy + .55 * vy
            m = max(1e-6, np.hypot(ux, uy))
            ux /= m; uy /= m
            x += ux * ps; y += uy * ps
        if n < 3:
            x, y = cx0, cy0
            for q in range(3):
                X[q] = x + ux * w * .55 * (q - 1); Y[q] = y + uy * w * .55 * (q - 1)
            n = 3
        # duas cores na mesma pincelada: a do lugar e a de um vizinho
        vi = min(H - 1, max(0, int(i + np.random.normal(0, w * .8)))); vj = min(W - 1, max(0, int(j + np.random.normal(0, w * .8))))
        t = np.random.normal(0, var)
        for c in range(3):
            c0[c] = rf[c] + t + np.random.normal(0, var * .4)
            c1[c] = (ref[vi, vj, c] if O[vi, vj] == o else rf[c]) + t * .5
        l = lum[i, j]
        rel = relevo * (.22 + 1.25 * l * l + .35 * l)
        sc = seca * (1.15 - .4 * l)
        idn += 1
        al = o if np.random.random() < recorte else -1
        p = (w, c0[0], c0[1], c0[2], c1[0], c1[1], c1[2], carga * (.85 + .25 * l), sc, rel, molha, var * .6, float(al), float(idn), float(o), opac)
        if feitas < len(RN):
            RN[feitas] = n
            for q in range(n):
                RX[feitas, q] = X[q]; RY[feitas, q] = Y[q]
            for q in range(16):
                RP[feitas, q] = p[q]
        np.random.seed(idn)
        _gesto(C, A, G, M, idn, X, Y, n, w, c0, c1, p[7], sc, rel, molha, p[11], opac, 0, O, al)
        feitas += 1
    return idn, feitas


class Quadro:
    """fundo: cor da tela preparada. escala: 1 para tela de 4200 px no lado maior; manda na trama e na luz.
    registra=True guarda cada pincelada em self.reg, para animar depois."""

    def __init__(self, w, h, fundo, semente=1, escala=None, registra=False):
        self.w, self.h, self.r, self.id = w, h, np.random.default_rng(semente), 0
        self.e = max(w, h) / 4200 if escala is None else escala
        self.registra, self.reg, self.toques, self.demao = registra, [], [], 0
        self.C = np.empty((h, w, 3), "f4"); self.C[:] = fundo
        self.A = np.zeros((h, w), "f4")
        e = max(1.5, self.e * 3.1)                       # passo do fio da tela
        y, x = np.mgrid[0:h, 0:w].astype("f4")
        x = x + 1.5 * e * (nuvem(h, w, 60 * e, 2, 5) - .5); y = y + 1.5 * e * (nuvem(h, w, 60 * e, 2, 6) - .5)
        fx, fy = np.sin(x * np.pi / e), np.sin(y * np.pi / e)
        self.G = np.clip(.5 + .28 * np.maximum(fx * np.sign(np.sin(y * np.pi / e / 2)), fy) + .5 * (nuvem(h, w, 14 * e, 3, semente) - .5), 0, 1).astype("f4")
        self.M = np.zeros((h, w), "i4")
        self.O = np.zeros((h, w), "i4")
        _semeia(semente)

    def camada(self, ref, dire, larg, comp=(3, 9), limiar=.05, tolera=.25, relevo=1., molha=.45, var=.018,
               carga=1.1, seca=.9, opac=1., densidade=1., B=None, recorte=.5, macio=.25):
        """Pinta ref com um pincel só, e só onde a tela ainda difere dela. comp: comprimento em larguras de pincel."""
        ref = np.asarray(ref, "f4")
        rb = borra(ref, larg * macio * .5).astype("f4") if larg * macio * .5 >= 1 else ref
        dif = borra(np.abs(self.C - rb).sum(2), larg * .25).astype("f4")
        g = max(1.6, larg * .5 / densidade)
        yy, xx = np.mgrid[g / 2:self.h:g, g / 2:self.w:g]
        P = np.stack([xx.ravel(), yy.ravel()], 1) + self.r.uniform(-g * .7, g * .7, (xx.size, 2))
        P = np.clip(P, 0, (self.w - 1.01, self.h - 1.01))
        lum = np.clip(rb @ np.array([.3, .5, .2], "f4"), 0, 1).astype("f4")
        # quase ao acaso, mas os claros tendem a vir por cima
        o = np.argsort(self.r.random(len(P)) + .5 * lum[P[:, 1].astype(int), P[:, 0].astype(int)])
        P = P[o]
        B = np.ones((self.h, self.w), "f4") if B is None else np.asarray(B, "f4")
        cap = len(P) if self.registra else 0
        R = np.empty((cap, 80), "f4"), np.empty((cap, 80), "f4"), np.empty(cap, "i4"), np.empty((cap, 16))
        self.id, n = _camada(self.C, self.A, self.G, self.M, self.id, rb, np.asarray(dire, "f4"), self.O, B, dif, P, lum,
                             float(larg), float(comp[0]), float(comp[1]), *map(float, (limiar, tolera, relevo, molha, var, carga, seca, opac, recorte)), *R)
        if self.registra:
            self.reg.append((self.demao, *(x[:n].copy() for x in R)))
        self.demao += 1
        return n

    def gesto(self, pontos, larg, c, c2=None, carga=1.2, seca=.6, relevo=1., molha=.25, var=.015, opac=1., forma=0, alvo=-1):
        """Uma pincelada, em pixels. forma: 0 chata, 1 afina nas duas pontas, 2 afina no fim, 3 chata de ponta limpa."""
        p = np.asarray(pontos, float)
        self.id += 1
        c = np.asarray(c, float)
        a = (p[:, 0].copy(), p[:, 1].copy(), len(p), float(larg), c, c if c2 is None else np.asarray(c2, float), float(carga),
             float(seca), float(relevo), float(molha), float(var), float(opac), int(forma))
        if self.registra:
            self.toques.append((self.id, a, int(alvo)))
        _semeia(self.id)
        _gesto(self.C, self.A, self.G, self.M, self.id, *a, self.O, int(alvo))

    def esfuma(self, dire, larg, onde, comp=(4, 9), densidade=.6, opac=.6):
        """Pincel quase seco que só arrasta a tinta molhada: perde bordas."""
        self.camada(self.C.copy(), dire, larg, comp, limiar=-1, tolera=9, relevo=.35, molha=.9, var=.004, carga=.9,
                    seca=.7, opac=opac, densidade=densidade, B=onde, recorte=0, macio=.1)

    def luz(self, forca=1., brilho=.10, angulo=-2.25):
        e = self.e
        a = self.A + self.G * .55 * e
        a = .6 * a + .4 * borra(a, 1)
        gy, gx = np.gradient(a)
        s = np.tanh(-(gx * np.cos(angulo) + gy * np.sin(angulo)) * 1.15)
        lum = np.clip(self.C.mean(2), 0, 1)
        oc = np.clip(borra(a, max(2, 5 * e)) - a, 0, 3 * e) / (3 * e)
        o = self.C * (1 + forca * (.17 * s - .13 * oc))[..., None]
        o += (brilho * np.clip(s - .35, 0, 1) ** 2 * (.35 + .9 * lum))[..., None]
        return Image.fromarray((np.clip(o, 0, 1) * 255).astype("u1"))


def amplia(a, w, h, perto=False):
    """Leva um mapa pequeno ao tamanho da tela."""
    if perto:
        i = (np.arange(h) * a.shape[0] / h).astype(int); j = (np.arange(w) * a.shape[1] / w).astype(int)
        return a[i][:, j]
    if a.ndim == 3:
        return np.stack([amplia(a[..., k], w, h) for k in range(a.shape[2])], 2)
    return np.asarray(Image.fromarray(a.astype("f4")).resize((w, h), Image.BICUBIC))


def amplia_ang(a, w, h):
    c, s = amplia(np.cos(2 * a), w, h), amplia(np.sin(2 * a), w, h)
    return .5 * np.arctan2(s, c)


@njit(cache=True, fastmath=True)
def _lic(n, D, L):
    """Escorre o ruído n ao longo das direções D: vira fio de tinta ou de água."""
    H, W = n.shape
    o = np.empty_like(n)
    for i in range(H):
        for j in range(W):
            s, p = n[i, j], 1.
            l = L[i, j]
            for sg in (-1., 1.):
                x, y = j + .5, i + .5
                ux, uy = np.cos(D[i, j]) * sg, np.sin(D[i, j]) * sg
                k = 0
                while k < l:
                    x += ux * 1.5; y += uy * 1.5; k += 1
                    if x < 0 or y < 0 or x >= W or y >= H:
                        break
                    a, b = int(y), int(x)
                    vx, vy = np.cos(D[a, b]), np.sin(D[a, b])
                    if vx * ux + vy * uy < 0:
                        vx, vy = -vx, -vy
                    ux, uy = vx, vy
                    s += n[a, b]; p += 1
            o[i, j] = s / p
    return o
