"""Igarapé na Amazônia, primeira luz: mata alta com o sol atrás, dois pescadores no brilho do rio.

Uso: python3 igarape.py saida.png [largura]           quadro
     python3 igarape.py guia.png [largura] guia      só a maquete iluminada, para julgar antes de pintar"""
import _caminho, sys
import numpy as np, time
from cena import *
from natureza import Natureza
so_guia = "guia" in sys.argv; sys.argv = [a for a in sys.argv if a != "guia"]; saida, larg = argumentos(1400)
c = Cena(larg, .5625, dict(luz="#fff0c8", sombra="#1d3b45", escuro="#0d1c22", noite="#14283a", verde="#2f5a3c", folha="#5d8238", ouro="#e9c456", mel="#d8922f", ceu="#a9c4c9", rosa="#e9b7a0", lilas="#8f8bb0", bruma="#7f9ca6", terra="#4d3427", casca="#8f8371"), fundo="terra", semente=7)
t0 = time.time(); N = Natureza(c, olho=3.3, f=.88, horizonte=.335, centro=.57, sol=(.10, .185, .98), semente=4); r = N.r
G = [N.tom("escuro", "sombra", "verde", "folha", "ouro", "luz"), N.tom("escuro", "#1b3a34", "#3a6a34", "#86a23a", "#dcd35c", "luz"), N.tom("noite", "#1f4450", "#36706a", "#7fa884", "#e3dfa0", "luz"), N.tom("escuro", "#33402a", "#6b7034", "#b3993c", "#f0c860", "luz"), N.tom("escuro", "#4a2f2c", "#8a4a32", "#c97b3d", "#f3c176", "luz")]
AMARELO = N.tom("#4a3a22", "#8a6020", "#d09a1e", "#f3c02a", "#ffe07a", "luz"); ROXO = N.tom("#2a2348", "#53397a", "#8558a3", "#bd8cc4", "#f0cfd8", "luz"); ROSA = N.tom("#3f2440", "#83375f", "#c75a83", "#ea96a4", "#ffdcc8", "luz"); FOGO = N.tom("#40201f", "#8c2c22", "#cf4a26", "#ee8238", "#ffd08a", "luz")
CASCA = N.tom("escuro", "#2c2a2c", "#5c5148", "casca", "#e6cfa2"); CLARA = N.tom("#1c2a30", "#4a4c4c", "#857c6e", "#c2b393", "luz")
rio = lambda z: -1.5 + 9.0 * np.sin((z - 6) / 44.) * np.exp(-z / 400) + .0009 * np.maximum(0, z - 70) ** 2; meia = lambda z: 7.5 + 1.6 * np.sin(z / 13. + 1) + .015 * z + 5.5 * np.exp(-z / 22.)
def cor_(): u = r.random(); return AMARELO if u < .045 else ROXO if u < .080 else ROSA if u < .115 else FOGO if u < .14 else G[r.choice(5, p=(.42, .26, .10, .15, .07))]
# mata alta, de perto para longe: copas em vários andares, sem vão embaixo
for z in np.concatenate([np.arange(22, 70, 4.), np.arange(70, 250, 8.)]):
    for lado in (-1, 1):
        for k in range(6):
            d = 2.5 + k * 6.2 + r.uniform(-2, 2.5); zz = z + r.uniform(-2.5, 2.5); x = rio(zz) + lado * (meia(zz) + d)
            if abs(x) > .80 * zz + 14 or (k > 3 and z < 30): continue
            h = r.uniform(9, 17) + 2.4 * k + (r.random() < .12) * r.uniform(6, 12); m = cor_(); N.arvore(x, zz, h, h * r.uniform(.24, .34), m, CLARA if r.random() < .35 else CASCA, .4 + .06 * d, copa=r.uniform(.30, .52), achata=r.uniform(.62, .85), gomos=int(r.integers(9, 17)))
            for _ in range(2): R = r.uniform(1., 2.6); N.massa(x + r.normal(0, 3), r.uniform(1.5, .42 * h), zz + r.normal(0, 2), R, cor_() if r.random() < .3 else G[r.choice(5, p=(.5, .2, .1, .15, .05))], .9, .8, claro=-.03)
for x, z, h, R, m in ((-10.5, 40, 15, 4.6, AMARELO), (-13, 58, 23, 5.2, ROSA), (9.5, 52, 13, 4.2, ROSA), (12., 74, 22, 6., AMARELO), (-9.5, 82, 17, 5., ROXO)): N.arvore(rio(z) + x, z, h, R, m, CASCA, .4, copa=.42, achata=.7, gomos=15, claro=.05)
# beira: arbustos que caem na água
for z in np.concatenate([np.arange(9, 60, 1.15), np.arange(60, 230, 3.)]):
    for lado in (-1, 1):
        for k in range(3): R = r.uniform(.4, 1.3) * (1 + .4 * k); x = rio(z) + lado * (meia(z) + .1 + 1.7 * k + r.uniform(-.7, .9)); N.massa(x, R * .45 + 1.1 * k * r.random() + .1, z + r.uniform(-.7, .7), R, cor_() if r.random() < .4 else G[r.choice(4, p=(.5, .2, .1, .2))], r.uniform(.6, 1.), .9)
for z, lado, h, L in ((25, 1, 9, 2.9), (29, 1, 12.5, 3.2), (36, -1, 11, 3.1), (39, -1, 15, 3.4), (56, 1, 17, 3.6), (61, 1, 14, 3.4), (74, -1, 18, 3.8), (96, 1, 21, 4.2)): N.palmeira(rio(z) + lado * (meia(z) + .8 + r.random() * 2), z, h, L, G[1], CLARA, .3)
for x, z, h, L in ((8.6, 44, 15.5, 3.6), (10.2, 49, 19, 3.9), (9.3, 63, 16, 3.8), (-8.2, 47, 19.5, 3.7), (-9.6, 70, 25, 4.4)): N.palmeira(rio(z) + x, z, h, L, G[1], CASCA, .3, folhas=17, torto=.03, claro=-.04)
# quem olha está na sombra: tronco à esquerda, ramos por cima, folhagem escura embaixo
N.galho([(-6.9, -.5, 8.6), (-6.5, 1.2, 8.9), (-6.3, 4, 9.1), (-6.6, 8, 9.2)], .62, .40, CASCA)
for e in (-1.3, -.6, .6, 1.5): N.galho([(-6.9 + e, -.6, 8.3 - .3 * abs(e)), (-6.65 + e * .45, .7, 8.7), (-6.4 + e * .12, 2.3, 8.95)], .26, .13, CASCA, False)
for k in range(6):
    x0 = r.uniform(-5.6, -2.4); y1 = r.uniform(2.2, 4.8); t = np.linspace(0, 1, 9)[:, None]; w = np.array([[x0, 8.5, 9.5]]) * (1 - t) + np.array([[x0 + r.normal(0, .5), y1, 9.3]]) * t + np.array([[r.normal(0, .35), 0, 0]]) * np.sin(3 * t); N.galho(w, .016, .008, CASCA, False)
    N.tufos(w[2:] + r.normal(0, .06, (7, 3)), .07, np.tile([0, .5, -.8], (7, 1)), G[0], .45, claro=-.1)
for x, y, z, R in ((-5.4, 6.3, 9.5, 1.2), (-3.6, 6.8, 10, 1.0), (-7.4, 5.6, 9.6, 1.5), (-2.2, 7.2, 10.4, .8), (3.9, 7.0, 11, 1.2), (4.8, 6.0, 11, 1.0), (5.2, 4.9, 11, .8)):
    for _ in range(5): N.massa(x + r.normal(0, R * .6), y + r.normal(0, R * .4), z + r.normal(0, .5), R * r.uniform(.35, .7), G[0], .6, .7, folha=.075, claro=-.10)
for k in range(46): lado = 1 if k % 3 == 0 else -1; z = r.uniform(5.0, 8.5); x = (.50 if lado > 0 else -.50) * z + lado * r.uniform(-.05, .30) * z; N.massa(x, r.uniform(-.2, .55), z, r.uniform(.25, .7), G[r.choice(2)], .8, .7, folha=.045, claro=-.09)

# canoa com dois pescadores, no brilho do rio
PANO, VERM, PELE, MADEIRA, PALHA = N.tom("#23303c", "#5d6a78", "#a9aeb0", "#efe4cc", "luz"), N.tom("#2d1518", "#6e221d", "#b03a24", "#e07a45", "#ffd9a0"), N.tom("#1a1214", "#3d2620", "#6e4632", "#b5794f", "#f2c48f"), N.tom("#0e0c12", "#1d1719", "#33272a", "#6b5140", "#f0cf98"), N.tom("#2e2418", "#6b5230", "#b08d4e", "#e8cd8a", "luz")
pk = N.n; KX, KZ = CANOA = (rio(25.) + 2.2, 25.); g_ = .30; el = lambda u, y, v=0.: (KX + u * np.cos(g_) - v * np.sin(g_), y, KZ + u * np.sin(g_) + v * np.cos(g_))
u = np.linspace(-1, 1, 11)
for k, (v, b, rr) in enumerate(((0, .02, .20), (-.18, .14, .13), (.18, .14, .13), (-.24, .27, .06), (.24, .27, .06))): [N.galho([el(2.75 * a0, b + (.12 - b) * a0 ** 6 + .30 * abs(a0) ** 3, v * (1 - a0 * a0)), el(2.75 * a1, b + (.12 - b) * a1 ** 6 + .30 * abs(a1) ** 3, v * (1 - a1 * a1))], rr * (1 - .80 * abs(a0) ** 3), rr * (1 - .80 * abs(a1) ** 3), MADEIRA) for a0, a1 in zip(u[:-1], u[1:])]
def pessoa(u0, y0, roupa, calca, pose, a=1.62):
    q = lambda du, y, dv=0.: el(u0 + du * a, y0 + y * a, dv * a)
    if pose == "rema": N.galho([q(0, .02), q(.02, .30)], .13 * a, .115 * a, roupa); N.galho([q(0, .02), q(.24, .10), q(.30, -.06)], .055 * a, .04 * a, calca); M = [(q(-.02, .27), q(.14, .16), q(.24, .20)), (q(-.02, .27), q(.10, .30), q(.20, .36))]; cab = (.04, .42); N.galho([q(.24, .52), q(.20, .1), q(.12, -.22)], .022, .02, MADEIRA); N.galho([q(.14, -.14), q(.10, -.30)], .06, .05, MADEIRA)
    else: N.galho([q(-.05, 0), q(-.03, .25), q(0, .46)], .05 * a, .07 * a, calca); N.galho([q(.10, 0), q(.09, .24), q(.02, .46)], .05 * a, .07 * a, calca); N.galho([q(.01, .46), q(.05, .64), q(.09, .78)], .092 * a, .10 * a, roupa); M = [(q(.10, .77), q(.22, .66), q(.35, .62)), (q(.07, .76), q(.18, .60), q(.32, .52))]; cab = (.145, .90)
    for m in M: N.galho(m[:2], .042 * a, .036 * a, roupa); N.galho(m[1:], .030 * a, .024 * a, PELE)
    N.galho([q(cab[0] - .02, cab[1] - .10), q(*cab)], .035 * a, .035 * a, PELE); N.galho([q(cab[0], cab[1] - .01), q(cab[0] + .005, cab[1] + .03)], .060 * a, .058 * a, PELE); N.galho([q(cab[0] - .13, cab[1] + .035), q(cab[0] + .13, cab[1] + .045)], .018 * a, .018 * a, PALHA); N.galho([q(cab[0], cab[1] + .04), q(cab[0], cab[1] + .10)], .062 * a, .045 * a, PALHA)
pessoa(-1.45, .34, VERM, PANO, "rema"); pessoa(1.05, .18, PANO, MADEIRA, "puxa")
N.pecas = np.arange(pk + 1, N.n + 1) + 10
print("plantado", sum(map(len, N.T)), round(time.time() - t0, 1), flush=True)

X, Y = c.X, c.Y; sx, sy = N.na_tela(*(N.l * 1000 + [0, N.olho, 0])); d = np.hypot(X - sx, (Y - sy) * 1.1); n = c.ruido(.4, 4, 1, (2.5, 1)); f = c.fios(-.1 + .8 * (n - .5), .03, .25, 2)
ceu = c.rampa(np.clip(1.10 - d / .44 + .34 * (f - .5) + .20 * (n - .5), 0, 1), ("#3f6f9c", "#7ba3bd", "#b9bfc0", "#e6b795", "#f3bf7c", "#fbdc9a", "#fff3d2"))
ref, Z, O, m = N.olha(ceu, lambda x, z: np.abs(x - rio(z)) < meia(z) + .25 * np.sin(z * 2.1), chao=("escuro", "terra", "mel"), fundo_agua="#1b2a26", nevoa=("bruma", "lilas", "rosa", "#f8dfae", "luz"), densidade=.0075, raios=.55, alcance=150)
print("guia", round(time.time() - t0, 1), flush=True)
if so_guia: Image.fromarray((ref * 255).astype("u1")).save(saida)
m_ = np.isin(O, N.pecas); ref = np.where(m_[..., None], np.clip((ref - .16) * 1.05, 0, 1), ref)          # a canoa sai da névoa
# ---------- tons: sombra funda à esquerda e embaixo, calor só na luz ----------
L = ref @ np.array([.3, .5, .2]); ref = ref * (.60 + .46 * liso(.08, .50, L) - .06 * liso(.6, .95, L))[..., None]; ref *= (1 - .30 * liso(.42, .0, X) - .22 * liso(.42, .5625, Y) - .16 * liso(.80, 1., X))[..., None]
ag = m["agua"]; ref = np.where(ag[..., None], ref * (1 + (np.array([1.13, 1.0, .76]) - 1) * liso(.30, .60, L)[..., None]) * (1 + .10 * liso(.35, .6, L))[..., None], ref); vazio = Z > 5e3; mat = O - 10; from_ = N.na_tela
o_ = np.concatenate([N._T[:, 9], N._G[:, 8]]); figura = np.isin(O, N.pecas); fig = figura.astype("f4")
# direções: céu gira em volta do sol, água deitada, folhagem segue os volumes
g = c.desfoca(ref, .0012); viz = direcao_da_imagem(g, .0045 * c.w); solta = 1.6 * (c.ruido(.012, 3, 5) - .5); ang = np.where(vazio, np.arctan2(Y - sy, X - sx) + np.pi / 2 + 1.7 * (n - .5) + .5 * (c.ruido(.10, 3, 8) - .5), viz * .0 + .9 + 2.6 * (c.ruido(.016, 3, 5) - .5)); ang = np.where(ag, .10 * (c.ruido(.06, 3, 6, (4, 1)) - .5), ang)
tam = np.clip((16 / np.minimum(Z, 400)) ** .40, .34, 1.); tam = np.where(vazio, np.clip(d / .20, .35, 1), np.where(ag, np.clip(.30 + 1.1 * (Y - .335) / .23, .30, .85), tam * .85)); kx, ky = N.na_tela(CANOA[0], .8, CANOA[1])
foco = np.clip(1.2 * np.exp(-((X - kx) ** 2 + ((Y - ky) * 1.3) ** 2) / .16 ** 2) + .8 * np.exp(-((X - sx) ** 2 + (Y - .30) ** 2) / .14 ** 2) + .30 * (Z > 22) * ~vazio, 0, 1)
print("sol", sx, sy, "canoa", kx, ky)
if so_guia: sys.exit()
areas = np.where(figura, O, np.where(vazio, 0, np.where(ag, 1, 2 + np.clip(np.log2(np.maximum(Z, 1)) * 1.6, 0, 30).astype(int))))
c.pinta_espaco(ref, ang, tam, foco, fig, areas, (~vazio & ~ag & ~figura).astype('f4'), (sx, sy, .017), 1500)
# açaizeiros contra o clarão: soltos, falhados, meio comidos pela luz
def acai(x0, y0, x, y, a, k, k2):
    c.toque([(x0, y0), ((x0 + x) / 2 + a * .10, (y0 + y) / 2), (x, y)], a * .075, k, k2, forma=3, seca=.05, molha=.3, n=16, carga=2.2)
    for e in np.linspace(-3.55, .42, 12) + r.normal(0, .13, 12):
        l = a * r.uniform(.75, 1.15); f_ = lambda z: np.array([x + np.cos(e) * l * z, y + np.sin(e) * l * .95 * z + .52 * l * z ** 2.3]); lz = np.clip(.45 + .5 * np.cos(e - np.arctan2(sy - y, sx - x)), 0, 1); q = lerp(c.c(k), c.c(k2), np.array(lz))
        c.toque([f_(z) for z in np.linspace(0, 1, 6)], a * .028, q, forma=2, seca=.2, molha=.25)
        for z in np.linspace(.10, .97, 24) + r.normal(0, .012, 24):
            if r.random() < .14: continue
            b = f_(z); t_ = f_(z + .03) - b; t_ /= np.hypot(*t_); m = l * .34 * np.sin(np.pi * (.14 + .78 * (1 - min(z, 1)))) * r.uniform(.7, 1.2)
            for w_ in (-1, 1): c.toque([b, b + m * (t_ * .55 + w_ * .40 * np.array([-t_[1], t_[0]]) + [0, .26])], a * r.uniform(.022, .036), q * r.uniform(.85, 1.12), forma=2, seca=.6, molha=.3, opac=.9)
cor_em = lambda x, y: ref[int((y * c.S + c.M) * c.h / c.H), int((x * c.S + c.M) * c.w / c.W)]
for z in ((.550, .235, .578, .072, .052, "#3b5a42", "#a9ad58"), (.792, .240, .768, .096, .052, "#3f5a44", "#b9b25e"), (.757, .262, .736, .162, .034, "#75824f", "#dcc77c")):
    acai(*z)
    for _ in range(60): x, y = z[0] + r.normal(0, .010), z[1] - .004 + abs(r.normal(0, .014)); e = r.uniform(0, 3.1); l = r.uniform(.003, .007); q = np.array([np.cos(e), np.sin(e)]) * l; c.toque([(x - q[0], y - q[1]), (x + q[0], y + q[1])], l * .8, cor_em(x + r.normal(0, .006), y + .012 + r.normal(0, .004)), forma=1, seca=.6, molha=.35)
# araras: poucas, pequenas, contra a mata escura, no caminho da luz
def arara(x, y, a, s, k, asa, g, bate):
    """Ave ao longe em oito toques: corpo e cauda num traço só, asa de trás curta, asa da frente larga. bate: -1 embaixo, 1 no alto."""
    R = lambda u, v: (x + a * s * (u * np.cos(g) - v * np.sin(g)), y - a * (u * np.sin(g) + v * np.cos(g))); esc = lambda q, f: c.c(q) * f + c.c("verde") * (1 - f) * .5
    c.toque([R(.05, .04), R(.10, .30 * bate + .10), R(-.02, .62 * bate + .06)], a * .22, esc(asa, .55), esc(asa, .4), forma=1, molha=.3)
    c.toque([R(.36, .02), R(.05, 0), R(-.40, -.04), R(-1.15, -.10)], a * .19, esc(k, .92), esc(k, .6), forma=2, seca=.2, molha=.18)
    for z, l, q in ((-.26, .74, asa), (-.12, .92, asa), (.02, .98, asa), (-.16, .52, "ouro"), (-.04, .56, "ouro"), (.02, .34, k)): c.toque([R(.08 + z * .5, .02), R(z - .02, l * .50 * bate + .06), R(z - .34 * l, l * bate)], a * .19, esc(q, .95), esc(q, .65), forma=1, seca=.5, molha=.25)
    c.toque([R(.30, .06), R(.10, .06)], a * .07, "luz", forma=1, opac=.6, molha=.3); c.toque([R(.36, .03), R(.44, -.02)], a * .08, "escuro", forma=1, molha=.1)
for z in ((.462, .200, .030, 1, "#c23a24", "#2f5f9e", .14, .80), (.396, .230, .026, 1, "#c23a24", "#2f5f9e", .05, -.55), (.378, .190, .022, 1, "#d79a2a", "#3a82a8", .12, .95), (.494, .262, .018, 1, "#c23a24", "#2f5f9e", .10, .45)): arara(*z)
# fio da rede na mão do pescador
p = [N.na_tela(*el(1.05 + .32 * 1.62 + dx, h)) for dx, h in ((.02, 1.10), (.35, .55), (.75, .0))]
for k in range(9):
    b = N.na_tela(*el(1.75 + .16 * k, 0., -.2 + .1 * k)); c.toque([p[0], (np.array(p[0]) * .45 + b * .55) + [0, .003 + .0006 * k], b], .0007, "#efe2c0", "#6d6a5c", forma=1, seca=.2, molha=.1, opac=.8)
c.fim(saida)
