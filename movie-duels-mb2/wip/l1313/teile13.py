# Bauteile, die es nur in 1313 gibt
import math, random
import numpy as np
from stadt import *

def leib13(b, x0, y0, x1, y1, z0=0, z1=1100, sockel=('w_13_b', 300), oben='w_13_a', dach='f_dach'):
    """Haus: Erdgeschoss mit eigener Wand, darueber Stockwerke"""
    if sockel and z0 == 0: b.box(x0, y0, 0, x1, y1, sockel[1], sockel[0], False, o='x_caulk', u='x_caulk'); z0 = sockel[1]
    b.box(x0, y0, z0, x1, y1, z1, oben, False, o=dach, u='c_13')

def fass_feuer(b, x, y, z=0, stark=230, style=None):
    fass(b, x, y, z, 'm_rohr', 15, 42)
    with b.an(x, y, z):
        b.dreh('m_kohle_an', [(13, 40), (7, 43), (0, 44)], 12, (32, 32))
        for i in range(5):
            a = i * 1.26; c, s = 6 * math.cos(a), 6 * math.sin(a); h = 34 + i * 9 % 23
            with b.an(c, s, 40, i * 37): b.quad('p_orange' if i % 2 else 'p_gelb', (-7, 0, -4), (7, 0, -4), (7, 0, h), (-7, 0, h), (0, 0, 1, 1), fein=999); b.quad('p_orange', (0, -7, -4), (0, 7, -4), (0, 7, h * .8), (0, -7, h * .8), (0, 0, 1, 1), fein=999)
        for a in (0, 90):
            with b.an(0, 0, 58, a): flaeche(b, 'h_orange', (-62, 0), (62, 0), -46, 62, fein=999)
        b.licht((0, 0, 78), stark, N['orange'], style)

def stuetze(b, x, y, z0, z1, r=62):
    """Stuetze der Stadt darueber: laeuft mitten durch die Haeuser"""
    b.prisma([(x + r / .924 * math.cos(math.radians(22.5 + 45 * i)), y + r / .924 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], z0, z1, 'w_beton', detail=True)
    with b.an(x, y, 0):
        for z in range(int(z0) + 180, int(z1), 420): b.dreh('m_dunkel', [(r / .924 + 1, z), (r / .924 + 10, z + 6), (r / .924 + 10, z + 26), (r / .924 + 1, z + 32)], 8, (64, 64), False, 22.5, 382.5)

def balkon13(b, x, y, z, yaw=0, w=150, t=56, licht='gelb'):
    """Balkon aus Joels Bild: schraege Streben, Gitterboden, warmes Licht darunter"""
    with b.an(x, y, z, yaw):
        b.kasten('m_dunkel', -w / 2, -t, -7, w / 2, 0, 0, 1.5); b.kasten('m_warn', -w / 2, -t - 1, -8, w / 2, -t, 1, 0)
        gelaender(b, (-w / 2 + 2, -t + 3, 0), (w / 2 - 2, -t + 3, 0), 38, clipp=False, grob=True)
        for s in (-1, 0, 1): b.rohr('m_schwarz', [(s * w * .44, 0, -62), (s * w * .44, -t + 4, -8)], 3, 5)
        if licht: b.kasten('l_' + licht, -w / 2 + 14, -t + 8, -9, w / 2 - 14, -t + 14, -7, 0); b.licht((0, -t + 6, -34), 130, N[licht])

def kabelbaum(b, x, y0, y1, z, n=5, sh='m_kabel'):   # Kabel laengs an einer Wand, haengen von Haken zu Haken
    for i in range(n):
        y = y0
        while y < y1 - 20: e = min(y + 150, y1); b.seil(sh, (x, y, z - i * 5), (x, e, z - i * 5), 8 + i * 5, 1.3 + i % 2 * .6, 5, 5); y = e

def nische(b, x, y, z=0, yaw=0, w=170, t=110, h=150, wand='w_laden', f='warm', stark=230):
    """offener Laden, in die Wand gebaut (Loch muss da sein): Mitte der Oeffnung, nach -y offen, Raum liegt bei +y"""
    with b.an(x, y, z, yaw):
        b.kasten('m_dunkel', -w / 2 - 8, -7, 0, -w / 2, 6, h + 6, 2); b.kasten('m_dunkel', w / 2, -7, 0, w / 2 + 8, 6, h + 6, 2); b.kasten('m_dunkel', -w / 2 - 8, -8, h, w / 2 + 8, 6, h + 12, 2)
        for i in range(6): b.kasten('m_rohr', -w / 2, -4, h - 5 - i * 3, w / 2, -1, h - 3 - i * 3, 0)   # Rolltor halb oben
        lampe(b, (-w / 2 + 20, t * .45, h - 2), (w / 2 - 20, t * .45, h - 2), 'l_' + f, 5, 4); b.licht((0, t * .4, h - 24), stark, N[f]); b.licht((0, -34, h - 40), stark * .5, N[f])

def theke(b, x, y, z=0, yaw=0, l=150, t=30, h=38, sh='m_rohr', platte='m_stahl', licht='orange'):
    with b.an(x, y, z, yaw):
        b.kasten(sh, -l / 2, -t / 2, 0, l / 2, t / 2, h - 4, 2); b.kasten(platte, -l / 2 - 3, -t / 2 - 4, h - 4, l / 2 + 3, t / 2 + 3, h, 1.4); clip(b, -l / 2 - 3, -t / 2 - 3, 0, l / 2 + 3, t / 2 + 3, h)
        if licht: b.kasten('l_' + licht, -l / 2 + 4, -t / 2 - 1.4, h - 7, l / 2 - 4, -t / 2 - .2, h - 5.6, 0)

def spiess(b, x, y, z, n=3):   # Fleisch am Drehspiess
    with b.an(x, y, z):
        b.rohr('m_stahl', [(0, 0, 0), (0, 0, 58)], 1.2, 6); b.dreh('m_holz', [(0, 8), (6, 9), (10, 18), (12, 34), (10, 46), (0, 49)], 12, (24, 24)); b.kasten('l_orange', -14, 14, 6, 14, 16, 50, 0)

def frachter(b, x, y, z, yaw=0, k=1.0, sh='m_gelb'):
    """kantiger Frachter mit Kanzel, Ladeklappe, zwei Triebwerken"""
    with b.an(x, y, z, yaw):
        g = (160, 160)
        b.kasten(sh, -230 * k, -92 * k, 34 * k, 150 * k, 92 * k, 150 * k, 18 * k, gr=g); b.kasten('m_dunkel', -240 * k, -72 * k, 24 * k, 130 * k, 72 * k, 40 * k, 8 * k, gr=g); b.kasten(sh, 140 * k, -60 * k, 44 * k, 236 * k, 60 * k, 118 * k, 20 * k, gr=g)
        b.kasten('m_schwarz', 196 * k, -46 * k, 74 * k, 240 * k, 46 * k, 108 * k, 10 * k); b.quad('l_kalt', (240.5 * k, -32 * k, 84 * k), (240.5 * k, 32 * k, 84 * k), (240.5 * k, 32 * k, 98 * k), (240.5 * k, -32 * k, 98 * k), fein=999)
        for s in (-1, 1):
            b.rohr('m_dunkel', [(-290 * k, s * 122 * k, 96 * k), (-120 * k, s * 122 * k, 96 * k), (30 * k, s * 122 * k, 90 * k), (70 * k, s * 122 * k, 88 * k)], [44 * k, 48 * k, 40 * k, 22 * k], 14, g, True, 200); b.rohr('l_cyan', [(-292 * k, s * 122 * k, 96 * k), (-288 * k, s * 122 * k, 96 * k)], 34 * k, 14, kappen=True)
            b.kasten('m_rohr', -190 * k, s * 107 * k - 18 * k, 80 * k, 10 * k, s * 107 * k + 18 * k, 112 * k, 4 * k); b.kasten('m_warn', -200 * k, s * 93 * k - 1, 120 * k, 130 * k, s * 93 * k + 1, 128 * k, 0)
            for xx in (-180, 90): b.rohr('m_stahl', [(xx * k, s * 60 * k, 40 * k), (xx * k, s * 74 * k, 4 * k)], 6 * k, 8); b.kasten('m_schwarz', xx * k - 18 * k, s * 74 * k - 14 * k, 0, xx * k + 18 * k, s * 74 * k + 14 * k, 5 * k, 1)
        for xx in (-150, -60, 40): b.kasten('m_dunkel', xx * k - 24 * k, -40 * k, 148 * k, xx * k + 24 * k, 40 * k, 162 * k, 4 * k)
        b.rohr('m_schwarz', [(-90 * k, 0, 160 * k), (-90 * k, 0, 230 * k)], 2, 5); b.kasten('l_rot', -93 * k, -3, 230 * k, -87 * k, 3, 236 * k, 0)

def kran(b, x, y, z, yaw=0, h=330, l=300):
    with b.an(x, y, z, yaw):
        for sx in (-22, 22):
            for sy in (-22, 22): b.rohr('m_gelb', [(sx, sy, 0), (sx, sy, h)], 4, 6)
        for i in range(int(h / 50)): b.rohr('m_gelb', [(-22, -22, i * 50), (22, -22, i * 50 + 50)], 2, 4); b.rohr('m_gelb', [(22, 22, i * 50), (-22, 22, i * 50 + 50)], 2, 4)
        b.kasten('m_gelb', -70, -20, h, l, 20, h + 24, 3, gr=(96, 96)); b.kasten('m_schwarz', -96, -30, h - 10, -60, 30, h + 40, 4); b.rohr('m_kabel', [(l - 40, 0, h), (l - 40, 0, 150)], 1.8, 5); b.kasten('m_schwarz', l - 52, -12, 136, l - 28, 12, 152, 3); b.kasten('l_rot', l - 4, -4, h + 24, l + 4, 4, h + 30, 0); clip(b, -28, -28, 0, 28, 28, h)

def maschine(b, x, y, z=0, yaw=0):   # Waschtrommel
    with b.an(x, y, z, yaw):
        b.kasten('m_hell', -32, 0, 0, 32, 50, 92, 3, gr=(96, 96)); b.kasten('m_schwarz', -30, -2, 74, 30, 0, 88, 0); [b.kasten('l_' + ('gruen', 'orange', 'rot')[i], -24 + i * 9, -3, 79, -19 + i * 9, -2, 83, 0) for i in range(3)]
        with b.an(0, -1, 40, 0, 0, 90): b.dreh('m_stahl', [(18, -1), (25, 0), (26, 3), (22, 5)], 18, (32, 32)); b.dreh('l_cyan', [(0, .5), (18, .5)], 14) if False else None
        with b.an(0, -4, 40): b.dreh('m_schwarz', [(0, 0)], 3) if False else flaeche(b, 'x_schein' if False else 'h_cyan', (-24, 0), (24, 0), -24, 24, fein=999)
        clip(b, -32, 0, 0, 32, 50, 92)

def werkbank(b, x, y, z=0, yaw=0, l=150):
    with b.an(x, y, z, yaw):
        tisch(b, 0, 0, 0, 0, l, 46, 36, 'm_rohr'); b.kasten('m_dunkel', -l / 2, 24, 30, l / 2, 28, 110, 1)
        for i in range(int(l / 16)): a = -l / 2 + 10 + i * 16; b.rohr('m_stahl' if i % 3 else 'm_gelb', [(a, 21, 58 + i * 7 % 20), (a, 21, 84 + i * 5 % 14)], 1.6, 5, kappen=True); b.kasten('m_schwarz', a - 3, 19, 82 + i * 5 % 14, a + 3, 23, 90 + i * 5 % 14, .5)
        b.dreh('m_dunkel', [(8, 36), (8, 46), (4, 50), (0, 50)], 10); b.kasten('m_stahl', -46, -10, 36, -26, 8, 45, 1.5); b.rohr('m_kabel', [(30, 0, 37), (44, -12, 38), (56, 4, 37), (66, -6, 37)], 1.6, 5); b.kasten('l_warm', -l / 2 + 10, 20, 104, l / 2 - 10, 23, 107, 0); b.licht((0, -10, 96), 150, N['warm'])

def speeder(b, x, y, z, yaw=0, sh='m_rot', fertig=True):
    """aus Schrott gebaut: zwei Triebwerke, ein Sitz"""
    with b.an(x, y, z, yaw):
        h = 24 if fertig else 40; b.kasten(sh, -70, -20, h, 60, 20, h + 22, 6); b.kasten('m_dunkel', -86, -14, h + 4, -66, 14, h + 30, 4); b.kasten('m_leder', -34, -12, h + 22, 6, 12, h + 28, 2); b.kasten(sh, 54, -12, h + 2, 100, 12, h + 14, 4)
        for s in (-1, 1):
            b.rohr('m_rohr', [(-60, s * 32, h + 10), (20, s * 32, h + 10), (46, s * 32, h + 10)], [12, 13, 8], 10, kappen=True); b.rohr('m_stahl', [(30, s * 8, h + 24), (24, s * 22, h + 36)], 1.6, 6)
            if fertig: b.rohr('l_orange', [(-61, s * 32, h + 10), (-59, s * 32, h + 10)], 9, 10, kappen=True)
        if not fertig: [b.kasten('m_gelb', xx - 6, -26, 0, xx + 6, 26, h, 1.5) for xx in (-50, 40)]
        clip(b, -86, -44, 0, 100, 44, h + 30)

def zelt(b, x, y, z=0, yaw=0, sh='m_plane'):   # Unterschlupf aus Plane und Rohr
    with b.an(x, y, z, yaw):
        plane(b, -60, -46, 60, 46, 84, 62, sh, 6, 4); [b.rohr('m_rohr', [(sx * 58, sy * 44, 0), (sx * 58, sy * 44, 84 if sx < 0 else 62)], 1.8, 5) for sx in (-1, 1) for sy in (-1, 1)]
        b.kasten('m_stoff', -48, 6, 0, 40, 40, 6, 2); b.kasten('m_hell', 20, 10, 6, 38, 34, 11, 2); kiste(b, -40, -24, 0, 12, 26); becher(b, -38, -20, 26); b.kasten('l_bern', -44, -34, 26, -38, -28, 34, 1); b.licht((-20, -20, 50), 110, N['bern'])

def treppe_seite(b, x0, y0, x1, y1, z0, z1, n, t, ri): b.treppe(x0, y0, x1, y1, z0, z1, n, t, ri)

def helm(b, x, y, z, yaw=0, sh='m_hell', visier='m_schwarz'):
    """Mando-Helm als Trophaee: Kuppel, Wangen, T-Visier, Antenne"""
    with b.an(x, y, z, yaw):
        b.dreh(sh, [(7.4, 0), (8.4, 3), (8.8, 9), (8.6, 14), (7.4, 18.6), (4.4, 21.4), (0, 22.4)], 18, (48, 48)); b.kasten(visier, -6.8, -9.3, 10.4, 6.8, -6.4, 13.6, .5); b.kasten(visier, -1.3, -9.7, 2, 1.3, -7, 11, .3)
        for s in (-1, 1): b.kasten(sh, s * 5 - 2.4, -9.2, 1, s * 5 + 2.4, -7.6, 9.6, .8); b.dreh('m_stahl', [(0, 0)], 3) if False else b.kasten('m_stahl', s * 9 - 1, -2, 7, s * 9 + 1, 3, 12, .6)
        b.rohr('m_stahl', [(9.4, 1, 10), (9.4, 1, 27)], .5, 4)

def gittermast(b, x, y, z0, z1, s=26, sh='m_rohr'):
    """Traeger aus Winkelstahl mit Kreuzen"""
    for sx in (-s, s):
        for sy in (-s, s): b.kasten(sh, x + sx - 4, y + sy - 4, z0, x + sx + 4, y + sy + 4, z1, 0, gr=(64, 128))
    n = max(1, round((z1 - z0) / 70)); h = (z1 - z0) / n
    for i in range(n):
        a, e = z0 + i * h, z0 + i * h + h
        for (p, q) in (((-s, -s), (s, -s)), ((s, s), (-s, s)), ((-s, s), (-s, -s)), ((s, -s), (s, s))): b.rohr(sh, [(x + p[0], y + p[1], a), (x + q[0], y + q[1], e)], 2.2, 4, fein=400); b.rohr(sh, [(x + q[0], y + q[1], a), (x + p[0], y + p[1], e)], 2.2, 4, fein=400)
    b.kasten('m_dunkel', x - s - 10, y - s - 10, z0, x + s + 10, y + s + 10, z0 + 10, 2); clip(b, x - s - 4, y - s - 4, z0, x + s + 4, y + s + 4, z1)

def felswand(b, p0, p1, z0, z1, tief=70, seed=1, nz=9):
    """zerklueftete Wand von p0 nach p1, Vorderseite rechts der Laufrichtung, steht nach vorn"""
    r = np.random.RandomState(seed); L = math.dist(p0, p1); nu = max(2, int(L / 90)); d = norm((p1[1] - p0[1], p0[0] - p1[0], 0)); G = []
    for j in range(nz + 1):
        Z = []
        for i in range(nu + 1):
            t = i / nu; w = r.uniform(.15, 1) * tief * (.45 if i in (0, nu) else 1) * (1.25 if j in (0,) else 1); x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t; Z.append(np.array((x + d[0] * w, y + d[1] * w, z0 + (z1 - z0) * j / nz + (r.uniform(-16, 16) if 0 < j < nz else 0))))
        G.append(Z)
    for j in range(nz):
        for i in range(nu):
            q = (G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]); u = lambda k, l: (k * L / nu / 520, -l * (z1 - z0) / nz / 520); k = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)); t = [u(*v) for v in k]
            for a, c, e in ((0, 1, 2), (0, 2, 3)): b.tri('w_fels', (q[a], q[c], q[e]), (t[a], t[c], t[e]), fein=999)

def staender(b, x, y, z=0, yaw=0, art=0):
    """Ruestungsstaender: Brustplatte, Schultern, Helm, jede Ruestung in anderen Farben"""
    A, V = (('m_beskar', 'm_leder'), ('m_rohr', 'm_schwarz'), ('m_gelb', 'm_leder'), ('m_dunkel', 'm_stoff'), ('m_gruen', 'm_leder'), ('m_rot', 'm_schwarz'), ('m_hell', 'm_stoff'))[art % 7]
    with b.an(x, y, z, yaw):
        b.dreh('m_schwarz', [(0, 0), (20, 0), (20, 4), (4, 7), (3, 48), (0, 48)], 14); b.kasten('l_orange', -14, -20.5, 1, 14, -19.6, 2.6, 0); b.dreh(V, [(8, 20), (11, 24), (9, 40), (11, 52), (11, 60), (5, 66), (0, 66)], 12)
        b.kasten(A, -11, -12, 46, -1, -7, 62, 2); b.kasten(A, 1, -12, 46, 11, -7, 62, 2); b.kasten(A, -6, -12, 38, 6, -7, 45, 1.6); b.kasten(V, -11, -11, 33, 11, 9, 37, 1.5); b.kasten(A, -10, 7, 42, 10, 11, 62, 2)
        for s in (-1, 1): b.kasten(A, s * 15 - 4, -6, 53, s * 15 + 4, 6, 65, 2.5); b.rohr(V, [(s * 14, 0, 54), (s * 17, -1, 42), (s * 16, -5, 32)], [4, 3.6, 3], 8, kappen=True); b.kasten(A, s * 16.5 - 4, -9, 31, s * 16.5 + 4, 0, 42, 1.4); b.kasten(A, s * 6 - 4, -10, 14, s * 6 + 4, -5, 28, 1.6)
        helm(b, 0, 0, 66, 0, A); clip(b, -18, -14, 0, 18, 14, 90)

def amboss(b, x, y, z=0, yaw=0):
    with b.an(x, y, z, yaw): b.dreh('m_holz', [(0, 0), (17, 0), (16, 22), (0, 22)], 12); b.kasten('m_schwarz', -15, -8, 22, 15, 8, 27, 1.5); b.kasten('m_schwarz', -8, -6, 27, 8, 6, 34, 1.5); b.kasten('m_stahl', -20, -7.5, 34, 18, 7.5, 42, 1.6); b.rohr('m_stahl', [(17, 0, 39), (26, 0, 40), (34, 0, 41.4)], [4.6, 3, .6], 8, kappen=True); b.kasten('l_orange', -12, -2.4, 42, 10, 2.4, 43.6, .4); clip(b, -20, -14, 0, 22, 14, 42)

def hammer(b, x, y, z, yaw=0):
    with b.an(x, y, z, yaw): b.rohr('m_holz', [(0, 0, 1.4), (20, 0, 1.4)], 1.1, 6, kappen=True); b.kasten('m_stahl', 18, -5, 0, 23, 5, 4, .6)
