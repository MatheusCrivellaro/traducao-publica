"""Paisagem com espaço de verdade: mata, palmeiras, troncos, água que reflete, sol com sombra, névoa e raios.

É guia para a pintura, não resultado. Medidas em metros: x para a direita, y para cima, z para longe de quem olha.
A folhagem é feita de toques orientados no espaço; a luz sai de um mapa de sombra, então a claridade cai onde o sol chega.
"""
import numpy as np
from numba import njit
from oleo import borra, ruido_grade


@njit(cache=True, fastmath=True)
def _tufos(D, I, U, P, f, cx, cy, sy, zmin):
    H, W = D.shape
    for i in range(len(P)):
        z = P[i, 2]
        if z < zmin: continue
        x, y, r = cx + f * P[i, 0] / z, cy - sy * f * P[i, 1] / z, f * P[i, 3] / z
        if x < -r or y < -r or x > W + r or y > H + r: continue
        r = max(r, .7); ca, sa, b = np.cos(P[i, 5]), np.sin(P[i, 5]) * sy, 1 / max(.12, P[i, 4])
        for yy in range(max(0, int(y - r)), min(H, int(y + r) + 2)):
            for xx in range(max(0, int(x - r)), min(W, int(x + r) + 2)):
                dx, dy = xx - x, yy - y; u, v = (dx * ca + dy * sa) / r, (dy * ca - dx * sa) / r * b
                if u * u + v * v <= 1 and z < D[yy, xx]: D[yy, xx] = z; I[yy, xx] = i; U[yy, xx] = v


@njit(cache=True, fastmath=True)
def _galhos(D, I, U, S, base, f, cx, cy, sy, zmin):
    H, W = D.shape
    for i in range(len(S)):
        za, zb = S[i, 2], S[i, 6]
        if za < zmin or zb < zmin: continue
        xa, ya, ra, xb, yb, rb = cx + f * S[i, 0] / za, cy - sy * f * S[i, 1] / za, f * S[i, 3] / za, cx + f * S[i, 4] / zb, cy - sy * f * S[i, 5] / zb, f * S[i, 7] / zb
        L = np.hypot(xb - xa, yb - ya) + 1e-6
        if max(xa, xb) < -50 or min(xa, xb) > W + 50 or max(ya, yb) < -50 or min(ya, yb) > H + 50: continue
        ux, uy = (xb - xa) / L, (yb - ya) / L; m = max(ra, rb, .6) + 1
        for yy in range(max(0, int(min(ya, yb) - m)), min(H, int(max(ya, yb) + m) + 2)):
            for xx in range(max(0, int(min(xa, xb) - m)), min(W, int(max(xa, xb) + m) + 2)):
                dx, dy = xx - xa, yy - ya; t = min(1., max(0., (dx * ux + dy * uy) / L)); w = max(.55, ra + (rb - ra) * t)
                px, py = dx - ux * t * L, dy - uy * t * L
                if px * px + py * py <= w * w:
                    z = za + (zb - za) * t
                    if z < D[yy, xx]: D[yy, xx] = z; I[yy, xx] = base + i; U[yy, xx] = max(-1., min(1., (px * -uy + py * ux) / w * (1 if uy < 0 else -1)))


@njit(cache=True, fastmath=True)
def _sombras(M, E, a, b, l, ox, oy, k):
    H, W = M.shape
    for i in range(len(E)):
        x, y, d, r = (E[i, 0] * a[0] + E[i, 1] * a[1] + E[i, 2] * a[2] - ox) * k, (E[i, 0] * b[0] + E[i, 1] * b[1] + E[i, 2] * b[2] - oy) * k, E[i, 0] * l[0] + E[i, 1] * l[1] + E[i, 2] * l[2], E[i, 3] * k
        for yy in range(max(0, int(y - r)), min(H, int(y + r) + 2)):
            for xx in range(max(0, int(x - r)), min(W, int(x + r) + 2)):
                q = r * r - (xx - x) ** 2 - (yy - y) ** 2
                if q > 0: M[yy, xx] = max(M[yy, xx], d + np.sqrt(q) / k)


@njit(cache=True, fastmath=True)
def _raios(DX, DY, Z, M, a, b, l, ox, oy, k, oh, n, alt, longe):
    """Quanto da névoa entre o olho e cada ponto está no sol."""
    h, w = Z.shape; o = np.zeros((h, w), np.float32); H, W = M.shape; np.random.seed(3)
    for i in range(h):
        for j in range(w):
            zm = min(longe, Z[i, j]); s = 0.; tot = 0.
            for q in range(n):
                z = zm * ((q + np.random.random()) / n); x, y = DX[i, j] * z, DY[i, j] * z + oh
                u, v = int((x * a[0] + y * a[1] + z * a[2] - ox) * k), int((x * b[0] + y * b[1] + z * b[2] - oy) * k); d = x * l[0] + y * l[1] + z * l[2]; p = np.exp(-max(0., y) / alt)
                if 0 <= u < W and 0 <= v < H and M[v, u] > d + .3: pass
                else: s += p
            o[i, j] = s / n * zm / longe
    return o


class Natureza:
    """olho: altura de quem olha (m). centro: x do ponto de fuga, em larguras de quadro. f: distância focal em larguras de quadro (.7 abre, 1.4 aproxima). horizonte: y do horizonte, em larguras.
    sol: direção para onde está o sol (x, y, z); z positivo é contraluz, que acende bordas e raios."""

    def __init__(self, cena, olho=2.2, f=.95, horizonte=.34, centro=.5, sol=(-.3, .45, .8), semente=1):
        self.c, self.olho = cena, olho; self.f, self.cx, self.cy = f * cena.s, float((centro - cena.X[0, 0]) * cena.s), float((horizonte - cena.Y[0, 0]) * cena.s)
        self.l = np.array(sol, float); self.l /= np.linalg.norm(self.l); self.r = np.random.default_rng(semente)
        self.T, self.G, self.E = [], [], []                                   # tufos, galhos, volumes que fazem sombra
        self.tons = []; self.n = 0

    def tom(self, *cores):
        """Registra uma escala de cores, da sombra ao sol. Devolve o número do material."""
        self.tons.append(cores); return len(self.tons) - 1

    def na_tela(self, x, y, z): return (np.array([x * self.f / z + self.cx, self.cy - (y - self.olho) * self.f / z])) / self.c.s + [self.c.X[0, 0], self.c.Y[0, 0]]

    # ---------- plantar ----------
    def tufos(self, p, r, n, mat, chapa=.5, ang=None, claro=0.):
        """Toques de folhagem: p (k, 3), raio, normais (k, 3), material. claro muda o tom de cada um."""
        k = len(p); r_ = self.r; a = r_.uniform(0, np.pi, k) if ang is None else np.broadcast_to(ang, k); self.n += 1
        self.T.append(np.column_stack([p, np.broadcast_to(r, k), np.broadcast_to(chapa, k) * r_.uniform(.7, 1.3, k), a, n, np.broadcast_to(mat, k), np.full(k, self.n), np.broadcast_to(claro, k)]).astype("f4"))

    def galho(self, pts, r0, r1, mat, sombra=True):
        p = np.asarray(pts, float); n = len(p) - 1; r = np.linspace(r0, r1, n + 1); self.n += 1
        self.G.append(np.column_stack([p[:-1], r[:-1], p[1:], r[1:], np.full(n, mat), np.full(n, self.n)]).astype("f4"))
        if sombra:
            for t in np.linspace(0, 1, 4): self.E.append(np.column_stack([p[:-1] + (p[1:] - p[:-1]) * t, r[:-1]]))

    def massa(self, x, y, z, R, mat, achata=.7, cheio=1., folha=None, solta=.45, claro=0., fura=.12):
        """Um gomo de folhagem: casca de folhas sobre um volume arredondado, com falhas."""
        r = self.r; s = max(.09, .0033 * z) if folha is None else folha; k = int(np.clip(cheio * 9 * R * R / (s * s), 12, 9000)); v = r.normal(size=(k, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        v = v[v[:, 2] < .35]; k = len(v); d = R * (1 + r.normal(0, .13, k) + .10 * np.sin(v[:, 0] * 7 + x) * np.sin(v[:, 1] * 6 + z)); p = np.array([x, y, z]) + v * d[:, None] * [1, achata, 1]
        n = v * [1, 1.2, 1] + r.normal(0, solta, (k, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
        self.tufos(p, s * r.uniform(.6, 1.4, k), n, mat, claro=claro + r.normal(0, .05, k) - .10 * (v[:, 1] < -.2)); m = max(4, int(26 * (1 - fura))); w = r.normal(size=(m, 3)); w /= np.linalg.norm(w, axis=1)[:, None]
        self.E.append(np.column_stack([np.array([x, y, z]) + w * R * [.55, .55 * achata, .55], np.full(m, R * .42 * achata ** .5)]))

    def arvore(self, x, z, h, R, mat, casca, chao=0., copa=.62, achata=.55, gomos=None, cheio=1., torto=.06, claro=0.):
        """Tronco que se divide e copa em gomos desiguais, com céu passando entre eles. h: altura; R: raio da copa."""
        r = self.r; g = gomos or int(r.integers(7, 14)); y0 = chao + h * copa; tx = x + r.normal(0, torto * h); base = np.array([x, chao, z]); meio = np.array([(x + tx) / 2 + r.normal(0, torto * h * .4), chao + h * copa * .5, z]); topo = np.array([tx, y0, z])
        t = np.linspace(0, 1, 9)[:, None]; topo[1] = chao + h * (copa + .72 * (1 - copa)); tr = (1 - t) ** 2 * base + 2 * t * (1 - t) * meio + t * t * topo; self.galho(tr, h * .017, h * .005, casca)
        a = r.uniform(0, 6.28, g); q = np.sqrt(r.random(g)) * .85; hy = chao + h * (copa + (1 - copa) * r.uniform(.02, 1, g) * (1 - .35 * q))
        for i in range(g):                                                    # cada ramo sai do tronco numa altura e sobe até o seu gomo
            z_ = np.interp(hy[i] - h * r.uniform(.05, .16), tr[:, 1], np.arange(9)); k = min(7, int(z_)); b = tr[k] + (tr[k + 1] - tr[k]) * (z_ - k); p = np.array([b[0] + R * q[i] * np.cos(a[i]), hy[i], z + R * q[i] * np.sin(a[i])])
            self.galho([b, b * .5 + p * .5 - [0, h * .015, 0], p], h * .0055, h * .0018, casca, False); self.massa(*p, R * r.uniform(.22, .44), mat, achata, cheio, claro=claro + r.normal(0, .05))

    def palmeira(self, x, z, h, L, mat, casca, chao=0., folhas=15, torto=.05, claro=0.):
        """Açaí, buriti, coqueiro: estipe fino e palmas em arco, com folíolos caídos."""
        r = self.r; tx = x + r.normal(0, torto * h); t = np.linspace(0, 1, 8)[:, None]; topo = np.array([tx, chao + h, z]); self.galho(np.array([x, chao, z]) * (1 - t) + topo * t + np.array([r.normal(0, .03 * h), 0, 0]) * np.sin(np.pi * t), L * .035, L * .022, casca); P, N, A, S = [], [], [], []
        for k in range(folhas):
            a = k * 2.4 + r.normal(0, .2); e = r.uniform(-.1, 1.15); l = L * r.uniform(.75, 1.1); d = np.array([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]); s = np.linspace(.03, 1, 26)[:, None]; q = topo + d * l * s + np.array([0, -.62 * l, 0]) * s ** 2.1; self.galho(q[::3], L * .008, L * .003, mat, False)
            for lado in (-1, 1):
                per = np.cross(d, [0, 1, 0]); per /= np.linalg.norm(per) + 1e-6; m = l * .30 * np.sin(np.pi * (.10 + .84 * (1 - s))); v = (per * lado * .75 + d * .55 + np.array([0, -.55, 0])); v = v / np.linalg.norm(v)
                for w in (.3, .75): P.append(q + v * m * w); S.append(m[:, 0] * .30); A.append(np.arctan2(-v[1], v[0] + 1e-6) + r.normal(0, .08, len(q))); N.append(np.tile([.3 * lado * per[0], .8, -.4], (len(q), 1)))
        n = np.concatenate(N); n = n + r.normal(0, .25, n.shape); n /= np.linalg.norm(n, axis=1)[:, None]; self.tufos(np.concatenate(P), np.concatenate(S), n, mat, .14, np.concatenate(A), claro); self.E.append(np.array([[*topo, L * .35]]))

    # ---------- olhar ----------
    def _ve(self, sy):
        c = self.c; D = np.full((c.h, c.w), 1e9, "f4"); I = np.full((c.h, c.w), -1, "i4"); U = np.zeros((c.h, c.w), "f4"); T, G = self._T.copy(), self._G.copy()
        T[:, 1] = T[:, 1] - sy * self.olho; G[:, 1] -= sy * self.olho; G[:, 5] -= sy * self.olho
        _tufos(D, I, U, T, self.f, self.cx, self.cy, float(sy), 1.); _galhos(D, I, U, G, len(T), self.f, self.cx, self.cy, float(sy), 1.); return D, I, U

    def _no_sol(self, x, y, z, folga=.5, macio=1.):
        a, b, l, ox, oy, k = self._m; o = 0
        for i, (e, g) in enumerate(((0, 0), (1, .3), (-.4, 1), (-1, -.4), (.4, -1))):
            u = np.clip(((x * a[0] + y * a[1] + z * a[2] - ox) * k + e * macio * 1.6).astype(int), 0, self.M.shape[1] - 1); v = np.clip(((x * b[0] + y * b[1] + z * b[2] - oy) * k + g * macio * 1.6).astype(int), 0, self.M.shape[0] - 1); o = o + (self.M[v, u] < x * l[0] + y * l[1] + z * l[2] + folga)
        return o / 5.

    def _cor(self, D, I, U, sy):
        """Luz: sol direto, sol que atravessa a folha, céu por cima e escuro por dentro."""
        c = self.c; X, Y = (np.arange(c.w) - self.cx)[None] / self.f, (self.cy - np.arange(c.h))[:, None] / self.f; m = I >= 0; i = I[m]; z = D[m]; nT = len(self._T); t = i < nT; k = np.where(t, i, 0); g = np.where(t, 0, i - nT)
        x, y = np.broadcast_to(X, I.shape)[m] * z, np.broadcast_to(Y, I.shape)[m] * z * sy + self.olho; y = np.where(sy < 0, self._T[k, 1] * t + (1 - t) * np.abs(y - 2 * self.olho), y)
        u = U[m]; n = np.where(t[:, None], self._T[k, 6:9], np.column_stack([u, .15 + 0 * u, -np.sqrt(np.maximum(0, 1 - u * u))])); mat = np.where(t, self._T[k, 9], self._G[g, 8]).astype(int); s = self._no_sol(x, y, z); nl = n @ self.l
        lz = np.where(t, .20 + .16 * n[:, 1] + s * (.34 + .30 * np.maximum(0, nl) + .16 * np.maximum(0, -nl)) + self._T[k, 11] + .05 * u, .16 + s * (.18 + .55 * np.maximum(0, nl + .25)) + .10 * u * np.sign(self.l[0]))
        o = np.zeros((*I.shape, 3), "f4"); q = np.empty((len(z), 3))
        for a in np.unique(mat): w = mat == a; q[w] = c.rampa(np.clip(lz[w], 0, 1), self.tons[a])
        o[m] = q; L = np.zeros(I.shape, "f4"); L[m] = lz; O = np.zeros(I.shape, "i4"); O[m] = np.where(t, self._T[k, 10], self._G[g, 9]).astype(int) + 10; return o, L, O

    def olha(self, ceu, agua=None, chao=("escuro", "sombra"), fundo_agua="escuro", nevoa=("sombra", "luz"), densidade=.010, raios=.8, onda=1., alcance=170., bruma=.5):
        """Junta tudo. ceu: guia (h, w, 3). agua(x, z): máscara booleana do que é água, no chão y = 0.

        Devolve ref, longe (distância em metros), id de cada coisa e um dicionário com agua, sol, borda."""
        c = self.c; self._T = np.concatenate(self.T) if self.T else np.zeros((1, 12), "f4"); self._G = np.concatenate(self.G) if self.G else np.zeros((1, 10), "f4"); E = np.concatenate(self.E).astype("f8") if self.E else np.zeros((1, 4)); l = self.l
        a = np.cross([0, 1, 0], l); a /= np.linalg.norm(a); b = np.cross(l, a); u, v = E[:, :3] @ a, E[:, :3] @ b; ox, oy = u.min() - 3, v.min() - 3; k = min(8., 3000 / max(np.ptp(u) + 6, np.ptp(v) + 6)); self.M = np.full((int((np.ptp(v) + 6) * k), int((np.ptp(u) + 6) * k)), -1e9, "f4"); self._m = (a, b, l, ox, oy, k); _sombras(self.M, E, a, b, l, ox, oy, k)
        X, Y = (np.arange(c.w) - self.cx)[None] / self.f + 0 * c.Y, (self.cy - np.arange(c.h))[:, None] / self.f + 0 * c.X; D, I, U = self._ve(1); C, L, O = self._cor(D, I, U, 1); vazio = I < 0; ref = np.where(vazio[..., None], ceu, C)
        zc = np.where(Y < -1e-4, -self.olho / np.minimum(Y, -1e-4), 1e9); solo = zc < np.minimum(D, 4000); xc = X * zc; molhado = np.zeros_like(solo) if agua is None else solo & agua(xc, zc); sc = self._no_sol(np.where(solo, xc, 0), 0 * xc, np.where(solo, zc, 1), .5, 2)
        q = c.ruido(.03, 4, 71, (3, 1)); ref = np.where((solo & ~molhado)[..., None], c.rampa(np.clip(.15 + .5 * (q - .3) + .45 * sc, 0, 1), chao), ref); Z = np.where(solo, zc, np.where(vazio, 1e4, D)); O = np.where(solo, np.where(molhado, 1, 2), O)
        nv = lambda Z_: (1 - np.exp(-densidade * np.minimum(Z_, 900)))
        S = np.zeros_like(Z)
        if raios:
            p = 4; S = _raios(X[::p, ::p].copy(), Y[::p, ::p].copy(), np.minimum(Z, 1e4)[::p, ::p].astype("f8"), self.M, a, b, l, ox, oy, k, self.olho, 44, 22., alcance); from oleo import amplia
            S = amplia(borra(S, 2).astype("f4"), c.w, c.h)
        co = (X * l[0] + Y * l[1] + l[2]) / np.sqrt(X * X + Y * Y + 1); halo = np.clip(co, 0, 1) ** 6; cor_nev = c.rampa(np.clip(.15 + .85 * halo, 0, 1), nevoa)
        baixo = np.exp(-np.maximum(0, Y * np.minimum(Z, 900) + self.olho) / 7.) * bruma
        ceu_ = lambda R, Z_, m, bx: R + (cor_nev - R) * (m * np.clip(nv(Z_) * (.75 + .9 * bx), 0, .97))[..., None]
        if agua is not None:                                                  # o reflexo é a cena de cabeça para baixo, quebrada pela ondulação
            Di, Ii, Ui = self._ve(-1); Ci, _, _ = self._cor(Di, Ii, Ui, -1); hy = int(round(2 * self.cy)); lin = np.clip(hy - np.arange(c.h), 0, c.h - 1); Cr = np.where((Ii < 0)[..., None], ceu[lin], Ci); Cr = ceu_(Cr, np.where(Ii < 0, 1, Di), Ii >= 0, .4 * np.ones_like(Z))
            zz = np.where(molhado, zc, 50.); o1 = _onda(xc, zz, 1.) + .6 * _onda(xc * 1.9 + 7, zz * 2.3, 2.); amp = onda * self.f * .010 * np.clip(9 / zz, .02, 1) ** .5; ii = np.clip((np.arange(c.h)[:, None] + amp * o1 * 1.9).astype(int), 0, c.h - 1); jj = np.clip((np.arange(c.w)[None] + amp * .35 * _onda(xc + 31, zz * 1.4, 3.)).astype(int), 0, c.w - 1)
            R = Cr[ii, jj]; fr = np.clip(.62 + .38 * np.exp(-np.abs(Y) / .20), 0, 1)[..., None]; R = c.c(fundo_agua) * (1 - fr) + R * fr * .94; ref = np.where(molhado[..., None], R, ref)
        ref = ceu_(ref, Z, np.where(molhado, np.clip((Z - 18) / 90, 0, 1), Z < 5e3), baixo)
        if raios: ref = ref + (c.c(nevoa[-1]) - ref) * np.clip(raios * S * (.12 + 1.6 * halo ** 1.5), 0, .85)[..., None]
        return np.clip(ref, 0, 1).astype("f4"), Z, O, dict(agua=molhado, luz=L, raios=S, halo=halo, x=xc)


def _onda(x, z, s):
    """Ondulação miúda em metros, comprida no sentido de quem olha."""
    s = float(s); return .5 * np.sin(z * 5.1 / s + 1.3 * np.sin(x * .55 + s) + x * .35) + .3 * np.sin(z * 9.7 / s - x * 1.1 + 2.1 * np.sin(x * .9 + z * .3)) + .2 * np.sin(z * 2.3 + x * .8 + 4 * s)
