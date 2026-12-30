# "Unter dem Tempel": its own textures, on the kit of the station (texlib). python3 textures_schrein.py OUTDIR [name ...]
# Above: pale stone, bronze, blue light. Below: black glassy stone, engraved, one single red. The blood of the shrine is the only strong colour.
import sys, os
import textures as S
from textures import *
from textures import _bloecke, _verwittern, _c
from texlib import *

T = S.T
MARMOR, BRONZE, TIEF, ROT, BLAU, GLUT = (176, 164, 146), (172, 124, 66), (30, 27, 31), (255, 40, 18), (96, 168, 255), (255, 96, 30)
ALT = ['m_stahl', 'm_hell', 'm_dunkel', 'm_schwarz', 'm_bronze', 'm_rot', 'm_leder', 'm_stoff', 'm_kabel', 'm_kante', 'm_kyber', 'p_kiste', 'p_kiste_rot', 'm_warn', 'p_konsole', 's_grund', 's_gruen3',
       'x_strahl', 'x_strahl_warm', 'x_schein', 'x_feld', 'x_dunst', 'x_energie', 'x_staub', 'x_spiegel', 'x_spiegel_warm']
NEU = []
def neu(f): NEU.append(f.__name__); T[f.__name__] = f; return f
def linie(t, p, w=2.0, zu=False): return t.mask(lambda d: d.line([(x * SS, y * SS) for x, y in (list(p) + [p[0]] if zu else p)], fill=255, width=max(1, int(w * SS)), joint='curve'))
def glyphe(t, x, y, s, k, w=None):
    """one sign of the shrine: barbs and claws, all strokes in steps of 60 degrees (own drawing). returns a mask"""
    r = np.random.RandomState(k); w = w or max(1.6, s * .075); m = np.zeros_like(t.H); P = lambda a, b: (x + (a - .5) * s * .78, y + (b - .5) * s)
    strich = [[(.5, 0), (.5, 1)], [(.1, .1), (.5, .45), (.9, .1)], [(.1, .9), (.5, .55), (.9, .9)], [(0, .5), (.35, .5)], [(.65, .5), (1, .5)], [(.15, 0), (.15, .7), (.5, 1)], [(.85, 0), (.85, .7), (.5, 1)], [(.5, .2), (.2, .5), (.5, .8), (.8, .5), (.5, .2)], [(0, .25), (.5, 0), (1, .25)], [(0, .75), (.5, 1), (1, .75)]]
    for i in r.choice(len(strich), r.randint(3, 5), False): m = np.maximum(m, linie(t, [P(*q) for q in strich[i]], w))
    for a, b in ((.5, 0), (.1, .1), (.9, .1)): 
        if r.rand() < .5: m = np.maximum(m, t.poly([P(a, b - .06), P(a + .09, b + .07), P(a - .09, b + .07)]))
    return m
def adern(t, seed, col, stark=1.0, cell=170, fein=26):
    H, W = t.H.shape; n = noise(H, W, cell, seed, 5); f = noise(H, W, cell * 2.2, seed + 1, 3); m = np.clip(1 - np.abs(n - .5) * fein, 0, 1) ** 2 * np.clip((f - .5) * 5, 0, 1) * stark
    t.H -= m * 4; t.G = np.maximum(t.G, m[..., None] * np.array(col, np.float32)); t.C = t.C * (1 - m[..., None] * .7) + np.array(col, np.float32) * m[..., None] * .7
def schaltung(t, seed, n, col, y0=0, y1=None, step=16, w=2.2):
    """fine circuits as on the panes of a holocron: lines that turn by 60 or 90 degrees and end in a ring"""
    r = np.random.RandomState(seed); y1 = y1 or t.h; m = np.zeros_like(t.H); im = Image.new('L', (t.w * SS, t.h * SS), 0); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = r.randint(0, t.w // step) * step, r.randint(y0 // step, y1 // step) * step; p = [(x, y)]; k = r.randint(0, 8)
        for _ in range(r.randint(3, 8)):
            k = (k + r.choice((-1, 0, 1))) % 8; l = r.randint(1, 6) * step; dx, dy = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))[k]; x, y = x + dx * l, y + dy * l; p.append((x, y))
        for o in (-t.w, 0, t.w): d.line([((a + o) * SS, b * SS) for a, b in p], fill=int(130 + 125 * r.rand()), width=int(w * SS))
        q = r.choice((3, 5, 8)); [d.ellipse([(a - q) * SS, (b - q) * SS, (a + q) * SS, (b + q) * SS], outline=255, width=int(w * SS)) for a, b in (p[0], p[-1])]
    return np.asarray(im, np.float32) / 255

# ------------------------------------------------------------ above
@neu
def w_tempel():     # pale stone in tall fields, a bronze band, never quite clean near the floor
    t = Tex(1024, 1024, MARMOR, 301); t.R[:] = .22
    for i in range(4):
        x = i * 256; t.panel(x, 96, x + 256, 860, 6, 0, 3, bevel=5); m = t.rect(x + 34, 140, x + 222, 816, 34); t.raise_(m, -7, 5); t.raise_(t.rect(x + 48, 156, x + 208, 800, 28), 4, 4)
    t.raise_(t.rect(0, 0, 1024, 60), 10, 5); t.raise_(t.rect(0, 890, 1024, 1024), 12, 5)
    for y in (66, 872): t.raise_(t.rect(0, y, 1024, y + 16), 5, 2); t.paint(t.rect(0, y, 1024, y + 16), BRONZE, 1, .9, 0)
    H, W = t.H.shape; n = noise(H, W, 260, 7, 6); a = np.clip(1 - np.abs(noise(H, W, 190, 9, 5) - .5) * 30, 0, 1); t.C *= (.84 + .3 * n)[..., None]; t.C *= 1 - .22 * a[..., None]
    return t.finish(.1, .5, .5, scratch=.05, light=1, grain=.03, bare=(206, 196, 180))
@neu
def w_regalblau():  # the archive: slots with tapes, some of them awake
    t = Tex(1024, 1024, (96, 84, 70), 302); t.R[:] = .25; r = np.random.RandomState(5)
    for x in (0, 341, 682): t.raise_(t.rect(x, 0, x + 34, 1024), 14, 4); t.paint(t.rect(x + 13, 0, x + 21, 1024), BRONZE, 1, .9, 0)
    for j in range(8):
        y = j * 128; t.raise_(t.rect(0, y + 112, 1024, y + 128), 12, 3); t.paint(t.rect(0, y + 116, 1024, y + 121), BRONZE, .9, .8, 0)
        for x0 in (38, 379, 720):
            f = t.rect(x0, y + 4, x0 + 296, y + 110); t.raise_(f, -10, 2).paint(f, (20, 24, 32), .95, .2); x = x0 + 4
            while x < x0 + 282:
                w = r.randint(9, 15); h = r.randint(70, 98); q = r.rand(); m = t.rect(x, y + 110 - h, x + w, y + 110, 2); t.raise_(m, 5 + 3 * r.rand(), 1.4)
                if q < .60: t.paint(m, [(52, 66, 92), (70, 82, 104), (40, 48, 66)][r.randint(3)], .95, .5, 1); z = t.rect(x + 3, y + 118 - h, x + w - 3, y + 128 - h, 1); t.glow(z, BLAU, 1.4, (200, 226, 255))
                elif q < .92: t.paint(m, (96, 168, 255), .7, .5, 1); t.glow(t.rect(x + 2, y + 114 - h, x + w - 2, y + 106, 1), (54, 108, 190), 2.5, (120, 170, 235))
                else: t.paint(m, (18, 20, 26), .9)
                x += w + 2
    return t.finish(.3, .4, .1, scratch=.05, light=1, grain=.04)
@neu
def f_tempel():
    t = Tex(1024, 1024, (150, 136, 118), 303); t.R[:] = .62; r = np.random.RandomState(8)
    for y in range(0, 1024, 256):
        for x in range(0, 1024, 256): m = t.panel(x, y, x + 256, y + 256, 2, 0, 1.6, bevel=1.5); t.paint(m, (164, 150, 130) if (x + y) // 256 % 2 else (92, 78, 70), .85, .66, 1)
    for x in range(0, 1025, 512):
        for y in range(0, 1025, 512): m = t.poly([(x, y - 60), (x + 60, y), (x, y + 60), (x - 60, y)]); t.paint(m, BRONZE, 1, .9, 0)
    H, W = t.H.shape; a = np.clip(1 - np.abs(noise(H, W, 150, 19, 6) - .5) * 34, 0, 1); t.C *= 1 - .25 * a[..., None]
    return t.finish(.1, .4, 0, scratch=.25, light=.6, grain=.03, bare=(196, 184, 166))
@neu
def c_tempel():
    t = Tex(512, 512, (128, 112, 94), 304); t.R[:] = .1
    for k, d in ((8, -7), (52, -7), (100, -7)): t.raise_(t.rect(k, k, 512 - k, 512 - k, 20), d, 5)
    m = np.clip(t.circ(256, 256, 104) - t.circ(256, 256, 88), 0, 1); t.raise_(m, 6, 2).paint(m, BRONZE, 1, .9, 0); t.glow(t.circ(256, 256, 62, 1), (190, 214, 255), 14, (240, 246, 255)); return t.finish(.2, .5, 0, scratch=.03)
@neu
def w_alt():        # older than the temple above: brick, damp, patched twice
    t = Tex(1024, 1024, (98, 88, 76), 305); t.R[:] = .12; _bloecke(t, 10, 31, 130); _verwittern(t, 111, 1.4); H, W = t.H.shape
    m = np.clip((noise(H, W, 300, 112, 5) - .56) * 7, 0, 1); t.paint(m, (74, 82, 62), .5, .35); f = np.clip((noise(H, W, 40, 113, 4, 1, 12) - .55) * 5, 0, 1) * np.linspace(1, .2, H)[:, None]; t.paint(f, (40, 38, 34), .6, .6)
    return t.finish(.2, .8, .9, scratch=.02, light=1.2, grain=.1, bare=(136, 124, 106))
@neu
def fels():
    t = Tex(1024, 1024, (78, 70, 66), 306); t.R[:] = .06; H, W = t.H.shape; a = noise(H, W, 420, 1, 6); b = noise(H, W, 130, 2, 5); st = noise(H, W, 60, 3, 4, 3, .5)
    t.H = a * 60 + (1 - np.abs(b * 2 - 1)) * 28 + np.floor(st * 6) * 5 + noise(H, W, 14, 4, 3) * 5; t.C *= (0.62 + 0.55 * a + .3 * (st - .5))[..., None]; return t.finish(0.1, 0.5, 0, scratch=0, light=1.2, grain=.1)
@neu
def fels_licht():   # the holy mountain: the same rock, fine threads of kyber in it, white going to blue
    t = Tex(1024, 1024, (88, 84, 84), 307); t.R[:] = .12; H, W = t.H.shape; a = noise(H, W, 420, 1, 6); b = noise(H, W, 130, 2, 5)
    t.H = a * 60 + (1 - np.abs(b * 2 - 1)) * 28 + noise(H, W, 14, 4, 3) * 5; t.C *= (0.6 + 0.55 * a)[..., None]; adern(t, 121, (150, 200, 255), .85, 230, 34); return t.finish(0.1, 0.4, 0, scratch=0, light=1.2, grain=.1)
@neu
def fels_rot():     # below: basalt with old blood in the cracks
    t = Tex(1024, 1024, (44, 38, 40), 308); t.R[:] = .2; H, W = t.H.shape; a = noise(H, W, 420, 1, 6); b = noise(H, W, 120, 2, 5); st = noise(H, W, 90, 3, 4, .5, 4)
    t.H = a * 60 + (1 - np.abs(b * 2 - 1)) * 30 + np.floor(st * 7) * 6 + noise(H, W, 14, 4, 3) * 5; t.C *= (0.6 + 0.6 * a)[..., None]; adern(t, 131, (190, 22, 10), .75, 260, 40); return t.finish(0.2, 0.5, 0, scratch=0, light=1.25, grain=.1, bare=(92, 84, 86))

# ------------------------------------------------------------ below
@neu
def w_sith():       # wall of the shrine: dark pillars, between them columns of signs, still warm
    t = Tex(1024, 1024, (40, 36, 40), 311); t.R[:] = .42; _bloecke(t, 4, 41, 512); t.H *= .4
    for i in range(4):
        x = i * 256; m = t.rect(x + 78, 70, x + 178, 954, 26); t.raise_(m, -10, 4).paint(m, (16, 13, 16), .9, .3)
        for s in (0, 194): t.raise_(t.rect(x + s, 0, x + s + 62, 1024, 0), 12, 6); t.raise_(t.rect(x + s + 18, 40, x + s + 44, 984, 10), -7, 3)
        for j in range(8):
            g = glyphe(t, x + 128, 132 + j * 109, 78, 700 + i * 8 + j); st = 1.0 if (i * 3 + j * 5) % 7 else .3; t.raise_(g, -3, 1); t.G = np.maximum(t.G, g[..., None] * np.array(ROT, np.float32) * st); t.G = np.maximum(t.G, gaussian_filter(g, 9 * SS)[..., None] * np.array(ROT, np.float32) * .8 * st); t.paint(g, (255, 90, 60) if st == 1 else (120, 30, 22), .95)
    _verwittern(t, 141, .5); return t.finish(.5, .5, .3, scratch=.15, light=1.1, grain=.05, bare=(104, 96, 104))
@neu
def w_grab():       # the same without the light: slabs with worn signs
    t = Tex(1024, 1024, (46, 42, 46), 312); t.R[:] = .3; _bloecke(t, 3, 43, 340); _verwittern(t, 142, .9)
    for j in range(3):
        for i in range(12): g = glyphe(t, 44 + i * 85.3, 100 + j * 341, 58, 800 + i + j * 12, 4); t.raise_(g, -5, 1); t.paint(g, (14, 12, 14), .8, .1)
    return t.finish(.45, .6, .4, scratch=.1, light=1.2, grain=.07, bare=(108, 100, 106))
@neu
def w_stufe():      # a step of the great pyramid: frames in frames, reliefs of the kneeling and the crowned
    t = Tex(1024, 512, (38, 34, 38), 313); t.R[:] = .5; t.raise_(t.rect(0, 0, 1024, 36), 12, 4); t.raise_(t.rect(0, 470, 1024, 512), 12, 4)
    for i in range(4):
        x = i * 256
        for k, d in ((10, 8), (26, -8), (40, 7), (54, -11)): t.raise_(t.rect(x + k, 40 + k * .7, x + 256 - k, 470 - k * .7, 16), d, 2.5)
        if i % 2 == 0:
            m = t.poly([(x + 128, 110), (x + 186, 400), (x + 70, 400)]); t.raise_(m, 12, 4); m2 = t.poly([(x + 128, 176), (x + 160, 366), (x + 96, 366)]); t.raise_(m2, -8, 3); g = t.circ(x + 128, 306, 13); t.glow(g, ROT, 8, (255, 130, 90))
        else:
            for sx in (-1, 1):   # two that kneel towards the middle
                f = np.maximum(np.maximum(t.circ(x + 128 + sx * 34, 236, 15), t.poly([(x + 128 + sx * 14, 392), (x + 128 + sx * 62, 392), (x + 128 + sx * 56, 262), (x + 128 + sx * 28, 252)])), t.poly([(x + 128 + sx * 30, 270), (x + 128 + sx * 6, 214), (x + 128 + sx * 12, 208), (x + 128 + sx * 40, 262)])); t.raise_(f, 9, 5)
            t.raise_(t.circ(x + 128, 170, 24, 1), 9, 5); g = t.circ(x + 128, 170, 9); t.glow(g, ROT, 6, (255, 130, 90))
    for i in range(24): g = glyphe(t, 21 + i * 42.6, 18, 24, 850 + i, 2.6); t.raise_(g, -4, 1); t.paint(g, (10, 8, 10), .8)
    m = t.rect(0, 486, 1024, 492); t.glow(m, (220, 30, 14), 5, (255, 110, 70)); _verwittern(t, 143, .4); return t.finish(.6, .5, .3, scratch=.12, light=1.2, grain=.05, bare=(120, 110, 118))
@neu
def f_sith():       # floor: slabs of black glass, thin lines between them
    t = Tex(1024, 1024, (36, 33, 37), 314); t.R[:] = .75; r = np.random.RandomState(3)
    for y in range(4):
        for x in range(4): t.panel(x * 256, y * 256, x * 256 + 256, y * 256 + 256, 3 + r.rand() * 3, [int(q) for q in r.randint(0, 34, 4)], 2.4, bevel=2.5)
    m = schaltung(t, 21, 16, None, step=32, w=3); t.H -= m * 4; t.paint(m, (12, 9, 11), .9, .2); adern(t, 144, (120, 12, 6), .5, 300, 40); _verwittern(t, 145, .4); return t.finish(.35, .5, 0, scratch=.35, light=.9, grain=.05, bare=(92, 84, 92))
@neu
def f_kreis():      # the round floor round the altar, once as a whole
    t = Tex(1024, 1024, (34, 31, 35), 315); t.R[:] = .75; C = 512; G = np.zeros_like(t.H)
    for r in (500, 470, 330, 318, 180): t.H -= np.clip(t.circ(C, C, r) - t.circ(C, C, r - 5), 0, 1) * 4; G = np.maximum(G, np.clip(t.circ(C, C, r) - t.circ(C, C, r - 5), 0, 1) * (1 if r in (470, 330) else .45))
    P = lambda a, r: (C + np.cos(a) * r, C + np.sin(a) * r)
    for k in range(4): a = k * np.pi / 2 + np.pi / 4; G = np.maximum(G, linie(t, [P(a, 180), P(a + .22, 330), P(a, 470), P(a - .22, 330), P(a, 180)], 4))
    for k in range(3): G = np.maximum(G, linie(t, [P(k * 2.094 - 1.571, 318), P((k + 1) * 2.094 - 1.571, 318)], 5)); G = np.maximum(G, linie(t, [P(k * 2.094 + 1.571, 318), P((k + 1) * 2.094 + 1.571, 318)], 2.4) * .6)
    for k in range(36): a = k * np.pi / 18; g = glyphe(t, *P(a, 400), 46, 900 + k, 3.4); G = np.maximum(G, g * (.9 if k % 3 else .35))
    t.H -= G * 3; t.G = np.maximum(G[..., None], gaussian_filter(G, 6 * SS)[..., None] * 1.1) * np.array(ROT, np.float32); t.paint(np.clip(G, 0, 1), (255, 96, 60), .9); _verwittern(t, 146, .3); return t.finish(.3, .4, 0, scratch=.25, light=.9, grain=.05)
@neu
def s_glas():       # pane of the great holocron: circuits upon circuits, light coming from behind, darker to the edges
    t = Tex(1024, 1024, (40, 8, 4), 316); a = schaltung(t, 31, 90, None, step=16, w=2); b = schaltung(t, 32, 46, None, step=32, w=4); H, W = t.H.shape; n = noise(H, W, 260, 33, 4)
    ring = sum(np.clip(t.circ(512, 512, r) - t.circ(512, 512, r - w), 0, 1) for r, w in ((420, 8), (396, 3), (250, 6), (232, 3), (96, 10))); m = np.clip(a * .75 + b + ring, 0, 1.3)
    g = (.16 + .34 * n)[..., None] * np.array((255, 62, 14), np.float32) + m[..., None] * np.array((255, 128, 46), np.float32) * (.45 + .7 * n)[..., None] + gaussian_filter(m, 7 * SS)[..., None] * np.array((255, 60, 12), np.float32) * .7
    t.G[:] = np.clip(g, 0, 255); t.C[:] = np.clip(g, 0, 255); return t.finish(0, 0, 0, scratch=0, light=0, grain=0)
@neu
def s_kern():       # the heart behind it: an eye without a pupil
    t = Tex(512, 512, (0, 0, 0), 317); H, W = t.H.shape; y, x = np.mgrid[0:H, 0:W] / (H - 1) * 2 - 1; r = np.hypot(x, y); n = noise(H, W, 60, 34, 4); g = np.exp(-(r / .42) ** 2)[..., None] * np.array((255, 214, 170)) + np.exp(-((r - .55) / .1) ** 2)[..., None] * np.array((255, 80, 24)) * n[..., None] * 1.6 + np.exp(-(r / .8) ** 2)[..., None] * np.array((200, 26, 8)); t.G[:] = np.clip(g, 0, 255); t.C[:] = t.G; return t.finish(0, 0, 0, scratch=0, light=0, grain=0)
@neu
def m_glyph():      # band with signs, glowing: trims, altar, obelisks
    t = Tex(1024, 128, (28, 25, 29), 318); t.R[:] = .5; t.raise_(t.rect(0, 0, 1024, 14), 7, 2); t.raise_(t.rect(0, 114, 1024, 128), 7, 2); G = np.zeros_like(t.H)
    for i in range(16): G = np.maximum(G, glyphe(t, 32 + i * 64, 64, 66, 950 + i, 5))
    t.raise_(G, -4, 1); t.glow(G, ROT, 5, (255, 110, 74)); return t.finish(.4, .4, 0, scratch=.1, light=1.1, bare=(110, 100, 108))
@neu
def m_glyph_tot():  # the same, asleep
    t = Tex(1024, 128, (34, 30, 34), 318); t.R[:] = .5; t.raise_(t.rect(0, 0, 1024, 14), 7, 2); t.raise_(t.rect(0, 114, 1024, 128), 7, 2); G = np.zeros_like(t.H)
    for i in range(16): G = np.maximum(G, glyphe(t, 32 + i * 64, 64, 66, 950 + i, 5))
    t.raise_(G, -5, 1); t.paint(G, (12, 9, 10), .8); return t.finish(.5, .5, 0, scratch=.15, light=1.2, bare=(110, 100, 108))
def stein(name, col, seed, refl, tief=.6, **k):
    def f(): t = Tex(512, 512, col, seed); t.R[:] = refl; _verwittern(t, seed, tief); return t.finish(**k)
    f.__name__ = name; T[name] = f; NEU.append(name)
stein('m_marmor', (170, 158, 140), 321, .3, .4, wear=.1, dirt=.5, drips=.2, scratch=.05, grain=.04, bare=(206, 196, 180))
stein('m_alt', (92, 82, 72), 322, .12, 1.2, wear=.3, dirt=.7, drips=.5, scratch=.03, grain=.09, bare=(134, 122, 104))
stein('m_nacht', (34, 31, 36), 323, .7, .4, wear=.7, dirt=.35, drips=.2, scratch=.2, grain=.04, bare=(112, 104, 114))
stein('m_knochen', (188, 172, 140), 324, .12, .9, wear=.2, dirt=.9, drips=.4, scratch=.1, grain=.07, bare=(214, 204, 178))
stein('m_gold', (140, 100, 38), 325, .95, .4, wear=.5, dirt=.6, drips=0, scratch=.25, grain=.03, bare=(196, 150, 78))
stein('m_rost', (92, 62, 46), 326, .25, 1.0, wear=.5, dirt=.7, drips=.4, rust=.9, scratch=.2, grain=.08)
stein('m_robe', (24, 21, 24), 327, .02, .3, wear=0, dirt=.5, drips=.3, scratch=0, grain=.12)
stein('m_blutstoff', (92, 18, 16), 328, .04, .4, wear=0, dirt=.7, drips=.4, scratch=0, grain=.14)
stein('m_pergament', (176, 148, 104), 329, .04, .7, wear=.1, dirt=.8, drips=.1, scratch=.05, grain=.08, bare=(198, 176, 134))
stein('m_erde', (74, 60, 50), 330, .03, 1.4, wear=0, dirt=.6, drips=0, scratch=0, grain=.16)
stein('m_jade', (52, 88, 70), 331, .7, .5, wear=.2, dirt=.4, drips=0, scratch=.1, grain=.03, bare=(120, 170, 140))
@neu
def p_schrift():    # an old page: signs, two stains, one sentence crossed out
    t = Tex(512, 512, (176, 148, 104), 332); r = np.random.RandomState(6); _verwittern(t, 332, .6)
    for j in range(13):
        for i in range(r.randint(8, 13)): t.paint(glyphe(t, 48 + i * 34, 46 + j * 34, 24, r.randint(1, 999), 2.6), (58, 30, 22), .85)
    t.paint(t.rect(40, 212, 440, 218), (120, 20, 14), .9); t.paint(t.circ(390, 400, 60, 6), (92, 40, 24), .5); return t.finish(0, .7, 0, scratch=0, grain=.08)
@neu
def p_tafel():      # tablet: rows cut into slate
    t = Tex(512, 512, (62, 56, 60), 333); t.R[:] = .3; _verwittern(t, 333, .8); G = np.zeros_like(t.H)
    for j in range(8):
        for i in range(8): G = np.maximum(G, glyphe(t, 36 + i * 63, 36 + j * 63, 44, 1000 + i + j * 8, 4))
    t.raise_(G, -6, 1); t.paint(G, (20, 16, 18), .85); return t.finish(.4, .6, .2, scratch=.1, light=1.2, grain=.06, bare=(124, 116, 122))
@neu
def s_fenster():    # the wrong window of the archive: the city at night, painted with light. The moon stands where no moon is
    t = Tex(1024, 512, (0, 0, 0), 334); H, W = t.H.shape; r = np.random.RandomState(9); y = np.linspace(0, 1, H)[:, None]; G = (np.array((10, 14, 34)) * (1 - y[..., None]) + np.array((120, 62, 46)) * y[..., None] ** 2) * np.ones((H, W, 1)); 
    for eb, (hh, c) in enumerate(((.38, (34, 34, 56)), (.56, (24, 24, 40)), (.74, (12, 13, 22)))):
        x = -20
        while x < 1024:
            w = r.randint(18, 70); h = 512 * (hh + r.uniform(-.16, .12)); a, b, q = int(x * SS), int((x + w) * SS), int(h * SS); a = max(a, 0); G[q:, a:b] = np.array(c)
            for yy in range(q + 8, H, 10 + 2 * eb):
                for xx in range(a + 4, b - 4, 8 + 2 * eb):
                    if r.rand() < .22 + .05 * eb: G[yy:yy + 4, xx:xx + 3] = [(255, 208, 130), (255, 236, 190), (150, 196, 255)][r.randint(3)]
            if r.rand() < .3: G[max(q - 60, 0):q, (a + b) // 2:(a + b) // 2 + 3] = c; G[max(q - 62, 0):max(q - 56, 0), (a + b) // 2 - 2:(a + b) // 2 + 5] = (255, 60, 40)
            x += w + r.randint(0, 6)
    for k in range(5): z = int((150 + k * 34) * SS); [G.__setitem__((slice(z, z + 3), slice(int(q * SS), int(q * SS) + 9)), (255, 210, 150) if k % 2 else (255, 90, 60)) for q in r.rand(26) * 1000]
    yy, xx = np.mgrid[0:H, 0:W]; m = np.clip((46 * SS - np.hypot(xx - 790 * SS, yy - 92 * SS)) * .5, 0, 1); G = G * (1 - m[..., None]) + np.array((214, 222, 236)) * m[..., None]; t.G[:] = G; t.C[:] = G; return t.finish(0, 0, 0, scratch=0, light=0, grain=0)
fx = S.fx
fx('x_klinge', 64, 256, lambda y, x: _c(np.exp(-((x - 31.5) / 7.5) ** 2) * np.clip(np.minimum(y / 14, (255 - y) / 6), 0, 1), (255, 255, 255))); NEU.append('x_klinge')
fx('x_faden', 64, 256, lambda y, x: _c(np.exp(-((x - 31.5 - 7 * np.sin(y * np.pi / 64)) / 3.4) ** 2) + .35 * np.exp(-((x - 31.5 + 9 * np.sin(y * np.pi / 32)) / 2.4) ** 2), (255, 255, 255))); NEU.append('x_faden')
fx('x_dreieck', 256, 256, lambda y, x: _c(np.clip(np.minimum(y - 2 - np.abs(x - 127.5) * 2, 253 - y) / 6, 0, 1), (255, 255, 255))); NEU.append('x_dreieck')
fx('x_mote', 256, 256, lambda y, x: _c(np.clip(1 - np.min([np.hypot((x - a + 128) % 256 - 128, (y - b + 128) % 256 - 128) / s for a, b, s in np.random.RandomState(5).rand(26, 3) * (256, 256, 2.0) + (0, 0, .8)], 0), 0, 1), (255, 255, 255))); NEU.append('x_mote')

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or ALT + NEU
    with Pool(4) as p:
        for n in p.starmap(S.save, [(n, out) for n in names], chunksize=1): print(n, end=' ', flush=True)
