# Projekt Schwarzer Stern: the map. python3 karte.py BASE  -> maps/ow_schwarzerstern.map + models
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
from moebel import *
import shader

BASE = sys.argv[1]; NAME = 'ow_schwarzerstern'
for f in glob.glob(f'{BASE}/textures/ow_ss/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
bau.PX.update({'himmel': (256, 256), 'x_feld_rot': (256, 256), 'x_feld_blau': (256, 256), 'x_feld_gold': (256, 256)})
START = None
b = Bau(); R = random.Random(7)
# light styles, switched by the game code (g_openworld_schwarzerstern.inc)
S_NORM, S_ALARM, S_AUGE, S_LOCH = 32, 33, 34, 35
KALT, WARM, ROT, GRUEN, BERN, WEISS = (.72, .85, 1), (1, .70, .40), (1, .13, .07), (.42, 1, .5), (1, .62, .26), (1, .97, .92)

def tuer(x, y, z, yaw, w=128, h=128, name=None, tex='t_tuer', dick=16, sound='impdoor1', speed=260, tiefe=48, flags=0, **k):
    """two leaves sliding sideways in a frame; opening along local x"""
    with b.an(x, y, z, yaw):
        q = w / 2
        for s in (-1, 1):  # frame posts and lintel
            b.box(min(s * q, s * (q + 20)), -tiefe / 2, 0, max(s * q, s * (q + 20)), tiefe / 2, h + 20, 'm_dunkel', seite=('w_rippe', 40, 160))
            b.kasten('m_kante', s * (q + 6) - 5, -tiefe / 2 - 5, 0, s * (q + 6) + 5, tiefe / 2 + 5, h + 6, 2)
            for t in (-1, 1): b.quad('l_kalt', *[(s * (q + 14) + a * 1.6 * -t * -1, t * (tiefe / 2 + .6), c) for a, c in ((-1, 34), (1, 34), (1, 92), (-1, 92))][::(1 if t < 0 else -1)], fein=999)
        b.box(-q, -tiefe / 2, h, q, tiefe / 2, h + 20, 'm_dunkel'); b.kasten('m_warn', -q - 11, -tiefe / 2 - 5, h - 2, q + 11, tiefe / 2 + 5, h + 8, 2, gr=(128, 16))
        for t in (0, 180):
            with b.an(0, 0, 0, t): warnlampe(b, 0, -tiefe / 2 - 4, h + 22)
        for s in (-1, 1):
            kw = dict(classname='func_door', speed=speed, wait=3, soundset=sound, lip=6, team=name or 't%d' % len(b.ents), **k)
            d = b.vk((s, 0, 0)); kw['angle'] = round(math.degrees(math.atan2(d[1], d[0]))) % 360 or 360
            if name: kw['targetname'] = name
            if flags: kw['spawnflags'] = flags
            with b.ent(**kw): b.box(min(0, s * q), -dick / 2, 0, max(0, s * q), dick / 2, h, tex, seite=(tex, w, h), anker=(-q, 0, h))

def rippe_gang(y, w, h, d=20, schraege=44):
    """arch rib across a corridor that runs along y"""
    for s in (-1, 1):
        p = [(s * w, 0), (s * (w - 14), 0), (s * (w - 14), h - schraege - 8), (s * (w - schraege - 10), h - 12), (0, h - 12), (0, h), (s * w, h)]
        A, B = y - d / 2, y + d / 2
        for i in range(1, 4):
            (x0, z0), (x1, z1) = p[i], p[i + 1]; q = ((x0, A, z0), (x0, B, z0), (x1, B, z1), (x1, A, z1)); b.quad('m_kante', *(q if s < 0 else q[::-1]), gr=(128, d))
        for Y, t in ((A, 1), (B, -1)):
            F = [((s * w, 0), (s * (w - 14), 0), p[2], (s * w, h - schraege - 8)), ((s * w, h - schraege - 8), p[2], p[3], (s * w, h)), ((s * w, h), p[3], (0, h - 12), (0, h))]
            for f in F: q = [(x, Y, z) for x, z in f]; b.quad('m_dunkel', *(q if (s < 0) == (t > 0) else q[::-1]))
        b.box(min(s * w, s * (w - 14)), A, 0, max(s * w, s * (w - 14)), B, h - 60, 'x_clip')

# ---- the rooms: one file each. NUR=r01,r02 builds only these; openings into missing rooms are closed with STOPFEN
HIER = os.path.dirname(os.path.abspath(__file__))
WELT = {'music': 'music/t2_dpred/impbaseb_explore.mp3', 'soundset': 'doom_interior', 'message': 'Projekt Schwarzer Stern', '_minlight': 5, '_minvertexlight': 13, '_color': '.8 .88 1', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 14000}
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]
STOPFEN = {}   # (room a, room b): box
def oeffnung(a, bb, *box): STOPFEN[(a, bb)] = box
da = set()
for f in sorted(glob.glob(f'{HIER}/raeume/r*.py')):
    n = os.path.basename(f)[:3]
    if NUR and n not in NUR: continue
    da.add(n); exec(compile(open(f).read(), f, 'exec'))
for (a, c), box in STOPFEN.items():
    if (a in da) != (c in da): b.box(*box, 'x_caulk', detail=False)
if 'r01' not in da and START: b.punkt('info_player_start', START, angle=90)

print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, (60, -2700, 40) if 'r01' in da else START))
