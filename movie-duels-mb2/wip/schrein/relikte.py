# Relics of the shrine and the archive: every one its own mesh with its own collision (x_clip). Origin on the floor / the plate, front = -y.
# No model is a copy of a picture: the shapes come from what the sources tell (masks, blades, scrolls, amulets, tablets, urns, holocrons).
import math, random
import numpy as np
from bau import norm
from moebel import clip, hilt

S, C = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))

# ---------------- tools
def keil(b, sh, pts, y0, y1, fase=0.0, gr=(64, 64), rand=None):
    """outline in x, z (counter-clockwise from the front) pushed along y, with a bevel in front"""
    n = len(pts); m = np.mean(pts, 0); F = [tuple(p) for p in pts]; I = [tuple(np.array(p) + (m - np.array(p)) / max(1e-6, np.linalg.norm(m - np.array(p))) * fase) for p in pts] if fase else F
    uv = lambda p: (p[0] / gr[0], -p[1] / gr[1]); yv = y0 - (fase * .8 if fase else 0); r = rand or sh
    for i in range(n):
        j = (i + 1) % n
        b.tri(sh, ((m[0], yv, m[1]), (I[i][0], yv, I[i][1]), (I[j][0], yv, I[j][1])), (uv(m), uv(I[i]), uv(I[j])))
        b.tri(sh, ((m[0], y1, m[1]), (F[j][0], y1, F[j][1]), (F[i][0], y1, F[i][1])), (uv(m), uv(F[j]), uv(F[i])))
        if fase: b.quad(r, (F[i][0], y0, F[i][1]), (F[j][0], y0, F[j][1]), (I[j][0], yv, I[j][1]), (I[i][0], yv, I[i][1]), gr=gr)
        b.quad(r, (F[i][0], y1, F[i][1]), (F[j][0], y1, F[j][1]), (F[j][0], y0, F[j][1]), (F[i][0], y0, F[i][1]), gr=gr)
def kugel(b, sh, x, y, z, r, seg=14, zs=1.0, gr=(48, 48)):
    with b.an(x, y, z): b.dreh(sh, [(r * math.sin(math.pi * i / 8), -r * zs * math.cos(math.pi * i / 8)) for i in range(9)], seg, gr)
def pyr(b, sh, w0, w1, z0, z1, gr=(96, 96), deckel=True, uv=None):
    """four sides, w0 half width below, w1 half width above"""
    for i in range(4):
        with b.an(0, 0, 0, 90 * i): b.quad(sh, (-w0, -w0, z0), (w0, -w0, z0), (w1, -w1, z1), (-w1, -w1, z1), uv, gr=gr) if w1 > .01 else b.tri(sh, ((-w0, -w0, z0), (w0, -w0, z0), (0, 0, z1)), ((0, 1), (1, 1), (.5, 0)))
    if deckel and w1 > .01: b.quad(sh, (-w1, -w1, z1), (w1, -w1, z1), (w1, w1, z1), (-w1, w1, z1), gr=gr)
def feld(b, sh, f, nu, nv, gr=(32, 32)):
    """surface over a grid with smooth light: f(u, v) -> point, u from left to right, v from bottom to top, seen from the front"""
    P = [[np.array(f(i / nu, j / nv), float) for i in range(nu + 1)] for j in range(nv + 1)]
    def nr(i, j): a = P[j][min(i + 1, nu)] - P[j][max(i - 1, 0)]; c = P[min(j + 1, nv)][i] - P[max(j - 1, 0)][i]; return norm(np.cross(a, c))
    for j in range(nv):
        for i in range(nu):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; p = [P[y][x] for x, y in q]; k = [nr(x, y) for x, y in q]; t = [(e[0] / gr[0], -e[2] / gr[1]) for e in p]
            b.tri(sh, (p[0], p[1], p[2]), (t[0], t[1], t[2]), (k[0], k[1], k[2]), 1e9); b.tri(sh, (p[0], p[2], p[3]), (t[0], t[2], t[3]), (k[0], k[2], k[3]), 1e9)

# ---------------- masks: one shape, eight faces
MASKEN = [  # shader, width, height, jaw, brow, cheek, nose, eye (slant, width, height), horns, slits, extra
    dict(sh='m_nacht', w=8, h=13, kinn=.55, brau=1.5, wange=1.2, nase=1.4, auge=(14, 3.0, .9), horn=0, schlitz=0),
    dict(sh='m_knochen', w=8.4, h=12, kinn=.8, brau=1.0, wange=1.8, nase=.5, auge=(-4, 2.6, 1.7), horn=0, schlitz=5),
    dict(sh='m_bronze', w=9, h=14, kinn=.45, brau=2.2, wange=.8, nase=2.0, auge=(22, 3.4, .7), horn=2, schlitz=3),
    dict(sh='m_rost', w=8.6, h=12.5, kinn=.9, brau=.8, wange=.6, nase=.2, auge=(0, 5.2, .55), horn=0, schlitz=7),
    dict(sh='m_gold', w=8, h=14.5, kinn=.4, brau=1.2, wange=1.5, nase=1.8, auge=(9, 2.7, 1.0), horn=0, schlitz=0),
    dict(sh='m_blutstoff', w=8.8, h=13.5, kinn=.6, brau=2.0, wange=1.6, nase=1.0, auge=(18, 3.0, 1.0), horn=4, schlitz=4),
    dict(sh='m_dunkel', w=9.4, h=12, kinn=1.0, brau=.6, wange=.3, nase=0, auge=(0, 6.4, .45), horn=0, schlitz=9),
    dict(sh='m_nacht', w=9, h=15, kinn=.35, brau=2.6, wange=2.0, nase=2.4, auge=(26, 3.6, .9), horn=6, schlitz=2),
]
def gesicht(b, art=0, s=1.0, glut=True, hinten=True):
    """the mask alone, middle at the origin, looking to -y"""
    m = MASKEN[art % len(MASKEN)]; W, H = m['w'] * s, m['h'] * s
    def f(u, v):
        x = u * 2 - 1; y = v * 2 - 1; breit = (1 - max(0, -y) ** 1.6 * (1 - m['kinn'])) * (1 - max(0, y) ** 3 * .30); a = x * 1.35; X = W * breit * math.sin(a) / math.sin(1.35); Y = -W * .95 * (math.cos(a) - .22) * (1 - .16 * y * y)
        g = lambda q, d: math.exp(-(q / d) ** 2)
        Y -= s * (m['brau'] * g(y - .38 - .10 * abs(x) * (1 if m['auge'][0] > 0 else -1), .13) * g(x, .75) + m['nase'] * g(x, .13) * g(y + .02, .36) + m['wange'] * g(abs(x) - .52, .2) * g(y + .2, .22) + .8 * g(x, .34) * g(y + .82, .2))
        Y += s * 1.5 * g(abs(x) - .40, .22) * g(y - .14, .12) + s * .5 * g(x, .3) * g(y + .5, .1); return X, Y, H * y
    feld(b, m['sh'], f, 14, 16)
    if hinten: feld(b, 'm_schwarz', lambda u, v: (lambda p: (p[0] * .97, p[1] + 1.4 * s, p[2]))(f(1 - u, v)), 8, 8)
    sl, ew, eh = m['auge']
    for q in (-1, 1):   # eyes: a dark slit with something behind it
        w0 = ew * s; p = f(.5 + q * .2, .57)
        with b.an(p[0], p[1] - .5 * s, p[2], q * 21, 0, -q * 0):
            with b.an(0, 0, 0, 0, -q * sl):
                k = [(-w0 * .5, 0), (-w0 * .1, -eh * .5 * s), (w0 * .45, -eh * .35 * s), (w0 * .5, 0), (w0 * .1, eh * .5 * s), (-w0 * .4, eh * .3 * s)]; o = [(a * 1.35, c * 1.7) for a, c in k]
                b.tri('m_schwarz', [(o[i][0], -.05, o[i][1]) for i in (0, 1, 2)], ((0, 0),) * 3); [b.tri('m_schwarz', [(o[0][0], -.05, o[0][1]), (o[i][0], -.05, o[i][1]), (o[i + 1][0], -.05, o[i + 1][1])], ((0, 0),) * 3) for i in (2, 3, 4)]
                sh = 'l_rot' if glut else 'm_schwarz'; [b.tri(sh, [(k[0][0], -.12, k[0][1]), (k[i][0], -.12, k[i][1]), (k[i + 1][0], -.12, k[i + 1][1])], ((0, 0), (.1, 0), (.1, .1))) for i in (1, 2, 3, 4)]
    n = m['schlitz']
    for i in range(n):
        x = (i - (n - 1) / 2) / max(1, n) * .8; p = f(.5 + x * .5, .16); b.kasten('m_schwarz', p[0] - .28 * s, p[1] - .35 * s, p[2] - 1.5 * s, p[0] + .28 * s, p[1] + .6 * s, p[2] + 1.6 * s)
    for i in range(m['horn']):
        q = -1 if i % 2 else 1; k = i // 2; x = q * (.45 + .22 * k) * W; z = H * (.86 - .16 * k); b.rohr(m['sh'] if art % 8 != 7 else 'm_knochen', [(x, -2 * s, z), (x * 1.22, -2.6 * s, z + 4.2 * s), (x * 1.18, -.6 * s, z + 8.4 * s - k * 2 * s), (x * 1.0, 1.4 * s, z + 11 * s - k * 3 * s)], [1.5 * s, 1.25 * s, .8 * s, .12 * s], 7, (16, 16))
def maske(b, x, y, z, yaw=0, art=0, s=1.0, glut=True):
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (5.5, 0), (5.5, 1.2), (3.2, 2.4), (.9, 4), (.9, 10)], 8, (32, 32), False)
        with b.an(0, 2, 8 + MASKEN[art % 8]['h'] * s): gesicht(b, art, s, glut)
        clip(b, -8, -9, 0, 8, 5, 8 + 2 * MASKEN[art % 8]['h'] * s)
def helm(b, x, y, z, yaw=0, art=0):
    with b.an(x, y, z, yaw):
        sh = ('m_rost', 'm_bronze', 'm_nacht')[art % 3]; b.dreh(sh, [(9, 0), (9.6, 5), (9.4, 12), (8, 17.5), (4.6, 21), (0, 22)], 18, (48, 48)); b.dreh('m_gold', [(9.9, 4), (10.2, 5), (9.9, 6)], 18, (32, 32)); keil(b, 'm_schwarz', [(-6, 6), (6, 6), (7.4, 11), (0, 9.4), (-7.4, 11)], -10.1, -6, .3); keil(b, 'm_schwarz', [(-1, 0), (1, 0), (1.2, 8), (-1.2, 8)], -10.3, -6)
        keil(b, 'm_gold', [(-1.6, 10), (1.6, 10), (.6, 25), (0, 27), (-.6, 25)], -9.8, 6, .3)
        for q in (-1, 1):
            if art % 3 != 1: b.rohr('m_knochen', [(q * 9, 0, 14), (q * 15, 0, 17), (q * 18, -1, 24), (q * 16, -2, 31)], [2.2, 1.9, 1.2, .2], 8, (24, 24))
            else: [keil(b, sh, [(q * 9.5 - 1, 8 + k * 5), (q * 9.5 + 1, 8 + k * 5), (q * 9.5 + q * 6, 13 + k * 6)][::(1 if q > 0 else 1)], -1, 1) for k in range(3)]
        clip(b, -10, -10, 0, 10, 10, 26)

# ---------------- holocrons
def holocron_sith(b, x, y, z, s=8, yaw=0, wach=True, hoch=0):
    """black frame, panes with circuits, a triangle in each, little triangles at the corners (own shape after the reference)"""
    g = 's_glas_wach' if wach else 's_glas'; H = s * 1.9
    with b.an(x, y, z + hoch, yaw):
        pyr(b, 'm_schwarz', s * 1.02, s * 1.02, 0, s * .12); pyr(b, 'm_gold', s * .98, s * .98, s * .12, s * .18); b.quad('m_schwarz', (-s, s, 0), (s, s, 0), (s, -s, 0), (-s, -s, 0)) if hoch else None
        for i in range(4):
            with b.an(0, 0, s * .18, 90 * i):
                P = lambda u, v, o=0: ((u * (1 - v)) * s, -s * (1 - v) - o * .88, v * H + o * .47)
                b.tri(g, (P(-1, 0), P(1, 0), P(0, 1)), ((.05, .95), (.95, .95), (.5, .05)))
                for a, c in (((-1, 0), (1, 0)), ((1, 0), (0, .999)), ((0, .999), (-1, 0))):   # frame
                    p, q = np.array(P(*a, .0)), np.array(P(*c, .0)); b.rohr('m_schwarz', [p, q], s * .075, 4, (32, 32))
                t = lambda u, v: P(u, v, s * .02); b.tri('x_dreieck_rot', (t(-.52, .16), t(.52, .16), t(0, .70)), ((0, 1), (1, 1), (.5, 0)))
                for u, v in ((-.72, .06), (.72, .06), (0, .80)): k = .13; b.tri('m_gold', (t(u - k, v), t(u + k, v), t(u, v + k * .9)), ((0, 0), (.2, 0), (.1, .2)))
        if wach: [b.quad('h_rot', (-s * 2.1 * C(a), -s * 2.1 * S(a), -s * .8), (s * 2.1 * C(a), s * 2.1 * S(a), -s * .8), (s * 2.1 * C(a), s * 2.1 * S(a), s * 3), (-s * 2.1 * C(a), -s * 2.1 * S(a), s * 3), (0, 0, 1, 1), fein=9999) for a in (0, 90)]
        clip(b, -s, -s, 0, s, s, H * .8)
def holocron_jedi(b, x, y, z, s=6, yaw=0, hoch=0):
    with b.an(x, y, z + hoch, yaw):
        b.kasten('m_kyberblau', -s * .9, -s * .9, s * .1, s * .9, s * .9, s * 1.9)
        for i in range(4):
            with b.an(0, 0, s, 90 * i):
                for q in (-1, 1): b.kasten('m_bronze', q * s - s * .14, -s * 1.02, -s, q * s + s * .14, -s * .8, s, .2)
                for q in (-1, 1): b.kasten('m_bronze', -s, -s * 1.02, q * s - s * .12, s, -s * .84, q * s + s * .12, .2)
                b.rohr('m_bronze', [(s * .55 * C(a), -s * .95, s * .55 * S(a)) for a in range(0, 361, 45)], s * .06, 4, (16, 16)); [b.rohr('m_bronze', [(s * .55 * C(a), -s * .95, s * .55 * S(a)), (s * 1.0 * C(a), -s * .95, s * 1.0 * S(a))], s * .05, 4, (16, 16)) for a in (0, 90, 180, 270)]
        for q in (0, 90): b.quad('h_blau', (-s * 2.4 * C(q), -s * 2.4 * S(q), -s), (s * 2.4 * C(q), s * 2.4 * S(q), -s), (s * 2.4 * C(q), s * 2.4 * S(q), s * 3), (-s * 2.4 * C(q), -s * 2.4 * S(q), s * 3), (0, 0, 1, 1), fein=9999)
        clip(b, -s, -s, 0, s, s, s * 2)
def kugel_auge(b, x, y, z, r=16, yaw=0):
    """meditation sphere: black, closed, one eye"""
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(r * .9, 0), (r * .7, 3), (r * .45, 5), (r * .5, 7)], 12, (48, 48), False); kugel(b, 'm_nacht', 0, 0, r + 4, r, 20)
        for a in (0, 60, 120): 
            with b.an(0, 0, r + 4, a): b.rohr('m_gold', [(r * 1.01 * C(t), 0, r * 1.01 * S(t)) for t in range(-90, 271, 24)], r * .035, 5, (16, 16))
        with b.an(0, -r * .98, r + 4): b.dreh('m_gold', [(0, 0)], 3) if False else keil(b, 'm_gold', [(-r * .62, 0), (0, -r * .34), (r * .62, 0), (0, r * .34)], 0, 2, .6); keil(b, 'l_rot', [(-r * .42, 0), (0, -r * .19), (r * .42, 0), (0, r * .19)], -.9, 1); keil(b, 'm_schwarz', [(-r * .05, -r * .17), (r * .05, -r * .17), (r * .05, r * .17), (-r * .05, r * .17)], -1.1, 1)
        clip(b, -r * .8, -r * .8, 0, r * .8, r * .8, 2 * r + 3)

# ---------------- blades
def schwert(b, x, y, z, yaw=0, art=0, L=62, steht=True):
    """sword of the Sith alchemists: no light, only an edge. Point down in a stone, or lying"""
    with b.an(x, y, z, yaw):
        def klinge():
            k = art % 3; n = 10; mitte = [(3.2 * math.sin(i / n * 3.1) * (1 if k == 1 else .0) + (1.1 * math.sin(i / n * 14) if k == 2 else 0), i / n * L) for i in range(n + 1)]; br = [(3.6 - 1.2 * i / n if k != 0 else 2.6 + 1.7 * math.sin(i / n * 2.6)) * (1 if i < n else .05) for i in range(n + 1)]
            for i in range(n):
                (x0, z0), (x1, z1) = mitte[i], mitte[i + 1]; b0, b1 = br[i], br[i + 1]
                for q in (-1, 1):
                    for y_ in (-1, 1): p = ((x0, y_ * .8, z0), (x0 + q * b0, 0, z0), (x1 + q * b1, 0, z1), (x1, y_ * .8, z1)); p = p if q * y_ < 0 else p[::-1]; b.quad('m_nacht' if k != 1 else 'm_rost', *p, gr=(48, 48))
                if i % 2 == 0 and i < 9: b.quad('l_rot', (x0 - .3, -.95, z0 + 2), (x0 + .3, -.95, z0 + 2), (x1 + .3, -.95, z1 - 1), (x1 - .3, -.95, z1 - 1), fein=99)
            keil(b, 'm_gold', [(-9, -1), (-6, -3), (6, -3), (9, -1), (10, 3), (5, 1), (-5, 1), (-10, 3)], -1.6, 1.6, .4); b.rohr('m_leder', [(0, 0, -3), (0, 0, -15)], 1.3, 8, (16, 16)); [b.dreh('m_gold', [(1.35, -4 - 3 * i), (1.7, -4.5 - 3 * i), (1.35, -5 - 3 * i)], 8, (16, 16)) for i in range(4)]; kugel(b, 'm_blut', 0, 0, -17, 2.4, 8)
        if steht:
            b.dreh('m_nacht', [(0, 0), (13, 0), (12, 4), (8, 9), (3, 10), (0, 10)], 7, (64, 64), False)
            with b.an(0, 0, L + 1, 0, 0, 180): klinge()
            clip(b, -8, -4, 0, 8, 4, L + 18)
        else:
            for q in (-1, 1): b.kasten('m_nacht', q * L * .33 - 2, -4, 0, q * L * .33 + 2, 4, 7, .8)
            with b.an(-L / 2, 0, 8, 0, 90): klinge()
            clip(b, -L * .7, -5, 0, L * .6, 5, 12)
def axt(b, x, y, z, yaw=0, neig=8):
    with b.an(x, y, z, yaw, 0, neig):
        b.rohr('m_leder', [(0, 0, 0), (0, 0, 84)], 1.5, 8, (24, 24)); b.dreh('m_rost', [(1.6, 60), (3, 62), (3, 78), (1.6, 80)], 8, (24, 24))
        for q in (-1, 1): k = [(q * 2.5, 63), (q * 8, 60), (q * 17, 52), (q * 20, 70), (q * 17, 88), (q * 8, 79), (q * 2.5, 77)]; keil(b, 'm_rost', k if q > 0 else k[::-1], -.9, .9, .7)
        keil(b, 'm_rost', [(-1.6, 82), (1.6, 82), (0, 98)], -.8, .8, .3); [b.dreh('m_gold', [(1.55, 20 + 9 * i), (2.1, 21 + 9 * i), (1.55, 22 + 9 * i)], 8, (16, 16)) for i in range(4)]; clip(b, -14, -3, 0, 14, 3, 92)
def lanze(b, x, y, z, yaw=0, neig=6, art=0):
    with b.an(x, y, z, yaw, 0, neig):
        b.rohr('m_dunkel', [(0, 0, 0), (0, 0, 104)], 1.2, 7, (24, 24)); keil(b, 'm_nacht', [(-1, 100), (1, 100), (4.4, 108), (1.4, 122), (0, 132), (-1.4, 122), (-4.4, 108)], -.7, .7, .5); keil(b, 'l_rot', [(-.4, 104), (.4, 104), (.2, 122), (-.2, 122)], -1.4, 1.4)
        for q in (-1, 1): b.rohr('m_blutstoff', [(q * .6, -1, 98), (q * 3.5, -2, 90), (q * 3, -1.5, 80), (q * 4.6, -2.4, 70)], [1.2, 1.7, 1.3, .3], 5, (16, 16)); (art % 2) and b.rohr('m_nacht', [(q * 1, 0, 100), (q * 8, 0, 104), (q * 9, 0, 113)], [1, .9, .1], 6, (16, 16))
        clip(b, -3, -3, 0, 3, 3, 124)
def dolch(b, x, y, z, yaw=0, art=0):
    with b.an(x, y, z, yaw):
        b.kasten('m_blutstoff', -13, -7, 0, 13, 7, 2.2, 1); 
        with b.an(-7, 0, 3.4, 0, 90): keil(b, 'm_nacht' if art % 2 else 'm_knochen', [(-1.7, 0), (1.7, 0), (2.3, 6), (.7, 15), (0, 18), (-1.2, 12), (-.6, 6)], -.4, .4, .3); keil(b, 'm_gold', [(-3.6, -1), (3.6, -1), (2.4, .8), (-2.4, .8)], -.8, .8); b.rohr('m_leder', [(0, 0, -1), (0, 0, -7)], .8, 7, (16, 16)); kugel(b, 'm_blut', 0, 0, -8, 1.2, 7)
        clip(b, -13, -7, 0, 13, 7, 4)
def griffe(b, x, y, z, yaw=0, n=3, art=0):
    """hilts on a rack: straight, curved, with a cross guard, a long one for two blades"""
    with b.an(x, y, z, yaw):
        w = n * 9; b.kasten('m_nacht', -w / 2 - 3, -5, 0, w / 2 + 3, 5, 3, 1); b.kasten('m_gold', -w / 2 - 3.2, -5.2, 1, w / 2 + 3.2, 5.2, 1.6)
        for i in range(n):
            k = (i + art) % 4
            with b.an((i - (n - 1) / 2) * 9, 0, 3, 20 * i):
                if k == 0: hilt(b, 0, 0, 0, 0, i + art, True)
                elif k == 1: b.rohr('m_stahl', [(0, 0, 0), (0, 0, 4), (.8, 0, 8), (2.6, 0, 11.4)], [1.5, 1.3, 1.3, 1.6], 9, (16, 16)); [b.dreh('m_schwarz', [(1.45, 1 + q), (1.75, 1.4 + q), (1.45, 1.8 + q)], 9, (16, 16)) for q in range(3)]
                elif k == 2: b.dreh('m_schwarz', [(0, 0), (1.5, 0), (1.6, 9), (2.2, 10), (2.2, 12), (0, 12)], 9, (16, 16)); b.rohr('m_stahl', [(-4.4, 0, 10.6), (4.4, 0, 10.6)], 1, 8, (16, 16), True); b.kasten('m_rot', -.6, -1.9, 5, .6, -1.4, 6.4)
                else: b.dreh('m_dunkel', [(0, 0), (1.6, 0), (1.3, 3), (1.3, 10), (1.8, 11.5), (1.8, 13), (1.3, 14.5), (1.3, 21), (1.6, 24), (0, 24)], 9, (16, 16)); b.dreh('m_gold', [(1.9, 11.8), (2.1, 12.2), (1.9, 12.6)], 9, (16, 16))
        clip(b, -w / 2 - 3, -5, 0, w / 2 + 3, 5, 15)

# ---------------- writing
def schriftrolle(b, x, y, z, yaw=0, L=20, W=13):
    with b.an(x, y, z, yaw):
        n = 8; f = lambda i: (-L / 2 + L * i / n, 2.0 * math.exp(-((i / n - .0) / .12) ** 2) + 2.0 * math.exp(-((i / n - 1) / .12) ** 2) + .5 + .3 * math.sin(i))
        for i in range(n): (a, p), (c, q) = f(i), f(i + 1); b.quad('p_schrift', (a, -W / 2, p), (c, -W / 2, q), (c, W / 2, q), (a, W / 2, p), (i / n, 0, (i + 1) / n, 1), fein=99)
        for q in (-1, 1): b.rohr('m_pergament', [(q * L / 2 + q, -W / 2, 2.2), (q * L / 2 + q, W / 2, 2.2)], 1.9, 9, (24, 24), True); b.rohr('m_gold', [(q * L / 2 + q, -W / 2 - 2.4, 2.2), (q * L / 2 + q, W / 2 + 2.4, 2.2)], .7, 6, (16, 16), True)
        clip(b, -L / 2 - 3, -W / 2, 0, L / 2 + 3, W / 2, 4)
def rollen(b, x, y, z, yaw=0, n=6, seed=1):
    r = random.Random(seed)
    with b.an(x, y, z, yaw):
        for i in range(n):
            j = i if i < 3 else i - 3 if i < 5 else 0; h = 0 if i < 3 else 1 if i < 5 else 2; X = (j - 1) * 5 + h * 2.5; Z = 2.4 + h * 4.3; l = r.uniform(7, 10); b.rohr('m_pergament', [(X, -l, Z), (X, l, Z)], 2.35, 9, (24, 24), True); b.rohr('m_blutstoff' if i % 2 else 'm_leder', [(X, -1, Z), (X, 1, Z)], 2.6, 9, (16, 16)); b.rohr('m_gold', [(X, -l - 1.6, Z), (X, l + 1.6, Z)], .6, 5, (16, 16), True)
        clip(b, -8, -9, 0, 8, 9, 12)
def buch(b, x, y, z, yaw=0, offen=False, ketten=True):
    with b.an(x, y, z, yaw):
        if offen:
            for q in (-1, 1):
                feld(b, 'p_schrift', lambda u, v, q=q: ((lambda t: (q * (t * 12), -8 + 16 * v, 2.6 + 2.4 * math.sin(t * 2.4)))(u if q > 0 else 1 - u)), 5, 3, (24, 24)); b.kasten('m_leder', min(0, q * 13), -9, 0, max(0, q * 13), 9, 1.4, .4); b.kasten('m_pergament', min(q * .5, q * 11.6), -8, 1.4, max(q * .5, q * 11.6), 8, 2.6)
            clip(b, -13, -9, 0, 13, 9, 5)
        else:
            b.kasten('m_leder', -9, -12, 0, 9, 12, 1.4, .4); b.kasten('m_pergament', -8, -11, 1.4, 8.4, 11, 6.2); b.kasten('m_leder', -9, -12, 6.2, 9, 12, 7.6, .4); b.kasten('m_leder', -9.6, -12, 0, -8, 12, 7.6, .4)
            for q in (-1, 1):
                for w in (-1, 1): b.kasten('m_gold', q * 7.6 - 1.8, w * 10.6 - 1.8, 7.2, q * 7.6 + 1.8, w * 10.6 + 1.8, 8, .2)
            with b.an(0, 0, 7.8): gesicht_klein(b)
            if ketten: [b.rohr('m_rost', [(-10, k * 6 + .5 * math.sin(i * 3), i * 0) if False else (-10 + 20 * i / 14, k * 6 + .7 * math.sin(i * 2.4), 8.3 + .3 * (i % 2)) for i in range(15)], .7, 5, (12, 12)) for k in (-1, 1)]; b.kasten('m_rost', 8, -2.4, 3, 11, 2.4, 8, .5)
            clip(b, -10, -12, 0, 11, 12, 9)
def gesicht_klein(b):
    b.dreh('m_gold', [(4, 0), (4.2, .5), (3.4, .9), (0, 1.1)], 12, (16, 16)); [b.kasten('l_rot', q * 1.5 - .8, -.35, 1, q * 1.5 + .8, .35, 1.3) for q in (-1, 1)]
def tafel(b, x, y, z, yaw=0, w=26, h=36, neig=12, bruch=False):
    with b.an(x, y, z, yaw):
        b.kasten('m_nacht', -w * .4, -4, 0, w * .4, 9, 3, 1); 
        with b.an(0, 0, 3, 0, 0, -neig):
            p = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .92), (w * .3, h), (-w * .3, h), (-w / 2, h * .92)] if not bruch else [(-w / 2, 0), (w / 2, 0), (w / 2, h * .5), (w * .2, h * .62), (0, h * .55), (-w * .3, h * .8), (-w / 2, h * .74)]
            keil(b, 'm_nacht', p, 0, 4, 0); q = [(a * .86, 2 + c * .9) for a, c in p]; m = np.mean(q, 0); uv = lambda e: (e[0] / w + .5, 1 - e[1] / h)
            for i in range(len(q)): u, v = q[i], q[(i + 1) % len(q)]; b.tri('p_tafel', ((m[0], -.4, m[1]), (u[0], -.4, u[1]), (v[0], -.4, v[1])), (uv(m), uv(u), uv(v)))
        clip(b, -w / 2, -4, 0, w / 2, 11, h + 2)

# ---------------- bodies
def schaedel(b, x, y, z, yaw=0, s=1.0, hoerner=True):
    """skull of a beast from Korriban: long snout, too many teeth"""
    with b.an(x, y, z, yaw):
        def f(u, v): t = v; a = (u * 2 - 1) * math.pi; r = s * (9.5 * math.exp(-((t - .18) / .26) ** 2) + 5.2 * (1 - t) + 1.6); hh = s * (8 * math.exp(-((t - .2) / .25) ** 2) + 4.2 * (1 - t) + 1.8); return r * math.sin(a), s * (12 - 34 * t), 9 * s + hh * -math.cos(a) * -1 * .9 - s * 2.4 * t
        feld(b, 'm_knochen', lambda u, v: f(1 - u, v), 16, 12)
        for q in (-1, 1):
            kugel(b, 'm_schwarz', q * 6.4 * s, 1 * s, 12.5 * s, 2.9 * s, 9); kugel(b, 'm_schwarz', q * 1.7 * s, -20.5 * s, 9.5 * s, 1.0 * s, 7)
            if hoerner: b.rohr('m_knochen', [(q * 6 * s, 8 * s, 15 * s), (q * 14 * s, 13 * s, 21 * s), (q * 20 * s, 10 * s, 29 * s), (q * 19 * s, 2 * s, 36 * s)], [2.8 * s, 2.4 * s, 1.5 * s, .2 * s], 8, (24, 24))
            for k in range(7): yy = -20 + k * 3.4; w = (2.4 + k * .75) * s; b.rohr('m_knochen', [(q * w, yy * s, 6.4 * s), (q * w * 1.04, yy * s - .4 * s, (2.0 + (k % 3)) * s)], [.95 * s, .1 * s], 5, (12, 12))
        clip(b, -10 * s, -20 * s, 0, 10 * s, 14 * s, 20 * s)
def hand(b, x, y, z, yaw=0, s=1.0):
    """a hand of bone that will not let go of a ring"""
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (7, 0), (7, 2), (4, 4), (0, 4)], 6, (32, 32), False); b.rohr('m_knochen', [(-.9, 0, 3), (-.7, 0, 14 * s)], [1.2, .9], 6, (16, 16)); b.rohr('m_knochen', [(1.0, 0, 3), (.8, 0, 14 * s)], [1.0, .8], 6, (16, 16)); b.kasten('m_knochen', -3 * s, -1.2, 13 * s, 3 * s, 1.2, 19 * s, .8)
        for i in range(5):
            q = (i - 1.8) * 1.65 * s; l = (6, 8.5, 9.4, 8.6, 6.6)[i] * s; g = [(q * .8, 0, 18 * s), (q * 1.2, -.8, (18 + l * .5) / 1 * 1), (q * 1.25, -3.6, 18 * s + l * .85), (q * 1.1, -5.4, 18 * s + l * .62)]; b.rohr('m_knochen', g, [.95, .75, .65, .25], 6, (12, 12)); [kugel(b, 'm_knochen', *p, .95, 6) for p in g[1:3]]
        b.rohr('m_gold', [(1.5 * C(a) + .3, -4.6, 21.5 * s + 1.5 * S(a)) for a in range(0, 361, 40)], .4, 5, (8, 8)); clip(b, -5, -5, 0, 5, 3, 28 * s)
def handschuh(b, x, y, z, yaw=0):
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (6.5, 0), (6.5, 2), (2, 3), (1.4, 6), (1.4, 10)], 8, (32, 32), False); b.dreh('m_rost', [(5.4, 8), (5.9, 9), (4.2, 17), (3.4, 21), (3.6, 23)], 12, (32, 32))
        for k in range(3): b.dreh('m_gold', [(5.6 - k * .8, 10 + k * 4), (6.1 - k * .8, 10.6 + k * 4), (5.4 - k * .8, 11.4 + k * 4)], 12, (16, 16))
        b.kasten('m_rost', -4, -1.9, 22, 4, 1.9, 29, 1); kugel(b, 'm_blut', 0, -2, 26, 1.9, 8)
        for i in range(4): q = (i - 1.5) * 2; b.rohr('m_rost', [(q, 0, 29), (q * 1.1, -1.4, 33), (q * 1.1, -4.6, 34.4), (q, -6.2, 31.6)], [1.05, 1, .9, .1], 6, (12, 12))
        b.rohr('m_rost', [(4, 0, 24), (6.4, -1.8, 27), (5.6, -4.6, 29.6)], [1.1, 1, .1], 6, (12, 12)); clip(b, -6, -6, 0, 6, 6, 34)
def panzer(b, x, y, z, yaw=0, art=0):
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (12, 0), (12, 2), (2.2, 3), (1.6, 34), (0, 34)], 8, (32, 32), False); sh = 'm_rost' if art % 2 else 'm_nacht'
        for w0 in (0, 180): b.dreh(sh, [(9.5, 32), (10.5, 36), (9.4, 43), (12.4, 52), (13.6, 58), (11, 64), (6, 67)], 10, (48, 48), True, w0 + 8, w0 + 172)
        for q in (-1, 1):
            for k in range(4): b.dreh(sh, [(8.6 - k * .7, 0), (7.6 - k * .9, 4.6), (3, 7.6 - k)], 9, (32, 32)) if False else None
            with b.an(q * 15, 0, 61, 0, q * 24): [b.dreh('m_gold' if k == 2 else sh, [(7.4 - k * 1.2, -4.5 + k * 3), (6.6 - k * 1.2, -.6 + k * 3), (1.2, 2.6 + k * 2.4)], 12, (32, 32)) for k in range(3)]; b.rohr('m_knochen', [(0, 0, 6), (q * 2, 0, 11), (q * 1, -1, 16)], [1.6, 1.1, .1], 6, (12, 12))
        keil(b, 'm_gold', [(-3.4, 52), (0, 46), (3.4, 52), (0, 58)], -13.6, -10, .5); keil(b, 'l_rot', [(-1.7, 52), (0, 49), (1.7, 52), (0, 55)], -14.3, -11)
        for k in range(5): 
            a = 200 + k * 35; 
            with b.an(0, 0, 0, a + 90): b.quad('m_leder', (-3.4, -9.8, 22), (3.4, -9.8, 22), (3.1, -9.4, 34), (-3.1, -9.4, 34), fein=99); b.quad('m_leder', (3.4, -9.4, 22), (-3.4, -9.4, 22), (-3.1, -9.0, 34), (3.1, -9.0, 34), fein=99)
        clip(b, -14, -11, 0, 14, 11, 70)
def huelle_robe(b, x, y, z=0, yaw=0, art=0, kopf=True, h=1.0, glut=True, sh='m_robe', cl=True):
    """nothing but cloth: a robe that stands without anybody in it, hood, mask. The ghosts hide among these"""
    r = random.Random(art * 31 + 7); ph = [r.uniform(0, 6.28) for _ in range(5)]
    with b.an(x, y, z, yaw):
        def f(u, v):
            a = u * 2 * math.pi; t = v; R = (17 - 9.0 * t ** .8 + 3.2 * math.exp(-((t - .86) / .10) ** 2)) * (1 if t < .92 else (1 - (t - .92) * 7)); falte = (1 - t) ** .7 * 2.0; R += falte * (math.sin(a * 7 + ph[0] + t * 1.4) + .5 * math.sin(a * 11 + ph[1])); sx = 1.0 + .34 * math.exp(-((t - .86) / .16) ** 2)
            return R * sx * math.sin(a), R * .82 * math.cos(a), h * (t * 58)
        feld(b, sh, f, 28, 12, (64, 64))
        for q in (-1, 1): b.rohr(sh, [(q * 10.5, 0, 50 * h), (q * 13.8, -2, 40 * h), (q * 9, -10, 33 * h), (q * 3, -13, 32 * h)], [4.2, 4.4, 4.8, 5.6], 9, (48, 48)); b.dreh('m_schwarz', [(0, 0)], 3) if False else None
        def k(u, v):  # hood: open in front
            a = (u - .5) * math.radians(268); t = v; R = 9.8 * math.sin(math.pi * (.30 + .66 * t)) ** .7 + 1; return R * math.sin(a) * 1.0, R * math.cos(a) * 1.12 - 1.4 - 3 * t * (math.cos(a) < 0), h * 50 + 24 * t
        feld(b, sh, lambda u, v: k(1 - u, v), 18, 9, (48, 48)); feld(b, 'm_schwarz', lambda u, v: (lambda p: (p[0] * .93, p[1] * .93, p[2] - .3))(k(u, v)), 12, 7, (48, 48))
        if kopf:
            with b.an(0, -4.6, h * 50 + 12.4): gesicht(b, art, .74, glut)
        if cl: clip(b, -13, -11, 0, 13, 11, 70 * h)
def brustbild(b, x, y, z, yaw=0, art=0): huelle_robe(b, x, y, z, yaw, art, True, 1.0, False, 'm_nacht')

# ---------------- things
def amulett(b, x, y, z, yaw=0, art=0):
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (7, 0), (7, 1.6), (3, 3), (0, 3)], 6, (32, 32), False); b.rohr('m_nacht', [(0, 3, 2), (0, 3, 22), (0, 0, 24)], 1, 6, (16, 16)); k = 24
        b.rohr('m_gold', [(6.4 * S(a), -.6 - .4 * abs(C(a)), k - 7 + 7.4 * C(a)) for a in range(-150, 151, 20)], .45, 5, (8, 8))
        with b.an(0, -1.8, 8):
            if art % 3 == 0: keil(b, 'm_gold', [(-6, 3.5), (0, -6), (6, 3.5)], 0, 1.4, .6); keil(b, 'm_blut', [(-2.4, 1.2), (0, -2.6), (2.4, 1.2)], -1.2, 1, .4)
            elif art % 3 == 1: keil(b, 'm_gold', [(5.6 * C(a), 5.6 * S(a)) for a in range(0, 360, 36)], 0, 1.4, .7); [keil(b, 'm_gold', [(5 * C(a - 9), 5 * S(a - 9)), (9 * C(a), 9 * S(a)), (5 * C(a + 9), 5 * S(a + 9))], 0, 1.2) for a in range(0, 360, 45)]; kugel(b, 'm_blut', 0, -1, 0, 2.4, 9)
            else: keil(b, 'm_jade', [(-4.4, 0), (-2.4, -5), (2.4, -5), (4.4, 0), (2.4, 5), (-2.4, 5)], 0, 1.4, .6); keil(b, 'l_rot', [(-1.9, 0), (0, -.8), (1.9, 0), (0, .8)], -1.2, 1)
        clip(b, -7, -4, 0, 7, 5, 25)
def krone(b, x, y, z, yaw=0):
    with b.an(x, y, z, yaw):
        b.dreh('m_blutstoff', [(11, 0), (11.5, 3), (10, 5.5), (0, 6.5)], 14, (32, 32)); b.dreh('m_gold', [(7, 6), (7.8, 6), (8.2, 10), (7.4, 10), (7, 6.2)], 18, (24, 24))
        for i in range(9): a = i * 40 + 10; hh = 9 if i % 3 == 0 else 5.5; q = [(C(a - 9) * 7.9, S(a - 9) * 7.9), (C(a + 9) * 7.9, S(a + 9) * 7.9)]; e = (C(a) * 9.4, S(a) * 9.4, 10 + hh); b.tri('m_gold', ((*q[0], 9.6), (*q[1], 9.6), e), ((0, 0), (.3, 0), (.15, .5))); b.tri('m_gold', ((*q[1], 9.6), (*q[0], 9.6), (e[0] * .96, e[1] * .96, e[2])), ((0, 0), (.3, 0), (.15, .5))); (i % 3 == 0) and kugel(b, 'm_blut', C(a) * 8.6, S(a) * 8.6, 8.4, 1.2, 7)
        clip(b, -10, -10, 0, 10, 10, 15)
def urne(b, x, y, z, yaw=0, art=0, s=1.0):
    sh = ('m_nacht', 'm_jade', 'm_knochen', 'm_bronze')[art % 4]; r = [(0, 0), (6, 0), (6.5, 1.5), (5, 3), (8, 9), (10, 16), (9, 23), (5, 28), (4.4, 31), (6.2, 33), (6.2, 34), (0, 34)]
    with b.an(x, y, z, yaw):
        b.dreh(sh, [(a * s, c * s) for a, c in r], 16, (48, 48)); b.dreh('m_gold', [(10.1 * s, 15 * s), (10.5 * s, 16 * s), (10.1 * s, 17 * s)], 16, (24, 24))
        with b.an(0, -.6 * s, (34 + 9) * s): 
            b.dreh(sh, [(5.4 * s, -9 * s), (4 * s, -7 * s), (2.6 * s, -6 * s)], 12, (24, 24)); gesicht(b, art * 3 + 1, .52 * s, art % 2 == 0)
        for q in (-1, 1): b.rohr('m_gold', [(q * 5.2 * s, 0, 29 * s), (q * 10 * s, 0, 28 * s), (q * 12 * s, 0, 23 * s), (q * 9.6 * s, 0, 19 * s)], .9 * s, 6, (16, 16))
        clip(b, -9 * s, -9 * s, 0, 9 * s, 9 * s, 48 * s)
def kelch(b, x, y, z, s=1.0): 
    with b.an(x, y, z): b.dreh('m_gold', [(q * s, w * s) for q, w in ((0, 0), (5, 0), (4.6, 1), (1.4, 3), (1, 7), (2, 8.5), (1, 10), (3, 12), (6.4, 17), (6.8, 21), (6, 21), (5, 17), (0, 15.6))], 16, (24, 24)); b.dreh('m_blut', [(5.7 * s, 19 * s), (0, 19 * s)], 14); [kugel(b, 'm_blut', 1.9 * s * C(a), 1.9 * s * S(a), 8.5 * s, .7 * s, 6) for a in range(0, 360, 90)]; clip(b, -5 * s, -5 * s, 0, 5 * s, 5 * s, 21 * s)
def zepter(b, x, y, z, yaw=0, neig=0, L=70):
    with b.an(x, y, z, yaw, neig):
        b.rohr('m_nacht', [(0, 0, 0), (0, 0, L)], 1.4, 8, (24, 24)); [b.dreh('m_gold', [(1.5, k), (2.3, k + 1), (1.5, k + 2)], 8, (16, 16)) for k in (3, 24, 44, L - 5)]
        for i in range(4): a = 45 + 90 * i; b.rohr('m_gold', [(0, 0, L - 2), (5 * C(a), 5 * S(a), L + 4), (5.6 * C(a), 5.6 * S(a), L + 10), (1.6 * C(a), 1.6 * S(a), L + 16)], [1, .9, .8, .2], 6, (16, 16))
        b.dreh('m_blut', [(0, L + 1), (2.6, L + 5), (2.2, L + 10), (0, L + 14)], 6, (24, 24), False); clip(b, -4, -4, 0, 4, 4, L + 14)
def kerzen(b, x, y, z, n=7, r=13, seed=1, licht=70, style=None):
    q = random.Random(seed)
    with b.an(x, y, z):
        for i in range(n):
            a = q.uniform(0, 360); d = r * math.sqrt(q.random()); hh = q.uniform(4, 17); X, Y = d * C(a), d * S(a); b.dreh('m_knochen', [(2.6, 0), (1.9, 1), (1.8, hh), (1.2, hh + .3), (0, hh - .3)], 8, (16, 16))if False else None
            with b.an(X, Y, 0): b.dreh('m_knochen', [(3.2, 0), (2.0, .8), (1.8, hh), (1.1, hh + .4), (0, hh)], 8, (16, 16)); b.dreh('l_orange', [(0, hh + .4), (.55, hh + 1.4), (0, hh + 3.6)], 5, (8, 8)); b.quad('h_orange', (-7, 0, hh - 5), (7, 0, hh - 5), (7, 0, hh + 9), (-7, 0, hh + 9), (0, 0, 1, 1), fein=999)
        if licht: b.licht((0, 0, 30), licht, (1, .46, .18), style)
def sanduhr(b, x, y, z, s=1.0):
    with b.an(x, y, z):
        for zz in (0, 34): b.dreh('m_nacht', [(0, zz * s), (9 * s, zz * s), (9.6 * s, (zz + 1.5) * s), (9 * s, (zz + 3) * s), (0, (zz + 3) * s)], 8, (32, 32), False)
        for i in range(4): a = 45 + 90 * i; b.rohr('m_gold', [(8 * s * C(a), 8 * s * S(a), 3 * s), (8 * s * C(a), 8 * s * S(a), 34 * s)], .8 * s, 6, (16, 16))
        b.dreh('x_glas', [(6.6 * s, 3 * s), (6.6 * s, 11 * s), (.9 * s, 18.5 * s), (6.6 * s, 26 * s), (6.6 * s, 34 * s)], 14); b.dreh('m_blut', [(6 * s, 3.2 * s), (5 * s, 7 * s), (0, 10 * s)], 12); b.dreh('m_blut', [(.6 * s, 19 * s), (5.6 * s, 25.4 * s), (5.6 * s, 27 * s), (0, 27 * s)], 12); b.rohr('m_blut', [(0, 0, 10 * s), (0, 0, 19 * s)], .25 * s, 4, (8, 8)); clip(b, -8 * s, -8 * s, 0, 8 * s, 8 * s, 37 * s)
def spiegel(b, x, y, z=0, yaw=0, h=92, w=44):
    """a mirror that is black. Whoever looks into it sees the room, only the room"""
    with b.an(x, y, z, yaw):
        P = [(-w / 2, 8), (w / 2, 8), (w / 2, h * .72), (w * .28, h * .92), (0, h), (-w * .28, h * .92), (-w / 2, h * .72)]; m = (0, h * .5); I = [tuple(np.array(p) + (np.array(m) - p) * .13) for p in P]; keil(b, 'm_nacht', P, 0, 6); 
        for i in range(len(I)): p, q = I[i], I[(i + 1) % len(I)]; b.tri('x_spiegelglas', ((m[0], -.6, m[1]), (p[0], -.6, p[1]), (q[0], -.6, q[1])), ((.5, .5), (0, 0), (1, 0)))
        for i in range(len(P)): p, q = P[i], P[(i + 1) % len(P)]; b.rohr('m_gold', [(p[0], -1, p[1]), (q[0], -1, q[1])], 1.7, 6, (24, 24)); kugel(b, 'm_blut', p[0], -2, p[1], 2.2, 7)
        for q in (-1, 1): b.kasten('m_nacht', q * w * .4 - 4, -12, 0, q * w * .4 + 4, 14, 8, 1.5)
        with b.an(0, -3, h + 6): gesicht(b, 7, .5)
        clip(b, -w / 2, -3, 0, w / 2, 7, h)
def kaefig(b, x, y, z, h=46, r=13, inhalt='rot'):
    with b.an(x, y, z):
        for zz in (0, h): b.dreh('m_nacht', [(0, zz), (r + 2, zz), (r + 3, zz + 2), (r + 1, zz + 4), (0, zz + 4)], 10, (32, 32), False)
        for i in range(10): a = 36 * i; b.rohr('m_rost', [(r * C(a), r * S(a), 3), ((r + 2.4) * C(a + 9), (r + 2.4) * S(a + 9), h / 2), (r * C(a), r * S(a), h + 1)], .8, 5, (12, 12))
        b.rohr('m_rost', [(r * 1.18 * C(a), r * 1.18 * S(a), h / 2) for a in range(0, 361, 36)], .8, 5, (12, 12)); s = 'm_blut' if inhalt == 'rot' else 'm_kyberblau'; f = 'h_rot' if inhalt == 'rot' else 'h_blau'
        with b.an(0, 0, h / 2 - 7, 20, 9): b.dreh(s, [(0, 0), (4, 4), (3.4, 11), (0, 17)], 6, (32, 32), False)
        [b.quad(f, (-18 * C(a), -18 * S(a), h / 2 - 18), (18 * C(a), 18 * S(a), h / 2 - 18), (18 * C(a), 18 * S(a), h / 2 + 20), (-18 * C(a), -18 * S(a), h / 2 + 20), (0, 0, 1, 1), fein=999) for a in (0, 90)]; clip(b, -r, -r, 0, r, r, h + 4)
def glocke(b, x, y, z=0, yaw=0):
    with b.an(x, y, z, yaw):
        for q in (-1, 1): b.kasten('m_nacht', q * 27 - 4, -5, 0, q * 27 + 4, 5, 84, 1.5); b.kasten('m_nacht', q * 27 - 8, -14, 0, q * 27 + 8, 14, 7, 1.5)
        b.kasten('m_nacht', -34, -5, 80, 34, 5, 90, 2); b.dreh('m_bronze', [(17, 26), (18.5, 28), (15, 36), (12.6, 50), (11, 60), (6, 66), (2, 68), (2, 76)], 20, (64, 64)); b.dreh('m_schwarz', [(17, 26), (14, 34), (11, 56), (0, 60)][::-1], 16, (64, 64)); b.dreh('m_glyph_tot', [(15.4, 35.2), (14.4, 42)], 20, (96, 8)); b.rohr('m_rost', [(0, 0, 60), (0, 0, 24)], 1.2, 6, (12, 12)); kugel(b, 'm_rost', 0, 0, 22, 4, 8); clip(b, -31, -8, 0, 31, 8, 90)
def astrolab(b, x, y, z, s=1.0):
    """rings inside rings with a red star: it shows the way to planets nobody should find"""
    with b.an(x, y, z):
        b.dreh('m_nacht', [(0, 0), (9 * s, 0), (8 * s, 3 * s), (2 * s, 5 * s), (1.4 * s, 13 * s), (3 * s, 14 * s), (0, 14 * s)], 8, (32, 32), False); Z = 32 * s
        for k, (r, p, w) in enumerate(((19, 12, 0), (15.5, 50, 40), (12, 78, 100), (8, 30, 160))):
            with b.an(0, 0, Z, w, p): b.rohr(('m_gold', 'm_bronze')[k % 2], [(r * s * C(a), 0, r * s * S(a)) for a in range(0, 361, 20)], .9 * s, 6, (16, 16)); [kugel(b, ('m_jade', 'm_knochen', 'm_blut', 'm_bronze')[(k + j) % 4], r * s * C(70 * j + 40 * k), 0, r * s * S(70 * j + 40 * k), (1.4 + .5 * (j % 2)) * s, 7) for j in range(3)]
        kugel(b, 'm_blut', 0, 0, Z, 3.6 * s, 10); [b.quad('h_rot', (-14 * s * C(a), -14 * s * S(a), Z - 14 * s), (14 * s * C(a), 14 * s * S(a), Z - 14 * s), (14 * s * C(a), 14 * s * S(a), Z + 14 * s), (-14 * s * C(a), -14 * s * S(a), Z + 14 * s), (0, 0, 1, 1), fein=999) for a in (0, 90)]; clip(b, -12 * s, -12 * s, 0, 12 * s, 12 * s, 48 * s)
def phiolen(b, x, y, z, yaw=0, n=5):
    with b.an(x, y, z, yaw):
        w = n * 7 + 2; b.kasten('m_leder', -w / 2, -4, 0, w / 2, 4, 2, .5); b.kasten('m_leder', -w / 2, -4, 9, w / 2, 4, 10, .3); [b.kasten('m_gold', q * w / 2 - .7, -4.2, 0, q * w / 2 + .7, 4.2, 11, .2) for q in (-1, 1)]
        for i in range(n): X = (i - (n - 1) / 2) * 7; f = ('m_blut', 'm_jade', 'l_gelb', 'm_blut', 'm_kyberblau')[i % 5]; hh = 5 + (i * 3) % 5; b.rohr('x_glas', [(X, 0, 2), (X, 0, 14)], 1.9, 8, (16, 16)); b.rohr(f, [(X, 0, 2.2), (X, 0, 2 + hh)], 1.5, 8, (16, 16), True); b.dreh('m_leder', [(0, 0)], 3) if False else kugel(b, 'm_leder', X, 0, 14.4, 1.7, 7)
        clip(b, -w / 2, -4, 0, w / 2, 4, 15)
def wuerfel(b, x, y, z, yaw=0, s=8):
    """a box in a box in a box. The innermost has a lock on the inside"""
    with b.an(x, y, z, yaw):
        for i, (k, sh) in enumerate(((1, 'm_rost'), (.72, 'm_gold'), (.46, 'm_nacht'))):
            q = s * k
            with b.an(0, 0, s, i * 24):
                for u in (-1, 1):
                    for v in (-1, 1): b.kasten(sh, u * q - .8, v * q - .8, -q, u * q + .8, v * q + .8, q, .2); b.kasten(sh, -q, u * q - .8, v * q - .8, q, u * q + .8, v * q + .8, .2); b.kasten(sh, u * q - .8, -q, v * q - .8, u * q + .8, q, v * q + .8, .2)
        b.kasten('l_rot', -s * .16, -s * .16, s * .84, s * .16, s * .16, s * 1.16); clip(b, -s, -s, 0, s, s, 2 * s)
def waage(b, x, y, z, yaw=0):
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (9, 0), (8, 2), (2, 4), (1.2, 8), (1.2, 34), (0, 36)], 8, (32, 32), False); b.rohr('m_gold', [(-16, 0, 36), (0, 0, 33), (16, 0, 27)], 1, 6, (16, 16))
        for q, h, sh in ((-1, 36, 'm_kyberblau'), (1, 27, 'm_schwarz')): [b.rohr('m_rost', [(q * 16, 0, h), (q * 16 + 5 * C(a), 5 * S(a), h - 15)], .3, 4, (8, 8)) for a in (90, 210, 330)]; [b.an(0, 0, 0)]; b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((q * 16, 0, h - 16)); b.dreh('m_gold', [(0, 0), (4, .6), (6.4, 2.4), (6, 2.4), (3.8, 1.2), (0, .8)], 12, (16, 16)); kugel(b, sh, 0, 0, 3, 2.2, 8); b.M.pop()
        clip(b, -9, -7, 0, 9, 7, 36)
def rad(b, x, y, z=0, yaw=0, r=34):
    """wheel of blades, stands upright in a cradle"""
    with b.an(x, y, z, yaw):
        for q in (-1, 1): b.kasten('m_nacht', q * r * .5 - 6, -9, 0, q * r * .5 + 6, 9, 13, 2)
        with b.an(0, 0, r + 6):
            for R_, d in ((r, 2.6), (r * .62, 1.6)): b.rohr('m_rost', [(R_ * C(a), 0, R_ * S(a)) for a in range(0, 361, 15)], d, 7, (24, 24))
            for i in range(8): a = i * 45; b.rohr('m_rost', [(4 * C(a), 0, 4 * S(a)), (r * C(a), 0, r * S(a))], 1.4, 6, (16, 16)); keil(b, 'm_nacht', [(r * C(a - 7), r * S(a - 7)), ((r + 9) * C(a + 5), (r + 9) * S(a + 5)), (r * C(a + 7), r * S(a + 7))], -1, 1, .3)
            with b.an(0, -3, 0): gesicht(b, 5, .62)
        clip(b, -r, -4, 0, r, 4, 2 * r + 10)
def knochenkette(b, a, e, durch=16, n=14):
    a, e = np.array(a, float), np.array(e, float)
    for i in range(n + 1): t = i / n; p = a + (e - a) * t - np.array([0, 0, durch * 4 * t * (1 - t)]); kugel(b, 'm_knochen' if i % 3 else 'm_blut', *p, 1.5 if i % 3 else 1.9, 6)
    b.seil('m_leder', a, e, durch, .4, n, 4)
def totem(b, x, y, z=0, yaw=0, h=110, n=4):
    with b.an(x, y, z, yaw):
        b.kasten('m_alt', -17, -17, 0, 17, 17, 10, 2)
        for i in range(n): z0 = 10 + (h - 10) * i / n; k = (h - 10) / n; b.kasten('m_nacht', -12 + i, -10 + i, z0, 12 - i, 11 - i, z0 + k - 2, 2, gr=(64, 64)); b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((0, -7 + i, z0 + k * .5)); gesicht(b, (i * 3 + 2) % 8, k / 30, i == n - 1, False); b.M.pop()
        clip(b, -14, -14, 0, 14, 14, h)
def hund(b, x, y, z=0, yaw=0, s=1.0):
    """tuk'ata of black stone, sitting, watching the door"""
    with b.an(x, y, z, yaw):
        b.kasten('m_alt', -20 * s, -34 * s, 0, 20 * s, 26 * s, 12 * s, 2, gr=(96, 96)); A = 'm_nacht'; q = lambda *p: tuple(v * s for v in p)
        b.rohr(A, [q(0, 16, 20), q(0, 10, 30), q(0, -4, 46), q(0, -10, 60)], [11 * s, 12.5 * s, 11 * s, 7.4 * s], 12, (64, 64)); b.rohr(A, [q(0, -8, 60), q(0, -13, 68), q(0, -22, 67), q(0, -34, 63)], [7.6 * s, 8 * s, 5.6 * s, 3 * s], 11, (48, 48), True)
        for w in (-1, 1):
            b.rohr(A, [q(w * 7, -8, 46), q(w * 9, -13, 30), q(w * 9, -15, 14), q(w * 9, -22, 13)], [5 * s, 3.8 * s, 3 * s, 3.4 * s], 9, (32, 32)); b.rohr(A, [q(w * 8, 14, 26), q(w * 15, 4, 24), q(w * 14, 12, 14), q(w * 14, -2, 14)], [8 * s, 6 * s, 4 * s, 3.4 * s], 9, (32, 32))
            b.rohr('m_knochen', [q(w * 5, -8, 74), q(w * 9, -4, 84), q(w * 7, 4, 94)], [2.2 * s, 1.6 * s, .2 * s], 7, (16, 16)); kugel(b, 'l_rot', *q(w * 4.4, -18.6, 70.4), 1.1 * s, 6); [b.rohr('m_knochen', [q(w * (2.6 + .3 * k), -33 + 3.4 * k, 61), q(w * (2.8 + .3 * k), -33.4 + 3.4 * k, 56.5)], [.8 * s, .1 * s], 5, (8, 8)) for k in range(4)]
        for k in range(6): keil(b, A, [((-1.6) * s, 0), (1.6 * s, 0), (0, (6 + k % 2 * 2) * s)], -.6, .6) if False else b.rohr(A, [q(0, 14 - 4.6 * k, 36 + 7 * k), q(0, 20 - 4.6 * k, 42 + 7.4 * k)], [2 * s, .2 * s], 5, (12, 12))
        b.rohr(A, [q(0, 22, 18), q(8, 26, 15), q(17, 18, 14), q(18, 4, 14)], [4 * s, 3 * s, 2 * s, .6 * s], 7, (24, 24)); clip(b, -18 * s, -26 * s, 0, 18 * s, 24 * s, 64 * s)
def koloss(b, x, y, z=0, yaw=0, h=260, art=0, glut=True):
    """hooded giant of stone, both hands on a sword"""
    k = h / 74
    with b.an(x, y, z, yaw):
        b.kasten('m_nacht', -23 * k, -19 * k, 0, 23 * k, 19 * k, 6 * k, 1.2 * k, gr=(160, 160)); b.kasten('m_glyph' if glut else 'm_glyph_tot', -21 * k, -19.3 * k, 1.6 * k, 21 * k, -18.8 * k, 4.6 * k, 0, uv=(0, 0, 1, 1))
        b.M.append(b.M[-1] @ np.diag([k, k, k, 1.0])); b.M.append(b.M[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 6], [0, 0, 0, 1.0]])); huelle_robe(b, 0, 0, 0, 0, art, True, 1.0, glut, 'm_nacht', False)
        with b.an(0, -15, 33, 0, 0, 180): keil(b, 'm_nacht', [(-2, 0), (2, 0), (2.6, 24), (0, 33), (-2.6, 24)], -.8, .8, .5); keil(b, 'm_gold', [(-7, -1.4), (7, -1.4), (8, 1), (-8, 1)], -1.2, 1.2, .3); b.rohr('m_nacht', [(0, 0, -1), (0, 0, -8)], 1.1, 7, (16, 16))
        b.M.pop(); b.M.pop(); clip(b, -16 * k, -16 * k, 0, 16 * k, 14 * k, h * .96)
def sarkophag(b, x, y, z=0, yaw=0, art=0, offen=False):
    with b.an(x, y, z, yaw):
        for k, (a, c, z0, z1) in enumerate(((66, 32, 0, 8), (60, 27, 8, 34), (64, 30, 34, 40))): b.kasten('m_nacht', -a, -c, z0, a, c, z1, 2, gr=(96, 96))
        for q in (-1, 1): 
            with b.an(0, 0, 0, 0 if q < 0 else 180): b.quad('m_glyph', (-56, -27.4, 14), (56, -27.4, 14), (56, -27.4, 28), (-56, -27.4, 28), (0, 0, 1, 1), fein=60)
        with b.an(*((10, 9, 41.5, 11) if offen else (0, 0, 40, 0))):
            b.kasten('m_nacht', -61, -27, 0, 61, 27, 7, 2.4, gr=(96, 96)); P = [((-52, 9), (-30, 15), (30, 11), (44, 6)), ]
            feld(b, 'm_nacht', lambda u, v: (lambda t: (-50 + 78 * u, (v * 2 - 1) * (14 - 5 * u + 2 * math.sin(u * 9)), 7 + 8 * math.sqrt(max(0, 1 - (v * 2 - 1) ** 2)) * (.8 + .2 * math.sin(u * 14))))(0), 14, 8, (48, 48)); [b.rohr('m_nacht', [(18, q * 13, 12), (0, q * 12, 15), (-6, q * 3, 17)], 3.2, 7, (24, 24)) for q in (-1, 1)]
            with b.an(42, 0, 8, 90, 0, 90): gesicht(b, art, .95, True, False)
            with b.an(-30, 0, 17, 90, 0, 90): keil(b, 'm_gold', [(-1.3, -40), (1.3, -40), (1.6, 8), (-1.6, 8)][::1], -.6, .6)if False else None
        clip(b, -64, -30, 0, 64, 30, 52)
def thron(b, x, y, z=0, yaw=0):
    with b.an(x, y, z, yaw):
        b.kasten('m_nacht', -34, -32, 0, 34, 30, 10, 2, gr=(96, 96)); b.kasten('m_nacht', -26, -20, 10, 26, 24, 28, 2, gr=(96, 96)); b.kasten('m_blutstoff', -17, -20, 28, 17, 14, 31, 1.2)
        keil(b, 'm_nacht', [(-26, 28), (26, 28), (24, 84), (15, 112), (0, 140), (-15, 112), (-24, 84)], 14, 26, 2, (96, 96)); keil(b, 'm_blutstoff', [(-14, 34), (14, 34), (12, 80), (0, 100), (-12, 80)], 13.5, 16); 
        with b.an(0, 9, 112): gesicht(b, 7, .9)
        for q in (-1, 1): b.kasten('m_nacht', q * 22 - 5, -22, 28, q * 22 + 5, 18, 48, 2, gr=(64, 64)); kugel(b, 'm_gold', q * 22, -22, 47, 5, 9); b.rohr('m_nacht', [(q * 24, 20, 84), (q * 36, 20, 104), (q * 38, 18, 130)], [5, 3.6, .3], 7, (32, 32)); b.quad('m_glyph', (q * 22 - 4, -22.3, 30), (q * 22 + 4, -22.3, 30), (q * 22 + 4, -22.3, 42), (q * 22 - 4, -22.3, 42), (.1, 0, .22, 1), fein=99)
        clip(b, -27, -22, 0, 27, 26, 32); clip(b, -26, 12, 0, 26, 28, 110)
def standarte(b, x, y, z=0, yaw=0, h=150, seed=1):
    r = random.Random(seed)
    with b.an(x, y, z, yaw):
        b.dreh('m_nacht', [(0, 0), (12, 0), (11, 4), (4, 8), (0, 8)], 7, (32, 32), False); b.rohr('m_dunkel', [(0, 0, 4), (0, 0, h)], 1.7, 7, (24, 24)); b.rohr('m_dunkel', [(-24, 0, h - 14), (24, 0, h - 14)], 1.4, 7, (24, 24), True); keil(b, 'm_gold', [(-6, h - 2), (6, h - 2), (3, h + 5), (0, h + 17), (-3, h + 5)], -1, 1, .4); kugel(b, 'm_blut', 0, -1, h + 3, 2.2, 8)
        n = 8; U = [r.uniform(48, 96) for _ in range(n)]
        for i in range(n):
            x0, x1 = -22 + 44 * i / n, -22 + 44 * (i + 1) / n; w = lambda t: -2.4 - 1.8 * math.sin(t * .28)
            for q in (0, 1): p = ((x0, w(x0) - q * .2 * -1, h - 15 - U[i]), (x1, w(x1), h - 15 - U[i] + r.uniform(-8, 8)), (x1, w(x1), h - 15), (x0, w(x0), h - 15)); b.quad('m_blutstoff', *(p if q == 0 else (p[1], p[0], p[3], p[2])), (i / n, 0, (i + 1) / n, 1.4), fein=60)
        b.quad('x_dreieck_rot', (-13, -5.2, h - 56), (13, -5.2, h - 56), (13, -5.2, h - 26), (-13, -5.2, h - 26), (0, 0, 1, 1), fein=999); clip(b, -5, -5, 0, 5, 5, h)
def kristalle(b, x, y, z, n=7, s=1.0, seed=1, sh='m_blut', licht=None):
    r = random.Random(seed)
    with b.an(x, y, z):
        for i in range(n): a = r.uniform(0, 360); d = r.uniform(0, 9) * s; hh = r.uniform(12, 34) * s * (1.25 - d / (12 * s)); w = r.uniform(2.4, 5) * s; b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((d * C(a), d * S(a), -3 * s)); b.M[-1] = b.M[-1] @ _kipp(a, d / s * 3.4 + r.uniform(0, 8)); b.dreh(sh, [(w * .7, 0), (w, hh * .3), (w * .84, hh * .78), (0, hh)], 6, (32, 32), False); b.M.pop()
        clip(b, -9 * s, -9 * s, 0, 9 * s, 9 * s, 22 * s)
        if licht: b.licht((0, 0, 26 * s), *licht)
def _kipp(a, g):
    k = np.array([-S(a), C(a), 0]); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); R_ = np.eye(3) + S(g) * K + (1 - C(g)) * K @ K; m = np.eye(4); m[:3, :3] = R_; return m

# ---------------- where they stand
def podest(b, x, y, z=0, yaw=0, w=17, h=40, wach=True, rund=False):
    """plinth of the shrine: leaning sides, a glowing band"""
    with b.an(x, y, z, yaw):
        if rund: b.dreh('m_nacht', [(0, 0), (w + 5, 0), (w + 5, 5), (w, 8), (w - 4, h - 8), (w, h - 4), (w, h), (0, h)], 12, (64, 64), False); b.dreh('l_rot' if wach else 'm_gold', [(w + .3, h - 3), (w + .3, h - 1.6)], 12)
        else: pyr(b, 'm_nacht', w + 6, w + 6, 0, 5); pyr(b, 'm_nacht', w + 3, w - 4, 5, h - 7, (64, 64)); pyr(b, 'm_nacht', w, w, h - 7, h, (64, 64)); [b.quad('m_glyph' if wach else 'm_glyph_tot', (-w + 1, -w - .3, h - 6.4), (w - 1, -w - .3, h - 6.4), (w - 1, -w - .3, h - .8), (-w + 1, -w - .3, h - .8), (.5, 0, .5 + w / 64, 1), fein=99) if j == 0 else b.M.append(b.M[-1]) or b.M.pop() for j in range(1)]
        for j in range(1, 4):
            if not rund:
                with b.an(0, 0, 0, 90 * j): b.quad('m_glyph' if wach else 'm_glyph_tot', (-w + 1, -w - .3, h - 6.4), (w - 1, -w - .3, h - 6.4), (w - 1, -w - .3, h - .8), (-w + 1, -w - .3, h - .8), (.5, 0, .5 + w / 64, 1), fein=99)
        clip(b, -w, -w, 0, w, w, h)
def vitrine(b, x, y, z=0, yaw=0, w=20, h=44, g=40, farbe='blau', inhalt=None, licht=90, style=None):
    """case of the archive: bronze foot, field of blue light over it"""
    with b.an(x, y, z, yaw):
        b.kasten('m_marmor', -w - 4, -w - 4, 0, w + 4, w + 4, 6, 1.5, gr=(96, 96)); b.kasten('m_marmor', -w, -w, 6, w, w, h - 5, 2, gr=(96, 96)); b.kasten('m_bronze', -w - 2, -w - 2, h - 5, w + 2, w + 2, h, 1.2); b.kasten('l_' + farbe, -w - 1, -w - 2.3, h - 3.4, w + 1, -w - 1.9, h - 1.8)
        for i in range(4):
            with b.an(0, 0, 0, 90 * i): b.quad('x_feld_' + farbe, (-w + 1, -w + 1, h), (w - 1, -w + 1, h), (w - 1, -w + 1, h + g), (-w + 1, -w + 1, h + g), (0, 0, 1, 2), fein=9999); b.rohr('m_bronze', [(-w + 1, -w + 1, h), (-w + 1, -w + 1, h + g)], .9, 5, (12, 12))
        b.kasten('m_bronze', -w - 1, -w - 1, h + g, w + 1, w + 1, h + g + 3, 1); clip(b, -w, -w, 0, w, w, h + g + 3)
        if licht: b.licht((0, -w - 12, h + g * .6), licht, (.45, .68, 1) if farbe == 'blau' else (1, .3, .2), style)
        if inhalt:
            with b.an(0, 0, h): inhalt()
