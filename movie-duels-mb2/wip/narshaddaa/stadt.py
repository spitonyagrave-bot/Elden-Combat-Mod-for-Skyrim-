# Bauteile der Stadt: Neon, Laternen, Kabel, Planen, Tische, Automaten, Figuren aus Licht
import math, random
import numpy as np
from bau import norm
from moebel import *
import shader
N = {k: tuple(x / 255 for x in v) for k, v in shader.NEON.items()}
R2 = random.Random(5)

def flaeche(b, sh, p0, p1, z0, z1, uv=(0, 0, 1, 1), fein=88):   # stehende Flaeche von p0 nach p1, zeigt nach rechts der Laufrichtung
    b.quad(sh, (*p0, z0), (*p1, z0), (*p1, z1), (*p0, z1), uv, fein=fein)

def neon(b, x, y, z, yaw, s, w, h, f='magenta', stark=170, zwei=False, boden=None, arm=0, dick=5, weit=46, style=None, schein=1.5):
    """Schild, Mitte (x, y, z), zeigt nach -y der Drehung; f = Lichtfarbe; boden = Hoehe des nassen Bodens fuer das Spiegelbild"""
    with b.an(x, y, z, yaw):
        q, r = w / 2, h / 2; b.kasten('m_dunkel', -q - 3, 0, -r - 3, q + 3, dick, r + 3, 1.5)
        seiten = (0, 180) if zwei else (0,)
        for t in seiten:
            with b.an(0, 0 if t == 0 else dick, 0, t):
                flaeche(b, s, (-q, -.6), (q, -.6), -r, r, fein=9999)
                flaeche(b, 'h_' + f, (-q * schein - 14, -3), (q * schein + 14, -3), -r * schein - 14, r * schein + 14, fein=9999)
                if stark: b.licht((0, -weit, 0), stark, N[f], style)
                if boden is not None:
                    d = z - boden; L = min(260, 70 + d * .8); a = min(120, d * .35); b.quad('p_' + f, (-q - 10, -a - L, boden - z + .6), (q + 10, -a - L, boden - z + .6), (q + 10, -a, boden - z + .6), (-q - 10, -a, boden - z + .6), (0, 0, 1, 1), fein=9999)
        if arm:
            for s2 in (-1, 1): b.rohr('m_schwarz', [(-q - arm, dick / 2, s2 * r * .6), (-q, dick / 2, s2 * r * .6)], 2, 6)

def roehre(b, pfad, f='cyan', r=1.8, stark=0, jede=1, style=None, seg=6):   # nackte Leuchtroehre
    b.rohr('l_' + f, pfad, r, seg, fein=9999)
    if stark:
        for p in pfad[::jede]: b.licht(p, stark, N[f], style)

def pfuetze(b, x, y, z, f, w=60, l=170, yaw=0):
    with b.an(x, y, z + .7, yaw): b.quad('p_' + f, (-w / 2, -l / 2, 0), (w / 2, -l / 2, 0), (w / 2, l / 2, 0), (-w / 2, l / 2, 0), (0, 0, 1, 1), fein=9999)

def dampf(b, x, y, z, w=70, h=170):
    for a in (20, 80, 140):
        with b.an(x, y, z, a): flaeche(b, 'x_dampf', (-w / 2, 0), (w / 2, 0), 0, h, fein=9999)

def laterne(b, x, y, z, kette=60, k=1.0, stark=170, style=32):
    """goldene Haengelaterne, z = Unterkante"""
    with b.an(x, y, z):
        b.dreh('m_gold', [(0, 0), (9 * k, 2), (12 * k, 10 * k), (13 * k, 12 * k)], 8, glatt=False); b.dreh('l_bern', [(12 * k, 12 * k), (17 * k, 58 * k)], 8, glatt=False); b.dreh('m_gold', [(18 * k, 58 * k), (24 * k, 62 * k), (22 * k, 70 * k), (8 * k, 84 * k), (0, 86 * k)], 8, glatt=False)
        for i in range(8): a = math.radians(45 * i); c, s = math.cos(a), math.sin(a); b.rohr('m_gold', [(12.4 * k * c, 12.4 * k * s, 10 * k), (17.6 * k * c, 17.6 * k * s, 60 * k)], 1.3, 4)
        b.rohr('m_bronze', [(0, 0, 84 * k), (0, 0, 84 * k + kette)], 1.4, 5)
        for a in (0, 90):
            with b.an(0, 0, 35 * k, a): flaeche(b, 'h_bern', (-58 * k, 0), (58 * k, 0), -62 * k, 62 * k, fein=9999)
        b.licht((0, 0, -16), stark, N['bern'], style)

def strassenlampe(b, x, y, z, yaw=0, h=170, f='kalt', stark=230):
    with b.an(x, y, z, yaw):
        b.dreh('m_schwarz', [(0, 0), (10, 0), (10, 8), (5, 14), (3.4, h), (0, h)], 8); b.rohr('m_schwarz', [(0, 0, h - 4), (0, -14, h + 10), (0, -44, h + 12)], 3, 6); b.kasten('m_dunkel', -9, -66, h + 8, 9, -36, h + 16, 2)
        b.quad('l_' + f, (-6, -63, h + 7.6), (-6, -39, h + 7.6), (6, -39, h + 7.6), (6, -63, h + 7.6), fein=999); strahl(b, (0, -51, h + 7), 12, (0, -58, 2), 60, 'x_strahl', 2); b.licht((0, -52, h - 2), stark, N[f]); clip(b, -8, -8, 0, 8, 8, h)

def kabel(b, a, e, durch=26, n=1, sh='m_kabel'):
    for i in range(n): b.seil(sh, (a[0], a[1] + i * 5, a[2] - i * 6), (e[0], e[1] + i * 9 - 4, e[2] - i * 4), durch + i * 9, 1.2, 9, 5)

def plane(b, x0, y0, x1, y1, z0, z1, sh='m_plane', sack=14, n=6):
    """Stoffbahn zwischen zwei Seiten (x0 hoch z0, x1 hoch z1), haengt durch"""
    P = lambda i, j: (x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n, z0 + (z1 - z0) * i / n - sack * 4 * (i / n) * (1 - i / n) - 5 * math.sin(j * 2.1 + i))
    for i in range(n):
        for j in range(n): b.quad(sh, P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1), (i / 2, j / 2, i / 2 + .5, j / 2 + .5), fein=999)

def klima(b, x, y, z, yaw=0, w=54, h=44, t=30):
    with b.an(x, y, z, yaw): b.kasten('m_hell' if (x + z) % 2 else 'm_dunkel', -w / 2, -t, 0, w / 2, 0, h, 2, flaechen={'s': ('p_kiste', (0, 0, 1, 1))}); b.dreh('m_schwarz', [(0, 0), (1, 0)], 4); b.rohr('m_rohr', [(w / 2 - 8, -6, h), (w / 2 - 8, -6, h + 26), (w / 2 - 8, 2, h + 30)], 3, 6)

def balkon(b, x, y, z, yaw=0, w=130, t=50, licht=None):
    with b.an(x, y, z, yaw):
        b.kasten('m_dunkel', -w / 2, -t, -8, w / 2, 0, 0, 2); gelaender(b, (-w / 2 + 2, -t + 3, 0), (w / 2 - 2, -t + 3, 0), 38, clipp=False, grob=True)
        for s in (-1, 1): b.rohr('m_schwarz', [(s * w * .4, 0, -44), (s * w * .4, -t + 6, -8)], 2.4, 5)
        if licht: b.kasten('l_' + licht, -w / 2 + 6, -t - .8, -6, w / 2 - 6, -t, -3, 0)

def markise(b, x, y, z, yaw=0, w=140, t=56, sh='m_plane_rot'):
    with b.an(x, y, z, yaw):
        for i in range(6):
            a, c = -w / 2 + w * i / 6, -w / 2 + w * (i + 1) / 6; s = sh if i % 2 else 'm_gold' if sh == 'm_plane_rot' else 'm_hell'; [b.quad(s, *(q if k else q[::-1]), (0, 0, .4, 1), fein=60) for k in (0, 1) for q in [((a, -t, -20), (c, -t, -20), (c, 0, 0), (a, 0, 0))]]; b.quad(s, (a, -t, -30), (c, -t, -30), (c, -t, -20), (a, -t, -20), (0, 0, .4, .2), fein=60)

def ring3(b, sh, r, z, d=3, seg=28): b.dreh(sh, [(r, z - d / 2), (r + d / 2, z), (r, z + d / 2)], seg, um=6)

def holofigur(b, x, y, z, h=180, sh='x_holo', yaw=0, twi=True, arm=0, sockel=True, stark=200, f='cyan'):
    """Taenzerin aus Licht in langem Kleid; h = Groesse"""
    k = h / 100.0
    with b.an(x, y, z, yaw):
        with b.an(0, 0, 0, 0, 0, 0):
            P = lambda *q: [(a * k, c * k) for a, c in q]
            b.dreh(sh, P((13, 0), (11, 8), (8, 24), (7.4, 38), (8.6, 48), (8.4, 53), (6.4, 60), (6.6, 66), (8.4, 72), (8.2, 77), (5, 81), (2.4, 82.5), (2.3, 86)), 18, um=4)
            b.dreh(sh, P((0, 84.6), (3.4, 86.5), (4.8, 90.5), (4.6, 95), (2.8, 98.6), (0, 99.6)), 14, um=2)
            for s, q in ((1, [(7.6, 0, 76), (13, -4, 84), (17, -8, 95), (15, -9, 108)]), (-1, [(-7.6, 0, 76), (-17, -5, 74), (-26, -9, 79), (-34, -12, 86)])): b.rohr(sh, [(a * k, c * k, d * k) for a, c, d in q], [2.2 * k, 1.9 * k, 1.5 * k, .9 * k], 8, fein=999)
            if twi:
                for s in (-1, 1): b.rohr(sh, [(s * a * k, c * k, d * k) for a, c, d in ((3, 1.5, 95), (6, 6, 90), (7, 7.6, 80), (6.4, 7, 68), (7.6, 9, 57))], [2.6 * k, 2.8 * k, 2.4 * k, 1.7 * k, .5 * k], 8, fein=999)
        if sockel:
            b.dreh('m_dunkel', [(0, -10), (17 * k, -10), (17 * k, -4), (14 * k, 0), (0, 0)], 20); b.dreh('l_' + f, [(14.6 * k, -1.5), (15.6 * k, -2.8)], 20)
        for r in (.0, 90): 
            with b.an(0, 0, 0, r): flaeche(b, 'h_' + f, (-44 * k, 0), (44 * k, 0), -12 * k, 112 * k, fein=9999)
        if stark: b.licht((0, -26 * k, 50 * k), stark, N[f]); b.licht((0, 26 * k, 50 * k), stark * .7, N[f])

def hocker(b, x, y, z=0, yaw=0, rot=True):
    with b.an(x, y, z, yaw): b.dreh('m_gold', [(0, 0), (9, 0), (9, 2), (2.4, 5), (2.4, 16), (0, 16)], 10); b.dreh('m_leder_rot' if rot else 'm_leder', [(0, 16), (11, 16), (12, 18.5), (11, 21), (0, 22)], 12)

def spieltisch(b, x, y, z=0, yaw=0, style=32, plaetze=(0, 60, 120, 180, 240, 300)):
    """Sabacc: Filz, Lederrand, Karten, Chips, Hologramm in der Mitte, Laterne darueber"""
    with b.an(x, y, z, yaw):
        b.dreh('m_holz', [(0, 0), (26, 0), (26, 4), (14, 10), (12, 26), (20, 30), (52, 31)], 18); b.dreh('m_leder_rot', [(50, 30), (57, 31), (59, 34), (56, 37), (50, 36)], 24); b.dreh('m_gold', [(57.5, 30.5), (59.6, 32), (59.6, 33)], 24)
        for i in range(24):
            a, c = (2 * math.pi * (i + e) / 24 for e in (0, 1)); u = lambda w, r: (.5 + r / 104 * math.cos(w), .5 - r / 104 * math.sin(w)); b.tri('m_filz', ((0, 0, 35), (51 * math.cos(a), 51 * math.sin(a), 35), (51 * math.cos(c), 51 * math.sin(c), 35)), (u(0, 0), u(a, 51), u(c, 51)), fein=999)
        b.dreh('m_gold', [(9, 35), (9, 38), (6, 39), (0, 39)], 14); b.quad('s_holo_tisch', (-16, -16, 40), (16, -16, 40), (16, 16, 40), (-16, 16, 40), (0, 0, 1, 1), fein=999); strahl(b, (0, 0, 70), 14, (0, 0, 40), 5, 'x_strahl', 2)
        for i in plaetze:
            a = math.radians(i); c, s = math.cos(a), math.sin(a); hocker(b, 82 * c, 82 * s, 0)
            for k in range(2):
                with b.an(37 * c - 5 * s * (k - .5) * 2, 37 * s + 5 * c * (k - .5) * 2, 35.4 + k * .1, i + 90 + 14 * k): b.quad('s_grund_karte' if False else 's_slot1', (-3.4, -5, 0), (3.4, -5, 0), (3.4, 5, 0), (-3.4, 5, 0), (.1, .25, .34, .7), fein=99)
            for k in range(3): b.dreh('m_chip', [(0, 0)], 3) if False else None
            with b.an(42 * c + 12 * s, 42 * s - 12 * c, 35.2): b.dreh('m_chip' if i % 120 else 'm_gold', [(2.6, 0), (2.6, 2 + (i // 60) % 4 * 1.4), (0, 2 + (i // 60) % 4 * 1.4)], 9, (16, 8))
        clip(b, -44, -44, 0, 44, 44, 37)
    if style is not None: b.licht((x, y, z + 92), 150, N['cyan'])

def automat(b, x, y, z=0, yaw=0, art=1):
    """Spielautomat, zeigt nach -y"""
    with b.an(x, y, z, yaw):
        b.kasten('m_schwarz', -19, 0, 0, 19, 30, 34, 2); b.kasten('m_gold', -20, -8, 30, 20, 4, 36, 1.5); b.kasten('m_schwarz', -19, 4, 34, 19, 30, 84, 3); b.kasten('m_gold', -20, 3, 82, 20, 30, 88, 2)
        b.quad(f's_slot{art}', (-16, 1.6, 40), (16, 1.6, 40), (16, 3.4, 80), (-16, 3.4, 80), (0, 0, 1, 1), fein=999); b.kasten('l_lila', -19.6, -.5, 4, -18, .5, 30, 0); b.kasten('l_lila', 18, -.5, 4, 19.6, .5, 30, 0)
        for i in range(4): b.dreh('l_' + ('gelb', 'rot', 'cyan', 'gruen')[i], [(0, 0)], 3) if False else b.kasten('l_' + ('gelb', 'rot', 'cyan', 'gruen')[i], -14 + i * 8, -5, 36, -9 + i * 8, -1, 37.4, .4)
        b.rohr('m_stahl', [(21, 8, 46), (27, 4, 50), (27, 0, 66)], 1.6, 6); b.dreh('l_gruen', [(0, 88), (6, 88), (3, 100), (0, 102)], 10); flaeche(b, 'h_lila', (-46, 1), (46, 1), 20, 104, fein=999); hocker(b, 0, -34); clip(b, -20, -8, 0, 20, 30, 90)

def flasche(b, x, y, z, i=0):
    f = ('l_cyan', 'l_magenta', 'l_gruen', 'l_orange', 'm_gold', 'l_lila', 'l_gelb')[i % 7]; h = 9 + i * 5 % 7; b.dreh(f, [(0, z), (2.4, z), (2.4, z + h * .6), (.9, z + h * .75), (.9, z + h), (0, z + h)], 7, glatt=True) if False else None
    with b.an(x, y, z): b.dreh(f, [(2.4, 0), (2.4, h * .6), (.9, h * .75), (.9, h), (0, h)], 7)

def sofa(b, x, y, z=0, yaw=0, l=120):
    with b.an(x, y, z, yaw): b.kasten('m_leder_rot', -l / 2, -30, 6, l / 2, 0, 22, 4); b.kasten('m_leder_rot', -l / 2, -8, 18, l / 2, 4, 48, 5); [b.kasten('m_leder_rot', s * l / 2 - 7, -32, 4, s * l / 2 + 7, 4, 32, 4) for s in (-1, 1)]; b.kasten('m_gold', -l / 2 - 6, -31, 0, l / 2 + 6, 3, 6, 1); clip(b, -l / 2 - 6, -30, 0, l / 2 + 6, 4, 22); clip(b, -l / 2 - 6, -8, 20, l / 2 + 6, 4, 46)

def seilstaender(b, pfad, z=0):   # Absperrung mit Leuchtseil (Vorlage: Casino)
    for p in pfad:
        with b.an(*p, z): b.dreh('m_gold', [(0, 0), (6, 0), (6, 2), (1.5, 4), (1.5, 34), (3, 36), (0, 39)], 8)
    for p, q in zip(pfad, pfad[1:]):
        for h in (32, 20): roehre(b, [(*p, z + h), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, z + h - 6), (*q, z + h)], 'cyan', 1)

def gleiter(b, x, y, z, yaw=0, farbe='m_rot', schwebt=16):
    """Speeder: lange Nase, zwei Triebwerke, offener Sitz"""
    with b.an(x, y, z + schwebt, yaw):
        pr = lambda w, h, u: [(-w, u), (-w * .7, u + h), (w * .7, u + h), (w, u), (w * .6, u - h * .5), (-w * .6, u - h * .5)]
        q = [(pr(4, 4, 10), -92), (pr(15, 10, 11), -40), (pr(24, 14, 12), 10), (pr(26, 15, 13), 56), (pr(14, 12, 14), 82)]
        for (a, x0), (c, x1) in zip(q, q[1:]):
            for i in range(6): j = (i + 1) % 6; b.quad('m_schwarz' if i in (3, 4) else farbe, (x0, *a[i]), (x1, *c[i]), (x1, *c[j]), (x0, *a[j]))
        for (a, x0), t in ((q[0], 1), (q[-1], -1)):
            m = np.mean(a, 0)
            for i in range(6): j = (i + 1) % 6; p = ((x0, *m), (x0, *a[j]), (x0, *a[i])); b.tri('m_schwarz', p if t < 0 else (p[0], p[2], p[1]), ((0, 0), (.1, 0), (.1, .1)))
        b.kasten('m_leder', -2, -10, 22, 40, 10, 31, 2); b.kasten('m_leder', 34, -11, 28, 44, 11, 50, 3)
        for s in (-1, 1):
            with b.an(40, s * 34, 16, 90, 90): b.dreh('m_gold', [(0, -44), (6, -40), (10, -20), (11, 20), (8, 34)], 12); b.dreh('l_orange', [(8, 34), (0, 32)], 12)
            b.kasten('m_schwarz', 24, min(s * 20, s * 32), 13, 52, max(s * 20, s * 32), 18, 1)
        b.quad('x_glas', (-24, -12, 26), (-24, 12, 26), (-10, 10, 42), (-10, -10, 42), fein=99); clip(b, -80, -44, -4, 84, 44, 40)

def tuerbogen(b, x, y, z, yaw, w, h, sh='m_dunkel', f=None, t=30):
    with b.an(x, y, z, yaw):
        for s in (-1, 1): b.kasten(sh, min(s * w / 2, s * (w / 2 + 18)), -t / 2, 0, max(s * w / 2, s * (w / 2 + 18)), t / 2, h, 3); clip(b, min(s * w / 2, s * (w / 2 + 18)), -t / 2, 0, max(s * w / 2, s * (w / 2 + 18)), t / 2, h)
        b.kasten(sh, -w / 2 - 22, -t / 2 - 2, h, w / 2 + 22, t / 2 + 2, h + 22, 4)
        if f:
            for k in (-1, 1): roehre(b, [(-w / 2 - 6, k * (t / 2 + 2), 0), (-w / 2 - 6, k * (t / 2 + 2), h + 6), (w / 2 + 6, k * (t / 2 + 2), h + 6), (w / 2 + 6, k * (t / 2 + 2), 0)], f, 1.6)

def leiter(b, x, y, z0, z1, yaw=0, f='gelb'):
    """Leiter an einer Wand; Kletterseite zeigt nach -y"""
    with b.an(x, y, 0, yaw):
        for s in (-1, 1): b.rohr('m_gelb', [(s * 17, -7, z0), (s * 17, -7, z1 + 30), (s * 17, 12, z1 + 44)], 2, 6, fein=200)
        for z in np.arange(z0 + 12, z1 + 6, 15): b.rohr('m_stahl', [(-17, -7, z), (17, -7, z)], 1.4, 5, fein=200)
        for z in (z0 + 40, z1 - 6): b.kasten('l_' + f, -24, -9, z, -21, -5, z + 18, .5); b.licht((-26, -24, z), 60, N[f])
        b.box(-32, -44, z0, 32, 0, z1 + 6, 'x_leiter')

def antenne(b, x, y, z, h=140):
    b.rohr('m_schwarz', [(x, y, z), (x, y, z + h)], 2.4, 5); [b.rohr('m_schwarz', [(x - w, y, z + h * t), (x + w, y, z + h * t)], 1.2, 4) for t, w in ((.6, 26), (.75, 18), (.9, 12))]; b.kasten('l_rot', x - 2.5, y - 2.5, z + h, x + 2.5, y + 2.5, z + h + 5, 1)

def turm(b, x, y, z0, z1, r, tex='w_turm_a', seg=4, w0=45, krone=None):
    """fernes Haus als Koerper aus Licht und Schatten, nicht begehbar"""
    with b.an(x, y, 0, w0):
        s = r * 2 * math.sin(math.pi / seg); b.dreh(tex, [(r, z0), (r, z1)], seg, (512, 1024), False, um=max(1, round(s * seg / 512)))
        if krone == 'kuppel': b.dreh('w_turm_b', [(r, z1), (r * .92, z1 + r * .3), (r * .6, z1 + r * .62), (0, z1 + r * .8)], 14, (512, 1024))
        elif krone == 'stufe': b.dreh(tex, [(r, z1), (r * .62, z1 + 1), (r * .62, z1 + r * 1.2), (r * .2, z1 + r * 1.3), (.1, z1 + r * 2.4)], seg, (512, 1024), False, um=2)
        elif krone == 'scheibe': b.dreh(tex, [(r, z1), (r * 1.9, z1 + r * .3), (r * 1.9, z1 + r * .5), (r * .5, z1 + r * .8), (0, z1 + r * .9)], 18, (512, 1024))
        else: b.dreh('m_schwarz', [(r, z1), (0, z1 + 4)], seg)
