"""Gente e bichos para a maquete, em metros, virados para +z. SÓ para ver de longe (até uns 8% da largura do quadro).

De perto viram boneco 3D. Sempre pinte por cima com pincel fino e recorte (Cena.pinta_espaco, mapa obj)."""
import numpy as np
from oleo import *
from oleo import _lic
from maquete import *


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


def pessoa(alt=1.7, roupa=1, manto=2, pele=3, passo=0., bracos=((-.24, .98, .1), (.24, .98, .1)), cajado=None, mat_caj=4,
           inclina=0., trouxa=None, cabeca=(0, 0), largo=1.):
    s = alt / 1.7; L = []; i = inclina
    q = lambda x, y, z: (x * s * largo if abs(x) < .2 else x * s, y * s, (z + i * max(0, y - .6)) * s)
    p = passo * .22
    L += [(q(-.09, .10, p), .15 * s, q(0, .95, 0), .17 * s, roupa), (q(.09, .10, -p), .15 * s, q(0, .95, 0), .17 * s, roupa)]
    L += [(q(0, .15, 0), .2 * s, q(0, .95, 0), .165 * s, roupa), (q(0, .95, 0), .165 * s, q(0, 1.28, 0), .165 * s, roupa)]
    L += [(q(-.1, .97, 0), .10 * s, q(.1, .97, 0), .10 * s, mat_caj)]
    L += [(q(-.14, 1.33, 0), .085 * s, q(.14, 1.33, 0), .085 * s, manto)]
    cx, cz = cabeca
    L += [(q(cx, 1.55, .03 + cz), .1 * s, q(cx, 1.50, .05 + cz), .085 * s, pele)]
    L += [(q(cx, 1.585, -.015 + cz), .115 * s, q(0, 1.36, -.07), .12 * s, manto), (q(cx, 1.42, .06 + cz), .05 * s, q(cx, 1.36, .07 + cz), .03 * s, manto)]
    for sx, m in zip((-1, 1), bracos):
        o = np.array(q(sx * .18, 1.32, 0)); m = np.array(q(*m)); c = (o + m) / 2 + np.array([sx * .07, -.06, -.05]) * s
        L += [(o, .088 * s, (o + c) / 2, .08 * s, manto), (o, .078 * s, c, .072 * s, roupa), (c, .068 * s, m, .078 * s, roupa), (m, .045 * s, m + (m - c) / (np.linalg.norm(m - c) + 1e-9) * .10 * s, .036 * s, pele)]
    L += [(q(-.09, .03, p + .06), .05 * s, q(-.09, .03, p + .14), .04 * s, pele), (q(.09, .03, -p + .06), .05 * s, q(.09, .03, -p + .14), .04 * s, pele)]
    v = abs(passo) * .10                                                       # manto: quatro panos de barra desigual
    for x, y, m in ((-.16, .56, .02), (-.06, .50, .05), (.05, .52, .06), (.16, .58, .02)):
        L += [(q(x * .45, 1.34, -.08), .10 * s, q(x * .95, .95, -.14 - v * .5), .075 * s, manto), (q(x * .95, .95, -.14 - v * .5), .075 * s, q(x * 1.25, y, -.17 - m - v), .055 * s, manto)]
    if cajado is not None:
        a, b = cajado; L += [(np.array(q(*a)), .016 * s, np.array(q(*b)), .02 * s, mat_caj)]
    if trouxa is not None:
        L += [(q(-.13, 1.75, -.02), .13 * s, q(.13, 1.77, -.02), .15 * s, trouxa)]
    return L


def camelo(m=5, carga=None, deitado=False, passo=.5):
    y = 0 if not deitado else -1.02
    L = [((0, 1.55 + y, -.7), .36, (0, 1.55 + y, .55), .40, m), ((0, 1.85 + y, -.1), .36, (0, 2.1 + y, -.12), .17, m),
         ((0, 1.6 + y, .8), .24, (0, 1.45 + y, 1.25), .17, m), ((0, 1.45 + y, 1.25), .16, (0, 2.05 + y, 1.6), .11, m),
         ((0, 2.12 + y, 1.62), .125, (0, 2.0 + y, 1.98), .075, m), ((0, 1.6 + y, -1.0), .05, (0, 1.05 + y, -1.12), .03, m),
         ((-.06, 2.2 + y, 1.55), .03, (-.08, 2.28 + y, 1.52), .02, m), ((.06, 2.2 + y, 1.55), .03, (.08, 2.28 + y, 1.52), .02, m)]
    if deitado:
        for sx in (-.24, .24):
            L += [((sx, .35, .5), .15, (sx, .12, .95), .09, m), ((sx, .1, .95), .08, (sx, .09, .4), .06, m), ((sx, .4, -.65), .2, (sx, .14, -.2), .1, m), ((sx, .1, -.25), .08, (sx, .09, -.8), .06, m)]
    else:
        for sx, z, d in ((-.2, .55, passo), (.2, .55, -passo), (-.2, -.7, -passo), (.2, -.7, passo)):
            L += [((sx, 1.4, z), .17, (sx, .8, z + d * .25), .08, m), ((sx, .8, z + d * .25), .075, (sx, .08, z + d * .5 - .05), .055, m), ((sx, .06, z + d * .5 - .03), .08, (sx, .05, z + d * .5 + .08), .07, m)]
    if carga is not None:
        L += [((-.42, 1.6 + y, -.1), .25, (-.45, 1.45 + y, .2), .24, carga), ((.42, 1.6 + y, -.1), .25, (.45, 1.45 + y, .2), .24, carga), ((-.3, 1.95 + y, 0), .14, (.3, 1.95 + y, 0), .14, carga)]
    return L


def ovelha(m=6, e=7, pasta=False):
    L = [((0, .52, -.28), .2, (0, .54, .25), .21, m)]
    L += [((0, .58, .4), .1, (0, .2 if pasta else .68, .62), .065, e)]
    for sx in (-.1, .1):
        for z in (-.27, .26): L += [((sx, .35, z), .045, (sx, .03, z), .03, e)]
    return L


def burro(m=5, carga=None, passo=.4):
    L = [((0, .92, -.42), .23, (0, .93, .38), .23, m), ((0, 1.0, .5), .15, (0, 1.3, .8), .10, m), ((0, 1.32, .82), .1, (0, 1.12, 1.12), .06, m),
         ((-.05, 1.4, .78), .035, (-.09, 1.62, .74), .02, m), ((.05, 1.4, .78), .035, (.09, 1.62, .74), .02, m), ((0, 1.0, -.62), .03, (0, .55, -.7), .025, m)]
    for sx, z, d in ((-.12, .36, passo), (.12, .36, -passo), (-.12, -.42, -passo), (.12, -.42, passo)):
        L += [((sx, .8, z), .1, (sx, .42, z + d * .15), .05, m), ((sx, .42, z + d * .15), .045, (sx, .04, z + d * .32), .04, m)]
    if carga is not None: L += [((-.3, .95, 0), .2, (-.32, .85, 0), .19, carga), ((.3, .95, 0), .2, (.32, .85, 0), .19, carga), ((-.2, 1.2, 0), .1, (.2, 1.2, 0), .1, carga)]
    return L


def guarda(f, arquivo, chave):
    """Guarda o resultado da maquete enquanto o código dela (chave) não muda; acelera os estudos."""
    import hashlib, os, pathlib, tempfile
    c = hashlib.md5((chave + pathlib.Path(__file__).read_text()).encode()).hexdigest()[:12]
    p = os.path.join(tempfile.gettempdir(), f"maquete-{arquivo}-{c}.npz")
    if not os.path.exists(p):
        np.savez(p, **f())
    return dict(np.load(p))


def fios(h, w, dire, grao, comp, semente=0):
    """Textura de fios ao longo de `dire`; 0 a 1, com contraste já corrigido."""
    n = nuvem(h, w, grao, 2, semente).astype("f4")
    L = np.broadcast_to(np.asarray(comp / 1.5, "f4"), (h, w)).copy()
    o = _lic(n, np.asarray(dire, "f4"), L)
    a, b = np.percentile(o, (2, 98))
    return np.clip((o - a) / (b - a), 0, 1)

"""Maquete 3D: traça raios contra cápsulas (bichos, gente, mastro), triângulos (casco, vela, tenda)
e um terreno em grade. Serve só de guia de luz, sombra e perspectiva para o pincel.

Eixos: x para a direita, y para cima, z para longe. A câmera olha para +z, com deslocamento de lente."""
import numpy as np
from numba import njit, prange


def deita(a, m, r):
    """Média só na horizontal e só dentro da máscara m."""
    s = lambda x: np.cumsum(np.pad(x, ((0, 0), (r + 1, r))), 1)
    f = lambda x: s(x)[:, 2 * r + 1:] - s(x)[:, :-2 * r - 1]
    n = f(m * 1.) + 1e-6
    return np.dstack([f(a[..., c] * m) / n for c in range(3)])
