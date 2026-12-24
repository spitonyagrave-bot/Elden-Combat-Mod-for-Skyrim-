# Level 1313 und Hideout: Flaechen und Schilder. python3 texturen.py ZIEL [name ...]
# Metalle, Stoffe, Luft kommen aus dem Satz von Nar Shaddaa; Fassaden, Boeden, Schilder und Clan-Zeichen sind neu:
# nasser Durabeton in Gruenblau, wenige warme Fenster, saure Neonfarben (Joels vier Bilder).
import sys, os, math
from multiprocessing import Pool
from texturen_ns import *
import texturen_ns as N0
T = N0.T
for n in [n for n in T if n[:2] == 's_' and n not in ('s_slot1', 's_slot2', 's_slot3', 's_holo_tisch', 's_auslage', 's_kurse', 's_hoch_gelb', 's_hoch_cyan', 's_hoch_rot', 's_hoch_mag', 's_gruen_lang', 's_teal', 's_waben', 's_zeichen', 's_cantina', 's_pfeil', 's_lila') or n in ('w_haus_a', 'w_haus_b', 'w_haus_c', 'w_haus_d', 'w_cantina', 'w_casino', 'w_hex', 'f_casino', 'c_casino', 'f_gasse', 'w_wohnung')]: T.pop(n, None)
SAUER, EIS = (210, 255, 40), (150, 220, 255)
AMB = ((255, 176, 70), (255, 140, 40), (255, 206, 120))

def nass(t, seed, menge=.47, kraft=215):
    n = noise(t.h, t.w, 230, seed, 5); p = np.clip((n - menge) * 9, 0, 1)
    t.out = np.clip(t.out * (1 - p * .5)[..., None], 0, 255).astype(np.uint8); t.refl = np.clip(t.refl * .7 + p * kraft, 0, 255).astype(np.uint8); return t
def rohr_(t, x, r, y0, y1, col=None, schellen=()):
    m = t.rect(x - r, y0, x + r, y1, 0, 2); t.raise_(m, 15, 7)
    if col: t.paint(m, col, .8)
    for y in schellen: t.raise_(t.rect(x - r - 4, y, x + r + 4, y + 16), 5, 2)

# ---------- Fassaden ----------
@tex
def w_13_a():  # hohe schmale Fenster, senkrechte Pfeiler, Kabelkaesten
    t = Tex(1024, 1024, (74, 88, 86), 1301); t.P[:] = .7
    for x in (0, 341, 682): t.panel(x, 0, x + 341, 1024, 2)
    for x in (0, 330, 672): m = t.rect(x, 0, x + 46, 1024, 0, 1); t.raise_(m, 16, 5); t.paint(m, (60, 72, 72), .7); t.bolts([(x + 23, y) for y in range(40, 1024, 128)], 6)
    for i, x in enumerate((96, 200, 430, 540, 770, 880)):
        for j, y in enumerate((70, 420, 770)): fenster(t, x, y, x + 58, y + 190, 1310 + i * 7 + j, .38, AMB if (i + j) % 4 else ((120, 220, 210),), teil=1, staerke=.9)
    for y in (330, 680): m = t.rect(46, y, 1024, y + 44, 0, 1); t.raise_(m, 9, 4); t.paint(m, (56, 64, 66), .7); t.vent(120, y + 8, 300, y + 36, 3); t.vent(760, y + 8, 960, y + 36, 3)
    t.panel(430, 290, 610, 390, 14, 12, col=(98, 74, 44)); wort(t, 450, 316, 44, 'DEK', (30, 26, 20), malen=True)
    rohr_(t, 640, 9, 0, 1024, (54, 60, 60), (180, 520, 900)); rohr_(t, 660, 5, 0, 1024, (92, 60, 40))
    return t.finish(.7, 1.15, 1.5, rust=.45, grain=.09, tint=(.92, 1.02, .98))
@tex
def w_13_b():  # Erdgeschoss: Rolltor, Schaltkasten, Rohre, ein Fenster mit Gitter
    t = Tex(1024, 1024, (66, 80, 80), 1302); t.P[:] = .8
    t.panel(0, 0, 1024, 150, 12, col=(52, 60, 62)); t.panel(0, 150, 420, 1024, 3); t.panel(420, 150, 860, 1024, -6, 18, col=(58, 72, 70)); t.panel(860, 150, 1024, 1024, 6)
    for y in range(176, 1000, 34): t.raise_(t.rect(436, y, 844, y + 22, 4), 8, 5)
    t.hazard(t.rect(436, 976, 844, 1010), 26); wort(t, 480, 420, 150, 'XIL', (170, 176, 60), malen=True, dick=.1)
    for x, r in ((36, 20), (88, 12), (118, 12)): rohr_(t, x, r, 150, 1024, (62, 58, 52), (280, 600, 880))
    m = t.rect(180, 260, 380, 470, 10); fenster(t, 180, 260, 380, 470, 1391, 1, AMB); [t.paint(t.rect(x, 256, x + 9, 474), (30, 34, 36)).raise_(t.rect(x, 256, x + 9, 474), 7, 2) for x in range(196, 380, 34)]
    t.panel(180, 560, 370, 760, 9, 14, col=(84, 94, 90)); [t.glow(t.rect(204 + i * 34, 590, 226 + i * 34, 604, 3), (GRN, GRN, ORA, ROT)[i], 4) for i in range(4)]; t.vent(204, 630, 346, 736, 6)
    t.vent(880, 220, 1006, 430, 8); t.glow(t.rect(900, 520, 986, 534, 4), (255, 190, 90), 6); t.panel(884, 580, 1004, 740, 4, 10, col=(110, 82, 40)); wort(t, 900, 620, 50, 'N3'[:1] + 'X', (30, 24, 18), malen=True)
    for x in range(16, 1024, 126): t.raise_(t.rect(x, 26, x + 98, 124, 16), 7, 3)
    t.strip(440, 126, 840, 136, (200, 255, 200), 6)
    return t.finish(.9, 1.2, 1.5, rust=.55, grain=.09, tint=(.94, 1.02, .98))
@tex
def w_13_c():  # Wohnmodule, eins aufs andere gesetzt
    t = Tex(1024, 1024, (70, 78, 84), 1303); t.P[:] = .7; r = np.random.RandomState(8)
    for j in range(4):
        x = -(j % 2) * 120
        while x < 1024:
            w = int(r.choice((200, 256, 300))); c = ((66, 80, 80), (84, 78, 64), (58, 68, 78), (76, 60, 52))[r.randint(4)]; y = j * 256
            t.panel(x, y, x + w, y + 256, 4 + r.randint(9), 16, col=c); a = r.randint(4)
            if a < 2: fenster(t, x + 40, y + 70, x + w - 50, y + 170, 1330 + x + j, .55, AMB + ((110, 210, 220),), teil=2, staerke=.85)
            elif a == 2: t.vent(x + 34, y + 60, x + w - 34, y + 200, 8)
            else: t.raise_(t.circ(x + w / 2, y + 128, 62, 1), 9, 4); t.raise_(t.circ(x + w / 2, y + 128, 46, 1), -14, 3); t.paint(t.circ(x + w / 2, y + 128, 44), (24, 28, 30), .9); [t.raise_(t.poly([(x + w / 2, y + 128), (x + w / 2 + 44 * math.cos(q), y + 128 + 44 * math.sin(q)), (x + w / 2 + 44 * math.cos(q + .5), y + 128 + 44 * math.sin(q + .5))]), 7, 2) for q in np.arange(0, 6.2, 1.05)]
            t.raise_(t.rect(x + 14, y + 224, x + w - 14, y + 236), 6, 2); x += w
    return t.finish(.8, 1.2, 1.6, rust=.6, grain=.1, tint=(.94, 1.02, 1))
@tex
def w_trommel():  # der Rundbau: Baender, Lamellen, runde Lampen
    t = Tex(1024, 512, (66, 84, 86), 1304); t.P[:] = .8
    t.panel(0, 0, 1024, 70, 14, col=(54, 66, 68)); t.panel(0, 440, 1024, 512, 14, col=(50, 60, 62))
    for x in range(0, 1024, 256):
        t.panel(x, 70, x + 256, 440, 3, 22); [t.raise_(t.rect(x + 20, y, x + 150, y + 26, 5), 9, 4) for y in range(100, 420, 44)]
        m = t.rect(x + 0, 70, x + 14, 440, 0, 1); t.raise_(m, 14, 4)
        for y in (140, 255, 370): t.raise_(t.circ(x + 206, y, 40, 1), 8, 3); t.raise_(t.circ(x + 206, y, 28, 1), -9, 2); t.glow(t.circ(x + 206, y, 22), (190, 235, 235), 10)
    t.bolts([(x, y) for x in range(32, 1024, 64) for y in (36, 476)], 6)
    return t.finish(.7, 1, 1.3, rust=.35, grain=.07)
@tex
def w_schacht():  # die Wand des Portals: Rippen, Luken, Fensterbaender
    t = Tex(1024, 1024, (72, 82, 78), 1305); t.P[:] = .6
    for x in (0, 512): m = t.rect(x, 0, x + 120, 1024, 0, 2); t.raise_(m, 30, 10); t.paint(m, (58, 66, 64), .8); t.bolts([(x + s, y) for s in (22, 98) for y in range(32, 1024, 64)], 7); t.strip(x + 54, 300, x + 66, 700, (255, 170, 60), 9)
    for y in (0, 340, 680):
        for x in (120, 632): t.panel(x, y, x + 392, y + 340, 5 + (x + y) % 5, 30)
    for x, y in ((150, 60), (662, 740)): [fenster(t, x + i * 58, y, x + 40 + i * 58, y + 80, 1350 + i + x, .7, AMB, teil=1) for i in range(6)]
    t.raise_(t.circ(316, 510, 130, 1), 14, 5); t.raise_(t.circ(316, 510, 108, 1), -26, 5); t.paint(t.circ(316, 510, 104), (18, 22, 22), .95); [t.raise_(t.rect(212, y, 420, y + 14) * t.circ(316, 510, 104), 16, 3) for y in range(420, 610, 34)]
    t.vent(660, 380, 990, 640, 9); t.panel(150, 730, 480, 960, -5, 24, col=(60, 66, 62)); wort(t, 180, 780, 120, 'MC', (176, 150, 50), malen=True, dick=.1); t.vent(662, 60, 990, 300, 7, False)
    return t.finish(.7, 1.2, 1.7, rust=.7, grain=.09, tint=(.95, 1.02, .95))
@tex
def w_ferne():  # die andere Seite des Schachts im Dunst, leuchtet selbst
    t = Tex(1024, 1024, (26, 34, 34), 1306); r = np.random.RandomState(77); t.P[:] = 0
    for x in range(0, 1024, 256): m = t.rect(x, 0, x + 50, 1024, 0, 1); t.raise_(m, 22, 8)
    for y in range(0, 1024, 128): t.raise_(t.rect(0, y, 1024, y + 22, 0, 1), 12, 5)
    g = np.zeros_like(t.G)
    for y in range(30, 1024, 32):
        d = r.choice((.06, .16, .5), p=(.5, .35, .15))
        for x in range(58, 1024, 20):
            if x % 256 < 56 or y % 128 < 28 or r.rand() > d: continue
            c = np.array(((255, 176, 70), (255, 130, 40), (160, 230, 210), (210, 255, 90))[r.choice(4, p=(.5, .28, .14, .08))], np.float32) * r.uniform(.3, 1); g[y * SS:(y + 14) * SS, x * SS:(x + 9) * SS] = c
    t.G = np.maximum(t.G, g); return t.finish(.2, .7, .8, scratch=0)
@tex
def w_tunnel():  # nasser Beton, Kalk, eine Zahl
    t = Tex(1024, 512, (92, 92, 82), 1307); t.R[:] = .3
    for x in range(0, 1024, 256): t.panel(x, 0, x + 256, 340, 4, 0, 3); t.raise_(t.rect(x - 14, 0, x + 14, 512, 0, 1), 12, 6)
    t.panel(0, 340, 1024, 512, 10, col=(66, 70, 62)); t.hazard(t.rect(0, 332, 1024, 346), 20, alpha=.6); wort(t, 300, 90, 130, 'WC'[:1], (170, 60, 40), malen=True); wort(t, 820, 70, 60, 'L KB', (60, 70, 60), malen=True)
    t.bolts([(x + s, y) for x in range(0, 1024, 256) for s in (30, 226) for y in (40, 300)], 5); return t.finish(.2, 1.5, 2.2, rust=.55, grain=.13, scratch=.05, bare=(130, 130, 116))
@tex
def w_beton():  # Stuetzen der Stadt darueber
    t = Tex(1024, 1024, (86, 92, 88), 1308); t.R[:] = .12
    for y in range(0, 1024, 256): t.panel(0, y, 1024, y + 256, 5, 0, 4); t.bolts([(x, y + 128) for x in range(64, 1024, 128)], 9, -3)
    for x in (0, 512): t.raise_(t.rect(x, 0, x + 90, 1024, 0, 2), 18, 8)
    wort(t, 580, 60, 190, 'CK', (180, 160, 60), malen=True, dick=.09); return t.finish(.2, 1.5, 2.4, rust=.35, grain=.13, scratch=.04, bare=(130, 134, 126))
@tex
def w_laden():  # Innenwand der Laeden
    t = Tex(512, 512, (104, 104, 92), 1309); t.P[:] = .7
    for x in range(0, 512, 128): t.panel(x, 0, x + 128, 330, 2)
    t.panel(0, 330, 512, 512, 7, col=(58, 70, 68)); t.strip(20, 312, 492, 318, (150, 220, 200), 5); t.vent(300, 60, 460, 130, 4); return t.finish(.5, 1.1, 1.1, grain=.1, rust=.2)
@tex
def w_fliesen():  # Waescherei
    t = Tex(512, 512, (120, 150, 146), 1310); t.R[:] = .5
    for x in range(0, 512, 64):
        for y in range(0, 384, 64): t.panel(x, y, x + 64, y + 64, 4, 0, 2)
    t.panel(0, 384, 512, 512, 8, col=(60, 72, 74)); return t.finish(.2, 1.1, 1.3, grain=.05, scratch=.08)
# Hideout: altes Frachteisen, vom Feuer dunkel, Kanten hell gescheuert
@tex
def w_hq_a():
    t = Tex(1024, 1024, (62, 56, 52), 1321); t.P[:] = .8
    t.panel(0, 0, 1024, 170, 12, col=(48, 44, 42)); t.panel(0, 760, 1024, 1024, 12, col=(44, 40, 40))
    for x in range(0, 1024, 256):
        t.panel(x, 170, x + 256, 760, 4, (0, 40, 0, 40)); m = t.rect(x, 0, x + 34, 1024, 0, 1); t.raise_(m, 18, 5); t.bolts([(x + 17, y) for y in range(40, 1024, 96)], 7)
        q = [(x + 90, 330), (x + 200, 330), (x + 224, 390), (x + 200, 600), (x + 145, 660), (x + 90, 600), (x + 66, 390)]; t.raise_(t.poly(q), -6, 3); t.groove(q + [q[0]], 4, -3)
    for x in range(40, 1024, 128): t.raise_(t.rect(x, 810, x + 90, 960, 14), 6, 3)
    t.strip(50, 186, 990, 194, (255, 150, 60), 9); return t.finish(1.1, 1.1, .9, rust=.4, grain=.08, bare=(170, 160, 146))
@tex
def w_hq_b():  # genietete Platten, Farbstreifen
    t = Tex(1024, 512, (72, 66, 60), 1322); t.P[:] = .9
    for x in range(0, 1024, 171): t.panel(x, 0, x + 171, 300, 3 + x % 4); t.bolts([(x + 20, 20), (x + 150, 20), (x + 20, 280), (x + 150, 280)], 6)
    t.panel(0, 300, 1024, 512, 8, col=(46, 44, 44)); t.paint(t.rect(0, 240, 1024, 262), (150, 74, 34), .85, None, 1); t.paint(t.rect(0, 268, 1024, 274), (150, 74, 34), .85, None, 1); wort(t, 60, 110, 80, 'FRACT'[:4], (150, 130, 100), malen=True, dick=.1)
    return t.finish(1.2, 1.1, 1, rust=.55, grain=.09, bare=(170, 160, 146))
@tex
def m_beskar():  # gefalteter Stahl, Schlieren wie Wasser
    t = Tex(512, 512, (150, 156, 164), 1323); t.R[:] = .95; n = noise(1024, 1024, 170, 5, 5, 1.7, .8); w = np.abs(np.sin(n * 60)); t.C *= (.62 + .5 * w)[..., None]; return t.finish(.2, .2, 0, scratch=.06, grain=.02, bare=(220, 226, 232))
@tex
def m_kohle():
    t = Tex(256, 256, (30, 20, 16), 1324); n = noise(512, 512, 26, 5, 4); g = np.clip((n - .52) * 7, 0, 1); t.H += n * 14; t.G = (g[..., None] * np.array((255, 96, 20), np.float32)); return t.finish(0, .2, 0, scratch=0)
@tex
def m_fell():
    t = Tex(256, 256, (96, 78, 60), 1325); t.R[:] = .01; n = noise(512, 512, 7, 5, 3, .5, 5); t.H += n * 9; t.C *= (.55 + .8 * n)[..., None]; return t.finish(0, .6, 0, scratch=0, grain=.12)
@tex
def m_matte():
    t = Tex(256, 256, (92, 34, 24), 1326); t.R[:] = .05; [t.panel(x, y, x + 128, y + 128, 4, 0, 2) for x in (0, 128) for y in (0, 128)]; return t.finish(.1, .9, 0, scratch=.05, grain=.1)

@tex
def w_fels():  # der Fels, in den die Station gehauen ist
    t = Tex(1024, 1024, (84, 80, 74), 1327); t.R[:] = .06; n = noise(2048, 2048, 420, 31, 6, 1, .55); m = noise(2048, 2048, 90, 32, 5, 2.2, .55); k = np.abs(np.sin((n * 9 + m * 1.4) * 3)); t.H += n * 90 + m * 34 + k * 12; t.C *= (.5 + .55 * n + .35 * m)[..., None]; return t.finish(.1, 1.3, 1, rust=.18, grain=.12, scratch=.03, bare=(120, 116, 108))

# ---------- Boeden ----------
@tex
def f_strasse():  # grosse Platten, Gitterrinne, gelber Strich
    t = Tex(1024, 1024, (54, 60, 60), 1331); t.R[:] = .35
    for i in range(3):
        for j in range(3): t.panel(i * 290, j * 341, i * 290 + 290, j * 341 + 341, 3 + (i * 2 + j) % 4, (i + j) % 2 * 16)
    t.panel(870, 0, 1024, 1024, 1); [t.raise_(t.rect(886, y, 1008, y + 18, 4), 7, 3) for y in range(8, 1024, 32)]; t.paint(t.rect(880, 0, 1014, 1024), (26, 30, 30), .7); t.paint(t.rect(838, 0, 852, 1024), (170, 140, 40), .7, None, 1)
    return nass(t.finish(.6, 1.1, 0, grain=.11, rust=.3, light=1.1), 79)
@tex
def f_platte():  # Dock: Riffelblech
    t = Tex(512, 512, (70, 74, 72), 1332); t.P[:] = .5
    for x in (0, 256):
        for y in (0, 256): t.panel(x, y, x + 256, y + 256, 3); t.bolts([(x + 16, y + 16), (x + 240, y + 16), (x + 16, y + 240), (x + 240, y + 240)], 5)
    t.raise_(t.mask(lambda d: [d.line([((x + (8 if (x // 32 + y // 32) % 2 else -8)) * SS, (y - 8) * SS), ((x - (8 if (x // 32 + y // 32) % 2 else -8)) * SS, (y + 8) * SS)], fill=255, width=5 * SS) for x in range(16, 512, 32) for y in range(16, 512, 32)]), 3, 1)
    return nass(t.finish(1.1, 1, 0, rust=.4), 80, .55, 170)
@tex
def f_tunnel():
    t = Tex(512, 512, (80, 82, 72), 1333); [t.panel(x, y, x + 256, y + 256, 2, 0, 3) for x in (0, 256) for y in (0, 256)]; return nass(t.finish(.2, 1.6, 0, rust=.3, grain=.14, scratch=.05), 81, .44, 225)
@tex
def f_hq():  # Halle: dunkler Stein, Sechsecke mit Eisenrand
    t = Tex(1024, 1024, (56, 52, 50), 1334); t.R[:] = .35
    for i in range(-1, 4):
        for j in range(-1, 4):
            x, y = i * 256 + (128 if j % 2 else 0), j * 256; q = [(x, y - 150), (x + 128, y - 106), (x + 128, y + 106), (x, y + 150), (x - 128, y + 106), (x - 128, y - 106)]; m = t.poly(q); t.raise_(m, 2 + (i * 3 + j) % 3, 2); t.groove(q + [q[0]], 7, -4)
    return t.finish(.5, 1, 0, grain=.1, scratch=.3, bare=(150, 140, 126))
@tex
def c_13():  # Decken unten: Traeger, Leitungen
    t = Tex(512, 512, (48, 54, 54), 1335); [t.raise_(t.rect(x, 0, x + 40, 512, 0, 1), 16, 5) for x in (0, 256)]; [t.panel(x + 40, y, x + 256, y + 256, 3) for x in (0, 256) for y in (0, 256)]; rohr_(t, 120, 10, 0, 512, (80, 60, 44)); rohr_(t, 156, 6, 0, 512); t.vent(330, 60, 470, 200, 6); return t.finish(.7, 1.2, 0, rust=.6)

# ---------- Clan-Zeichen: vier zur Wahl, als Farbe an der Wand (z_), Leuchtschild (s_) und Banner (b_) ----------
def zeichen_form(t, k, x=256, y=256, s=1.0):
    P = lambda q: t.poly([(x + a * s, y + b * s) for a, b in q]); C = lambda a, b, r: t.circ(x + a * s, y + b * s, r * s)
    if k == 1:    # Schaedel des alten Tieres: lange Schnauze, zwei gebogene Hoerner
        m = np.maximum.reduce([P([(-70, -90), (70, -90), (96, -20), (60, 60), (44, 170), (-44, 170), (-60, 60), (-96, -20)]), P([(-80, -60), (-150, -70), (-190, -130), (-196, -200), (-150, -140), (-100, -120), (-60, -90)]), P([(80, -60), (150, -70), (190, -130), (196, -200), (150, -140), (100, -120), (60, -90)])])
        return m * (1 - np.maximum.reduce([P([(-74, -20), (-22, 4), (-30, 40), (-66, 26)]), P([(74, -20), (22, 4), (30, 40), (66, 26)]), P([(-8, 90), (8, 90), (14, 130), (-14, 130)]), P([(-46, 150), (-38, 150), (-38, 172), (-46, 172)])]))
    if k == 2:    # Helm mit T-Visier
        m = np.maximum(C(0, -40, 150) * P([(-200, -200), (200, -200), (200, -10), (-200, -10)]), P([(-150, -40), (150, -40), (142, 90), (96, 180), (40, 180), (30, 150), (-30, 150), (-40, 180), (-96, 180), (-142, 90)]))
        return m * (1 - np.maximum.reduce([P([(-116, -40), (116, -40), (100, 14), (24, 24), (20, 150), (-20, 150), (-24, 24), (-100, 14)]), P([(-8, -190), (8, -190), (8, -80), (-8, -80)])]))
    if k == 3:    # zwei Klingen ueber dem Amboss
        def klinge(v): return np.maximum(P([(v * -150, -190), (v * -120, -196), (v * 60, 60), (v * 36, 78)]), P([(v * 14, 74), (v * 74, 32), (v * 84, 48), (v * 24, 92)]))
        return np.maximum.reduce([klinge(1), klinge(-1), P([(-150, 104), (150, 104), (110, 140), (50, 146), (60, 180), (110, 196), (-110, 196), (-60, 180), (-50, 146), (-110, 140)])])
    m = P([(0, -200), (50, -110), (30, -60), (96, -96), (120, 10), (92, 110), (40, 176), (0, 190), (-40, 176), (-92, 110), (-120, 10), (-70, -40), (-60, -120)])   # Flamme mit Riss
    return m * (1 - np.maximum(P([(0, -40), (34, 30), (40, 90), (0, 150), (-40, 90), (-30, 40)]), P([(-70, 60), (-10, 110), (-20, 130), (-84, 96)])))
CLAN = ((226, 210, 180), (255, 120, 30), (110, 210, 255), (230, 40, 30))
for k in range(1, 5):
    def _z(t, k=k):
        m = zeichen_form(t, k); t.paint(np.ones_like(m), (214, 200, 176)); r = np.random.RandomState(k)
        lauf = t.mask(lambda d: [d.rectangle([x * SS, 300 * SS, (x + 5) * SS, (300 + r.randint(60, 190)) * SS], fill=170) for x in r.randint(140, 372, 7)]); return np.maximum(m, lauf * .8)
    aufkleber(f'z_clan{k}', 512, 512, _z)
    def _s(t, k=k): m = zeichen_form(t, k, s=1.05); flaeche(t, t.rect(8, 8, 504, 504, 40), CLAN[k - 1], 0, .13); t.glow(m, CLAN[k - 1], 10, tuple(min(255, int(c * .4 + 150)) for c in CLAN[k - 1])); rahmen(t, CLAN[k - 1], 16, 7)
    schild(f's_clan{k}', 512, 512, _s)
    def _b(k=k):
        t = Tex(256, 512, ((70, 22, 18), (52, 46, 44), (24, 44, 62), (30, 30, 32))[k - 1], 1360 + k); t.R[:] = .03; n = noise(1024, 512, 60, 5 + k, 3, .4, 5); t.H += n * 10; t.C *= (.72 + .5 * n)[..., None]
        for x in (0, 236): t.paint(t.rect(x, 0, x + 20, 512), (150, 116, 60), .8)
        t.paint(zeichen_form(t, k, 128, 210, .5), (226, 210, 180), .95); [t.paint(t.rect(40, y, 216, y + 6), (150, 116, 60), .8) for y in (60, 380, 396)]; return t.finish(.1, 1, .8, scratch=.03, grain=.1)
    _b.__name__ = f'b_clan{k}'; T[f'b_clan{k}'] = _b

# ---------- Schilder ----------
def _gross(t): flaeche(t, t.rect(6, 6, 1018, 250, 12), (255, 176, 20), 0, .75); m = wort(Tex(1024, 256, (0, 0, 0), 1), 60, 60, 136, 'MCCXII', WEISS, halo=0, dick=.2, breite=.78); t.G *= (1 - m)[..., None]; flaeche(t, m, (120, 30, 4), 0, 1); rahmen(t, (255, 230, 150), 12, 6)
schild('s_1313', 1024, 256, _gross, (90, 50, 6))
def _ronto(t):
    flaeche(t, t.rect(6, 6, 506, 250, 16), (255, 90, 20), 0, .7); wort(t, 210, 50, 74, 'RONTO', (255, 240, 170), dick=.17, halo=5, breite=.5); wort(t, 210, 150, 56, 'GRIL', (255, 240, 170), dick=.16, halo=5, breite=.6)
    linie(t, [(40, 210), (170, 60)], 7, (255, 240, 170), 4)
    for i in range(3): x, y = 72 + i * 34, 172 - i * 40; k = t.circ(x, y, 24); t.G *= (1 - k)[..., None]; flaeche(t, k, (140, 20, 6), 0, 1)
    [linie(t, [(60 + i * 40, 46), (72 + i * 40, 34), (60 + i * 40, 22)], 4, (255, 240, 170), 3) for i in range(2)]
schild('s_ronto', 512, 256, _ronto, (80, 26, 6))
def _wasch(t):
    flaeche(t, t.rect(6, 6, 506, 250, 16), (40, 190, 220), 0, .5); [ring(t, x, y, r, 5, EIS) for x, y, r in ((82, 150, 52), (140, 76, 30), (54, 60, 18), (160, 190, 20))]; wort(t, 214, 50, 66, 'WASK', (230, 255, 255), dick=.17, halo=5, breite=.72); [linie(t, [(214 + i * 36, 170 + 14 * math.sin(i * 1.6)), (250 + i * 36, 170 + 14 * math.sin((i + 1) * 1.6))], 6, EIS, 4) for i in range(7)]
schild('s_wasch', 512, 256, _wasch, (8, 40, 50))
def _auge(t):
    p = [(256 + 190 * math.cos(a), 150 + 96 * math.sin(a) * abs(math.sin(a)) ** .3) for a in np.linspace(0, 2 * math.pi, 60)]; linie(t, p, 9, LILA, 8, True); ring(t, 256, 150, 54, 9, MAG, 8); flaeche(t, t.circ(256, 150, 22), MAG, 8, 1)
    wort(t, 118, 280, 62, 'INFO', LILA, dick=.15, halo=6)
schild('s_auge', 512, 384 + 128, _auge, (16, 6, 26))
def _zahnrad(t):
    flaeche(t, t.rect(6, 6, 506, 250, 10), (150, 220, 20), 0, .75); k = np.maximum(t.circ(110, 128, 62), np.maximum.reduce([t.poly([(110 + 56 * math.cos(a - .16), 128 + 56 * math.sin(a - .16)), (110 + 84 * math.cos(a - .1), 128 + 84 * math.sin(a - .1)), (110 + 84 * math.cos(a + .1), 128 + 84 * math.sin(a + .1)), (110 + 56 * math.cos(a + .16), 128 + 56 * math.sin(a + .16))]) for a in np.arange(0, 6.2, math.pi / 4)])) * (1 - t.circ(110, 128, 28)); t.G *= (1 - k)[..., None]; flaeche(t, k, (30, 50, 6), 0, 1)
    m = wort(Tex(512, 256, (0, 0, 0), 1), 216, 84, 84, 'SKROT', WEISS, halo=0, dick=.2, breite=.48); t.G *= (1 - m)[..., None]; flaeche(t, m, (30, 50, 6), 0, 1)
schild('s_schrott', 512, 256, _zahnrad, (50, 70, 10))
def _taverne(t): rahmen(t, ORA, 12, 6); wort(t, 180, 40, 70, 'BGRT', ORA, dick=.15, halo=7, breite=.72); wort(t, 180, 150, 50, 'SPIRIT', GLB, dick=.15, halo=6, breite=.6); linie(t, [(46, 60), (146, 60), (100, 128), (100, 196), (140, 204), (54, 204), (92, 196), (92, 128)], 7, CYAN, 6, True); linie(t, [(66, 86), (126, 86)], 8, MAG, 5)
schild('s_taverne', 512, 256, _taverne, (24, 10, 6))
def _terminal(t): flaeche(t, t.rect(6, 6, 1018, 122, 8), (20, 90, 130), 0, .6); wort(t, 40, 30, 68, 'TERMINAL', (220, 245, 255), dick=.15, halo=4, breite=.66); linie(t, [(700, 64), (900, 64)], 12, SAUER, 5); linie(t, [(860, 26), (930, 64), (860, 102)], 12, SAUER, 5)
schild('s_terminal', 1024, 128, _terminal, (6, 26, 40))
def _grube(t): flaeche(t, t.rect(6, 6, 506, 506, 10), (150, 10, 6), 0, .6); linie(t, [(90, 90), (400, 420)], 16, (255, 220, 150), 8); linie(t, [(420, 90), (110, 420)], 16, (255, 220, 150), 8); ring(t, 256, 256, 190, 10, ROT, 9)
schild('s_grube', 512, 512, _grube, (50, 6, 4))
def _hochsauer(t): flaeche(t, t.rect(8, 8, 120, 504, 14), SAUER, 0, .8); m = wort(Tex(128, 512, (0, 0, 0), 1), 34, 40, 66, 'NEXUS', WEISS, True, .22, 0, 1.42, breite=.9); t.G *= (1 - m)[..., None]; flaeche(t, m, (30, 60, 6), 0, 1)
schild('s_hoch_sauer', 128, 512, _hochsauer, (60, 80, 10))
def _hochgold(t): flaeche(t, t.rect(24, 8, 232, 1016, 60), (255, 170, 20), 0, .8); wort(t, 78, 90, 96, 'AURODI', (255, 250, 200), True, .17, 6, 1.55, breite=.9); m = t.mask(lambda d: d.rounded_rectangle([38 * SS, 22 * SS, 218 * SS, 1002 * SS], 60 * SS, outline=255, width=7 * SS)); t.glow(m, (255, 240, 170), 6)
schild('s_hoch_gold', 256, 1024, _hochgold, (90, 50, 6))
def _bogen(t): m = t.mask(lambda d: d.pieslice([20 * SS, 20 * SS, 1004 * SS, 1004 * SS], 180, 360, fill=255)); n = noise(1024, 2048, 90, 5, 4); t.G = (m * (.35 + .75 * n))[..., None] * np.array((220, 120, 255), np.float32); t.paint(m, (160, 90, 200)); wort(t, 250, 240, 130, 'HIVE', WEISS, dick=.13, halo=9, breite=.8); [linie(t, [(512 + r * math.cos(a), 512 + r * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 40)], 8, MAG, 6) for r in (488, 440)]
schild('s_bogen', 1024, 512, _bogen, (30, 8, 40))
def _kredit(t): rahmen(t, GRN, 10, 6); wort(t, 40, 40, 74, 'KREDIT', GRN, dick=.16, halo=6, breite=.62); wort(t, 40, 160, 40, 'SOFORT', SAUER, dick=.16, halo=4, breite=.7); ring(t, 440, 178, 34, 8, SAUER)
schild('s_kredit', 512, 256, _kredit, (6, 24, 8))
def _polizei(t): flaeche(t, t.rect(6, 6, 506, 122, 8), (20, 60, 200), 0, .75); wort(t, 30, 32, 62, 'KONTROL', (230, 240, 255), dick=.16, halo=4, breite=.6)
schild('s_kontrolle', 512, 128, _polizei, (6, 14, 60))
def _fahnd(t): flaeche(t, t.rect(0, 0, 512, 512), (12, 40, 60), 0, .7); [linie(t, [(0, y), (512, y)], 2, (30, 90, 120), 0) for y in range(0, 512, 32)]; m = zeichen_form(t, 2, 256, 220, .9); t.glow(m * .8, EIS, 4); wort(t, 60, 440, 46, 'GESUKT', ROT, halo=5, breite=.8)
schild('s_fahndung', 512, 512, _fahnd)
def _karte(t):   # Schmugglertisch: die Rinne von oben
    flaeche(t, t.rect(0, 0, 512, 512), (6, 26, 34), 0, .8); r = np.random.RandomState(4); [linie(t, [(x, 0), (x, 512)], 1, (16, 60, 74), 0) for x in range(0, 512, 32)]; [linie(t, [(0, x), (512, x)], 1, (16, 60, 74), 0) for x in range(0, 512, 32)]
    p = [(30, 470), (120, 400), (130, 300), (240, 260), (300, 160), (420, 130), (480, 40)]; linie(t, p, 9, ORA, 7); [ring(t, x, y, 12, 5, (GRN, GLB, ROT)[i % 3], 4) for i, (x, y) in enumerate(p)]; linie(t, [(130, 300), (60, 190), (170, 90), (300, 160)], 4, CYAN, 4)
    [flaeche(t, t.rect(x, y, x + r.randint(20, 60), y + r.randint(20, 50)), (20, 90, 110), 0, .5) for x, y in r.randint(20, 440, (16, 2))]
schild('s_rinne', 512, 512, _karte)
for i, (tx, c) in enumerate((('KASA', CYAN), ('DOK', GLB), ('NIX', MAG))): schild(f's_klein{i + 1}', 256, 128, N0._klein(c, tx))

def save(n, out):
    from PIL import Image
    t = T[n](); al = getattr(t, 'alpha', None)
    Image.fromarray(np.dstack([t.out, al if al is not None else t.refl])).save(f'{out}/{n}.tga', compression='tga_rle')
    if t.gl.max() > 8: Image.fromarray(t.gl).save(f'{out}/{n}_g.jpg', quality=90)
    return n
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = [n for n in (sys.argv[2:] or T)]
    with Pool(4) as p:
        for n in p.starmap(save, [(n, out) for n in names], chunksize=1): print(n, end=' ', flush=True)
