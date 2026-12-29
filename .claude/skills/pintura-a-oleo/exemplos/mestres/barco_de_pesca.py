"""Barco de pesca num lago ao nascer do sol; a rede vem cheia.

Uso: python3 barco_de_pesca.py saida.png [escala]     escala 1 = 4200 px de largura"""
import _caminho
import pathlib, sys, time
import numpy as np
from oleo import *
from maquete import *
from bonecos import *

saida = sys.argv[1]; E = float(sys.argv[2]) if len(sys.argv) > 2 else 1.
M0 = int(26 * E); W, H = int(4200 * E) + 2 * M0, int(2415 * E) + 2 * M0
q = min(1., 2600 / W); w, h = int(W * q), int(H * q)          # a maquete é traçada menor e ampliada
r = np.random.default_rng(12)
FX, FY, F = .64, .50, 1.08
CAM = np.array([0., 2.7, 0.])
px = lambda u, v: np.array([(u - FX) / F, (FY - v) * h / w / F, 1.])
SOL = px(.800, .355); SOL /= np.linalg.norm(SOL)
P = {k: cor(v) for k, v in dict(noite="#0c1c5c", cob="#17328a", azul="#2f5cc4", claro="#8fb0ec", nevoa="#c3d3f2", creme="#fff1d6",
     pessego="#f7cfa6", rosa="#d9b4cf", ouro="#ffd894").items()}
lerp = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
liso = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

# ---------- céu e montes, como função da direção: a água pergunta à mesma função ----------
_n = [nuvem(1024, 2048, 420, 7, 21 + i, (2.6, 1)) for i in range(2)] + [nuvem(1024, 2048, 300, 6, 31)]
_cr = [nuvem(1, 4096, e, 6, s)[0] for e, s in ((900, 3), (700, 8), (520, 14))]


def le(a, u, v):
    u, v = np.abs(np.mod(u + 1, 2) - 1) * (a.shape[1] - 1), np.clip(v, 0, 1) * (a.shape[0] - 1)
    i, j = np.minimum(v.astype(int), a.shape[0] - 2), np.minimum(u.astype(int), a.shape[1] - 2)
    f, g = v - i, u - j
    return (a[i, j] * (1 - g) + a[i, j + 1] * g) * (1 - f) + (a[i + 1, j] * (1 - g) + a[i + 1, j + 1] * g) * f


def ceu(D, sol=True):
    dz = np.maximum(D[..., 2], .05); X, Y = D[..., 0] / dz, D[..., 1] / dz          # coordenadas de quadro
    sx, sy = SOL[0] / SOL[2], SOL[1] / SOL[2]
    d = np.hypot((X - sx) * .82, (Y - sy) * 1.05)
    t = np.clip(d / .80 + .30 * np.clip(Y - .05, 0, 1) + .30 * np.clip(-X - .1, 0, 1), 0, 1.25)
    c = lerp(P["creme"], P["pessego"] * .6 + P["nevoa"] * .4, liso(.04, .17, t)); c = lerp(c, P["claro"] * 1.03, liso(.13, .36, t))
    c = lerp(c, P["azul"], liso(.33, .68, t)); c = lerp(c, P["cob"], liso(.62, .95, t)); c = lerp(c, P["noite"], liso(.88, 1.25, t) * .8)
    hz = np.exp(-np.clip(Y, 0, 9) / .055) * np.exp(-np.abs(X - sx) * 1.3)
    c = lerp(c, P["rosa"] * .55 + P["creme"] * .45, hz * .75)
    # nuvens em faixas, em perspectiva, com a barriga acesa pelo sol
    k = 1 / (np.clip(Y, 0, 2) + .16)
    u, v = X * k * .10 + .31, k * .115 + .04
    n = le(_n[0], u, v) * .62 + le(_n[1], u * 2.3, v * 1.9) * .38
    n2 = le(_n[0], u + (sx - X) * .012, v + .010) * .62 + le(_n[1], u * 2.3 + (sx - X) * .02, v * 1.9 + .018) * .38
    m = liso(.50, .72, n + .06 * np.exp(-d * 3) - .10 * liso(.35, .9, -X)) * liso(.02, .10, Y)
    luz = np.clip(.5 + 5.5 * (n - n2), 0, 1) * np.exp(-d * 1.5)
    base = lerp(P["azul"] * .55 + P["claro"] * .42, P["cob"] * 1.1, liso(.25, .85, t))
    base = lerp(base, P["rosa"] * .8 + P["claro"] * .15, np.exp(-d * 3.6) * .8)
    nc = lerp(base, lerp(P["creme"] * 1.02, P["pessego"], liso(.1, .4, d)), np.clip(luz * 1.75, 0, 1))
    c = lerp(c, nc, m * .88)
    if sol:
        c = lerp(c, P["creme"] * 1.0, np.exp(-(d / .095) ** 1.7) * .9); c = lerp(c, np.array([1., .985, .93]), 1 - liso(.024, .028, d))
    # três linhas de monte, cada uma mais clara ao longe
    ident = np.zeros(X.shape, int)
    for i, (base_, amp, tom, claro) in enumerate(((.030, .062, .60, .74), (.012, .058, .36, .42), (.003, .034, .16, .16))):
        cr = _cr[i][(np.clip(X * .42 + .55, 0, .999) * 4095).astype(int)]
        forma = base_ + amp * cr * (.55 + .65 * np.clip((sx - X) * 1.1, 0, 1) + (.35 * liso(.12, .5, X - sx)))
        a = liso(-.0008, .0008, forma - Y)
        cc = lerp(P["cob"] * .92, P["claro"], claro * (.45 + .55 * liso(-.62, -.15, X)))
        cc = lerp(cc, P["pessego"] * .72 + P["claro"] * .28, np.exp(-((X - sx) / (.24 - .05 * i)) ** 2) * (.85 - .25 * i))
        tx = le(_n[2], X * 1.6 + i * .3, (Y / np.maximum(forma, .01)) * .30 + .2 * i)
        lad = le(_n[2], X * 1.6 + i * .3 + .012, (Y / np.maximum(forma, .01)) * .30 + .2 * i)
        cc = cc * (1 + (.30 - .05 * i) * (tx - .5) + 1.6 * np.clip(tx - lad, -.12, .12) * np.sign(sx - X))[..., None]
        cc = lerp(cc, cc * .55 + P["nevoa"] * .45, np.exp(-np.clip(Y, 0, 1) / .012) * .55 * (np.exp(-np.abs(X - sx) * 1.1)))
        c = c * (1 - a[..., None]) + cc * a[..., None]; ident = np.where(a > .5, i + 1, ident)
    return c, ident, d


# ---------- barco ----------
Mq = Maquete()
CASCO, VELA, PELE, MAD, ROUPA, CLARA, VERM, CORDA = 1, 2, 3, 4, 5, 6, 7, 8


def barco(onde, giro, esc=1., gente=True, abre=.42):
    c, s_ = np.cos(giro), np.sin(giro)
    f = lambda p: (lambda p: np.stack([p[..., 0] * c + p[..., 2] * s_, p[..., 1], -p[..., 0] * s_ + p[..., 2] * c], -1) * esc + onde)(np.asarray(p, float))
    L = 4.2
    b = lambda s: 1.22 * (1 - np.abs(s) ** 2.4) ** .75
    borda = lambda s: .78 + .62 * np.abs(s) ** 2.6 + .22 * np.clip(s, 0, 1) ** 3
    quilha = lambda s: -.42 + 1.05 * np.abs(s) ** 6
    S = np.linspace(-1, 1, 33); V = np.linspace(-1, 1, 17)
    G = np.zeros((33, 17, 3))
    for i, s in enumerate(S):
        a = np.abs(V); G[i, :, 0] = np.sign(V) * b(s) * np.sin(a * np.pi / 2) ** .62
        G[i, :, 1] = quilha(s) + (borda(s) - quilha(s)) * a ** 1.7; G[i, :, 2] = s * L
    g = [Mq.malha(f(G), CASCO)]
    K = []
    for sd in (-1, 1):
        p = np.stack([sd * (b(S) + .02), borda(S) + .02, S * L], 1)
        K += [(p[i], .055, p[i + 1], .055, MAD) for i in range(32)]
        p2 = np.stack([sd * (b(S) * .985 + .015), borda(S) - .24, S * L], 1); K += [(p2[i], .03, p2[i + 1], .03, MAD) for i in range(1, 31)]
    pr = curva([(0, -.32, L * .78), (0, .12, L * .905), (0, .62, L * .99), (0, 1.25, L * 1.04), (0, 1.95, L * 1.06), (0, 2.12, L * 1.03)], 4)
    pp = curva([(0, -.32, -L * .78), (0, .12, -L * .905), (0, .62, -L * .99), (0, 1.3, -L * 1.05), (0, 2.0, -L * 1.06), (0, 2.45, -L * .98), (0, 2.42, -L * .91)], 4)
    for q_ in (pr, pp): K += [(q_[i], .085 - .0016 * i, q_[i + 1], .0834 - .0016 * i, MAD) for i in range(len(q_) - 1)]
    for z in (-2.2, -.9, 1.0, 2.4): K += [((-b(z / L) * .95, .52, z), .06, (b(z / L) * .95, .52, z), .06, MAD)]
    K += [((0, -.2, .55), .10, (0, 6.55, .42), .055, MAD)]                              # mastro
    Mq.capsulas(K, onde, giro, esc, .03)
    a = abre; ux, uz = np.cos(a), np.sin(a)                                                 # verga braceada
    ver = [(-2.15 * ux, 6.32, .62 - 2.15 * uz), (0, 6.14, .62), (2.15 * ux, 5.86, .62 + 2.15 * uz)]
    Mq.capsulas([(ver[0], .035, ver[1], .06, MAD), (ver[1], .06, ver[2], .035, MAD)], onde, giro, esc, .03)
    U, V = np.meshgrid(np.linspace(-1, 1, 25), np.linspace(0, 1, 21)); Z = np.zeros(U.shape + (3,))
    larg = 2.02 * (1 - .16 * np.sin(np.pi * V) + .02 * V); bojo = 1.55 * np.sin(np.pi * .84 * V ** .80) * (1 - .75 * U ** 2) + .035 * np.sin(U * 21) * (1 - V) ** 2 + .10 * V * np.sin(U * 5 + 1)
    dx = U * larg
    Z[..., 0] = dx * ux - bojo * uz; Z[..., 2] = .66 + dx * uz + bojo * ux
    Z[..., 1] = 6.10 - .22 * U - (3.15 + .62 * U ** 2 - .10 * U) * V - .05 * np.abs(np.sin(U * 12)) * (1 - V) ** 6
    vl = Mq.malha(f(Z), VELA)
    if gente:
        ps = lambda **k: k
        for (x, z, yw, kw) in (
            (-.55, -.55, -1.35, ps(alt=1.68, roupa=CLARA, manto=ROUPA, inclina=.42, bracos=((-.20, .72, .62), (.22, .70, .60)))),
            (-.50, -1.65, -1.75, ps(alt=1.72, roupa=VERM, manto=CLARA, inclina=.50, bracos=((-.20, .66, .66), (.22, .76, .60)))),
            (.10, -3.15, -.25, ps(alt=1.75, roupa=ROUPA, manto=CLARA, inclina=.06, bracos=((-.45, 1.08, .20), (.40, 1.12, .30)))),
            (-.10, 2.75, .5, ps(alt=1.70, roupa=ROUPA, manto=CLARA, inclina=.0, bracos=((-.34, 1.0, .2), (.42, 1.45, .45))))):
            o = f(np.array([x, .42 + (.12 if abs(z) > 2.5 else 0), z])); Mq.capsulas(pessoa(cabeca=(0, .05), **kw), o, giro + yw, esc, .05)
        Mq.capsulas([((-.45, 1.75, -3.0), .035, (-1.75, -.7, -4.1), .045, MAD), ((-1.45, -.12, -3.85), .05, (-1.85, -.9, -4.18), .16, MAD)], onde, giro, esc, .03)
    return f, b, borda, L, f(Z), ver


GIRO = np.pi + .92
fb, bb, bo, LB, gv, ver = barco(np.array([.25, 0, 21.]), GIRO)
fb2, *_r, gv2, ver2 = barco(np.array([-29.5, 0, 125.]), np.pi - 1.0, 1., False)

t0 = time.time()
sx, sy = SOL[0] / SOL[2] * F + FX, FY - SOL[1] / SOL[2] * F * w / h


def maquete():
    D = camera(w, h, FX, FY, F)
    R = Mq.tracar(CAM, D)
    hit = (R[..., 4] >= 0) & (CAM[1] + D[..., 1] * R[..., 0] > 0)             # o que está sob a água não se vê
    R[~hit, 4] = -1
    Y_, X_ = np.mgrid[0:h, 0:w]


    def cores(R, O_, D):
        """Cor de luz do barco para raios quaisquer."""
        m = R[..., 4] >= 0; c = np.zeros(m.shape + (3,)); sm = np.zeros(m.shape)
        if not m.any(): return c, m, sm
        p = (np.broadcast_to(O_, D.shape) + D * R[..., :1])[m]; n = R[..., 1:4][m].copy(); d = D[m]; mt = R[..., 4][m].astype(int); u, v = R[..., 6][m], R[..., 7][m]
        f = np.sign(-(n * d).sum(1)); n *= f[:, None]
        ns = (n * SOL).sum(1); som = Mq.sombra(p + 0 * n, n, SOL, .03, 4, 60)
        alb = np.array([[0, 0, 0], [.34, .33, .46], [.97, .92, .84], [.68, .47, .39], [.33, .31, .42], [.27, .36, .66], [.88, .88, .93], [.76, .33, .25], [.6, .58, .6]])[mt].copy()
        casco = mt == CASCO
        tab = np.modf(v * 7.0)[0]
        alb[casco] *= (1 - .55 * (np.exp(-((np.abs(u - .5) * 17 % 1 - .5) / .10) ** 2)))[casco, None]
        pano = (mt >= ROUPA) & (mt <= VERM)
        alb[pano] *= (1 + .30 * np.sin(p[:, 0] * 52 + p[:, 2] * 21 + 2.5 * np.sin(p[:, 1] * 5)) * np.clip(1.9 - .75 * (p[:, 1] - .4), .25, 1))[pano, None]
        amb = lerp(np.array([.17, .27, .62]), np.array([.52, .66, 1.0]), .5 + .5 * n[:, 1]) * .60
        lado = np.clip(n[:, 0] * .8 + n[:, 2] * .3 + .25, 0, 1)                   # céu claro do lado do sol
        g_ = .5 + .5 * np.sin(p[:, 0] * 5 + 3 * np.sin(p[:, 2] * 2.3) + 2.2 * np.sin(p[:, 1] * 9)); amb = amb + (casco * np.exp(-np.clip(p[:, 1], 0, 3) / .55) * (.25 + .75 * g_ ** 2))[:, None] * np.array([.55, .62, .85]) * .55
        amb = amb + lado[:, None] * np.array([.46, .40, .34]) * .7 + np.clip(-n[:, 1], 0, 1)[:, None] * np.array([.30, .30, .36]) * .5
        dif = np.clip((ns + .30) / 1.30, 0, 1) * np.maximum(som, .55 * (ns < .1))
        aresta = np.clip(1 + (n * d).sum(1), 0, 1) ** 2.5 * np.clip((n * SOL).sum(1) + .35, 0, 1) * som
        o = alb * (amb + dif[:, None] * np.array([1.75, 1.45, 1.02]) * 1.15) + aresta[:, None] * np.array([1., .84, .60]) * .9
        ve = mt == VELA
        if ve.any():                                                               # pano fino: a luz atravessa
            atr = np.clip(np.abs(ns), 0, 1)[ve]; s2 = Mq.sombra(p[ve] + SOL * .08, SOL * np.ones((ve.sum(), 1)), SOL, .02, 4, 60)
            uu, vv = u[ve], v[ve]
            cost = np.exp(-((uu * 5 % 1 - .5) / .022) ** 2) * .22 + np.exp(-((vv * 3.2 % 1 - .5) / .02) ** 2) * .10
            prega = le(_n[2], uu * .9, vv * .10 + .3) - .5
            leque = np.sin(9 * np.arctan2(1.02 - vv, uu + .02)) * np.exp(-3.2 * np.hypot(1 - vv, uu)) + np.sin(10 * np.arctan2(1.02 - vv, 1.02 - uu)) * np.exp(-3.2 * np.hypot(1 - vv, 1 - uu))
            fl = atr - atr.mean()
            k = np.clip(.50 + 1.9 * fl - .60 * (1 - s2) + .22 * (uu if fl[uu > .5].mean() > 0 else 1 - uu) + .42 * prega + .16 * leque - cost - .24 * vv ** 1.5 + .12 * np.sin(np.pi * uu), .05, 1.12)
            cv = lerp(np.array([.38, .47, .84]), np.array([.90, .80, .80]), k * 2); cv = lerp(cv, np.array([1., .945, .85]), k * 2 - 1)
            o[ve] = cv; sm[m] = 0
        c[m] = 1.12 * o / (1 + .30 * o); return c, m, sm


    cc, _, _ = cores(R, CAM, D)
    ref, ident, dsol = ceu(D)
    ang = np.zeros((h, w)); O = np.zeros((h, w), int)
    # céu: a mão acompanha as faixas de nuvem e se abre em leque a partir do sol
    sx, sy = SOL[0] / SOL[2] * F + FX, FY - SOL[1] / SOL[2] * F * w / h
    rx, ry = X_ / w - sx, (Y_ / h - sy) * h / w
    volta = np.arctan2(ry, rx) + np.pi / 2 + 1.1 * (nuvem(h, w, .10 * w, 3, 9) - .5)
    faixa = -.10 - .35 * rx + 1.1 * (nuvem(h, w, .55 * w, 3, 4, (1.8, 1)) - .5)
    k = np.exp(-(dsol / .12) ** 2)
    ang[:] = .5 * np.arctan2(np.sin(2 * faixa) * (1 - k) + np.sin(2 * volta) * k, np.cos(2 * faixa) * (1 - k) + np.cos(2 * volta) * k)
    gy, gx = np.gradient(borra(nuvem(h, w, .10 * w, 3, 44, (2.4, 1)), 3)); mm = (ident > 0) & (D[..., 1] > 0)
    ang[mm] = (.8 * (nuvem(h, w, .12 * w, 3, 45) - .5) * 2)[mm]
    O[mm] = ident[mm]

    # ---------- água ----------
    ag = D[..., 1] < 0
    t = np.where(ag, -CAM[1] / np.minimum(D[..., 1], -1e-4), 0); PX, PZ = D[..., 0] * t, D[..., 2] * t
    nx = np.zeros((h, w)); nz = np.zeros((h, w)); alt = np.zeros((h, w))
    pe = np.maximum(t * t / (F * w) / CAM[1], 1e-6)                                 # quanto de água cabe num pixel
    for i in range(46):
        lam = 6.5 * .915 ** i * r.uniform(.8, 1.2); a = r.normal(1.62, .42); kx, kz = np.cos(a) * 2 * np.pi / lam, np.sin(a) * 2 * np.pi / lam
        am = .0068 * lam ** .92 * np.exp(-(pe / lam * 3.4) ** 2)
        f = kx * PX + kz * PZ + r.uniform(0, 7) + 1.3 * np.sin(PX * .21 + i) + .9 * np.sin(PZ * .17 + 2 * i)
        nx -= am * kx * np.cos(f); nz -= am * kz * np.cos(f); alt += am * np.sin(f)
    N = np.dstack([nx, np.ones((h, w)), nz]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    Dr = D - 2 * (D * N).sum(2, keepdims=True) * N; Dr[..., 1] = np.abs(Dr[..., 1]) + .004; Dr /= np.linalg.norm(Dr, axis=2, keepdims=True)
    Pa = np.dstack([PX, 0 * PX + .01, PZ])
    sel = ag & ~hit
    cr, _, _ = ceu(Dr[sel], False)
    Rr = np.zeros((h, w, 8)); Rr[..., 4] = -1; Rr[sel] = Mq.tracar(Pa[sel], Dr[sel])
    co, mr, _ = cores(Rr[sel], Pa[sel], Dr[sel])
    som = Mq.sombra(Pa[sel], np.array([0, 1., 0]) * np.ones((sel.sum(), 3)), SOL, .07, 7, 60)
    fres = .10 + .90 * (1 - np.clip(-(D * N).sum(2)[sel], 0, 1)) ** 3.2
    fundo = lerp(np.array([.045, .115, .37]), np.array([.10, .27, .60]), np.clip(.5 + alt[sel] * 9, 0, 1))
    cr = np.where(mr[:, None], co * .80 + .02, cr * np.array([.93, .96, 1.0]))
    brilho = np.clip((Dr[sel] * SOL).sum(1), 0, 1)
    az = np.abs(PX[sel] / np.maximum(PZ[sel], .1) - SOL[0] / SOL[2])
    gl = np.clip(brilho ** 220 * 1.1 + brilho ** 26 * .22, 0, 1) * (som * .85 + .15) * (~mr)
    a = fundo * (1 - fres[:, None]) + cr * fres[:, None]
    a = lerp(a, np.array([1., .945, .82]), gl)
    a *= (1 - .10 * (1 - som) * (~mr))[:, None]
    ref[sel] = a
    ref[hit] = cc[hit]
    O[ag] = 5; O[hit] = 10 + R[..., 4][hit].astype(int)
    O[hit & (R[..., 5] < 1000)] += (R[..., 5][hit & (R[..., 5] < 1000)] * 10).astype(int)
    tg = np.dstack([N[..., 2], 0 * nx, -N[..., 0]]); tg[..., 0] += .10                 # ao longo da crista da onda
    an = rumo(D, tg); an = np.clip((an + np.pi / 2) % np.pi - np.pi / 2, -.55, .55); ang[ag] = an[ag]
    # pano: mão vertical que segue a barriga da vela; casco: ao longo das tábuas; gente: no caimento da roupa
    nn = R[..., 1:4]
    eixo = (fb(np.array([0, 0, 1.])) - fb(np.array([0, 0, 0.])))
    cas = R[..., 4] == CASCO
    tg = np.cross(nn, np.cross(np.broadcast_to(eixo, nn.shape), nn)); ang[cas] = rumo(D, tg)[cas]
    qd = hit & ~cas
    tg = np.cross(nn, np.cross(np.broadcast_to(np.array([0, 1., 0]), nn.shape), nn)); ang[qd] = rumo(D, tg)[qd]
    # a água vista de leve: junta os reflexos miúdos em manchas deitadas
    pf = np.clip((Y_ / h - FY) / (1 - FY), 0, 1); b1 = deita(ref, ag & ~hit, int(.004 * w)); b2 = deita(ref, ag & ~hit, int(.022 * w))
    b = b1 * (1 - pf[..., None]) + b2 * pf[..., None]; ref = np.where((ag & ~hit)[..., None], .25 * ref + .75 * b, ref)
    ref *= (1 - .30 * liso(.50, 0, X_ / w))[..., None]                                 # canto do título mais calmo
    ref = np.clip(ref, 0, 1)
    G = np.zeros((h, w)); G[sel] = gl
    return dict(ref=ref, ang=ang, O=O, R=R[..., [0, 0, 0, 0, 4]], G=G)


codigo = pathlib.Path(__file__).read_text().split('# ---------- pintura')[0]
globals().update(guarda(maquete, 'barco', codigo + str(E)))
print("maquete", time.time() - t0, flush=True)
if len(sys.argv) > 3: Image.fromarray((ref * 255).astype("u1")).save(sys.argv[3])

# ---------- pintura ----------
T = Quadro(W, H, [.16, .22, .45], 3)
REF, ANG = np.clip(amplia(ref, W, H), 0, 1).astype("f4"), amplia_ang(ang, W, H); T.O = amplia(O, W, H, True).astype("i4")
T.C[:] = .35 * T.C + .65 * borra(REF, 30 * E)                                      # imprimação: mancha rala do quadro
yy, xx = np.mgrid[0:H, 0:W].astype("f4"); xx /= W; yy /= H
S = 4200 * E                                                                       # larguras de pincel em fração do quadro
def foco(cx, cy, a, b): return np.exp(-(((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2))
F_ = np.clip(foco(.64, .55, .20, .36) + .5 * foco(.795, .39, .10, .12), 0, 1)
obj = (T.O >= 10).astype("f4"); perto = np.clip(borra(obj, 14 * E) * 3, 0, 1)
agua = (T.O == 5)
prof = np.where(agua, np.clip((yy - FY) / (1 - FY), 0, 1), 1.)                       # na água o pincel cresce para perto
BC = np.where(agua, .28 + 1.05 * prof ** .8, 1.) * np.where((T.O > 0) & (T.O < 4), .55, 1)
T.camada(REF, ANG, S * .021, (3, 9), limiar=.02, relevo=.7, molha=.35, var=.022, B=BC * (1 - .6 * obj))
T.camada(REF, ANG, S * .0125, (4, 12), limiar=.05, relevo=.9, molha=.45, var=.022, B=BC * (1 - .5 * perto))
T.esfuma(ANG, S * .014, np.where(agua | (T.O > 0), 0, 1) * (1 - F_ * .3), densidade=.35, opac=.55)
T.camada(REF, ANG, S * .0066, (4, 14), limiar=.075, relevo=1.1, molha=.45, var=.02, B=BC * (1 - .3 * perto), densidade=.9)
T.camada(REF, ANG, S * .0036, (4, 14), limiar=.10, relevo=1.2, molha=.35, var=.016, B=np.where(F_ + agua * .5 > .22, 1, 0) * np.where(agua & (perto < .1), .5 + 1.3 * prof, BC))
T.camada(REF, ANG, S * .0020, (3, 10), limiar=.085, relevo=1.2, molha=.25, var=.012, B=np.clip(perto + (yy < FY + .06) * agua, 0, 1), recorte=.8, macio=.1)
T.camada(REF, ANG, max(2.4, S * .0011), (3, 9), limiar=.07, relevo=1., molha=.12, var=.01, B=(perto > .3) * 1., recorte=1, macio=0)
print("camadas", time.time() - t0, flush=True)

tela = lambda p: na_tela(p, CAM, W, H, FX, FY, F)
e = lambda v: v * E
def visivel(p):
    """O ponto 3D está na frente do que a maquete mostra ali?"""
    u = tela(p); i, j = int(np.clip(u[1] * q, 0, h - 1)), int(np.clip(u[0] * q, 0, w - 1))
    return R[i, j, 4] < 0 or np.linalg.norm(p - CAM) < R[i, j, 0] + .06


def corda(pts, lg, c1, c2, n=40, **k):
    p = curva(pts, n); v = [visivel(x) for x in p]; u = tela(p); i = 0
    while i < len(p):
        if v[i]:
            j = i
            while j + 1 < len(p) and v[j + 1]: j += 1
            if j - i > 2: T.gesto(u[i:j + 1], lg, c1, c2, **k)
            i = j
        i += 1


# cabos do mastro
topo = fb([0, 6.5, .42])
for alvo_, lg in (([0, 1.95, LB * 1.05], 5), ([0, 2.1, -LB * 1.05], 5)):
    b = fb(alvo_); corda([topo, (topo + b) / 2 - [0, .10, 0], b], e(lg), cor("#26356f"), cor("#c9ad90"), carga=1.35, seca=.02, relevo=.8, molha=.08)
for sx_ in (np.argmin(tela(gv[-1])[:, 0]),):                                                               # escota: da ponta da vela à proa
    a = gv[-1, sx_]; b = min((fb([0, 1.35, z]) for z in (-4.0, 4.0)), key=lambda p: abs(tela(p)[0] - tela(a)[0])); corda([a, (a + b) / 2 - [0, .22, 0], b], e(4), cor("#3a4a86"), cor("#e6cda8"), carga=1.35, seca=.02, relevo=.7, molha=.08)
# rede: malha que desce da borda e some na água
nu, nv = 25, 13; mal = np.zeros((nv, nu, 3))
for i in range(nv):
    for j in range(nu):
        v = i / (nv - 1); s = -2.55 + 2.85 * j / (nu - 1) + .25 * v * (j / (nu - 1) - .5)
        fora = .05 + .95 * v ** 1.5 + .16 * np.sin(j * .9 + 2 * v) * v + .05 * np.sin(j * 2.1)
        mal[i, j] = fb([-bb(s / LB) - fora, bo(s / LB) + .05 - (bo(s / LB) + .10) * v ** .75 + .06 * np.sin(j * 1.3) * v * (1 - v) * 3, s + .22 * np.sin(v * 4 + j * .35) * v])
for i in range(nv - 1):
    for j in range(nu - 1):
        for a, b in (((i, j), (i + 1, j + 1)), ((i, j + 1), (i + 1, j))):
            p = tela(np.array([mal[a], (mal[a] + mal[b]) / 2 - [0, .02, 0], mal[b]]))
            k_ = r.random(); c = lerp(cor("#22336f"), cor("#ecd7b4"), np.array(.18 + .75 * k_ * (1 - .5 * i / nv)))
            if r.random() < .94: T.gesto(p, e(r.uniform(2.2, 3.6)), c, carga=1.3, relevo=.9, molha=.12)
for j in range(0, nu, 2):                                                          # boias de cortiça e peixes presos
    p = tela(mal[0, j]); T.gesto([p - [e(7), e(1)], p, p + [e(7), e(2)]], e(10), cor("#c59a72"), cor("#5b5480"), relevo=1.2, forma=1, molha=.1)
for _ in range(34):
    i, j = int(r.integers(3, nv - 1)), int(r.integers(1, nu - 1)); p = tela(mal[i, j]); a = r.normal(1.2, .6); l = e(r.uniform(9, 15)); d = np.array([np.cos(a), np.sin(a)]) * l
    T.gesto([p - d, p + [e(2), 0], p + d], e(r.uniform(6, 9)), cor("#5f83cf"), cor("#eef3ff"), relevo=1.3, forma=1, molha=.1)
    T.gesto([p - d * .5 - [e(2), e(2)], p, p + d * .3 - [e(2), e(2)]], e(3), cor("#fff6e4"), relevo=1.5, forma=1, molha=.05)
for j in range(0, nu, 1):                                                          # anéis onde a rede entra na água
    p = tela(mal[-1, j] * [1, 0, 1]); l = e(r.uniform(18, 46)); T.gesto([p - [l, 0], p + [0, e(r.normal(0, 3))], p + [l, e(r.normal(0, 3))]], e(r.uniform(3, 6)), cor("#dfe7fb"), cor("#6f95e0"), opac=.8, relevo=1.1, molha=.3)

# lampejos de sol na água: empasto onde a onda vira para a luz
yy_, xx_ = np.nonzero(G > .50); o = r.permutation(len(yy_))[:1500]
for i in o:
    x0, y0 = xx_[i] / q, yy_[i] / q; pf = np.clip((y0 / H - FY) / (1 - FY), .02, 1); l = e(8 + 95 * pf * r.random()); 
    T.gesto([(x0 - l, y0 + e(r.normal(0, 2))), (x0, y0 - e(3 * pf)), (x0 + l, y0 + e(r.normal(0, 3)))], e(2.6 + 13 * pf * r.uniform(.4, 1)), cor("#fff6df"), cor("#ffe3b0"), carga=1.25, relevo=1.7, molha=.12, forma=1 if r.random() < .5 else 0, alvo=5)
# disco do sol em empasto
c0 = np.array([sx * W, sy * H]); R0 = .029 * F * W
for i in range(150):
    a, d = r.uniform(0, 2 * np.pi), R0 * np.sqrt(r.random()) * .93; g = a + np.pi / 2 + r.normal(0, .15); p = c0 + d * np.array([np.cos(a), np.sin(a)]); al = np.linspace(-.35, .35, 7) * min(1, R0 * .5 / max(d, 1) + .4)
    pts = [c0 + d * np.array([np.cos(a + s), np.sin(a + s)]) for s in al]
    if T.O[int(p[1]), int(p[0])] == 0: T.gesto(pts, e(r.uniform(14, 26)), cor("#fffdf3"), cor("#fff0cc"), relevo=1.3, molha=.1, carga=1.3)
# gaivotas atrás do barco
for bx, by, s, g in ((.452, .250, 58, .15), (.405, .195, 42, -.1), (.480, .150, 34, .2), (.375, .275, 28, 0)):
    p = np.array([bx * W, by * H]); s = e(s)
    for v in (-1, 1): T.gesto(curva([p, p + [v * s * .5, -s * (.42 + v * g)], p + [v * s * 1.25, -s * (.12 + v * g * 1.5)]], 10), e(9) * s / e(26), cor("#eef3ff"), cor("#7f9fe0"), forma=2, relevo=1.2, molha=.05)
    T.gesto([p - [s * .22, -s * .05], p, p + [s * .25, s * .06]], e(7) * s / e(26), cor("#f6f8ff"), cor("#6b8bd4"), forma=1, molha=.05)
T.luz().crop((M0, M0, W - M0, H - M0)).save(saida)
print("fim", time.time() - t0)
