# Himmel ueber Nar Shaddaa: rote Wolken, Haeusermeer in Schichten, Suchscheinwerfer. python3 himmel.py ZIEL
import sys, os, math, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from texlib import noise
W, H = 6144, 3072          # Rundbild: Spalte = Winkel, Zeile = Hoehe
R = np.random.RandomState(12)
def zeile(grad): return H / 2 - grad / 180 * H
def himmel():
    y = np.linspace(90, -90, H, dtype=np.float32)[:, None]
    n = noise(H // 4, W // 4, 340, 3, 6, 1, .45).repeat(4, 0).repeat(4, 1); m = noise(H // 4, W // 4, 120, 4, 5, 1.6, .5).repeat(4, 0).repeat(4, 1)
    tief = np.exp(-np.clip(y, 0, 90) / 26)          # am Horizont glueht die Stadt
    wolke = np.clip((n * .7 + m * .45 - .34) * 1.9, 0, 1.4)
    a = np.zeros((H, W, 3), np.float32)
    for i, (dunkel, hell) in enumerate(((.075, .92), (.022, .30), (.040, .16))): a[..., i] = dunkel + (hell - dunkel) * (tief * .75 * (.45 + wolke) + .20 * wolke ** 2)
    mag = np.exp(-((y - 6) / 9) ** 2); a[..., 0] += mag * .16; a[..., 2] += mag * .20
    gruen = np.clip(noise(H // 4, W // 4, 420, 9, 3).repeat(4, 0).repeat(4, 1) - .62, 0, 1) * (1 - tief); a[..., 1] += gruen * .35; a[..., 2] += gruen * .2
    return a
def strahler(a):
    im = Image.new('L', (W // 2, H // 2), 0); d = ImageDraw.Draw(im)
    for _ in range(17):
        x = R.randint(W // 2); l = R.randint(330, 640); s = R.uniform(-.42, .42); y0 = zeile(-4) / 2; q = Image.new('L', im.size, 0); e = ImageDraw.Draw(q); x1 = x + s * l
        for i in range(40):   # wird nach oben breiter und blasser
            f, g = i / 40, (i + 1.3) / 40; e.polygon([(x + s * l * f - 3 - 34 * f, y0 - l * f), (x + s * l * f + 3 + 34 * f, y0 - l * f), (x + s * l * g + 3 + 34 * g, y0 - l * g), (x + s * l * g - 3 - 34 * g, y0 - l * g)], fill=int(76 * (1 - f) ** 1.1))
        im.paste(Image.fromarray(np.maximum(np.asarray(im), np.asarray(q))))
    m = np.asarray(im, np.float32) / 255; m = gaussian_filter(m, 5); m = m.repeat(2, 0).repeat(2, 1); a += m[..., None] * np.array((1.1, .78, .62)); return a
def stadt(a, hoehe, breite, dunst, licht, anzahl, seed, saum=0):
    """eine Schicht Haeuser; dunst: Farbe und Anteil der Luft davor"""
    r = np.random.RandomState(seed); im = Image.new('L', (W, H), 0); li = Image.new('RGB', (W, H)); d, e = ImageDraw.Draw(im), ImageDraw.Draw(li)
    for _ in range(anzahl):
        x = r.randint(W); b = int(breite * r.uniform(.5, 1.6)); h = hoehe * r.uniform(.35, 1) ** 1.4 * (1.7 if r.rand() < .07 else 1); o = zeile(h); art = r.randint(5)
        teile = [(x, o, x + b)]
        if art == 0: teile += [(x + b * .25, o - b * .5, x + b * .75), (x + b * .45, o - b * 1.3, x + b * .55)]
        if art == 1: d.ellipse([x, o - b / 2, x + b, o + b / 2], fill=255); d.line([(x + b / 2, o - b * 1.2), (x + b / 2, o)], fill=255, width=3)
        if art == 2: teile += [(x - b * .2, o + b * .4, x + b * 1.2)]
        if art == 3: d.ellipse([x - b * .5, o - b * .16, x + b * 1.5, o + b * .24], fill=255); teile += [(x + b * .3, o - b * .4, x + b * .7)]
        for q in teile:
            d.rectangle([q[0], q[1], q[2], H], fill=255); e.rectangle([q[0], q[1], q[2], H], fill=(0, 0, 0))
            f = [(255, 176, 84), (255, 140, 60), (255, 210, 150), (160, 200, 255)][r.randint(4)]; g = max(3, int(breite / 13)); dicht = r.uniform(.12, .42)
            for yy in np.arange(q[1] + g, zeile(-26), g * 1.5):
                if r.rand() < .15: continue
                for xx in np.arange(q[0] + g, q[2] - g, g):
                    if r.rand() < dicht: k = r.uniform(.3, 1) * licht; e.rectangle([xx, yy, xx + max(1, g * .45), yy + max(1, g * .55)], fill=tuple(int(c * k) for c in f))
        if saum and r.rand() < .5:   # Leuchtreklame in Farben der Vorlage
            f = [(255, 60, 40), (70, 130, 255), (255, 70, 200), (90, 255, 90), (255, 200, 60), (70, 235, 255)][r.randint(6)]; bw, bh = b * r.uniform(.3, .7), b * r.uniform(.5, 1.5); bx, by = x + b * .15, o + b * r.uniform(.3, 1.5)
            e.rectangle([bx, by, bx + bw, by + bh], fill=tuple(int(c * licht * .45) for c in f)); 
            for i in range(int(bh / 9)): e.rectangle([bx + bw * .15, by + 3 + i * 9, bx + bw * r.uniform(.4, .9), by + 7 + i * 9], fill=tuple(int(min(255, c * .6 + 110) * licht) for c in f))
            e.line([(x, o + 2), (x + b, o + 2)], fill=tuple(int(c * licht) for c in f), width=max(2, int(breite / 40)))
    m = np.asarray(im, np.float32)[..., None] / 255; L = np.asarray(li, np.float32) / 255; g = np.stack([gaussian_filter(L[..., i], 9) for i in range(3)], -1) if saum else 0
    c, k = np.array(dunst[0]), dunst[1]; y = np.clip((np.arange(H) - zeile(18)) / (zeile(-14) - zeile(18)), 0, 1)[:, None, None]; haus = np.array((.030, .018, .034)); luft = c * (.35 + .9 * y)
    a[:] = a * (1 - m) + m * (haus * (1 - k) + luft * k); a += L * m * (1 - k * .55) + g * 1.1; return a
def seite(q):
    i, a = q; N = 1024; s, t = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, 1 - (np.arange(N) + .5) / N * 2); o = np.ones_like(s)
    v = np.stack([(o, -s, t), (-o, s, t), (s, o, t), (-s, -o, t), (-t, -s, o), (t, -s, -o)][i], -1); v /= np.linalg.norm(v, axis=-1)[..., None]
    x = (np.arctan2(v[..., 1], v[..., 0]) / (2 * np.pi) % 1) * W; y = (.5 - np.arcsin(v[..., 2]) / np.pi) * H
    return i, np.stack([map_coordinates(a[..., k], [y, x], order=1, mode='grid-wrap') for k in range(3)], -1)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); a = himmel()
    stadt(a, 17, 70, ((.62, .16, .13), .82), .55, 420, 1); strahler(a)
    stadt(a, 13, 120, ((.42, .09, .12), .60), .8, 230, 2, 1); stadt(a, 6, 210, ((.26, .05, .10), .40), 1, 110, 3, 1)
    y = np.linspace(90, -90, H, dtype=np.float32)[:, None, None]; k = np.clip((-y - 4) / 26, 0, 1); a = a * (1 - k) + np.array((.17, .035, .075)) * k   # unten verschwindet alles im Dunst
    a = 1 - np.exp(-a * 1.9)
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)[::4, ::4]).save('/tmp/himmel.jpg')
    with Pool(3) as p:
        for i, f in p.imap(seite, [(i, a) for i in range(6)]): Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).save(f"{out}/nacht_{('rt', 'lf', 'bk', 'ft', 'up', 'dn')[i]}.jpg", quality=93)
