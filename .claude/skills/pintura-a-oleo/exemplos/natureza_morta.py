"""Jarro de barro, peras e limão sobre a mesa: luz de janela, fundo escuro, verde e terra. Mostra a maquete 3D como guia.

Uso: python3 natureza_morta.py saida.png [largura]"""
import _caminho
import numpy as np
from cena import *
from maquete import Maquete, camera, facetas, na_tela, rumo

saida, larg = argumentos()
c = Cena(larg, .8, dict(luz="#fff0cf", sombra="#2c3a3f", escuro="#14191a", parede="#4d5c52", musgo="#2f4038", barro="#b4633a", telha="#7a3524", brasa="#e09a5c", vidrado="#2f6d70", pera="#b9b043", madura="#dba63c",
         rubor="#b5532f", folha="#54662f", limao="#e8c53a", madeira="#8a5a35", tabua="#5a3826", mel="#c68b50", linho="#d9d2be", dobra="#8d938c"), fundo="telha", semente=3)
X, Y, r = c.X, c.Y, c.r
PAREDE, MESA, JARRO, PERA, LIMAO, PANO, CABO = range(7)

# ---------- maquete, em decímetros: poucos sólidos, no lugar certo ----------
m = Maquete(); CAM = np.array([0., 5.4, -12.5]); CX, CY, F = .5, -.02, 1.35            # olha de cima; lente deslocada para baixo
alto, raio = curva([(0, 1.02), (.25, 1.35), (1.1, 1.78), (2.1, 1.52), (2.9, .86), (3.5, .74), (3.9, .98)], 5).T
a = np.linspace(0, 2 * np.pi, 43); JX, JZ = -1.15, .55
volta = lambda R, H: np.stack([JX + np.outer(R, np.cos(a)), np.repeat(H[:, None], len(a), 1), JZ + np.outer(R, np.sin(a))], 2)
m.malha(volta(raio, alto), JARRO); m.malha(volta(np.linspace(.90, .02, 6), np.linspace(3.86, 2.9, 6)), JARRO + 10)
asa = curva([(-.72, 3.45, 0), (-1.45, 3.55, 0), (-2.05, 2.9, 0), (-1.95, 2.15, 0), (-1.50, 1.75, 0)], 5); m.capsulas([(asa[i], .17, asa[i + 1], .17, JARRO) for i in range(len(asa) - 1)], (JX, 0, JZ), .35)
def pera(x, z, t, inc, giro):
    e = np.array([np.sin(inc), np.cos(inc), 0]); b = np.array([0, .72, 0]); m.capsulas([(b, .74, b + e * .35, .66, PERA), (b + e * .35, .60, b + e * 1.05, .31, PERA), (b + e * 1.32, .045, b + e * 1.75 + [.10, 0, .05], .05, CABO)], (x, 0, z), giro, t, .30)


pera(.95, -.35, 1.05, .12, 0.); pera(2.55, .55, 1., -.18, 1.); pera(1.62, -1.75, .98, 1.38, .5)
m.capsulas([((-.30, .52, 0), .50, (.30, .52, 0), .50, LIMAO), ((-.70, .50, 0), .14, (.72, .54, 0), .12, LIMAO)], (-1.55, 0, -2.15), .5, 1., .35)
u, v = np.meshgrid(np.linspace(0, 1, 49), np.linspace(0, 1, 37)); g = np.random.default_rng(4)          # pano dobrado, caindo da mesa
px = -5.4 + 3.6 * u + .6 * v; pz = -2.0 + 2.6 * v - .5 * u; dob = 4.2 * u + 5.5 * v; al = .06 + .42 * np.abs(np.sin(dob)) ** 1.6 * (.4 + .6 * v) + .10 * np.sin(11 * v - 5 * u) ** 2
m.malha(np.stack([px, al, pz], 2), PANO)

D = camera(c.w, c.h, CX, CY, F); R = m.tracar(CAM, D); t, N, mat = R[..., 0], R[..., 1:4].copy(), R[..., 4].astype(int)
tm = np.where(D[..., 1] < 0, -CAM[1] / np.minimum(D[..., 1], -1e-6), 1e9); fundo = (5.2 - CAM[2]) / D[..., 2]          # mesa em y=0, parede em z=5,2
nada = t > 9e4; mesa = nada & (tm < fundo); parede = nada & ~mesa; t = np.where(mesa, tm, np.where(parede, fundo, t))
mat = np.where(mesa, MESA, np.where(parede, PAREDE, mat)); N[mesa] = (0, 1, 0); N[parede] = (0, 0, -1); N = np.where((N * D).sum(2, keepdims=True) > 0, -N, N)
P = CAM + D * t[..., None]; liso_ = N.copy()
for k, f_ in ((mat % 10 == JARRO, .06), ((mat > JARRO) & (mat < 10), .12)): N[k] = facetas(N[k], P[k], .62, f_, 3)               # planos largos: a tinta parece posta por espátula, não torneada
L = np.array([-6., 7.5, -6.5]); V = L - P; dl = np.linalg.norm(V, axis=2, keepdims=True); V /= dl
sol = m.sombra(P, N, L / np.linalg.norm(L), .16, 6); difusa = np.clip((N * V).sum(2), 0, 1) * sol
ocl = m.sombra(P, N, np.array([.0, 1., -.25]), .9, 7)                                              # quanto do ambiente chega ao ponto
hv = V - D; hv /= np.linalg.norm(hv, axis=2, keepdims=True); esp, esp0 = (np.clip((n_ * hv).sum(2), 0, 1) * sol for n_ in (N, liso_))
tom = np.clip(.08 + .17 * ocl + .66 * difusa ** 1.15, 0, .93)

# ---------- cores por matéria ----------
nv, nf = c.ruido(.12, 4, 1), c.ruido(.03, 4, 2)
ang = -.75 + 1.5 * (c.ruido(.35, 3, 5) - .5); f = c.fios(ang, .012, .10, 6)
halo = np.exp(-(((X - .25) / .42) ** 2 + ((Y - .20) / .33) ** 2)); ref = c.rampa(np.clip(.12 + .62 * halo + .30 * (nv - .5) + .22 * (f - .5) - .22 * liso(.6, 1, X), 0, 1), ("escuro", "musgo", "parede", c.c("parede") * .7 + c.c("linho") * .3))
ref = np.where((mat == PAREDE)[..., None], ref * (.62 + .38 * sol)[..., None], ref)
veio = c.fios(.05 * (nv - .5) + 0 * X, .004, .22, 7); tabua = np.exp(-((((P[..., 2] + 9) % 2.1) - 1.05) / .035) ** 2)
ref = np.where((mat == MESA)[..., None], c.rampa(np.clip(tom * (.72 + .40 * veio) - .20 * tabua, 0, 1), ("escuro", "tabua", "madeira", "mel", c.c("mel") * .5 + c.c("luz") * .5)), ref)
yj = P[..., 1]; vid = liso(1.75, 2.0, yj + .35 * (c.ruido(.05, 3, 8) - .5) + .28 * np.sin(np.arctan2(P[..., 2] - JZ, P[..., 0] - JX) * 5))              # esmalte escorrido no ombro do jarro
barro = c.rampa(np.clip(tom + .10 * (nf - .5), 0, 1), ("escuro", "telha", "barro", "brasa", "luz")); esm = c.rampa(np.clip(tom + .10 * (nf - .5), 0, 1), ("escuro", c.c("vidrado") * .55, "vidrado", c.c("vidrado") * .6 + c.c("luz") * .35, "luz"))
ref = np.where((mat == JARRO)[..., None], lerp(barro, esm, vid) + (.30 * esp ** 60 + .04 * esp ** 8)[..., None] * c.c("luz"), ref); ref = np.where((mat == JARRO + 10)[..., None], c.c("escuro") + .25 * c.c("telha") * difusa[..., None], ref)
rub = liso(.45, .75, c.ruido(.10, 3, 9) - .10); ref = np.where((mat == PERA)[..., None], lerp(c.rampa(tom, ("escuro", "folha", "pera", "pera", c.c("pera") * .45 + c.c("luz") * .55)), c.rampa(tom, ("escuro", "telha", "rubor", "brasa", "brasa")), .60 * rub) + (.12 * esp ** 26)[..., None], ref)
ref = np.where((mat == LIMAO)[..., None], c.rampa(tom, ("escuro", c.c("folha") * .8 + c.c("telha") * .2, "limao", "limao", c.c("limao") * .55 + c.c("luz") * .45)) + (.12 * esp ** 30)[..., None], ref)
ref = np.where((mat == PANO)[..., None], c.rampa(np.clip(tom * 1.35 - .22, 0, 1), ("sombra", "dobra", "dobra", "linho", "luz")), ref); ref = np.where((mat == CABO)[..., None], c.rampa(tom, ("escuro", "tabua", "mel")), ref)
ref += (.10 * np.clip(-N[..., 1], 0, 1) * (mat >= JARRO) * (yj < 1.6))[..., None] * c.c("mel")                                                            # a mesa devolve luz por baixo

# ---------- a mão acompanha a forma ----------
tg = np.cross(N, np.array([0., 1, 0])); tg /= np.linalg.norm(tg, axis=2, keepdims=True) + 1e-6; mer = np.cross(N, tg)                                     # volta e meridiano
ang = np.where(mat == MESA, .02 * X, ang); ang = np.where(mat % 10 == JARRO, rumo(D, tg), ang); ang = np.where((mat == PERA) | (mat == LIMAO), rumo(D, .8 * tg + .75 * mer), ang); ang = np.where(mat == PANO, rumo(D, np.gradient(P, axis=1)) + .3, ang)
obj = c.desfoca((mat >= JARRO).astype("f4"), .010); T = c.pinta(c.quebra(ref, [("folha", .15, .35, .25), ("rubor", .2, .45, .20)]), ang, np.clip(.10 + .85 * obj, 0, 1), areas=mat)

# ---------- acentos: luz em empasto, folha, bordas ----------
q = lambda x, y, z: na_tela((x, y, z), CAM, c.w, c.h, CX, CY, F) * [c.W / c.w, c.H / c.h] / c.S - c.M / c.S
ex = lambda g, w=.80: [q(JX + raio[-1] * np.cos(s), 3.92, JZ + raio[-1] * np.sin(s)) for s in np.linspace(g, g + w, 6)]
for g, k in ((2.7, "luz"), (3.4, "luz"), (4.2, "brasa"), (5.0, "vidrado")): c.toque(ex(g), .006, k, "brasa", forma=1, relevo=1.8)
for g, onde, l, w_ in ((JARRO, X < 9, .034, .011), (PERA, X < .6, .018, .011), (PERA, (X > .7) & (Y < .46), .015, .009), (PERA, (X > .63) & (Y > .5), .018, .012), (LIMAO, X < 9, .018, .010)):
    k = (mat == g) & onde; i, j = np.unravel_index(np.argmax(np.where(k, c.desfoca(esp0, .004), -1)), k.shape); p = np.array([X[i, j], Y[i, j]]); d_ = np.array([-.45, 1.])      # o brilho cai onde a maquete diz que cai
    c.toque([p - d_ * l * .55, p + [-l * .08, 0], p + d_ * l * .5], w_, "luz", [1, 1, .95], forma=1, relevo=1.5, molha=.55, opac=.8); c.toque([p + [l * .75, l * .15], p + [l * .72, l * .75]], w_ * .5, "luz", forma=1, molha=.6, opac=.6)
b = q(1.0, 2.15, -.35)
for g, l in ((-.55, .085), (.30, .060)):                                                                                                                 # duas folhas no cabo da pera
    w = np.array([np.cos(g), np.sin(g)]); n = np.array([-w[1], w[0]])
    for s, k in ((.10, "folha"), (-.10, c.c("folha") * .55), (0, c.c("folha") * .8 + c.c("pera") * .3)): c.toque([b, b + w * l * .5 + n * l * s, b + w * l], l * .26, k, "pera" if s > 0 else None, forma=1, seca=0)
    c.toque([b, b + w * l * .9], .0018, "pera", forma=2)
c.fim(saida)
