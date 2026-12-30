# "Ueber den Daechern": Coruscant at dusk, open air, made for flying. python3 karte.py BASE -> maps/ow_coruscant.map, models, shader, coruscant.txt
# x east, y north. The temple stands in the middle (0,0). z 0 = the level of the plazas; the lowest lights lie on -5200, the shaft goes down to -8800.
import sys, os, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau
BASE = sys.argv[1]; NAME = 'ow_coruscant'; HIER = os.path.dirname(os.path.abspath(__file__))
b = Bau(); R = random.Random(1977)
S0, ZU, ZO, TIEF = 22500, -9400, 13500, -5200      # half width of the world, floor, sky, lowest lights
FEIN = 1400
KACHEL = 1280
def grp(x, y): b.gruppe = 'c%d_%d' % (int((x + 24000) // 6000), int((y + 24000) // 6000))
def uvw(w, h, z1, o=0, k=KACHEL): return (o, -z1 / k, o + w / k, -z1 / k + h / k)
def wandring(sh, P0, P1, z0, z1, k=KACHEL, o=0.0):
    """walls between two outlines (counter-clockwise, may taper), whole numbers of windows"""
    n = len(P0); u = o
    for i in range(n):
        j = (i + 1) % n; l = math.dist(P1[i], P1[j]); L = math.dist(P0[i], P0[j]); m = max(l, L); q = max(.125, round(m / k * 8) / 8)
        b.quad(sh, (*P0[i], z0), (*P0[j], z0), (*P1[j], z1), (*P1[i], z1), (u, -z1 / k, u + q, -z0 / k), fein=FEIN); u += q
def deckel(sh, P, z, k=640):
    n = len(P)
    for i in range(1, n - 1): b.tri(sh, [(*P[0], z), (*P[i], z), (*P[i + 1], z)], [(p[0] / k, p[1] / k) for p in (P[0], P[i], P[i + 1])], fein=2600)
def eck(n, r, w0=None, d=None):
    w0 = 180 / n if w0 is None else w0; return [(r / math.cos(math.pi / n) * math.cos(math.radians(w0 + 360 * i / n)), r / math.cos(math.pi / n) * math.sin(math.radians(w0 + 360 * i / n)) * (d or 1)) for i in range(n)]
def recht(w, d): return [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
def mal(P, k): return [(p[0] * k, p[1] * k) for p in P]
def sperr(P, z0, z1, P1=None):   # solid for the ship
    if P1 is None: b.prisma(P, z0, z1, 'x_clip')
    else:
        T = [(*p, z1) for p in P1]; B = [(*p, z0) for p in P]; n = len(P); b.koerper([(T, 'x_clip', None), (B[::-1], 'x_clip', None)] + [((B[i], B[(i + 1) % n], T[(i + 1) % n], T[i]), 'x_clip', None) for i in range(n)])
def schein(x, y, z, r, f='bern'): b.quad('p_' + f, (x - r, y, z - r), (x + r, y, z - r), (x + r, y, z + r), (x - r, y, z + r), (0, 0, 1, 1), fein=99999)
def leiste(P, z, f='bern', h=14, aus=4):   # a line of light round a storey
    n = len(P); Q = [tuple(np.array(p) * (1 + aus / max(1, np.hypot(*p)))) for p in P]
    for i in range(n): j = (i + 1) % n; b.quad('l_' + f, (*Q[i], z), (*Q[j], z), (*Q[j], z + h), (*Q[i], z + h), (0, 0, 1, 1), fein=99999)
def sims(sh, P, z, h=46, aus=1.05): Q = mal(P, aus); wandring(sh, Q, Q, z, z + h, 512); deckel(sh, Q, z + h); [b.quad(sh, (*P[i], z), (*P[(i + 1) % len(P)], z), (*Q[(i + 1) % len(P)], z), (*Q[i], z), (0, 0, 1, .1), fein=FEIN) for i in range(len(P))]
def mast(z, h, r=9): b.dreh('t_beton', [(r * 2.4, z), (r, z + h * .1), (r * .4, z + h), (0, z + h)], 6, (256, 512)); schein(0, 0, z + h + 4, 70, 'rot')
ART = ['t_hoch_a', 't_hoch_b', 't_hoch_c', 't_hoch_d', 't_hoch_e']; LF = ['bern', 'bern', 'blau', 'weiss', 'rot', 'blau']
def turm(x, y, w, d, h, yaw=0, art=None, z0=TIEF - 200):
    grp(x, y); art = R.randrange(7) if art is None else art; s = R.choice(ART); s2 = R.choice(ART); o = R.random(); f = R.choice(LF)
    with b.an(x, y, 0, yaw):
        if art in (0, 1, 2):      # steps back towards the top
            P = recht(w, d) if art < 2 else eck(8, w / 2, None, d / w); z = z0; n = R.choice((2, 3, 3, 4)); H = sorted(R.uniform(.35, .92) for _ in range(n - 1)) + [1]; k = 1
            for i, q in enumerate(H):
                z1 = z0 + (h - z0) * q; Q = mal(P, k); wandring(s if i % 2 == 0 else s2, Q, Q, z, z1, o=o); sperr(Q, z, z1); sims('t_dach', Q, z1)
                if R.random() < .6: leiste(Q, z1 - 34, f)
                z = z1; k *= R.uniform(.62, .84)
            if R.random() < .55:
                with b.an(R.uniform(-.1, .1) * w, 0, 0): mast(z + 40, R.uniform(300, 1100))
            for _ in range(R.randint(0, 3)):
                a, c = R.uniform(.2, .34) * w * R.choice((-1, 1)) * k, R.uniform(-.25, .25) * d * k; q = R.uniform(40, 90) * 1.6
                b.kasten('t_dach', a - q, c - q, z + 40, a + q, c + q, z + 40 + q, 0, (512, 512))
        elif art == 3:            # round, with a plate near the top
            r = min(w, d) / 2; P = eck(12, r); wandring(s, P, P, z0, h, o=o); sperr(P, z0, h); T = eck(12, r * 1.5); zt = h - R.uniform(300, 900)
            b.dreh('t_ring', [(r, zt - 170), (r * 1.5, zt - 40), (r * 1.55, zt), (r * 1.5, zt + 50), (r, zt + 90)], 16, (512, 512)); leiste(eck(16, r * 1.55), zt - 8, f, 16); sperr(T, zt - 120, zt + 70); b.dreh('t_dach', [(r, h), (r * .8, h + 90), (r * .3, h + 200), (0, h + 220)], 12, (512, 512))
            with b.an(0, 0, 0): mast(h + 200, R.uniform(400, 1300))
        elif art == 4:            # two slabs and bridges between them
            for e in (-1, 1):
                with b.an(e * w * .31, 0, 0): P = recht(w * .34, d); hh = h * (1 if e < 0 else R.uniform(.72, .95)) if h > 0 else h; wandring(s, P, P, z0, hh, o=o); sperr(P, z0, hh); sims('t_dach', P, hh); leiste(P, hh - 40, f)
            for i in range(R.randint(2, 4)): z = R.uniform(-1800, h * .8); b.kasten('t_ring', -w * .16, -90, z, w * .16, 90, z + 120, 0, (512, 512)); b.box(-w * .16, -90, z, w * .16, 90, z + 120, 'x_clip'); leiste(recht(w * .32, 180), z + 60, f, 10, 2)
        elif art == 5:            # needle
            r = min(w, d) / 2; P = eck(6, r); Q = mal(P, .42); zm = z0 + (h - z0) * .62; wandring(s, P, P, z0, zm, o=o); wandring(s2, P, Q, zm, h, o=o); sperr(P, z0, zm); sperr(P, zm, h, Q); deckel('t_dach', Q, h); leiste(P, zm - 20, f, 18); mast(h, R.uniform(500, 1500))
            for i in range(3):
                with b.an(0, 0, 0, 60 + 120 * i): b.quad('t_beton', (r, 0, zm - 1800), (r + 260, 0, zm - 1500), (r + 120, 0, zm + 200), (r * .9, 0, zm + 300), (0, 0, .4, 3), fein=FEIN); b.quad('t_beton', (r * .9, 0, zm + 300), (r + 120, 0, zm + 200), (r + 260, 0, zm - 1500), (r, 0, zm - 1800), (0, 0, .4, 3), fein=FEIN)
        else:                     # block with a cut and a sign of light down one side
            P = recht(w, d); wandring(s, P, P, z0, h, o=o); sperr(P, z0, h); sims('t_dach', P, h); q = w * .09
            zz = h - 90
            while zz > h - 1700:      # a sign: rows of broken bars, unreadable from far, that is what makes it a sign
                hh = R.choice((22, 22, 22, 60)); xx = -q
                while xx < q:
                    l = min(R.choice((30, 60, 110)), q - xx)
                    if R.random() < .72: b.quad('l_' + f, (xx, -(d / 2 + 5), zz - hh), (xx + l, -(d / 2 + 5), zz - hh), (xx + l, -(d / 2 + 5), zz), (xx, -(d / 2 + 5), zz), (0, 0, 1, 1), fein=99999); b.quad('l_' + f, (-xx, d / 2 + 5, zz - hh), (-xx - l, d / 2 + 5, zz - hh), (-xx - l, d / 2 + 5, zz), (-xx, d / 2 + 5, zz), (0, 0, 1, 1), fein=99999)
                    xx += l + 16
                zz -= hh + 34
            b.dreh('t_ring', [(w * .3, h + 40), (w * .34, h + 150), (w * .2, h + 260), (0, h + 300)], 14, (512, 512))

# ---------- the Jedi temple
def tempel():
    b.gruppe = 'tempel'; T = 't_tempel'; k = 900
    H = [(2950, 2950, TIEF - 200, 0), (2700, 2480, 0, 900), (2300, 2080, 900, 1750), (1880, 1640, 1750, 2500)]
    for a, c, z0, z1 in H:
        P, Q = recht(2 * a, 2 * a), recht(2 * c, 2 * c); wandring(T, P, Q, z0, z1, k); sperr(P, z0, z1, Q); deckel('t_platz', Q, z1, 700); leiste(recht(2 * c + 20, 2 * c + 20), z1 - 26, 'bern', 16)
        for i in range(4):      # buttresses, they make the size readable
            with b.an(0, 0, 0, 90 * i):
                for j in range(-4, 5):
                    m = j * c * .21
                    if i == 0 and abs(j) < 2 and z1 > 0: continue
                    w = 46; b.quad(T, (m - w, -a - 60, z0), (m + w, -a - 60, z0), (m + w, -c - 40, z1 + 60), (m - w, -c - 40, z1 + 60), (0, 0, .1, (z1 - z0) / k), fein=FEIN); b.quad(T, (m + w, -a - 60, z0), (m + w, -a + 10, z0), (m + w, -c + 30, z1 + 60), (m + w, -c - 40, z1 + 60), (0, 0, .07, (z1 - z0) / k), fein=FEIN); b.quad(T, (m - w, -a + 10, z0), (m - w, -a - 60, z0), (m - w, -c - 40, z1 + 60), (m - w, -c + 30, z1 + 60), (0, 0, .07, (z1 - z0) / k), fein=FEIN)
                    b.quad(T, (m - w, -c - 40, z1 + 60), (m + w, -c - 40, z1 + 60), (m + w, -c + 30, z1 + 60), (m - w, -c + 30, z1 + 60), (0, 0, .1, .07), fein=FEIN)
    # the great gate, south: pillars, stair, four giants
    b.quad('t_platz', (-520, -3500, 0), (520, -3500, 0), (520, -2600, 330), (-520, -2600, 330), (0, 0, 2, 2), fein=400); b.kasten('t_beton', -420, -2690, 300, 420, -2560, 900, 0, (512, 512)); b.quad('l_bern', (-330, -2693, 330), (330, -2693, 330), (330, -2693, 780), (-330, -2693, 780), (0, 0, 1, 1), fein=9999)
    for e in (-1, 1):
        for x in (150, 290, 440): b.dreh(T, [(44, 300), (40, 330), (34, 840), (52, 880), (52, 900)], 12, (300, 900)) if False else None
        for x in (120, 250, 380, 510):
            with b.an(e * x, -2790, 0): b.dreh(T, [(46, 280), (38, 330), (32, 850), (54, 900), (54, 960)], 12, (300, 900))
        for y in (-2960, -3340):
            with b.an(e * 640, y, 0): b.kasten('t_platz', -70, -70, 0, 70, 70, 170, 0, (400, 400)); b.dreh('t_platz', [(66, 170), (70, 260), (48, 420), (62, 520), (30, 580), (34, 640), (0, 680)], 9, (300, 300), False); b.quad('l_blau', (-7, -74, 300), (7, -74, 300), (7, -74, 620), (-7, -74, 620), (0, 0, 1, 1), fein=999); sperr(recht(150, 150), 0, 680)
    b.kasten(T, -600, -2850, 960, 600, -2560, 1060, 0, (900, 900)); b.box(-600, -2850, 280, 600, -2560, 1060, 'x_clip'); b.licht((0, -3000, 560), 9000, (1, .7, .4))
    # plaza: from the ground a pattern, from above a pyramid that stands on its tip
    P = recht(6400, 6400); wandring('t_beton', P, P, -420, 0, 900); sperr(P, -420, 0); deckel('t_platz', P, 0, 900)
    def linie(p, q, w=26, f='atem'):
        d = np.subtract(q, p); l = np.linalg.norm(d); d = d / l; n = np.array((-d[1], d[0])) * w; a, c, e, g = (np.add(p, -n), np.add(q, -n), np.add(q, n), np.add(p, n)); b.quad('l_' + f, *[(*v, 7) for v in (a, c, e, g)], (0, 0, 1, 1), fein=9999)
    # south forecourt is 3200 further out: a tongue of stone with the drawing on it
    V = [(-2300, -7000), (2300, -7000), (2300, -3200), (-2300, -3200)]; wandring('t_beton', V, V, -420, 0, 900); sperr(V, -420, 0); deckel('t_platz', V, 0, 900)
    A, B, C = (-1900, -3500), (1900, -3500), (0, -6700); linie(A, B); linie(B, C); linie(C, A)
    for t in (.28, .52, .74): p, q = [tuple(np.add(np.multiply(C, t), np.multiply(e, 1 - t))) for e in (A, B)]; linie(p, q, 16)
    linie((0, -3500), C, 12)
    for e in (-1, 1): linie((e * 950, -3500), C, 9)
    with b.an(0, -6700, 0): b.dreh('l_atem', [(0, 9), (130, 9)][::-1], 20); b.dreh('t_ring', [(260, 0), (240, 26), (190, 26), (180, 0)], 24, (300, 300))
    # five spires
    def spitze(x, y, r, z0, z1, krone):
        with b.an(x, y, 0):
            Q = eck(8, r); W = mal(Q, .74); zm = z0 + (z1 - z0) * .78; wandring(T, Q, W, z0, zm, 700); sperr(Q, z0, zm, W); sims('t_platz', W, zm, 70, 1.16); leiste(mal(W, 1.16), zm + 20, 'bern', 20)
            K = mal(Q, .86); wandring('t_republica', K, K, zm + 70, zm + 70 + krone, 700); sperr(K, zm, zm + 70 + krone); leiste(K, zm + 110, 'weiss', 60); sims('t_platz', K, zm + 70 + krone, 50, 1.1); zz = zm + 120 + krone
            b.dreh(T, [(r * .8, zz), (r * .62, zz + r * .7), (r * .22, zz + r * 1.5), (r * .12, zz + r * 2.2), (0, zz + r * 2.4)], 8, (400, 700), False)
            for i in range(4):
                with b.an(0, 0, 0, 45 + 90 * i): b.quad(T, (r * .7, 0, zm - 500), (r * 1.25, 0, zm + 40), (r * 1.1, 0, zz + r * 1.6), (r * .6, 0, zz + 60), (0, 0, .2, 1.4), fein=FEIN); b.quad(T, (r * .6, 0, zz + 60), (r * 1.1, 0, zz + r * 1.6), (r * 1.25, 0, zm + 40), (r * .7, 0, zm - 500), (0, 0, .2, 1.4), fein=FEIN)
            mast(zz + r * 2.3, 420)
    for x in (-1, 1):
        for y in (-1, 1): spitze(x * 1330, y * 1330, 250, 2500, 5000, 260)
    spitze(0, 0, 420, 2500, 6700, 380)
    b.licht((0, -4600, 900), 5200, (1, .62, .3))
# ---------- landing pads: a disc on an arm
def landeplatz(x, y, z, yaw, r=430, arm=900):
    grp(x, y)
    with b.an(x, y, z, yaw):
        b.dreh('t_ring', [(0, -260), (r * .4, -200), (r * .96, -60), (r, -20), (r, 0), (0, 0)], 28, (640, 640)); b.dreh('l_blau', [(r * .84, 6), (r * .80, 6)], 40); b.dreh('l_weiss', [(r * .30, 6), (r * .27, 6)], 32); sperr(eck(16, r), -120, 0)
        for i in range(12):
            with b.an(0, 0, 0, 30 * i): b.kasten('l_blau', r * .93, -8, 0, r * .97, 8, 30, 0)
        if arm: b.kasten('t_ring', -90, r * .9, -70, 90, r + arm, -4, 0, (512, 512)); b.box(-90, r * .9, -70, 90, r + arm, -4, 'x_clip'); [b.quad('l_bern', (e * 84 - 4, r, 0), (e * 84 + 4, r, 0), (e * 84 + 4, r + arm, 0), (e * 84 - 4, r + arm, 0), (0, 0, 1, 1), fein=9999) for e in (-1, 1)]
        b.licht((0, 0, 260), 900, (.6, .75, 1))
# ---------- senate
def senat(x, y):
    b.gruppe = 'senat'
    with b.an(x, y, 0):
        b.dreh('t_senat', [(1500, TIEF - 200), (1350, -600), (1500, 200), (2300, 520), (3150, 700), (3300, 820), (3300, 930), (3050, 1260), (2500, 1640), (1750, 1930), (900, 2090), (0, 2140)], 40, (900, 900)); b.dreh('l_bern', [(3303, 850), (3303, 895)], 40); b.dreh('l_bern', [(1505, 215), (1560, 235)], 40)
        for i in range(20):
            with b.an(0, 0, 0, 18 * i):
                for e in (1, -1): q = ((3340, 0, 700), (3560, 0, 960), (2560, 0, 1760), (2450, 0, 1650)); b.quad('t_senat', *(q if e > 0 else q[::-1]), (0, 0, 1, .4), fein=FEIN)
        b.dreh('t_senat', [(420, 2050), (400, 2260), (240, 2330), (190, 2700), (0, 2760)], 14, (500, 500)); mast(2740, 620, 14); sperr(eck(16, 1500), TIEF, 500); sperr(eck(16, 3250), 560, 1000); sperr(eck(16, 3200), 1000, 2080, eck(16, 1100))
        b.licht((0, -3900, 1700), 7000, (1, .72, .45)); b.licht((0, 3900, 1700), 5000, (1, .72, .45))
# ---------- 500 Republica
def republica(x, y):
    b.gruppe = 'republica'; T = 't_republica'
    with b.an(x, y, 0):
        P = eck(10, 1500); z = TIEF - 200
        for k, z1 in ((1, 1200), (.86, 2900), (.70, 4600), (.54, 6300), (.38, 7700), (.22, 8700)): Q = mal(P, k); wandring(T, Q, Q, z, z1, 1000); sperr(Q, z, z1); sims('t_senat', Q, z1, 80, 1.07); leiste(mal(Q, 1.07), z1 + 20, 'bern', 22); z = z1
        for i in range(5):
            with b.an(0, 0, 0, 72 * i):
                with b.an(1250, 0, 0): r = 300; P2 = eck(8, r); h = 2100 + 900 * (i % 3); wandring(T, P2, P2, TIEF, h, 1000); sperr(P2, TIEF, h); b.dreh('t_senat', [(r * 1.1, h), (r * .8, h + 260), (0, h + 620)], 8, (500, 500))
        mast(8780, 1500, 22)
# ---------- the works: chimneys, fire, nobody lives there
def werke(x, y):
    b.gruppe = 'werke'
    with b.an(x, y, 0):
        q = random.Random(3)
        for i in range(-3, 4):
            for j in range(-3, 4):
                a, c = i * 1050 + q.uniform(-120, 120), j * 1050 + q.uniform(-120, 120)
                if (i + j) % 3 == 0:
                    r, h = q.uniform(190, 330), q.uniform(900, 2600)
                    with b.an(a, c, 0): b.dreh('t_werk', [(r * 1.5, TIEF - 200), (r * 1.15, -1200), (r * .86, h * .6), (r, h), (r * .82, h), (r * .7, h - 160)], 14, (800, 800)); b.dreh('l_glut', [(r * .72, h - 150), (0, h - 140)], 14); sperr(eck(8, r * 1.2), TIEF, -600); sperr(eck(8, r), -600, h); b.licht((0, 0, h + 200), 2600, (1, .32, .08)); [b.quad('x_rauch', (-r * 1.2 * math.cos(w9), -r * 1.2 * math.sin(w9), h - 60), (r * 1.2 * math.cos(w9), r * 1.2 * math.sin(w9), h - 60), (r * 3.4 * math.cos(w9) + 700, r * 3.4 * math.sin(w9), h + 3000), (-r * 3.4 * math.cos(w9) + 700, -r * 3.4 * math.sin(w9), h + 3000), (0, 0, 1, 2), fein=99999) for w9 in (.3, 1.87)]
                else:
                    w, d, h = q.uniform(560, 900), q.uniform(560, 900), q.uniform(-1900, 300); P = [(p[0] + a, p[1] + c) for p in recht(w, d)]; wandring('t_werk', P, P, TIEF - 200, h, 800); sperr(P, TIEF - 200, h); deckel('t_werk', P, h, 800)
                    b.quad('l_glut', (a - w * .3, c - d / 2 - 4, h - 260), (a + w * .3, c - d / 2 - 4, h - 260), (a + w * .3, c - d / 2 - 4, h - 200), (a - w * .3, c - d / 2 - 4, h - 200), (0, 0, 1, 1), fein=9999)
        for i in range(7): y9 = -3000 + i * 1000; b.rohr('t_werk', [(-3400, y9 + 200, -900 + 90 * (i % 3)), (-900, y9 + 200, -760), (900, y9 - 60, -760), (3400, y9 + 100, -900)], 70, 8, (500, 500), fein=FEIN)
        b.licht((0, 0, 1500), 6000, (1, .3, .1))
# ---------- the shaft down to level 1313
def schacht(x, y):
    b.gruppe = 'schacht'; r = 1700
    with b.an(x, y, 0):
        b.dreh('t_ring', [(r, -1500), (r + 900, -1420), (r + 1000, -1200), (r + 900, -1080), (r + 60, -1060), (r, -1120), (r, -1500)], 36, (900, 900)); b.dreh('l_blau', [(r + 1003, -1225), (r + 1003, -1185)], 36); b.dreh('l_bern', [(r - 4, -1180), (r - 4, -1220)], 36)
        prof = [(r, -8800), (r, -1450)]; n = 36
        for i in range(n):
            a, c = math.radians(360 * i / n), math.radians(360 * (i + 1) / n); p, q = (r * math.cos(a), r * math.sin(a)), (r * math.cos(c), r * math.sin(c))
            for j in range(6): z1 = -1450 - j * 1225; z0 = z1 - 1225; b.quad(ART[(j * 2 + i // 9) % 5], (*q, z0), (*p, z0), (*p, z1), (*q, z1), (i * .25, j, i * .25 + .25, j + 1), fein=FEIN)
            j = (i + .5) * 360 / n
            if i % 2 == 0:
                w0, w1 = math.radians(360 * i / n), math.radians(360 * (i + 2) / n); A = [(r * math.cos(w0), r * math.sin(w0)), ((r + 1000) * math.cos(w0), (r + 1000) * math.sin(w0)), ((r + 1000) * math.cos(w1), (r + 1000) * math.sin(w1)), (r * math.cos(w1), r * math.sin(w1))]; sperr(A, -1500, -1070); A2 = [A[0], (A[0][0] * 1.12, A[0][1] * 1.12), (A[3][0] * 1.12, A[3][1] * 1.12), A[3]]; sperr(A2, -9000, -1500)
        for j in range(7):
            z = -2100 - j * 1000; b.dreh('t_ring', [(r, z - 60), (r - 130, z - 30), (r - 130, z + 30), (r, z + 60)][::1], 36, (600, 600)); b.dreh('l_' + ('bern', 'rot', 'blau')[j % 3], [(r - 133, z - 9), (r - 133, z + 9)][::-1], 36); b.dreh('l_' + ('bern', 'rot', 'blau')[j % 3], [(r - 134, z + 9), (r - 134, z - 9)], 36); b.licht((0, 0, z - 300), 1500, ((1, .6, .3), (1, .25, .15), (.4, .6, 1))[j % 3])
        b.quad('t_tiefe', (-r, -r, -8790), (r, -r, -8790), (r, r, -8790), (-r, r, -8790), (0, 0, .7, .7), fein=9999)
        for j in range(4): z = -8400 + 420 * j; b.quad('x_dunstwarm', (-r, -r, z), (r, -r, z), (r, r, z), (-r, r, z), (0, 0, 1.2, 1.2), fein=9999)
        # v2.88 (Joel: "das 1313 schacht ding hat noch keine wand"): the inner wall is seen from inside only, so from the city the shaft was a glass tube.
        # The outer wall stands on the edge of the clip brushes (1.12 r): storeys, a ledge with light between them, buttresses
        A3 = eck(36, 1912, 0); H9 = [TIEF - 200, -4150, -3000, -1440]
        for j in range(3): wandring(ART[(j * 2 + 1) % 5], A3, A3, H9[j], H9[j + 1], o=j * .3)
        for j in (1, 2): b.dreh('t_ring', [(1912, H9[j] - 70), (2010, H9[j] - 30), (2010, H9[j] + 40), (1912, H9[j] + 80)], 36, (600, 600)); b.dreh('l_' + ('', 'bern', 'blau')[j], [(2013, H9[j] - 4), (2013, H9[j] + 14)], 36)
        for i in range(12):
            with b.an(0, 0, 0, 30 * i + 5): b.kasten('t_beton', 1900, -70, TIEF - 200, 2060, 70, -1470, 0, (512, 512)); b.kasten('l_bern', 2058, -5, -2700, 2064, 5, -1700, 0); b.box(1900, -70, TIEF - 200, 2060, 70, -1470, 'x_clip')
        for w in range(0, 360, 45):     # eight masts with lights around the rim, seen from far away
            with b.an(0, 0, 0, w + 20):
                with b.an(r + 700, 0, 0): b.kasten('t_beton', -34, -34, -1100, 34, 34, -300, 0, (512, 512)); b.kasten('l_blau', -38, -38, -330, 38, 38, -290, 0); schein(0, 0, -280, 200, 'blau'); b.box(-34, -34, -1100, 34, 34, -300, 'x_clip')
# ---------- monument plaza: the only place where one can touch the real rock of the planet
def denkmal(x, y):
    b.gruppe = 'denkmal'
    with b.an(x, y, 0):
        P = eck(12, 1750); wandring('t_senat', P, P, TIEF - 200, 260, 900); sperr(P, TIEF - 200, 260); deckel('t_platz', P, 260, 900); leiste(P, 220, 'bern', 24); q = np.random.RandomState(4); n, m = 26, 9; r0 = 720; H = 1250; ph = q.rand(6) * 6.28
        def f(i, j): a = 2 * math.pi * i / n; t = j / m; r = r0 * (1 - t) ** .8 * (1 + .20 * math.sin(3 * a + ph[0] + 3 * t) + .13 * math.sin(5 * a + ph[1]) + .09 * math.sin(9 * a + ph[2] + 6 * t)); return (r * math.cos(a) + 90 * t, r * math.sin(a) + 60 * t * math.sin(4 * t), 250 + H * t)
        for i in range(n):
            for j in range(m): b.quad('t_fels', f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1), (i / n * 4, 2 - j / m * 2, (i + 1) / n * 4, 2 - (j + 1) / m * 2)[0:1] + (2 - (j + 1) / m * 2, (i + 1) / n * 4, 2 - j / m * 2), fein=FEIN)
        sperr(eck(8, 640), 250, 250 + H * .5, eck(8, 360)); sperr(eck(8, 360), 250 + H * .5, 250 + H, eck(8, 60)); b.dreh('l_bern', [(1000, 268), (960, 268)], 40); [b.licht((1150 * math.cos(a), 1150 * math.sin(a), 520), 1300, (1, .68, .4)) for a in (0, 2.1, 4.2)]
        for i in range(12):
            with b.an(0, 0, 0, 30 * i + 15):
                with b.an(1420, 0, 260): b.dreh('t_senat', [(60, 0), (44, 40), (36, 420), (60, 470), (0, 520)], 8, (300, 500)); b.quad('l_blau', (-39, -9, 60), (-39, 9, 60), (-39, 9, 400), (-39, -9, 400), (0, 0, 1, 1), fein=999)

SENAT, REP, WERK, SCH, DENK = (13200, 7200), (10800, -10200), (-14300, -9600), (-9600, 10800), (4200, 14600)
tempel(); senat(*SENAT); republica(*REP); werke(*WERK); schacht(*SCH); denkmal(*DENK)
PLATZ = {'tempel': (3900, -3900, 420, 315), 'senat': (8700, 4600, 900, 225), 'schacht': (-6200, 7600, -700, 45), 'strassen': (-7600, -2900, 300, 90)}
landeplatz(*PLATZ['tempel'][:3], 45, arm=850); landeplatz(*PLATZ['senat'][:3], -60, arm=0); landeplatz(*PLATZ['schacht'][:3], 45, arm=1100); landeplatz(*PLATZ['strassen'][:3], 0, arm=0)
for n9 in ('senat', 'strassen'):
    x, y, z = PLATZ[n9][:3]; grp(x, y)
    with b.an(x, y, 0): P = eck(8, 190); wandring('t_beton', P, P, TIEF - 200, z - 200, 700); sperr(P, TIEF - 200, z - 200); leiste(P, z - 420, 'blau', 16)
# ---------- the city: blocks between avenues that stay open for flying
AV = [-19500, -16200, -12700, -9300, -5900, -2700 - 1300, 4000, 7400, 10800, 14200, 17600, 21000]     # middle of the avenues, both ways
FREI = [(0, -2200, 4700, 5400), (*SENAT, 4300, 4300), (*REP, 2300, 2300), (*WERK, 4300, 4300), (*SCH, 3300, 3300), (*DENK, 2500, 2500)] + [(p[0], p[1], 950, 950) for p in PLATZ.values()]
def frei(x, y, w, d): return all(abs(x - a) > c + w / 2 or abs(y - e) > g + d / 2 for a, e, c, g in FREI)
nT = 0
kant = [-21900] + AV + [21900]
for i in range(len(kant) - 1):
    for j in range(len(kant) - 1):
        x0, x1, y0, y1 = kant[i] + 560, kant[i + 1] - 560, kant[j] + 560, kant[j + 1] - 560
        if x1 - x0 < 500 or y1 - y0 < 500: continue
        nx, ny = max(1, round((x1 - x0) / 1500)), max(1, round((y1 - y0) / 1500)); dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
        for a in range(nx):
            for c in range(ny):
                x, y = x0 + dx * (a + .5), y0 + dy * (c + .5); w, d = dx * R.uniform(.62, .90), dy * R.uniform(.62, .90); w, d = min(w, d * 1.7), min(d, w * 1.7)
                if not frei(x, y, w, d): continue
                rand = max(abs(x), abs(y)) > 18500; nah = math.hypot(x, y) < 9000      # low around the temple, high at the edge: the temple has to stay visible, the end of the world not
                h = R.uniform(-600, 1500) if nah else R.uniform(300, 3400) ** 1.0; h = h * 1.6 + 900 if rand else h
                if R.random() < .10: h += R.uniform(1500, 3200) * (0.4 if nah else 1)
                turm(x, y, w, d, h, R.choice((0, 0, 90, 180, 0)) if abs(w - d) < 200 else R.choice((0, 180))); nT += 1
# v2.90 more landing places, in the open crossings (after the city: every tower stays where Joel knows it)
NEU = {'heights': (7400, -5900, 1120, 135), 'daecher': (7400, 10800, 1900, 225), 'plattform': (14200, -4000, 1120, 180), 'dex': (-4000, -9300, 240, 45), 'gassen': (-5900, 14200, -2900, 270), 'werke': (-9300, -5900, -300, 225)}
for n9, q9 in NEU.items():
    x, y, z = q9[:3]; landeplatz(x, y, z, 0, arm=0); grp(x, y)
    with b.an(x, y, 0): P = eck(8, 170); wandring('t_beton', P, P, TIEF - 200, z - 200, 700); sperr(P, TIEF - 200, z - 200); leiste(P, z - 420, {'gassen': 'rot', 'werke': 'rot', 'dex': 'bern'}.get(n9, 'blau'), 16)
PLATZ.update(NEU)
# floor of light, haze above it
b.gruppe = 'tiefe'; N9 = 15; q = 2 * S0 / N9
for i in range(N9):
    for j in range(N9):
        x, y = -S0 + i * q, -S0 + j * q
        if math.hypot(max(x - SCH[0], 0, SCH[0] - x - q), max(y - SCH[1], 0, SCH[1] - y - q)) < 1810:      # v2.88: cut round the shaft, before that a corner of the floor hung in it
            for f in range(24):
                yf = y + f * q / 24; dy = yf + q / 48 - SCH[1]; h9 = math.sqrt(max(0, 1805 ** 2 - dy * dy)); L9, R9 = SCH[0] - h9, SCH[0] + h9
                for xa, xb in ((x, min(x + q, L9)), (max(x, R9), x + q)) if h9 else ((x, x + q),):
                    if xb - xa > 1: b.quad('t_tiefe', (xa, yf, TIEF), (xb, yf, TIEF), (xb, yf + q / 24, TIEF), (xa, yf + q / 24, TIEF), (i * .5 + (xa - x) / q * .5, -(j + (f + 1) / 24) * .5, i * .5 + (xb - x) / q * .5, -(j + f / 24) * .5), fein=99999)
            continue
        b.quad('t_tiefe', (x, y, TIEF), (x + q, y, TIEF), (x + q, y + q, TIEF), (x, y + q, TIEF), (i * .5, -j * .5 - .5, i * .5 + .5, -j * .5), fein=99999)
for k, z in enumerate((-4700, -4100, -3400, -2600)):
    b.gruppe = 'dunst%d' % k
    for i in range(5):
        for j in range(5): q = 2 * S0 / 5; x, y = -S0 + i * q, -S0 + j * q; b.quad('x_dunstwarm', (x, y, z), (x + q, y, z), (x + q, y + q, z), (x, y + q, z), (i + k * .3, j + k * .2, i + 1 + k * .3, j + 1 + k * .2), fein=99999)
# air traffic along the avenues: strings of light, and the game code lets real speeders fly on the same lines
SPUR = []
def spur(a, c, z, v):
    grp((a[0] + c[0]) / 2, (a[1] + c[1]) / 2); d = np.subtract(c, a); l = np.linalg.norm(d); d = d / l; n = np.array((-d[1], d[0])) * 80; u = l / 2600
    b.quad('x_verkehr', (*(np.subtract(a, n)), z), (*(np.subtract(c, n)), z), (*(np.add(c, n)), z), (*(np.add(a, n)), z), (0, 0, u, 1), fein=99999); b.quad('x_verkehr', (*a, z - 80), (*c, z - 80), (*c, z + 80), (*a, z + 80), (.4, 0, u + .4, 1), fein=99999); SPUR.append((*a, z, *c, z, v))
def strecke(p, q, z):   # cut at landmarks
    n = 60; an = None
    for i in range(n + 1):
        x, y = p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n
        ok = i < n and all(math.hypot(x - a, y - c) > r for a, c, r in ((*SENAT, 3900), (*REP, 1900), (*SCH, 2900 if z < 0 else 0), (*DENK, 1500 if z < 1800 else 0), (*WERK, 3400 if z < 2700 else 0))) and (abs(x) > 3300 or abs(y) > 3300 or z > 7000) and not (abs(x) < 2500 and -7200 < y < -3000 and z < 900) and all(math.hypot(x - v[0], y - v[1]) > 800 or abs(z - v[2]) > 500 for v in PLATZ.values())
        if ok and an is None: an = (x, y)
        if not ok and an is not None:
            if math.dist(an, (x, y)) > 2500: spur(an, (x, y), z, 1); 
            an = None
for k, a in enumerate(AV):
    for m, z in enumerate((-1500, 700, 1500, 2350)):
        if (k + m) % 3 == 0: continue
        e = 150 if m % 2 else -150; L = 21800
        strecke(*(((a + e, -L), (a + e, L)) if (k + m) % 2 else ((a + e, L), (a + e, -L))), z + 60 * (k % 3)); strecke(*(((L, a - e), (-L, a - e)) if (k + m) % 2 else ((-L, a - e), (L, a - e))), z + 300 + 60 * (k % 3))
# warm light from the depths up the walls of the avenues
for a in AV[::1]:
    for c in range(-20000, 21000, 4000):
        for p in ((a, c), (c, a)):
            if frei(*p, 10, 10): b.licht((*p, -2300), R.uniform(2600, 5200), R.choice(((1, .45, .16), (1, .55, .25), (1, .36, .12), (.4, .6, 1))))
# ---------- hull: sky all round
b.gruppe = 'welt'; t = 64; D = [(-S0 - t, -S0 - t, ZU - t, S0 + t, S0 + t, ZU), (-S0 - t, -S0 - t, ZO, S0 + t, S0 + t, ZO + t), (-S0 - t, -S0, ZU, -S0, S0, ZO), (S0, -S0, ZU, S0 + t, S0, ZO), (-S0 - t, -S0 - t, ZU, S0 + t, -S0, ZO), (-S0 - t, S0, ZU, S0 + t, S0 + t, ZO)]
for q in D: b.box(*q, 'himmel', detail=False)
START = PLATZ['tempel'][:3]; x, y, z, w = PLATZ['tempel']; b.punkt('info_player_start', (x, y, z + 40), angle=w)

# ---------- shader
P = 'textures/ow_co/'; o = []; T = {f[:-4] for f in os.listdir(f'{BASE}/{P}')}
def sh(n, *z, bild=None): o.append(f'{P}{n}\n{{\n\tqer_editorimage {P}{bild or n}\n' + ''.join('\t' + x + '\n' for x in z) + '}\n')
def st(*z): return '{\n' + ''.join('\t\t' + x + '\n' for x in z) + '\t}'
for n in sorted(T):
    if n.startswith('t_') and not n.endswith('_g') and n != 't_tiefe': sh(n, 'surfaceparm nomarks', st('map $lightmap', 'rgbGen identity'), st(f'map {P}{n}', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen identity'), *([st(f'map {P}{n}_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen identity', 'glow')] if n + '_g' in T else []))
durch = ['surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'cull none']
sh('t_tiefe', 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}t_tiefe', 'rgbGen const ( .55 .46 .42 )', 'glow'))
LI = dict(weiss='1 .95 .86', bern='1 .62 .24', blau='.35 .66 1', rot='1 .17 .08', glut='1 .34 .07')
for n, c in LI.items():
    sh('l_' + n, 'cull none', 'surfaceparm nomarks', 'surfaceparm nolightmap', st('map $whiteimage', f'rgbGen const ( {c} )', 'glow'), bild='x_schein')
    sh('p_' + n, *durch, 'deformVertexes autoSprite', st(f'clampmap {P}x_schein', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'glow') if n != 'rot' else st(f'clampmap {P}x_schein', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .55 .45 0 .4', 'glow'), *([st('map $whiteimage', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen const ( 1 1 1 )')] if False else []), bild='x_schein')
Image.fromarray((np.asarray(Image.open(f'{BASE}/{P}x_schein.jpg').convert('RGB')).astype(float) * (1, .16, .08)).astype(np.uint8)).save(f'{BASE}/{P}x_scheinrot.jpg', quality=92)
o = [x.replace('x_schein\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen wave sin .55', 'x_scheinrot\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen wave sin .55') for x in o]
sh('l_atem', 'cull none', 'surfaceparm nomarks', 'surfaceparm nolightmap', st('map $whiteimage', 'rgbGen const ( .20 .05 .03 )'), st(f'map {P}x_glut', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .5 .5 0 .21', 'glow'), bild='x_schein')     # .21: the breath of the chamber far below (ow_sr.shader)
Image.new('RGB', (16, 16), (255, 62, 26)).save(f'{BASE}/{P}x_glut.jpg', quality=95)
sh('x_verkehr', *durch, st(f'map {P}x_verkehr', 'blendFunc GL_ONE GL_ONE', 'rgbGen identity', 'tcMod scroll -.34 0', 'glow'))
sh('x_dunstwarm', *durch, st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE_MINUS_SRC_COLOR', 'rgbGen const ( .62 .30 .20 )', 'tcMod scroll .004 .002'), bild='x_dunst')
sh('x_rauch', *durch, st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE_MINUS_SRC_COLOR', 'rgbGen const ( .20 .09 .06 )', 'tcMod scroll 0 .05'), bild='x_dunst') if False else sh('x_rauch', *durch, st(f'clampmap {P}x_schein', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .14 .05 .025 )', 'tcMod scale 1 .5'), bild='x_schein')
sh('himmel', 'surfaceparm sky', 'surfaceparm noimpact', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'q3map_sunExt 1 .56 .32 330 205 7 3 8', 'q3map_lightmapFilterRadius 0 0', 'q3map_skylight 170 2', f'q3map_lightimage {P}abend_up.jpg', f'skyParms {P}abend 1024 -', bild='abend_ft')
for n, z in (('x_caulk', ['nodraw', 'nomarks']), ('x_clip', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'playerclip', 'monsterclip', 'nomarks', 'noimpact'])): sh(n, *['surfaceparm ' + x for x in z], bild='x_schein')
os.makedirs(f'{BASE}/shaders', exist_ok=True); open(f'{BASE}/shaders/ow_co.shader', 'w').write('// Ueber den Daechern von Coruscant\n' + '\n'.join(o))
W = {'music': 'cinematic_1', 'message': 'Ueber den Daechern', 'gridsize': '900 900 700', 'distancecull': 26000, '_minvertexlight': 40, '_mingridlight': 40, '_color': '.80 .62 .70', 'ambient': 34, '_blocksize': '8192 8192 8192'}
print(len(o), 'shaders'); g, n1, n2 = b.schreiben(BASE, NAME, W, (START[0], START[1], START[2] + 60)); print(nT, 'towers', len(SPUR), 'lanes', n1, 'brushes', n2, 'ents', sum(g.values()), 'tris', max(g.values()), 'max per model')
ZU_ENG = {'6540 -6050 1060 -21800 -6050 1060', '-12850 21800 -1380 -12850 -6540 -1380', '-21800 10950 1920 7266 10950 1920', '-21800 -12550 1920 -15986 -12550 1920', '10950 -21800 2470 10950 -11626 2470', '-12353 -12550 -1080 21800 -12550 -1080', '2906 -5750 -1140 21800 -5750 -1140', '-21800 -9450 1000 -17440 -9450 1000', '-16350 -6540 -1440 -16350 21800 -1440', '-4150 -21800 -1380 -4150 21800 -1380', '10650 3633 -1380 10650 -8720 -1380', '21800 -3850 -1080 2180 -3850 -1080', '-10900 -9450 1000 9446 -9450 1000', '7250 -21800 -1440 7250 21800 -1440', '-16050 21800 760 -16050 -7266 760', '-16350 -21800 -1440 -16350 -11626 -1440', '-21800 -12550 -1080 -15986 -12550 -1080', '-21800 -5750 -1140 -2180 -5750 -1140', '-6540 10950 -1080 12353 10950 -1080', '7550 21800 760 7550 -5813 760'}
with open(f'{BASE}/coruscant.txt', 'w') as f: f.write(open(os.path.dirname(os.path.abspath(__file__)) + '/coruscant.txt').read() + '\n'); f.writelines('spur ' + ' '.join('%d' % v for v in s[:6]) + '\n' for i, s in enumerate(SPUR) if ' '.join('%d' % v for v in s[:6]) not in ZU_ENG)      # these touch a tower: light only (ow_cf pruef)
