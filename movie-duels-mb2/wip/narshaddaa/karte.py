# Nar Shaddaa bei Nacht. python3 karte.py ZIEL  -> maps/ow_narshaddaa.map und Modelle.  NUR=a,b baut nur diese Teile
import sys, os, glob, math, random
import numpy as np
from PIL import Image
import bau
from bau import Bau, norm
BASE = sys.argv[1]; NAME = 'ow_narshaddaa'
bau.GR.clear(); bau.GR.update({'w_haus_a': (420, 420), 'w_haus_b': (300, 300), 'w_haus_c': (560, 560), 'w_haus_d': (512, 256), 'w_turm_a': (640, 1280), 'w_turm_b': (640, 1280), 'w_turm_c': (640, 1280), 'w_cantina': (400, 200), 'w_wohnung': (160, 160), 'w_casino': (400, 400), 'w_hex': (160, 160), 'm_gold': (96, 96), 'm_holz': (96, 96), 'm_leder_rot': (64, 64),
    'f_gasse': (512, 512), 'f_dach': (420, 420), 'f_casino': (512, 512), 'f_teppich': (128, 128), 'f_cantina': (256, 256), 'f_gitter': (64, 64), 'f_loch': (64, 64), 'c_casino': (192, 192), 'c_gasse': (192, 192), 'm_kante': (128, 16), 'm_warn': (128, 16), 'm_kante_bern': (128, 16), 't_tuer': (160, 160)})
for f in glob.glob(f'{BASE}/textures/ow_ns/*.tga'): bau.PX[os.path.basename(f)[:-4]] = Image.open(f).size
from stadt import *
b = Bau(); R = random.Random(7)
S_NORM, S_NOT, S_KRONE = 32, 33, 34      # Lichtgruppen: Saal, Notlicht nach dem Stromausfall, Dach
NUR = [x for x in os.environ.get('NUR', '').split(',') if x]; HIER = os.path.dirname(os.path.abspath(__file__))
START = None
WELT = {'music': 'music/ow_ns/nacht', 'soundset': 'doom_interior', 'message': 'Nar Shaddaa', '_minlight': 11, '_minvertexlight': 18, '_color': '1 .74 .84', '_lightmapscale': 1, 'gridsize': '96 96 128', 'distancecull': 14000}
da = set()
for f in sorted(glob.glob(f'{HIER}/raeume/r*.py')):
    n = os.path.basename(f)[1]
    if NUR and n not in NUR: continue
    da.add(n); exec(compile(open(f).read(), f, 'exec'))
print(shader.bauen(BASE), 'shaders'); print(b.schreiben(BASE, NAME, WELT, (0, -3300, 60)))
n = 0
with open(f'{BASE}/modelle.txt', 'w') as f:
    for k, br in b.ents:
        if br: n += 1; f.write(f"{n} {k.get('targetname', '-')} {k['classname']}\n")
