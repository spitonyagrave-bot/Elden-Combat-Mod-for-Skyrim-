# "Unter dem Tempel": the map. python3 karte.py BASE  -> maps/ow_schrein.map + models. NUR=r01,r02 builds only these rooms.
# x east, y north, z up. The secret archive on z 0, the hall of the shells on z -910, the shrine on z -1500 with the great holocron hanging from its ceiling.
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
from moebel import *
import relikte as rl
import shader

BASE = sys.argv[1]; NAME = 'ow_schrein'
for f in glob.glob(f'{BASE}/textures/ow_sr/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
for n9 in ('w_sith', 'w_stufe'): bau.PX[n9 + '_tot'] = bau.PX[n9 + '_wach'] = bau.PX[n9]
bau.GR.update({'w_sith_tot': (416, 416), 'w_stufe_tot': (512, 256), 'w_sith_wach': (416, 416), 'w_stufe_wach': (512, 256), 'w_tempel': (360, 360), 'w_regalblau': (300, 300), 'f_tempel': (320, 320), 'c_tempel': (256, 256), 'w_alt': (320, 320), 'fels_licht': (512, 512), 'fels_rot': (512, 512), 'fels': (512, 512),
               'w_sith': (416, 416), 'w_grab': (320, 320), 'w_stufe': (512, 256), 'f_sith': (384, 384), 'f_kreis': (900, 900), 'm_glyph': (256, 32), 'm_glyph_tot': (256, 32), 'm_nacht': (192, 192), 'm_marmor': (192, 192), 'm_alt': (192, 192), 'm_erde': (192, 192)})
b = Bau(); R = random.Random(23); START = None
HELL = {'r02': 2.3, 'r03': 2.3, 'r04': 1.7, 'r05': 1.35, 'r06': 1.6, 'r07': 1.7, 'r08': 3.0}; RAUM = ''
b.licht = lambda p, staerke, *a, _alt=b.licht, **q: _alt(p, staerke * HELL.get(RAUM, 1), *a, **q)     # one number per room
# light styles, switched by the game code (g_openworld_schrein.inc): 32 the great holocron awake, 33 the quiet light of the shrine (goes out when it breathes), 34 lamps of the dig,
# 35 the crystal in the rock, 36..39 the four niches, 40 the way out, 41 the false window, 42 the archive
S_KERN, S_RUHE, S_GRAB, S_KRIST, S_NISCHE, S_AUS, S_FENSTER, S_ARCH = 32, 33, 34, 35, (36, 37, 38, 39), 40, 41, 42
KALT, WARM, GLUT, ROT, BLAU, MOND, STAUB = (.62, .76, 1), (1, .78, .52), (1, .42, .14), (1, .15, .07), (.34, .56, 1), (.62, .74, 1), (1, .86, .66)
U1, U2, ZB, ZD = -910, -1500, -1180, -200      # hall of the shells, floor of the shrine, balcony, ceiling of the shrine
RK, MY = 960, 2500                             # shrine: distance of the walls, centre y

def huelle(x0, y0, x1, y1, z0, z1, boden, decke, w, e=None, n=None, s=None, loch=None, d=24, dl=None, bl=None):
    """room: floor, ceiling, four walls; loch = {'w': [(a0, z0, a1, z1)], ...}"""
    L = loch or {}; e, n, s = e or w, n or w, s or w; k = dict(o='m_alt', u='m_alt'); aus = 'x_caulk'
    b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z0 - d, z0, aus, bl or (), o=boden, detail=False, anker=(0, 0, z0)); b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z1, z1 + d, aus, dl or (), u=decke, detail=False, anker=(0, 0, z1))
    b.wand('x', x0 - d, x0, y0 - d, y1 + d, z0, z1, aus, L.get('w', ()), e=w, n='m_alt', s='m_alt', **k); b.wand('x', x1, x1 + d, y0 - d, y1 + d, z0, z1, aus, L.get('e', ()), w=e, n='m_alt', s='m_alt', **k)
    b.wand('y', y0 - d, y0, x0 - d, x1 + d, z0, z1, aus, L.get('s', ()), n=s, w='m_alt', e='m_alt', **k); b.wand('y', y1, y1 + d, x0 - d, x1 + d, z0, z1, aus, L.get('n', ()), s=n, w='m_alt', e='m_alt', **k)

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

# ---- things
def saeule(b, x, y, z, h, r=26, bruch=None, sh='m_alt', cl=True):
    """column, whole or broken at height bruch"""
    hh = bruch or h
    with b.an(x, y, z, (x * 3 + y) % 45):
        b.kasten('m_alt', -r * 1.4, -r * 1.4, 0, r * 1.4, r * 1.4, 14, 4, gr=(192, 192)); p = [(r * 1.2, 14), (r * 1.25, 22), (r, 32), (r * .92, hh - (44 if not bruch else 0))]
        if not bruch: p += [(r * 1.3, h - 18), (r * 1.3, h)]
        b.dreh(sh, p, 14, (128, 192))
        if bruch: b.dreh('m_erde', [(r * .92, bruch), (r * .5, bruch + 16), (r * .2, bruch + 5), (0, bruch + 9)], 9, (96, 96), False)
        if cl: b.box(-r, -r, 0, r, r, hh, 'x_clip')
def truemmer(b, x, y, z=0, n=7, r=60, gr=26, seed=1, sh='m_alt'):
    q = random.Random(seed)
    for i in range(n):
        a, d, s = q.random() * 6.28, r * math.sqrt(q.random()), gr * q.uniform(.35, 1)
        with b.an(x + math.cos(a) * d, y + math.sin(a) * d, z + s * .2, q.random() * 360, q.uniform(-24, 24), q.uniform(-24, 24)): b.kasten(q.choice((sh, sh, 'm_erde')), -s, -s * .7, -s * .5, s, s * .7, s * .6, s * .12, gr=(128, 128)); (s > 15) and b.box(-s * .85, -s * .6, -s * .5, s * .85, s * .6, s * .55, 'x_clip')
def feuerschale(b, x, y, z, hell=150, r=15, style=None):
    with b.an(x, y, z): b.dreh('m_bronze', [(r * .7, 0), (r * .3, 6), (r * .25, 24), (r, 32), (r * 1.1, 38), (r * .95, 38), (r * .6, 33), (0, 32)], 12, (64, 64)); b.dreh('l_orange', [(r * .92, 36), (r * .5, 39), (0, 40)], 10, (48, 48)); clip(b, -r * .8, -r * .8, 0, r * .8, r * .8, 38); b.quad('h_orange', (-34, 0, 20), (34, 0, 20), (34, 0, 88), (-34, 0, 88), (0, 0, 1, 1), fein=999); b.quad('h_orange', (0, -34, 20), (0, 34, 20), (0, 34, 88), (0, -34, 88), (0, 0, 1, 1), fein=999); b.licht((0, 0, 62), hell, GLUT, style)
def laterne(b, x, y, z, hell=120, sh='l_weiss', farbe=WARM, hoch=74):
    """work lamp of the plunderers on three legs"""
    with b.an(x, y, z, (x * 5) % 360):
        for i in range(3): a = 2.094 * i; b.rohr('m_dunkel', [(0, 0, hoch), (17 * math.cos(a), 17 * math.sin(a), 0)], 1.2, 5)
        b.kasten('m_dunkel', -7, -5, hoch - 2, 7, 5, hoch + 10, 1.5); b.quad(sh, (-5.6, -5.3, hoch), (5.6, -5.3, hoch), (5.6, -5.3, hoch + 8), (-5.6, -5.3, hoch + 8), fein=99); b.quad('h_weiss' if sh == 'l_weiss' else 'h_bern', (-26, -6, hoch - 22), (26, -6, hoch - 22), (26, -6, hoch + 30), (-26, -6, hoch + 30), (0, 0, 1, 1), fein=999); b.licht((0, -20, hoch + 6), hell, farbe); clip(b, -10, -10, 0, 10, 10, hoch)

def funk(name, an=True, p=(0, 0, 0), art='func_usable', **k):
    """brush entity that carries the meshes of the group name@name; switched by the game code"""
    with b.ent(classname=art, targetname=name, **({'spawnflags': 0 if an else 1} if art == 'func_usable' else {}), **k): b.box(p[0] - 1, p[1] - 1, p[2] - 1, p[0] + 1, p[1] + 1, p[2] + 1, 'x_nichts')
class gruppe:
    def __init__(s, n): s.n = n
    def __enter__(s): s.a = b.gruppe; b.gruppe = s.n
    def __exit__(s, *a): b.gruppe = s.a
def schein(x, y, z, r, f='rot'):
    """soft glow, two crossed pictures"""
    for a in (0, 90): c, s = math.cos(math.radians(a + 20)), math.sin(math.radians(a + 20)); b.quad('h_' + f, (x - r * c, y - r * s, z - r), (x + r * c, y + r * s, z - r), (x + r * c, y + r * s, z + r), (x - r * c, y - r * s, z + r), (0, 0, 1, 1), fein=9999)
def felsen(x, y, z, r, seed=1, sh='fels', zs=1.0, cl=True, seg=12):
    """lump of rock"""
    q = random.Random(seed); w = [q.uniform(0, 6.28) for _ in range(6)]
    def f(u, v):
        a = u * 6.2832; t = v * 3.1416; k = r * (1 + .16 * math.sin(3 * a + w[0]) * math.sin(t) + .12 * math.sin(5 * a + w[1] + 3 * t) * math.sin(t) + .13 * math.sin(4 * t + w[2] + a)); return x + k * math.sin(t) * math.sin(a), y + k * math.sin(t) * -math.cos(a), z - k * math.cos(t) * zs
    rl.feld(b, sh, f, seg, 8, (220, 220))
    if cl: b.box(x - r * .72, y - r * .72, z - r * zs * .8, x + r * .72, y + r * .72, z + r * zs * .72, 'x_clip')
def drall(w, r, z=0): return (r * math.cos(math.radians(w)), r * math.sin(math.radians(w)), z)

# ---- the rooms: one file each. Openings into missing rooms are closed with STOPFEN
HIER = os.path.dirname(os.path.abspath(__file__))
WELT = {'music': 'kor1', 'soundset': 'doom_interior', 'message': 'Unter dem Tempel', '_minlight': 7, '_minvertexlight': 13, '_mingridlight': 24, '_color': '.8 .84 1', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 12000}
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]; STOPFEN = []; START = None
def oeffnung(a, c, *box): STOPFEN.append(((a, c), box))
da = set()
for f in sorted(glob.glob(f'{HIER}/raeume/r*.py')):
    n = os.path.basename(f)[:3]
    if NUR and n not in NUR: continue
    da.add(n); RAUM = n; exec(compile(open(f).read(), f, 'exec'))
for (a, c), box in STOPFEN:
    if (a in da) != (c in da): b.box(*box, 'x_caulk', detail=False)
if START: b.punkt('info_player_start', START, angle=90)
INNEN = START
print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, INNEN))
n = 0
with open(f'{BASE}/modelle.txt', 'w') as f:   # numbers of the brush models, for checks
    for k, br in b.ents:
        if br: n += 1; f.write(f"{n} {k.get('targetname', '-')} {k['classname']}\n")
