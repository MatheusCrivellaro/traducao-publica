"""Capa da Tradução Pública: a cidade no monte, o rio e as oliveiras.
Uso: python3 capa.py dia|noite saida.png [escala]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
from tinta import *

hora, saida = sys.argv[1], sys.argv[2]
SE, SD = 67, 64                                         # sementes das duas árvores grandes
E = float(sys.argv[3]) if len(sys.argv) > 3 else 1.
W, H = int(2400 * E), int(1400 * E)
N = hora == "noite"
P = dict(alto="#1b3c9b", meio="#4f7fd0", baixo="#b9d0ef", brasa="#fbe9c6", sol="#fffaf0", nuvem="#eef3fd",
         h1="#86aaea", h2="#5a87de", h3="#3866c8", h4="#2549a0", h5="#152f7c", luzh="#c4d9f8", agua="#dbe7fa",
         muro="#fff1d6", frente="#8fabe0", teto="#e4ebfa", vao="#1c3380", f0="#0f2262", f1="#26499f", f2="#5b86d2",
         f3="#bccff0", tronco="#14235c", flor="#fbf6ea")
if N:
    P = dict(alto="#060b26", meio="#13235e", baixo="#33539f", brasa="#a9c0ec", sol="#f6f7ff", nuvem="#4a69b4",
             h1="#2b4891", h2="#213c82", h3="#172e6c", h4="#0f2156", h5="#080f33", luzh="#8fa9de", agua="#7f9ddb",
             muro="#c3d2f3", frente="#2c4690", teto="#8aa3da", vao="#ffc774", f0="#050a24", f1="#0f1f52", f2="#26428c",
             f3="#7895d6", tronco="#050920", flor="#9fb4e6")
P = {k: cor(v) for k, v in P.items()}
y, x = np.mgrid[0:H, 0:W]
X, Y = x / W, y / H
SX, SY = .775, .375 if not N else .25            # astro
r = np.random.default_rng(7)
lerp = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
suave = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))     # aceita a > b

# ---------- plano: céu
dist = np.hypot((X - SX) * W / H, Y - SY)
n1, n2 = nuvem(H, W, 520 * E, 5, 3, (2.6, 1)), nuvem(H, W, 260 * E, 5, 4, (3, 1))
v = Y / .56 + (n1 - .5) * .22 + .30 * np.exp(-(dist / .55) ** 2)
v = v - .14 * suave(.6, .2, X) * suave(.62, .3, Y)
plano = lerp(P["alto"], P["meio"], suave(.12, .72, v))
plano = lerp(plano, P["baixo"], suave(.6, 1.05, v))
plano = lerp(plano, P["brasa"], np.exp(-(dist / (.27 if not N else .15)) ** 2) * (.95 if not N else .6))
faixa = suave(.52, .82, n1 * .55 + n2 * .45 + .10 * np.exp(-((Y - .33) / .12) ** 2)) * suave(.05, .3, Y)
faixa = faixa * (1 - .85 * suave(.62, .30, X) * suave(.50, .40, Y))      # céu limpo atrás do título
plano = lerp(plano, lerp(P["nuvem"] * .86, P["nuvem"], suave(.4, .75, n2)), faixa * (.75 if not N else .45))
ceu = np.ones((H, W), bool)
ang = .22 * np.sin(X * 7 + 2) + (n1 - .5) * 1.5
roda = np.arctan2(Y - SY, (X - SX) * W / H) + np.pi / 2
k = np.exp(-(dist / .24) ** 2)
ang = np.arctan2(np.sin(2 * ang) * (1 - k) + np.sin(2 * roda) * k, np.cos(2 * ang) * (1 - k) + np.cos(2 * roda) * k) / 2
raio = .058 if not N else .042
sol = dist < raio
plano[sol] = P["sol"]

# ---------- plano: montes, do longe para o perto
def monte(topo, c, seed, luz, textura=1.):
    topo = topo + borra(np.interp(np.linspace(0, 1, W), np.linspace(0, 1, 46), np.random.default_rng(seed).normal(0, .0065, 46))[None, :], W * .006)
    m = Y > topo
    ny = nuvem(H, W, 300 * E, 5, seed, (2.4, .8))
    ny2 = nuvem(H, W, 90 * E, 4, seed + 50, (3.4, .7))
    prof = np.clip((Y - topo) / .2, 0, 1)
    incl = -np.gradient(topo[0]) * W                       # encosta virada para o astro
    lado = np.clip(incl * np.tanh((X[0] - SX) * 14) * -.8 + .5, 0, 1)[None, :]
    l = np.clip((ny - .42) * 1.7 + lado * .5 - prof * .7, 0, 1) * luz * (.35 + .65 * np.exp(-((X - SX) / .5) ** 2))
    t = lerp(c * 1.0, P["luzh"], l * .75)
    t = t * (1 - .26 * textura * suave(.5, .8, ny2)[..., None] * (1 - l[..., None])) * (1 - .16 * prof[..., None])
    borda = np.exp(-np.clip(Y - topo, 0, 1) / .006) * np.exp(-((X - SX) / .3) ** 2)
    t = lerp(t, P["brasa"], borda * .8 * luz)
    campo = suave(.62, .70, nuvem(H, W, 210 * E, 2, seed + 90, (3.2, .7)))      # talhões mais claros e mais escuros
    t = t * (1 + (.16 * campo - .06)[..., None] * textura)
    plano[m] = np.clip(t, 0, 1)[m]
    d = np.arctan(np.gradient(topo[0]) * H * (1 - 0))[None, :] + (ny - .5) * .9
    ang[m] = np.broadcast_to(d, (H, W))[m]
    ceu[m] = False
G = lambda a, c, s: a * np.exp(-((X - c) / s) ** 2)
monte(.515 - G(.055, .12, .13) - G(.075, .36, .10) - G(.04, .52, .09) - G(.05, .98, .12) - .006 * np.sin(X * 31), P["h1"], 11, .5, .4)
monte(.585 - G(.05, .22, .14) - G(.02, .47, .08) - G(.055, .98, .10) - .004 * np.sin(X * 23), P["h2"], 12, .7, .7)
TC = .640 - G(.155, .715, .135) - G(.03, .05, .2) - .004 * np.sin(X * 17)
monte(TC, P["h3"], 13, 1.)
monte(.775 - G(.075, .16, .22) - G(.05, 1.0, .20) + G(.035, .58, .12), P["h4"], 14, .75)

# ---------- plano: rio em perspectiva
t = np.clip((Y - .600) / .40, 0, 1)
def ond(sem, k):                                        # ondulação lenta ao longo do curso
    g = np.random.default_rng(sem).normal(0, 1, k); return np.interp(np.linspace(0, k - 1, H), np.arange(k), g)[:, None]
cx = .672 - .055 * np.sin(t ** .62 * 7.4) * (.35 + t) - .115 * t + borra(ond(5, 22), H * .012) * .007 * (.25 + t)
lg = (.0035 + .125 * t ** 1.75) * (1 + .13 * borra(ond(6, 34), H * .008))
rio_em = lambda fy: (float(cx[min(H - 1, int(fy * H)), 0]), float(lg[min(H - 1, int(fy * H)), 0]))
q = (X - cx) / lg
rio = (np.abs(q) < 1 + (nuvem(H, W, 46 * E, 3, 31) - .5) * .22) & (Y > .600)
ag = nuvem(H, W, 120 * E, 4, 21, (5, .35))
cr = lerp(P["agua"], P["meio"] * .9 + .05, suave(.35, .85, ag) * .75 + .25 * np.abs(q) ** 3)
cr = lerp(cr, P["sol"], np.exp(-((X - cx - .1 * lg) / (lg * .4)) ** 2) * suave(.45, .75, ag) * .7)
plano[rio] = cr[rio]; ang[rio] = 0
beira = ~rio & (np.abs(q) > .8) & (np.abs(q) < 1 + .10 + .004 / lg) & (Y > .600)
plano[beira] = plano[beira] * .72
monte(.955 - G(.085, .02, .26) - G(.10, .99, .22) + G(.03, .47, .2), P["h5"], 15, .45)

# ---------- pintura: do pincel grande ao pequeno
T = Tela(W, H, P["h2"] if not N else P["alto"], 5)
e = lambda n: n * E
perto = np.exp(-((X - .72) / .16) ** 2 - ((Y - .53) / .13) ** 2)
T.camada(plano, ang, e(74), 9, .0, relevo=.18, var=.03, tolera=.35, carga=1.3)
T.camada(plano, ang, e(46), 9, .04, relevo=.6, var=.036, tolera=.26)
T.camada(plano, ang, e(27), 9, .075, relevo=.85, var=.038, tolera=.19, densidade=.9)
det = np.where(ceu, .12, .4) + perto + rio * .5
T.camada(plano, ang, e(11), 10, .10, onde=det, relevo=.5, var=.028, tolera=.14)
T.camada(plano, ang, e(6), 9, .12, onde=np.where(ceu, .0, .12) + perto, relevo=.4, var=.022, tolera=.12)

# ---------- astro
sx, sy, R = SX * W, SY * H, raio * H
if not N:
    for k in range(46):                              # halo em pinceladas curtas
        a = k / 46 * 2 * np.pi + r.normal(0, .05); q0 = R * r.uniform(1.25, 2.6); da = r.uniform(.10, .22)
        p = [(sx + q0 * np.cos(a + s * da), sy + q0 * np.sin(a + s * da)) for s in (-1, 0, 1)]
        T.pincelada(p, e(r.uniform(9, 17)), mistura(P["brasa"], P["sol"], r.random()), carga=.8, relevo=.8, molha=.45, ponta=1)
T.pincelada([(sx - R * .5, sy), (sx, sy), (sx + R * .5, sy)], R * 1.2, P["sol"], carga=1.6, relevo=.5, molha=0, var=.01)
for k in range(130):
    a, q0 = r.uniform(0, 2 * np.pi), R * np.sqrt(r.random()) * .97
    px, py, b = sx + q0 * np.cos(a), sy + q0 * np.sin(a), a + np.pi / 2 if q0 > R * .6 else r.normal(-.4, .3)
    s = R * .2
    T.pincelada([(px - s * np.cos(b), py - s * np.sin(b)), (px, py), (px + s * np.cos(b), py + s * np.sin(b))], e(13),
                mistura(P["sol"], P["brasa"], r.random() * .3 * q0 / R), carga=1.5, relevo=1.2, molha=.02, var=.01, ponta=1)
if N:
    for k in range(230):
        px, py = r.random() * W, r.random() ** 1.3 * .46 * H
        if np.hypot(px - sx, py - sy) < R * 2.2 or not ceu[int(py), int(px)]: continue
        s = e(r.choice([2.5, 3.5, 5, 8], p=[.5, .3, .15, .05]))
        T.pincelada([(px - s * .7, py), (px, py + .4), (px + s * .7, py)], s, P["sol"] * r.uniform(.75, 1), carga=1.4, relevo=.9, ponta=1)

# ---------- campo: fileiras de vinha, sebes e brilho do rio
def pe(fx, fy):                                         # é chão livre?
    i, j = int(fy * H), int(fx * W)
    return 0 <= i < H and 0 <= j < W and not ceu[i, j] and not rio[i, j] and not beira[i, j]
for x0, y0, lx, n, inc, cv in ((.20, .625, .17, 9, .020, .5), (.80, .700, .15, 8, -.022, -.5), (.44, .800, .10, 7, .02, .6), (.03, .640, .10, 7, .012, .3)):
    for k in range(n):
        yb, q0 = y0 + k * (.0075 + .0011 * k), .8 + .05 * k
        for u in np.linspace(0, 1, int(9 * lx / .15)):       # sulcos contínuos, com falhas
            fx, fy = x0 + (u - .06 * k * cv) * lx * q0, yb + inc * np.sin(u * 2.6) * cv + r.normal(0, .0008)
            s, dy = e(11 + k * 1.3), inc * np.cos(u * 2.6) * 2.6 * cv / (lx * q0) * H / W
            if not (pe(fx - s / W, fy) and pe(fx + s / W, fy)) or r.random() < .12: continue
            for dz, cc, g, op in ((0, mistura(P["f1"], P["f2"], r.random() * .4), .34, .8), (-s * .2, mistura(P["f2"], P["f3"], r.random() * .35), .17, .7)):
                T.pincelada(curva([(fx * W - s, fy * H - s * dy + dz), (fx * W, fy * H + dz - s * .12), (fx * W + s, fy * H + s * dy + dz)], 6),
                            s * g, cc, relevo=.6, ponta=1, molha=.3, opac=op)
for k in range(26):                                     # moitas espalhadas, em grupos
    gx, gy = r.random(), r.uniform(.56, .86)
    for i in range(int(r.integers(5, 13))):
        fx, fy = gx + r.normal(0, .012), gy + r.normal(0, .004)
        if not pe(fx, fy): continue
        s = e(4 + (fy - .5) * 34) * r.uniform(.7, 1.3); c = P["f0"] if r.random() < .5 else mistura(P["f1"], P["f2"], r.random())
        T.pincelada(curva([(fx * W - s, fy * H), (fx * W - s * .5, fy * H - s * .45), (fx * W + s * .5, fy * H - s * .45), (fx * W + s, fy * H)], 5), s, c, relevo=.6, ponta=1)
for k in range(520):                                    # ondas
    fy = .61 + .40 * r.random() ** .7; u = r.uniform(-.92, .92)
    c0, l0 = rio_em(fy)
    s = l0 * W * r.uniform(.08, .42); px, py = (c0 + u * l0 * .86) * W, fy * H
    if px + s > (c0 + l0) * W or px - s < (c0 - l0) * W: continue
    c = [P["meio"], P["h3"], P["sol"], P["brasa"], P["agua"]][r.choice(5, p=[.36, .14, .16, .05, .29])]
    T.pincelada(curva([(px - s, py), (px, py + s * .05), (px + s, py)], 6), max(e(2.5), l0 * W * r.uniform(.03, .065)), c, carga=1.05, relevo=.8, molha=.45, ponta=1)
for k in range(700):                                    # margens
    fy = .605 + .41 * r.random(); tt = (fy - .6) / .4; ld = r.choice((-1, 1))
    c0, l0 = rio_em(fy)
    fx = c0 + ld * l0 * r.uniform(.95, 1.30) + ld * .001; s = e(4 + 18 * tt) * r.choice((.6, 1, 1.7), p=(.4, .45, .15))
    c = P["f0"] if r.random() < .45 else mistura(P["f1"], P["f3"], r.random() * .75)
    T.pincelada([(fx * W, fy * H + s * .3), (fx * W + r.normal(0, .3) * s, fy * H - s * .3), (fx * W + r.normal(0, .6) * s, fy * H - s)], s * .4, c, relevo=.5, ponta=2)

# ---------- ciprestes e cidade, com volume de verdade
def cipreste(cx, by, alt, lg):
    for k in range(int(70 * alt / e(70))):
        s = r.random(); lx = r.normal(0, .42) * lg * np.sin(np.pi * min(.97, s * .9 + .1)) ** .7
        px, py = cx + lx, by - s * alt
        c = P["f0"] if lx < lg * .12 or r.random() < .35 else mistura(P["f1"], P["f2"], r.random())
        T.pincelada([(px, py + e(7)), (px + lx * .05, py), (cx + lx * .72, py - e(9))], e(r.uniform(3, 5.5)), c, relevo=.45, ponta=1, var=.02)

def torto(p, amp):
    """Entorta o polígono: parede caiada à mão não tem linha reta."""
    o = []
    for i in range(len(p)):
        a, b = np.array(p[i], float), np.array(p[(i + 1) % len(p)], float)
        n = max(2, int(np.hypot(*(b - a)) / e(9)))
        for k in range(n):
            o.append(a + (b - a) * k / n + rc.normal(0, amp * (1.5 if k == 0 else .8), 2))
    return np.array(o)

def parede(p, c, relevo, solta=.10):
    """Uma cor de base e, por cima, pinceladas soltas de cores vizinhas."""
    p = torto(p, e(1.1)); m = mascara(H, W, p); (x0, y0), (x1, y1) = p.min(0), p.max(0)
    T.placa(p, c, e(8), rc.normal(.1, .25), relevo * .7, .03)
    for _ in range(int((x1 - x0) * (y1 - y0) / e(8) ** 2 * .55) + 2):
        px, py = rc.uniform(x0, x1), rc.uniform(y0, y1); a = rc.choice((rc.normal(0, .3), rc.normal(1.5, .3))); q = e(rc.uniform(4, 11))
        v = rc.random(); cc = mistura(c, P["frente"], v * solta * 2) if v < .4 else mistura(c, P["sol"] if relevo > .7 else P["f2"], v * solta * 2.4)
        T.pincelada([(px - q * np.cos(a), py - q * np.sin(a)), (px, py + rc.normal(0, e(1))), (px + q * np.cos(a), py + q * np.sin(a))],
                    e(rc.uniform(4, 8)), np.clip(cc + rc.normal(0, .02), 0, 1), relevo=relevo, molha=.3, var=.025, ponta=1, dentro=m)

def vao(px, py, lg, al, c):
    T.pincelada([(px + rc.normal(0, e(.6)), py - al / 2), (px, py), (px + rc.normal(0, e(.6)), py + al / 2)], lg, c, carga=1.3, relevo=.15, var=.03, molha=.15, ponta=1)

def cupula(ox, oy, R):
    for k in range(int(70 + R * R * .5)):
        a, b = rc.uniform(0, np.pi), np.sqrt(rc.random()); ux, uy = b * np.cos(a), b * np.sin(a) * 1.08
        lu = np.clip(ux * .8 + uy * .35 + rc.normal(0, .1), 0, 1); q = R * .26
        c = lerp(P["f1"] if N else mistura(P["f1"], P["f2"], .5), P["frente"] if N else P["muro"], np.array(lu * 1.1))
        T.pincelada([(ox + R * ux - q * uy, oy - R * uy - q * ux * .5), (ox + R * ux, oy - R * uy), (ox + R * ux + q * uy, oy - R * uy + q * ux * .5)], max(e(3), R * .24), c, relevo=.6, var=.02, ponta=1)

def casa(cx, by, w, h, d, tipo):
    """tipo: laje, abobada, telhado ou torre. A luz vem da direita."""
    sob = by + e(9)                                     # o pé da parede entra no chão
    dx, dy = d, -d * rc.uniform(.12, .34); inc = rc.normal(0, .025) * w
    f = [(cx, sob), (cx + w, sob + inc), (cx + w, by - h + inc * .5), (cx, by - h)]
    l = [(cx + w, sob + inc), (cx + w + dx, sob + dy), (cx + w + dx, by + dy - h * rc.uniform(.94, 1.03)), (cx + w, by - h + inc * .5)]
    cf = mistura(P["frente"], (P["f2"], P["teto"], P["h1"])[rc.integers(3)], rc.uniform(0, .42))
    cl = mistura(P["muro"], (P["brasa"], P["teto"], P["frente"])[rc.integers(3)], rc.uniform(0, .32))
    if tipo == "telhado":                               # duas águas baixas, com a cumeeira torta
        k = h * rc.uniform(.22, .38); topo = (cx + w * rc.uniform(.42, .58), by - h - k)
        fim = (topo[0] + dx, topo[1] + dy)
        parede(l, cl, 1.); parede(f[:2] + [f[2], topo, f[3]], cf, .55)
        ct = mistura(cor("#d99a72") if not N else P["f2"], P["h1"] if not N else P["f1"], rc.uniform(.25, .6))
        parede([f[2], topo, fim, l[2]], ct, .9, .16)
        T.pincelada([f[3], topo, fim], e(3.5), P["teto"], relevo=.7, molha=.2)
    else:
        parede([f[3], f[2], l[2], (cx + dx, by - h + dy)], P["teto"] * rc.uniform(.93, 1), .8)
        parede(l, cl, 1.); parede(f, cf, .55)
        if rc.random() < .6:                            # mureta irregular da laje
            T.pincelada(curva([f[3], (cx + w * .5, by - h - e(rc.uniform(0, 3))), f[2], l[2]], 8), e(rc.uniform(2.5, 5)), mistura(P["teto"], P["muro"], rc.random()), relevo=.8, molha=.2, ponta=1)
        if tipo == "abobada":
            cupula(cx + (w + dx) * .5, by - h + dy * .5 + e(2), min(w, d + w * .4) * rc.uniform(.42, .5))
        if tipo == "torre":
            cupula(cx + (w + dx) * .5, by - h + dy * .5 + e(2), (w + dx) * .36)
            for k in (.80, .45): vao(cx + w * .5, by - h * k, e(6), e(15), P["vao"])
            vao(cx + w + dx * .55, by - h * .8 + dy * .5, e(5), e(13), P["f2"] if not N else P["vao"])
            T.pincelada([(cx - e(2), by - h * .66), (cx + w, by - h * .655), (cx + w + dx, by - h * .66 + dy)], e(4), P["teto"], relevo=.7, molha=.2)
            return
    acesa = lambda: P["vao"] if not N or rc.random() < .6 else P["f0"]
    for k in range(rc.integers(1, 3) if w > e(26) else 1):                  # janelas sem alinhar
        vao(cx + w * rc.uniform(.18, .82), by - h * rc.uniform(.45, .78), e(rc.uniform(3.5, 6)), e(rc.uniform(7, 11)), acesa())
    if rc.random() < .45: vao(cx + w * rc.uniform(.25, .75), by - e(5), e(rc.uniform(7, 10)), e(19), P["vao"] if not N else P["f0"])
    if d > e(16) and rc.random() < .6: vao(cx + w + d * .5, by + dy * .5 - h * rc.uniform(.45, .7), e(4), e(8), P["f2"] if not N else acesa())

def copa(px, py, s):                                    # arvoredo entre as casas
    for k in range(int(9 + s / e(1.4))):
        a, b = rc.normal(0, .5) * s, abs(rc.normal(0, .5)) * s; q = s * .22
        c = P["f0"] if a < 0 or rc.random() < .35 else mistura(P["f1"], P["f3"], rc.random() * .7)
        T.pincelada([(px + a - q, py - b), (px + a, py - b - q * .5), (px + a + q, py - b + q * .3)], max(e(3), s * .22), c, relevo=.5, ponta=1, var=.03)

rc = np.random.default_rng(23)
chao = lambda fx, k=0: TC[0, int(np.clip(fx, 0, .999) * W)] * H + e(k)
for fx, a in ((.598, 78), (.611, 56), (.834, 84), (.846, 58), (.745, 84)):
    cipreste(fx * W, chao(fx, 12), e(a), e(15))
obra = []                                               # a cidade sobe o morro em voltas, sem fileira reta
for volta, (x0, x1, dz, esc) in enumerate(((.655, .785, 2, .80), (.632, .806, 24, .90), (.622, .815, 48, 1.), (.640, .800, 74, 1.08), (.668, .775, 100, 1.12))):
    fx = x0 + rc.uniform(0, .01)
    while fx < x1:
        w = e(rc.uniform(24, 50)) * esc; meio = 1 - abs(fx - .718) / .11
        h = e(rc.uniform(24, 42) + 20 * max(0, meio) * rc.random() * (volta < 3)) * esc; d = e(rc.uniform(10, 32)) * esc
        tipo = rc.choice(("laje", "abobada", "telhado"), p=(.54, .15, .31))
        obra.append((chao(fx, dz + rc.normal(0, 6)) + e(4), fx * W, w, h, d, tipo))
        fx += (w + d * .7) / W * rc.uniform(.80, 1.25)
obra += [(chao(.700, 14), .700 * W, e(27), e(122), e(17), "torre"), (chao(.768, 22), .768 * W, e(20), e(74), e(13), "torre"), (chao(.727, 30), .727 * W, e(54), e(58), e(30), "abobada")]
for by, x0, w, h, d, tipo in sorted(obra):
    casa(x0, by, w, h, d, tipo)
    if rc.random() < .42: copa(x0 + w * rc.uniform(-.2, 1.3), by + e(9), e(rc.uniform(9, 20)))
    if rc.random() < .10: cipreste(x0 - e(4), by + e(8), e(rc.uniform(30, 48)), e(9))
for k in range(34):                                     # o mato desce o morro e desmancha a borda da cidade
    fx = rc.normal(.72, .052); copa(fx * W, chao(fx, rc.uniform(98, 128) - abs(fx - .72) * 420), e(rc.uniform(7, 18)))
for fx, a, k in ((.630, 50, 66), (.818, 58, 58), (.690, 42, 118)):
    cipreste(fx * W, chao(fx, k), e(a), e(12))

# ---------- oliveiras
def arvore(cx, by, alt, semente, inclina=0., niveis=5):
    """A árvore cresce: cada galho entorta, afina e se divide. A folha nasce só onde há ramo."""
    q = np.random.default_rng(semente); s = e(alt); galhos, folhas = [], []
    def cresce(x0, y0, ang_, comp, gros, n):
        m = max(5, int(comp / (s * .03))); pts = [(x0, y0)]; g = ang_
        cai = q.random() < (.12 if n >= niveis - 1 else .38)            # uns galhos pendem, outros sobem
        for i in range(m):
            alvo = (np.pi / 2 + np.sign(np.cos(g)) * -1.9) if cai and i > m * .35 else np.pi / 2
            g += q.normal(0, .20) + (alvo - g) * (.10 if cai else .045)
            x0, y0 = x0 + np.cos(g) * comp / m, y0 - np.sin(g) * comp / m
            pts.append((x0, y0))
            if n <= 2 and q.random() < .75:
                folhas.append((x0, y0, g, n))
            if 1 < n < niveis and i > m * .3 and q.random() < .20:       # broto no meio do galho
                cresce(x0, y0, g + q.choice((-1, 1)) * q.uniform(.5, 1.25), comp * q.uniform(.35, .6), gros * .42, n - 1 - int(q.random() < .3))
        galhos.append((n, np.array(pts), gros))
        if n > 1:
            for k in range(int(q.choice((2, 3), p=(.6, .4)))):
                cresce(x0, y0, g + q.normal(0, .30) + (k - .7) * q.uniform(.45, .95), comp * q.uniform(.55, .92), gros * q.uniform(.5, .72), n - 1)
    pernas = int(q.integers(1, 3)) if niveis > 3 else 1
    for k in range(pernas):                                             # às vezes dois troncos da mesma raiz
        cresce(cx + (k - .4) * s * .05 * (pernas > 1), by, np.pi / 2 - inclina + (k * 2 - 1) * .26 * (pernas > 1) + q.normal(0, .08), s * q.uniform(.24, .33), s * .085, niveis)
    F = np.array(folhas); xm, ym = np.median(F[:, 0]), np.median(F[:, 1]); dl = np.sign(sx - cx)
    for k in range(int(16 + s / e(9))):                                 # sombra quebrada no chão
        a = q.normal(-.08 * dl, .24); T.pincelada([(cx + s * (a - .07), by + q.normal(.01, .022) * s), (cx + s * (a + .07), by + q.normal(.01, .022) * s)], s * q.uniform(.015, .04), P["f0"], carga=.8, relevo=.1, molha=.4, ponta=1)
    def folha(x_, y_, g, l, tam):
        c = lerp(P["f0"], P["f1"], np.array((l + .8) * 1.0)) if l < .25 else mistura(P["f1"], P["f2"], min(1, (l - .25) * 1.7)) if l < .8 else mistura(P["f2"], P["f3"], min(1, (l - .75) * 1.7))
        a = -g + q.normal(0, .7); k = tam * q.uniform(.6, 1.4)
        T.pincelada([(x_ - k * np.cos(a), y_ - k * np.sin(a)), (x_, y_ + k * q.normal(0, .2)), (x_ + k * np.cos(a), y_ + k * np.sin(a))], max(e(2.2), k * q.uniform(.45, .8)), c, relevo=.3 + .5 * max(0, l), ponta=1, var=.025, molha=.12)
    tam = max(e(3), s * .0145); por = int(np.clip(9000 * min(1, alt / 330) / len(F), 1, 14))
    luz_ = lambda x_, y_: np.clip((ym - y_) / s * 2.1 + (x_ - xm) / s * dl * 1.3 + q.normal(.08, .30), -1, 1.15)
    for x_, y_, g, n in folhas:                                         # massa do fundo, escura
        for _ in range(por): folha(x_ + q.normal(0, tam * 2.6), y_ + q.normal(0, tam * 2.2), g, luz_(x_, y_) * .5 - .5, tam * 1.15)
    for n, pts, gros in sorted(galhos, key=lambda v: v[0]):             # ramos finos antes, tronco por último
        fios = 9 if n == niveis else 5 if n == niveis - 1 else 2 if n > 1 else 1
        for i in range(fios):
            u = (i / max(1, fios - 1) - .5) * 2; clara = u * dl > .15
            c = P["tronco"] if not clara else mistura(P["f1"], P["f2"], q.uniform(0, .8))
            pp = pts + np.array([u * gros * .36, 0]) * np.linspace(1.15, .7, len(pts))[:, None] + q.normal(0, gros * .05, pts.shape)
            if n == niveis: pp = np.vstack([pp[0] + (u * gros * .75, gros * .28), pp])       # a raiz abre no chão
            T.pincelada(curva(pp, 5), max(e(1.8), gros * (.5 if fios > 2 else .8) * q.uniform(.7, 1.1)), c, seca=.2, relevo=.55, ponta=2, var=.025)
    frente = [(luz_(x_, y_), x_, y_, g) for x_, y_, g, n in folhas for _ in range(por) if q.random() < .62]
    for l, x_, y_, g in sorted(frente, key=lambda v: v[0] + q.normal(0, .25)):
        folha(x_ + q.normal(0, tam * 2.8), y_ + q.normal(0, tam * 2.2), g, l, tam)
    for n, pts, gros in galhos:                                         # ramos que furam a copa, uns nus
        if n < niveis - 1 and q.random() < .16:
            T.pincelada(curva(pts, 4), max(e(1.8), gros * .6), P["tronco"] if q.random() < .7 else P["f2"], relevo=.4, ponta=2, var=.02)

for fx, fy, a, sm, inc in ((.300, .757, 150, 41, .10), (.352, .727, 88, 42, -.15), (.392, .748, 124, 43, .05), (.452, .716, 70, 44, .2), (.492, .733, 104, 45, -.12),
                           (.885, .742, 118, 46, -.1), (.925, .718, 76, 47, .12), (.560, .700, 58, 48, .1), (.235, .722, 74, 49, 0)):
    arvore(fx * W, fy * H, a, sm, inc, 4 if a > 95 else 3)
arvore(.135 * W, .965 * H, 640, SE, .06)
arvore(.945 * W, .975 * H, 560, SD, .12)

# ---------- capim e flores do primeiro plano
base = (.955 - G(.085, .02, .26) - G(.10, .99, .22) + G(.03, .47, .2))[0]
tufo = nuvem(H, W, 130 * E, 3, 77)
for k in range(4600):
    fx = r.random(); y0 = base[int(fx * W)] + r.random() ** .8 * (1.02 - base[int(fx * W)])
    a = e(r.uniform(12, 34)) * (.5 + y0 - base[int(fx * W)] + .5); t0 = r.normal(.15, .35)
    if tufo[int(min(y0, .999) * H), int(fx * W)] < r.random() * .85: continue
    a *= .6 + tufo[int(min(y0, .999) * H), int(fx * W)] * .9
    if y0 * H - a < (base[int(fx * W)]) * H - e(16): continue
    c = P["f0"] if r.random() < .45 else mistura(P["h4"], P["f3"], r.random() ** 2 * .75)
    T.pincelada(curva([(fx * W, y0 * H), (fx * W + a * t0 * .4, y0 * H - a * .6), (fx * W + a * t0, y0 * H - a)], 6), e(r.uniform(2.5, 5)), c, relevo=.4, ponta=2, var=.02)
for k in range(150):
    fx = r.choice([r.normal(.33, .09), r.normal(.72, .08)]); i = int(np.clip(fx, 0, .999) * W)
    y0 = (base[i] + r.uniform(.012, .06)) * H; s = e(r.uniform(3.5, 7))
    if not 0 < y0 < H: continue
    T.pincelada([(i - s, y0), (i, y0 - s * .5), (i + s, y0)], s, P["flor"] * r.uniform(.88, 1), carga=1.4, relevo=1., ponta=1)
if not N:
    for fx, fy, s in ((.555, .30, 21), (.592, .265, 16), (.525, .255, 13), (.612, .318, 12)):
        for v_ in (-1, 1):
            T.pincelada(curva([(fx * W, fy * H), (fx * W + v_ * e(s) * .55, fy * H - e(s) * .55), (fx * W + v_ * e(s) * 1.25, fy * H - e(s) * .25)], 8), e(4.5), P["vao"], carga=1.4, relevo=.3, ponta=2)
m = int(e(24)); T.luz(1. if not N else .9).crop((m, m, W - m, H - m)).save(saida)      # corta a borda crua da tela
