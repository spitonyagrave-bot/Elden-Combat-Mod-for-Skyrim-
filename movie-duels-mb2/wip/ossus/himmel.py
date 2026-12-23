# The sky over Ossus: low red sun behind dust, burnt mountains, and the bright rags of the ten stars that burned the world. python3 himmel.py OUTDIR
import sys, os, numpy as np
from multiprocessing import Pool
from texlib import noise
from PIL import Image
N = 1024
SONNE = np.array([np.cos(np.radians(238)) * np.cos(np.radians(34)), np.sin(np.radians(238)) * np.cos(np.radians(34)), np.sin(np.radians(34))])
A, B_, C_ = (noise(1024, 2048, c, s, 7, 2, 1) for c, s in ((420, 31), (260, 32), (150, 33)))
G = [noise(4, 4096, c, s, 6, 1, .1)[0] for c, s in ((520, 41), (300, 42), (170, 43))]
rs = np.random.RandomState(8); SD = rs.normal(size=(2600, 3)); SD /= np.linalg.norm(SD, axis=1)[:, None]; MAG = np.minimum(rs.pareto(1.7, len(SD)) * .2 + .12, 1.4)

def seite(i):
    s, t = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, 1 - (np.arange(N) + .5) / N * 2); o = np.ones_like(s)
    v = np.stack([(o, -s, t), (-o, s, t), (s, o, t), (-s, -o, t), (-t, -s, o), (t, -s, -o)][i], -1); v = v / np.linalg.norm(v, axis=-1)[..., None]
    h = np.degrees(np.arcsin(v[..., 2])); lon = (np.arctan2(v[..., 1], v[..., 0]) / (2 * np.pi)) % 1
    f = lambda T: T[((v[..., 1] / (1 + np.abs(v[..., 2])) * .5 + .5) * 1023).astype(int), ((v[..., 0] / (1 + np.abs(v[..., 2])) * .5 + .5) * 2047).astype(int)]
    a, b, c = f(A), f(B_), f(C_); u = np.clip(h / 90, 0, 1)[..., None]
    col = np.array((.62, .30, .15)) * (1 - u) ** 5 + np.array((.20, .10, .10)) * (1 - u) ** 1.6 + np.array((.030, .028, .055))
    fil = np.clip(1 - np.abs(b - .5) * 11, 0, 1) ** 2 * np.clip(a * 2 - .72, 0, 1); hoch = np.clip((h - 8) / 26, 0, 1)
    col += (fil * hoch)[..., None] * np.array((.72, .34, .46)) + (np.clip(a - .52, 0, 1) * hoch * 1.7)[..., None] * np.array((.20, .34, .62)) + (np.clip(c * a - .3, 0, 1) * hoch)[..., None] * np.array((.7, .4, .3))
    q = np.clip(v @ SONNE, -1, 1); w = np.degrees(np.arccos(q)); col += np.exp(-(w / 11) ** 2)[..., None] * np.array((1.0, .44, .16)) * .9 + np.exp(-(w / 34) ** 2)[..., None] * np.array((.42, .16, .07)) + np.clip((2.1 - w) * 3, 0, 1)[..., None] * np.array((2.2, 1.5, .9))
    band = np.clip(1 - np.abs(h - 9 - 7 * (a - .5)) / 7, 0, 1) * np.clip(c * 1.8 - .6, 0, 1); col = col * (1 - .5 * band[..., None]) + np.array((.42, .20, .11)) * .5 * band[..., None]
    ach = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)][i]
    for j, d in enumerate(SD):
        if d[ach[0]] * ach[1] < .45 or d[2] < .22: continue
        k = abs(d[ach[0]]); e = d / k; ss, tt = {0: (-e[1], e[2]), 1: (e[1], e[2]), 2: (e[0], e[2]), 3: (-e[0], e[2]), 4: (-e[1], -e[0]), 5: (-e[1], e[0])}[i]
        x, y = int((ss + 1) / 2 * N), int((1 - tt) / 2 * N)
        if 1 <= x < N - 1 and 1 <= y < N - 1:
            m = MAG[j] * min(1, d[2] * 2) * np.array([[1, .8, .6], [.75, .86, 1], [1, 1, 1]][j % 3]); col[y, x] += m; col[y, x - 1] += m * .3; col[y, x + 1] += m * .3; col[y - 1, x] += m * .3; col[y + 1, x] += m * .3
    for k, (amp, off, z) in enumerate(((13, .8, (.33, .17, .12)), (10, -.4, (.17, .09, .075)), (7.5, -1.6, (.065, .038, .036)))):   # three ridges, the near one darkest
        g = G[k][(lon * 4095).astype(int)]; g2 = G[2 - k][((lon * 3 + .3 * k) % 1 * 4095).astype(int)]; kante = (np.abs(g - .5) * 2 * .7 + g2 * .3) * amp + off - 1.5
        m = np.clip((kante - h) * 5, 0, 1)[..., None]; hell = .75 + .5 * f(C_)[..., None]; col = col * (1 - m) + np.array(z) * hell * m
    col = 1 - np.exp(-np.clip(col, 0, 9) * 1.5); return i, (np.clip(col, 0, 1) ** (1 / 1.35) * 255).astype(np.uint8)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with Pool(4) as p:
        for i, im in p.imap(seite, range(6)): Image.fromarray(im).save(f"{out}/ossus_{('rt', 'lf', 'bk', 'ft', 'up', 'dn')[i]}.jpg", quality=93)
