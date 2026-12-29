"""Maquete 3D: traça raios contra cápsulas (bichos, gente, mastro), triângulos (casco, vela, tenda)
e um terreno em grade. Serve só de guia de luz, sombra e perspectiva para o pincel.

Eixos: x para a direita, y para cima, z para longe. A câmera olha para +z, com deslocamento de lente."""
import numpy as np
from numba import njit, prange


@njit(cache=True, fastmath=True)
def _sdf(px, py, pz, K, a, b, k):
    d, mt, melhor = 1e9, 0., 1e9
    for i in range(a, b):
        ax, ay, az, ra, bx, by, bz, rb = K[i, 0], K[i, 1], K[i, 2], K[i, 3], K[i, 4], K[i, 5], K[i, 6], K[i, 7]
        vx, vy, vz = bx - ax, by - ay, bz - az
        qx, qy, qz = px - ax, py - ay, pz - az
        t = (qx * vx + qy * vy + qz * vz) / (vx * vx + vy * vy + vz * vz + 1e-9)
        t = min(1., max(0., t))
        x = qx - vx * t; y = qy - vy * t; z = qz - vz * t
        e = np.sqrt(x * x + y * y + z * z) - ra - (rb - ra) * t
        if e < melhor:
            melhor, mt = e, K[i, 8]
        h = max(k - abs(d - e), 0.) / k
        d = min(d, e) - h * h * k * .25
    return d, mt


@njit(cache=True, fastmath=True)
def _alt(x, z, T, tx, tz, tc):
    u, v = (x - tx) / tc, (z - tz) / tc
    H, W = T.shape
    u = min(W - 1.001, max(0., u)); v = min(H - 1.001, max(0., v))
    i, j = int(v), int(u)
    f, g = v - i, u - j
    return (T[i, j] * (1 - g) + T[i, j + 1] * g) * (1 - f) + (T[i + 1, j] * (1 - g) + T[i + 1, j + 1] * g) * f


@njit(cache=True, fastmath=True)
def _raio(ox, oy, oz, dx, dy, dz, tmax, K, gk, tri, nor, gt, T, tx, tz, tc, sombra):
    """Devolve t, normal, material, grupo, u, v. gk/gt: centro, raio, início, fim, k|material."""
    best, nx, ny, nz, mt, gr, uu, vv = tmax, 0., 0., 0., -1., -1., 0., 0.
    for g in range(len(gt)):
        cx, cy, cz = gt[g, 0] - ox, gt[g, 1] - oy, gt[g, 2] - oz
        b = cx * dx + cy * dy + cz * dz
        if cx * cx + cy * cy + cz * cz - b * b > gt[g, 3] ** 2 or b < -gt[g, 3]:
            continue
        for i in range(int(gt[g, 4]), int(gt[g, 5])):
            a0, a1, a2 = tri[i, 0], tri[i, 1], tri[i, 2]
            e1x, e1y, e1z = a1[0] - a0[0], a1[1] - a0[1], a1[2] - a0[2]
            e2x, e2y, e2z = a2[0] - a0[0], a2[1] - a0[1], a2[2] - a0[2]
            hx, hy, hz = dy * e2z - dz * e2y, dz * e2x - dx * e2z, dx * e2y - dy * e2x
            de = e1x * hx + e1y * hy + e1z * hz
            if abs(de) < 1e-10:
                continue
            f = 1 / de
            sx, sy, sz = ox - a0[0], oy - a0[1], oz - a0[2]
            u = f * (sx * hx + sy * hy + sz * hz)
            if u < 0 or u > 1:
                continue
            qx, qy, qz = sy * e1z - sz * e1y, sz * e1x - sx * e1z, sx * e1y - sy * e1x
            v = f * (dx * qx + dy * qy + dz * qz)
            if v < 0 or u + v > 1:
                continue
            t = f * (e2x * qx + e2y * qy + e2z * qz)
            if t > 1e-3 and t < best:
                best = t
                if sombra:
                    return best, 0., 0., 0., 1., 1., 0., 0.
                w = 1 - u - v
                n0, n1, n2 = nor[i, 0], nor[i, 1], nor[i, 2]
                nx = n0[0] * w + n1[0] * u + n2[0] * v; ny = n0[1] * w + n1[1] * u + n2[1] * v; nz = n0[2] * w + n1[2] * u + n2[2] * v
                uu = n0[3] * w + n1[3] * u + n2[3] * v; vv = n0[4] * w + n1[4] * u + n2[4] * v
                mt, gr = gt[g, 6], 1000. + g
    for g in range(len(gk)):
        cx, cy, cz, R = gk[g, 0] - ox, gk[g, 1] - oy, gk[g, 2] - oz, gk[g, 3]
        b = cx * dx + cy * dy + cz * dz
        q = R * R - (cx * cx + cy * cy + cz * cz - b * b)
        if q < 0:
            continue
        q = np.sqrt(q)
        t, fim = max(2e-3, b - q), min(best, b + q)
        a, z, k = int(gk[g, 4]), int(gk[g, 5]), gk[g, 6]
        for _ in range(110):
            if t > fim:
                break
            d, m = _sdf(ox + dx * t, oy + dy * t, oz + dz * t, K, a, z, k)
            if d < 1e-3 + 2e-4 * t:
                if sombra:
                    return t, 0., 0., 0., 1., 1., 0., 0.
                best, mt, gr = t, m, float(g)
                X, Y, Z, e = ox + dx * t, oy + dy * t, oz + dz * t, 4e-3
                nx = _sdf(X + e, Y, Z, K, a, z, k)[0] - _sdf(X - e, Y, Z, K, a, z, k)[0]
                ny = _sdf(X, Y + e, Z, K, a, z, k)[0] - _sdf(X, Y - e, Z, K, a, z, k)[0]
                nz = _sdf(X, Y, Z + e, K, a, z, k)[0] - _sdf(X, Y, Z - e, K, a, z, k)[0]
                break
            t += d * .85
    if T.shape[0] > 2:
        t = .05 if not sombra else .1
        ant = t
        for _ in range(420):
            if t > best:
                break
            y = oy + dy * t
            d = y - _alt(ox + dx * t, oz + dz * t, T, tx, tz, tc)
            if d < 0:
                lo, hi = ant, t
                for _ in range(12):
                    m = .5 * (lo + hi)
                    if oy + dy * m < _alt(ox + dx * m, oz + dz * m, T, tx, tz, tc): hi = m
                    else: lo = m
                t = hi
                if t < best:
                    best = t
                    if sombra:
                        return best, 0., 0., 0., 1., 1., 0., 0.
                    X, Z = ox + dx * t, oz + dz * t
                    e = max(tc, t * .002)
                    nx = _alt(X - e, Z, T, tx, tz, tc) - _alt(X + e, Z, T, tx, tz, tc)
                    nz = _alt(X, Z - e, T, tx, tz, tc) - _alt(X, Z + e, T, tx, tz, tc)
                    ny = 2 * e
                    mt, gr = 0., -2.
                break
            ant = t
            t += max(.45 * d, .004 * t + .01)
    m = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-12
    return best, nx / m, ny / m, nz / m, mt, gr, uu, vv


@njit(cache=True, parallel=True, fastmath=True)
def _tracar(O, D, tmax, K, gk, tri, nor, gt, T, tx, tz, tc, R):
    for i in prange(len(D)):
        r = _raio(O[i, 0], O[i, 1], O[i, 2], D[i, 0], D[i, 1], D[i, 2], tmax, K, gk, tri, nor, gt, T, tx, tz, tc, False)
        for k in range(8):
            R[i, k] = r[k]


@njit(cache=True, parallel=True, fastmath=True)
def _sombras(P, N, S, abre, ns, tmax, K, gk, tri, nor, gt, T, tx, tz, tc, R):
    """Fração da luz que chega; vários raios abertos dão sombra macia."""
    for i in prange(len(P)):
        v = 0.
        for s in range(ns):
            a = 2.4 * s + (i % 17) * .37
            r = abre * np.sqrt((s + .5) / ns)
            dx, dy, dz = S[0] + r * np.cos(a), S[1] + r * np.sin(a), S[2] + r * np.sin(a * 1.7 + 1)
            m = np.sqrt(dx * dx + dy * dy + dz * dz)
            q = _raio(P[i, 0] + N[i, 0] * .02, P[i, 1] + N[i, 1] * .02, P[i, 2] + N[i, 2] * .02, dx / m, dy / m, dz / m,
                      tmax, K, gk, tri, nor, gt, T, tx, tz, tc, True)
            v += 1. if q[4] < 0 else 0.
        R[i] = v / ns


class Maquete:
    def __init__(self):
        self.K, self.gk, self.tri, self.nor, self.gt = [], [], [], [], []
        self.T, self.t0 = np.zeros((2, 2)), (0., 0., 1.)

    def capsulas(self, lista, onde=(0, 0, 0), giro=0., esc=1., k=.06):
        """lista: (a, ra, b, rb, material). Gira em torno de y e apoia em `onde`."""
        c, s = np.cos(giro), np.sin(giro)
        f = lambda p: np.array([p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c]) * esc + onde
        i = len(self.K); P = []
        for a, ra, b, rb, m in lista:
            a, b = f(a), f(b); self.K.append([*a, ra * esc, *b, rb * esc, m]); P += [(a, ra * esc), (b, rb * esc)]
        X = np.array([p for p, _ in P]); ce = (X.min(0) + X.max(0)) / 2
        R = max(np.linalg.norm(p - ce) + r for p, r in P) + .02 * esc
        self.gk.append([*ce, R, i, len(self.K), k * esc])
        return len(self.gk) - 1

    def malha(self, V, mat, dois=False):
        """V: grade (n, m, 3) de pontos. Normais suaves; uv de 0 a 1."""
        n, m, _ = V.shape
        du, dv = np.gradient(V, axis=1), np.gradient(V, axis=0)
        N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-12
        v, u = np.mgrid[0:1:n * 1j, 0:1:m * 1j]
        Q = np.dstack([N, u, v]); i = len(self.tri)
        for a in range(n - 1):
            for b in range(m - 1):
                for t in (((a, b), (a, b + 1), (a + 1, b)), ((a + 1, b), (a, b + 1), (a + 1, b + 1))):
                    self.tri.append([V[p] for p in t]); self.nor.append([Q[p] for p in t])
        X = V.reshape(-1, 3); ce = (X.min(0) + X.max(0)) / 2
        self.gt.append([*ce, np.linalg.norm(X - ce, axis=1).max() + 1e-3, i, len(self.tri), mat])
        return 1000 + len(self.gt) - 1

    def terreno(self, T, x0, z0, cel):
        self.T, self.t0 = np.ascontiguousarray(T, "f8"), (float(x0), float(z0), float(cel))

    def _d(self):
        f = lambda a, s: np.array(a, "f8") if len(a) else np.zeros(s)
        return (f(self.K, (0, 9)), f(self.gk, (0, 7)), f(self.tri, (0, 3, 3)), f(self.nor, (0, 3, 5)), f(self.gt, (0, 7)), self.T, *self.t0)

    def tracar(self, O, D, tmax=1e5):
        s = D.shape[:-1]; D = D.reshape(-1, 3).astype("f8"); O = np.ascontiguousarray(np.broadcast_to(O, D.shape)).astype("f8")
        R = np.empty((len(D), 8)); _tracar(O, D, tmax, *self._d(), R)
        return R.reshape(*s, 8)

    def sombra(self, P, N, S, abre=.03, ns=4, tmax=1e4):
        s = P.shape[:-1]; S = np.array(S, "f8"); S /= np.linalg.norm(S)
        R = np.empty(int(np.prod(s))); _sombras(P.reshape(-1, 3).astype("f8"), N.reshape(-1, 3).astype("f8"), S, abre, ns, tmax, *self._d(), R)
        return R.reshape(s)


def camera(w, h, cx, cy, f):
    """Raios por pixel. cx, cy: ponto de fuga em fração da tela; f: distância focal em larguras."""
    y, x = np.mgrid[0:h, 0:w] + .5
    D = np.dstack([(x - cx * w) / (f * w), (cy * h - y) / (f * w), np.ones((h, w))])
    return D / np.linalg.norm(D, axis=2, keepdims=True)


def na_tela(p, cam, w, h, cx, cy, f):
    p = np.asarray(p, float) - cam
    return np.array([cx * w + f * w * p[..., 0] / p[..., 2], cy * h - f * w * p[..., 1] / p[..., 2]]).T


def rumo(D, T):
    """Ângulo na tela de uma tangente 3D T vista pelo raio D."""
    dz = np.maximum(D[..., 2], 1e-6)
    return np.arctan2(-(T[..., 1] - D[..., 1] / dz * T[..., 2]), T[..., 0] - D[..., 0] / dz * T[..., 2])


# --- moldes: gente e bichos, em metros, virados para +z. Materiais: ver cada cena ---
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


def facetas(n, p, tam, forca=.55, semente=0):
    """Quebra a normal em planos, como pedra lascada: cada lasca tem a sua inclinação."""
    r = np.random.default_rng(semente); G = r.normal(size=(64, 3)); L = r.random((64, 3))
    q = p / tam; c = np.floor(q); best = np.full(len(p), 9.); k = np.zeros(len(p), int)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                v = c + (dx, dy, dz); i = ((v @ np.array([7, 157, 113])).astype(int)) % 64
                d = ((v + L[i] - q) ** 2).sum(1); m = d < best; best[m] = d[m]; k[m] = i[m]
    n = n + G[k] * forca; return n / np.linalg.norm(n, axis=1, keepdims=True)


def guarda(f, arquivo, chave):
    """Guarda o resultado da maquete enquanto o código dela (chave) não muda; acelera os estudos."""
    import hashlib, os, pathlib, tempfile
    c = hashlib.md5((chave + pathlib.Path(__file__).read_text()).encode()).hexdigest()[:12]
    p = os.path.join(tempfile.gettempdir(), f"maquete-{arquivo}-{c}.npz")
    if not os.path.exists(p):
        np.savez(p, **f())
    return dict(np.load(p))
