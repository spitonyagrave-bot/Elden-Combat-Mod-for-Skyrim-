# Nar Shaddaa: alle Flaechen und Neonschilder. python3 texturen.py ZIEL [name ...]
# Grundmetalle und Effekte kommen aus dem alten Satz (texturen_alt.py), alles Sichtbare der Stadt ist neu.
import sys, os, math
from multiprocessing import Pool
from texlib import *
import texturen_alt as A

T = {}
ALT = 'm_kante m_kante_licht m_kante_rot m_warn m_rohr m_kabel t_tuer p_kiste p_kiste_rot p_konsole f_loch f_gitter g_gitter x_strahl x_strahl_warm x_schein x_feld x_dunst x_energie x_spiegel x_spiegel_warm x_staub z_nr1 z_nr2'.split()
ALT += [n for n in A.T if n.startswith('m_')]
for n in ALT: T[n] = A.T[n]
def tex(f): T[f.__name__] = f; return f

CYAN, MAG, ORA, GRN, GLB, LILA, ROT, BLAU, WEISS = (60, 225, 255), (255, 50, 190), (255, 130, 30), (120, 255, 70), (255, 205, 50), (165, 80, 255), (255, 48, 30), (50, 110, 255), (240, 245, 255)
GOLD = (196, 146, 62)

# ---------- Aurebesh: Striche auf einem Feld 0..1 (x rechts, y unten) ----------
AB = {
 'A': [[(0, 0), (.45, .5), (0, 1)], [(.45, .5), (1, 0)], [(.45, .5), (1, 1)]][1:] + [[(0, .5), (.45, .5)]],
 'B': [[(0, 0), (1, 0), (.75, .33), (.25, .33), (0, .55), (0, 1), (1, 1), (1, .6)]],
 'C': [[(0, .2), (0, 1)], [(.5, .5), (.5, 1)], [(1, 0), (1, 1)]],
 'D': [[(0, 0), (1, 0), (.55, 1)], [(.15, .45), (.75, .45)]],
 'E': [[(0, 0), (0, 1), (.5, .8)], [(1, 0), (1, 1), (.5, .8)], [(.5, .8), (.5, .3)]],
 'F': [[(0, 1), (1, 1), (0, 0)], [(.45, .1), (1, .55)]],
 'G': [[(0, 0), (0, 1), (1, 1)], [(.35, 0), (1, 0), (1, .6)]],
 'H': [[(0, 0), (1, 0)], [(.15, .5), (.85, .5)], [(0, 1), (1, 1)]],
 'I': [[(.5, 0), (.5, 1)], [(.5, 0), (.2, .25)]],
 'J': [[(0, 0), (.3, .6), (1, .6)], [(.6, 0), (.6, 1)]],
 'K': [[(0, 0), (1, 0), (1, 1), (0, 1)]],
 'L': [[(0, .4), (.45, 1), (1, 0)], [(.45, 1), (.45, .4)]],
 'M': [[(0, 0), (0, 1), (1, 1)], [(0, .5), (.6, .5)]],
 'N': [[(0, 1), (.3, 0), (.7, 1), (1, 0)]],
 'O': [[(0, 1), (0, .4), (.35, 0), (.65, 0), (1, .4), (1, 1), (0, 1)]],
 'P': [[(0, 1), (0, 0), (1, 0), (1, .55), (.5, .55)]],
 'Q': [[(0, 0), (1, 0), (1, 1), (0, 1), (0, .45)]],
 'R': [[(0, .2), (1, .2), (.3, 1)]],
 'S': [[(0, 0), (.5, .9), (1, 0)], [(.5, .9), (.5, .2)]],
 'T': [[(.5, 0), (.5, 1)], [(.05, .5), (.5, 1), (.95, .5)]],
 'U': [[(0, 0), (0, 1), (1, .65), (1, 0)]],
 'V': [[(0, 0), (.5, .45), (1, 0)], [(.5, .45), (.5, 1)]],
 'W': [[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0)]],
 'X': [[(0, 1), (.5, 0), (1, 1), (0, 1)]],
 'Y': [[(0, 0), (.35, 1), (.6, .45), (1, 0)], [(.6, .45), (1, 1)]],
 'Z': [[(0, 0), (0, 1), (1, 1), (1, .5), (.4, .5)]],
}
def wort(t, x, y, s, txt, col, hoch=False, dick=.15, halo=5, abst=1.25, face=None, breite=.72, malen=False):
    """Schrift als Leuchtroehre; hoch = Buchstaben untereinander"""
    def f(d):
        cx, cy = x, y
        for ch in txt:
            for l in AB.get(ch, []):
                q = [((cx + a * s * breite) * SS, (cy + b * s) * SS) for a, b in l]; w = max(2, int(s * dick * SS)); d.line(q, fill=255, width=w, joint='curve')
                for p in (q[0], q[-1]): d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)
            if hoch: cy += s * abst
            else: cx += s * breite * abst * 1.12
    m = t.mask(f)
    if malen: t.paint(m, col, .85, None, 1)
    else: t.glow(m, col, halo, face or tuple(min(255, int(c * .35 + 165)) for c in col))
    return m
def linie(t, pts, w, col, halo=5, zu=False):
    pts = list(pts) + ([pts[0]] if zu else [])
    m = t.mask(lambda d: d.line([(a * SS, b * SS) for a, b in pts], fill=255, width=int(w * SS), joint='curve')); t.glow(m, col, halo, tuple(min(255, int(c * .35 + 165)) for c in col)); return m
def ring(t, x, y, r, w, col, halo=5): m = np.clip(t.circ(x, y, r + w / 2) - t.circ(x, y, r - w / 2), 0, 1); t.glow(m, col, halo, tuple(min(255, int(c * .35 + 165)) for c in col)); return m
def flaeche(t, m, col, halo=0, k=.75):  # hinterleuchtete Flaeche
    t.G = np.maximum(t.G, m[..., None] * np.array(col, np.float32) * k); t.paint(m, col, .95)
    if halo: t.G = np.maximum(t.G, gaussian_filter(m, halo * SS)[..., None] * np.array(col, np.float32) * .35)
vieleck = lambda x, y, r, n, w0=0: [(x + r * math.cos(w0 + 2 * math.pi * i / n), y + r * math.sin(w0 + 2 * math.pi * i / n)) for i in range(n)]

def fenster(t, x0, y0, x1, y1, seed, an=.5, farben=((255, 190, 90), (255, 150, 60), (255, 220, 150)), teil=2, staerke=.8):
    """Fenster mit Rahmen, manche hell, dahinter Vorhang oder Schatten"""
    r = np.random.RandomState(seed); m = t.rect(x0, y0, x1, y1, 4); t.raise_(m, -6, 2)
    if r.rand() < an:
        c = np.array(farben[r.randint(len(farben))], np.float32) * staerke; n = noise(t.h * SS, t.w * SS, 60, seed + 3, 3); yy = np.mgrid[0:t.h * SS, 0:t.w * SS][0] / SS
        g = np.clip(1.25 - (yy - y0) / (y1 - y0) * .8, .2, 1.2) * (.6 + .6 * n)
        if r.rand() < .5: g = g * np.where((yy // 7) % 2 == 0, 1, .35)  # Jalousie
        t.G = np.maximum(t.G, (m * g)[..., None] * c); t.paint(m, c * .8, .95, .1)
        w = x1 - x0; xx = np.mgrid[0:t.h * SS, 0:t.w * SS][1] / SS
        if r.rand() < .35:  # v2.70 (Joel: keine Strichmaennchen): schwere Vorhaenge, halb zugezogen, Falten, dazwischen das Zimmer
            sp = x0 + w * (.3 + .4 * r.rand()); br = w * .13 * (1 + .5 * (yy - y0) / (y1 - y0)); s = m * (np.abs(xx - sp) > br)
            t.G *= (1 - s * (.62 + .22 * np.sin(xx / w * 58 + np.sin((yy - y0) / 34) * .5)))[..., None]; t.paint(s, c * .42, .55)
        elif r.rand() < .5:  # Regal und Deckenlampe
            for k, h in ((.68, .035), (.84, .035)): b = t.rect(x0 + w * .08, y0 + (y1 - y0) * k, x1 - w * .08, y0 + (y1 - y0) * (k + h)) * m; t.G *= (1 - b * .75)[..., None]; t.paint(b, c * .3, .7)
            for k in range(5): xk = x0 + w * (.14 + .16 * k); hk = (y1 - y0) * (.05 + .07 * r.rand()); b = t.rect(xk, y0 + (y1 - y0) * .68 - hk, xk + w * .09, y0 + (y1 - y0) * .68) * m; t.G *= (1 - b * .6)[..., None]; t.paint(b, c * .35, .6)
    else: t.paint(m, (14, 16, 22), .95, .8, 0)
    for i in range(1, teil): a = x0 + (x1 - x0) * i / teil; b = t.rect(a - 2, y0, a + 2, y1); t.G *= (1 - b)[..., None]; t.paint(b, (40, 40, 44), 1).raise_(b, 5, 1)
    f = np.clip(t.rect(x0 - 7, y0 - 7, x1 + 7, y1 + 7, 6) - m, 0, 1); t.raise_(f, 4, 1.5).paint(f, (70, 66, 64), .7)

# ---------- Fassaden ----------
@tex
def w_haus_a():  # Platten, Fenster, Lueftung, Kabelkanaele
    t = Tex(1024, 1024, (88, 80, 80), 201); t.P[:] = .8
    for (a, b, c, d) in ((0, 0, 1024, 90), (0, 90, 380, 560), (380, 90, 1024, 420), (380, 420, 700, 860), (700, 420, 1024, 860), (0, 560, 380, 860), (0, 860, 1024, 1024)): t.panel(a, b, c, d, 3 + (a + b) % 4, (0, 24, 0, 24) if (a + d) % 3 else 0)
    for i in range(3): fenster(t, 430 + i * 190, 150, 570 + i * 190, 350, 11 + i, .75)
    fenster(t, 60, 150, 320, 300, 21, 1, teil=3); t.vent(70, 360, 310, 500, 7)
    t.panel(740, 470, 980, 800, -4, 20, col=(52, 48, 50)); t.vent(766, 500, 954, 640, 8); t.raise_(t.circ(860, 720, 50, 1), 6, 3); t.raise_(t.circ(860, 720, 34, 1), -9, 2)
    fenster(t, 430, 500, 650, 690, 33, .6); wort(t, 440, 750, 44, 'DEK', (190, 176, 150), malen=True)
    for x in (30, 48, 66): t.raise_(t.rect(x, 560, x + 11, 1024), 7, 3); t.paint(t.rect(x, 560, x + 11, 1024), (58, 46, 40), .8)
    t.panel(110, 610, 340, 820, 4, 14, col=(96, 60, 42)); wort(t, 130, 640, 60, 'NAR', (40, 26, 20), malen=True); t.bolts([(124, 624), (326, 624), (124, 806), (326, 806)], 6)
    for x in range(100, 1000, 128): t.panel(x, 890, x + 108, 1000, 3, 12, col=(66, 60, 62))
    return t.finish(.8, 1, 1.2, rust=.5, grain=.08, tint=(1, .95, .95))
@tex
def w_haus_b():  # Erdgeschoss: Rollladen, Rohre, Plakate
    t = Tex(1024, 1024, (70, 74, 76), 202); t.P[:] = .8
    t.panel(0, 0, 1024, 180, 8, col=(54, 56, 60)); t.panel(0, 180, 300, 1024, 4); t.panel(300, 180, 800, 1024, -4, 10, col=(60, 66, 66)); t.panel(800, 180, 1024, 1024, 5)
    for y in range(200, 1010, 27): t.raise_(t.rect(312, y, 788, y + 17, 3), 6, 4)
    wort(t, 340, 400, 190, 'RX', (150, 48, 90), malen=True, dick=.12); wort(t, 360, 700, 110, 'VEK', (60, 150, 150), malen=True, dick=.1)
    for x, r in ((30, 18), (80, 11), (112, 11)): t.raise_(t.rect(x - r, 180, x + r, 1024, 0, 2), 16, 7); [t.raise_(t.rect(x - r - 4, y, x + r + 4, y + 18), 5, 2) for y in (300, 620, 900)]
    t.panel(150, 260, 280, 430, 3, 0, col=(150, 120, 60)); wort(t, 170, 285, 44, 'SU', (60, 20, 20), malen=True); t.panel(155, 440, 275, 600, 2, 0, col=(120, 50, 44)); t.raise_(t.circ(214, 515, 34, 1), 2, 1); t.paint(t.circ(214, 515, 34), (210, 170, 90))
    t.vent(840, 260, 990, 470, 7); t.panel(840, 540, 990, 700, 4, 10, col=(80, 84, 84)); t.glow(t.rect(860, 566, 900, 576, 3), GRN, 4); t.glow(t.rect(860, 590, 884, 600, 3), ROT, 4)
    fenster(t, 844, 760, 986, 900, 71, 1)
    for x in range(20, 1024, 170): t.panel(x, 30, x + 150, 150, 3, 20, col=(66, 70, 74))
    t.strip(320, 158, 780, 168, (255, 190, 110), 6)
    return t.finish(.9, 1.1, 1.4, rust=.6, grain=.08)
@tex
def w_haus_c():  # duester, viele kleine Wohnungen
    t = Tex(1024, 1024, (74, 62, 72), 203); t.P[:] = .6
    for j in range(4):
        y = j * 256; t.panel(0, y, 1024, y + 60, 9, col=(56, 48, 56)); t.panel(0, y + 60, 1024, y + 256, 2)
        for i in range(5):
            x = 22 + i * 202; k = j * 5 + i; fenster(t, x + 12, y + 84, x + 116, y + 210, 300 + k, .55, ((255, 180, 90), (255, 120, 60), (120, 200, 255), (255, 110, 200)))
            if (k * 7) % 4 < 2: t.panel(x + 130, y + 130, x + 190, y + 226, 14, 6, col=(84, 80, 82)); t.vent(x + 138, y + 140, x + 182, y + 200, 5)
            else: t.raise_(t.rect(x + 150, y + 60, x + 164, y + 256), 9, 4)
    return t.finish(.7, 1.1, 1.5, rust=.7, grain=.09)
@tex
def w_haus_d():  # Hangar- und Dachwaende
    t = Tex(1024, 512, (84, 78, 74), 204); t.P[:] = .9
    for x in range(0, 1024, 256): t.panel(x, 0, x + 256, 512, 3, (0, 30, 0, 30)); t.raise_(t.rect(x + 6, 0, x + 34, 512, 0, 1), 9, 4); t.bolts([(x + 20, y) for y in range(30, 512, 90)], 6)
    t.vent(60, 60, 230, 210, 6); t.panel(310, 60, 490, 440, -4, 24, col=(60, 56, 56)); [t.raise_(t.rect(330, y, 470, y + 16, 4), 8, 4) for y in range(90, 420, 34)]
    t.panel(560, 270, 750, 460, 5, 20, col=(100, 70, 46)); wort(t, 590, 320, 80, 'TK', (40, 28, 22), malen=True); fenster(t, 830, 90, 990, 210, 91, 1); t.hazard(t.rect(0, 480, 1024, 506), 26)
    return t.finish(.9, 1, 1.1, rust=.6)

def _turm(name, seed, dichte, farben, saum, linien):
    def f():
        t = Tex(512, 1024, (30, 24, 34), seed); r = np.random.RandomState(seed); t.P[:] = 0
        for x in range(0, 512, 128): t.panel(x, 0, x + 128, 1024, 3)
        g = np.zeros_like(t.G)
        for y in range(6, 1024, 16):
            if (y // 16) % 16 == 0: continue
            zeile = r.rand() < .16
            for x in range(6, 512, 12):
                if x % 128 < 12: continue
                if r.rand() < (dichte * (1.9 if zeile else .8)):
                    c = np.array(farben[r.randint(len(farben))], np.float32) * (.35 + .65 * r.rand()); g[(y) * SS:(y + 8) * SS, x * SS:(x + 7) * SS] = c
        t.G = np.maximum(t.G, g); t.paint((g.max(2) > 0).astype(np.float32), (150, 110, 70), .8)
        for y in range(0, 1024, 256): t.raise_(t.rect(0, y, 512, y + 12), 6, 2)
        for y in linien: t.glow(t.rect(0, y, 512, y + 5), saum, 5)
        return t.finish(.2, .4, .3, scratch=0)
    f.__name__ = name; T[name] = f
_turm('w_turm_a', 211, .30, ((255, 190, 90), (255, 150, 60), (255, 220, 160)), MAG, (250,))
_turm('w_turm_b', 212, .22, ((255, 120, 60), (255, 170, 90), (180, 120, 255)), ORA, (506, 516))
_turm('w_turm_c', 213, .26, ((130, 200, 255), (255, 200, 120), (255, 110, 190)), CYAN, (120, 760))

@tex
def w_cantina():  # Lehm und Metall, warm
    t = Tex(1024, 512, (150, 104, 70), 221); t.R[:] = .1
    t.panel(0, 380, 1024, 512, 8, col=(74, 50, 38)); t.panel(0, 0, 1024, 60, 9, col=(86, 60, 44))
    for x in (0, 512):
        m = np.maximum(t.circ(x + 256, 220, 110), t.rect(x + 146, 220, x + 366, 380)); t.raise_(m, -12, 6); t.paint(m, (96, 58, 40), .8)
        t.raise_(t.rect(x + 0, 60, x + 40, 380, 0, 2), 9, 6); t.raise_(t.rect(x + 472, 60, x + 512, 380, 0, 2), 9, 6)
        t.strip(x + 226, 150, x + 286, 156, ORA, 10)
    for x in range(20, 1024, 100): t.raise_(t.circ(x, 30, 14, 1), 5, 3)
    wort(t, 60, 420, 50, 'BUL HUTTA', (150, 90, 50), malen=True); return t.finish(.3, 1, .9, scratch=.1, grain=.12, bare=(190, 150, 110))
@tex
def w_wohnung():
    t = Tex(512, 512, (112, 104, 88), 222); t.P[:] = .6
    for x in range(0, 512, 128): t.panel(x, 0, x + 128, 360, 2)
    t.panel(0, 360, 512, 512, 6, col=(70, 60, 56)); t.panel(30, 60, 220, 220, 2, 0, col=(120, 52, 60)); wort(t, 60, 90, 80, 'OU', (230, 190, 90), malen=True); t.vent(300, 60, 450, 130, 4); t.groove([(260, 200), (260, 360)], 5)
    return t.finish(.5, 1.1, 1.2, grain=.1)

# ---------- Casino: Gold, Rot, Bernstein ----------
@tex
def w_casino():
    t = Tex(1024, 1024, (66, 26, 24), 231); t.R[:] = .3
    t.panel(0, 0, 1024, 130, 12, col=GOLD, refl=.8); t.panel(0, 850, 1024, 1024, 10, col=(58, 34, 24)); t.panel(0, 820, 1024, 850, 14, col=GOLD, refl=.8)
    for x in range(0, 1024, 256):
        for s in (0, 236): t.raise_(t.rect(x + s, 130, x + s + 20, 820, 0, 1), 14, 5); t.paint(t.rect(x + s, 130, x + s + 20, 820), GOLD, .95, .85)
        t.panel(x + 34, 160, x + 222, 800, 3, 40, col=(92, 30, 28))
        for k in range(4):  # Faecher
            for q in (0, 1): m = np.clip(t.circ(x + 128, 300 + k * 130, 74 - q * 26) - t.circ(x + 128, 300 + k * 130, 66 - q * 26), 0, 1) * t.rect(x + 40, 220 + k * 130, x + 216, 300 + k * 130); t.raise_(m, 4, 1); t.paint(m, GOLD, .95, .9)
        t.strip(x + 122, 180, x + 134, 210, GLB, 9); t.panel(x + 30, 880, x + 226, 1000, 4, 20, col=(80, 46, 30)); t.raise_(t.circ(x + 128, 65, 38, 1), 6, 4); t.raise_(t.circ(x + 128, 65, 22, 1), -5, 3)
    return t.finish(.25, .35, .2, scratch=.1, bare=(230, 190, 110))
@tex
def w_hex():  # gruene Waben
    t = Tex(512, 512, (24, 40, 26), 232); t.R[:] = .4; h = 256 / math.sqrt(3) * 1.0
    r = 128 * 2 / 3
    for i in range(-1, 5):
        for j in range(-1, 6):
            x, y = i * 128, j * (512 / 7 * 1.0) * 1.0 * (7 / 6) + (512 / 12 if i % 2 else 0); p = vieleck(x, y, 47, 6)
            m = t.poly(p); t.raise_(m, 3, 2)
            if (i * 5 + j * 3) % 4 != 1: linie(t, vieleck(x, y, 40, 6), 4, GRN, 4, True)
    return t.finish(.1, .3, .1, scratch=0)
@tex
def m_gold():
    t = Tex(256, 256, GOLD, 233); t.R[:] = .95; t.panel(0, 0, 256, 256, 1); return t.finish(.2, .35, .1, brushed=.12, scratch=.12, bare=(240, 200, 120))
@tex
def m_holz():
    t = Tex(256, 256, (70, 34, 20), 234); t.R[:] = .5; t.C *= (.75 + .6 * noise(512, 512, 14, 9, 4, .4, 14))[..., None]; return t.finish(.1, .2, 0, scratch=.06)
@tex
def m_leder_rot():
    t = Tex(256, 256, (110, 18, 26), 235); t.R[:] = .3
    for x in range(0, 256, 64):
        for y in range(0, 256, 64): t.raise_(t.poly(vieleck(x + 32, y + 32, 44, 4)), 5, 14); t.bolts([(x, y), (x + 32, y + 32)], 3)
    return t.finish(.1, .3, 0, scratch=.03)
@tex
def m_plane():  # Stoffplane
    t = Tex(256, 256, (40, 66, 92), 236); t.R[:] = .04; n = noise(512, 512, 50, 5, 3, .5, 4); t.H += n * 12; t.C *= (.7 + .5 * n)[..., None]; return t.finish(.1, 1, 1, scratch=.02)
@tex
def m_plane_rot():
    t = Tex(256, 256, (128, 44, 34), 237); t.R[:] = .04; n = noise(512, 512, 50, 6, 3, .5, 4); t.H += n * 12; t.C *= (.7 + .5 * n)[..., None]; return t.finish(.1, 1, 1, scratch=.02)
@tex
def m_filz():  # Spieltisch
    t = Tex(512, 512, (16, 74, 54), 238); t.R[:] = .02; ring(t, 256, 256, 200, 5, (220, 180, 90), 0); t.G[:] = 0
    for i in range(6): a = i * math.pi / 3; x, y = 256 + 150 * math.cos(a), 256 + 150 * math.sin(a); t.paint(np.clip(t.rect(x - 22, y - 30, x + 22, y + 30, 6) - t.rect(x - 19, y - 27, x + 19, y + 27, 6), 0, 1), (230, 190, 100))
    wort(t, 178, 236, 44, 'SABACC', (230, 190, 100), malen=True, breite=.5); return t.finish(0, .3, 0, scratch=0, grain=.12)
@tex
def m_chip():
    t = Tex(128, 128, (180, 40, 40), 239); [t.paint(t.rect(0, y, 128, y + 6), (240, 220, 180)) for y in range(8, 128, 22)]; return t.finish(.1, .2, 0, scratch=0)

# ---------- Boeden, Decken ----------
@tex
def f_gasse():  # nasse Platten mit Gitterrinne; der Spiegelanteil steckt im Alphakanal
    t = Tex(1024, 1024, (52, 50, 54), 241); t.R[:] = .35
    for i in range(4):
        for j in range(4):
            if i == 2: continue
            t.panel(i * 256, j * 256, i * 256 + 256, j * 256 + 256, 3 + (i * j) % 3, (i + j) % 2 * 14)
    t.panel(512, 0, 768, 1024, 1)
    for y in range(8, 1024, 32): t.raise_(t.rect(540, y, 740, y + 18, 4), 7, 3)
    t.paint(t.rect(530, 0, 750, 1024), (30, 30, 34), .7)
    t.finish(.6, 1, 0, grain=.1, rust=.35, light=1.1); n = noise(1024, 1024, 230, 77, 5); p = np.clip((n - .47) * 9, 0, 1)
    t.out = np.clip(t.out * (1 - p * .55)[..., None], 0, 255).astype(np.uint8); t.refl = np.clip(t.refl * .7 + p * 215, 0, 255).astype(np.uint8); return t
@tex
def f_dach():
    t = Tex(1024, 1024, (66, 60, 62), 242); t.P[:] = .6
    for (a, b, c, d) in ((0, 0, 512, 340), (512, 0, 1024, 512), (0, 340, 512, 1024), (512, 512, 780, 1024), (780, 512, 1024, 1024)): t.panel(a, b, c, d, 3 + (a + c) % 3); t.bolts([(a + 20, b + 20), (c - 20, b + 20), (a + 20, d - 20), (c - 20, d - 20)], 6)
    t.vent(570, 60, 960, 440, 12); t.panel(90, 480, 420, 880, 2, 30, col=(76, 68, 66)); wort(t, 130, 600, 130, 'LX', (170, 130, 60), malen=True, dick=.1); t.hazard(np.clip(t.rect(790, 522, 1014, 1014) - t.rect(812, 544, 992, 992), 0, 1), 24)
    t.finish(.8, 1, 0, rust=.5, grain=.09); n = noise(1024, 1024, 260, 78, 5); p = np.clip((n - .55) * 9, 0, 1); t.out = np.clip(t.out * (1 - p * .5)[..., None], 0, 255).astype(np.uint8); t.refl = np.clip(t.refl * .7 + p * 190, 0, 255).astype(np.uint8); return t
@tex
def f_casino():  # grosse Sechsecke, poliert (Vorlage: Saal mit Gleitern)
    t = Tex(1024, 1024, (150, 116, 80), 243); t.R[:] = .4
    for i in range(-1, 4):
        for j in range(-1, 4):
            x, y = i * 512 * .75 * 4 / 3 * .75 * 4 / 3, j * 512 + (256 if i % 2 else 0); p = vieleck(x, y, 296, 6)
            t.groove(p + [p[0]], 9, -5)
            if (i + j) % 2 == 0: q = vieleck(x, y, 180, 6); t.groove(q + [q[0]], 4, -2); t.paint(np.clip(t.poly(q) - t.poly(vieleck(x, y, 168, 6)), 0, 1), GOLD, .8, .9)
    return t.finish(.1, .5, 0, scratch=.06, grain=.06, bare=(210, 180, 140))
@tex
def f_teppich():
    t = Tex(512, 512, (140, 16, 24), 244); t.R[:] = .02
    for y in range(0, 512, 128):
        for x in range(0, 512, 128): t.paint(np.clip(t.poly(vieleck(x + 64, y + 64, 44, 4)) - t.poly(vieleck(x + 64, y + 64, 36, 4)), 0, 1), (196, 120, 50), .8); t.paint(t.circ(x + 64, y + 64, 8), (196, 140, 60), .9)
    return t.finish(0, .7, 0, scratch=0, grain=.14)
@tex
def f_cantina():
    t = Tex(512, 512, (92, 66, 50), 245)
    for i in range(4):
        for j in range(4): t.panel(i * 128 - (j % 2) * 64, j * 128, i * 128 + 128 - (j % 2) * 64, j * 128 + 128, 3); t.panel(448 + 0, j * 128, 512, j * 128 + 128, 3) if j % 2 else None
    return t.finish(.4, 1.1, 0, grain=.12, bare=(150, 120, 90))
@tex
def c_casino():
    t = Tex(512, 512, (52, 26, 20), 246); t.R[:] = .4
    for i in (0, 256):
        for j in (0, 256): t.panel(i, j, i + 256, j + 256, 9, col=GOLD, refl=.8); t.raise_(t.rect(i + 26, j + 26, i + 230, j + 230, 30), -14, 4); t.paint(t.rect(i + 26, j + 26, i + 230, j + 230, 30), (58, 22, 18)); t.glow(t.circ(i + 128, j + 128, 15), (255, 180, 90), 12)
    return t.finish(.2, .4, 0, scratch=.05, bare=(230, 190, 110))
@tex
def c_gasse():
    t = Tex(512, 512, (50, 46, 48), 247)
    for i in range(4): t.panel(i * 128, 0, i * 128 + 128, 512, 4); t.raise_(t.rect(i * 128 + 50, 0, i * 128 + 78, 512, 0, 1), 12, 6)
    t.vent(150, 160, 230, 350, 6); return t.finish(.7, 1.1, 0, rust=.7)

# ---------- Neonschilder (s_ = leuchtet selbst) ----------
def schild(name, w, h, fn, grund=(12, 10, 16)):
    def f():
        t = Tex(w, h, grund, 300 + len(name) * 7 + ord(name[-1])); t.P[:] = 0; fn(t); t.finish(0, .1, 0, scratch=0, grain=.02, light=.3)
        t.gl = np.clip(t.gl.astype(np.int16) + (t.out // 10), 0, 255).astype(np.uint8); return t
    f.__name__ = name; T[name] = f
def rahmen(t, col, r=10, w=6): linie(t, [(r, r), (t.w - r, r), (t.w - r, t.h - r), (r, t.h - r)], w, col, 5, True)

def _krone(t):  # Muenze der Hutten: die Marke der Karte
    for r, w in ((236, 9), (216, 4), (150, 4)): ring(t, 256, 256, r, w, GLB, 7)
    for i in range(24): a = i * math.pi / 12; linie(t, [(256 + 158 * math.cos(a), 256 + 158 * math.sin(a)), (256 + 206 * math.cos(a), 256 + 206 * math.sin(a))], 7, ORA, 4)
    linie(t, [(170, 320), (190, 220), (230, 280), (256, 180), (282, 280), (322, 220), (342, 320)], 13, GLB, 8, True); linie(t, [(170, 346), (342, 346)], 11, GLB, 8)
schild('s_krone', 512, 512, _krone)
def _casino(t): rahmen(t, GLB, 14, 7); rahmen(t, ROT, 30, 4); wort(t, 84, 74, 112, 'CASINO', GLB, dick=.13, halo=9, breite=.92)
schild('s_casino', 1024, 256, _casino, (40, 12, 10))
def _aubl(t): wort(t, 40, 48, 160, 'NAR SHADDA', (60, 120, 255), dick=.15, halo=12, breite=.43)
schild('s_blau_gross', 1024, 256, _aubl, (4, 6, 20))
def _pill(t):
    m = t.mask(lambda d: d.ellipse([12 * SS, 12 * SS, 500 * SS, 244 * SS], outline=255, width=9 * SS)); t.glow(m, LILA, 8, (230, 190, 255)); flaeche(t, t.mask(lambda d: d.ellipse([26 * SS, 26 * SS, 486 * SS, 230 * SS], fill=255)), (90, 20, 120), 0, .5); wort(t, 92, 84, 88, 'TWILEK', MAG, dick=.13, halo=8, breite=.46)
schild('s_lila', 512, 256, _pill)
def _hexe(t):
    for i in range(3): x = 128 + i * 128; linie(t, vieleck(x, 64, 52, 6), 9, ORA, 6, True); flaeche(t, t.poly(vieleck(x, 64, 38, 6)), (255, 170, 40), 5, .8); t.G *= (1 - t.poly(vieleck(x, 64, 14, 6)))[..., None]
schild('s_waben', 512, 128, _hexe)
def _hoch(col, grund, txt, k2):
    def f(t): flaeche(t, t.rect(8, 8, t.w - 8, t.h - 8, 14), grund, 0, .55); rahmen(t, col, 12, 6); wort(t, 38, 54, 62, txt, col, True, .17, 7, 1.42, breite=.84); [flaeche(t, t.rect(26, y, 102, y + 6), k2, 3, .9) for y in (30, 476)]
    return f
schild('s_hoch_gelb', 128, 512, _hoch(GLB, (120, 60, 6), 'RANKO', ORA), (40, 24, 4)); schild('s_hoch_cyan', 128, 512, _hoch(CYAN, (6, 50, 74), 'JUMA', WEISS), (4, 20, 30))
schild('s_hoch_rot', 128, 512, _hoch(ROT, (80, 6, 8), 'SPICE', ORA), (30, 4, 4)); schild('s_hoch_mag', 128, 512, _hoch(MAG, (76, 6, 60), 'NOX', LILA), (30, 4, 26))
def _gruen(t): flaeche(t, t.rect(6, 6, 506, 250, 10), (90, 220, 60), 0, .8); wort(t, 40, 70, 116, 'VERTO', (244, 255, 230), dick=.15, halo=4, breite=.54); rahmen(t, (220, 255, 200), 10, 5)
schild('s_gruen_lang', 512, 256, _gruen, (30, 80, 20))
def _teal(t): flaeche(t, t.rect(6, 6, 506, 250, 10), (20, 120, 120), 0, .7); ring(t, 92, 128, 58, 7, CYAN); ring(t, 92, 128, 30, 5, WEISS); wort(t, 180, 60, 60, 'OPTO', (190, 255, 250), halo=4); [flaeche(t, t.rect(184, y, 184 + w, y + 8), CYAN, 2, .9) for y, w in ((156, 270), (176, 200), (196, 240))]
schild('s_teal', 512, 256, _teal, (6, 40, 40))
def _drache(t):  # orangefarbene Reklame mit der Schlange
    flaeche(t, t.rect(8, 8, 504, 1016, 16), (255, 110, 14), 0, .85); q = [(130, 860), (330, 880), (410, 780), (330, 690), (180, 660), (120, 560), (190, 470), (330, 440), (390, 350), (320, 270), (200, 280)]
    s = [(q[int(i)][0] * (1 - i % 1) + q[min(int(i) + 1, 10)][0] * (i % 1), q[int(i)][1] * (1 - i % 1) + q[min(int(i) + 1, 10)][1] * (i % 1)) for i in np.linspace(0, 9.99, 90)]
    m = t.mask(lambda d: [d.ellipse([(x - 38 + i * .2) * SS, (y - 38 + i * .2) * SS, (x + 38 - i * .2) * SS, (y + 38 - i * .2) * SS], fill=255) for i, (x, y) in enumerate(s)]); t.glow(m, (255, 236, 90), 9, (255, 250, 190)); k = t.poly([(210, 230), (110, 250), (70, 300), (150, 310), (90, 350), (220, 340)]); t.glow(k, (255, 236, 90), 9, (255, 250, 190))
    wort(t, 74, 80, 100, 'KAJIDIC'[:4], (255, 240, 150), dick=.17, breite=.82); wort(t, 70, 930, 50, 'HUTTA', (255, 240, 150)); rahmen(t, ROT, 16, 8)
schild('s_drache', 512, 1024, _drache, (120, 40, 6))
def _emblem(t):
    flaeche(t, t.rect(6, 6, 506, 506, 10), (255, 80, 60), 0, .85); m = np.clip(t.circ(256, 240, 170) - t.circ(256, 240, 140), 0, 1); t.G *= (1 - m)[..., None]; flaeche(t, m, (110, 30, 210), 4, 1)
    for s in (-1, 1): k = t.poly([(256, 330), (256 + s * 40, 240), (256 + s * 110, 170), (256 + s * 70, 280)]); t.G *= (1 - k)[..., None]; flaeche(t, k, (110, 30, 210), 2, 1)
    k = t.circ(256, 176, 34); t.G *= (1 - k)[..., None]; flaeche(t, k, (110, 30, 210), 2, 1); wort(t, 96, 436, 46, 'BESADII', (255, 230, 200))
schild('s_emblem', 512, 512, _emblem, (120, 30, 20))
def _zeichen(t):
    flaeche(t, t.rect(6, 6, 506, 506, 10), (180, 255, 20), 0, .85)
    for a, b in (((70, 70), 'KA'), ((70, 270), 'RY')):
        m = t.mask(lambda d: None)
    m = np.zeros_like(t.H)
    tt = Tex(512, 512, (0, 0, 0), 1); m = np.maximum(wort(tt, 80, 80, 150, 'KA', WEISS, halo=0, breite=1, dick=.24), wort(tt, 80, 290, 150, 'RY', WEISS, halo=0, breite=1, dick=.24)); t.G *= (1 - m)[..., None]; flaeche(t, m, (230, 20, 160), 3, 1)
schild('s_zeichen', 512, 512, _zeichen, (70, 110, 6))
def _herz(t):  # Pod-Rennen heute
    flaeche(t, t.rect(6, 6, 1018, 506, 10), (40, 10, 70), 0, .8)
    for s in (0, 1): y = 170 + s * 90; k = t.poly([(560 + s * 30, y), (900 + s * 30, y - 30), (960 + s * 20, y), (900 + s * 30, y + 32)]); flaeche(t, k, (255, 150, 40), 5, 1); [linie(t, [(80, y + d), (540, y + d * .5)], 5, (CYAN, MAG)[s], 5) for d in (-20, 0, 20)]
    flaeche(t, t.mask(lambda d: d.ellipse([420 * SS, 330 * SS, 560 * SS, 390 * SS], fill=255)), (255, 220, 90), 6, 1); linie(t, [(490, 340), (640, 190)], 3, WEISS); linie(t, [(500, 340), (660, 270)], 3, WEISS); wort(t, 60, 400, 72, 'BOONTA', GLB); rahmen(t, MAG, 14, 7)
schild('s_rennen', 1024, 512, _herz)
def _klein(col, txt):
    def f(t): rahmen(t, col, 9, 5); wort(t, 34, 34, 58, txt, col, dick=.16, halo=6, breite=.62)
    return f
schild('s_cantina', 512, 128, _klein(ROT, 'ROTER RANKO'[:0] + 'CANTINA'), (30, 6, 6)); schild('s_hotel', 256, 128, _klein(CYAN, 'NOX')); schild('s_pfand', 256, 128, _klein(GRN, 'DEK')); schild('s_waffen', 256, 128, _klein(ORA, 'ARM')); schild('s_imbiss', 256, 128, _klein(GLB, 'NUNA'[:3]))
def _pfeil(t): linie(t, [(24, 64), (180, 64)], 12, MAG, 6); linie(t, [(140, 24), (228, 64), (140, 104)], 12, CYAN, 6)
schild('s_pfeil', 256, 128, _pfeil)
def _slot(seed):
    r = np.random.RandomState(seed); sy = 'KNOWXS'; f3 = (GLB, MAG, CYAN, GRN)
    def f(t):
        flaeche(t, t.rect(0, 0, 256, 256), (70, 20, 130), 0, .6)
        for i in range(3): flaeche(t, t.rect(22 + i * 74, 60, 86 + i * 74, 180, 8), (225, 215, 255), 0, .75); m = t.rect(22 + i * 74, 60, 86 + i * 74, 180, 8); t2 = Tex(256, 256, (0, 0, 0), 1); w = wort(t2, 36 + i * 74, 96, 46, sy[r.randint(6)], WEISS, halo=0, dick=.24, breite=.8); t.G *= (1 - w)[..., None]; flaeche(t, w, [(200, 30, 40), (120, 30, 200), (20, 120, 60)][r.randint(3)], 0, 1)
        linie(t, [(14, 120), (242, 120)], 3, ROT, 3); wort(t, 40, 14, 32, 'JACPOT'[:5], f3[seed % 4], halo=4); [flaeche(t, t.circ(40 + i * 44, 218, 12), f3[(i + seed) % 4], 4, 1) for i in range(5)]
    return f
for i in range(3): schild(f's_slot{i + 1}', 256, 256, _slot(i + 3))
def _tisch(t): ring(t, 128, 128, 110, 5, CYAN); ring(t, 128, 128, 70, 3, CYAN); wort(t, 74, 110, 36, 'ABN', CYAN, halo=4)
schild('s_holo_tisch', 256, 256, _tisch)
def _flut(t): flaeche(t, t.rect(0, 0, 256, 512), (30, 12, 8), 0, .3); [wort(t, 14, 20 + i * 48, 26, ''.join(np.random.RandomState(i).choice(list('ABCDEFGHIKLMNOP'), 9)), (ORA, GLB, ROT)[i % 3], halo=2, breite=.7) for i in range(10)]
schild('s_kurse', 256, 512, _flut)
def _haendler(t):   # Regal hinter der Theke: Glaeser, Teile, haengende Beutel vor warmem Licht
    r = np.random.RandomState(4); g = np.zeros_like(t.H); yy = np.mgrid[0:t.h * SS, 0:t.w * SS][0] / SS / t.h; t.G = (np.array((255, 160, 70), np.float32) * (.62 - .3 * yy)[..., None] * (.6 + .6 * noise(t.h * SS, t.w * SS, 90, 3, 3))[..., None]).astype(np.float32); t.paint(np.ones_like(t.H), (150, 90, 40))
    for y in (84, 168, 250):
        x = 8
        while x < 500:
            w, h, a = r.randint(12, 40), r.randint(26, 62), r.randint(4)
            m = t.rect(x, y - h, x + w, y, 5) if a < 2 else np.maximum(t.circ(x + w / 2, y - w / 2, w / 2), t.rect(x + w * .35, y - h, x + w * .65, y)); m = np.clip(m, 0, 1)
            if r.rand() < .22: c = [CYAN, GRN, MAG, ROT][r.randint(4)]; t.G = t.G * (1 - m)[..., None] + m[..., None] * np.array(c, np.float32) * .75; t.paint(m, c, .8)
            else: t.G *= (1 - m * .88)[..., None]; t.paint(m, (46, 28, 20), .95)
            x += w + r.randint(3, 16)
        m = t.rect(0, y, 512, y + 7); t.G *= (1 - m)[..., None]; t.paint(m, (40, 26, 18), 1)
    for x in range(30, 512, 74): m = np.maximum(t.rect(x, 0, x + 2, 20), t.circ(x + 1, 28, 9)); t.G *= (1 - m * .8)[..., None]
schild('s_auslage', 512, 256, _haendler)

# ---------- Aufkleber mit Durchsicht ----------
def aufkleber(name, w, h, fn):
    def f():
        t = Tex(w, h, (30, 28, 30), 401); m = np.clip(fn(t), 0, 1); t.finish(.1, .5, 0, scratch=0); n = noise(h * SS, w * SS, 30, 5, 4); t.alpha = t._down((m * np.clip((n - .22) * 5, 0, 1) * 235)[..., None])[..., 0]; return t
    f.__name__ = name; T[name] = f
def _graf(col, txt, k):
    def f(t):
        tt = Tex(t.w, t.h, (0, 0, 0), 1); a = wort(tt, 30, 50, 150, txt, WEISS, dick=.24, breite=k * .8, halo=0); b = wort(tt, 30, 50, 150, txt, WEISS, dick=.13, breite=k * .8, halo=0); t.paint(a, (16, 14, 18), 1); t.paint(b, col, 1); return a
    return f
aufkleber('z_graf1', 512, 256, _graf((60, 200, 190), 'XVN', .85)); aufkleber('z_graf2', 512, 256, _graf((220, 70, 140), 'KRW', .85)); aufkleber('z_graf3', 512, 256, _graf((226, 180, 60), 'HUT', .85))
def _plakat(col, txt, art):  # v2.70: keine Figuren mehr (Joel), Podrennen und ein Ringplanet
    d, h, hl = (34, 22, 26), (240, 214, 160), tuple(min(255, int(c * 1.45)) for c in col)
    def f(t):
        t.paint(t.rect(8, 8, 248, 248), col)
        if art:
            t.paint(t.circ(176, 82, 40), h); t.paint(t.rect(8, 168, 248, 176), d)
            for y in (112, 146): t.paint(t.poly([(24, y), (60, y - 13), (128, y - 11), (140, y), (128, y + 11), (60, y + 13)]), d); t.paint(t.rect(66, y - 4, 118, y + 4), (190, 70, 40))
            for y in (112, 146): t.paint(t.poly([(138, y - 1), (196, 128), (196, 131), (138, y + 2)]), d)
            t.paint(t.poly([(186, 128), (200, 114), (226, 118), (236, 134), (198, 142)]), d); [t.paint(t.rect(150 + i * 9, 184 + i * 5, 240, 186 + i * 5), hl) for i in range(3)]
        else:
            t.paint(t.circ(128, 104, 60), hl); t.paint(t.circ(128, 104, 46), d); t.paint(t.circ(114, 92, 34), (92, 60, 110))
            t.paint(t.poly([(22, 138), (128, 118), (234, 66), (232, 78), (130, 132), (26, 148)]), h); [t.paint(t.circ(x, y, 3), h) for x, y in ((40, 40), (70, 28), (214, 160), (200, 34), (228, 118), (34, 92))]
        wort(t, 40, 206, 28, txt, (240, 220, 180), malen=True); return t.rect(8, 8, 248, 248)
    return f
aufkleber('z_plakat1', 256, 256, _plakat((170, 120, 60), 'RENNE', True)); aufkleber('z_plakat2', 256, 256, _plakat((130, 50, 56), 'TANZ', False))

# ---------- Licht und Luft ----------
fx = A.fx; _c = A._c
def neu(n, w, h, fn): fx(n, w, h, fn); T[n] = A.T[n]
def _verkehr(y, x):
    r = np.random.RandomState(3); a = np.zeros((64, 1024, 3), np.float32)
    for _ in range(26):
        cx, cy, l = r.randint(1024), 14 + r.randint(36), r.randint(5, 16); c = [(255, 210, 150), (255, 70, 40), (190, 210, 255)][r.randint(3)]
        for i in range(l * 5): a[cy:cy + 2, (cx - i) % 1024] = np.maximum(a[cy:cy + 2, (cx - i) % 1024], np.array(c) * (.35 * (1 - i / l / 5))); 
        a[cy - 1:cy + 3, cx:cx + 5] = c
    from scipy.ndimage import gaussian_filter as g
    return np.maximum(a, g(a, (2.2, 2.2, 0), mode='wrap') * 1.7)
neu('x_verkehr', 1024, 64, _verkehr)
neu('x_streif', 128, 256, lambda y, x: _c(np.sin(np.pi * (x + .5) / 128) ** 2.2 * np.sin(np.pi * (y + .5) / 256) ** 1.1 * (.55 + .75 * noise(256, 128, 14, 4, 3, 3, .35)), (255, 255, 255)))  # Spiegelbild im nassen Boden
neu('x_kegel', 128, 512, lambda y, x: _c(np.exp(-((x - 63.5) / (5 + 40 * (1 - y / 511))) ** 2) * (y / 511) ** 1.5 * np.where((x < 3) | (x > 124), 0, 1), (255, 170, 120)))  # Suchscheinwerfer, unten hell
neu('x_dampf', 256, 256, lambda y, x: _c(np.clip(noise(256, 256, 70, 12, 5) - .3, 0, 1) * 1.5 * np.sin(np.pi * (x + .5) / 256) ** 1.5 * np.sin(np.pi * (y + .5) / 256), (200, 200, 210)))
def _neonspiegel(y, x):   # die Strasse von unten gesehen: farbige Flecken im Dunst
    r = np.random.RandomState(9); a = np.zeros((256, 256, 3), np.float32) + np.array((26, 12, 20))
    for i in range(34):
        c = np.array([MAG, CYAN, ORA, GLB, ROT, LILA, GRN, BLAU][r.randint(8)], np.float32); cx, cy, w, h = r.randint(256), r.randint(20, 236), r.uniform(3, 13), r.uniform(6, 30); dx = np.minimum(np.abs(x - cx), 256 - np.abs(x - cx)); a += (np.exp(-(dx / w) ** 2 - ((y - cy) / h) ** 2) * r.uniform(.35, .9))[..., None] * c
    return a
neu('x_neonspiegel', 256, 256, _neonspiegel)
neu('x_holofigur', 128, 128, lambda y, x: _c(.45 + .55 * (y % 8 < 4), (255, 255, 255)))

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
