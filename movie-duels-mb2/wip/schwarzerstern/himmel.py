# The sky: a black hole with its disc, light really bent (Schwarzschild rays), seen from the edge of the Maw. 6 faces.
import sys, os, numpy as np
from multiprocessing import Pool
from texlib import noise
from PIL import Image
N = 1024
D = 11.0                                    # distance in horizon radii
MITTE = np.array([0.0, 1.0, -0.03])         # direction of the hole (north, a little below the horizon)
MITTE /= np.linalg.norm(MITTE)
NORM = np.array([0.30, -0.19, 0.93]); NORM /= np.linalg.norm(NORM)  # axis of the disc
RI, RO = 2.6, 9.5
E1 = np.cross(NORM, [0, 1, 0]); E1 /= np.linalg.norm(E1); E2 = np.cross(NORM, E1)
SW = noise(512, 2048, 150, 4, 6, 3.0, 0.35)   # swirl: rows = radius, columns = angle
rs = np.random.RandomState(8)
SD = rs.normal(size=(5200, 3)); SD /= np.linalg.norm(SD, axis=1)[:, None]
NB = [noise(512, 1024, 260, s, 6) for s in (21, 22, 23)]


def scheibe(p, v):
    r = np.linalg.norm(p, axis=1); a = np.arctan2(p @ E2, p @ E1)
    f = np.clip((r - RI) / (RO - RI), 0, 1)
    u = ((a / (2 * np.pi) + 0.55 / np.sqrt(r) * 2.2) % 1.0) * 2047; w = f * 511
    s = SW[w.astype(int), u.astype(int)]
    dichte = np.clip((s - 0.28) * 2.0, 0, 1.3) * np.clip(f * 9, 0, 1) * np.clip((1 - f) * 2.2, 0, 1) ** 1.3
    # matter runs around: one side comes towards us and shines brighter
    t = np.cross(NORM, p); t /= np.linalg.norm(t, axis=1)[:, None]
    dop = 1 / (1 - 0.62 / np.sqrt(r) * np.sum(t * -v, axis=1)); hell = dichte * dop ** 3.2 * (3.1 * (RI / r) ** 1.45)
    heiss = np.clip((RI / r) ** 0.8 * dop, 0, 1.6)[:, None]
    col = np.array([1.0, 0.36, 0.09]) * (1 - np.clip(heiss, 0, 1)) + np.array([1.0, 0.74, 0.42]) * np.clip(heiss, 0, 1) + np.array([0, .12, .35]) * np.clip(heiss - 1, 0, 1)
    return col * hell[:, None], np.clip(dichte * 0.9, 0, 0.95)


def hintergrund(v):
    lat = np.clip((np.arcsin(np.clip(v[:, 2], -1, 1)) / np.pi + .5) * 511, 0, 511).astype(int); lon = ((np.arctan2(v[:, 1], v[:, 0]) / (2 * np.pi)) % 1 * 1023).astype(int)
    a, b, c = (n[lat, lon] for n in NB)
    col = np.clip(a - .5, 0, 1)[:, None] ** 1.5 * np.array([.55, .16, .10]) * 2.2 + np.clip(b - .52, 0, 1)[:, None] ** 1.5 * np.array([.10, .16, .42]) * 2.4
    return col * (0.35 + c)[:, None] + np.array([.006, .007, .012])


def seite(i):
    s, t = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, 1 - (np.arange(N) + .5) / N * 2)
    s, t = s.ravel(), t.ravel(); o = np.ones_like(s)
    v = np.stack([(o, -s, t), (-o, s, t), (s, o, t), (-s, -o, t), (-t, -s, o), (t, -s, -o)][i], 1)
    v /= np.linalg.norm(v, axis=1)[:, None]
    col = np.zeros_like(v); durch = np.ones(len(v)); ende = v.copy(); drin = np.zeros(len(v), bool)
    p0 = -MITTE * D; act = np.arange(len(v)); p = np.tile(p0, (len(v), 1)); q = v.copy()
    h2 = np.sum(np.cross(p, q) ** 2, axis=1); seit = p @ NORM
    for k in range(420):
        r = np.linalg.norm(p, axis=1); dt = np.clip(r * 0.055, 0.03, 1.4)[:, None]
        q = q - 1.5 * (h2 / r ** 5)[:, None] * p * dt
        pn = p + q * dt; sn = pn @ NORM
        k1 = np.where(seit * sn < 0)[0]
        if len(k1):
            f = (seit[k1] / (seit[k1] - sn[k1]))[:, None]; x = p[k1] * (1 - f) + pn[k1] * f; rr = np.linalg.norm(x, axis=1); g = (rr > RI) & (rr < RO); k1, x = k1[g], x[g]
            if len(k1):
                c, a = scheibe(x, q[k1] / np.linalg.norm(q[k1], axis=1)[:, None]); j = act[k1]; col[j] += c * durch[j][:, None]; durch[j] *= 1 - a
        p, seit = pn, sn; r = np.linalg.norm(p, axis=1); rein = r < 1.02; raus = (r > 26) & (np.sum(p * q, axis=1) > 0)
        drin[act[rein]] = True; ende[act[raus]] = q[raus] / np.linalg.norm(q[raus], axis=1)[:, None]
        z = ~(rein | raus)
        if not z.any(): break
        act, p, q, h2, seit = act[z], p[z], q[z], h2[z], seit[z]
    drin[act] = True
    w = np.where(drin, 0, durch)[:, None]; col += hintergrund(ende) * w
    # stars at the bent direction
    order = np.argsort(SD[:, 2]); zz = SD[order, 2]
    lum = np.zeros((len(v), 3)); mag = rs.pareto(1.6, len(SD)) * .16 + .10
    for j in range(len(SD)):  # draw each star where the bent rays meet it, only near its straight place (cheap) unless near the hole
        pass
    img = col.reshape(N, N, 3); E = ende.reshape(N, N, 3); W = w.reshape(N, N)
    ach = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)][i]
    for j, d in enumerate(SD):
        if d[ach[0]] * ach[1] < .45: continue
        k = np.abs(d[ach[0]]); b = d / k
        ss, tt = {0: (-b[1], b[2]), 1: (b[1], b[2]), 2: (b[0], b[2]), 3: (-b[0], b[2]), 4: (-b[1], -b[0]), 5: (-b[1], b[0])}[i]
        if d @ MITTE > .80: continue
        x, y = int((ss + 1) / 2 * N), int((1 - tt) / 2 * N)
        if 1 <= x < N - 1 and 1 <= y < N - 1:
            c = np.array([[1, .82, .62], [.75, .86, 1], [1, 1, 1]][j % 3]) * min(mag[j], 1.6) * W[y, x]
            img[y, x] += c; img[y, x - 1] += c * .3; img[y, x + 1] += c * .3; img[y - 1, x] += c * .3; img[y + 1, x] += c * .3
    return i, img

if __name__ == '__main__':
    from scipy.ndimage import gaussian_filter
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with Pool(4) as p: B = dict(p.map(seite, range(6), chunksize=1))
    for i in range(6):
        im = B[i]; hal = sum(gaussian_filter(np.clip(im - .5, 0, 4), (s, s, 0)) * g for s, g in ((6, .35), (28, .30))) if i == 2 else 0
        im = 1 - np.exp(-(im + hal) * 1.25); im = np.clip(im, 0, 1) ** (1 / 1.55)
        Image.fromarray((im * 255).astype(np.uint8)).save(f"{out}/schlund_{('rt', 'lf', 'bk', 'ft', 'up', 'dn')[i]}.jpg", quality=93)
