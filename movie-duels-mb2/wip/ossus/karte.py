# "Die Kammer unter Ossus": the map. python3 karte.py BASE  -> maps/ow_ossus.map + models. NUR=r01,r02 builds only these rooms.
# x east, y north, z up. Library floor z 0, the chamber under it z -960. The sky lies over the court and the broken dome.
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
from moebel import *
import shader

BASE = sys.argv[1]; NAME = 'ow_ossus'
for f in glob.glob(f'{BASE}/textures/ow_os/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
bau.PX.update({n: (256, 256) for n in ('himmel', 'x_feld_rot', 'x_feld_blau', 'x_feld_gold')})
bau.GR.update({'w_lese': (384, 384), 'w_fries': (256, 64), 'w_regal': (288, 288), 'w_ruine': (448, 448), 'w_schmiede': (320, 320), 'w_grab': (320, 320), 'fels': (512, 512), 'fels_wurzel': (384, 384),
               'm_rinde': (256, 128), 'f_fliesen': (320, 320), 'f_asche': (512, 512), 'f_platten': (320, 320), 'f_sonne': (1024, 1024), 'c_kassette': (128, 128), 'm_sand': (192, 192), 'm_russ': (192, 192), 'm_tuch': (128, 128), 'm_glut': (96, 96), 'himmel': (256, 256)})
b = Bau(); R = random.Random(11)
# light styles, switched by the game code (g_openworld_ossus.inc): 32..35 the four parts of the hall, 36..39 the four stands of the chamber, 40 the way up
S_HALLE, S_STAND, S_AUSGANG = (32, 33, 34, 35), (36, 37, 38, 39), 40
FARBEN = {'blau': (.30, .48, 1), 'gruen': (.32, 1, .36), 'gelb': (1, .84, .36), 'lila': (.72, .36, 1), 'weiss': (.85, .9, 1), 'orange': (1, .55, .18)}
KALT, WARM, GLUT, SONNE, TAG = (.62, .74, 1), (1, .72, .42), (1, .42, .14), (1, .64, .38), (.80, .62, .52)
U, H_KAMMER = -960, -320        # floor and ceiling of the chamber

def huelle(x0, y0, x1, y1, z0, z1, boden, decke, w, e=None, n=None, s=None, loch=None, d=24, dl=None, bl=None):
    """room: floor, ceiling, four walls; loch = {'w': [(a0, z0, a1, z1)], ...}"""
    L = loch or {}; e, n, s = e or w, n or w, s or w; k = dict(o='m_sand', u='m_sand'); aus = 'x_caulk'
    b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z0 - d, z0, aus, bl or (), o=boden, detail=False, anker=(0, 0, z0)); b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z1, z1 + d, aus, dl or (), u=decke, detail=False, anker=(0, 0, z1))
    b.wand('x', x0 - d, x0, y0 - d, y1 + d, z0, z1, aus, L.get('w', ()), e=w, n='m_sand', s='m_sand', **k); b.wand('x', x1, x1 + d, y0 - d, y1 + d, z0, z1, aus, L.get('e', ()), w=e, n='m_sand', s='m_sand', **k)
    b.wand('y', y0 - d, y0, x0 - d, x1 + d, z0, z1, aus, L.get('s', ()), n=s, w='m_sand', e='m_sand', **k); b.wand('y', y1, y1 + d, x0 - d, x1 + d, z0, z1, aus, L.get('n', ()), s=n, w='m_sand', e='m_sand', **k)

def ring(r, n=16, o=0): return [(r / math.cos(math.pi / n) * math.cos(math.pi / n * (2 * i + 1) + o), r / math.cos(math.pi / n) * math.sin(math.pi / n * (2 * i + 1) + o)) for i in range(n)]
def ringboden(ri, ra, z0, z1, o, u='x_caulk', t='x_caulk', innen=None, detail=False, n=16):
    """flat ring out of n pieces"""
    I, A = ring(ri, n), ring(ra, n)
    for i in range(n): j = (i + 1) % n; b.prisma([I[i], A[i], A[j], I[j]], z0, z1, [t, t, t, innen or t], o=o, u=u, detail=detail)
def seite16(i): return b.an(0, 0, 0, 22.5 * i - 90)     # local: wall along x, outside +y; i = 0 east, 4 north, 8 west, 12 south
def rahmen(ri, ax0, ay0, ax1, ay1, z0, z1, o, u='x_caulk', n=16):
    """everything between a round hole and a rectangle"""
    I = ring(ri, n); S = lambda p: min(((ax1 if p[0] > 0 else ax0) / p[0]) if abs(p[0]) > 1e-6 else 1e9, ((ay1 if p[1] > 0 else ay0) / p[1]) if abs(p[1]) > 1e-6 else 1e9)
    for i in range(n):
        p, q = I[i], I[(i + 1) % n]; P, Q = (np.array(v) * S(v) for v in (p, q)); poly = [p, tuple(P), tuple(Q), q]
        if min(abs(P[0] - Q[0]), abs(P[1] - Q[1])) > 1: poly.insert(2, (ax1 if P[0] + Q[0] > 0 else ax0, ay1 if P[1] + Q[1] > 0 else ay0))
        b.prisma(poly, z0, z1, 'x_caulk', o=o, u=u, detail=False)

# ---- things only this place has
def klinge(b, x, y, z, farbe='blau', h=44, art=0, yaw=0, r=5, neig=0):
    """hilt with a burning blade, upright"""
    with b.an(x, y, z, yaw, neig):
        hilt(b, 0, 0, 0, 0, art, True) if art is not None else None
        for i in range(3):
            c, s = math.cos(math.pi * i / 3), math.sin(math.pi * i / 3); b.quad('k_' + farbe, (-r * c, -r * s, 9), (r * c, r * s, 9), (r * c, r * s, 9 + h), (-r * c, -r * s, 9 + h), (0, 0, 1, 1), fein=999)
def wurzel(b, pfad, r0, r1, seg=8, sh='m_rinde', klp=False):
    n = len(pfad); b.rohr(sh, pfad, [r0 + (r1 - r0) * (i / (n - 1)) ** .8 for i in range(n)], seg, (256, 128))
def ranke(b, x, y, z0, z1, r=5, zug=60, seed=0, seg=6):
    """a root that hangs or climbs, never straight"""
    q = random.Random(seed or int(x * 7 + y * 13 + z0)); n = max(5, int(abs(z1 - z0) / 48)); px, py = x, y; P = []
    for i in range(n + 1): P.append((px, py, z0 + (z1 - z0) * i / n)); px += q.uniform(-1, 1) * zug / 4; py += q.uniform(-1, 1) * zug / 4
    wurzel(b, P, r, r * .3, seg)
def saeule(b, x, y, z, h, r=26, bruch=None, sh='m_sand', cl=True):
    """column, whole or broken at height bruch"""
    hh = bruch or h
    with b.an(x, y, z, (x * 3 + y) % 45):
        b.kasten('m_sand', -r * 1.4, -r * 1.4, 0, r * 1.4, r * 1.4, 14, 4, gr=(192, 192)); p = [(r * 1.2, 14), (r * 1.25, 22), (r, 32), (r * .92, hh - (44 if not bruch else 0))]
        if not bruch: p += [(r * 1.3, h - 18), (r * 1.3, h)]
        b.dreh('w_lese' if False else sh, p, 14, (128, 192))
        if bruch: b.dreh('m_russ', [(r * .92, bruch), (r * .5, bruch + 16), (r * .2, bruch + 5), (0, bruch + 9)], 9, (96, 96), False)
        if cl: b.box(-r, -r, 0, r, r, hh, 'x_clip')
def truemmer(b, x, y, z=0, n=7, r=60, gr=26, seed=1, sh='m_sand'):
    q = random.Random(seed)
    for i in range(n):
        a, d, s = q.random() * 6.28, r * math.sqrt(q.random()), gr * q.uniform(.35, 1)
        with b.an(x + math.cos(a) * d, y + math.sin(a) * d, z + s * .2, q.random() * 360, q.uniform(-24, 24), q.uniform(-24, 24)): b.kasten(q.choice((sh, sh, 'm_russ')), -s, -s * .7, -s * .5, s, s * .7, s * .6, s * .12, gr=(128, 128)); (s > 15) and b.box(-s * .85, -s * .6, -s * .5, s * .85, s * .6, s * .55, 'x_clip')
def asche(b, x, y, z, rx, ry, h, yaw=0, sh='f_asche'):
    """a drift of ash: flat hill, one can walk over it"""
    n, m = 14, 5
    with b.an(x, y, z, yaw):
        P = lambda i, j: (rx * j / m * math.cos(6.283 * i / n), ry * j / m * math.sin(6.283 * i / n), h * (math.cos(math.pi * j / m) + 1) / 2 - .6)
        N = lambda i, j: norm((math.cos(6.283 * i / n) * h / rx * math.sin(math.pi * j / m), math.sin(6.283 * i / n) * h / ry * math.sin(math.pi * j / m), 1))
        for i in range(n):
            for j in range(m):
                q = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; p = [P(*k) for k in q]; k = [N(*e) for e in q]; t = [(e[0] / 256, e[1] / 256) for e in p]
                b.tri(sh, (p[0], p[1], p[2]), (t[0], t[1], t[2]), (k[0], k[1], k[2]), 1e9); j and b.tri(sh, (p[0], p[2], p[3]), (t[0], t[2], t[3]), (k[0], k[2], k[3]), 1e9)
def feuerschale(b, x, y, z, hell=150, r=15, style=None):
    with b.an(x, y, z): b.dreh('m_bronze', [(r * .7, 0), (r * .3, 6), (r * .25, 24), (r, 32), (r * 1.1, 38), (r * .95, 38), (r * .6, 33), (0, 32)], 12, (64, 64)); b.dreh('m_glut', [(r * .92, 36), (r * .5, 39), (0, 40)], 10, (48, 48)); clip(b, -r * .8, -r * .8, 0, r * .8, r * .8, 38); b.quad('h_orange', (-34, 0, 20), (34, 0, 20), (34, 0, 88), (-34, 0, 88), (0, 0, 1, 1), fein=999); b.quad('h_orange', (0, -34, 20), (0, 34, 20), (0, 34, 88), (0, -34, 88), (0, 0, 1, 1), fein=999); b.licht((0, 0, 62), hell, GLUT, style)
def laterne(b, x, y, z, hell=120, sh='l_weiss', farbe=WARM, hoch=74):
    """work lamp of the plunderers on three legs"""
    with b.an(x, y, z, (x * 5) % 360):
        for i in range(3): a = 2.094 * i; b.rohr('m_dunkel', [(0, 0, hoch), (17 * math.cos(a), 17 * math.sin(a), 0)], 1.2, 5)
        b.kasten('m_dunkel', -7, -5, hoch - 2, 7, 5, hoch + 10, 1.5); b.quad(sh, (-5.6, -5.3, hoch), (5.6, -5.3, hoch), (5.6, -5.3, hoch + 8), (-5.6, -5.3, hoch + 8), fein=99); b.quad('h_weiss' if sh == 'l_weiss' else 'h_bern', (-26, -6, hoch - 22), (26, -6, hoch - 22), (26, -6, hoch + 30), (-26, -6, hoch + 30), (0, 0, 1, 1), fein=999); b.licht((0, -20, hoch + 6), hell, farbe); clip(b, -10, -10, 0, 10, 10, hoch)
def statue(b, x, y, z, yaw=0, h=1.0, kopf=True, arm=False):
    """a master of stone, hands on an upright hilt; the fire took faces first"""
    with b.an(x, y, z, yaw):
        b.kasten('m_sand', -30, -30, 0, 30, 30, 26, 4); q = lambda p: [(r_, 26 + z_ * h) for r_, z_ in p]
        b.dreh('m_sand', q([(25, 0), (27, 6), (20, 40), (16, 72), (20, 94), (23, 104), (17, 116), (7, 122)]), 14, (128, 128)); b.dreh('m_russ' if not kopf else 'm_sand', q([(7, 120), (11, 126), (12, 140), (8, 150), (0, 153)] if kopf else [(7, 120), (5, 125), (2, 122), (0, 124)]), 12, (64, 64))
        for s in (-1, 1): b.rohr('m_sand', [(s * 20, 0, 26 + 104 * h), (s * 24, -12, 26 + 84 * h), (s * 5, -23, 26 + 74 * h)], [7, 6, 4], 8, (64, 64))
        b.dreh('m_bronze', [(0, 0)], 3) if False else None
        with b.an(0, -24, 26 + 62 * h): hilt(b, 0, 0, 0, 0, 1, True)
        clip(b, -26, -26, 0, 26, 26, 26 + 150 * h)
def quell(p, ziel, staerke, farbe, radius, **k): b.licht(p, staerke, farbe, ziel=ziel, radius=radius, **k)

def schaltklinge(b, name, orte, style, h=44):
    """blades that the game code switches off and on: brush entity with a model. orte: (x, y, z, farbe, art)"""
    alt = b.gruppe
    x, y, z = orte[0][:3]
    with b.ent(classname='func_usable', targetname=name, spawnflags=0): b.box(x - 1, y - 1, z + 20, x + 1, y + 1, z + 22, 'x_nichts')
    b.gruppe = name + '@' + name
    for (x, y, z, farbe, art) in orte: klinge(b, x, y, z, farbe, h, None, 20, 5)
    b.gruppe = alt
    for (x, y, z, farbe, art) in orte: hilt(b, x, y, z, 20, art, True); b.licht((x, y, z + 34), 0, FARBEN[farbe], style) if False else None

# ---- the rooms: one file each. Openings into missing rooms are closed with STOPFEN
HIER = os.path.dirname(os.path.abspath(__file__))
WELT = {'music': 'kor1', 'soundset': 'doom_interior', 'message': 'Die Kammer unter Ossus', '_minlight': 14, '_minvertexlight': 22, '_mingridlight': 26, '_color': '1 .86 .74', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 12000}
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]; STOPFEN = []; START = None
def oeffnung(a, c, *box): STOPFEN.append(((a, c), box))
da = set()
for f in sorted(glob.glob(f'{HIER}/raeume/r*.py')):
    n = os.path.basename(f)[:3]
    if NUR and n not in NUR: continue
    da.add(n); exec(compile(open(f).read(), f, 'exec'))
for (a, c), box in STOPFEN:
    if (a in da) != (c in da): b.box(*box, 'x_caulk', detail=False)
if START: b.punkt('info_player_start', START, angle=90)
INNEN = (0, -2300, 60) if 'r01' in da else START
print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, INNEN))
n = 0
with open(f'{BASE}/modelle.txt', 'w') as f:   # numbers of the brush models, for checks
    for k, br in b.ents:
        if br: n += 1; f.write(f"{n} {k.get('targetname', '-')} {k['classname']}\n")
