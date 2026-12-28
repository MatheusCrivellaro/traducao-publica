"""Capa da Tradução Pública: a cidade no monte, o caminho, o pastor junto ao rio e as oliveiras.

A cena tem lógica: o rio corre pelo vale; o caminho vem do primeiro plano, passa a ponte e sobe
até a porta da cidade; os terraços de pedra acompanham a curva do morro; toda sombra foge do sol.

Uso: python3 capa.py dia|noite saida.png [escala]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
from PIL import Image, ImageDraw
from tinta import *

hora, saida = sys.argv[1], sys.argv[2]
E = float(sys.argv[3]) if len(sys.argv) > 3 else 1.
W, H = int(2400 * E), int(1400 * E)
N = hora == "noite"
P = dict(alto="#1b3c9b", meio="#4f7fd0", baixo="#b9d0ef", brasa="#fbe9c6", sol="#fffaf0", nuvem="#eef3fd",
         h1="#86aaea", h2="#5a87de", h3="#3866c8", h4="#2549a0", h5="#152f7c", luzh="#c4d9f8", agua="#dbe7fa",
         muro="#fff1d6", frente="#8fabe0", teto="#e4ebfa", vao="#1c3380", f0="#0f2262", f1="#26499f", f2="#5b86d2",
         f3="#bccff0", tronco="#14235c", flor="#fbf6ea", terra="#dccbc0", pedra="#c3d0ec", anemona="#d9694f", la="#fdf4e2")
if N:
    P = dict(alto="#060b26", meio="#13235e", baixo="#33539f", brasa="#a9c0ec", sol="#f6f7ff", nuvem="#4a69b4",
             h1="#2b4891", h2="#213c82", h3="#172e6c", h4="#0f2156", h5="#080f33", luzh="#8fa9de", agua="#7f9ddb",
             muro="#c3d2f3", frente="#2c4690", teto="#8aa3da", vao="#ffc774", f0="#050a24", f1="#0f1f52", f2="#26428c",
             f3="#7895d6", tronco="#050920", flor="#9fb4e6", terra="#5b76b8", pedra="#6f8bca", anemona="#6a5a9e", la="#c9d6f5")
P = {k: cor(v) for k, v in P.items()}
y, x = np.mgrid[0:H, 0:W]
X, Y = x / W, y / H
SX, SY = .775, .375 if not N else .25            # astro
r = np.random.default_rng(7)
lerp = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
suave = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))     # aceita a > b

G = lambda a, c, s: a * np.exp(-((X - c) / s) ** 2)
e = lambda n: n * E

# ---------- plano: céu
dist = np.hypot((X - SX) * W / H, Y - SY)
n1, n2 = nuvem(H, W, 520 * E, 5, 3, (2.6, 1)), nuvem(H, W, 260 * E, 5, 4, (3, 1))
v = Y / .56 + (n1 - .5) * .22 + .30 * np.exp(-(dist / .55) ** 2) - .14 * suave(.6, .2, X) * suave(.62, .3, Y)
plano = lerp(P["alto"], P["meio"], suave(.12, .72, v))
plano = lerp(plano, P["baixo"], suave(.6, 1.05, v))
plano = lerp(plano, P["brasa"], np.exp(-(dist / (.27 if not N else .15)) ** 2) * (.95 if not N else .6))
roda = np.arctan2(Y - SY, (X - SX) * W / H) + np.pi / 2
k = np.exp(-(dist / .24) ** 2)
ang = .22 * np.sin(X * 7 + 2) + (n1 - .5) * 1.5
ang = np.arctan2(np.sin(2 * ang) * (1 - k) + np.sin(2 * roda) * k, np.cos(2 * ang) * (1 - k) + np.cos(2 * roda) * k) / 2
# nuvens com corpo: gomos sobre uma base chata, claras do lado do sol e azuladas embaixo
q0 = np.random.default_rng(12); massa = np.zeros((H, W)); fino = nuvem(H, W, 90 * E, 5, 61, (1.7, 1))
rasg = nuvem(H, W, 210 * E, 6, 62, (2.6, 1))
for nx, ny, tam, gomos, est in ((.955, .150, .070, 15, 1.9), (.615, .150, .040, 11, 2.6), (.455, .395, .044, 13, 2.4), (.305, .440, .024, 8, 3.0), (.985, .395, .030, 8, 2.4), (.86, .050, .026, 9, 3.2)):
    for i in range(gomos):                              # gomos de tamanhos bem diferentes, mais altos perto do meio
        u = np.clip(q0.normal(0, .45), -1, 1); g = tam * q0.uniform(.18, .62) * (1.15 - abs(u)); sobe = (1 - abs(u)) * tam * q0.uniform(-.05, .75)
        massa = np.maximum(massa, np.exp(-(((X - nx - u * tam * est) / (g * 1.5)) ** 2 + ((Y - ny + sobe) / (g * .95)) ** 2)) * q0.uniform(.75, 1.05))
    cauda = np.exp(-(((X - nx - tam * .4) / (tam * est * 1.25)) ** 2 + ((Y - ny - (X - nx) * .05) / (tam * .26)) ** 2)) * .62
    massa = np.maximum(massa, cauda)
corpo = suave(.36, .74, massa + (rasg - .5) * .55 + (fino - .5) * .22)
gy, gx = np.gradient(borra(massa, 9 * E)); m = np.hypot(gx, gy) + 1e-6
dx_, dy_ = (X - SX) * W / H, Y - SY; dd = np.hypot(dx_, dy_) + 1e-6
rumo = (gx * dx_ + gy * dy_) / (m * dd) * np.clip(m * 90 * E, 0, 1)            # +1 na borda voltada ao astro
lz = np.clip(.45 + .5 * rumo + .30 * (fino - .5) + .25 * np.exp(-(dist / .3) ** 2), 0, 1)
tn = lerp(mistura(P["meio"], P["nuvem"], .45), P["nuvem"], lz); tn = lerp(tn, P["brasa"], suave(.62, 1, lz) * np.exp(-(dist / .5) ** 2))
plano = lerp(plano, tn, corpo * (.86 if not N else .5))
fiapo = suave(.60, .86, n1 * .5 + n2 * .5) * suave(.10, .3, Y) * (1 - .9 * suave(.55, .3, X) * suave(.5, .4, Y))
plano = lerp(plano, P["nuvem"], fiapo * (.5 if not N else .3))
ang = np.where(corpo > .4, np.arctan2(gy, gx) + np.pi / 2, ang)
raio = .058 if not N else .042
sol = dist < raio; plano[sol] = P["sol"]; ceu = np.ones((H, W), bool)

# ---------- plano: a terra
def crista(topo, seed, amp=.0065):
    return topo + borra(np.interp(np.linspace(0, 1, W), np.linspace(0, 1, 46), np.random.default_rng(seed).normal(0, amp, 46))[None, :], W * .006)

def monte(topo, c, seed, luz, pe=None, textura=1.):
    """Morro de topo a pé, com encosta clara do lado do astro e direção que segue a curva."""
    m = (Y > topo) if pe is None else (Y > topo) & (Y < pe)
    s_ = np.clip((Y - topo) / (np.maximum(pe - topo, .01) if pe is not None else .22), 0, 1)
    ny, ny2 = nuvem(H, W, 300 * E, 5, seed, (2.4, .8)), nuvem(H, W, 90 * E, 4, seed + 50, (3.4, .7))
    decl = -np.gradient(borra(topo, W * .008)[0]) * W
    lado = np.clip(decl * np.tanh((X[0] - SX) * 14) * -.8 + .5, 0, 1)[None, :]
    l = np.clip((ny - .45) * 1.3 + lado * .65 - s_ * .55, 0, 1) * luz * (.35 + .65 * np.exp(-((X - SX) / .5) ** 2))
    t = lerp(c * 1., P["luzh"], l * .75)
    t = t * (1 - .22 * textura * suave(.5, .8, ny2)[..., None] * (1 - l[..., None])) * (1 - .20 * s_[..., None])
    t = lerp(t, P["brasa"], np.exp(-np.clip(Y - topo, 0, 1) / .005) * np.exp(-((X - SX) / .28) ** 2) * .85 * luz)
    plano[m] = np.clip(t, 0, 1)[m]
    d = np.arctan(np.gradient(borra(topo, W * .006)[0]) * H)[None, :] * (1 - .75 * s_) + (ny - .5) * .7
    ang[m] = np.broadcast_to(d, (H, W))[m]; ceu[m] = False

monte(crista(.500 - G(.035, .08, .10) - G(.060, .30, .09) - G(.030, .55, .10) - G(.055, .97, .08), 21, .004), mistura(P["h1"], P["baixo"], .55), 21, .35, textura=.25)
monte(crista(.540 - G(.045, .16, .11) - G(.052, .43, .08) - G(.040, .60, .07) - G(.060, .93, .07), 11, .005), P["h1"], 11, .5, textura=.5)
monte(crista(.585 - G(.050, .29, .10) - G(.030, .52, .06) - G(.045, .995, .07), 12, .005), P["h2"], 12, .65, textura=.7)
# fundo do vale: plano, mais claro ao longe e aquecido debaixo do sol
vale = crista(np.full((1, W), .600), 14, .003); perto_ = np.clip((Y - .60) / .36, 0, 1)
nv, nv2 = nuvem(H, W, 330 * E, 5, 15, (4.2, .6)), nuvem(H, W, 120 * E, 4, 16, (4, .5))
t = lerp(mistura(P["h1"], P["h2"], .75), P["h4"], np.clip(perto_ * 1.25, 0, 1) ** .55); t = lerp(t, P["luzh"], suave(.52, .85, nv) * .42 * (1 - perto_ * .6))
t = t * (1 - .20 * suave(.55, .85, nv2) * suave(0, .3, perto_))[..., None]; m = Y > vale; plano[m] = t[m]; ceu[m] = False
ang[m] = ((nv - .5) * .8 + .12 * np.sin(X * 9))[m]
CE, PE_ = crista(.668 - G(.125, .165, .135) - G(.05, .36, .07), 17, .004), .668 + G(.070, .17, .16) + G(.03, .37, .07)
monte(CE, mistura(P["h3"], P["h4"], .25), 17, .75, PE_)
TC, PC = crista(.662 - G(.177, .715, .125), 13, .0035), .662 + G(.075, .735, .155)
monte(TC, P["h3"], 13, 1., PC)
CD, PD = crista(.690 - G(.085, 1.0, .085), 18, .004), .690 + G(.045, .98, .10)
monte(CD, mistura(P["h3"], P["h4"], .4), 18, .6, PD)

# ---------- plano: rio e caminho, deitados no chão (elipse achatada = perspectiva)
def fita(pontos, lg, achata=.30):
    im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); c = curva(pontos, 160); q = np.random.default_rng(len(pontos))
    f = np.interp(np.arange(len(c)), np.linspace(0, len(c), 60), q.normal(1, .09, 60))
    for (a, b), g in zip(c, f):
        r0 = lg(b) * g * W; d.ellipse([a * W - r0, b * H - r0 * achata, a * W + r0, b * H + r0 * achata], fill=1)
    return np.asarray(im) > 0, c
lrio = lambda b: .0060 + .092 * np.clip((b - .60) / .40, 0, 1.2) ** 1.55
lcam = lambda b: .0022 + .034 * np.clip((b - .57) / .43, 0, 1.2) ** 1.6
rio, crio = fita([(.392, .606), (.440, .609), (.490, .616), (.505, .627), (.476, .640), (.452, .655), (.470, .675), (.530, .697), (.604, .736), (.652, .790), (.655, .860), (.610, .930), (.585, 1.05)], lrio)
c1, k1 = fita([(.604, .736), (.655, .722), (.722, .708), (.778, .683), (.762, .658), (.706, .645), (.680, .624), (.700, .602), (.7215, .580)], lcam)
c2, k2 = fita([(.602, .738), (.548, .754), (.470, .776), (.405, .812), (.392, .862), (.440, .915), (.430, .965), (.370, 1.05)], lcam)
cam = (c1 | c2) & ~rio
pc = lerp(P["terra"], mistura(P["terra"], P["h2"], .55), nuvem(H, W, 60 * E, 4, 33, (2.5, .6))); pc = lerp(pc, P["h4"], np.clip((Y - .72) / .35, 0, 1) * .55)
plano[cam] = pc[cam]; ang[cam] = 0; ang[c1] = -.12
# a água devolve o céu: clara debaixo do sol, azul longe dele, escura junto da margem
ag = nuvem(H, W, 130 * E, 4, 21, (5, .35)); dentro_ = np.clip(borra(rio.astype(float), 13 * E) * 2 - 1, 0, 1)
ca = lerp(P["agua"], P["meio"], suave(.30, .80, ag + (Y - .7) * .5)); ca = lerp(ca, P["brasa"], np.exp(-((X - .66) / .10) ** 2) * suave(.5, .8, ag) * .55)
ca = lerp(mistura(P["h5"], P["h3"], .45), ca, np.maximum(suave(0, .55, dentro_), 1 - suave(.70, .79, Y))); ca = lerp(ca, P["h1"], .55 * (1 - suave(.60, .70, Y))); plano[rio] = ca[rio]; ang[rio] = 0
margem = (borra(rio.astype(float), 7 * E) > .06) & ~rio & ~cam; plano[margem] = (plano * (1 - .26 * suave(.68, .78, Y))[..., None])[margem]
FRENTE = crista(.962 - G(.080, .03, .20) - G(.095, .985, .15) + G(.045, .50, .16), 19, .004)
monte(FRENTE, P["h5"], 15, .45)
base = FRENTE[0]

# ---------- pintura: do pincel grande ao pequeno
T = Tela(W, H, P["h2"] if not N else P["alto"], 5)
perto = np.exp(-((X - .72) / .16) ** 2 - ((Y - .55) / .13) ** 2)
T.camada(plano, ang, e(74), 9, .0, relevo=.18, var=.03, tolera=.35, carga=1.3)
T.camada(plano, ang, e(46), 9, .04, relevo=.6, var=.034, tolera=.26)
T.camada(plano, ang, e(27), 9, .07, relevo=.85, var=.034, tolera=.19, densidade=.9)
T.camada(plano, ang, e(15), 10, .085, onde=np.where(ceu, .30 + corpo * .6, .6) + perto + cam, relevo=.65, var=.028, tolera=.15)
T.camada(plano, ang, e(8), 9, .11, onde=np.where(ceu, corpo * .35, .28) + perto + cam + margem, relevo=.45, var=.022, tolera=.12)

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

# ---------- ajudas do campo
livre = ~(ceu | rio | cam | margem)
def pe(fx, fy):
    i, j = int(fy * H), int(fx * W); return 0 <= i < H and 0 <= j < W and livre[i, j]
def foge(px, py):                                       # para onde cai a sombra: longe do astro, deitada no chão
    d = np.array([px - sx, (py - .47 * H) * .9]); return d / (np.hypot(*d) + 1e-6)
def sombra(px, py, comp, lg, forca=.6):
    d = foge(px, py) * comp * (1, .55); n = max(4, int(comp / (lg * .45)))
    for i in range(n):                                  # toques redondos que se somem ao longe
        u = i / (n - 1); w = lg * (1.05 - .45 * u) * r.uniform(.85, 1.15); x0, y0 = px + d[0] * u, py + d[1] * u + r.normal(0, lg * .05)
        T.pincelada([(x0 - w * .75, y0 + w * .06), (x0, y0), (x0 + w * .75, y0 - w * .06)], w * .55, P["f0"], carga=.8, relevo=.08, molha=.4, ponta=1, opac=forca * (1 - .55 * u))
def moita(px, py, s):                                   # arbusto: sombra, massa escura, luz de um lado
    sombra(px, py, s * 1.5, s * .5); dl = np.sign(sx - px)
    for k in range(int(26 + s / e(.6))):
        a, b = r.normal(0, .30), abs(r.normal(0, .30)); l = a * dl * .8 + b * .7 + r.normal(0, .25)
        c = P["f0"] if l < 0 else mistura(P["f1"], P["f2"], min(1, l * 1.3)) if l < .75 else mistura(P["f2"], P["f3"], min(1, l - .5))
        q = s * r.uniform(.10, .2); g = r.normal(-.9, .6)
        T.pincelada([(px + a * s - q * np.cos(g), py - b * s - q * np.sin(g)), (px + a * s, py - b * s), (px + a * s + q * np.cos(g), py - b * s + q * np.sin(g))], max(e(2.4), q * .75), c, relevo=.4 + .4 * max(0, l), ponta=1, var=.03)
def rocha(px, py, s):
    sombra(px, py, s * 1.2, s * .4, .5); dl = np.sign(sx - px)
    q = [(px - s, py), (px - s * .7, py - s * r.uniform(.4, .7)), (px + s * r.uniform(-.2, .3), py - s * r.uniform(.6, .95)), (px + s * .85, py - s * .4), (px + s, py)]
    T.placa(q, mistura(P["h4"], P["pedra"], .35), max(e(3), s * .3), r.normal(.2, .3), .4, .03)
    for k in range(4):
        o = r.uniform(-.1, .5) * dl; T.pincelada([(px + (o - .28) * s, py - s * r.uniform(.4, .7)), (px + o * s, py - s * r.uniform(.5, .8)), (px + (o + .28) * s, py - s * r.uniform(.35, .6))], s * r.uniform(.14, .26), mistura(P["pedra"], P["la"], r.random() * .6), relevo=.8, ponta=1, molha=.2)

# ---------- terraços: muros de pedra seca que seguem a curva do morro
arvs = []
longe = ~(borra((cam | rio).astype(float), 26 * E) > .02)
def planta(fy, fx, a):                                  # nada cresce em cima do caminho nem tapa a vista dele
    if pe(fx, fy) and longe[int(fy * H), int(fx * W)] and longe[int(max(0, fy * H - e(a) * .7)), int(fx * W)]: arvs.append((fy, fx, a))
def terracos(topo, pe_, x0, x1, niveis_, sem, s0=.28):
    q = np.random.default_rng(sem)
    for k in range(niveis_):
        s_ = s0 + (1 - s0) * (k + .5) / niveis_ + q.normal(0, .012); a, fim = x0 + q.uniform(0, .04), x1 - q.uniform(0, .05)
        fase, am = q.uniform(0, 6), q.uniform(.012, .03); xx = a
        yy = lambda f: float(topo[0, int(np.clip(f, 0, .999) * W)] * (1 - s_) + pe_[0, int(np.clip(f, 0, .999) * W)] * s_ + am * .12 * np.sin(f * 40 + fase))
        while xx < fim:
            comp = q.uniform(.018, .06); pts = [(f, yy(f)) for f in np.linspace(xx, min(xx + comp, fim), 7)]; xx += comp * q.uniform(1.0, 1.5)
            if pe_[0, int(np.clip(xx, 0, .999) * W)] - topo[0, int(np.clip(xx, 0, .999) * W)] < .028 or not all(pe(*z) for z in pts): continue
            z = np.array(pts) * (W, H); al = e(3.2 + 5.5 * max(0, pts[0][1] - .58) / .12)
            T.pincelada(z + (0, al * .9), al * 1.5, mistura(P["f0"], P["f1"], .35), carga=.85, relevo=.15, molha=.45, opac=.7, ponta=1)
            for i in range(int((z[-1, 0] - z[0, 0]) / (al * 1.5))):               # pedra por pedra, com falhas
                if q.random() < .20: continue
                u = z[0, 0] + (i + .5) * al * 1.5; v_ = np.interp(u, z[:, 0], z[:, 1]) + q.normal(0, al * .13); w_ = al * q.uniform(.45, 1.15)
                T.pincelada([(u - w_, v_), (u, v_ - al * .1), (u + w_, v_)], al * q.uniform(.6, .95), mistura(mistura(P["h3"], P["pedra"], q.random() * .85), P["la"], .5 * np.exp(-((u / W - SX) / .22) ** 2) * q.random()), relevo=.75, ponta=1, molha=.2, var=.03)
            if q.random() < .52:
                for _ in range(int(q.integers(1, 3))):
                    f = q.uniform(pts[0][0], pts[-1][0]); planta(yy(f) - q.uniform(.002, .008), f, (20 + 210 * max(0, yy(f) - .56)) * q.uniform(.7, 1.35))
terracos(CE, PE_, .0, .43, 6, 71); terracos(TC, PC, .545, .93, 6, 72, .46); terracos(CD, PD, .89, 1.0, 4, 73)
for k in range(30):                                     # olival do vale, em grupos, sem fila
    gx_, gy_ = ((.27, .765), (.885, .775), (.33, .725), (.82, .765), (.25, .74))[k % 5]; fx, fy = gx_ + r.normal(0, .045), gy_ + r.normal(0, .016)
    if fy > .70 and not (.40 < fx < .60): planta(fy, fx, (34 + 480 * (fy - .66)) * r.uniform(.6, 1.3))
for k in range(60):
    gx_, gy_ = ((.10, .80), (.30, .83), (.74, .755), (.84, .84), (.56, .67), (.52, .72))[k % 6]; fx, fy = gx_ + r.normal(0, .035), gy_ + r.normal(0, .014)
    if pe(fx, fy) and fy > .61: moita(fx * W, fy * H, e(5 + 60 * max(0, fy - .6)) * r.uniform(.6, 1.4))

# ---------- relva do vale: gestos curtos, maiores perto, em manchas de luz e sombra
rl, rl2 = nuvem(H, W, 150 * E, 4, 51, (3.2, .7)), nuvem(H, W, 420 * E, 3, 52, (3, .6))
for z in np.sort(r.random(9000) ** .75):
    fy = .625 + z * .36; fx = r.random()
    if not pe(fx, fy) or fy > base[int(fx * W)] or r.random() > .35 + .65 * rl[int(fy * H), int(fx * W)]: continue
    s = e(3 + 44 * (fy - .61)) * r.uniform(.5, 1.3); lt = rl2[int(fy * H), int(fx * W)] + r.normal(0, .12) + .08 * np.exp(-((fx - .66) / .16) ** 2)
    c = mistura(P["h5"], P["h4"], r.random()) if lt < .42 else mistura(P["h4"], P["h3"], r.random()) if lt < .62 else mistura(P["h3"], P["f2"], min(.8, (lt - .55) * 1.7))
    g = float(ang[int(fy * H), int(fx * W)]) - .30 - .5 * (rl[int(fy * H), int(fx * W)] - .5) + r.normal(0, .22)    # deita com o terreno e o vento
    q = curva([(fx * W - s * np.cos(g), fy * H - s * np.sin(g)), (fx * W, fy * H - s * .10), (fx * W + s * np.cos(g), fy * H + s * np.sin(g))], 5)
    T.pincelada(q, max(e(1.8), s * r.uniform(.16, .28)), c, relevo=.45, molha=.4, ponta=2, var=.02)

# ---------- água: reflexos deitados, brilho debaixo do sol
jr = np.argwhere(rio)
for k in range(1500):
    i, j = jr[r.integers(len(jr))]; fy = i / H
    if dentro_[i, j] < .12 * (fy > .74) or i > base[j] * H + e(10): continue
    s = lrio(fy) * W * r.uniform(.08, .34); v_ = np.exp(-((j / W - .655) / .075) ** 2)
    a, b = int(max(0, j - s)), int(min(W - 1, j + s))
    if not (rio[i, a] and rio[i, b]): continue
    fundo_ = dentro_[i, j] < .5 and fy > .74
    c = mistura(P["h4"], P["h3"], r.random()) if fundo_ and r.random() < .7 else (mistura(P["sol"], P["brasa"], r.random()) if r.random() < v_ * .5 else [P["meio"], P["agua"], P["baixo"], P["h3"]][r.choice(4, p=[.34, .32, .20, .14])])
    T.pincelada(curva([(j - s, i), (j, i + r.normal(0, s * .03)), (j + s, i)], 6), max(e(2), lrio(fy) * W * r.uniform(.018, .05)), c, carga=1.0, relevo=.7, molha=.4, ponta=1, opac=float(np.clip((fy - .58) / .10, .35, 1)))

# ---------- margens: terra úmida, pedras e juncos em tufos, com trechos limpos
jm = np.argwhere(margem); tm = nuvem(H, W, 90 * E, 2, 44)
for k in range(1100):
    i, j = jm[r.integers(len(jm))]; fy = i / H; s = e(3 + 42 * max(0, fy - .62) ** 1.1)
    if fy < .655: continue                              # ao longe a margem é só uma borda perdida
    if r.random() < .5: T.pincelada([(j - s, i), (j, i + s * .1), (j + s, i)], s * .5, mistura(P["h4"], P["terra"], r.random() * .5), relevo=.4, molha=.35, ponta=1)
    elif tm[i, j] > .60 and fy > .68:
        a = s * r.uniform(1.2, 3.2); o = r.normal(.1, .25) * a
        T.pincelada(curva([(j, i + s * .3), (j + o * .3, i - a * .6), (j + o, i - a)], 6), max(e(1.8), s * .20), P["f0"] if r.random() < .5 else mistura(P["f1"], P["f3"], r.random() * .8), relevo=.45, ponta=2)
for k in range(34):
    i, j = jm[r.integers(len(jm))]
    if i / H > .70 and tm[i, j] < .55: rocha(j, i, e(3 + 50 * (i / H - .66)) * r.uniform(.5, 1.2))

# ---------- caminho: pedras, sulcos e capim na beira
for crv, n in ((k1, 420), (k2, 1500)):                  # as pinceladas seguem o rumo de quem anda
    for _ in range(n):
        i = int(len(crv) * r.random() ** .9) if crv is k1 else int(len(crv) * r.random()); i = min(max(i, 2), len(crv) - 3)
        a, b = crv[i]; l0 = lcam(b) * W; d = (crv[i + 2] - crv[i - 2]) * (W, H); d /= np.hypot(*d) + 1e-6; u = r.uniform(-1, 1)
        x0, y0 = a * W + u * l0 * (.4 + .6 * abs(d[1])) , b * H + u * l0 * .28 * abs(d[0]); s = e(3 + 60 * max(0, b - .6)) * r.uniform(.5, 1.3)
        if not (0 <= y0 < H and 0 <= x0 < W and cam[int(y0), int(x0)]): continue
        sulco = abs(abs(u) - .45) < .09 and r.random() < .6                 # dois trilhos gastos pelas rodas
        c = mistura(P["terra"], P["h2"], r.uniform(.25, .5)) if sulco or (abs(u) > .85 and r.random() < .6) else mistura(P["terra"], [P["la"], P["h1"], P["brasa"]][r.integers(3)], r.uniform(.05, .5))
        c = mistura(c, P["h4"], float(np.clip((b - .74) * 1.6, 0, .42)))
        T.pincelada([(x0 - d[0] * s, y0 - d[1] * s * .8), (x0 + r.normal(0, s * .06), y0), (x0 + d[0] * s, y0 + d[1] * s * .8)], max(e(2), s * r.uniform(.2, .42)), c, relevo=.55, molha=.3, ponta=1)

bc = np.argwhere((borra(cam.astype(float), 6 * E) > .10) & ~rio & (borra(cam.astype(float), 6 * E) < .62))
for k in np.sort(r.integers(0, len(bc), 2600)):
    i, j = bc[k]; fy = i / H; a = e(2.5 + 46 * max(0, fy - .62)) * r.uniform(.5, 1.3); o = r.normal(.2, .4) * a
    if fy > .70 and rl[i, j] > .42 + .16 * r.random(): T.pincelada(curva([(j, i + a * .3), (j + o * .3, i - a * .2), (j + o, i - a * .6)], 5), max(e(1.8), a * .22), mistura(P["h5"], P["h3"], r.random()) if r.random() < .75 else mistura(P["h3"], P["f2"], r.random()), relevo=.4, ponta=2, molha=.2)

# ---------- ponte de pedra
def ponte():
    a, b = np.array([.560 * W, .7455 * H]), np.array([.650 * W, .7375 * H]); d = b - a; al = e(20)
    cima = np.array([a + d * u - (0, al * (.15 + 1.25 * np.sin(np.pi * u))) for u in np.linspace(0, 1, 15)])
    baixo = np.array([a + d * u + (0, al * .75) for u in np.linspace(1, 0, 15)])
    parede(np.vstack([cima, baixo]), mistura(P["frente"], P["h3"], .3), .55, .16)
    for u, lg in ((.36, .15), (.68, .135)):               # dois arcos: escuro da abóbada e fio de água clara
        c0 = a + d * u + (0, al * .8); R0 = np.hypot(*d) * lg
        arco = [c0 + (R0 * np.cos(t), -R0 * .62 * np.sin(t)) for t in np.linspace(0, np.pi, 14)]
        T.placa(arco, P["f0"], e(5), 0, .15); T.pincelada(arco, e(3.4), mistura(P["pedra"], P["la"], .3), relevo=.7, molha=.15)
        T.pincelada([c0 - (R0 * .7, 0), c0 - (0, e(1)), c0 + (R0 * .7, 0)], e(4), P["agua"], relevo=.6, ponta=1)
    for u in np.linspace(.02, .98, 26):                  # parapeito, pedra a pedra
        z = a + d * u - (0, al * (.22 + 1.25 * np.sin(np.pi * u))); T.pincelada([z - (e(4), -e(1.2)), z, z + (e(4), -e(1.2))], e(r.uniform(4, 6)), mistura(P["muro"], P["pedra"], r.random() * .7), relevo=.9, ponta=1)

# ---------- ciprestes e casas, com volume de verdade
rc = np.random.default_rng(23)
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

# ---------- a cidade: muro, porta e casas subindo o morro
chao = lambda fx, k=0: TC[0, int(np.clip(fx, 0, .999) * W)] * H + e(k)
ponte()
for fx, a in ((.598, 74), (.611, 54), (.836, 84), (.849, 58), (.745, 84)):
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
def muralha(x0, x1, dz, al):                            # panos de muro que acompanham a encosta
    fx = x0
    while fx < x1:
        w = rc.uniform(.012, .022); b0, b1 = chao(fx, dz), chao(min(fx + w, x1), dz)
        c = mistura(P["frente"], P["muro"], np.clip((fx - .70) * 5 + .25 + rc.normal(0, .08), 0, .9))
        parede([(fx * W, b0 + e(8)), ((fx + w) * W + 1, b1 + e(8)), ((fx + w) * W + 1, b1 - e(al)), (fx * W, b0 - e(al))], c, .75, .16)
        for i in range(3): T.pincelada([((fx + w * rc.uniform(0, .6)) * W, b0 - e(rc.uniform(2, al - 3))), ((fx + w * .5) * W, b0 - e(rc.uniform(2, al - 3))), ((fx + w) * W, b1 - e(rc.uniform(2, al - 3)))], e(2.2), mistura(c, P["f2"], .5), relevo=.3, molha=.3, ponta=1)
        fx += w
muralha(.652, .706, 122, 19); muralha(.737, .762, 118, 17)
gx0, gy0 = .7215 * W, .580 * H                           # a porta, com duas torres baixas
for lado, al in ((-1, 50), (1, 56)):
    casa(gx0 + lado * e(27) - e(11), gy0 + e(1), e(20), e(al), e(9), "laje")
parede([(gx0 - e(18), gy0 + e(5)), (gx0 + e(18), gy0 + e(5)), (gx0 + e(18), gy0 - e(39)), (gx0 - e(18), gy0 - e(39))], mistura(P["frente"], P["muro"], .45), .7, .15)
arco = [(gx0 - e(10), gy0 + e(6)), (gx0 - e(10), gy0 - e(15))] + [(gx0 + e(10) * np.cos(t), gy0 - e(15) - e(11) * np.sin(t)) for t in np.linspace(np.pi, 0, 9)] + [(gx0 + e(10), gy0 + e(6))]
T.placa(arco, P["f0"] if not N else mistura(P["f0"], P["vao"], .55), e(5), np.pi / 2, .2); T.pincelada(arco[1:-1], e(3), P["muro"], relevo=.7, molha=.15)
T.pincelada([(gx0 - e(9), gy0 + e(7)), (gx0, gy0 + e(6)), (gx0 + e(9), gy0 + e(7))], e(7), P["terra"], relevo=.5, ponta=1)
for fx in (.628, .641, .660, .688, .752, .771, .790, .808, .818):       # poucas árvores ao pé do muro
    copa(fx * W + rc.normal(0, e(4)), chao(fx, 133), e(rc.uniform(9, 19)))
for fx, a, k in ((.633, 52, 128), (.814, 60, 110), (.698, 40, 138), (.765, 46, 136)):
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
    fg = foge(cx, by)                                                   # sombra comprida, com furos de luz
    for k in range(int(14 + s / e(7))):
        u = q.uniform(.02, .62) * s; o = q.normal(0, .10 + .16 * u / s) * s; z = (cx + fg[0] * u + o, by + fg[1] * u * .55 + abs(o) * .04)
        T.pincelada([(z[0] - s * .05, z[1]), z, (z[0] + s * .05, z[1])], s * q.uniform(.014, .034), P["f0"], carga=.8, relevo=.1, molha=.45, ponta=1, opac=.75)
    def folha(x_, y_, g, l, tam):
        c = lerp(P["f0"], P["f1"], np.array((l + .8) * 1.0)) if l < .25 else mistura(P["f1"], P["f2"], min(1, (l - .25) * 1.5)) if l < .84 else mistura(P["f2"], P["f3"], min(.8, (l - .80) * 2.4)) if l < 1.06 else mistura(P["f3"], P["brasa"], q.uniform(.1, .6))
        a = -g + q.normal(0, .7); k = tam * q.uniform(.6, 1.4)
        T.pincelada([(x_ - k * np.cos(a), y_ - k * np.sin(a)), (x_, y_ + k * q.normal(0, .2)), (x_ + k * np.cos(a), y_ + k * np.sin(a))], max(e(1.9), k * (q.uniform(.27, .42) if tam > e(4) else q.uniform(.36, .6))), c, relevo=.3 + .5 * max(0, l), ponta=1, var=.025, molha=.12)
    perna = 1.35 if alt < 200 else 1.                                   # longe, a luz vem em manchas mais simples
    tam = max(e(2.6), s * .0105); por = int(np.clip(15000 * min(1, alt / 330) / len(F), 2, 26))
    luz_ = lambda x_, y_: np.clip((ym - y_) / s * 2.1 * perna + (x_ - xm) / s * dl * 1.6 + q.normal(.02, .24), -1, 1.12)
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
    frente = [(luz_(x_, y_), x_, y_, g) for x_, y_, g, n in folhas for _ in range(por) if q.random() < .55]
    for l, x_, y_, g in sorted(frente, key=lambda v: v[0] + q.normal(0, .25)):
        folha(x_ + q.normal(0, tam * 2.8), y_ + q.normal(0, tam * 2.2), g, l, tam)
    for n, pts, gros in galhos:                                         # ramos que furam a copa, uns nus
        if n < niveis - 1 and q.random() < .10:
            T.pincelada(curva(pts, 4), max(e(1.8), gros * .6), P["tronco"] if q.random() < .8 else P["f1"], relevo=.4, ponta=2, var=.02)

# árvores do longe para o perto
for k, (fy, fx, a) in enumerate(sorted(arvs)):
    arvore(fx * W, fy * H, a, 100 + k, r.normal(0, .12), 3 if a < 85 else 4)

# ---------- pastor e rebanho junto à água
def ovelha(px, py, s, vira):
    sombra(px, py, s * 1.3, s * .4, .55)
    for o in (-.38, -.24, .22, .36): T.pincelada([(px + o * s, py - s * .32), (px + o * s * 1.03, py - s * .12), (px + o * s, py)], max(e(1.6), s * .075), P["f0"], relevo=.2)
    for k in range(26):
        a, b = r.normal(0, .24), r.normal(0, .14); l = -b * 2 + a * np.sign(sx - px) + r.normal(0, .2)
        c = mistura(P["frente"], P["h2"], .35) if l < -.12 else mistura(P["frente"], P["la"], np.clip(.45 + l, 0, 1)); q = s * .10
        T.pincelada([(px + a * s - q, py - s * (.50 - b) + q * .3), (px + a * s, py - s * (.52 - b)), (px + a * s + q, py - s * (.50 - b) + q * .3)], s * .13, c, relevo=.8, ponta=1, var=.02)
    pasta_ = r.random() < .55; hx, hy = px + vira * s * .55, py - s * (.22 if pasta_ else .66)
    T.pincelada([(px + vira * s * .36, py - s * .55), (hx - vira * s * .06, (hy + py - s * .55) / 2), (hx + vira * s * .06, hy + s * .05)], s * .17, mistura(P["tronco"], P["h3"], .35), relevo=.4, ponta=1)
    T.pincelada([(hx - vira * s * .10, hy - s * .05), (hx - vira * s * .19, hy)], s * .07, P["tronco"], relevo=.3, ponta=1)
def pastor(px, py, s):
    sombra(px, py, s * 1.1, s * .16, .7); dl = np.sign(sx - px)
    corpo_ = [(px - s * .13, py), (px - s * .115, py - s * .45), (px - s * .09, py - s * .76), (px + s * .09, py - s * .76), (px + s * .12, py - s * .42), (px + s * .15, py)]
    T.placa(corpo_, mistura(P["frente"], P["h2"], .45), max(e(3), s * .07), np.pi / 2, .4, .03)
    for o, c in ((-.09, P["h4"]), (-.045, P["h3"]), (.03, P["frente"]), (.075, P["la"]), (.105, P["la"])): T.pincelada([(px + dl * o * s * .8, py - s * .74), (px + dl * o * s * 1.1, py - s * .4), (px + dl * o * s * 1.3, py - s * .03)], s * .05, c, relevo=.7, ponta=2)
    T.pincelada([(px - s * .10, py - s * .70), (px + s * .02, py - s * .52), (px + s * .12, py - s * .22)], s * .06, P["anemona"], relevo=.6, ponta=1)      # manto atravessado
    T.pincelada([(px + s * .06, py - s * .68), (px + s * .17, py - s * .56), (px + s * .23, py - s * .60)], s * .06, P["h3"], relevo=.5, ponta=1)
    for k in range(8): T.pincelada([(px - s * .05, py - s * r.uniform(.80, .92)), (px, py - s * r.uniform(.82, .94)), (px + s * .05, py - s * r.uniform(.80, .92))], s * .05, P["la"] if k > 4 else mistura(P["frente"], P["pedra"], .5), relevo=.6, ponta=1)
    T.pincelada([(px + dl * s * .035, py - s * .84), (px + dl * s * .045, py - s * .80)], s * .05, mistura(P["anemona"], P["tronco"], .5), relevo=.3, ponta=1)
    T.pincelada(curva([(px + s * .27, py + s * .02), (px + s * .235, py - s * .5), (px + s * .215, py - s * .98), (px + s * .27, py - s * 1.05), (px + s * .31, py - s * .99)], 8), max(e(2), s * .032), P["tronco"], relevo=.4)
reb = [(.497, .817, -1), (.514, .826, 1), (.530, .812, 1), (.546, .829, 1), (.521, .842, -1), (.500, .845, 1), (.558, .845, 1), (.480, .832, 1), (.538, .855, 1), (.565, .822, 1), (.512, .801, 1)]
pastor(.4655 * W, .830 * H, e(76))
for fx, fy, d in sorted(reb, key=lambda z: z[1]): ovelha(fx * W, fy * H, e(27 + 90 * (fy - .80)), d)

SE, SD = 67, 64                                         # sementes das duas árvores grandes
arvore(.125 * W, .972 * H, 610, SE, .06)
arvore(.950 * W, .975 * H, 560, SD, .12)

# ---------- primeiro plano: capim em touceiras, espigas, pedras e flores do campo
tufo = nuvem(H, W, 130 * E, 3, 77)
for fx, dz, a in ((.255, .022, 25), (.285, .034, 15), (.80, .020, 22), (.775, .034, 13), (.70, .030, 11)): rocha(fx * W, (base[int(fx * W)] + dz) * H, e(a))
for z in np.sort(r.random(5200) ** .8):
    fx = r.random(); b = base[int(fx * W)]; y0 = b + z * (1.03 - b); t0 = tufo[int(min(y0, .999) * H), int(fx * W)]
    if t0 < r.random() * .85: continue
    a = e(r.uniform(11, 32)) * (.6 + t0 * .9) * (.7 + 2.2 * (y0 - b) / .1 * .35); vento = r.normal(.22, .28)
    lt = r.random(); c = P["f0"] if lt < .42 else mistura(P["h4"], P["f2"], r.random()) if lt < .86 else mistura(P["f2"], P["brasa"], r.random() * .6)
    q = curva([(fx * W, y0 * H), (fx * W + a * vento * .3, y0 * H - a * .6), (fx * W + a * vento, y0 * H - a)], 6)
    T.pincelada(q, e(r.uniform(1.8, 4)), c, relevo=.4, ponta=2, var=.02)
    if lt > .965:                                       # espiga
        for i in range(5): T.pincelada([q[-1] + (e(1), e(3.2) * i), q[-1] + (e(3) * (-1) ** i, e(3.2) * i - e(3))], e(2.8), mistura(P["f3"], P["brasa"], .6), relevo=.7, ponta=1)
for gx_, n_ in ((.245, 16), (.315, 26), (.36, 13), (.68, 14), (.745, 30), (.815, 20), (.875, 10)):
    for k in range(n_):
        fx = gx_ + r.normal(0, .017); i = int(np.clip(fx, 0, .999) * W); y0 = (base[i] + abs(r.normal(.018, .02))) * H; s = e(r.uniform(3.2, 6.4))
        if y0 > H * .985: continue
        T.pincelada(curva([(fx * W + r.normal(0, 3), y0 + s * 4), (fx * W + s * .2, y0 + s * 2), (fx * W, y0)], 5), e(1.8), mistura(P["f1"], P["f2"], r.random()), relevo=.3, ponta=2)
        verm = r.random() < .17; c = P["anemona"] if verm else P["flor"] * r.uniform(.88, 1)
        for t0 in np.linspace(0, 2 * np.pi, 6)[:5] + r.uniform(0, 1): T.pincelada([(fx * W, y0), (fx * W + s * .5 * np.cos(t0), y0 + s * .32 * np.sin(t0)), (fx * W + s * np.cos(t0), y0 + s * .62 * np.sin(t0))], s * .62, np.clip(c + r.normal(0, .03), 0, 1), carga=1.4, relevo=.9, ponta=1, molha=.05)
        T.pincelada([(fx * W - s * .2, y0), (fx * W + s * .2, y0)], s * .4, P["tronco"] if verm else P["vao"] if N else cor("#e3b257"), relevo=.5, ponta=1)
if not N:
    for fx, fy, s, g in ((.555, .285, 17, .1), (.584, .262, 12, -.15), (.528, .252, 10, .2), (.606, .296, 9, 0), (.571, .240, 7, .1)):
        for v_ in (-1, 1): T.pincelada(curva([(fx * W, fy * H), (fx * W + v_ * e(s) * .5, fy * H - e(s) * (.5 + v_ * g)), (fx * W + v_ * e(s) * 1.35, fy * H - e(s) * (.18 + v_ * g * 1.5))], 8), e(2 + s * .13), P["vao"], carga=1.3, relevo=.3, ponta=2)
m = int(e(24)); T.luz(1. if not N else .9).crop((m, m, W - m, H - m)).save(saida)      # corta a borda crua da tela
