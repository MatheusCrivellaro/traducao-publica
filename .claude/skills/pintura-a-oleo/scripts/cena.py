"""Camada de uso: guia (cores, direções, detalhe) -> pinceladas.

Medidas em larguras de quadro: x de 0 a 1; y de 0 (alto) a c.alt (baixo). Ângulos em radianos, com y para baixo:
0 é deitado, pi/2 é em pé. O estudo pequeno e o quadro final saem com a mesma composição.
"""
import sys, time
import numpy as np
from PIL import Image, ImageDraw
from oleo import Quadro, amplia, amplia_ang, borra, cor, curva, mistura, ruido_grade, _lic

lerp = lambda a, b, t: a + (b - a) * np.clip(np.asarray(t, float), 0, 1)[..., None]           # mistura cores por um mapa
liso = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))   # degrau macio

# largura do pincel, comprimento, limiar, relevo, molha, variação, detalhe mínimo para o pincel entrar
DEMAOS = ((.024, (4, 13), .02, .9, .35, .030, 0), (.0135, (5, 17), .04, 1.1, .42, .030, 0), (.0075, (6, 20), .065, 1.3, .42, .028, 0),
          (.0042, (6, 18), .085, 1.3, .35, .022, .15), (.0024, (4, 14), .08, 1.2, .25, .016, .55))


def argumentos(largura=1200):
    """Lê `saida.png [largura em pixels]` da linha de comando."""
    if len(sys.argv) < 2:
        sys.exit(f"Uso: python3 {sys.argv[0]} saida.png [largura em pixels; padrão {largura}]")
    return sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else largura


class Cena:
    """largura em pixels; alt é altura/largura (9/16 deitado, 16/9 em pé). paleta: {nome: "#rrggbb"}.

    A paleta precisa de três papéis: "luz" (o claro da cena), "sombra" (a cor das sombras, nunca preto) e "escuro".
    fundo: cor da tela preparada, que aparece nas falhas do pincel; uma cor quente sob cena fria, ou o contrário.
    """

    def __init__(self, largura, alt, paleta, fundo="sombra", semente=1, registra=False):
        self.P = {k: cor(v) if isinstance(v, str) else np.asarray(v, float) for k, v in paleta.items()}
        falta = {"luz", "sombra", "escuro"} - set(self.P)
        if falta:
            raise ValueError(f"faltam na paleta: {', '.join(sorted(falta))}")
        self.largura, self.altura, self.alt = int(largura), int(round(largura * alt)), alt
        self.S = float(largura); self.pincel = np.sqrt(self.largura * self.altura / .575)       # a mão acompanha a área, não a largura
        self.E = max(self.largura, self.altura) / 4200; self.M = max(4, int(26 * self.E))       # margem pintada e depois cortada
        self.W, self.H = self.largura + 2 * self.M, self.altura + 2 * self.M
        q = min(1., 2400 / max(self.W, self.H)); self.w, self.h = int(self.W * q), int(self.H * q)   # guia menor que o quadro
        Y, X = np.mgrid[0:self.h, 0:self.w].astype("f4")
        self.X, self.Y = (X * self.W / self.w - self.M) / self.S, (Y * self.H / self.h - self.M) / self.S
        self.s = self.S * q; self.r = np.random.default_rng(semente); self.t0 = time.time()
        self.fundo, self.semente, self.registra, self.T = self.c(fundo), semente, registra, None

    # ---------- guia ----------
    def c(self, k): return (cor(k) if k[0] == "#" else self.P[k]) if isinstance(k, str) else np.asarray(k, float)

    def cheio(self, k): return np.broadcast_to(self.c(k), (self.h, self.w, 3)).astype("f4").copy()

    def rampa(self, t, tons):
        """Cor ao longo de uma escala de tons igualmente espaçados, do primeiro (t=0) ao último (t=1)."""
        C = np.array([self.c(k) for k in tons]); t = np.clip(t, 0, 1) * (len(C) - 1); i = np.minimum(np.asarray(t).astype(int), len(C) - 2)
        return C[i] + (C[i + 1] - C[i]) * np.asarray(t - i)[..., None]

    def ruido(self, tam, oit=4, sem=0, est=(1, 1)):
        """Manchas suaves de 0 a 1; tam em larguras de quadro. est=(3, 1) deita as manchas."""
        return ruido_grade(self.h, self.w, self.alt / tam, 1 / tam, oit, sem, est)

    def linha(self, tam, oit=4, sem=0):
        """Ruído de uma dimensão, para horizontes e contornos. Vale 0 a 1, um valor por coluna."""
        return ruido_grade(1, self.w, 1e-9, 1 / tam, oit, sem)[0]

    def fios(self, ang, grao, comp, sem=0):
        """Textura de fios que escorre pelas direções ang: céu, água, encosta, casca."""
        n = self.ruido(grao, 2, sem).astype("f4")
        o = _lic(n, np.asarray(ang, "f4"), np.broadcast_to(np.asarray(comp * self.s / 1.5, "f4"), n.shape).copy())
        a, b = np.percentile(o, (2, 98)); return np.clip((o - a) / (b - a), 0, 1)

    def desfoca(self, a, r): return borra(a, r * self.s)

    def quebra(self, ref, tons, tam=.14, sem=900):
        """Tira a monotonia: solta manchas de outra cor sem mudar a claridade.

        tons: lista de (cor, claridade mínima, claridade máxima, força)."""
        L = ref @ np.array([.3, .5, .2])
        for i, (k, lo, hi, f) in enumerate(tons):
            q = self.c(k); m = liso(.46, .68, self.ruido(tam / (1 + .35 * i), 4, sem + i, (1.7, 1))) * liso(lo - .05, lo + .05, L) * liso(hi + .05, hi - .05, L)
            ref = lerp(ref, np.clip(q * (L / (q @ np.array([.3, .5, .2]) + 1e-3))[..., None], 0, 1), f * m)
        return ref

    def forma(self, pontos):
        """Máscara (h, w) de um polígono em medidas de quadro: casa, telhado, vela, porta."""
        i = Image.new("L", (2 * self.w, 2 * self.h)); k = 2 * self.w / self.W
        ImageDraw.Draw(i).polygon([((x * self.S + self.M) * k, (y * self.S + self.M) * k) for x, y in pontos], fill=255)
        return np.asarray(i.resize((self.w, self.h), Image.BOX), "f4") / 255

    def foco(self, *pontos, base=.12):
        """Mapa de detalhe: 1 nos pontos (x, y, raio), base no resto."""
        return np.clip(base + sum(1.1 * np.exp(-(((self.X - x) ** 2 + (self.Y - y) ** 2) / r ** 2)) for x, y, r in pontos), 0, 1)

    # ---------- tinta ----------
    def pinta(self, ref, ang, fino, solto=1., demaos=DEMAOS, areas=None):
        """Das manchas largas às miúdas. ref (h, w, 3), ang (h, w) e fino (h, w), todos no tamanho do guia.

        fino: 0 a 1, onde o pincel pequeno trabalha. solto: tamanho geral da mão.
        areas: mapa de inteiros; metade das pinceladas não atravessa de uma área para outra."""
        T = self.T = Quadro(self.W, self.H, self.fundo, self.semente, self.E, self.registra)
        REF = np.clip(amplia(np.clip(ref, 0, 1), self.W, self.H), 0, 1).astype("f4"); ANG = amplia_ang(ang, self.W, self.H).astype("f4")
        fino = np.clip(amplia(np.asarray(fino, "f4"), self.W, self.H), 0, 1)
        if areas is not None: T.O = amplia(np.asarray(areas), self.W, self.H, True).astype("i4")
        T.C[:] = .35 * T.C + .65 * borra(REF, 30 * self.E); B = solto * (1.15 - .55 * fino)
        for l, comp, lim, rel, mo, var, minimo in demaos:
            T.camada(REF, ANG, self.pincel * l, comp, limiar=lim, relevo=rel, molha=mo, var=var, B=B * (fino >= minimo) if minimo < .5 else 1. * (fino >= minimo))
        T.demao = 99; print(f"camadas prontas em {time.time() - self.t0:.0f} s", flush=True)
        return T

    def pinta_espaco(self, ref, ang, tam, foco, obj=None, areas=None, curta=None, sol=None, gotas=0, solto=1.):
        """A ordem de pincéis dos melhores quadros: para guias com luz e profundidade (maquete.py, natureza.py).

        tam: tamanho do pincel em cada ponto, 0 a 1 (perto grande, longe pequeno). foco: 0 a 1, onde o olho vai.
        obj: 0 a 1, figuras e coisas de contorno nítido, resolvidas por último, com recorte limpo.
        curta: 0 a 1, onde a pincelada é curta e batida (folhagem, multidão, pedra); no resto ela corre (água, céu, pano).
        sol: (x, y, raio), disco em empasto. gotas: quantos lampejos soltos nas luzes mais fortes do foco."""
        T = self.T = Quadro(self.W, self.H, self.fundo, self.semente, self.E, self.registra); S = self.pincel; g = lambda a: np.clip(amplia(np.asarray(a, "f4"), self.W, self.H), 0, 1)
        REF = g(ref).astype("f4"); ANG = amplia_ang(ang, self.W, self.H).astype("f4"); tam, foco = g(tam), g(foco); obj = np.zeros_like(tam) if obj is None else g(obj); perto = np.clip(borra(obj, 14 * self.E) * 3, 0, 1)
        if areas is not None: T.O = amplia(np.asarray(areas), self.W, self.H, True).astype("i4")
        T.C[:] = .3 * T.C + .7 * borra(REF, 30 * self.E); B = solto * tam                     # imprimação: a mancha rala do quadro
        ct = (g(curta) > .5) if curta is not None else np.zeros((self.H, self.W), bool)
        for l, comp, lim, rel, mo, var, b, k in (
                (.022, (4, 11), .02, .8, .35, .020, B * (1 - .7 * perto), {}), (.0125, (5, 15), .05, 1., .45, .020, B * (1 - .5 * perto), {}), (.0068, (5, 16), .075, 1.2, .42, .018, B * (1 - .3 * perto), {}),
                (.0038, (4, 13), .095, 1.2, .35, .015, np.where(foco > .18, 1, 0) * np.clip(B * 1.3, .4, 1), {}), (.0020, (3, 9), .085, 1.2, .25, .012, np.clip(perto + (foco > .55), 0, 1), dict(recorte=.8, macio=.1)),
                (max(2.4 / S, .0011), (3, 8), .06, 1., .12, .010, (perto > .3) * 1., dict(recorte=1, macio=0))):
            for m, f in ((~ct, 1.), (ct, .42)):
                if (b * m).max() > 0: T.camada(REF, ANG, S * l, (max(1.6, comp[0] * f), max(2.6, comp[1] * f)), limiar=lim, relevo=rel, molha=mo * (1 if f == 1 else .75), var=var, B=(b * m).astype("f4"), **k)
        T.demao = 99
        if sol is not None:                                                                   # o sol gira em volta de si, em tinta grossa
            x, y, R = sol
            for _ in range(130):
                a, d = self.r.uniform(0, 2 * np.pi), R * np.sqrt(self.r.random()); al = np.linspace(-.4, .4, 7) * min(1, R * .5 / max(d, 1e-6) + .4)
                self.toque([(x + d * np.cos(a + s), y + d * np.sin(a + s)) for s in al], R * self.r.uniform(.16, .30), "#fffdf3", "#fff0cc", relevo=1.3, molha=.1)
        if gotas:                                                                             # lampejos onde a luz já é a mais forte
            L = ref @ np.array([.3, .5, .2]); m = np.clip((L - self.desfoca(L, .012) - .05) * 6, 0, 1) * np.clip(L * 1.6 - .5, 0, 1); D, ob, tp = (amplia(z.astype("f4"), self.w, self.h) for z in (foco, perto, tam))
            for x, y in self.sorteia(m * (.25 + .75 * D) * (ob < .2), gotas):
                a, k = self.valor(ang, x, y), max(.35, float(self.valor(tp, x, y))); l = self.r.uniform(.0015, .0065) * k; c = np.clip(self.c(ref[int(np.clip((y * self.S + self.M) * self.h / self.H, 0, self.h - 1)), int(np.clip((x * self.S + self.M) * self.w / self.W, 0, self.w - 1))]) * .7 + self.c("luz") * .36, 0, 1)
                self.toque([(x - np.cos(a) * l, y - np.sin(a) * l), (x, y + self.r.normal(0, l * .15)), (x + np.cos(a) * l, y + np.sin(a) * l)], l * self.r.uniform(.35, .7), c, forma=1 if self.r.random() < .6 else 0, relevo=1.7, molha=.18, seca=.6)
        print(f"pintado em {time.time() - self.t0:.0f} s", flush=True); return T

    def toque(self, pts, larg, c, c2=None, forma=0, molha=.12, relevo=1.4, carga=1.25, seca=.15, var=.02, n=9, **k):
        """Uma pincelada à mão, em medidas de quadro. forma: 0 chata, 1 afina nas duas pontas, 2 afina no fim, 3 chata de ponta limpa."""
        p = np.asarray(pts, float) * self.S + self.M; p = curva(p, n) if len(p) > 2 else p
        f = lambda v: np.clip(self.c(v) + self.r.normal(0, var), 0, 1)
        self.T.gesto(p, max(1.3, larg * self.S), f(c), None if c2 is None else f(c2), forma=forma, molha=molha, relevo=relevo, carga=carga, seca=seca, **k)

    def sorteia(self, mapa, n):
        """n pontos (x, y) sorteados com a probabilidade do mapa (0 a 1). Iguais em qualquer tamanho de quadro."""
        o = []
        for _ in range(200):
            q = self.r.random((4 * n, 3)); i = np.minimum(((q[:, 1] * self.alt * self.S + self.M) * self.h / self.H).astype(int), self.h - 1)
            j = np.minimum(((q[:, 0] * self.S + self.M) * self.w / self.W).astype(int), self.w - 1)
            o += [(x, y * self.alt) for x, y in q[q[:, 2] < mapa[i, j]][:, :2]]
            if len(o) >= n: break
        return np.array(o[:n]).reshape(-1, 2)

    def valor(self, mapa, x, y):
        """Lê o mapa no ponto (x, y)."""
        return mapa[int(np.clip((y * self.S + self.M) * self.h / self.H, 0, self.h - 1)), int(np.clip((x * self.S + self.M) * self.w / self.W, 0, self.w - 1))]

    def folhagem(self, mapa, n, tam, claros, luz=(-.6, -.8), rumo=-.9, solta=.55):
        """Massa de folhas: toques da sombra para a luz. claros: cores do escuro ao claro. luz: para onde está a claridade."""
        g = self.desfoca(np.asarray(mapa, "f4"), tam * 1.5); gy, gx = np.gradient(g, 1 / self.s); f = -(gx * luz[0] + gy * luz[1]) * tam * 2.2; b = self.ruido(tam * 5, 4, 77 + n)
        p = self.sorteia(mapa, n)
        for k, (x, y) in enumerate(p):
            u = k / len(p); t = np.clip(.12 + .55 * (self.valor(b, x, y) - .35) + self.valor(f, x, y) + .25 * u + self.r.normal(0, .08), 0, 1) * (.45 + .55 * u)
            a = self.r.normal(rumo, solta) if self.r.random() < .6 else self.r.normal(np.pi - rumo, solta); l = tam * self.r.uniform(.5, 1.2)
            self.toque([(x, y), (x + np.cos(a) * l, y + np.sin(a) * l)], l * self.r.uniform(.42, .72), self.rampa(np.array(t), claros), forma=1 if self.r.random() < .8 else 2, relevo=1.4, molha=.4, seca=.7, opac=.85)

    def fim(self, saida=None, forca=1.25, angulo=-2.25):
        """Acende o relevo (angulo: de onde vem a luz sobre a tinta), corta a margem e salva."""
        M = self.M; i = self.T.luz(forca, angulo=angulo).crop((M, M, M + self.largura, M + self.altura))
        if saida: i.save(saida); print(f"{saida}: {i.width} x {i.height} em {time.time() - self.t0:.0f} s", flush=True)
        return i


def gente(t, x, y, a, roupa, manto=None, chapeu=None, luz=1, olha=1, pose="anda", vento=0., inclina=0., corta=0., brilho=.35, frio=.4,
          pele="#9a6a50", cabelo="#2c211d", saia=False):
    """Uma pessoa vista de longe, em umas vinte pinceladas, sem rosto nem dedos. (x, y): os pés; a: altura, até uns .12.

    luz: lado claro (1 direita, -1 esquerda). olha: para que lado se vira. corta: quanto some por baixo (atrás de um muro, num barco).
    pose: anda, corre, parado, aponta, abertos, ergue, leva, maos, patina."""
    r = t.r; R = t.c(cor(roupa) if isinstance(roupa, str) and roupa[0] == "#" else roupa); v_ = lambda k: cor(k) if isinstance(k, str) and k[0] == "#" else t.c(k)
    K = None if manto is None else v_(manto); pele, cabelo = v_(pele), v_(cabelo); o = olha; S_, L_ = t.P["sombra"], t.P["luz"]
    som = lambda c: c * (1 - frio) * .72 + S_ * frio * .6; cla = lambda c: np.clip(c * (1 + .15 * brilho) + L_ * brilho * .42, 0, 1)
    q = lambda u, v: (x + a * (u + inclina * v * o), y - a * v); T = lambda *p, forma=3, **k: t.toque(*p, forma=forma, **k)                 # ponta limpa: de perto, mão e manga se encostam
    pes = dict(anda=(.11, -.10), corre=(.20, -.24), patina=(.03, -.30)).get(pose, (.045, -.045)); alto = dict(corre=.10, patina=.16).get(pose, 0)
    quadril = .46
    if saia: pes, alto = (.05, -.05), 0
    if corta < .3:
        if saia:
            for k in (-1, 1, 0): T([q(k * .03, .62), q(k * .06 + vento * .2, .34), q(k * .10 + vento * .6, .07 + r.uniform(0, .02))], a * .11, som(R) if k * luz <= 0 else cla(R), R, seca=.05)
        for k, p in enumerate(pes):
            c = som(cabelo * .5 + S_ * .5) if K is None and not saia else som(R)
            if not saia: T([q(p * .2, quadril + .03), q(p * .72 + .02 * o * (k == 0), .25), q(p, .03 + alto * k)], a * .072, c, cla(c) * .6 + c * .4 if (p * o) * luz > 0 else c, seca=0)
            T([q(p * o * o - .02 * o, .02 + alto * k), q(p + .05 * o, .012 + alto * k)], a * .035, cabelo * .6, forma=1)
    b = max(corta, quadril - .04)
    corpo = K if K is not None else R
    for k in (0, -1, 1): T([q(k * .040, .80), q(k * .045 + vento * .05, .62), q(k * .045 + vento * .25, b if K is None else max(corta, b - .10) + r.uniform(0, .02))], a * .105, som(corpo) if k * luz <= 0 else cla(corpo), corpo, seca=.03)
    T([q(-.07, .80), q(.07, .80)], a * .06, .5 * som(corpo) + .5 * cla(corpo), forma=1)
    bracos = dict(anda=((-.12 * o, .46), (.13 * o, .50)), corre=((.20 * o, .62), (-.18 * o, .58)), patina=((-.24 * o, .62), (.24 * o, .66)), aponta=((.34 * o, .80), (-.10 * o, .48)),
                  abertos=((.28, .58), (-.28, .58)), ergue=((.20 * o, 1.04), (-.12 * o, .50)), leva=((.17 * o, .56), (.14 * o, .60)), maos=((.12 * o, .42), (-.12 * o, .42)), parado=((.11, .46), (-.11, .46)))[pose]
    for m in bracos:
        s = np.sign(m[0]); T([q(s * .075, .775), q(m[0] * .55 + s * .035, (.78 + m[1]) / 2 - .015), q(*m)], a * .050, cla(corpo) if s == luz else som(corpo), corpo, seca=.02)
        T([q(*m), q(m[0] * 1.08, m[1] - .015)], a * .030, pele, forma=1)
    T([q(0, .79), q(.004 * o, .90)], a * .05, som(pele), seca=0)
    T([q(.004 * o, .955), q(.006 * o, .865)], a * .088, pele if luz * o > 0 else som(pele), som(pele), forma=1, seca=0, var=.01)
    if chapeu is not None:
        c = v_(chapeu); T([q(-.040, .955), q(.040, .955)], a * .058, som(c), cla(c), seca=0, molha=.03); T([q(-.075, .932), q(.075, .932)], a * .024, c, som(c), forma=1, seca=0)
    else:
        T([q(.030 * o, .955), q(-.012 * o, .968), q(-.044 * o, .925), q(-.044 * o, .88)], a * .046, cabelo, cla(cabelo) if luz * o < 0 else cabelo, seca=0, var=.01)
    for k in range(2):                                                                         # luz de borda, interrompida
        v0 = .79 - .20 * k; u = luz * (.088 + .006 * k)
        if v0 - .15 > corta: T([q(u, v0), q(u + vento * .1, v0 - .15)], a * .020, cla(L_), forma=1, opac=.45 + .45 * brilho, relevo=1.8)


def direcao_da_imagem(img, raio):
    """Direção das pinceladas a partir de uma imagem (h, w, 3): ao longo das formas. raio em pixels."""
    L = np.asarray(img, "f4") @ np.array([.3, .5, .2], "f4"); L = borra(L, max(1, raio / 5)); gy, gx = np.gradient(L)
    j = lambda r: (borra(gx * gx, r), borra(gy * gy, r), borra(gx * gy, r))
    (a, b, c), (A, B, C) = j(raio), j(raio * 6); k = np.clip((a + b) / (np.percentile(a + b, 70) + 1e-9), 0, 1)          # onde é liso, vale a vizinhança
    n = lambda v, u, w: v / (u + w + 1e-9)
    x = k * n(a - b, a, b) + (1 - k) * n(A - B, A, B); y = k * n(2 * c, a, b) + (1 - k) * n(2 * C, A, B)
    return .5 * np.arctan2(borra(y, raio / 2), borra(x, raio / 2)) + np.pi / 2


def detalhe_da_imagem(img, raio):
    """Onde há mais contorno, o pincel pequeno trabalha mais. 0 a 1."""
    L = np.asarray(img, "f4") @ np.array([.3, .5, .2], "f4"); gy, gx = np.gradient(borra(L, 1)); g = borra(np.hypot(gx, gy), raio)
    return np.clip(g / (np.percentile(g, 93) + 1e-9), 0, 1) ** 1.2


def pinta_imagem(img, saida=None, largura=None, ang=None, fino=None, solto=1., semente=1, fundo=None):
    """Atalho: imagem de referência (caminho, Pillow ou matriz 0 a 1) -> quadro. ang e fino são opcionais, no tamanho da referência."""
    if not isinstance(img, np.ndarray): img = np.asarray((Image.open(img) if not isinstance(img, Image.Image) else img).convert("RGB"), "f4") / 255
    h, w = img.shape[:2]; m = img.reshape(-1, 3).mean(0); c = Cena(largura or w, h / w, dict(luz=[1, .97, .9], sombra=m * .6, escuro=m * .2, medio=m), semente=semente, fundo=m * .8 if fundo is None else fundo)
    k = (c.largura / c.W, c.altura / c.H); v = lambda a: _margem(np.asarray(a, "f4"), c, k); g = v(img); raio = .006 * max(c.w, c.h)
    ANG = direcao_da_imagem(g, raio) if ang is None else .5 * np.arctan2(v(np.sin(2 * ang)), v(np.cos(2 * ang)))
    c.pinta(g, ANG, detalhe_da_imagem(g, raio * .7) if fino is None else np.clip(v(fino), 0, 1), solto)
    return c.fim(saida)


def _margem(a, c, k):
    """Põe a imagem no guia, com a borda repetida na margem que depois se corta."""
    w, h = max(1, round(c.w * k[0])), max(1, round(c.h * k[1])); a = amplia(a, w, h); x, y = (c.w - w) // 2, (c.h - h) // 2
    return np.pad(a, [(y, c.h - h - y), (x, c.w - w - x)] + [(0, 0)] * (a.ndim - 2), mode="edge")


def emenda(img, x0, periodo, sobra):
    """Recorta de x0 a x0 + periodo e funde a sobra, para a faixa se repetir sem marca. Tudo em pixels; img precisa ir até x0 + periodo + sobra."""
    a = np.asarray(img, "f4"); o = a[:, x0:x0 + periodo].copy(); t = liso(0, 1, np.linspace(0, 1, sobra)).astype("f4")[None, :, None]
    o[:, :sobra] = o[:, :sobra] * t + a[:, x0 + periodo:x0 + periodo + sobra] * (1 - t)
    return Image.fromarray(np.clip(o + .5, 0, 255).astype("u1"))
