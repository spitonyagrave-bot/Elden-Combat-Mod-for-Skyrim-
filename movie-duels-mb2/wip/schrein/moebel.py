# furniture and fittings (meshes), all built around their own origin, front = -y (south). Collision = clip brushes.
import math, random
import numpy as np
from bau import norm

def clip(b, *q): b.box(*q, 'x_clip')

def gelaender(b, p0, p1, h=40, sh='m_dunkel', licht=None, feld=True, clipp=True, grob=False):
    """railing from p0 to p1 (floor height), posts, two bars, plates"""
    p0, p1 = np.array(p0, float), np.array(p1, float); d = p1 - p0; L = math.hypot(d[0], d[1]); yaw = math.degrees(math.atan2(d[1], d[0])); st = math.degrees(math.atan2(d[2], L)); n = max(1, round(L / 80))
    with b.an(*p0, yaw):
        z = lambda x: d[2] * x / L
        for i in range(n + 1):
            x = min(max(L * i / n, 2.5), L - 2.5); b.kasten(sh, x - 2.5, -3, z(x) - 2, x + 2.5, 3, z(x) + h, 0)
        for zz, r in ((h, 2.6), (h * .52, 1.4)): b.rohr('m_stahl' if zz == h else sh, [(0, 0, zz), (L, 0, zz + d[2])], r, 4 if grob else 6 if zz == h else 4, fein=200)
        b.quad('m_warn', (0, -3.2, 1), (L, -3.2, 1 + d[2]), (L, -3.2, 9 + d[2]), (0, -3.2, 9), (0, 0, L / 64, 1)); b.quad('m_warn', (L, 3.2, 1 + d[2]), (0, 3.2, 1), (0, 3.2, 9), (L, 3.2, 9 + d[2]), (0, 0, L / 64, 1))
        if feld:
            for i in range(n):
                a, e = L * i / n + 9, L * (i + 1) / n - 9; zz = z(a); b.kasten(sh, a, -1, zz + 12, e, 1, zz + h * .45, 0) if abs(d[2]) < 1 else None
        if clipp and abs(d[2]) < 1: b.box(0, -3, 0, L, 3, h + 4, 'x_clip')

def kiste(b, x, y, z=0, yaw=0, s=48, art='p_kiste', h=None):
    h = h or s
    with b.an(x, y, z, yaw):
        q = s / 2; b.kasten(art, -q, -q, 0, q, q, h, 2.2, gr=(s, h), uv=(0, 0, 1, 1)); clip(b, -q, -q, 0, q, q, h)

def kiste_lang(b, x, y, z=0, yaw=0, l=110, t=40, h=36, art='p_kiste_rot'):
    with b.an(x, y, z, yaw):
        b.kasten(art, -l / 2, -t / 2, 4, l / 2, t / 2, h, 3, uv=(0, 0, 1, 1), flaechen={'w': ('m_dunkel', None), 'e': ('m_dunkel', None)})
        for s in (-1, 1): b.kasten('m_schwarz', s * l * .33 - 5, -t / 2 - 1.5, 0, s * l * .33 + 5, t / 2 + 1.5, h + 1.5, 1)
        clip(b, -l / 2, -t / 2, 0, l / 2, t / 2, h)

def fass(b, x, y, z=0, sh='m_rot', r=14, h=46):
    with b.an(x, y, z, (x * 7 + y * 3) % 360):
        b.dreh(sh, [(0, 0), (r, 0), (r + 1, 2), (r + 1, 5), (r, 7), (r, h * .5 - 3), (r + 1.2, h * .5), (r, h * .5 + 3), (r, h - 7), (r + 1, h - 5), (r + 1, h - 1), (r - 2, h), (r - 3, h - 2), (0, h - 2)], 16); b.dreh('m_stahl', [(3, h - 2), (3, h + 1), (0, h + 1)], 8)
        clip(b, -r * .8, -r * .8, 0, r * .8, r * .8, h)

def konsole(b, x, y, z=0, yaw=0, w=96, schirme=('s_gruen1', 's_gruen2'), hoch=True, licht='l_gruen', farbe=(.45, 1, .55), stark=60, style=None, koerper='m_dunkel'):
    """desk with sloped keys and screens above it"""
    with b.an(x, y, z, yaw):
        q = w / 2; F = koerper
        b.kasten(F, -q, -2, 0, q, 22, 30, 1.5); b.kasten('m_schwarz', -q + 3, -8, 4, q - 3, -2, 24, 1)
        for s in (-1, 1):  # side cheeks
            pr = [(-20, 27), (-20, 32), (6, 43), (22, 47), (22, 0), (-2, 0), (-2, 24)]
            for k, o in ((s * q, 1), (s * (q - 4), -1)):
                p = [(k, a, c) for a, c in pr]; m = (k, 8, 24)
                for i in range(len(p)): t = (m, p[i], p[(i + 1) % len(p)]); b.tri(F, t if s * o > 0 else (t[0], t[2], t[1]), ((0, 0), (.2, 0), (.2, .2)))
        b.quad('p_konsole', (-q + 2, -19, 30), (q - 2, -19, 30), (q - 2, 6, 41), (-q + 2, 6, 41), (0, 0, max(1, round(w / 64)), 1)); b.quad(F, (-q + 2, -2, 22), (q - 2, -2, 22), (q - 2, -19, 28.5), (-q + 2, -19, 28.5)); b.quad(F, (-q + 2, -19, 28.5), (q - 2, -19, 28.5), (q - 2, -19, 30), (-q + 2, -19, 30))
        if hoch:
            b.kasten(F, -q + 2, 8, 30, q - 2, 24, 92, 2); n = len(schirme); ww = (w - 12) / n
            for i, s in enumerate(schirme):
                a = -q + 6 + i * ww; b.kasten('m_schwarz', a, 4, 47, a + ww - 3, 9, 88, 1.2); b.quad(s, (a + 3, 3.8, 50), (a + ww - 6, 3.8, 50), (a + ww - 6, 3.8, 85), (a + 3, 3.8, 85), (0, 0, 1, 1))
            b.kasten(licht, -q + 8, 10, 92, q - 8, 13, 93.5, 0)
        clip(b, -q, -14, 0, q, 24, 92 if hoch else 40)
        if stark: b.licht((0, -26, 64), stark, farbe, style)

def stuhl(b, x, y, z=0, yaw=0):
    with b.an(x, y, z, yaw):
        L = 'm_leder'; b.dreh('m_schwarz', [(0, 0), (13, 0), (13, 1.5), (4, 4), (2.6, 6), (2.6, 17), (0, 17)], 10)
        b.kasten(L, -11, -11, 17, 11, 10, 22, 1.8); b.kasten('m_schwarz', -12, -10, 15, 12, 11, 17.2, .8)
        with b.an(0, 9, 21, 0, 0, -9): b.kasten(L, -11, 0, 0, 11, 4.5, 36, 1.8); b.kasten('m_schwarz', -12, 4, -4, 12, 7, 37, 1.2); b.kasten(L, -8, -1.5, 27, 8, 2, 35, 1)
        for s in (-1, 1): b.kasten('m_schwarz', s * 13 - 1.5, -8, 28, s * 13 + 1.5, 9, 31, .7); b.kasten('m_schwarz', s * 13 - 1, 4, 17, s * 13 + 1, 8, 29, 0)
        clip(b, -11, -10, 0, 11, 14, 24)

def monitor(b, x, y, z, yaw=0, s='s_gruen1', w=52, h=36, neig=14, arm=40):
    with b.an(x, y, z, yaw):
        if arm: b.rohr('m_dunkel', [(0, 0, 0), (0, 0, arm)], 2, 8)
        with b.an(0, 0, 0, 0, 0, neig):
            b.kasten('m_schwarz', -w / 2 - 3, -2, -h - 3, w / 2 + 3, 5, 3, 1.5); b.quad(s, (-w / 2, -2.3, -h), (w / 2, -2.3, -h), (w / 2, -2.3, 0), (-w / 2, -2.3, 0), (0, 0, 1, 1)); b.kasten('m_dunkel', -w / 4, 5, -h * .8, w / 4, 10, -h * .2, 1.5)

def lampe(b, p0, p1, sh='l_weiss', breit=7, tief=5, rahmen='m_dunkel', richtung=(0, 0, -1), schein=None):
    """long lamp between two points, looking to 'richtung'"""
    p0, p1, r = np.array(p0, float), np.array(p1, float), norm(richtung); a = norm(p1 - p0); q = np.cross(a, r) * breit
    A, B, C, D = p0 - q + r * tief, p1 - q + r * tief, p1 + q + r * tief, p0 + q + r * tief; g = 1.35
    n = np.cross(B - A, C - A); f = (A, B, C, D) if np.dot(n, r) > 0 else (D, C, B, A); b.quad(sh, *f, (0, 0, 1, 1))
    o = [p0 - q * g, p1 - q * g, p1 + q * g, p0 + q * g]
    for i in range(4):
        u, v = o[i], o[(i + 1) % 4]; w = [u, v, f0(v, r, tief + .8), f0(u, r, tief + .8)]; m = np.cross(np.subtract(w[1], w[0]), np.subtract(w[2], w[0])); aus = (u + v) / 2 - (p0 + p1) / 2
        w = w if np.dot(m, aus) > 0 else w[::-1]; b.quad(rahmen, *w); i2 = f[0]
    # frame lip
    I, O = [A, B, C, D], [f0(x, r, tief + .8) for x in o]
    for i in range(4):
        w = [O[i], O[(i + 1) % 4], f0(I[(i + 1) % 4], r, .8), f0(I[i], r, .8)]; m = np.cross(np.subtract(w[1], w[0]), np.subtract(w[2], w[0])); b.quad(rahmen, *(w if np.dot(m, r) > 0 else w[::-1]))
    if schein:
        m = (p0 + p1) / 2 + r * (tief + 2); L = np.linalg.norm(p1 - p0) * .5 + breit * 5; k = breit * 6; w = [m - a * L - norm(q) * k, m + a * L - norm(q) * k, m + a * L + norm(q) * k, m - a * L + norm(q) * k]; b.quad(schein, *w, (0, 0, 1, 1), fein=9999)
def f0(p, r, t): return np.asarray(p, float) + r * t

def strahl(b, oben, r0, unten, r1, sh='x_strahl', n=2):
    """beam of light: crossed soft planes from top to bottom"""
    o, u = np.array(oben, float), np.array(unten, float); a = norm(u - o); s = np.cross(a, [0, 0, 1.0]); s = np.array([1., 0, 0]) if np.linalg.norm(s) < .1 else norm(s); t = np.cross(a, s)
    for i in range(n):
        w = math.pi * i / n + .4; q = s * math.cos(w) + t * math.sin(w); b.quad(sh, u - q * r1, u + q * r1, o + q * r0, o - q * r0, (0, 0, 1, 1), fein=9999)

def rohrbuendel(b, a, e, liste, halter=128):
    """parallel pipes along x or y; liste: (offset across, height, radius, shader)"""
    a, e = np.array(a, float), np.array(e, float); d = norm(e - a); q = np.array([-d[1], d[0], 0]); L = np.linalg.norm(e - a)
    for o, h, r, sh in liste:
        v = q * o + np.array([0, 0, h]); b.rohr(sh, [a + v + d * t for t in np.linspace(0, L, max(2, int(L / 96) + 1))], r, 14 if r > 8 else 8, (128, 64 if r > 8 else 32))
        for t in np.arange(halter * .5, L, halter):  # clamps
            b.rohr('m_dunkel', [a + v + d * (t - 5), a + v + d * (t + 5)], r + 1.8, 14 if r > 8 else 8, (32, 32), True)

def schild(b, x, y, z, yaw, s, w=48, h=None):
    h = h or w
    with b.an(x, y, z, yaw): b.quad(s, (-w / 2, -.4, -h / 2), (w / 2, -.4, -h / 2), (w / 2, -.4, h / 2), (-w / 2, -.4, h / 2), (0, 0, 1, 1), fein=40)

def warnlampe(b, x, y, z, yaw=0):
    with b.an(x, y, z, yaw): b.kasten('m_dunkel', -16, -3, -5, 16, 0, 5, 1); b.kasten('l_rot', -13, -6, -3, 13, -3, 3, .8); b.quad('h_rot', (-40, -7, -26), (40, -7, -26), (40, -7, 26), (-40, -7, 26), (0, 0, 1, 1), fein=999)

def kokon(b, x, y, z=0, yaw=0, liegt=True, offen=False):
    """transport pod for one prisoner"""
    with b.an(x, y, z, yaw):
        with b.an(0, 0, 34 if liegt else 0, 0, 0, 90 if liegt else 0):
            b.kasten('m_dunkel', -21, 0, 0, 21, 26, 92, 6, flaechen={'s': (None, None)} if offen else {'s': ('p_kokon', (0, 0, 1, 1))})
            if offen:
                b.kasten('m_leder', -14, 16, 6, 14, 24, 84, 2)
                for zz in (28, 52, 70): b.kasten('m_leder', 6, -2, zz, 22, 1, zz + 5, .5)
            for s in (-1, 1): b.rohr('m_kabel', [(s * 21, 12, 86), (s * 27, 10, 70), (s * 26, 12, 40), (s * 21, 14, 26)], 2, 6)
        if liegt: b.kasten('m_schwarz', -17, -84, 0, 17, -8, 8, 1.5); clip(b, -21, -92, 0, 21, 0, 36)
        else: clip(b, -21, 0, 0, 21, 26, 92)

def spind(b, x, y, z=0, yaw=0, n=2):
    for i in range(n):
        with b.an(x, y, z, yaw):
            a = (i - n / 2) * 44; b.kasten('m_dunkel', a, 0, 0, a + 43, 24, 88, 1, flaechen={'s': ('p_spind', (0, 0, 1, 1))})
    with b.an(x, y, z, yaw): clip(b, -n * 22, 0, 0, n * 22, 24, 88)

def tisch(b, x, y, z=0, yaw=0, l=110, t=56, h=32, sh='m_dunkel', fuss='m_schwarz'):
    with b.an(x, y, z, yaw):
        b.kasten(sh, -l / 2, -t / 2, h - 5, l / 2, t / 2, h, 1.6); b.kasten('m_kante', -l / 2 - 1, -t / 2 - 1, h - 4, l / 2 + 1, t / 2 + 1, h - 1.5, 0)
        for s in (-1, 1): b.kasten(fuss, s * l * .32 - 5, -t * .3, 0, s * l * .32 + 5, t * .3, h - 5, 1.5)
        clip(b, -l / 2, -t / 2, 0, l / 2, t / 2, h)

def becher(b, x, y, z, sh='m_stahl', r=2.6, h=6.5, um=False):
    with b.an(x, y, z + (r if um else 0), 40, 0, 90 if um else 0): b.dreh(sh, [(0, 0), (r * .8, 0), (r, h), (r * .8, h), (r * .7, 1), (0, 1)], 10, (16, 16))

def hilt(b, x, y, z, yaw=0, art=0, steht=False, sh=None):
    """lightsaber hilt, five kinds"""
    A = [('m_stahl', 'm_schwarz'), ('m_bronze', 'm_schwarz'), ('m_schwarz', 'm_stahl'), ('m_stahl', 'm_bronze'), ('m_dunkel', 'm_bronze')][art % 5]; pr = [(0, 0), (1.5, 0), (1.7, .8), (1.3, 1.4), (1.3, 6), (1.6, 6.3), (1.6, 7.4), (1.2, 7.8), (1.2, 9), (1.8, 10), (1.8, 10.8), (.9, 10.6), (0, 10)]
    with b.an(x, y, z, yaw, 0 if steht else 90): b.dreh(A[0], pr, 10, (16, 16)); [b.dreh(A[1], [(1.55, 1.8 + k * 1.1), (1.75, 2.2 + k * 1.1), (1.55, 2.6 + k * 1.1)], 10, (16, 16)) for k in range(3 + art % 2)]; b.kasten('m_rot', 1.2, -.5, 6.4, 2, .5, 7.2)

def kristall(b, x, y, z, h=10, r=2.4, yaw=0, neig=0, sh='m_kyber'):
    with b.an(x, y, z, yaw, neig): b.dreh(sh, [(0, 0), (r, h * .2), (r * .85, h * .75), (0, h)], 6, (32, 32), False)

def banner(b, x, y, z, yaw=0, w=56, h=150, sh='m_rot', zeichen='z_rad'):
    """cloth hanging from a bar, slightly wavy"""
    with b.an(x, y, z, yaw):
        n = 6; P = lambda i: (-w / 2 + w * i / n, -4 - 2.2 * math.sin(i * 1.7))
        for i in range(n):
            (a, p), (c, q) = P(i), P(i + 1); b.quad(sh, (a, p, -h), (c, q, -h), (c, q, 0), (a, p, 0), (i / n, 0, (i + 1) / n, 2), fein=60)
        b.rohr('m_stahl', [(-w / 2 - 4, -4, 1), (w / 2 + 4, -4, 1)], 2, 8, kappen=True); b.quad(zeichen, (-w * .36, -7, -h * .28 - w * .36), (w * .36, -7, -h * .28 - w * .36), (w * .36, -7, -h * .28 + w * .36), (-w * .36, -7, -h * .28 + w * .36), (0, 0, 1, 1))

def karten(b, x, y, z, yaw=0, n=5):
    """a hand of cards, thrown on a table"""
    for i in range(n):
        with b.an(x + i * 3.1, y + (i * 5 % 4), z + .15 * i, yaw + i * 23 - 40): b.quad('s_grund' if i % 2 else 's_gruen3', (-2, -3, .2), (2, -3, .2), (2, 3, .2), (-2, 3, .2), (0, 0, .3, .4))

def pritsche(b, x, y, z=0, yaw=0, zwei=False, l=88, t=34):
    with b.an(x, y, z, yaw):
        for h in ((20, 76) if zwei else (20,)):
            b.kasten('m_dunkel', -l / 2, -t / 2, h - 6, l / 2, t / 2, h, 1.2); b.kasten('m_stoff', -l / 2 + 2, -t / 2 + 1, h, l / 2 - 2, t / 2 - 1, h + 5, 2); b.kasten('m_hell', l / 2 - 22, -t / 2 + 4, h + 5, l / 2 - 5, t / 2 - 4, h + 9, 2)
        for a in (-1, 1):
            for c in (-1, 1): b.kasten('m_stahl', a * (l / 2 - 2) - 2, c * (t / 2 - 2) - 2, 0, a * (l / 2 - 2) + 2, c * (t / 2 - 2) + 2, 98 if zwei else 20, .5)
        clip(b, -l / 2, -t / 2, 0, l / 2, t / 2, 82 if zwei else 25)

def uniform(b, x, y, z=0, yaw=0):
    """officer's uniform on a stand: coat, belt, cap"""
    with b.an(x, y, z, yaw):
        b.dreh('m_schwarz', [(0, 0), (14, 0), (14, 2), (2, 3), (2, 60), (0, 60)], 12); b.dreh('m_stoff', [(12, 20), (13, 22), (11, 38), (9.5, 42), (12, 54), (13.5, 60), (11, 65), (5, 67), (4.5, 70), (0, 70)], 16)
        b.dreh('m_leder', [(10.4, 39), (11, 39), (11, 43), (10.2, 43)], 16); b.kasten('m_stahl', -2.5, -12, 39, 2.5, -10, 43, .5)
        for s in (-1, 1): b.rohr('m_stoff', [(s * 11, 0, 62), (s * 15, 0, 52), (s * 15, -1, 36)], [4.5, 4, 3.4], 8, kappen=True)
        b.quad('p_konsole', (3, -12.6, 54), (9, -10.6, 54), (9, -10.6, 58), (3, -12.6, 58), (.1, .1, .35, .2)); b.dreh('m_stoff', [(0, 71), (6.4, 71), (6.4, 74), (8.4, 77.5), (0, 79)], 14); b.kasten('m_leder', -4.5, -10, 70.6, 4.5, -5, 71.6, .3)
        clip(b, -13, -13, 0, 13, 13, 76)

def gewehre(b, x, y, z, yaw=0, n=4):
    """rack with blaster rifles"""
    with b.an(x, y, z, yaw):
        b.kasten('m_dunkel', -n * 9 - 4, -4, 0, n * 9 + 4, 0, 10, 1); b.kasten('m_dunkel', -n * 9 - 4, -4, 34, n * 9 + 4, 0, 40, 1); b.kasten('l_rot', n * 9 - 4, -5, 36, n * 9, -4, 38, 0)
        for i in range(n):
            a = (i - n / 2 + .5) * 17
            if i == 2: continue
            b.kasten('m_schwarz', a - 1.8, -8, 4, a + 1.8, -3, 20, .8); b.kasten('m_schwarz', a - 1.5, -8, 18, a + 1.5, -4, 44, .5); b.rohr('m_dunkel', [(a, -6, 42), (a, -6, 54)], 1.1, 6, kappen=True); b.kasten('m_schwarz', a - .8, -12, 26, a + .8, -8, 31, .2); b.rohr('m_schwarz', [(a - 2.6, -6, 24), (a - 2.6, -6, 36)], 1, 6, kappen=True)

def tank(b, x, y, z=0, yaw=0, r=30, h=150, inhalt=None, farbe='x_holo', licht=(.35, .8, 1), hell=80):
    """glass cylinder with foot, cap and hoses"""
    with b.an(x, y, z, yaw):
        b.dreh('m_dunkel', [(0, 0), (r + 10, 0), (r + 10, 10), (r + 4, 18), (r + 4, 24), (0, 24)], 18); b.dreh('m_kante_licht' if licht[2] > .5 else 'm_kante_rot', [(r + 4.4, 14), (r + 4.4, 20)], 18, (128, 8)); b.dreh('m_dunkel', [(r + 4, h - 26), (r + 10, h - 18), (r + 10, h - 6), (r - 6, h), (0, h)], 18); b.dreh('m_dunkel', [(0, h - 26), (r + 4, h - 26)], 18)
        b.dreh('x_glas', [(r, 24), (r, h - 26)], 18); b.dreh(farbe, [(r - 1.5, 24), (r - 1.5, h - 26)], 18, (96, 96)); [b.rohr('m_kabel', [(s * r * .6, r * .5, h - 4), (s * r * .8, r + 8, h + 14), (s * r, r + 20, h - 10), (s * r, r + 22, 0)], 3, 6) for s in (-1, 1)]
        clip(b, -r * .85, -r * .85, 0, r * .85, r * .85, h); b.licht((0, -r - 14, h * .5), hell, licht)
        if inhalt: inhalt()

def holocron(b, x, y, z, s=5, rot=False, yaw=20):
    """cube (Jedi) or pyramid (Sith)"""
    k, l = ('m_schwarz', 'l_rot') if rot else ('m_bronze', 'l_kalt')
    with b.an(x, y, z, yaw):
        if rot:
            for i in range(4):
                a, c = math.radians(45 + 90 * i), math.radians(135 + 90 * i); p, q = (s * 1.4 * math.cos(a), s * 1.4 * math.sin(a)), (s * 1.4 * math.cos(c), s * 1.4 * math.sin(c)); b.tri(k, ((*p, 0), (*q, 0), (0, 0, s * 2.1)), ((0, 1), (1, 1), (.5, 0))); m = lambda v, t, zz: (v[0] * t * 1.02, v[1] * t * 1.02, zz); b.tri(l, (m(p, .62, s * .45), m(q, .62, s * .45), (0, 0, s * 1.62)), ((0, 1), (1, 1), (.5, 0)))
        else:
            b.kasten(k, -s, -s, 0, s, s, 2 * s, s * .28)
            for i in range(4):
                with b.an(0, 0, s, 90 * i): b.quad(l, (-s * .5, -s - .1, 0), (0, -s - .1, -s * .5), (s * .5, -s - .1, 0), (0, -s - .1, s * .5))
            b.quad(l, (-s * .5, 0, 2 * s + .1), (0, -s * .5, 2 * s + .1), (s * .5, 0, 2 * s + .1), (0, s * .5, 2 * s + .1))

def sockel(b, x, y, z=0, h=40, r=15, sh='w_stein', licht='l_bern'):
    with b.an(x, y, z): b.dreh('m_schwarz', [(0, 0), (r + 3, 0), (r + 3, 5), (r, 8), (r - 2, h - 6), (r + 1, h - 3), (r + 1, h), (0, h)], 12, (64, 64)); b.dreh(licht, [(r + 1.3, h - 2.4), (r + 1.3, h - 1.2)], 12); clip(b, -r, -r, 0, r, r, h)

def regal(b, x, y, z=0, yaw=0, w=120, h=130, t=26, zufall=None):
    """shelf with boxes, books and one or two odd things"""
    with b.an(x, y, z, yaw):
        for s in (-1, 1): b.kasten('m_dunkel', s * w / 2 - 3, -t, 0, s * w / 2 + 3, 0, h, 1)
        b.kasten('m_schwarz', -w / 2, -2, 0, w / 2, 0, h, 0)
        for k in range(4):
            zz = 4 + k * (h - 8) / 4; b.kasten('m_kante', -w / 2, -t, zz - 3, w / 2, -2, zz, .5); a = -w / 2 + 6
            while a < w / 2 - 14 and zufall:
                c = zufall.random(); q = zufall.uniform(4, 16); 
                if c < .5: b.kasten(zufall.choice(['m_leder', 'm_stoff', 'm_rot', 'm_dunkel', 'm_bronze']), a, -t + 4, zz, a + q * .5, -5, zz + zufall.uniform(12, 24), .6); a += q * .5 + .4
                elif c < .8: b.kasten(zufall.choice(['p_kiste', 'm_hell', 'm_schwarz']), a, -t + 3, zz, a + q + 6, -5, zz + zufall.uniform(8, 16), 1); a += q + 8
                else: a += 12
        clip(b, -w / 2, -t, 0, w / 2, 0, h)

def maske(b, x, y, z, yaw=0, art=0):
    """trophy: helmet or mask on a short rod"""
    with b.an(x, y, z, yaw):
        b.rohr('m_stahl', [(0, 0, 0), (0, 0, 8)], 1.2, 6); A = ('m_hell', 'm_bronze', 'm_schwarz', 'm_gruen')[art % 4]
        b.dreh(A, [(5, 8), (8, 11), (8.6, 17), (7.6, 23), (4, 27), (0, 28)], 14, (48, 48)); b.kasten('m_schwarz', -5.6, -8.9, 15.5, 5.6, -7, 18.5, .5); b.kasten('m_schwarz', -1, -9.2, 10, 1, -7, 16, .3)
        if art % 2: [b.rohr(A, [(s * 6.4, -2, 23), (s * 8, -2.4, 26), (s * 8.4, -2, 29)], [1.6, 1, .2], 6) for s in (-1, 1)]

def droide(b, x, y, z):
    """black ball that asks questions"""
    with b.an(x, y, z):
        b.dreh('m_schwarz', [(0, -17), (8, -15), (14, -9), (16.5, -1.6), (16.5, 1.6), (14, 9), (8, 15), (0, 17)], 18, (64, 64)); b.dreh('m_stahl', [(16.8, -1.4), (17.4, 0), (16.8, 1.4)], 18, (32, 32)); b.dreh('l_rot', [(0, -17.4), (3, -17)], 10)
        for i, l in enumerate((16, 22, 13)): a = math.radians(40 + 110 * i); b.rohr('m_stahl', [(14 * math.cos(a), 14 * math.sin(a), 0), ((14 + l) * math.cos(a), (14 + l) * math.sin(a), -2)], [1.2, .2], 6)
        with b.an(0, 0, 0, 200): b.kasten('l_rot', 15, -3, 4, 17, 3, 7, .5)
