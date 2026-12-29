"""Cachoeira na mata, em pé (9:16), para celular ou cartaz. Com .mp4 ou .webp na saída, vira um ciclo curto em que a água corre.

Uso: python3 cachoeira.py saida.png [largura]      quadro parado
     python3 cachoeira.py saida.mp4 [largura]      ciclo de 5 segundos (sem ffmpeg, use .webp)"""
import _caminho
import numpy as np
from cena import *

saida, larg = argumentos(720); anima = not saida.lower().endswith((".png", ".jpg", ".jpeg"))
c = Cena(larg, 16 / 9, dict(luz="#f7f6d8", sombra="#1c3a3a", escuro="#0c1a19", mata="#1f4a3a", folha="#3f7a45", broto="#8fb04d", ouro="#e4d27a", musgo="#5b7a35", pedra="#4c5450", quente="#8b7f6b", agua="#2d6f73",
         claro="#a9d3cc", espuma="#eef7f0", terra="#5a3f2c", flor="#d8512f"), fundo="terra", semente=6, registra=anima)
X, Y, r = c.X, c.Y, c.r; ys = Y[:, 0]                                                                     # y vai de 0 a 1,778
TOPO, PE = .470, 1.190                                                                                    # onde a água cai e onde bate
meio = .515 + .045 * np.sin(Y * 5.2 + .4); larg_ = np.interp(Y, [.40, .47, .62, .80, .83, 1.0, 1.19], [.055, .075, .085, .105, .135, .160, .185]); w = (X - meio) / larg_
borda = w + .55 * (c.ruido(.05, 4, 31, (1, 3)) - .5)

# ---------- fundo: clareira de luz entre as copas ----------
n, n2 = c.ruido(.40, 4, 1), c.ruido(.09, 4, 2); d = np.hypot((X - .56) * 1.1, (Y - .30) * .8); ang = np.arctan2(Y - .30, X - .56) + .9 * (n - .5)
ref = c.rampa(np.clip(1.10 - d / .42 + .75 * (n - .5) + .35 * (n2 - .5), 0, 1), ("escuro", "sombra", "mata", "folha", "broto", "ouro", "luz"))
raio = np.clip(c.fios(np.full_like(X, 1.95), .05, .8, 3) - .55, 0, 1) * np.exp(-((Y - .50) / .30) ** 2) * liso(.95, .45, X); ref = lerp(ref, c.c("ouro"), raio * .55)           # luz que desce entre os troncos

# ---------- paredão de pedra, em planos ----------
esq = .30 + .10 * c.ruido(.30, 4, 5)[:, :1] - .22 * liso(.62, .40, ys)[:, None] + .0 * X; dir_ = .74 - .10 * c.ruido(.30, 4, 6)[:, -1:] + .22 * liso(.66, .44, ys)[:, None] + .0 * X
rocha = (Y > .455 - .03 * c.linha(.12, 4, 7) + .10 * np.abs(X - .5)) & (Y < PE + .03)
u, v = c.ruido(.11, 4, 8, (1.4, 1)), c.ruido(.045, 4, 9, (1, 2.2)); degrau = np.abs(((Y + .10 * (u - .5)) / .115) % 1 - .5) * 2; lz = np.clip(.18 + .55 * (u - .35) + .40 * (v - .5) + .30 * liso(.55, .95, degrau) * (1 - np.abs(X - .5) * 1.4) - .30 * liso(.25, .0, degrau), 0, 1)
pd = c.rampa(lz, ("escuro", "sombra", "pedra", "quente", c.c("ouro") * .7 + c.c("quente") * .3)); pd = lerp(pd, c.rampa(np.clip(lz * 1.25, 0, 1), ("escuro", "mata", "musgo", "broto")), liso(.45, .62, c.ruido(.10, 4, 10) + .30 * liso(.6, 1, degrau) - .10))
ref = np.where(rocha[..., None], pd, ref); ang = np.where(rocha, 1.35 + 1.2 * (u - .5) - 1.1 * liso(.6, .95, degrau), ang)

# ---------- poço: longe claro e deitado, perto escuro ----------
q = np.clip((Y - PE) / (1.778 - PE), 0, 1); poco = Y > PE - .012 * np.exp(-(w / 1.6) ** 2); on = c.ruido(.12, 4, 11, (3.5, 1)); fn = c.ruido(.030, 3, 12, (4.5, 1)); eixo = np.exp(-((X - .53 - .05 * np.sin(q * 5)) / (.16 + .16 * q)) ** 2)
tp = np.clip(.12 + .55 * eixo * (1 - .55 * q) + .50 * (on - .5) + .35 * (fn - .5) + .35 * np.exp(-q / .05) * eixo, 0, 1); ref = np.where(poco[..., None], c.rampa(tp, ("escuro", "sombra", "agua", "agua", "claro", "espuma")), ref); ang = np.where(poco, .22 * (on - .5) + .10 * np.sign(X - .53), ang)
ref = np.where((poco & (tp < .45))[..., None], lerp(ref, c.c("musgo") * .55, .5 * liso(.45, .7, c.ruido(.2, 3, 13, (1, 2))) * q), ref)                                            # a mata refletida

# ---------- a queda ----------
queda = liso(1.0, .72, np.abs(borda)) * (Y > TOPO - .01) * (Y < PE + .015); lado = -.25 * w * liso(.75, .95, Y); rumo = np.pi / 2 + lado + .10 * (n2 - .5)                          # sempre para baixo, abrindo no pé
f1, f2 = c.fios(rumo, .014, .16, 14), c.fios(rumo, .0045, .08, 15); quebra_ = np.exp(-((Y - .815) / .022) ** 2) + np.exp(-((Y - TOPO) / .02) ** 2)
ta = np.clip(.34 + .55 * (f1 - .42) + .40 * (f2 - .5) + .30 * quebra_ + .22 * liso(.95, 1.17, Y) - .16 * np.abs(w) + .12 * liso(.2, -.6, w), 0, 1); ref = lerp(ref, c.rampa(ta, ("agua", c.c("agua") * .6 + c.c("claro") * .4, "claro", "espuma", "luz")), queda * .96); ang = np.where(queda > .4, rumo, ang)
nevoa = np.exp(-((X - meio) / .24) ** 2) * np.exp(-((Y - PE + .015) / .045) ** 2) * (.45 + .8 * n2); ref = lerp(ref, c.c("claro") * .55 + c.c("espuma") * .45, np.clip(nevoa, 0, 1) * .85)                  # vapor onde a água bate
ref = c.quebra(ref, [("agua", .08, .22, .5), ("terra", .10, .28, .30), ("ouro", .55, .8, .25)]); ref *= (1 - .38 * liso(.30, .62, np.hypot(X - .52, (Y - .80) * .52)))[..., None]
c.pinta(ref, ang, np.clip(c.foco((.52, PE, .20), (.52, TOPO, .12), base=.10) + .55 * (queda > .3), 0, 1))

# espuma e respingo ao pé da queda: toques redondos, quase transparentes
for _ in range(150):
    u_ = r.normal(0, .60); x, y = .535 + .19 * u_, PE + .012 - abs(r.normal(0, .040)) * (1 - .3 * abs(u_)) + .012 * r.random(); l = r.uniform(.008, .030); c.toque([(x - l, y + l * .3), (x, y - l * .3), (x + l, y + l * .3)], l * r.uniform(.7, 1.3), "espuma" if r.random() < .6 else "claro", forma=1, molha=.5, opac=r.uniform(.15, .5), relevo=.9)
for _ in range(60): u_ = r.normal(0, .75); x, y = .535 + .20 * u_, PE + .016 + .030 * r.random() ** 1.5; l = r.uniform(.010, .040); c.toque([(x - l, y), (x, y + .003), (x + l, y)], r.uniform(.003, .008), "espuma", "claro", forma=1, molha=.3, opac=.7, relevo=1.6)

# ---------- pedras do poço: massa escura, topo molhado e claro ----------
for x, y, a in sorted(((.235, 1.235, .070), (.330, 1.262, .040), (.790, 1.228, .080), (.880, 1.285, .075), (.700, 1.262, .036), (.130, 1.330, .100), (.590, 1.330, .034), (.925, 1.500, .120), (.090, 1.590, .150), (.300, 1.480, .050), (.715, 1.640, .070)), key=lambda p: p[1]):
    for k in range(3): c.toque([(x - a * 1.2, y + a * (.30 + .08 * k)), (x, y + a * (.40 + .08 * k)), (x + a * 1.2, y + a * (.30 + .08 * k))], a * .20, "escuro", "sombra", forma=1, molha=.4, opac=.8)
    for k in range(int(14 + a * 170)):
        v_ = (k + r.random()) / (14 + a * 170); yy = y + a * (.42 - 1.0 * v_); hw = a * np.sqrt(max(.02, 1 - (abs(v_ - .25) / .80) ** 2)); u_ = r.uniform(-.85, .85) * hw; l = a * r.uniform(.25, .5); lz = np.clip(-.05 + .85 * v_ ** 1.6 + .20 * (-u_ / a) * np.sign(x - .52) + r.normal(0, .09), 0, 1)
        c.toque([(x + max(-hw, u_ - l), yy + a * .07), (x + u_, yy - a * .03), (x + min(hw, u_ + l), yy + a * .07)], a * r.uniform(.16, .28), c.rampa(np.array(lz), ("escuro", "sombra", "pedra", "quente", c.c("quente") * .7 + c.c("claro") * .3)), "musgo" if r.random() < .15 else None, forma=1, molha=.3, relevo=1.5)
    for k in range(9): u_ = r.uniform(-1., 1.); z = r.uniform(.05, .22); f_ = y + a * (.36 + .16 * np.sqrt(1 - u_ ** 2) + r.normal(0, .02)); c.toque([(x + a * (u_ - z), f_ - a * .02), (x + a * u_, f_), (x + a * (u_ + z), f_ - a * .02)], r.uniform(.002, .0045), "claro", "espuma", forma=1, relevo=1.6, opac=.65)

# ---------- troncos, copas e samambaias: a moldura escura que faz a luz do fundo brilhar ----------
for p, l in (([(.085, 1.10), (.070, .75), (.110, .40), (.060, -.03)], .060), ([(.930, 1.14), (.955, .80), (.905, .45), (.950, -.03)], .070), ([(.225, .60), (.240, .35), (.215, -.03)], .022), ([(.800, .58), (.780, .30), (.815, -.03)], .020)):
    p = np.array(p); s = np.sign(.5 - p[0, 0])
    for k in (-.3, .3, 0): c.toque(p + [k * l, 0], l * .62, c.c("escuro") * (1 + .3 * (k * s > 0)) + (.10 * c.c("terra") if k * s > 0 else 0), "terra" if k * s > 0 else None, seca=0, n=14)
    c.toque(p + [s * l * .42, 0], l * .12, "musgo", "broto", seca=.4, n=14, forma=1)
    for _ in range(9): i = r.uniform(.1, .9); q_ = np.array([np.interp(i, np.linspace(0, 1, len(p)), p[:, 0]), np.interp(i, np.linspace(0, 1, len(p)), p[:, 1])]); c.toque([q_ + [-l * .3, 0], q_ + [l * .1, .012], q_ + [l * .35, .004]], l * .12, "mata", forma=1, opac=.6)
nb = c.ruido(.06, 3, 21); alto = np.clip(1.5 * liso(.34, .02, Y + .30 * (1 - np.abs(X - .53) * 2.0)) - 1.0 * nb, 0, 1); alto *= alto > .15; c.folhagem(alto, 3600, .030, ("escuro", "sombra", "mata", "folha", "broto"), luz=(.2, .9))
lados = np.clip(1.6 * liso(.20, .02, np.minimum(X, 1 - X) + .10 * (nb - .5)) * liso(.25, .45, Y) * liso(1.22, 1.08, Y) - .5 * nb, 0, 1); lados *= lados > .2; c.folhagem(lados, 1800, .028, ("escuro", "sombra", "mata", "folha", "broto", "ouro"), luz=(0, -1), rumo=.9)
for x, y, a in ((.05, 1.31, .17), (.96, 1.36, .17), (.20, 1.13, .10), (.82, 1.12, .10), (.02, 1.80, .30), (.98, 1.82, .28), (.35, .52, .06), (.70, .53, .06)):                                   # samambaias: folhas em arco, da base para fora
    for g in np.linspace(-2.85, -.30, 11 if a > .12 else 7) + r.normal(0, .09, 11 if a > .12 else 7):
        l = a * r.uniform(.65, 1.1); f = lambda s: np.array([x + np.cos(g) * l * s, y + np.sin(g) * l * s * (1 - .35 * s) + .45 * l * s * s]); lz = np.clip(.35 + .35 * np.sign(.5 - x) * np.cos(g) + r.normal(0, .15), .05, 1); k = c.rampa(np.array(lz), ("mata", "folha", "broto", "ouro")); c.toque([f(s) for s in np.linspace(0, 1, 5)], a * .022, k * .7, forma=2, seca=0)
        for s in np.linspace(.15, .96, 9 if a > .12 else 6):
            q_ = f(s); t_ = f(s + .03) - q_; t_ /= np.hypot(*t_); m = a * .20 * np.sin(np.pi * (.15 + .80 * (1 - s)))
            for e in (-1, 1): b = q_ + m * (t_ * .7 + e * np.array([-t_[1], t_[0]])); c.toque([q_, (q_ + b) / 2 + [0, -m * .08], b], a * .030, k * (.75 if e * t_[0] > 0 else 1.), forma=1, seca=.1, molha=.2)
for _ in range(9): x, y = r.normal(.90, .035), r.normal(1.27, .03); c.toque([(x, y), (x + .006, y - .010)], .010, "flor", "ouro", forma=1, relevo=1.8)                                                    # um só ponto quente

if not anima: c.fim(saida); sys.exit()
from anima import Anima
agua = queda > .45; vel = .16 + .14 * liso(TOPO, PE, Y); brilha = np.where(poco & ~agua, .15 + .75 * liso(.30, .60, tp), 0)                                                              # a queda corre; o poço só cintila
def vapor(a, C, A, t):
    """O vapor respira; tudo em voltas inteiras de t, para emendar."""
    if not hasattr(a, "vap"): a.vap = [amplia(np.clip(np.exp(-((X - meio - .05 * k) / .15) ** 2) * np.exp(-((Y - PE + .035) / .055) ** 2), 0, 1), c.W, c.H)[..., None] for k in (-1, 1)]
    for k, m in enumerate(a.vap): C += (c.c("espuma").astype("f4") - C) * m * np.float32(.13 * (1 + np.sin(2 * np.pi * (t * (1 + k) + .4 * k))))


Anima(c, agua, rumo, vel, segundos=5, brilha=brilha).grava(saida, vapor)
