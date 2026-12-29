"""Faz a tinta andar: transforma um quadro parado num ciclo curto que emenda sem corte.

As pinceladas miúdas da área que se move são anotadas enquanto o quadro é pintado. Depois, em cada fotograma, elas voltam a ser
pintadas um pouco adiante no rumo da correnteza: surgem macias, andam, somem, e recomeçam. Tela, pedras e céu ficam parados.

    c = Cena(..., registra=True); c.pinta(...); c.toque(...)          # o quadro de sempre
    a = Anima(c, agua, rumo, vel=.05, segundos=6)                     # agua: 0 a 1; rumo: ângulo COM sentido (pi/2 é para baixo)
    a.grava("ciclo.mp4")                                               # .mp4 pede ffmpeg; .webp e .gif, só Pillow
"""
import shutil, subprocess, time
import numpy as np
from numba import njit
from PIL import Image
from oleo import _gesto, _semeia, amplia, borra


CAMINHO = 220                                      # pontos guardados do caminho de cada pincelada


@njit(cache=True, fastmath=True)
def _mov(C, A, G, M, idn, X, Y, n, larg, c0, c1, carga, seca, relevo, var, opac, forma, DOM, dom):
    """O mesmo gesto do motor, mas medido em contínuo: anda frações de pixel sem tremer."""
    H, W = A.shape
    L = 0.
    for i in range(1, n): L += np.hypot(X[i] - X[i - 1], Y[i] - Y[i - 1])
    if L < 1. or larg < .6 or opac <= .01: return
    nb = max(3, int(larg * .75)); bc = np.empty((nb, 3)); ch, al, fim, ini = np.empty(nb), np.empty(nb), np.empty(nb), np.empty(nb)
    ant = np.random.random(); lado = np.random.random() < .5
    for q in range(nb):
        ant = .5 * ant + .5 * np.random.random(); ch[q] = ant; al[q] = np.random.random(); u = (q + .5) / nb * 2 - 1
        fim[q] = np.random.random() * min(.42, larg * 1.1 / L) + .25 * min(.4, larg / L) * u * u
        ini[q] = min(.35, .5 * larg / L) * (1 - np.sqrt(max(0., 1 - u * u))) + np.random.random() * min(.1, .12 * larg / L)
        m = (u * .5 + .5) if lado else (.5 - u * .5); m = min(1., max(0., m * 1.5 - .25 + np.random.normal(0, .12))); tom = np.random.normal(0, var)
        for c in range(3): bc[q, c] = c0[c] * (1 - m) + c1[c] * m + tom + np.random.normal(0, var * .3)
    altura = relevo * larg * .085; ac = 0.; w0 = larg * .5 + 1
    for k in range(1, n):
        x0, y0 = X[k - 1], Y[k - 1]; dx, dy = X[k] - x0, Y[k] - y0; sg = np.hypot(dx, dy)
        if sg < 1e-4: continue
        dx /= sg; dy /= sg
        lo, hi = (0. if k == 1 else -.35), (1. if k == n - 1 else 1.35)
        ax, bx, ay, by = min(x0, X[k]) - w0, max(x0, X[k]) + w0 + 1, min(y0, Y[k]) - w0, max(y0, Y[k]) + w0 + 1
        for yi in range(max(0, int(ay)), min(H, int(by) + 1)):
            for xi in range(max(0, int(ax)), min(W, int(bx) + 1)):
                if DOM[yi, xi] != dom or M[yi, xi] == idn: continue
                px, py = xi - x0, yi - y0
                f = (px * dx + py * dy) / sg
                if f < lo or f > hi: continue
                v = -px * dy + py * dx; s = ac + min(1., max(0., f)) * sg; t = s / L
                if forma == 1: w = larg * .5 * max(0., 4 * t * (1 - t)) ** .6
                elif forma == 2: w = larg * .5 * (1 - t * .9) * min(1., .5 + t * 6)
                else: w = larg * .5 * (.82 + .18 * min(1., t * 5)) * (1 - .22 * t * t)
                cob = w - abs(v) + .5
                if cob <= 0: continue
                M[yi, xi] = idn
                u = max(-1., min(1., v / max(w, .3))); z = min(nb - 1.001, max(0., (u + 1) * .5 * nb - .5)); q = int(z); g = z - q
                a_ = al[q] * (1 - g) + al[q + 1] * g; h_ = ch[q] * (1 - g) + ch[q + 1] * g
                a = min(1., max(0., (carga * (.55 + .75 * a_) - seca * t * (.55 + .9 * (1 - h_)) - .5 * G[yi, xi]) * 2.6)) * min(1., cob)
                if forma == 0:
                    a *= min(1., max(0., (t - (ini[q] * (1 - g) + ini[q + 1] * g)) * L * .5)) * min(1., max(0., (1 - (fim[q] * (1 - g) + fim[q + 1] * g) - t) * L * .5))
                bd = 1 - abs(u)
                if bd * w < 1.6 and larg > 3: a *= .35 + .4 * bd * w
                a *= opac
                if a <= .004: continue
                for c in range(3): C[yi, xi, c] += (bc[q, c] * (1 - g) + bc[q + 1, c] * g - C[yi, xi, c]) * a
                b = .55 * max(0., 1 - abs(abs(u) - .86) * 7) if larg > 5 else 0.
                A[yi, xi] += (altura * (.25 + .95 * h_ + b) * (1.15 - .45 * t) - .7 * A[yi, xi]) * a
        ac += sg


@njit(cache=True, fastmath=True)
def _trilhas(RX, RY, RN, RP, ux, uy, Lm, EX, EY, EN, com):
    """Estica cada pincelada pelo caminho da água, para trás e para a frente."""
    H, W = ux.shape
    for i in range(len(RN)):
        n, ps = RN[i], RP[i, 0] * .8; nn = max(7, (n + 1) // 2)
        a, b = 0, n - 1; ii, jj = int(RY[i, n // 2]), int(RX[i, n // 2])
        if (RX[i, b] - RX[i, a]) * ux[ii, jj] + (RY[i, b] - RY[i, a]) * uy[ii, jj] < 0: a = b
        mt = min((EX.shape[1] - nn) // 2, int(np.ceil(Lm[i] * .5 / ps)) + 1); tot = min(EX.shape[1], nn + 2 * mt)
        for sent in (-1, 1):
            x, y = float(RX[i, a]), float(RY[i, a]); vx, vy = ux[int(y), int(x)] * sent, uy[int(y), int(x)] * sent
            m = max(1e-6, np.hypot(vx, vy)); vx /= m; vy /= m; k = mt
            while 0 <= k < tot:
                EX[i, k] = x; EY[i, k] = y
                yi, xi = min(H - 1, max(0, int(y))), min(W - 1, max(0, int(x))); wx, wy = ux[yi, xi] * sent, uy[yi, xi] * sent
                if wx * vx + wy * vy < .3: wx, wy = vx, vy                    # fora da água, segue reto
                vx, vy = .5 * vx + .5 * wx, .5 * vy + .5 * wy; m = max(1e-6, np.hypot(vx, vy)); vx /= m; vy /= m
                x += vx * ps; y += vy * ps; k += sent
        for k in range(tot, EX.shape[1]): EX[i, k] = EX[i, tot - 1]; EY[i, k] = EY[i, tot - 1]
        EN[i] = nn; com[i] = mt


@njit(cache=True, fastmath=True)
def _corre(C, A, G, M, id0, lim, EX, EY, EN, com, RP, RN, Lm, voltas, fase, t, RL, DOM, copias):
    """Uma passada de todas as pinceladas vivas no instante t (0 a 1 no ciclo)."""
    H, W = A.shape; X, Y = np.empty(80), np.empty(80); c0, c1 = np.empty(3), np.empty(3); idn = id0
    for i in range(len(EN)):
        if RP[i, 13] > lim: break
        for cp in range(copias):
            idn += 1; tau = (t * voltas[i] + fase[i] + cp / copias) % 1.; n = EN[i]; ps = RP[i, 0] * .8
            z = com[i] + (tau - .5) * Lm[i] / ps
            for j in range(n):
                p = min(EX.shape[1] - 1.001, max(0., z + j)); k = int(p); f = p - k
                X[j] = EX[i, k] * (1 - f) + EX[i, k + 1] * f; Y[j] = EY[i, k] * (1 - f) + EY[i, k + 1] * f
            op = min(1., min(tau, 1 - tau) / .24); op = op * op * (3 - 2 * op)
            m0 = min(EX.shape[1] - 1, com[i] + n // 2); a, b = min(H - 1, max(0, int(EY[i, m0]))), min(W - 1, max(0, int(EX[i, m0])))
            yf, xf = min(H - 1.001, max(0., Y[n // 2])), min(W - 1.001, max(0., X[n // 2])); g, h = int(yf), int(xf); fy, fx = yf - g, xf - h
            if DOM[g, h] != 1: g, h, fy, fx = a, b, 0., 0.                    # ao sair da água não pega a cor do vizinho
            dt = .82 if RN[i] > 9 else .45                                      # toque curto não vira bolinha
            for c in range(3):
                q = ((RL[g, h, c] * (1 - fx) + RL[g, min(W - 1, h + 1), c] * fx) * (1 - fy) + (RL[min(H - 1, g + 1), h, c] * (1 - fx) + RL[min(H - 1, g + 1), min(W - 1, h + 1), c] * fx) * fy) - RL[a, b, c]
                m = RL[a, b, c]; c0[c] = m + q + dt * (RP[i, 1 + c] - m); c1[c] = m + q + dt * (RP[i, 4 + c] - m)
            np.random.seed(int(RP[i, 13]))
            _mov(C, A, G, M, idn, X, Y, n, RP[i, 0], c0, c1, RP[i, 7], RP[i, 8], RP[i, 9], RP[i, 11], op * .80, 0, DOM, 1)
    return idn


@njit(cache=True, fastmath=True)
def _treme(C, A, G, M, id0, lim, RX, RY, RN, RP, b, voltas, fase, t, DOM, creme):
    """Reflexo que cintila: a pincelada fica no lugar, acende e apaga."""
    X, Y = np.empty(80), np.empty(80); c0, c1 = np.empty(3), np.empty(3); idn = id0
    for i in range(len(RN)):
        if RP[i, 13] > lim: break
        idn += 1; s = np.sin(2 * np.pi * (t * voltas[i] + fase[i])); g = b[i] * (.20 * max(0., s) ** 2); e = 1 - .09 * b[i] * max(0., -s); n = 0
        for j in range(0, RN[i], 2):
            X[n] = RX[i, j] + 1.6 * b[i] * np.sin(2 * np.pi * (t * 2 + fase[i])); Y[n] = RY[i, j]; n += 1
        if n < 2: continue
        for c in range(3):
            c0[c] = (RP[i, 1 + c] * (1 - g) + creme[c] * g) * e; c1[c] = (RP[i, 4 + c] * (1 - g) + creme[c] * g) * e
        np.random.seed(int(RP[i, 13]))
        _mov(C, A, G, M, idn, X, Y, n, RP[i, 0], c0, c1, RP[i, 7], RP[i, 8], RP[i, 9], RP[i, 11], 1., 0, DOM, 2)
    return idn


@njit(cache=True)
def _repete(C, A, G, M, O, RX, RY, RN, RP):
    """Pinta de novo pinceladas anotadas, idênticas."""
    X, Y = np.empty(80), np.empty(80); c0, c1 = np.empty(3), np.empty(3)
    for i in range(len(RN)):
        for j in range(RN[i]): X[j] = RX[i, j]; Y[j] = RY[i, j]
        for c in range(3): c0[c] = RP[i, 1 + c]; c1[c] = RP[i, 4 + c]
        np.random.seed(int(RP[i, 13]))
        _gesto(C, A, G, M, int(RP[i, 13]), X, Y, RN[i], RP[i, 0], c0, c1, RP[i, 7], RP[i, 8], RP[i, 9], RP[i, 10], RP[i, 11], RP[i, 15], 0, O, int(RP[i, 12]))


class Anima:
    """agua: mapa do que anda (0 a 1). rumo: para onde anda, em radianos, um valor ou um mapa. vel: larguras de quadro por segundo; pode ser mapa.
    brilha: mapa do que só acende e apaga no lugar (reflexo, chão molhado). finas: a partir de que demão as pinceladas se movem.
    Todos os mapas no tamanho do guia (c.h, c.w)."""

    def __init__(self, c, agua, rumo, vel=.05, segundos=6, fps=24, brilha=None, finas=1, semente=3):
        if not c.registra or not c.T.reg: raise ValueError("crie a cena com Cena(..., registra=True) e pinte antes de animar")
        self.c, self.fps, self.n = c, fps, int(round(segundos * fps)); T = c.T; W, H = c.W, c.H; g = np.random.default_rng(semente)
        mapa = lambda a: amplia(np.broadcast_to(np.asarray(a, "f4"), (c.h, c.w)).copy(), W, H).astype("f4")
        rumo = np.broadcast_to(np.asarray(rumo, float), (c.h, c.w)); self.ux, self.uy, V = mapa(np.cos(rumo)), mapa(np.sin(rumo)), np.clip(mapa(vel), 0, None)
        m = mapa(agua); b = np.zeros((H, W), "f4") if brilha is None else np.clip(mapa(brilha), 0, 1)
        self.D = np.ascontiguousarray(np.where(m > .5, 1, np.where(b > .1, 2, 0)).astype("i4"))
        meio = lambda R: (np.clip(R[1][np.arange(len(R[2])), R[2] // 2].astype(int), 0, H - 1), np.clip(R[0][np.arange(len(R[2])), R[2] // 2].astype(int), 0, W - 1))
        parte = lambda R, k: [x[k] for x in R]; fixas, anda, treme = [], [], []
        for dem, *R in T.reg:
            d = self.D[meio(R)]; mv, br = (d == 1) & (dem >= finas), (d == 2) & (dem >= 1) & (R[2] > 6)
            anda.append(parte(R, mv)); treme.append(parte(R, br)); fixas.append(parte(R, ~mv))
        junta = lambda L: [np.concatenate([x[k] for x in L]) for k in range(4)]
        self.anda, self.treme = junta(anda), junta(treme)
        if not len(self.anda[2]) and not len(self.treme[2]): raise ValueError("nenhuma pincelada caiu na área que se move; confira o mapa")
        # tela de baixo: tudo o que não anda. A tinta anotada guarda a cor exata do lugar
        q = c.T; C = np.empty_like(q.C); C[:] = self._limpa(); A, M = np.zeros((H, W), "f4"), np.zeros((H, W), "i4")
        for R in fixas: _repete(C, A, q.G, M, q.O, *R)
        self.cor = borra(q.C, .020 * c.pincel).astype("f4")         # cor média, para a tinta mudar de tom enquanto anda
        # toques à mão: os que encostam na área móvel são refeitos por cima em cada fotograma; os outros ficam na base
        viva = borra((self.D > 0).astype("f4"), 3) > .02; self.cima = []
        for t in q.toques:
            x, y = np.clip(t[1][0], 0, W - 1).astype(int), np.clip(t[1][1], 0, H - 1).astype(int); l = int(t[1][3] / 2) + 1
            if viva[max(0, y.min() - l):y.max() + l + 1, max(0, x.min() - l):x.max() + l + 1].any(): self.cima.append(t)
            else: self._toque(C, A, M, t)
        self.C, self.A = C, A
        n = len(self.anda[2]); y, x = meio(self.anda); dur = self.n / fps; curso = V[y, x] * c.S                                      # pixels por segundo
        self.voltas = np.maximum(1, np.round(dur / g.uniform(1.5, 2.6, n))).astype("f8"); self.fase = g.random(n)                    # voltas inteiras: é o que faz emendar
        cabe = 2 * ((CAMINHO - 42) // 2 - 1) * self.anda[3][:, 0] * .8; self.voltas = np.maximum(self.voltas, np.ceil(curso * dur / np.maximum(cabe, 1)))      # pincel miúdo em água veloz: mais voltas, mais curtas
        self.L = curso * dur / self.voltas; self.E = np.zeros((n, CAMINHO), "f4"), np.zeros((n, CAMINHO), "f4"), np.zeros(n, "i4"), np.zeros(n, "i4")
        if n: _trilhas(*self.anda, self.ux, self.uy, self.L, *self.E)
        y, x = meio(self.treme); n = len(y); self.b = b[y, x].astype("f8") if n else np.zeros(0); self.vb = g.integers(max(1, int(dur / 3)), max(2, int(dur / 1.2)) + 1, n).astype("f8"); self.fb = g.random(n)
        print(f"{len(self.anda[2])} pinceladas andam, {n} brilham, {len(self.cima)} toques por cima", flush=True)

    def _limpa(self):
        c = self.c; return .35 * c.fundo + .65 * borra(c.T.C, 30 * c.E)

    def _toque(self, C, A, M, t):
        q = self.c.T; _semeia(t[0]); _gesto(C, A, q.G, M, t[0], *t[1], q.O, t[2])

    def quadro(self, f, extra=None):
        """Fotograma f (0 a n-1). extra(self, C, A, t): muda a tela antes da luz; t vai de 0 a 1 e precisa ser periódico."""
        c = self.c; q = c.T; t = (f % self.n) / self.n; C, A, M = self.C.copy(), self.A.copy(), np.zeros((c.H, c.W), "i4"); idn = 1
        if len(self.anda[2]): idn = _corre(C, A, q.G, M, idn, 1e12, *self.E, self.anda[3], self.anda[2], self.L, self.voltas, self.fase, t, self.cor, self.D, 2)
        if len(self.treme[2]): idn = _treme(C, A, q.G, M, idn, 1e12, *self.treme, self.b, self.vb, self.fb, t, self.D, c.P["luz"])
        M[:] = 0
        for k in self.cima: self._toque(C, A, M, k)
        if extra: extra(self, C, A, t)
        g0 = q.C, q.A; q.C, q.A = C, A
        try: return c.fim(forca=1.15)
        finally: q.C, q.A = g0

    def grava(self, saida, extra=None, crf=17, cartaz=None):
        """Escreve o ciclo e mede a emenda. .mp4 usa ffmpeg; .webp e .gif saem pelo Pillow. cartaz: PNG do primeiro fotograma."""
        w, h = (v // 2 * 2 for v in (self.c.largura, self.c.altura)); mp4 = saida.lower().endswith(".mp4"); t0 = time.time(); fl = []; ant = pri = None; dif = []
        if mp4:
            if not shutil.which("ffmpeg"): raise RuntimeError("falta o ffmpeg; instale-o ou salve em .webp")
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(self.fps), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                                   "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-threads", "1", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
        for f in range(self.n):
            i = self.quadro(f, extra).crop((0, 0, w, h))
            if f == 0 and cartaz: i.save(cartaz)
            ff.stdin.write(i.tobytes()) if mp4 else fl.append(i)
            a = np.asarray(i, "i2")[::2, ::2]
            if ant is None: pri = a; print(f"primeiro fotograma em {time.time() - t0:.1f} s; faltam {self.n - 1}", flush=True)
            else: dif.append(np.abs(a - ant).mean())
            ant = a
        if mp4:
            ff.stdin.close()
            if ff.wait(): raise RuntimeError("o ffmpeg falhou")
        else: fl[0].save(saida, save_all=True, append_images=fl[1:], duration=round(1000 / self.fps), loop=0, **(dict(quality=82, method=4) if saida.endswith("webp") else {}))
        em = np.abs(pri - ant).mean(); print(f"{saida}: {self.n} fotogramas em {time.time() - t0:.0f} s. Diferença entre vizinhos: média {np.mean(dif):.2f}, máxima {np.max(dif):.2f}; na emenda {em:.2f}"); return em, dif
