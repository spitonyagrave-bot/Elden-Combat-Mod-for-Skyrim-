# Texturen der neuen Machtkraefte, alles selbst gerechnet. Nur Zweierpotenzen. bilder.py ZIEL
import sys, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Z = sys.argv[1]; os.makedirs(Z, exist_ok=True)
rng = np.random.default_rng(7)

def rausch(n, okt=5, f0=4, saat=0):  # kachelbares weiches Rauschen
    r = np.random.default_rng(saat); out = np.zeros((n, n)); amp = 1; ges = 0
    for o in range(okt):
        f = f0 * 2 ** o
        if f > n: break
        g = r.random((f, f)); y, x = np.mgrid[0:n, 0:n] * f / n
        x0 = x.astype(int) % f; y0 = y.astype(int) % f; tx = x % 1; ty = y % 1
        tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty); x1 = (x0 + 1) % f; y1 = (y0 + 1) % f
        out += amp * ((g[y0, x0] * (1 - tx) + g[y0, x1] * tx) * (1 - ty) + (g[y1, x0] * (1 - tx) + g[y1, x1] * tx) * ty); ges += amp; amp *= 0.5
    return out / ges

def polar(n):
    y, x = np.mgrid[0:n, 0:n]; c = (n - 1) / 2; return np.hypot(x - c, y - c) / (n / 2), np.arctan2(y - c, x - c)
def jpg(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGB').save(f'{Z}/{n}.jpg', quality=93)
def tga(rgb, a, n): Image.fromarray((np.clip(np.dstack([rgb, rgb, rgb, a]), 0, 1) * 255).astype(np.uint8), 'RGBA').save(f'{Z}/{n}.tga')
def glatt(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# Rauch: zerrissener Rand, innen Struktur
n = 256; r, w = polar(n); q = rausch(n, 6, 4, 3); q2 = rausch(n, 5, 8, 9)
a = glatt(1.0, 0.15, r + (q - 0.5) * 1.0) * glatt(1.0, 0.8, r); tga(0.55 + 0.75 * (q2 - 0.35), a * (0.55 + 0.6 * q), 'rauch')
# Staub und Funke
n = 64; r, w = polar(n); jpg(np.exp(-(r * 3.6) ** 2) + 0.9 * np.exp(-(r * 9) ** 2), 'funke'); tga(np.ones((n, n)), np.exp(-(r * 2.4) ** 2), 'staub')
n = 256; r, w = polar(n); jpg(np.clip(np.exp(-(r * 2.5) ** 2) * 0.75 + 0.35 * np.exp(-(r * 7) ** 2), 0, 1) * glatt(1, .85, r), 'schein')
# Schatten am Boden (nur Deckkraft)
tga(np.zeros((n, n)), glatt(1.0, 0.1, r + (rausch(n, 5, 4, 5) - .5) * .35) * glatt(1, .85, r), 'schatten')
# Blitz: Querschnitt senkrecht (t), laengs gleich
h = 64; y = np.abs(np.linspace(-1, 1, h))[:, None]; b = np.exp(-(y * 7) ** 2) + 0.42 * np.exp(-(y * 2.6) ** 2); jpg(np.repeat(b * glatt(1, .8, y), 64, 1), 'blitz')
b = np.exp(-(y * 2.8) ** 2) * glatt(1, .8, y); x = np.linspace(0, 1, 64)[None, :]; jpg(b * (0.55 + 0.45 * np.sin(np.pi * x)) , 'band')
# Ring: scharf aussen, verlaufend nach innen, mit Zacken
n = 512; r, w = polar(n); z = rausch(n, 5, 8, 12); rr = r + 0.03 * np.sin(w * 9 + z * 6) * z
ring = np.where(rr < 0.86, np.exp(-((0.86 - rr) * 6.5)) * (0.45 + 0.75 * z), np.exp(-(((rr - 0.86) * 26) ** 2))); jpg(ring * glatt(1, .96, r) * glatt(.12, .35, r), 'ring')
# Saeule: unten hell, oben weich, senkrechte Strahlen. s laengs (x), t quer (y)
b = np.zeros((128, 256)); yy = np.abs(np.linspace(-1, 1, 128))[:, None]; xx = np.linspace(0, 1, 256)[None, :]
strahl = 0.6 + 0.4 * np.interp(np.linspace(0, 1, 128), np.linspace(0, 1, 24), rng.random(24))[:, None]
jpg(np.exp(-(yy * 2.2) ** 2) * glatt(1, .75, yy) * strahl * (1 - xx * .5) * glatt(0, .03, xx), 'saeule')
# Huelle: Wirbelstreifen, kachelbar
n = 256; yy, xx = np.mgrid[0:n, 0:n] / n; z = rausch(n, 5, 4, 21); s = 0.5 + 0.5 * np.sin(2 * np.pi * (yy * 3 + xx * 1) + z * 9); jpg(0.25 + 0.75 * s ** 4 * (0.4 + z), 'huelle')
# Adern (Seuche): Stege im Rauschen, kachelbar
n = 256; z = rausch(n, 5, 4, 33); z2 = rausch(n, 5, 6, 34); ader = np.exp(-(np.abs(z - 0.5) * 38)) + 0.8 * np.exp(-(np.abs(z2 - 0.5) * 46)); jpg(np.clip(ader, 0, 1) * 0.95, 'adern')
jpg(0.10 + 0.9 * rausch(n, 5, 4, 40) ** 2.2, 'schimmer')

def kreis(n, zeichne, weich=2.2):  # viermal so gross zeichnen, verkleinern, Schein dazu
    im = Image.new('L', (n * 3, n * 3), 0); d = ImageDraw.Draw(im); zeichne(d, n * 3); im = im.resize((n, n), Image.LANCZOS)
    a = np.asarray(im) / 255.0; g = np.asarray(im.filter(ImageFilter.GaussianBlur(9))) / 255.0; g2 = np.asarray(im.filter(ImageFilter.GaussianBlur(weich))) / 255.0
    return a * 0.8 + g * 0.8 + g2 * 0.4

def pk(c, r, w): return (c + math.cos(w) * r, c + math.sin(w) * r)
def ringlinie(d, c, r, b): d.ellipse([c - r, c - r, c + r, c + r], outline=255, width=int(b))
def rune(d, c, r, w, g, saat, dick):  # erfundene, eckige Zeichen, wie in Stein geritzt
    q = np.random.default_rng(saat); pts = [(-.5, -1), (.5, -1), (-.5, 0), (.5, 0), (-.5, 1), (.5, 1), (0, -1), (0, 1), (0, 0)]
    def p(i): x, y = pts[i]; X = r + y * g * -1; return pk(c, X, w + x * g / r)
    for k in range(int(q.integers(3, 5))):
        i, j = q.choice(9, 2, replace=False); d.line([p(i), p(j)], fill=255, width=int(dick))
# Todesfeld: zerbrochene Ringe, Zeichen, Dornen nach innen
def feld(d, N):
    c = N / 2; R = N * .475
    for rr, b in ((1, 7), (.965, 3), (.80, 4), (.44, 5), (.41, 2)): ringlinie(d, c, R * rr, b * N / 1536)
    for i in range(26): rune(d, c, R * .882, i * 2 * math.pi / 26, R * .05, i + 3, 7 * N / 1536)
    for i in range(7):
        w = i * 2 * math.pi / 7; w2 = w + 3 * 2 * math.pi / 7; d.line([pk(c, R * .80, w), pk(c, R * .80, w2)], fill=200, width=int(4 * N / 1536))
        d.polygon([pk(c, R * .80, w - .05), pk(c, R * .80, w + .05), pk(c, R * .50, w)], fill=235)
        d.ellipse([*map(lambda v: v - R * .035, pk(c, R * .44, w)), *map(lambda v: v + R * .035, pk(c, R * .44, w))], fill=255)
    for i in range(5):
        q = np.random.default_rng(50 + i); w = i * 1.2566 + .4; p = pk(c, R * .38, w)
        for k in range(6): s = pk(c, R * (.38 - .055 * (k + 1)), w + q.uniform(-.25, .25)); d.line([p, s], fill=220, width=int(5 * N / 1536)); p = s
n = 1024; f = kreis(n, feld); r, w = polar(n); z = rausch(n, 6, 8, 55); bruch = glatt(.30, .46, z)
jpg((f * (0.25 + 0.95 * bruch) + 0.16 * z * glatt(1, .5, r) + .12 * np.exp(-((r - .95) * 14) ** 2)) * glatt(1, .97, r), 'feld')
n = 512; r, w = polar(n); z = rausch(n, 6, 6, 56); tga(np.zeros((n, n)), glatt(1.0, .84, r + .05 * (z - .5)) * (.55 + .6 * z), 'feldtief')
# Gold: ruhig, acht Blaetter, feine Linien
def gold(d, N):
    c = N / 2; R = N * .47
    for rr, b in ((1, 5), (.96, 2), (.70, 3), (.30, 4)): ringlinie(d, c, R * rr, b * N / 1536)
    for i in range(8):
        w = i * math.pi / 4; p = pk(c, R * .50, w); d.ellipse([p[0] - R * .20, p[1] - R * .20, p[0] + R * .20, p[1] + R * .20], outline=230, width=int(4 * N / 1536))
        d.line([pk(c, R * .30, w), pk(c, R * .96, w)], fill=170, width=int(3 * N / 1536)); d.polygon([pk(c, R * .84, w - .06), pk(c, R * .93, w), pk(c, R * .84, w + .06), pk(c, R * .77, w)], fill=255)
    for i in range(48): w = i * math.pi / 24 + .0327; d.line([pk(c, R * .97, w), pk(c, R * .99, w)], fill=255, width=int(8 * N / 1536))
n = 512; r, w = polar(n); jpg((kreis(n, gold) + .18 * np.exp(-(r * 2.2) ** 2)) * glatt(1, .97, r), 'gold')

# ---- Zeichen fuer das Rad: runde Scheibe, dunkle Seite rot, helle Seite blau
def icon(wort, farbe, male):
    N = 512; im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im); male(d, N); s = np.asarray(im) / 255.0; g = np.asarray(im.filter(ImageFilter.GaussianBlur(16))) / 255.0
    r, w = polar(N); scheibe = glatt(.97, .95, r); rand = np.exp(-((r - .90) * 30) ** 2) + .35 * np.exp(-((r - .90) * 9) ** 2); z = rausch(N, 5, 6, len(wort))
    out = np.zeros((N, N, 4)); f = np.array(farbe)
    for k in range(3): out[..., k] = np.clip(f[k] * (.10 + .20 * (1 - r) + .10 * z) + rand * f[k] * .95 + g * f[k] * 1.0 + s * (.72 + .28 * f[k]), 0, 1)
    out[..., 3] = scheibe; Image.fromarray((out * 255).astype(np.uint8), 'RGBA').resize((128, 128), Image.LANCZOS).save(f'{Z}/i_{wort}.tga')
ROT = (1, .20, .14); BLAU = (.35, .72, 1)
def L(d, p, b=20, f=255): d.line(p, fill=f, width=b, joint='curve')
def i_schrei(d, N):
    d.polygon([(120, 150), (190, 130), (232, 170), (250, 240), (222, 268), (250, 300), (220, 380), (150, 390), (110, 330)], fill=255); d.polygon([(200, 232), (262, 226), (262, 316), (204, 300)], fill=0)
    d.ellipse([168, 178, 196, 200], fill=0)
    for k, r in enumerate((70, 120, 170)): d.arc([262 - r, 270 - r, 262 + r, 270 + r], -42, 42, fill=255, width=22 - 3 * k)
def i_sturm(d, N):
    for x, y, r in ((170, 200, 56), (240, 165, 72), (320, 195, 62), (365, 225, 40), (140, 228, 38)): d.ellipse([x - r, y - r, x + r, y + r], fill=230)
    d.rectangle([130, 215, 380, 262], fill=230); d.polygon([(262, 240), (196, 340), (246, 336), (214, 432), (318, 306), (262, 312), (306, 240)], fill=255); L(d, [(150, 285), (128, 345), (150, 345), (134, 396)], 13); L(d, [(366, 285), (392, 340), (370, 344), (384, 390)], 13)
def i_mahl(d, N):
    d.ellipse([196, 196, 316, 316], outline=255, width=16); d.ellipse([240, 214, 272, 246], fill=255); d.polygon([(232, 256), (280, 256), (292, 306), (220, 306)], fill=255)
    for a in range(3):
        for k in range(26): w = a * 2.094 + k * .058; r = 92 + k * 2.6; p = pk(256, r, w); b = 13 * (1 - k / 30); d.ellipse([p[0] - b, p[1] - b, p[0] + b, p[1] + b], fill=255)
    for w, r, b in ((.9, 176, 17), (2.7, 168, 13), (4.6, 178, 19), (5.5, 160, 10)): p = pk(256, r, w); d.polygon([pk(p[0], b, 0), (p[0] + b * .3, p[1] + b), (p[0] - b, p[1] + b * .4), (p[0] - b * .5, p[1] - b)], fill=255)
def i_feld(d, N):
    d.ellipse([92, 270, 420, 400], outline=255, width=15); d.ellipse([140, 292, 372, 378], outline=220, width=8)
    d.ellipse([196, 118, 316, 238], fill=255); d.rectangle([222, 222, 290, 268], fill=255); d.ellipse([216, 160, 248, 196], fill=0); d.ellipse([264, 160, 296, 196], fill=0); d.polygon([(256, 200), (246, 222), (266, 222)], fill=0)
    for x in (240, 256, 272): L(d, [(x, 246), (x, 268)], 5, 0)
    for x in (150, 362): L(d, [(x, 320), (x + 14, 280), (x - 8, 246), (x + 8, 205)], 11)
def i_qual(d, N):
    for x, f in ((186, 105), (326, 105), (256, 255)): d.ellipse([x - 44, 112, x + 44, 208], fill=f); d.polygon([(x - 74, 392), (x - 52, 226), (x + 52, 226), (x + 74, 392)], fill=f)
    L(d, [(206, 250), (180, 180), (216, 140)], 22); L(d, [(306, 250), (332, 180), (296, 140)], 22); L(d, [(250, 112), (262, 150), (246, 176), (260, 208)], 8, 0)
def i_seuche(d, N):
    d.ellipse([206, 206, 306, 306], fill=255); d.ellipse([232, 232, 256, 256], fill=0); d.ellipse([266, 262, 282, 278], fill=0)
    for k in range(9): w = k * .698; L(d, [pk(256, 50, w), pk(256, 96, w)], 15); p = pk(256, 104, w); d.ellipse([p[0] - 15, p[1] - 15, p[0] + 15, p[1] + 15], fill=255)
    for w in (.35, 2.4, 4.5): p = pk(256, 168, w); d.ellipse([p[0] - 24, p[1] - 24, p[0] + 24, p[1] + 24], fill=235); L(d, [pk(256, 118, w), pk(256, 150, w)], 8, 200)
def i_medit(d, N):
    d.ellipse([222, 138, 290, 210], fill=255); d.polygon([(200, 330), (218, 222), (294, 222), (312, 330)], fill=255); d.polygon([(120, 372), (206, 312), (306, 312), (392, 372), (330, 392), (182, 392)], fill=255)
    for k in range(9): w = -math.pi + k * math.pi / 8; L(d, [pk(256, 118, w)[0:1] + (pk(256, 118, w)[1] - 40,), (pk(256, 160, w)[0], pk(256, 160, w)[1] - 40)], 11)
def i_tuta(d, N):  # offene Hand, ein Blitz laeuft hinein und bleibt
    d.rounded_rectangle([186, 236, 326, 388], 46, fill=255)
    for x, o in ((186, 176), (222, 150), (258, 154), (294, 186)): d.rounded_rectangle([x, o, x + 31, 290], 15, fill=255)
    d.line([(196, 340), (138, 268)], fill=255, width=34); d.ellipse([121, 251, 155, 285], fill=255); d.ellipse([222, 276, 290, 344], fill=0); d.ellipse([240, 294, 272, 326], fill=255)
    for w in (-2.62, -1.57, -.52): L(d, [pk(266, 222, w), pk(266, 180, w + .10), pk(266, 184, w - .05), pk(266, 138, w)], 12)
for w, f, m in (('schrei', ROT, i_schrei), ('sturm', ROT, i_sturm), ('mahl', ROT, i_mahl), ('feld', ROT, i_feld), ('qual', ROT, i_qual), ('seuche', ROT, i_seuche), ('medit', BLAU, i_medit), ('tuta', BLAU, i_tuta)): icon(w, f, m)
