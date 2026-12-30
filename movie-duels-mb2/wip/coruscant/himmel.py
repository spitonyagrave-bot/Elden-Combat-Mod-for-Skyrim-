# Abendrot ueber der Stadt: Sonne unter dem Dunst, darueber violett, die ersten Sterne, zwei Monde, am Rand noch mehr Stadt. himmel.py ZIEL
import sys, os, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../l1313')
from texlib import noise
from himmel13 import seite, zeile, W, H
R = np.random.RandomState(7); SONNE = 205     # degrees; must match the _sun of the map
def verlauf(y, stufen):
    g, c = zip(*stufen); return np.stack([np.interp(y, g, [k[i] for k in c]) for i in range(3)], -1).astype(np.float32)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); y = np.linspace(90, -90, H, dtype=np.float32); x = np.linspace(0, 360, W, dtype=np.float32)
    heiss = verlauf(y, [(-90, (.10, .05, .05)), (-12, (.30, .13, .09)), (-2, (.72, .30, .14)), (3, (1.15, .50, .18)), (9, (.95, .42, .24)), (20, (.52, .27, .34)), (42, (.17, .13, .29)), (90, (.03, .035, .10))])
    kuehl = verlauf(y, [(-90, (.08, .05, .06)), (-12, (.18, .10, .11)), (-2, (.34, .18, .18)), (4, (.42, .24, .27)), (14, (.28, .19, .30)), (36, (.10, .09, .22)), (90, (.02, .025, .08))])
    d = np.abs((x - SONNE + 180) % 360 - 180); k = np.exp(-(d / 75) ** 2)[None, :, None]; a = heiss[:, None] * k + kuehl[:, None] * (1 - k)
    n = noise(H // 4, W // 4, 420, 3, 6, 3.2, .35).repeat(4, 0).repeat(4, 1); band = np.exp(-((y - 13) / 13) ** 2)[:, None]; w = np.clip((n - .46) * 3.2, 0, 1) * band     # long streaks of cloud, lit from below
    a = a * (1 - w[..., None] * .55) + w[..., None] * (np.array((1.05, .38, .22)) * k + np.array((.30, .16, .26)) * (1 - k)) * .8
    s = np.hypot((d[None] * np.cos(np.radians(3))), (y - 3.2)[:, None]); a += (np.clip((2.6 - s) * 3, 0, 1)[..., None] * np.array((1.6, 1.0, .5)) + np.exp(-(s / 9) ** 2)[..., None] * np.array((.9, .38, .12)) + np.exp(-(s / 26) ** 2)[..., None] * np.array((.28, .10, .04)))
    for _ in range(1500):     # stars, only where it is dark enough
        g, q = R.uniform(26, 88), R.randint(W); z = int(zeile(g)); v = R.rand() ** 4 * np.clip((g - 26) / 40, 0, 1); a[z:z + 2, q:q + 2] += v
    for mx, mg, mr, mf in ((60, 34, 3.1, (.70, .62, .72)), (92, 21, 1.3, (.62, .48, .50))):     # two of the four moons
        dx = (x - mx)[None] * np.cos(np.radians(mg)); dy = (y - mg)[:, None]; m = np.clip((mr - np.hypot(dx, dy)) * 6, 0, 1); schatten = np.clip((mr * .95 - np.hypot(dx + mr * .55, dy - mr * .35)) * 1.2 + .3, 0, 1); fl = .7 + .5 * noise(H // 4, W // 4, 30, 9, 4).repeat(4, 0).repeat(4, 1); a += (m * (1 - schatten * .9) * fl)[..., None] * np.array(mf)
    def stadt(h0, b0, anz, dunst, licht, seed):
        r = np.random.RandomState(seed); im = Image.new('L', (W, H)); li = Image.new('RGB', (W, H)); p, e = ImageDraw.Draw(im), ImageDraw.Draw(li)
        for _ in range(anz):
            q = r.randint(W); b = int(b0 * r.uniform(.4, 1.6)); o = zeile(h0 * r.uniform(.2, 1) ** 1.5 * (1.8 if r.rand() < .06 else 1)); p.rectangle([q, o, q + b, H], fill=255)
            if r.rand() < .4: p.polygon([(q + b * .3, o), (q + b * .5, o - b * r.uniform(.6, 2)), (q + b * .7, o)], fill=255)
            if r.rand() < .3: p.rectangle([q - b * .2, o + b * .7, q + b * 1.2, H], fill=255)
            for yy in range(int(o) + 4, int(zeile(-9)), 5):
                for xx in range(q + 2, q + b - 2, 4):
                    if r.rand() < .16: e.point((xx, yy), fill=tuple(int(c * r.uniform(.3, 1)) for c in (255, 176, 96)))
        m = np.asarray(im, np.float32)[..., None] / 255; L = np.asarray(li, np.float32) / 255; hor = (heiss[H // 2 + 20] * k + kuehl[H // 2 + 20] * (1 - k)); return a * (1 - m) + m * (np.array((.045, .035, .06)) * (1 - dunst) + hor * dunst) + L * licht * m
    a = stadt(7.5, 46, 420, .74, .35, 1); a = stadt(5.5, 60, 300, .52, .6, 2); a = stadt(3.6, 90, 190, .34, .8, 3)
    u = np.clip((-y - 2) / 14, 0, 1)[:, None, None]; a = a * (1 - u) + (np.array((.42, .19, .12)) * k + np.array((.22, .125, .135)) * (1 - k)) * u
    a = 1 - np.exp(-a * 1.55); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)[::4, ::4]).save('/tmp/abend.jpg')
    with Pool(3) as p:
        for i, f in p.imap(seite, [(i, a) for i in range(6)]): Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).save(f"{out}/abend_{('rt', 'lf', 'bk', 'ft', 'up', 'dn')[i]}.jpg", quality=93)
