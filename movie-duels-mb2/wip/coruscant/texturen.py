# Coruscant bei Abendrot: eigene Bilder, alles gezeichnet. texturen.py ZIEL (textures/ow_co)
import sys, os, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from texlib import noise
Z = sys.argv[1]; os.makedirs(Z, exist_ok=True)
def sp(n, a, g=None):
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{Z}/{n}.jpg', quality=92)
    if g is not None: Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).save(f'{Z}/{n}_g.jpg', quality=92)
def kasten(h, w): return np.zeros((h, w, 3), np.float32)
WARM = [(1, .74, .40), (1, .62, .28), (1, .86, .62), (.72, .86, 1)]
def fassade(n, seed, grund, geschoss=32, fenster=16, dicht=.34, band=0, rippe=0, kalt=.12, N=1024):
    """house front, 1024 picture = 1280 units: floors, windows of which only some are lit, whole floors dark, ribs, bands"""
    r = np.random.RandomState(seed); a = np.empty((N, N, 3), np.float32); a[:] = np.array(grund) * 1.75; g = kasten(N, N)
    a *= (.72 + .5 * noise(N, N, 260, seed, 4))[..., None]; a *= (.86 + .28 * noise(N, N, 20, seed + 1, 3, .3, 4))[..., None]     # dirt runs down
    for y in range(0, N, geschoss):
        a[y:y + 3] *= .55; a[y + 3:y + 5] *= 1.35; voll = r.rand() < .10; leer = r.rand() < .22; lauf = 0; an = False
        for x in range(0, N, fenster):
            x0, x1, y0, y1 = x + 3, x + fenster - 3, y + geschoss // 3, y + geschoss - geschoss // 4
            a[y0:y1, x0:x1] = np.array((.035, .045, .06)) * r.uniform(.7, 1.5)
            if lauf <= 0: an = r.rand() < dicht; lauf = r.randint(1, 5)     # rooms are wider than windows
            lauf -= 1
            if (an or voll) and not leer:
                f = np.array(WARM[3] if r.rand() < kalt else WARM[r.randint(3)]) * r.uniform(.25, 1); g[y0:y1, x0:x1] = f; g[y0:y0 + 2, x0:x1] *= 1.2
                if r.rand() < .3: g[y0 + (y1 - y0) // 2:y1, x0:x1] *= .35
    if rippe:
        for x in range(0, N, rippe): a[:, x:x + 10] = np.array(grund) * 1.3; a[:, x + 10:x + 14] *= .45; g[:, x:x + 14] = 0
    if band:
        for y in range(0, N, band): a[y:y + 40] = np.array(grund) * .8; g[y:y + 40] = 0; a[y + 38:y + 42] *= .4; g[y + 18:y + 22] = (1, .55, .2) if seed % 2 else (.35, .7, 1); 
    glanz = np.stack([gaussian_filter(g[..., i], 5, mode='wrap') for i in range(3)], -1); sp(n, a, g * .95 + glanz * .55)
def platten(n, seed, grund, s=128, N=512, licht=None, tief=.5):
    r = np.random.RandomState(seed); a = np.empty((N, N, 3), np.float32); a[:] = grund; g = kasten(N, N)
    def teil(x, y, w, h):
        if max(w, h) > s * .55 and r.rand() < .92 or max(w, h) > s * 1.6:
            if w > h: c = int(w * r.choice((.33, .5, .66))); teil(x, y, c, h); teil(x + c, y, w - c, h)
            else: c = int(h * r.choice((.33, .5, .66))); teil(x, y, w, c); teil(x, y + c, w, h - c)
            return
        a[y:y + h, x:x + w] *= r.uniform(.72, 1.16); a[y:y + 2, x:x + w] *= 1.3; a[y + h - 2:y + h, x:x + w] *= tief; a[y:y + h, x + w - 2:x + w] *= tief
        if licht and r.rand() < .06: g[y + h // 2 - 2:y + h // 2 + 2, x + 6:x + w - 6] = licht
    teil(0, 0, N, N); a *= (.7 + .55 * noise(N, N, 130, seed + 3, 5))[..., None]; sp(n, a, g + np.stack([gaussian_filter(g[..., i], 5, mode='wrap') for i in range(3)], -1) if licht else None)
fassade('t_hoch_a', 3, (.20, .19, .22)); fassade('t_hoch_b', 4, (.26, .22, .21), 40, 20, .28, 0, 128); fassade('t_hoch_c', 5, (.13, .15, .19), 26, 12, .42, 256, 0, .35); fassade('t_hoch_d', 8, (.30, .27, .25), 48, 32, .22, 512, 256); fassade('t_hoch_e', 9, (.16, .14, .17), 22, 11, .5, 0, 64, .05)
fassade('t_republica', 12, (.42, .36, .31), 36, 24, .45, 512, 128, 0)
platten('t_dach', 21, (.17, .165, .18), 128, 512, (1, .5, .2)); platten('t_beton', 22, (.22, .205, .21)); platten('t_werk', 23, (.13, .105, .10), 100, 512, (1, .25, .06)); platten('t_ring', 24, (.24, .24, .27), 90, 512, (.4, .8, 1)); platten('t_senat', 26, (.40, .36, .33), 200); platten('t_schiff', 27, (.60, .60, .62), 90, 512, None, .75)
# the temple: pale stone, long pilasters, rows of narrow lights high up
N = 1024; a = np.empty((N, N, 3), np.float32); a[:] = (.60, .50, .40); g = kasten(N, N); r = np.random.RandomState(31)
a *= (.78 + .4 * noise(N, N, 200, 31, 5))[..., None]; a *= (.88 + .24 * noise(N, N, 26, 32, 3, .25, 5))[..., None]
for y in range(0, N, 64): a[y:y + 2] *= .7; a[y + 2:y + 3] *= 1.12
for y in range(0, N, 128):
    for x in range((y // 128 % 2) * 32, N, 64): a[y:y + 64, x:x + 2] *= .8
for x in range(0, N, 128): a[:, x:x + 26] *= 1.16; a[:, x + 26:x + 32] *= .5; a[:, x + 122:x + 128] *= .62; a[:, x + 9:x + 11] *= .72; a[:, x + 16:x + 18] *= .72
for x in range(48, N, 128):
    for y0 in (150, 662):
        a[y0:y0 + 210, x:x + 58] *= .4
        for k in (6, 25, 44):
            h = r.uniform(.45, 1) * (1 if y0 < 300 else .16); g[y0 + 8:y0 + 202, x + k:x + k + 9] = np.array((1, .70, .34)) * h
            for q in range(y0 + 8, y0 + 202, 24): g[q:q + 4, x + k:x + k + 9] = 0
sp('t_tempel', a, g * .9 + np.stack([gaussian_filter(g[..., i], 9, mode='wrap') for i in range(3)], -1) * .6)
a = np.empty((512, 512, 3), np.float32); a[:] = (.52, .44, .36); a *= (.75 + .45 * noise(512, 512, 120, 33, 5))[..., None]
for y in range(0, 512, 64): a[y:y + 2] *= .6; a[:, y:y + 2] *= .6
sp('t_platz', a)
# the lowest lights, seen from above through the haze: streets like embers
N = 1024; r = np.random.RandomState(41); im = Image.new('RGB', (N, N)); d = ImageDraw.Draw(im)
for k in range(34):
    x = r.randint(N); c = [(255, 120, 40), (255, 80, 30), (255, 180, 90), (90, 170, 255)][r.choice(4, p=(.45, .25, .2, .1))]; w = r.randint(1, 5)
    if k % 2: d.line([(x, 0), (x, N)], fill=c, width=w)
    else: d.line([(0, x), (N, x)], fill=c, width=w)
for k in range(5200): x, y = r.randint(N, size=2); c = [(255, 170, 80), (255, 110, 50), (160, 210, 255), (255, 60, 140)][r.choice(4, p=(.55, .27, .13, .05))]; s = r.randint(1, 4); q = r.uniform(.2, 1); d.rectangle([x, y, x + s, y + s], fill=tuple(int(v * q) for v in c))
g = np.asarray(im, np.float32) / 255; g = g * .75 + np.stack([gaussian_filter(g[..., i], 7, mode='wrap') for i in range(3)], -1) * 1.5 + np.stack([gaussian_filter(g[..., i], 40, mode='wrap') for i in range(3)], -1); sp('t_tiefe', g * (.35 + noise(N, N, 300, 42, 4)[..., None]))
# air traffic: beads of light on a string, two lanes, white one way and red the other
N = 1024; a = np.zeros((64, N, 3), np.float32); r = np.random.RandomState(43); x = 0
while x < N - 20:
    l = r.randint(4, 11); f = np.array([(1, .95, .85), (1, .9, .7), (.8, .9, 1)][r.randint(3)]); y = r.randint(26, 36); a[y:y + 3, x:x + l] += f; a[y:y + 2, x + l + 8:x + l + 10] += (1, .15, .05); x += l + r.randint(14, 60)
sp('x_verkehr', a * .9 + np.stack([gaussian_filter(a[..., i], (3, 4), mode='wrap') for i in range(3)], -1) * 1.4)
# glow, haze, smoke
q = np.linspace(-1, 1, 256); X, Y = np.meshgrid(q, q); s = np.clip(1 - np.hypot(X, Y), 0, 1); sp('x_schein', np.repeat((s ** 2.2)[..., None], 3, 2)); sp('x_punkt', np.repeat((s ** 5 + np.clip(s - .8, 0, 1) * 4)[..., None], 3, 2))
n = noise(512, 512, 130, 51, 5); sp('x_dunst', np.repeat((np.clip(n - .28, 0, 1) * 1.3)[..., None], 3, 2))
v = np.linspace(0, 1, 256)[:, None] * np.ones((1, 64)); sp('x_verlauf', np.repeat((v ** 1.6)[..., None], 3, 2))
a = np.zeros((256, 256, 3), np.float32); R = np.hypot(X, Y); a += (np.exp(-((R - .84) / .018) ** 2) + np.exp(-((R - .84) / .07) ** 2) * .35)[..., None]
w = np.degrees(np.arctan2(Y, X)) % 30; a *= (.35 + .65 * (w > 5))[..., None]; a += (np.exp(-((R - .70) / .012) ** 2) * (np.degrees(np.arctan2(Y, X)) % 90 > 45) * .6)[..., None]; sp('x_tor', a)
n = noise(1024, 1024, 170, 61, 6); f = np.empty((1024, 1024, 3), np.float32); f[:] = (.30, .25, .22); f *= (.45 + 1.1 * n)[..., None]; f *= (.7 + .6 * noise(1024, 1024, 60, 62, 5, 2.6, .4))[..., None]; sp('t_fels', f)
