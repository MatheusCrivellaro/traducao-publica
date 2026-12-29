"""O mar aberto (Êxodo 14), em pé, para tela de celular. A mesma cena de mar.py com outra câmera.

Uso: python3 mar_celular.py saida.png [escala]     escala 1 = 2160 x 4680 px"""
import os
os.environ.setdefault("NUMBA_NUM_THREADS", "2")
import pathlib, sys, time
import numpy as np
from numba import njit, prange
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from oleo import *
from cena3d import *
import oleo

saida = sys.argv[1]; E = float(sys.argv[2]) if len(sys.argv) > 2 else 1.
M0 = int(26 * E); W, H = int(2160 * E) + 2 * M0, int(4680 * E) + 2 * M0
q = min(1., 1500 / W); w, h = int(W * q), int(H * q)
r = np.random.default_rng(5)
FX, FY, F = .555, .600, 1.70
CAM = np.array([0., 8.0, 0.])
K = F * 2160 / 4200                                                               # tamanho da cena, e do pincel, em relação ao quadro deitado
oleo.ESC = lambda w: K * E
P = {k: cor(v) for k, v in dict(noite="#081546", cob="#17328a", azul="#2f5cc4", agua="#3f8fd6", claro="#8fb0ec", nevoa="#c9d8f6",
     creme="#fff1d6", pessego="#f6d2ab", rosa="#cdb4d8", areia="#6d6f96").items()}
lerp = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
liso = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
sx, sy = .560, .560                                                            # sol, no fim do corredor
SOL = np.array([(sx - FX) / F, (FY - sy) * h / w / F, 1.]); SOL /= np.linalg.norm(SOL)

_b = nuvem(512, 4096, 90, 5, 7, (1.6, 1.)).astype("f8"); _t = nuvem(1, 4096, 260, 5, 9)[0].astype("f8")
FUNDO = 900.


@njit(cache=True, fastmath=True)
def _par(y, z, lado, b, tp):
    """Meia largura do corredor nesse ponto e altura da crista."""
    zz = max(0., min(4000., z * 2.2 + (1700 if lado > 0 else 0)))
    k = int(zz) % 4095; f = zz - int(zz)
    crista = 34. + 15. * (tp[k] * (1 - f) + tp[k + 1] * f)
    perto = np.exp(-(z / 135.) ** 4)                            # perto de quem olha, as cristas se inclinam uma para a outra
    v = y / crista
    u = (z * 3.1 + y * 3.4 * (1 if lado > 0 else 1.3)) % 4094.; g = max(0., min(510., y * 7.))
    i, j = int(g), int(u); fi, fj = g - i, u - j
    n = (b[i, j] * (1 - fj) + b[i, j + 1] * fj) * (1 - fi) + (b[i + 1, j] * (1 - fj) + b[i + 1, j + 1] * fj) * fi
    m = 20.5 - 5. * np.exp(-(z / 120.) ** 2) + 5.0 * np.sin(min(1.15, max(0., v)) * 2.6) - (6. + 5.5 * perto) * max(0., v) ** 3.2 + (n - .5) * 7. * min(1., .3 + v * 1.5)
    m += (1.1 * np.sin(z * .13 + 2.4 * lado) + .8 * np.sin(z * .31 + lado)) * max(0., v) ** 3 * perto     # a beira da crista vai e volta
    m += (1.5 * np.sin(z * .21 + lado) + 1.0 * np.sin(z * .47 + 2 * lado) + .5 * np.sin(z * 1.1)) * max(0., 1 - 3 * v) * min(1., max(0., z - 25) / 70.) * .8 * np.exp(-(z / 120.) ** 2)
    return m, crista


@njit(cache=True)
def _eixo(z):
    return 9. * np.sin(z / 105.) * min(1., z / 60.)


@njit(cache=True, parallel=True, fastmath=True)
def _corredor(O, D, b, tp, R):
    """R: t, tipo (0 céu, 1 chão, 2 esquerda, 3 direita), y/crista, z, crista"""
    for i in prange(len(D)):
        t, ant = .5, 0.
        tipo, v, cr = 0., 0., 1.
        for _ in range(900):
            x, y, z = O[i, 0] + D[i, 0] * t, O[i, 1] + D[i, 1] * t, O[i, 2] + D[i, 2] * t
            if z > FUNDO or z < -30:
                if y > 0: break
            c = _eixo(z)
            lado = 1. if x > c else -1.
            m, crista = _par(max(y, 0.), z, lado, b, tp)
            if y > crista + 3 and D[i, 1] > 0 and y > 60:
                break
            d = m - abs(x - c)
            if y < 0:
                t = -O[i, 1] / D[i, 1]; tipo = 1.
                break
            if d < 0 and y < crista:
                lo, hi = ant, t
                for _ in range(14):
                    e = .5 * (lo + hi); yy = O[i, 1] + D[i, 1] * e; zz = O[i, 2] + D[i, 2] * e
                    mm, cc = _par(max(yy, 0.), zz, lado, b, tp)
                    if mm - abs(O[i, 0] + D[i, 0] * e - _eixo(zz)) < 0: hi = e
                    else: lo = e
                t = hi; y = O[i, 1] + D[i, 1] * t; tipo = 2. if lado < 0 else 3.; cr = crista; v = y / crista
                break
            ant = t
            t += max(.05 + .0012 * t, min(4., .35 * abs(d)))
        R[i, 0], R[i, 1], R[i, 2], R[i, 3], R[i, 4] = t, tipo, v, O[i, 2] + D[i, 2] * t, cr


def corredor(O, D):
    s = D.shape[:-1]; D = D.reshape(-1, 3).astype("f8"); O = np.ascontiguousarray(np.broadcast_to(O, D.shape)).astype("f8")
    R = np.empty((len(D), 5)); _corredor(O, D, _b, _t, R); return R.reshape(*s, 5)


@njit(cache=True)
def _npar(y, z, l, b, tp, o):
    for i in range(len(y)):
        e = .25 + z[i] * .004
        a, _ = _par(y[i] + e, z[i], l[i], b, tp); c, _ = _par(max(0., y[i] - e), z[i], l[i], b, tp)
        f, _ = _par(y[i], z[i] + e, l[i], b, tp); g, _ = _par(y[i], z[i] - e, l[i], b, tp)
        o[i, 0] = -l[i]; o[i, 1] = (a - c) / (2 * e); o[i, 2] = (f - g) / (2 * e)
        m = np.sqrt((o[i] ** 2).sum()); o[i] /= m


# ---------- o povo ----------
Mq = Maquete()
PELE, MAD, ROUPA, CLARA, VERM, BICHO, LA, OCRE, PEDRA = 3, 4, 5, 6, 7, 8, 9, 10, 11
eixo = lambda z: 9. * np.sin(z / 105.) * np.minimum(1., z / 60.)
cores_ = [ROUPA, CLARA, VERM, OCRE]
postos = []


def livre(x, z, d):
    if any((x - a) ** 2 + (z - b) ** 2 < (d + c) ** 2 for a, b, c in postos): return False
    postos.append((x, z, d)); return True


# Moisés numa pedra alta, de costas, com a vara erguida
MX, MZ = -2.1, 23.5
PEDRAS = [((MX - .2, .1, MZ), 1.5, (MX + 1.3, .0, MZ + .6), 1.2, PEDRA), ((MX - .1, .9, MZ), 1.0, (MX + .7, .8, MZ + .2), .9, PEDRA), ((MX - 1.6, -.2, MZ + .3), .9, (MX - .6, .2, MZ), 1.0, PEDRA), ((MX + 2.3, -.1, MZ - .3), .6, (MX + 2.0, 0, MZ), .7, PEDRA)]
Mq.capsulas(PEDRAS, k=.35)
Mq.capsulas(pessoa(alt=1.85, roupa=CLARA, manto=VERM, bracos=((-.62, 1.78, .25), (.55, 1.0, .25)), cajado=((-.66, .75, .27), (-.60, 2.75, .23)), largo=1.1), (MX + .1, 1.80, MZ - .1), .18, 1., .05)
postos.append((MX, MZ, 2.6))
nas = 0
for tent in range(4000):
    z = 27 + 190 * r.random() ** 1.25; x = eixo(z) + r.normal(1.2, 4.4)
    if z < 75 and -.055 < x / z - MX / MZ < .10: continue
    if abs(x - eixo(z)) > 11 or (z < 75 and x / z < MX / MZ): continue
    t = r.random(); g = r.normal(0, .16) + np.arctan(9 / 105 * np.cos(z / 105))
    if z < 34 and t > .80: continue
    if t < .80:
        if not livre(x, z, .42): continue
        cri = r.random() < .20
        a = r.uniform(1.0, 1.35) if cri else r.uniform(1.58, 1.80); ro, ma = r.choice(cores_, 2, replace=False)
        if z < 42 and ma == VERM: ro, ma = VERM, (CLARA if ro != CLARA else OCRE)    # vermelho de costas, no primeiro plano, só em Moisés
        k = {}
        if not cri and r.random() < .34: k = dict(trouxa=r.choice([CLARA, OCRE, VERM]), bracos=((-.24, 1.70, .02), (.30, .95, .2)))
        elif not cri and r.random() < .45: k = dict(cajado=((.40, .02, .35), (.36, 1.75, .30)), bracos=((-.26, .95, .05), (.37, 1.22, .28)))
        Mq.capsulas(pessoa(alt=a, roupa=ro, manto=ma, passo=r.choice((-1, 1)) * r.uniform(.6, 1.2), inclina=r.uniform(0, .10), **k), (x, 0, z), g, 1., .05)
    elif t < .87:
        if not livre(x, z, 1.7): continue
        Mq.capsulas(camelo(BICHO, carga=r.choice([VERM, OCRE, CLARA])), (x, 0, z), g, 1.02, .16)
    elif t < .93:
        if not livre(x, z, 1.1): continue
        Mq.capsulas(burro(BICHO, carga=r.choice([VERM, OCRE, CLARA])), (x, 0, z), g, 1., .1)
    else:
        for _ in range(7):
            a, b = x + r.normal(0, 1.3), z + r.normal(0, 1.8)
            if livre(a, b, .5): Mq.capsulas(ovelha(LA, BICHO), (a, 0, b), g + r.normal(0, .3), 1.15, .07)
    nas += 1
    if nas > 150: break
# pedras soltas do fundo do mar
for _ in range(60):
    z = 13 + 130 * r.random() ** 1.6; x = eixo(z) + r.choice((-1, 1)) * r.uniform(8, 18); s = r.uniform(.25, 1.0)
    if x / z > -.27 and livre(x, z, s): Mq.capsulas([((x - s * .8, -.55 * s, z), s, (x + s * r.uniform(.6, 1.6), -.45 * s, z + r.normal(0, s)), s * r.uniform(.6, 1), PEDRA), ((x + s * r.normal(0, .5), -.1 * s, z), s * .75, (x + s * r.normal(0, .5), .15 * s, z), s * .6, PEDRA)], k=.5 * s)

_n = nuvem(1024, 2048, 300, 7, 31); _n2 = nuvem(1024, 2048, 420, 7, 22, (2.2, 1))


def le(a, u, v):
    u, v = np.abs(np.mod(u + 1, 2) - 1) * (a.shape[1] - 1), np.abs(np.mod(v + 1, 2) - 1) * (a.shape[0] - 1)
    i, j = np.minimum(v.astype(int), a.shape[0] - 2), np.minimum(u.astype(int), a.shape[1] - 2); f, g = v - i, u - j
    return (a[i, j] * (1 - g) + a[i, j + 1] * g) * (1 - f) + (a[i + 1, j] * (1 - g) + a[i + 1, j + 1] * g) * f


def ceu(D):
    dz = np.maximum(D[..., 2], .05); X, Y = D[..., 0] / dz - SOL[0] / SOL[2], D[..., 1] / dz - SOL[1] / SOL[2]
    d = np.hypot(X, Y * .95); a = np.arctan2(Y, X)
    raio = .5 + .5 * np.sin(a * 13 + 2 * np.sin(a * 5)) * np.sin(a * 7 + 1)
    c = lerp(P["creme"] * 1.0, P["pessego"], liso(.03, .10, d)); c = lerp(c, P["nevoa"], liso(.07, .17, d)); c = lerp(c, P["claro"], liso(.14, .26, d)); c = lerp(c, P["azul"], liso(.22, .46, d)); c = lerp(c, P["cob"], liso(.4, .8, d))
    lg = np.log(d + .02); a2 = a + .35 * np.sin(lg * 2.2)                              # nuvens que se abrem em leque a partir da luz
    n = le(_n, a2 * .30 + .1, lg * .16 + .9); n2 = le(_n, a2 * .30 + .1, lg * .16 + .9 - .022)
    m = liso(.40, .60, n) * liso(.05, .15, d); luz = np.clip(.40 + 4.5 * (n - n2), 0, 1) * np.exp(-d * 2.2)
    nc = lerp(lerp(P["azul"] * .7 + P["claro"] * .2, P["noite"] * 1.5, liso(.12, .5, d)), P["creme"], luz * 1.7)
    c = lerp(c, nc, m * .85); c = lerp(c, P["creme"], raio * np.exp(-d / .16) * .35)
    return lerp(c, np.array([1., .985, .93]), 1 - liso(.022, .030, d)), d


t0 = time.time()


def maquete():
    D = camera(w, h, FX, FY, F); Y_, X_ = np.mgrid[0:h, 0:w]
    Rm = Mq.tracar(CAM, D); Rc = corredor(CAM, D)
    gente = (Rm[..., 4] >= 0) & (Rm[..., 0] < Rc[..., 0] + .02)
    tipo = np.where(gente, 9, Rc[..., 1].astype(int)); t = np.where(gente, Rm[..., 0], Rc[..., 0])
    ref, dsol = ceu(D); ang = np.zeros((h, w)); O = tipo.copy()
    rx, ry = (X_ / w - sx) / F, (Y_ / h - sy) * h / w / F; rad = np.arctan2(ry, rx)
    ang[:] = rad + np.pi / 2 * np.exp(-(dsol / .05) ** 2) + .5 * (nuvem(h, w, .1 * w * F, 3, 3) - .5)
    PW = CAM + D * t[..., None]

    def agua_cor(D, PW, Rc, m, fio=None, fino=None):
        """Cor da parede d'água: funda embaixo, acesa por dentro perto da crista e do fim do corredor."""
        lado = np.where(Rc[..., 1][m] == 3, 1., -1.); y, z, v = PW[..., 1][m], PW[..., 2][m], Rc[..., 2][m]
        n = np.empty((m.sum(), 3)); _npar(y.astype("f8"), z.astype("f8"), lado, _b, _t, n)
        d = D[m]; X, Y = d[:, 0] / d[:, 2] - SOL[0] / SOL[2], d[:, 1] / d[:, 2] - SOL[1] / SOL[2]; dd = np.hypot(X, Y)
        perto = np.exp(-dd / .15)
        raso = np.clip((n * SOL).sum(1) * 1.4 + .10, 0, 1)                      # luz rasante nas dobras
        dentro = liso(.45, 1.0, v) * (1 - .6 * liso(.24, .50, dd)) * (.20 + .8 * np.exp(-dd / .33))             # a crista é fina e deixa passar luz
        f1 = .5 if fio is None else fio[m]; f2 = .5 if fino is None else fino[m]
        k = .06 + .95 * perto + .62 * raso * (.25 + np.exp(-dd / .35)) + .62 * dentro + (.34 * (f1 - .5) + .22 * (f2 - .5)) * (.55 + 1.1 * np.exp(-dd / .4)) + .10 * n[:, 1]
        c = lerp(P["noite"], P["cob"], k / .22); c = lerp(c, P["azul"], (k - .18) / .25); c = lerp(c, P["agua"] * .7 + P["claro"] * .3, (k - .40) / .26); c = lerp(c, P["nevoa"], (k - .66) / .3); c = lerp(c, P["creme"], (k - .92) / .35)
        alto = liso(.24, .50, dd); esp = liso(.90 + .065 * alto, 1.0, v + (.10 * (f1 - .5) + .05 * (f2 - .5)) * (1 - .6 * alto)) * (1 - .45 * alto)                              # espuma da crista e do pé
        pe = liso(2.6, .2, y - 2.2 * (f2 - .5)) * .8
        ce = lerp(P["claro"] * .80, P["creme"], .10 + 1.3 * np.exp(-dd / .26) + .5 * (f2 - .5)); ce = lerp(P["azul"] * .9, ce, .35 + 1.2 * np.exp(-dd / .5))
        veio = np.exp(-((f1 - .62) / .035) ** 2) * liso(.35, .7, f2) * (.35 + .5 * v) * (1 - .7 * alto)                 # veios de espuma que sobem com a água
        c = lerp(c, ce, np.maximum(np.maximum(esp * .92, pe * .75), veio * .75))
        return lerp(c, P["creme"] * .55 + P["nevoa"] * .45, (1 - np.exp(-z / 620)) * np.exp(-dd / .2) * .9), n, lado, v, z

    par = (tipo == 2) | (tipo == 3)
    # direção da água: deitada no pé, subindo e quebrando para dentro na crista
    _, n, lado, v, z = agua_cor(D, PW, Rc, par)
    ph = .18 + 1.25 * liso(0, .85, v) + .8 * (le(_n, z / 150 + .3 * lado, v * .35 + .2) - .5)
    T_ = np.stack([-lado * -.0 * v, np.sin(ph), -np.cos(ph)], 1); T_ -= (T_ * n).sum(1, keepdims=True) * n
    an = np.zeros((h, w, 3)); an[par] = T_; an = rumo(D, an); ang[par] = an[par]
    u_ = w * F; g = max(3, .0042 * u_); fio = fios(h, w, ang, g * 2.4, .085 * u_, 3); fino = fios(h, w, ang, g, .035 * u_, 4)
    ref[par] = agua_cor(D, PW, Rc, par, fio, fino)[0]

    # chão: areia molhada em ondas, que devolve a luz do fim
    ch = tipo == 1; x, z = PW[..., 0][ch], PW[..., 2][ch]
    ond = le(_n, x / 26 + .2, z / 9 + .1); ond2 = le(_n, x / 7, z / 3.2); poca = liso(.50, .60, le(_n, x / 34 + .5, z / 60 + .37) + .10 * (ond - .5))
    pe = np.exp(-z / 90)
    N = np.stack([(ond - .5) * .10 * pe, np.ones(len(x)), ((ond2 - .5) * .55 + (ond - .5) * .4) * pe * (1 - .85 * poca)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True)
    d = D[ch]; dr = d - 2 * (d * N).sum(1, keepdims=True) * N; dr[:, 1] = np.abs(dr[:, 1]) + .003; dr /= np.linalg.norm(dr, axis=1, keepdims=True)
    p0 = np.stack([x, 0 * x + .02, z], 1); Rr = corredor(p0, dr); cr, dd = ceu(dr); mp = Rr[:, 1] >= 2; Q = p0 + dr * Rr[:, :1]
    cr[mp] = agua_cor(dr, Q, Rr, mp)[0]
    Rg = Mq.tracar(p0, dr); mg = (Rg[:, 4] >= 0) & (Rg[:, 0] < Rr[:, 0]); cr[mg] = np.array([.10, .14, .36])
    som = Mq.sombra(p0, np.array([[0, 1., 0]]) * np.ones((len(x), 1)), SOL, .13, 10, 130)
    fres = .16 + .84 * (1 - np.clip(-(d * N).sum(1), 0, 1)) ** 2.6
    base = lerp(np.array([.10, .14, .36]), np.array([.40, .41, .58]), .15 + .7 * ond + .35 * (ond2 - .5)); base *= (1 - .35 * poca)[:, None]
    raso = np.clip(.5 - (N[:, 2]) * 9, 0, 1); dX = np.abs(x / z - SOL[0] / SOL[2]); trilha = np.exp(-(dX / (.055 + 1.2 / z)) ** 2)
    c = base * (1 - (fres * (.35 + .65 * poca))[:, None]) + cr * (fres * (.35 + .65 * poca))[:, None]
    luz = trilha * (.25 + .75 * raso) * (.15 + .85 * som) * (.55 + .45 * np.exp(-z / 80)) + .8 * np.exp(-dX / .10) * (z / 150) * (.3 + .7 * som)
    c = lerp(c, lerp(P["pessego"] * .92, P["creme"], luz), luz * .95); c *= (1 - .42 * (1 - som) * np.exp(-dX / .28))[:, None]
    c *= (1 - np.array([.50, .44, .30]) * np.exp(-(np.maximum(np.hypot((x - MX - .25) / 3.2, (z - MZ - .2) / 1.7) - .85, 0) / .42) ** 2)[:, None])      # a pedra de Moisés assenta no chão
    c = lerp(c, P["creme"] * .7 + P["nevoa"] * .3, (1 - np.exp(-(z / 260) ** 1.5)) * np.exp(-dX / .12))
    ref[ch] = c
    tg = np.stack([np.ones(len(x)), 0 * x, .22 * np.sin(x / 3 + z / 9) + (ond - .5) * 1.2], 1); a3 = np.zeros((h, w, 3)); a3[ch] = tg; a3 = rumo(D, a3); ang[ch] = a3[ch]

    # gente, bichos e pedras: contraluz, com fio de sol na borda
    m = gente; n = Rm[..., 1:4][m]; d = D[m]; p = PW[m]; mt = Rm[..., 4][m].astype(int); n *= np.sign(-(n * d).sum(1))[:, None]
    pd = mt == PEDRA; n[pd] = facetas(n[pd], p[pd] * np.array([1, 1.5, 1]), .62, .62)
    alb = np.zeros((12, 3)); alb[[PELE, MAD, ROUPA, CLARA, VERM, BICHO, LA, OCRE, PEDRA]] = [[.66, .46, .38], [.30, .24, .30], [.24, .36, .72], [.88, .88, .93], [.74, .32, .25], [.52, .42, .44], [.92, .90, .90], [.94, .62, .36], [.26, .30, .46]]
    alb = alb[mt]; pano = np.isin(mt, (ROUPA, CLARA, VERM, OCRE))
    alb[pano] *= (1 + .20 * np.sin(p[:, 0] * 48 + p[:, 2] * 20 + 2.5 * np.sin(p[:, 1] * 5)) * np.clip(1.8 - .8 * p[:, 1], .3, 1))[pano, None]
    fr = le(_n, p[:, 0] / 9 + p[:, 1] / 7, p[:, 1] / 1.4 + p[:, 2] / 9 + p[:, 0] * .06); alb[pd] *= ((.55 + 1.0 * fr) * (1 - .6 * np.exp(-((fr - .5) / .035) ** 2)))[pd, None]
    s = Mq.sombra(p, n, SOL, .05, 4, 60); ns = (n * SOL).sum(1)
    dif = np.clip((ns + .32) / 1.32, 0, 1) * np.maximum(s, .5 * (ns < .1)); borda = np.clip(1 + (n * d).sum(1), 0, 1) ** 2 * np.clip(ns + .4, 0, 1) * s
    amb = lerp(np.array([.16, .24, .54]), np.array([.44, .58, .95]), .5 + .5 * n[:, 1]) * .70
    c = alb * (amb + dif[:, None] * np.array([1.9, 1.55, 1.05])) + borda[:, None] * np.array([1., .86, .6]) * 1.2; c = 1.1 * c / (1 + .3 * c)
    z = p[:, 2]; c = lerp(c, P["claro"] * .5 + P["creme"] * .5, 1 - np.exp(-(z / 210) ** 1.4)); ref[m] = c
    a3 = np.zeros((h, w, 3)); a3[m] = np.cross(n, np.cross(np.where(pd[:, None], [[1., .3, 0]], [[0, 1., 0]]), n)); a3 = rumo(D, a3); ang[m] = a3[m]
    O[m] = 20 + mt + 12 * Rm[..., 5][m].astype(int)

    # névoa de luz e raios que saem do fim do corredor
    d2 = np.hypot(rx, ry); ra = .5 + .5 * np.sin(rad * 11 + 2.2 * np.sin(rad * 4 + 1)) * np.sin(rad * 6 + 2)
    v = np.exp(-d2 / .06) * .42 + np.exp(-d2 / .20) * .30 * ra; v = np.where(m & (np.where(gente, t, 0) < 60), v * .25, v)
    ref = lerp(ref, P["creme"], v); ref *= (1 - .35 * liso(-.148, -.618, rx))[..., None]; ref *= 1 - np.array([.46, .40, .30]) * liso(-.20, -.50, ry)[..., None]      # alto calmo e escuro, para a hora
    ref *= 1 - np.array([.46, .38, .20]) * liso(.34, .52, ry)[..., None]
    return dict(ref=np.clip(ref, 0, 1), ang=ang, O=O, tipo=tipo, v=Rc[..., 2], T=t, d2=d2)


codigo = pathlib.Path(__file__).read_text().split('# ---------- pintura')[0]
globals().update(guarda(maquete, 'marcel', codigo + str(E)))
print("maquete", time.time() - t0, flush=True)
if len(sys.argv) > 3: Image.fromarray((ref * 255).astype("u1")).save(sys.argv[3])

# ---------- pintura ----------
T = Quadro(W, H, [.13, .19, .42], 4)
REF, ANG = np.clip(amplia(ref, W, H), 0, 1).astype("f4"), amplia_ang(ang, W, H); T.O = amplia(O, W, H, True).astype("i4")
T.C[:] = .3 * T.C + .7 * borra(REF, 30 * E * K)
S, e = 4200 * E * K, lambda v: v * E * K
D2 = amplia(d2, W, H).astype("f4"); par = (T.O == 2) | (T.O == 3); chao = T.O == 1; obj = (T.O >= 20).astype("f4"); perto = np.clip(borra(obj, 14 * E * K) * 3, 0, 1)
fundo = np.clip(D2 / .22, .16, 1.)                                              # tudo encolhe rumo ao fundo
BC = np.where(chao, np.clip(fundo * .9, .16, .8), np.where(par, fundo, np.clip(D2 / .12, .4, 1)))
T.camada(REF, ANG, S * .022, (4, 11), limiar=.02, relevo=.8, molha=.35, var=.02, B=BC * (1 - .7 * obj))
T.camada(REF, ANG, S * .0125, (5, 15), limiar=.05, relevo=1., molha=.45, var=.02, B=BC * (1 - .5 * perto))
T.camada(REF, ANG, S * .0068, (5, 18), limiar=.08, relevo=1.2, molha=.45, var=.018, B=BC * (1 - .3 * perto))
F_ = np.exp(-(D2 / .30) ** 2)
T.camada(REF, ANG, S * .0038, (5, 16), limiar=.11, relevo=1.2, molha=.35, var=.015, B=np.where(F_ > .2, 1, 0) * np.clip(BC * 1.3, .4, 1))
T.camada(REF, ANG, S * .0020, (3, 10), limiar=.09, relevo=1.2, molha=.25, var=.012, B=np.clip(perto + (D2 < .10), 0, 1), recorte=.8, macio=.1)
T.camada(REF, ANG, max(2.4, S * .0011), (3, 9), limiar=.07, relevo=1., molha=.12, var=.01, B=(perto > .3) * 1., recorte=1, macio=0)
print("camadas", time.time() - t0, flush=True)

# espuma que salta da crista, soprada para dentro do corredor
V, TP = v, tipo
yy, xx = np.nonzero((V > .90 + .062 * liso(.16, .34, d2)) & (np.random.default_rng(4).random(V.shape) < 1.03 * np.exp(-(d2 / .37) ** 3) - .03) & (TP >= 2) & (TP <= 3) & (np.random.default_rng(3).random(V.shape) < .08))
for i in r.permutation(len(yy))[:3000]:
    x0, y0, l_ = xx[i] / q, yy[i] / q, -1 if TP[yy[i], xx[i]] == 2 else 1; k = np.clip(d2[yy[i], xx[i]] / .20, .12, 1.); a = ang[yy[i], xx[i]]
    k *= 1 - .35 * liso(.18, .34, d2[yy[i], xx[i]]); s = e(r.uniform(18, 75)) * k; dx, dy = -l_ * s * r.uniform(.3, 1.1), -s * r.uniform(.1, .8)
    luz = np.exp(-d2[yy[i], xx[i]] / .22) - .1 * liso(.2, .4, d2[yy[i], xx[i]]); c = lerp((P["azul"] * .45 + P["claro"] * .55) * (1 - .25 * liso(.25, .45, d2[yy[i], xx[i]])), P["creme"], np.array(np.clip(.15 + luz * 1.3 + r.normal(0, .12), 0, 1)))
    pts = np.array([(-dx * .5, -dy * .3), (0, dy * .4), (dx * .8, dy * .2 + abs(dx) * .25)]); gi = r.normal(0, .8) * (d2[yy[i], xx[i]] > .1)
    pts = pts @ np.array([[np.cos(gi), np.sin(gi)], [-np.sin(gi), np.cos(gi)]]) * r.uniform(.7, 1.1) + (x0, y0)
    c = c + (np.clip(ref[yy[i], xx[i]] * 1.25 + .06, 0, 1) - c) * .8 * liso(.24, .42, d2[yy[i], xx[i]])            # no alto a espuma some na água
    T.gesto(curva(pts, 8), e(r.uniform(5, 17)) * k, c, relevo=1.6, molha=.2, forma=r.choice((0, 1, 2)), seca=.9)
    for _ in range(int(r.random() < .45) * int(r.integers(1, 5))):
        p = np.array([x0 + dx * r.uniform(.6, 2.2), y0 + dy * r.uniform(-.5, 1.6)]); u = e(1.6 + 7 * r.random() ** 3) * k
        if u > .8: T.gesto([p, p + [u * .6, u * .3], p + [u * 1.3, u]], u, c, relevo=1.6, molha=.05, forma=1)
c0 = np.array([sx * W, sy * H]); R0 = .0155 * W * F                                       # o sol, em empasto
for i in range(120):
    a, d = r.uniform(0, 2 * np.pi), R0 * np.sqrt(r.random()); al = np.linspace(-.4, .4, 7) * min(1, R0 * .5 / max(d, 1) + .4)
    T.gesto([c0 + d * np.array([np.cos(a + s), np.sin(a + s)]) for s in al], e(r.uniform(11, 20)), cor("#fffdf3"), cor("#fff0cc"), relevo=1.3, molha=.1, carga=1.3, alvo=0)
T.luz().crop((M0, M0, W - M0, H - M0)).save(saida)
print("fim", time.time() - t0)
