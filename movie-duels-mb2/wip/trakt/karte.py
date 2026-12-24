# "Trakt Sieben": the map. python3 karte.py BASE  -> maps/ow_sterntrakt.map + models. NUR=r01,r02 builds only these rooms.
# x east, y north, z up, one floor at z 0. A quiet wing at the edge of the Maw: lock, felt corridor, crossing with three rooms, the choir, the way home.
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
from moebel import *
import shader

BASE = sys.argv[1]; NAME = 'ow_sterntrakt'
for f in glob.glob(f'{BASE}/textures/ow_tr/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
bau.PX.update({n: (256, 256) for n in ('himmel', 'x_feld_rot', 'x_feld_blau', 'x_feld_gold', 'x_ruf')})
bau.GR.update({'w_polster': (352, 176), 'w_polster_hoch': (160, 320), 'w_lamelle': (320, 320), 'w_regie': (208, 208), 'w_betten': (448, 224), 'f_matte': (160, 160), 'f_chor': (1200, 1200), 'm_filz': (64, 64), 'm_kupfer': (96, 96), 'm_kante_lila': (128, 16), 'himmel': (256, 256)})
START = None
b = Bau(); R = random.Random(17)
# light styles, switched by the game code (g_openworld_trakt.inc): 36..39 the four voices, 40 the empty place, 41 the way out
S_NORM, S_ALARM, S_RUF, S_FREI, S_STIMME, S_LEER, S_AUS = 32, 33, 34, 35, (36, 37, 38, 39), 40, 41
KALT, WARM, ROT, GRUEN, BERN, WEISS, LILA = (.72, .85, 1), (1, .72, .44), (1, .13, .07), (.42, 1, .5), (1, .62, .26), (1, .96, .9), (.62, .30, 1)

def tuer(x, y, z, yaw, w=128, h=128, name=None, tex='t_tuer', dick=16, sound='impdoor1', speed=260, tiefe=48, flags=0, licht='l_kalt', **k):
    """two leaves sliding sideways in a frame; opening along local x"""
    with b.an(x, y, z, yaw):
        q = w / 2
        for s in (-1, 1):
            b.box(min(s * q, s * (q + 20)), -tiefe / 2, 0, max(s * q, s * (q + 20)), tiefe / 2, h + 20, 'm_dunkel', seite=('w_rippe', 40, 160))
            b.kasten('m_kante', s * (q + 6) - 5, -tiefe / 2 - 5, 0, s * (q + 6) + 5, tiefe / 2 + 5, h + 6, 2)
            for t in (-1, 1): b.quad(licht, *[(s * (q + 14) + a * 1.6 * -t * -1, t * (tiefe / 2 + .6), c) for a, c in ((-1, 34), (1, 34), (1, 92), (-1, 92))][::(1 if t < 0 else -1)], fein=999)
        b.box(-q, -tiefe / 2, h, q, tiefe / 2, h + 20, 'm_dunkel'); b.kasten('m_kupfer', -q - 11, -tiefe / 2 - 5, h - 2, q + 11, tiefe / 2 + 5, h + 8, 2, gr=(128, 16))
        team = name or 't%d' % len(b.ents)
        for s in (-1, 1):
            kw = dict(classname='func_door', speed=speed, wait=3, soundset=sound, lip=6, team=team, **k)
            d = b.vk((s, 0, 0)); kw['angle'] = round(math.degrees(math.atan2(d[1], d[0]))) % 360 or 360
            if name: kw['targetname'] = name
            if flags: kw['spawnflags'] = flags
            with b.ent(**kw): b.box(min(0, s * q), -dick / 2, 0, max(0, s * q), dick / 2, h, tex, seite=(tex, w, h), anker=(-q, 0, h))

def huelle(x0, y0, x1, y1, z0, z1, boden, decke, w, e=None, n=None, s=None, loch=None, d=24, dl=None, bl=None, aus='x_caulk'):
    """room: floor, ceiling, four walls; loch = {'w': [(a0, z0, a1, z1)], ...}"""
    L = loch or {}; e, n, s = e or w, n or w, s or w; k = dict(o='m_dunkel', u='m_dunkel')
    b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z0 - d, z0, aus, bl or (), o=boden, detail=False, anker=(0, 0, z0)); b.platte(x0 - d, y0 - d, x1 + d, y1 + d, z1, z1 + d, aus, dl or (), u=decke, detail=False, anker=(0, 0, z1))
    b.wand('x', x0 - d, x0, y0 - d, y1 + d, z0, z1, aus, L.get('w', ()), e=w, n='m_dunkel', s='m_dunkel', **k); b.wand('x', x1, x1 + d, y0 - d, y1 + d, z0, z1, aus, L.get('e', ()), w=e, n='m_dunkel', s='m_dunkel', **k)
    b.wand('y', y0 - d, y0, x0 - d, x1 + d, z0, z1, aus, L.get('s', ()), n=s, w='m_dunkel', e='m_dunkel', **k); b.wand('y', y1, y1 + d, x0 - d, x1 + d, z0, z1, aus, L.get('n', ()), s=n, w='m_dunkel', e='m_dunkel', **k)

def ring(r, n=16, o=0): return [(r / math.cos(math.pi / n) * math.cos(math.pi / n * (2 * i + 1) + o), r / math.cos(math.pi / n) * math.sin(math.pi / n * (2 * i + 1) + o)) for i in range(n)]
def ringboden(ri, ra, z0, z1, o, u='x_caulk', t='x_caulk', innen=None, detail=False, n=16):
    I, A = ring(ri, n), ring(ra, n)
    for i in range(n): j = (i + 1) % n; b.prisma([I[i], A[i], A[j], I[j]], z0, z1, [t, t, t, innen or t], o=o, u=u, detail=detail)

# ---- things only this place has
def schuhe(b, x, y, z=0, yaw=0, art=0):
    """a pair of shoes, side by side, as in front of a house"""
    sh = ('m_leder', 'm_schwarz', 'm_stoff', 'm_leder', 'm_gruen')[art % 5]; h = (4, 12, 3, 7, 14)[art % 5]; k = (1, 1, .9, .66, 1)[art % 5]
    with b.an(x, y, z, yaw):
        for s in (-1, 1):
            with b.an(s * 4 * k, 0, 0, s * (2 + art)):
                b.kasten('m_schwarz', -2.6 * k, -6 * k, 0, 2.6 * k, 6 * k, 1.2, .3); b.kasten(sh, -2.4 * k, -5.8 * k, 1.2, 2.4 * k, 0, 4 * k, .9); b.kasten(sh, -2.3 * k, -.4, 1.2, 2.3 * k, 5.6 * k, 1.6 + h, .8); b.kasten('m_schwarz', -1.6 * k, .4, 1.6 + h, 1.6 * k, 4.8 * k, 1.9 + h, 0)
def hemd(b, x, y, z, yaw=0, sh='m_hell', h=52):
    """a smock on a hook"""
    with b.an(x, y, z, yaw):
        b.kasten('m_stahl', -1, -4, 0, 1, 1, 3, .4); n = 6; P = [(-13 + 26 * i / n, -4 - 2.6 * abs(math.sin(i * 1.4 + x))) for i in range(n + 1)]
        for (a, p), (c, q) in zip(P, P[1:]): b.quad(sh, (a * 1.15, p - 1, -h), (c * 1.15, q - 1, -h), (c * .8, q, -2), (a * .8, p, -2), gr=(64, 64), fein=60)
def schallwand(b, x, y, yaw, w=156, h=136):
    """a felt screen on feet: behind it one can stand while the call goes"""
    with b.an(x, y, 0, yaw):
        q = w / 2; b.kasten('m_dunkel', -q, -9, 6, q, 9, h, 3)
        for s in (-1, 1): b.quad('m_filz', *[(s * (q - 6) * a, s * 9.6, c) for a, c in ((-1, 12), (1, 12), (1, h - 6), (-1, h - 6))][::-1], gr=(74, 62)); b.kasten('m_schwarz', s * (q - 14) - 6, -30, 0, s * (q - 14) + 6, 30, 7, 2); b.kasten('m_kupfer', s * q - 2, -10, 6, s * q + 2, 10, h + 3, .8)
        b.kasten('m_kupfer', -q, -10, h, q, 10, h + 3, .8); b.box(-q, -10, 0, q, 10, h + 2, 'x_clip'); b.box(-q + 1, -8, 7, q - 1, 8, h - 1, 'x_caulk')
def gabel(b, r0, r1, z0, z1, sh='m_kupfer', d=7):
    """tuning fork hanging down, prongs at -r0 and r0"""
    b.rohr('m_stahl', [(0, 0, z1), (0, 0, z1 - 60)], d * .8, 8)
    for s in (-1, 1): b.rohr(sh, [(0, 0, z1 - 60), (s * r0 * .6, 0, z1 - 76), (s * r0, 0, z1 - 110), (s * r1, 0, z0)], [d, d, d, d * .72], 10, (64, 64), kappen=True)
def quell(p, ziel, staerke, farbe, radius, **k): b.licht(p, staerke, farbe, ziel=ziel, radius=radius, **k)
def deckenlampe(x, y, z, l=68, quer=True, hell=105, farbe=None, sh='l_weiss', alarm=True, breit=5):
    a = (l / 2, 0) if quer else (0, l / 2); lampe(b, (x - a[0], y - a[1], z), (x + a[0], y + a[1], z), sh, breit, 4, schein='h_weiss' if sh == 'l_weiss' else None); b.licht((x, y, z - 26), hell, farbe or WEISS, S_NORM)
    if alarm: b.licht((x, y, z - 26), hell * .8, ROT, S_ALARM)

HIER = os.path.dirname(os.path.abspath(__file__))
WELT = {'music': 't2_dpred', 'soundset': 'doom_interior', 'message': 'Trakt Sieben', '_minlight': 5, '_minvertexlight': 13, '_color': '.9 .86 1', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 12000}
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]; STOPFEN = []
def oeffnung(a, c, *box): STOPFEN.append(((a, c), box))
oeffnung('r01', 'r02', -90, -1176, -24, 90, -1152, 160); oeffnung('r02', 'r01', -90, -1200, -24, 90, -1176, 160); oeffnung('r02', 'r03', -160, -980, -24, -136, -810, 160); oeffnung('r02', 'r04', 136, -820, -24, 160, -650, 160)
oeffnung('r02', 'r05', -608, -480, -24, -584, -304, 170); oeffnung('r02', 'r06', -130, -240, -24, 130, -224, 200); oeffnung('r06', 'r02', -130, -280, -24, 130, -260, 200); oeffnung('r01', 'r07', 176, -1500, -24, 200, -1330, 160); oeffnung('r06', 'r07', 700, 300, -24, 724, 500, 200)
da = set()
for f in sorted(glob.glob(f'{HIER}/raeume/r*.py')):
    n = os.path.basename(f)[:3]
    if NUR and n not in NUR: continue
    da.add(n); exec(compile(open(f).read(), f, 'exec'))
for (a, c), box in STOPFEN:
    if (a in da) != (c in da): b.box(*box, 'x_caulk', detail=False)
if START: b.punkt('info_player_start', START, angle=90)
INNEN = START
print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, INNEN))
n = 0
with open(f'{BASE}/modelle.txt', 'w') as f:   # numbers of the brush models, for checks
    for k, br in b.ents:
        if br: n += 1; f.write(f"{n} {k.get('targetname', '-')} {k['classname']}\n")
