"""Maquete 3D opcional: traça raios contra cápsulas, malhas e um terreno em grade.

Serve só de guia de perspectiva, volume e sombra para o pincel: o que se vê no quadro é tinta.
Eixos: x para a direita, y para cima, z para longe. A câmera olha para +z, com deslocamento de lente (cy)."""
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

    def malha(self, V, mat):
        """V: grade (n, m, 3) de pontos. Normais suaves; uv de 0 a 1."""
        n, m, _ = V.shape
        du, dv = np.gradient(V, axis=1), np.gradient(V, axis=0)
        N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-12
        v, u = np.mgrid[0:1:n * 1j, 0:1:m * 1j]
        Q = np.dstack([N, u, v]); g0 = len(self.gt)
        for a0 in range(0, n - 1, 6):                              # em blocos de 6 x 6: o raio só testa os blocos por onde passa
            for b0 in range(0, m - 1, 6):
                i = len(self.tri); a1, b1 = min(n - 1, a0 + 6), min(m - 1, b0 + 6)
                for a in range(a0, a1):
                    for b in range(b0, b1):
                        for t in (((a, b), (a, b + 1), (a + 1, b)), ((a + 1, b), (a, b + 1), (a + 1, b + 1))):
                            self.tri.append([V[p] for p in t]); self.nor.append([Q[p] for p in t])
                X = V[a0:a1 + 1, b0:b1 + 1].reshape(-1, 3); ce = (X.min(0) + X.max(0)) / 2
                self.gt.append([*ce, np.linalg.norm(X - ce, axis=1).max() + 1e-3, i, len(self.tri), mat])
        return 1000 + g0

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
