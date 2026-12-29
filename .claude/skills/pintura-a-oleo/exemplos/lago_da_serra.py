"""Outono na serra, luz fria da manhã: lago parado, montanhas que se refletem, um barco a remo ao longe. O caminho completo em poucas linhas.

Uso: python3 lago_da_serra.py saida.png [largura]     python3 lago_da_serra.py guia.png [largura] guia"""
import _caminho, sys
import numpy as np
from cena import *
from natureza import Natureza
so_guia = "guia" in sys.argv; sys.argv = [a for a in sys.argv if a != "guia"]; saida, larg = argumentos()
c = Cena(larg, .56, dict(luz="#fff1d8", sombra="#2b3550", escuro="#141a2b", azul="#4d6c94", gelo="#a9bfd0", rosa="#e4bfb4", pedra="#6f7488", terra="#5a3b2a", palha="#c9a566"), fundo="terra", semente=3); X, Y = c.X, c.Y

# 1. plantar: pinheiros escuros emoldurando à esquerda, árvores de outono pegando a luz à direita
N = Natureza(c, olho=3., f=.95, horizonte=.330, centro=.46, sol=(-.24, .26, .93), semente=9); r = N.r
PINHO = N.tom("escuro", "#1e2c3a", "#33503f", "#6d7f4e", "#d9c789", "luz"); FERRUGEM = N.tom("#2a1a22", "#6b2f27", "#b0502a", "#dd8a3a", "#ffcf83", "luz"); OURO = N.tom("#33241f", "#80571f", "#c48b28", "#ecba4a", "#ffe29a", "luz"); VINHO = N.tom("#241523", "#5b2236", "#96393c", "#cf6d4c", "#f6bd8b", "luz"); CAPIM = N.tom("escuro", "#3d3a35", "#7c6a40", "#c09a55", "#efd193", "luz"); CASCA = N.tom("escuro", "#2b2630", "#5f5550", "#a08d7c", "luz"); PANO = N.tom("#2a1720", "#6a2426", "#b23b2a", "#e58055", "luz"); MADEIRA = N.tom("#100f18", "#231d24", "#40343a", "#80654f", "#f0cf98")
lago = lambda x, z: (z > 9 + 1.6 * np.sin(x * .35) + .20 * np.maximum(0, -x - 2) ** 1.5 + .10 * np.maximum(0, x - 5) ** 1.7) & (z < 150 + 14 * np.sin(x / 21.)) & (x < 9.5 + .10 * z + 1.2 * np.sin(z * .4))


def pinheiro(x, z, h, claro=0.):
    N.galho([(x, 0, z), (x + r.normal(0, .01 * h), h, z)], h * .014, h * .002, CASCA)
    for t in np.linspace(.10, .97, int(14 + h * .5)):
        R = h * .20 * (1 - t) ** .85 + .12
        for _ in range(4): a = r.uniform(0, 6.28); q = R * r.uniform(.25, .75); N.massa(x + q * np.cos(a), h * t - q * .30, z + q * np.sin(a), R * r.uniform(.30, .50), PINHO, .45, .55, claro=claro)


for x, z, h in ((-6.3, 14, 13), (-8.4, 17, 17), (-5.4, 20, 10), (-11, 21, 19), (-9.2, 27, 15), (-14, 30, 20)): pinheiro(x, z, h, -.05)
for k in range(130):                                                                       # a margem do outro lado, em bosque misturado
    x, z = r.uniform(-125, 135), r.uniform(156, 200); h = r.uniform(9, 20)
    if r.random() < .45: pinheiro(x, z, h * 1.25)
    else: N.arvore(x, z, h, h * .34, (FERRUGEM, OURO, VINHO, OURO)[r.integers(4)], CASCA, 0, copa=.25, achata=.9)
for x, z, h, m in ((13.5, 27, 12.5, OURO), (17.5, 33, 15, FERRUGEM), (16, 41, 12, VINHO), (23, 45, 17, OURO), (26, 58, 16, FERRUGEM)): N.arvore(x, z, h, h * .32, m, CASCA, .2, copa=.34, achata=.8, gomos=15)
for k in range(420):                                                                       # capim e moitas na beira de cá
    x = r.uniform(-15, 20); z = r.uniform(5, 9) + .20 * max(0, -x - 2) ** 1.5 + .10 * max(0, x - 5) ** 1.7 + (r.uniform(0, 16) if abs(x) > 9 else 0); x = x if k % 3 else r.uniform(10, 20); z = z if k % 3 else (x - 9.8) / .10 * r.uniform(.3, 1) + r.uniform(0, 3); z = max(z, 6); N.massa(x, r.uniform(0, .18), z, r.uniform(.16, .50), CAPIM if r.random() < .8 else FERRUGEM, r.uniform(.6, 1.2), .7, folha=.05 + .0016 * z, claro=-.05)
n0 = N.n                                                                                   # barco e gente entram na maquete: luz, sombra e reflexo certos. Longe, para não virar boneco
BX, BZ = 5.4, 36.; b = lambda u, v, w=0.: (BX + u, v, BZ + w)
for v, h, e in ((0, .10, .20), (-.3, .28, .10), (.3, .28, .10)):
    for a0, a1 in zip(np.linspace(-1, 1, 11)[:-1], np.linspace(-1, 1, 11)[1:]): N.galho([b(2.1 * z, h + .22 * abs(z) ** 3, v * (1 - z * z)) for z in (a0, a1)], e * (1 - .7 * abs(a0) ** 3), e * (1 - .7 * abs(a1) ** 3), MADEIRA)
for x in (-.35, .85): N.galho([b(x, .35), b(x + .03, .75), b(x - .05, 1.05)], .20, .17, PANO if x < 0 else CAPIM); N.galho([b(x - .05, 1.12), b(x - .04, 1.36)], .09, .12, CASCA); N.galho([b(x - .22, 1.40), b(x + .14, 1.41)], .04, .04, CAPIM)
N.galho([b(-.32, 1.), b(-.62, .82), b(-.85, .86)], .07, .05, PANO); N.galho([b(-.80, .90), b(-1.05, .45), b(-1.35, .02)], .035, .05, MADEIRA)
pessoas = np.arange(n0 + 1, N.n + 1) + 10

# 2. céu e montanhas, que a água repete
sx, sy = N.na_tela(*(N.l * 1000 + [0, N.olho, 0])); d = np.hypot((X - sx) * .85, (Y - sy) * 1.15); n = c.ruido(.45, 4, 1, (2.6, 1)); f = c.fios(-.15 + .9 * (n - .5), .03, .30, 2); ceu = c.rampa(np.clip(1.06 - d / .62 + .40 * (f - .5) + .2 * (n - .5), 0, 1), ("azul", c.c("azul") * .5 + c.c("gelo") * .5, "gelo", "rosa", "#f6d3ab", "luz")); ang_ceu = np.arctan2(Y - sy, X - sx) + np.pi / 2 + 1.5 * (n - .5)
for k, (y0, amp, tons) in enumerate(((.215, .150, (c.c("gelo") * .8, "gelo", "rosa", "luz")), (.262, .110, ("azul", c.c("azul") * .6 + c.c("gelo") * .4, "rosa", "#f3d2b0")), (.300, .070, ("sombra", "azul", c.c("azul") * .6 + c.c("rosa") * .4, "rosa")))):
    topo = y0 - amp * (np.abs(2 * c.linha(.34, 5, 20 + k) - 1)) ** .9; m = Y > topo; u = c.ruido(.09, 5, 30 + k, (1, 1.4)); desce = np.exp(-(Y - topo) / (.45 * amp)); gx = np.gradient(c.desfoca(u + 5 * (Y - topo) * desce, .006), 1 / c.s, axis=1); lz = np.clip(.45 - .022 * gx - .4 * (Y - topo) / amp + .5 * (u - .5), 0, 1)
    ceu = np.where(m[..., None], lerp(c.rampa(lz, tons), c.c("rosa") * .5 + c.c("gelo") * .5, .65 * liso(y0 - .05, y0 + .05, Y)), ceu); ang_ceu = np.where(m, 1.0 + 1.8 * (c.ruido(.16, 3, 60 + k) - .5) + .35 * np.tanh(gx), ang_ceu)

# 3. olhar: a maquete iluminada
ref, Z, O, m = N.olha(ceu, lago, chao=("escuro", "terra", "palha"), fundo_agua="#26364a", nevoa=("azul", "gelo", "rosa", "luz"), densidade=.0030, raios=.35, alcance=160, onda=.7)
L = ref @ np.array([.3, .5, .2]); ref = ref * (.70 + .36 * liso(.08, .5, L))[..., None]; ref *= (1 - .30 * liso(.32, 0, X) - .22 * liso(.44, .56, Y))[..., None]
if so_guia: Image.fromarray((np.clip(ref, 0, 1) * 255).astype("u1")).save(saida); sys.exit()

# 4. pintar
vazio, ag = Z > 5e3, m["agua"]; gente_ = np.isin(O, pessoas); ang = np.where(vazio, ang_ceu, np.where(ag, .10 * (c.ruido(.06, 3, 6, (4, 1)) - .5), 1.0 + 2.4 * (c.ruido(.016, 3, 5) - .5))); perto_ = (Z < 14) & ~vazio & ~ag; ang = np.where(perto_, -1.35 + .9 * (c.ruido(.02, 3, 7) - .5), ang)
tam = np.where(vazio, np.clip(d / .22, .38, 1), np.where(ag, np.clip(.30 + 2.2 * (Y - .33), .30, .85), np.clip((16 / np.minimum(Z, 400)) ** .4, .30, 1) * .85)); kx, ky = N.na_tela(BX, .7, BZ); foco = np.clip(1.2 * np.exp(-((X - kx) ** 2 + (Y - ky) ** 2) / .11 ** 2) + .8 * np.exp(-((X - sx) ** 2 + (Y - .28) ** 2) / .16 ** 2) + .35 * ~vazio, 0, 1)
c.pinta_espaco(ref, ang, tam, foco, gente_.astype("f4"), np.where(gente_, O, np.where(vazio, 0, np.where(ag, 1, 2 + np.clip(np.log2(np.maximum(Z, 1)) * 1.6, 0, 30).astype(int)))), (~vazio & ~ag & ~gente_).astype("f4"), None, 900)
c.fim(saida)
