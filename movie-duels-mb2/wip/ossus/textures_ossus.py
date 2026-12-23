# "Die Kammer unter Ossus": its own textures, on the kit of the station (texlib). python3 textures_ossus.py OUTDIR [name ...]
# Burnt sandstone, soot, ash, bronze that melted and set again, bark. The only strong colours are the blades and amber.
import sys, os
import textures as S
from textures import *
from textures import _bloecke, _verwittern, _c
from texlib import *

T = S.T
SAND, RUSS, ASCHE, BRONZE = (132, 112, 90), (38, 33, 30), (158, 150, 142), (168, 120, 62)
ALT = ['m_stahl', 'm_hell', 'm_dunkel', 'm_schwarz', 'm_bronze', 'm_rot', 'm_leder', 'm_stoff', 'm_kabel', 'm_kante', 'm_kyber', 'p_kiste', 'p_kiste_rot', 's_grund', 's_gruen3',
       'x_strahl', 'x_strahl_warm', 'x_schein', 'x_feld', 'x_dunst', 'x_energie', 'x_staub', 'x_spiegel', 'x_spiegel_warm']
NEU = []
def neu(f): NEU.append(f.__name__); T[f.__name__] = f; return f

def brand(t, seed, oben=1.0, unten=0.0):
    """the fire came from above: soot, thick at the top, in tongues"""
    H, W = t.H.shape; n = noise(H, W, 240, seed, 5, 1, 2.2); y = np.linspace(oben, unten, H, dtype=np.float32)[:, None]
    m = np.clip((n - .74 + y * .55) * 3.2, 0, 1); t.C = t.C * (1 - m[..., None] * .82) + np.array(RUSS, np.float32) * m[..., None] * .82; t.R *= 1 - m * .7
def stern(t, x, y, r, dh=5, col=None, n=8):
    """rays and a ring: the sign of the old library (own drawing)"""
    m = np.clip(t.circ(x, y, r) - t.circ(x, y, r * .86), 0, 1)
    for i in range(n):
        a = i * 2 * np.pi / n; c, s = np.cos(a), np.sin(a); q = r * (.78 if i % 2 == 0 else .5)
        m = np.maximum(m, t.poly([(x + c * q, y + s * q), (x - s * r * .12 + c * r * .2, y + c * r * .12 + s * r * .2), (x + s * r * .12 + c * r * .2, y - c * r * .12 + s * r * .2)]))
    m = np.maximum(m, t.circ(x, y, r * .16)); t.raise_(m, dh, 2)
    if col: t.paint(m, col, .9, .8, 0)
    return m

@neu
def w_lese():   # wall of the library: big blocks, a pilaster every 512, burnt from above
    t = Tex(1024, 1024, SAND, 201); t.R[:] = .07
    _bloecke(t, 6, 4, 260); _verwittern(t, 70, .8)
    for x in (0, 512):
        m = t.rect(x + 6, 0, x + 118, 1024, 0); t.raise_(m, 14, 5)
        for k in range(3): t.raise_(t.rect(x + 22 + k * 30, 90, x + 42 + k * 30, 934, 8, 2), -8, 4)
        for y in (30, 950): t.raise_(t.rect(x, y, x + 124, y + 44, 6), 9, 4)
        t.paint(t.rect(x + 14, 78, x + 110, 84), BRONZE, .9, .8, 0); t.paint(t.rect(x + 14, 940, x + 110, 946), BRONZE, .9, .8, 0)
    brand(t, 71, 1, -.1); return t.finish(.2, .7, .7, scratch=.04, light=1.1, grain=.09, bare=(178, 160, 134))

@neu
def w_fries():
    t = Tex(1024, 256, (120, 100, 78), 202); t.R[:] = .1; _verwittern(t, 72, .6)
    for y in (6, 218): t.raise_(t.rect(0, y, 1024, y + 32), 10, 4)
    for i in range(4):
        x = 128 + i * 256; stern(t, x, 128, 62, 7, BRONZE if i % 2 == 0 else None); t.writing(x + 80, 96, 3, 40, (70, 54, 40), 300 + i, .8); 
    brand(t, 73, .5, .2); return t.finish(.3, .7, .3, scratch=.05, light=1.2, grain=.08, bare=(190, 160, 120))

@neu
def w_regal():  # a shelf wall: rows of tablets, most of them burnt, a few still know something
    t = Tex(1024, 1024, (78, 62, 48), 203); t.R[:] = .08; r = np.random.RandomState(12)
    for x in (0, 512): t.raise_(t.rect(x, 0, x + 30, 1024), 12, 3); t.raise_(t.rect(x + 482, 0, x + 512, 1024), 12, 3)
    for j in range(6):
        y = j * 170.6; t.raise_(t.rect(0, y + 150, 1024, y + 170.6), 12, 3); t.raise_(t.rect(30, y, 482, y + 150) + t.rect(542, y, 994, y + 150), -9, 2); t.paint(t.rect(30, y, 482, y + 150) + t.rect(542, y, 994, y + 150), (24, 20, 18), .9)
        for x0 in (36, 548):
            x = x0
            while x < x0 + 425:
                w = r.randint(9, 24); h = r.randint(84, 138); k = r.rand()
                if k < .62:
                    c = [(86, 60, 42), (112, 92, 68), (58, 52, 50), (92, 44, 32), (44, 38, 34)][r.randint(5)]; m = t.rect(x, y + 150 - h, x + w, y + 150, 1); t.raise_(m, 5 + 4 * r.rand(), 1.5).paint(m, c, .95, .1, 1)
                    t.paint(t.rect(x + 2, y + 150 - h * .8, x + w - 2, y + 150 - h * .8 + 5), BRONZE, .8, .7)
                    if k < .035: t.glow(t.rect(x + w * .3, y + 150 - h * .6, x + w * .7, y + 150 - h * .3, 1), (90, 170, 255), 4, (190, 225, 255))
                elif k < .8: m = t.poly([(x, y + 150), (x + w * 2, y + 122 - r.randint(30)), (x + w * 2 + 8, y + 130 - r.randint(20)), (x + 14, y + 150)]); t.raise_(m, 5, 1).paint(m, (52, 42, 36), .9)
                x += w + (2 if k < .62 else 22)
    brand(t, 74, .75, .05); return t.finish(.3, .7, .4, scratch=.05, light=1.0, grain=.08, bare=(140, 116, 88))

@neu
def w_ruine():  # outside: the stone ran like wax in the light of ten suns
    t = Tex(1024, 1024, (122, 98, 78), 204); t.R[:] = .1; _bloecke(t, 5, 9, 330); _verwittern(t, 75, 1.7)
    H, W = t.H.shape; f = noise(H, W, 34, 76, 4, 1, 14); g = noise(H, W, 260, 77, 4); m = np.clip((f - .5) * 6, 0, 1) * np.clip((g - .45) * 5, 0, 1)
    t.H += m * 9; t.paint(m, (60, 46, 42), .75, .55); return t.finish(.15, .8, .9, scratch=0, light=1.2, grain=.1, bare=(170, 146, 120))

@neu
def w_schmiede():   # workshop of the blade makers: dark basalt, bronze lines like circuits
    t = Tex(1024, 1024, (66, 62, 64), 205); t.R[:] = .3; _bloecke(t, 3, 15, 340); _verwittern(t, 78, .5)
    for y in (330, 672): t.paint(t.rect(0, y, 1024, y + 10), BRONZE, .95, .9, 0)
    for i in range(3):
        x = 170 + i * 341; stern(t, x, 512, 96, 5, BRONZE, 12)
        for k in (-1, 1): m = t.mask(lambda d: d.line([(a * SS, c * SS) for a, c in ((x + k * 96, 512), (x + k * 130, 512), (x + k * 150, 480), (x + k * 150, 340))], fill=255, width=7 * SS)); t.paint(m, BRONZE, .95, .9, 0)
    return t.finish(.4, .6, .5, scratch=.15, light=1.0, grain=.06, bare=(120, 112, 104))

@neu
def w_grab():   # hall of the dead: smooth slabs with names nobody reads any more
    t = Tex(1024, 1024, (104, 96, 88), 206); t.R[:] = .16; r = np.random.RandomState(4)
    for x in range(0, 1024, 256):
        t.panel(x, 0, x + 256, 1024, 5, 0, 3, bevel=4); m = t.rect(x + 34, 150, x + 222, 880, 30); t.raise_(m, -7, 4).paint(m, (74, 68, 64), .6)
        stern(t, x + 128, 230, 54, 5, BRONZE)
        for j in range(9): t.writing(x + 62, 330 + j * 54, r.randint(4, 7), 24, (178, 150, 104), 400 + x + j, .75)
    _verwittern(t, 79, .7); return t.finish(.25, .7, .8, scratch=.08, light=1.0, grain=.07, bare=(160, 150, 136))

@neu
def fels():
    t = Tex(1024, 1024, (98, 78, 64), 207); t.R[:] = .04; H, W = t.H.shape
    a = noise(H, W, 420, 1, 6); b = noise(H, W, 130, 2, 5); r = 1 - np.abs(b * 2 - 1); st = noise(H, W, 60, 3, 4, 3, .5)
    t.H = a * 60 + r * 26 + np.floor(st * 6) * 4 + noise(H, W, 14, 4, 3) * 5; t.C *= (0.68 + 0.5 * a + .3 * (st - .5))[..., None]
    return t.finish(0.1, 0.4, 0, scratch=0, light=1.2, grain=.1)

@neu
def fels_wurzel():  # the same rock, fine roots all over it
    t = fels(); r = np.random.RandomState(9); u = Tex(1024, 1024, (98, 78, 64), 208); u.R[:] = .05; H, W = u.H.shape
    a = noise(H, W, 420, 1, 6); b = noise(H, W, 130, 2, 5); u.H = a * 50 + (1 - np.abs(b * 2 - 1)) * 24; u.C *= (.62 + .5 * a)[..., None]
    for k in range(46):
        x, y, w = r.rand() * 1024, -40, 3 + r.exponential(5); p = []
        z = 0
        while y < 1070: p.append((x, y)); z = z * .8 + r.normal(0, 9); x += z; y += 26
        def f(d, o=0): [d.line([((q + s) * SS, v * SS) for q, v in p], fill=255, width=int(w * SS), joint='curve') for s in (-1024, 0, 1024)]
        m = u.mask(f); u.raise_(m, 5 + w, w * .6).paint(m, (112, 88, 62), .8)
    return u.finish(0.15, 0.6, 0, scratch=0, light=1.2, grain=.1, bare=(150, 126, 94))

@neu
def m_rinde():  # bark, runs along u
    t = Tex(1024, 512, (104, 82, 58), 209); t.R[:] = .05; H, W = t.H.shape
    n = noise(H, W, 30, 81, 5, 9, 1); g = np.abs(noise(H, W, 46, 82, 4, 7, 1) - .5) * 2; t.H = np.clip(g, 0, .5) * 50 + n * 14; t.C *= (.45 + .9 * np.clip(g * 1.6, 0, 1))[..., None]
    t.C += (np.clip(noise(H, W, 160, 83, 4) - .55, 0, 1) * 1.5)[..., None] * np.array((-20, 26, 6), np.float32)
    return t.finish(.3, .5, 0, scratch=0, light=1.15, grain=.12, bare=(168, 142, 104))

@neu
def f_fliesen():    # the famous tiled floor, cracked
    t = Tex(1024, 1024, (118, 106, 92), 210); t.R[:] = .4; r = np.random.RandomState(3)
    for y in range(0, 1024, 128):
        for x in range(0, 1024, 128):
            d = (x + y) // 128 % 2; m = t.panel(x, y, x + 128, y + 128, 4 + r.rand() * 4, 8, 2.5, bevel=3); t.paint(m, (134, 118, 98) if d else (76, 68, 64), .75, .5, 1)
            if d and r.rand() < .5: stern(t, x + 64, y + 64, 40, 1.5, BRONZE)
    _verwittern(t, 84, .8); n = noise(*t.H.shape, 200, 85, 5); m = np.clip((n - .55) * 5, 0, 1); t.paint(m, ASCHE, .7, .02); t.H += m * 2
    return t.finish(.25, .8, 0, scratch=.2, light=.9, grain=.07, bare=(170, 156, 134))

@neu
def f_asche():
    t = Tex(1024, 1024, ASCHE, 211); t.R[:] = .02; H, W = t.H.shape; n = noise(H, W, 260, 86, 6); k = noise(H, W, 30, 87, 4, 3, .8)
    t.H = n * 26 + k * 6; t.C *= (.55 + .55 * n)[..., None]; s = np.clip((noise(H, W, 26, 88, 2) - .74) * 14, 0, 1); t.H += s * 7; t.paint(s, (92, 74, 62), .9)
    return t.finish(0, .5, 0, scratch=0, light=1.0, grain=.14)

@neu
def f_platten():    # slabs, ash in the joints
    t = Tex(1024, 1024, (110, 94, 80), 212); t.R[:] = .1; _bloecke(t, 4, 21, 256); _verwittern(t, 89, 1.2); H, W = t.H.shape
    m = np.clip((noise(H, W, 220, 90, 5) - .46) * 5, 0, 1); t.paint(m, ASCHE, .8, .02); t.H = t.H * (1 - m * .7) + m * 7; return t.finish(.15, .7, 0, scratch=.05, light=1.0, grain=.1, bare=(158, 142, 122))

@neu
def f_sonne():      # the round floor under the tree: rays, seen once as a whole
    t = Tex(1024, 1024, (96, 86, 78), 213); t.R[:] = .4
    for r in (506, 430, 300, 292): t.paint(np.clip(t.circ(512, 512, r) - t.circ(512, 512, r - 8), 0, 1), BRONZE, 1, .9, 0)
    for i in range(32):
        a = i * np.pi / 16; c, s = np.cos(a), np.sin(a); t.groove([(512 + c * 180, 512 + s * 180), (512 + c * 505, 512 + s * 505)], 3, -3)
        if i % 2 == 0: p = [(512 + c * 424, 512 + s * 424), (512 + np.cos(a + .06) * 310, 512 + np.sin(a + .06) * 310), (512 + np.cos(a - .06) * 310, 512 + np.sin(a - .06) * 310)]; t.raise_(t.poly(p, .5), 2, 1).paint(t.poly(p), BRONZE, .9, .9, 0)
        else: t.writing(512 + c * 468 - 14, 512 + s * 468 - 12, 1, 26, BRONZE, 500 + i, .9)
    _verwittern(t, 91, .9); m = np.clip((noise(*t.H.shape, 260, 92, 5) - .55) * 5, 0, 1); t.paint(m, ASCHE, .6, .02); return t.finish(.3, .7, 0, scratch=.15, light=.9, grain=.07, bare=(170, 156, 134))

@neu
def c_kassette():
    t = Tex(512, 512, (92, 76, 60), 214); t.R[:] = .06
    for k, d in ((10, -6), (46, -6), (84, -6)): t.raise_(t.rect(k, k, 512 - k, 512 - k), d, 4)
    stern(t, 256, 256, 110, 6, BRONZE); brand(t, 93, .7, .6); return t.finish(.2, .8, 0, scratch=.03, light=1.0, grain=.09)

@neu
def m_sand():
    t = Tex(512, 512, SAND, 215); t.R[:] = .07; _verwittern(t, 94, 1); return t.finish(.3, .7, .5, scratch=.03, light=1.0, grain=.1, bare=(178, 160, 134))
@neu
def m_russ():
    t = Tex(512, 512, (52, 46, 42), 216); t.R[:] = .1; _verwittern(t, 95, 1.4); return t.finish(.3, .4, 0, scratch=.05, light=1.0, grain=.1, bare=(96, 84, 74))
@neu
def m_tuch():   # tent of the plunderers, patched
    t = Tex(512, 512, (124, 100, 70), 217); t.R[:] = .02; H, W = t.H.shape; t.H = noise(H, W, 120, 96, 3, .5, 4) * 26
    for x, y, w, h, c in ((60, 80, 130, 100, (96, 60, 44)), (300, 260, 150, 120, (84, 88, 74)), (180, 400, 90, 80, (140, 118, 84))): m = t.rect(x, y, x + w, y + h, 6); t.raise_(m, 3, 2).paint(m, c, .9)
    return t.finish(0, .7, .5, scratch=0, light=1, grain=.2)
@neu
def m_glut():
    t = Tex(256, 256, (30, 24, 22), 218); n = noise(512, 512, 40, 97, 4); g = np.clip(1 - np.abs(n - .5) * 9, 0, 1); t.H = n * 14; t.glow(g ** 2, (255, 104, 26), 2, (255, 170, 80)); return t.finish(.1, .2, 0, scratch=0)
@neu
def x_laub():   # leaves of the old tree, alpha
    t = Tex(512, 512, (150, 138, 70), 219); r = np.random.RandomState(14); A = np.zeros_like(t.H); t.R[:] = .1
    for k in range(120):
        a = r.rand() * 6.283; d = 235 * np.sqrt(r.rand()); x, y = 256 + np.cos(a) * d * .92, 256 + np.sin(a) * d * .92; b = r.rand() * 6.283; l = 22 + 20 * r.rand(); c, s = np.cos(b), np.sin(b)
        p = [(x + c * l, y + s * l), (x + c * l * .2 - s * l * .3, y + s * l * .2 + c * l * .3), (x - c * l * .6, y - s * l * .6), (x + c * l * .2 + s * l * .3, y + s * l * .2 - c * l * .3)]
        m = t.poly(p); A = np.maximum(A, m); q = r.rand(); t.paint(m, (196, 160, 74) if q < .4 else (122, 130, 72) if q < .8 else (170, 96, 48), 1); t.raise_(m, 4, 3)
    for k in range(14): a = k * .449; m = t.mask(lambda d: d.line([(256 * SS, 256 * SS), ((256 + np.cos(a) * 210) * SS, (256 + np.sin(a) * 210) * SS)], fill=255, width=4 * SS)); A = np.maximum(A, m); t.paint(m, (84, 64, 44), .9)
    t.finish(0, .2, 0, scratch=0, grain=.05); t.alpha = t._down((A * 255)[..., None])[..., 0]; return t

fx = S.fx
fx('x_klinge', 64, 256, lambda y, x: _c(np.exp(-((x - 31.5) / 7.5) ** 2) * np.clip(np.minimum(y / 14, (255 - y) / 6), 0, 1), (255, 255, 255))); NEU.append('x_klinge')
fx('x_asche', 256, 256, lambda y, x: _c(np.clip(1 - np.min([np.hypot((x - a + 128) % 256 - 128, (y - b + 128) % 256 - 128) / s for a, b, s in np.random.RandomState(5).rand(26, 3) * (256, 256, 2.2) + (0, 0, 1)], 0), 0, 1), (190, 180, 165))); NEU.append('x_asche')

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or ALT + NEU
    with Pool(4) as p:
        for n in p.starmap(S.save, [(n, out) for n in names], chunksize=1): print(n, end=' ', flush=True)
