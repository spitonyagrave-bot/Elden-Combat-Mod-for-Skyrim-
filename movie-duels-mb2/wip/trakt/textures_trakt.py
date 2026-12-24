# "Trakt Sieben" (wing of the station where nobody may make a sound): its own textures, on the kit of the station (texlib).
# python3 textures_trakt.py OUTDIR [name ...].  Felt, copper, black steel. The only strong colour is violet, and it comes from the call.
import sys, os
import textures as S
from textures import *
from textures import _bloecke, _verwittern, _c
from texlib import *

T = S.T
FILZ, KUPFER, LILA = (74, 70, 78), (164, 98, 62), (176, 92, 255)
ALT = ['m_stahl', 'm_hell', 'm_dunkel', 'm_schwarz', 'm_bronze', 'm_rot', 'm_leder', 'm_stoff', 'm_gruen', 'm_kabel', 'm_kante', 'm_kante_licht', 'm_kante_bern', 'm_warn', 'm_rohr', 'm_kyber', 'p_kiste', 'p_kiste_rot', 'p_konsole', 'p_spind',
       's_grund', 's_liste', 's_puls', 's_alarm', 's_karte', 'w_rippe', 'w_schacht_a', 'w_schacht_b', 'w_band', 'w_zelle', 'f_gang', 'f_schacht', 'f_loch', 'f_gitter', 'c_gang', 'c_dunkel', 't_tuer', 't_tor', 'fels',
       'x_strahl', 'x_strahl_warm', 'x_schein', 'x_feld', 'x_dunst', 'x_energie', 'x_staub', 'x_spiegel', 'x_spiegel_warm']
NEU = []
def neu(f): NEU.append(f.__name__); T[f.__name__] = f; return f

def polster(t, x0, y0, x1, y1, nx, ny, dh=16, col=None):
    """quilted felt: soft cushions with a button in every corner"""
    w, h = (x1 - x0) / nx, (y1 - y0) / ny; H, W = t.H.shape; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / SS
    u, v = (xx - x0) / w, (yy - y0) / h; m = ((xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)).astype(np.float32); a, b = np.abs(np.sin(np.pi * u)), np.abs(np.sin(np.pi * v))
    t.H += m * dh * (a * b) ** .45; t.C *= (1 - m * (1 - (a * b) ** .3) * .5)[..., None]
    if col is not None: t.paint(m, col, .5)
    t.bolts([(x0 + i * w, y0 + j * h) for i in range(nx + 1) for j in range(ny + 1)], 4, 3)

@neu
def w_polster():    # wall of the quiet corridor: three rows of felt between steel rails
    t = Tex(1024, 512, FILZ, 301); t.R[:] = .03; polster(t, 0, 40, 1024, 420, 8, 3)
    for y, h in ((0, 40), (420, 92)): t.panel(0, y, 1024, y + h, 9, 0, 1, col=(44, 45, 52), refl=.4)
    for x in range(0, 1024, 128): t.bolts([(x + 64, 20)], 5); t.panel(x + 10, 436, x + 118, 496, 3, 14, col=(54, 55, 63))
    t.paint(t.rect(0, 424, 1024, 430), KUPFER, 1, .8, 0); return t.finish(.35, .55, .3, scratch=.04, light=1.1, grain=.12, bare=(120, 116, 122))

@neu
def w_polster_hoch():   # the same for high rooms
    t = Tex(512, 1024, (66, 61, 72), 302); t.R[:] = .03; polster(t, 0, 30, 512, 1000, 3, 6, 20)
    for y in (0, 1000): t.panel(0, y, 512, y + 28, 9, 0, 1, col=(44, 45, 52), refl=.4)
    t.panel(0, 0, 26, 1024, 12, 0, 1, col=(40, 41, 48), refl=.4); t.panel(486, 0, 512, 1024, 12, 0, 1, col=(40, 41, 48), refl=.4); return t.finish(.3, .5, .3, scratch=.03, light=1.1, grain=.12, bare=(120, 116, 122))

@neu
def w_lamelle():    # the choir: upright fins of wood and copper, each a little deeper, they swallow the sound
    t = Tex(1024, 1024, (40, 30, 28), 303); t.R[:] = .1; r = np.random.RandomState(5); x = 0
    while x < 1024:
        w = [20, 32, 44][r.randint(3)]; w = min(w, 1024 - x); d = r.rand(); m = t.rect(x + 3, 0, x + w - 3, 1024, 0); t.raise_(m, 6 + 20 * d, 4).paint(m, [(86, 56, 42), (70, 46, 38), (98, 66, 48)][r.randint(3)], .9, .16, 1)
        if r.rand() < .16: t.paint(m, KUPFER, .9, .7, 0)
        x += w
    for y in (246, 758): m = t.rect(0, y, 1024, y + 26); t.raise_(m, 10, 3).paint(m, (38, 38, 44), 1, .5, 0); t.bolts([(k * 128 + 64, y + 13) for k in range(8)], 5)
    return t.finish(.5, .6, .5, scratch=.08, light=1.05, grain=.07, bare=(150, 108, 78))

@neu
def w_regie():      # listening room: racks full of copper reels
    t = Tex(1024, 1024, (52, 50, 52), 304); t.P[:] = .6; t.R[:] = .3; r = np.random.RandomState(8)
    t.panel(0, 0, 1024, 90, 7); t.panel(0, 870, 1024, 1024, 8, col=(44, 43, 47))
    for i in range(4):
        x = i * 256; t.panel(x, 90, x + 256, 870, 2)
        for j in range(4):
            y = 100 + j * 192; t.raise_(t.rect(x + 14, y, x + 242, y + 178, 8), -8, 3); t.paint(t.rect(x + 14, y, x + 242, y + 178, 8), (24, 22, 24), .9, .1)
            if r.rand() < .72:
                for k in (0, 1):
                    cx, cy = x + 72 + k * 112, y + 88; t.raise_(t.circ(cx, cy, 50, 1), 9, 3); t.paint(t.circ(cx, cy, 50), KUPFER, 1, .75, 0); t.raise_(t.circ(cx, cy, 34, 1), -4, 2); t.paint(t.circ(cx, cy, 34), (58, 38, 30), .8, .3)
                    for q in range(3): a = q * 2.094 + r.rand() * 2; t.raise_(t.circ(cx + 22 * np.cos(a), cy + 22 * np.sin(a), 8), -5, 1); t.paint(t.circ(cx + 22 * np.cos(a), cy + 22 * np.sin(a), 8), (14, 13, 15), 1)
                    t.paint(t.circ(cx, cy, 7), (190, 180, 170), 1, .6)
                t.strip(x + 108, y + 158, x + 148, y + 163, AMBER if r.rand() < .75 else LILA, 3)
            else:
                for q in range(9): t.paint(t.rect(x + 24 + q * 23, y + 24, x + 42 + q * 23, y + 172, 2), [(122, 78, 52), (84, 80, 86), (60, 52, 50)][r.randint(3)], .95, .2, 1)
            t.writing(x + 24, y + 6, 6, 11, (190, 170, 140), 30 + i * 5 + j, .7)
    return t.finish(.5, .5, .3, scratch=.15, light=1.0, bare=(150, 120, 96))

@neu
def w_betten():     # dormitory: pale, clean, a line at the height of a lying head
    t = Tex(1024, 512, (128, 138, 148), 305); t.P[:] = 1; t.R[:] = .2; t.panel(0, 0, 1024, 70, 4, col=(104, 112, 122)); t.panel(0, 372, 1024, 512, 5, col=(84, 92, 104))
    for x in range(0, 1024, 256): t.panel(x, 70, x + 256, 372, 2); t.panel(x + 70, 120, x + 186, 158, 3, 6, col=(150, 158, 166)); t.writing(x + 82, 130, 6, 16, (48, 54, 66), 60 + x, .85)
    t.paint(t.rect(0, 356, 1024, 364), (70, 104, 150), .9, .2, 1); return t.finish(.5, .7, .9, rust=.06)

@neu
def f_matte():      # floor that swallows steps
    t = Tex(512, 512, (46, 45, 52), 306); t.R[:] = .04; H, W = t.H.shape; t.H = noise(H, W, 4, 3, 2) * 4
    for x in (0, 256):
        for y in (0, 256): t.panel(x, y, x + 256, y + 256, 5, 22, 3, bevel=5)
    t.paint(t.rect(0, 250, 512, 262), (34, 33, 38), .6); return t.finish(.1, .7, 0, scratch=0, light=.9, grain=.2, bare=(80, 78, 86))

@neu
def f_chor():       # round floor of the choir, seen once as a whole: waves run out from the middle
    t = Tex(1024, 1024, (50, 46, 50), 307); t.R[:] = .5; H, W = t.H.shape; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / SS; r = np.hypot(xx - 512, yy - 512); a = np.arctan2(yy - 512, xx - 512)
    w = np.sin(r / 9.0 + 1.1 * np.sin(a * 5) * np.clip(r / 300, 0, 1)); m = np.clip((w - .72) * 5, 0, 1) * (r < 500) * (r > 130); t.H += m * 3; t.paint(m, KUPFER, .9, .8, 0)
    for q in (506, 132): t.paint(np.clip(t.circ(512, 512, q) - t.circ(512, 512, q - 9), 0, 1), KUPFER, 1, .9, 0)
    for k in range(16): c, s = np.cos(k * np.pi / 8 + .196), np.sin(k * np.pi / 8 + .196); t.groove([(512 + c * 140, 512 + s * 140), (512 + c * 505, 512 + s * 505)], 3, -3)
    return t.finish(.35, .6, 0, scratch=.25, light=.9, grain=.06, bare=(190, 140, 100))

@neu
def m_filz():
    t = Tex(256, 256, FILZ, 308); t.R[:] = .02; polster(t, 0, 0, 256, 256, 2, 2, 12); return t.finish(0, .5, 0, scratch=0, grain=.14)
@neu
def m_kupfer():
    t = Tex(256, 256, KUPFER, 309); t.R[:] = .8; return t.finish(wear=.3, dirt=.5, bare=(216, 150, 108), brushed=.25)
@neu
def m_kante_lila():
    t = Tex(512, 64, (44, 42, 52), 310); t.P[:] = .6; t.raise_(t.rect(0, 4, 512, 60), 3, 2); t.strip(0, 28, 512, 36, LILA, 7, (225, 190, 255)); return t.finish(.6, .4, 0)

def _welle(ganz):
    def f(t, c):
        for k in range(4):
            xs = np.arange(0, 257, 2); y = 42 + k * 54; q = np.exp(-((xs - 128 - 20 * k) / 60.) ** 2); luecke = 1 - (np.abs(xs - 170) < 20) * (k == 1) * (0 if ganz else 1)
            v = y + 22 * q * luecke * np.sin(xs / (3.2 + k * .6)) * (.4 + .6 * np.sin(xs / 23. + k)); t.glow(t.mask(lambda d: d.line([(a * SS, b * SS) for a, b in zip(xs, v)], fill=255, width=2 * SS)), c, 1.5, c)
        t.writing(10, 236, 11, 11, c, 21, glow=True)
    return f
S.screen('s_welle', 311, (200, 130, 255), _welle(True)); S.screen('s_welle2', 312, (255, 170, 90), _welle(False)); NEU += ['s_welle', 's_welle2']

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or ALT + NEU
    with Pool(4) as p:
        for n in p.starmap(S.save, [(n, out) for n in names], chunksize=1): print(n, end=' ', flush=True)
