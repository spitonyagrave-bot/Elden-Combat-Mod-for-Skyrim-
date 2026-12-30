# Sternenhimmel: Milchstrasse, ein ferner Nebel, eine Sonne. himmel.py ZIEL
import sys, os, numpy as np
from multiprocessing import Pool
from PIL import Image
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER + '/../coruscant', HIER + '/../l1313']
from texlib import noise
from himmel13 import seite, zeile, W, H
SONNE, HOCH = 205, 24
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); R = np.random.RandomState(4); y = np.linspace(90, -90, H, dtype=np.float32)[:, None]; x = np.linspace(0, 360, W, dtype=np.float32)[None]
    cy, sy, cx, sx = np.cos(np.radians(y)), np.sin(np.radians(y)), np.cos(np.radians(x)), np.sin(np.radians(x)); d = np.stack([cy * cx, cy * sx, sy * np.ones_like(x)], -1)
    n1 = noise(H // 2, W // 2, 300, 5, 7, 1, .62).repeat(2, 0).repeat(2, 1); n2 = noise(H // 2, W // 2, 130, 6, 7, 1, .66).repeat(2, 0).repeat(2, 1); n1, n2 = [(q - q.min()) / (q.max() - q.min()) for q in (n1, n2)]
    a = np.ones((H, W, 3), np.float32) * (.006, .008, .015)
    pol = np.array((.35, .42, .84)); pol /= np.linalg.norm(pol); b = d @ pol; band = np.exp(-(b / .17) ** 2) * np.clip(n1 * 2.4 - .75, .12, 2); staub = np.clip((n2 - .47) * 4.5, 0, 1) * np.exp(-(b / .085) ** 2)      # the galaxy from the side, dust in its middle
    a += (band * (1 - .85 * staub))[..., None] * (.120, .108, .140)
    k = lambda v, e: (lambda c: np.clip((c - np.cos(np.radians(e))) / (1 - np.cos(np.radians(e))), 0, 1))(d @ (np.array(v) / np.linalg.norm(v)))
    ne = k((.35, 1, .25), 42) ** 1.4 * np.clip(n1 * n2 * 5 - .75, 0, 1.6); a += ne[..., None] * (.26, .07, .12) + (k((.55, 1, .42), 26) ** 1.5 * np.clip(n2 * 2.6 - 1.05, 0, 1.2))[..., None] * (.05, .15, .28)
    so = np.array((np.cos(np.radians(HOCH)) * np.cos(np.radians(SONNE)), np.cos(np.radians(HOCH)) * np.sin(np.radians(SONNE)), np.sin(np.radians(HOCH)))); w = np.degrees(np.arccos(np.clip(d @ so, -1, 1)))
    a += np.clip((1.5 - w) * 2, 0, 1)[..., None] * (3, 2.7, 2.2) + np.exp(-(w / 3.2) ** 1.1)[..., None] * (.85, .62, .38) + np.exp(-(w / 15) ** 1.2)[..., None] * (.09, .06, .045)
    for i in range(11000):
        v = R.randn(3); v /= np.linalg.norm(v)
        if i % 3 == 0: v -= pol * (v @ pol) * R.uniform(.55, 1); v /= np.linalg.norm(v)          # many in the band
        g = np.degrees(np.arcsin(v[2])); z = int(zeile(g)); q = int((np.degrees(np.arctan2(v[1], v[0])) % 360) / 360 * W); h = R.rand() ** 7 * 1.5 + .13; f = np.array(((1, .82, .62), (.75, .86, 1), (1, 1, 1))[R.randint(3)])
        b9 = max(1, int(round((2 if h > .5 else 1) / max(.12, np.cos(np.radians(g)))))); hh = 2 if h > .5 else 1
        if 2 < z < H - 3: a[z:z + hh, q:q + b9] += f * h
    a = 1 - np.exp(-a * 1.7); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)[::4, ::4]).save('/tmp/all.jpg')
    with Pool(3) as p:
        for i, f in p.imap(seite, [(i, a) for i in range(6)]): Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).save(f"{out}/all_{('rt', 'lf', 'bk', 'ft', 'up', 'dn')[i]}.jpg", quality=94)
