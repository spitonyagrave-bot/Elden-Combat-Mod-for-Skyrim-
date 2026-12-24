# Level 1313 und Hideout. python3.12 karte.py ZIEL strasse|hideout -> maps/ow_1313.map oder maps/ow_hideout.map.  NUR=a,b baut nur diese Teile
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
BASE, TEIL = sys.argv[1:3]; NAME = {'strasse': 'ow_1313', 'hideout': 'ow_hideout'}[TEIL]
bau.GR.clear(); bau.GR.update({'w_13_a': (420, 420), 'w_13_b': (320, 320), 'w_13_c': (440, 440), 'w_trommel': (400, 200), 'w_schacht': (560, 560), 'w_ferne': (1200, 1200), 'w_tunnel': (500, 250), 'w_beton': (420, 420), 'w_laden': (240, 240), 'w_fliesen': (240, 240),
    'w_hq_a': (384, 384), 'w_hq_b': (400, 200), 'w_fels': (520, 520), 'm_beskar': (128, 128), 'm_matte': (160, 160), 'm_fell': (64, 64), 'w_turm_a': (640, 1280), 'w_turm_b': (640, 1280), 'w_turm_c': (640, 1280), 'm_gold': (96, 96), 'm_holz': (96, 96), 'm_leder_rot': (64, 64),
    'f_strasse': (512, 512), 'f_platte': (220, 220), 'f_tunnel': (300, 300), 'f_hq': (400, 400), 'f_dach': (420, 420), 'f_teppich': (128, 128), 'f_cantina': (256, 256), 'f_gitter': (64, 64), 'f_loch': (64, 64), 'g_gitter': (128, 128), 'c_13': (240, 240), 'c_gasse': (192, 192), 'm_kante': (128, 16), 'm_warn': (128, 16), 'm_kante_bern': (128, 16), 't_tuer': (160, 160)})
for f in glob.glob(f'{BASE}/textures/ow_13/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
from stadt import *
from teile13 import *
T_DA = set(bau.PX); b = Bau(); R = random.Random(13)
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]; HIER = os.path.dirname(os.path.abspath(__file__))
WELT = {'music': 'music/ow_13/unten' if TEIL == 'strasse' else 'music/ow_13/schmiede', 'soundset': 'doom_interior', 'message': 'Level 1313' if TEIL == 'strasse' else 'Das Hideout', '_minlight': 15 if TEIL == 'strasse' else 14, '_minvertexlight': 24, '_color': '.72 1 .94' if TEIL == 'strasse' else '1 .86 .72', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 12000}
INNEN = (650, 0, 60) if TEIL == 'strasse' else (0, 0, 60)
for f in sorted(glob.glob(f'{HIER}/{TEIL}/r*.py')):
    n = os.path.basename(f)[1]
    if NUR and n not in NUR: continue
    exec(compile(open(f).read(), f, 'exec'))
for n in ('wege', 'klang'): exec(compile(open(f'{HIER}/{n}.py').read(), n, 'exec'))
print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, INNEN))
n = 0
with open(f'{BASE}/modelle_{NAME}.txt', 'w') as f:
    for k, br in b.ents:
        if br: n += 1; f.write(f"{n} {k.get('targetname', '-')} {k['classname']}\n")
