# all textures of the map. python3 textures.py OUTDIR [name ...]
import sys, os
from multiprocessing import Pool
from texlib import *

T = {}
def tex(f):
    T[f.__name__] = f
    return f

WHITE, ICE, RED, AMBER, TEAL = (236, 242, 255), (150, 200, 255), (255, 46, 28), (255, 168, 66), (90, 235, 215)
STEEL, DARK, LIGHT, BLACK = (118, 122, 130), (62, 65, 72), (158, 162, 168), (34, 35, 40)

# ---------------- hangar: heavy, painted, used ----------------
@tex
def w_hangar_a():
    t = Tex(1024, 1024, (104, 110, 120), 11)
    t.P[:] = 1
    t.panel(0, 0, 640, 300, 5, (0, 40, 0, 0)); t.panel(640, 0, 1024, 300, 3)
    t.panel(0, 300, 300, 760, 3); t.panel(300, 300, 1024, 560, 5, (0, 0, 60, 0)); t.panel(300, 560, 700, 760, 3); t.panel(700, 560, 1024, 760, 4)
    t.panel(0, 760, 1024, 1024, 7, 0)
    t.panel(40, 340, 260, 720, 2, 18, col=(84, 90, 100)); t.vent(70, 380, 230, 520, 8)
    t.bolts([(70, 560), (230, 560), (70, 690), (230, 690)], 5)
    t.panel(690, 50, 980, 250, -3, 14, col=(76, 81, 90)); t.vent(720, 80, 950, 130, 3)
    t.writing(724, 160, 9, 26, (196, 200, 206), 3)
    t.paint(t.rect(0, 612, 700, 646), (150, 44, 34), 0.92, 0.1, 1)
    t.writing(330, 590, 6, 0.1, (0, 0, 0), 1)
    t.hazard(t.rect(0, 985, 1024, 1018), 26)
    t.bolts([(20 + i * 98.4, 785) for i in range(11)] + [(20 + i * 98.4, 965) for i in range(11)], 6)
    t.panel(60, 815, 480, 940, 3, 12, col=(92, 97, 106)); t.panel(540, 815, 960, 940, 3, 12, col=(92, 97, 106))
    t.writing(60, 70, 4, 64, (182, 186, 194), 8, 0.7)
    t.groove([(330, 430), (620, 430), (660, 470), (990, 470)], 4)
    t.strip(728, 640, 996, 654, AMBER, 7)
    return t.finish(0.8, 0.6, 0.55)

@tex
def w_hangar_b():
    t = Tex(1024, 1024, (96, 102, 112), 12)
    t.P[:] = 1
    for i, (a, b) in enumerate([(0, 170), (170, 512), (512, 682), (682, 1024)]):
        t.panel(a, 0, b, 1024, 8 if i % 2 == 0 else 1)
    for x in (0, 512):
        t.panel(x + 30, 40, x + 140, 470, 3, 14, col=(78, 82, 92)); t.panel(x + 30, 520, x + 140, 984, 3, 14, col=(78, 82, 92))
        t.bolts([(x + 18, y) for y in range(30, 1024, 80)] + [(x + 152, y) for y in range(30, 1024, 80)], 5)
    for y in (0, 340, 680):
        t.panel(190, y + 20, 492, y + 320, 4, (30, 0, 30, 0)); t.panel(702, y + 20, 1004, y + 320, 4, (0, 30, 0, 30))
    t.vent(220, 400, 460, 620, 9); t.vent(730, 60, 976, 280, 9)
    t.panel(740, 740, 970, 960, -4, 20, col=(52, 55, 62))
    for i in range(5):
        t.raise_(t.rect(760 + i * 42, 760, 784 + i * 42, 940, 0, 3), 7, 3)
    t.writing(222, 80, 5, 40, (188, 192, 198), 20, .8); t.paint(t.rect(212, 140, 470, 150), (150, 44, 34), .9, .1, 1)
    t.groove([(222, 720), (340, 720), (380, 760), (460, 760)], 5); t.groove([(222, 740), (330, 740), (370, 780), (460, 780)], 5)
    return t.finish(0.75, 0.65, 0.6)

@tex
def w_rippe():  # beam, 256 wide
    t = Tex(256, 1024, (58, 61, 68), 13); t.P[:] = 1
    t.panel(0, 0, 256, 1024, 2, 0, 0); t.raise_(t.rect(56, 0, 200, 1024, 0), 9, 5)
    for y in range(0, 1024, 256):
        t.panel(72, y + 14, 184, y + 242, 3, 20, col=(74, 78, 86)); t.bolts([(28, y + 32), (28, y + 224), (228, y + 32), (228, y + 224)], 7)
        t.raise_(t.mask(lambda d, y=y: [d.ellipse([(128 - r) * SS, (y + 128 - r) * SS, (128 + r) * SS, (y + 128 + r) * SS], fill=v) for r, v in ((34, 255), (22, 60), (12, 200))], 1.5), -6, 2)
    return t.finish(0.8, 0.55, 0.4)

# ---------------- corridors: cold, smooth, imperial ----------------
@tex
def w_gang_a():
    t = Tex(1024, 512, (104, 109, 118), 21); t.P[:] = 1; t.R[:] = .35
    t.panel(0, 0, 1024, 96, 6); t.panel(0, 96, 1024, 400, 2); t.panel(0, 400, 1024, 512, 7, col=(58, 61, 68))
    for i, x in enumerate((0, 256, 512, 768)):
        t.panel(x + 14, 112, x + 242, 384, 4, 26)
        if i in (0, 2):
            for k in range(3):
                t.strip(x + 62 + k * 52, 150, x + 78 + k * 52, 346, WHITE, 8)
        elif i == 1:
            t.panel(x + 40, 140, x + 216, 356, -4, 16, col=(70, 74, 82)); t.vent(x + 58, 160, x + 198, 250, 5)
            t.writing(x + 58, 280, 6, 22, (170, 176, 186), 4); t.bolts([(x + 62, 334), (x + 194, 334)], 5)
        else:
            t.groove([(x + 40, 170), (x + 120, 170), (x + 160, 210), (x + 160, 384)], 4); t.groove([(x + 40, 190), (x + 110, 190), (x + 140, 220), (x + 140, 384)], 4)
            t.panel(x + 180, 150, x + 226, 240, 3, 8, col=(60, 63, 70)); t.glow(t.rect(x + 190, 162, x + 216, 170, 2), RED, 3); t.glow(t.rect(x + 190, 180, x + 208, 188, 2), AMBER, 3)
    for x in range(0, 1024, 128):
        t.panel(x + 8, 30, x + 120, 76, 2, 8, col=(110, 115, 124)); t.panel(x + 8, 424, x + 120, 492, 2, 12, col=(66, 69, 77))
    return t.finish(0.5, 0.38, 0.3, scratch=.2)

@tex
def w_gang_b():
    t = Tex(512, 512, (98, 103, 112), 22); t.P[:] = 1; t.R[:] = .35
    t.panel(0, 0, 512, 96, 6); t.panel(0, 400, 512, 512, 7, col=(84, 88, 96))
    t.panel(0, 96, 330, 400, 3, (0, 70, 0, 0)); t.panel(330, 96, 512, 400, 2)
    t.panel(24, 124, 230, 250, -3, 12, col=(104, 109, 118)); t.panel(24, 270, 306, 376, 3, 18)
    t.panel(352, 124, 490, 376, -5, 22, col=(56, 59, 66)); t.vent(372, 146, 470, 354, 11)
    t.writing(44, 150, 5, 30, (196, 60, 44), 14, .9); t.paint(t.rect(44, 196, 208, 204), (196, 60, 44), .9)
    for x in range(0, 512, 128):
        t.panel(x + 8, 30, x + 120, 76, 2, 8, col=(110, 115, 124)); t.panel(x + 8, 424, x + 120, 492, 2, 12, col=(66, 69, 77))
    t.bolts([(40, 290), (290, 290), (40, 356), (290, 356)], 5)
    return t.finish(0.55, 0.42, 0.4)

# ---------------- the well: black steel ----------------
@tex
def w_schacht_a():
    t = Tex(1024, 1024, (66, 70, 80), 31); t.P[:] = .6; t.R[:] = .4
    t.panel(0, 0, 1024, 200, 8, col=(54, 57, 66)); t.panel(0, 200, 360, 700, 4, (0, 60, 60, 0)); t.panel(360, 200, 1024, 430, 5, (50, 0, 0, 0)); t.panel(360, 430, 690, 700, 3); t.panel(690, 430, 1024, 700, 5, (0, 0, 0, 40)); t.panel(0, 700, 1024, 1024, 7, col=(58, 61, 70))
    for x in range(0, 1024, 256):
        t.panel(x + 16, 40, x + 240, 160, 3, 26, col=(70, 74, 84)); t.raise_(t.rect(x + 40, 740, x + 216, 984, 30, 1), 5, 4); t.vent(x + 70, 780, x + 186, 944, 6)
    t.panel(40, 250, 300, 640, -5, 30, col=(40, 42, 49)); t.vent(64, 280, 276, 460, 7)
    t.raise_(t.circ(170, 550, 62, 1), 7, 4); t.raise_(t.circ(170, 550, 38, 1), -9, 3); t.raise_(t.circ(170, 550, 16, 1), 7, 3)
    t.groove([(400, 260), (760, 260), (800, 300), (980, 300)], 6, -4); t.groove([(400, 290), (740, 290), (790, 340), (980, 340)], 6, -4); t.groove([(400, 320), (720, 320), (780, 380), (980, 380)], 6, -4)
    t.writing(396, 480, 3, 92, (150, 154, 164), 40, .55)
    t.panel(720, 470, 990, 660, 3, 20, col=(76, 80, 90)); t.bolts([(740, 490), (970, 490), (740, 640), (970, 640)], 6)
    t.strip(760, 556, 950, 566, RED, 6)
    return t.finish(0.7, 0.5, 0.6, tint=(1.0, 1.0, 1.04))

@tex
def w_schacht_b():
    t = Tex(512, 1024, (60, 64, 73), 32); t.P[:] = .6; t.R[:] = .4
    for y, h in ((0, 128), (128, 384), (512, 128), (640, 384)):
        t.panel(0, y, 512, y + h, 9 if h == 128 else 2)
        if h == 128:
            for x in range(0, 512, 64): t.bolts([(x + 32, y + 24), (x + 32, y + 104)], 6); t.panel(x + 8, y + 42, x + 56, y + 86, 3, 8, col=(74, 78, 88))
        else:
            for k in range(4): t.raise_(t.rect(24 + k * 122, y + 24, 122 + k * 122, y + h - 24, 26, 1), 6, 4)
            for k in range(4): t.raise_(t.rect(48 + k * 122, y + 60, 98 + k * 122, y + h - 60, 14, 1), -8, 3)
    return t.finish(0.7, 0.5, 0.65)

@tex
def w_zelle():  # inside of a cell: scratched, somebody counted days
    t = Tex(512, 512, (92, 95, 100), 33); t.P[:] = 1
    t.panel(0, 0, 256, 512, 2); t.panel(256, 0, 512, 512, 2); t.panel(0, 440, 512, 512, 5, col=(66, 68, 74))
    r = np.random.RandomState(5)
    def tally(d):
        for g in range(11):
            x0, y0 = 40 + (g % 4) * 52, 170 + (g // 4) * 46
            n = 5 if g < 10 else 3
            for i in range(min(n, 4)):
                d.line([((x0 + i * 8 + r.rand() * 3) * SS, y0 * SS), ((x0 + i * 8 + r.rand() * 3) * SS, (y0 + 30 + r.rand() * 5) * SS)], fill=230, width=3)
            if n == 5: d.line([((x0 - 5) * SS, (y0 + 26) * SS), ((x0 + 31) * SS, (y0 + 6) * SS)], fill=230, width=3)
    m = t.mask(tally); t.raise_(m, -2, .8).paint(m, (180, 182, 186), .85, None, 0)
    t.bolts([(20, 20), (236, 20), (276, 20), (492, 20), (20, 420), (236, 420), (276, 420), (492, 420)], 5)
    return t.finish(0.9, 0.9, 0.9, rust=.25)

# ---------------- archive: bronze on black ----------------
@tex
def w_archiv():
    t = Tex(512, 1024, (46, 42, 42), 41); t.P[:] = .7; t.R[:] = .55
    BR = (148, 112, 66)
    t.panel(0, 0, 512, 1024, 2, 0, 0); t.panel(0, 0, 512, 90, 8, col=(60, 52, 46)); t.panel(0, 880, 512, 1024, 8, col=(38, 35, 36))
    for x in (0, 256):
        t.panel(x + 20, 120, x + 236, 850, 5, 60, col=(52, 47, 47)); t.panel(x + 44, 160, x + 212, 810, -4, 48, col=(34, 31, 33), refl=.7)
        ring = np.clip(t.rect(x + 34, 146, x + 222, 824, 56) - t.rect(x + 39, 151, x + 217, 819, 54), 0, 1); t.raise_(ring, 2, 1).paint(ring, BR, 1, .8, 0)
    t.paint(t.rect(0, 74, 512, 82), BR, 1, .8, 0); t.paint(t.rect(0, 890, 512, 898), BR, 1, .8, 0)
    for x in range(0, 512, 64): t.raise_(t.poly([(x + 32, 16), (x + 52, 38), (x + 32, 60), (x + 12, 38)], .5), 3, 2)
    return t.finish(0.35, 0.3, 0.15, scratch=.12, bare=(176, 140, 90))

# ---------------- laboratory: clinical, tired ----------------
@tex
def w_labor():
    t = Tex(1024, 512, (176, 184, 184), 51); t.P[:] = 1; t.R[:] = .4
    t.panel(0, 0, 1024, 80, 5, col=(150, 160, 162)); t.panel(0, 380, 1024, 512, 6, col=(104, 116, 118))
    for i, x in enumerate(range(0, 1024, 256)):
        t.panel(x, 80, x + 256, 380, 3, (0, 26, 0, 0))
        if i == 1: t.panel(x + 34, 116, x + 222, 344, -5, 18, col=(70, 82, 84)); t.vent(x + 52, 136, x + 204, 324, 10)
        if i == 3:
            t.panel(x + 40, 130, x + 214, 330, 3, 14, col=(140, 150, 152)); t.strip(x + 62, 156, x + 192, 166, TEAL, 6); t.writing(x + 62, 190, 6, 18, (60, 70, 72), 7); t.bolts([(x + 60, 310), (x + 194, 310)], 5)
    t.paint(t.rect(0, 352, 1024, 364), (190, 60, 44), .85, .2, 1)
    for x in range(0, 1024, 128): t.panel(x + 8, 400, x + 120, 492, 2, 16, col=(92, 103, 105))
    return t.finish(0.55, 0.62, 0.75, rust=.12)

# ---------------- the eye: obsidian and gold ----------------
@tex
def w_auge():
    t = Tex(1024, 1024, (40, 38, 44), 61); t.P[:] = .3; t.R[:] = .7
    G = (196, 150, 74)
    t.panel(0, 0, 1024, 1024, 2, 0, 0)
    for i in range(4):
        x = i * 256
        t.raise_(t.poly([(x + 20, 0), (x + 236, 0), (x + 236, 560), (x + 128, 700), (x + 20, 560)], 1), 6, 6)
        t.raise_(t.poly([(x + 56, 0), (x + 200, 0), (x + 200, 530), (x + 128, 624), (x + 56, 530)], 1), -4, 5)
        t.raise_(t.poly([(x - 98, 1024), (x - 98, 640), (x, 500), (x + 98, 640), (x + 98, 1024)], 1), 5, 6)
        ln = t.mask(lambda d, x=x: d.line([((x + 38) * SS, 0), ((x + 38) * SS, 545 * SS), ((x + 128) * SS, 662 * SS), ((x + 218) * SS, 545 * SS), ((x + 218) * SS, 0)], fill=255, width=5 * SS, joint='curve'))
        t.raise_(ln, 1.5, .8).paint(ln, G, 1, .9, 0)
        t.glow(t.rect(x + 124, 90, x + 132, 470, 3), AMBER, 5)
    t.raise_(t.poly([(926, 1024), (926, 640), (1024, 500), (1024, 1024)], 1), 5, 6)
    for y in (760, 900): t.groove([(0, y), (1024, y)], 4, -3)
    t.paint(t.rect(0, 830, 1024, 836), G, 1, .9, 0)
    return t.finish(0.35, 0.28, 0.1, scratch=.1, bare=(170, 140, 90))

# ---------------- floors ----------------
@tex
def f_hangar():
    t = Tex(1024, 1024, (92, 96, 104), 71); t.P[:] = 1; t.R[:] = .3
    for y in range(0, 1024, 256):
        for x in range(0, 1024, 512):
            o = 256 if (y // 256) % 2 else 0
            t.panel((x + o) % 1024, y, (x + o) % 1024 + 512, y + 256, 2.5, 0, 3) if (x + o) % 1024 + 512 <= 1024 else (t.panel(768, y, 1024, y + 256, 2.5, 0, 3), t.panel(0, y, 256, y + 256, 2.5, 0, 3))
    t.bolts([(x, y) for x in range(24, 1024, 122) for y in (22, 490, 534, 1002)], 5, 1)
    t.vent(560, 40, 740, 216, 8); t.panel(300, 560, 470, 730, -3, 24, col=(66, 69, 76)); t.raise_(t.circ(385, 645, 46, 1), 4, 3)
    return t.finish(0.9, 0.75, 0, scratch=.6, light=.6)

@tex
def f_hangar_linie():
    t = Tex(512, 512, (92, 96, 104), 72); t.P[:] = 1; t.R[:] = .3
    t.panel(0, 0, 512, 256, 2.5, 0, 3); t.panel(0, 256, 512, 512, 2.5, 0, 3)
    t.paint(t.rect(0, 190, 512, 322), (30, 31, 34), .85, .2, 1); t.hazard(t.rect(0, 206, 512, 306), 48)
    t.bolts([(x, y) for x in range(24, 512, 116) for y in (22, 490)], 5, 1)
    return t.finish(1.3, 0.75, 0, scratch=.8, light=.6)

@tex
def f_gang():
    t = Tex(512, 512, (52, 54, 61), 73); t.P[:] = .5; t.R[:] = .75
    for y in (0, 256):
        for x in (0, 256): t.panel(x, y, x + 256, y + 256, 2, 10, 2)
    t.raise_(t.rect(232, 232, 280, 280, 14, .5), 3, 2)
    return t.finish(0.5, 0.45, 0, scratch=.5, light=.5, grain=.03)

@tex
def f_gitter():  # solid grate look (dark below)
    t = Tex(256, 256, (12, 12, 14), 74); t.R[:] = .1
    for i in range(8):
        t.raise_(t.rect(0, i * 32 + 11, 256, i * 32 + 21), 9, 1.5).paint(t.rect(0, i * 32 + 10, 256, i * 32 + 22), (104, 108, 116), 1, .4, .5)
    for i in range(4):
        t.raise_(t.rect(i * 64 + 27, 0, i * 64 + 37, 256), 6, 1.5).paint(t.rect(i * 64 + 26, 0, i * 64 + 38, 256), (88, 92, 100), 1, .4, .5)
    return t.finish(0.8, 0.4, 0, scratch=.3)

@tex
def f_schacht():
    t = Tex(512, 512, (70, 74, 83), 75); t.P[:] = .4; t.R[:] = .4
    t.panel(0, 0, 512, 512, 2, 0, 3)
    def tread(d):
        for j in range(16):
            for i in range(16):
                x, y = i * 32 + 16, j * 32 + 16; s = 1 if (i + j) % 2 else -1
                d.line([((x - 8) * SS, (y - 8 * s) * SS), ((x + 8) * SS, (y + 8 * s) * SS)], fill=255, width=5 * SS)
    m = t.mask(tread) * t.rect(20, 20, 492, 492, 20); t.raise_(m, 3, 1.5)
    t.bolts([(12, 12), (500, 12), (12, 500), (500, 500), (256, 12), (256, 500)], 5, 1)
    return t.finish(0.9, 0.6, 0, scratch=.4, light=.8)

@tex
def f_labor():
    t = Tex(512, 512, (150, 158, 158), 76); t.P[:] = 1; t.R[:] = .55
    for y in range(0, 512, 128):
        for x in range(0, 512, 128): t.panel(x, y, x + 128, y + 128, 1.5, 0, 1.5)
    t.raise_(t.circ(256, 256, 44, .5), -4, 2); t.paint(t.circ(256, 256, 40), (40, 44, 46), .9)
    for i in range(5): t.raise_(t.rect(226, 226 + i * 13, 286, 232 + i * 13), 4, 1)
    r = np.random.RandomState(4)
    s = t.mask(lambda d: [d.line([(256 * SS, 256 * SS), ((256 + np.cos(a) * l) * SS, (256 + np.sin(a) * l) * SS)], fill=150, width=int(8 * SS * r.rand()) + 3) for a, l in zip(r.rand(9) * 6.28, 70 + r.rand(9) * 130)], 7)
    t.paint(s, (74, 58, 46), .5)
    return t.finish(0.4, 0.75, 0, scratch=.35, light=.5)

@tex
def f_archiv():
    t = Tex(512, 512, (40, 37, 39), 77); t.P[:] = .3; t.R[:] = .85
    for y in (0, 256):
        for x in (0, 256):
            t.panel(x, y, x + 256, y + 256, 1.5, 0, 1.5); m = np.clip(t.rect(x + 18, y + 18, x + 238, y + 238, 40) - t.rect(x + 22, y + 22, x + 234, y + 234, 38), 0, 1); t.paint(m, (150, 114, 66), 1, .9, 0)
    t.paint(t.poly([(256, 226), (286, 256), (256, 286), (226, 256)]), (150, 114, 66), 1, .9, 0)
    return t.finish(0.3, 0.3, 0, scratch=.25, light=.4, grain=.03)

@tex
def f_auge():
    t = Tex(512, 512, (34, 32, 38), 78); t.P[:] = .2; t.R[:] = .9
    t.panel(0, 0, 512, 512, 1.5, 0, 1.5)
    for a in ((0, 0, 512, 512), (0, 512, 512, 0)): t.groove([a[:2], a[2:]], 3, -2)
    m = np.clip(t.circ(256, 256, 150) - t.circ(256, 256, 144), 0, 1); t.paint(m, (190, 146, 74), 1, .9, 0)
    return t.finish(0.3, 0.3, 0, scratch=.3, light=.4, grain=.03)

@tex
def f_ring():  # radial inlay of the arena, clamped
    t = Tex(1024, 1024, (34, 32, 38), 79); t.P[:] = .2; t.R[:] = .9; G = (196, 150, 74)
    for r in (500, 470, 330, 322, 150, 90): 
        m = np.clip(t.circ(512, 512, r) - t.circ(512, 512, r - (6 if r > 100 else 12)), 0, 1); t.raise_(m, 1, .6).paint(m, G, 1, .9, 0)
    for i in range(24):
        a = i * np.pi / 12; c, s = np.cos(a), np.sin(a); r0, r1 = (336, 466) if i % 2 else (156, 466)
        t.groove([(512 + c * r0, 512 + s * r0), (512 + c * r1, 512 + s * r1)], 3, -2)
        if i % 2 == 0:
            p = [(512 + c * 460, 512 + s * 460), (512 + np.cos(a + .05) * 400, 512 + np.sin(a + .05) * 400), (512 + c * 345, 512 + s * 345), (512 + np.cos(a - .05) * 400, 512 + np.sin(a - .05) * 400)]
            t.raise_(t.poly(p, .5), 2, 1).paint(t.poly(p), G, .9, .9, 0)
    for i in range(12):
        a = i * np.pi / 6 + .26; t.writing(512 + np.cos(a) * 240 - 18, 512 + np.sin(a) * 240 - 14, 2, 28, G, 60 + i, .9)
    return t.finish(0.3, 0.25, 0, scratch=.3, light=.4, grain=.03)

# ---------------- ceilings ----------------
@tex
def c_gang():
    t = Tex(512, 512, (74, 78, 86), 81); t.P[:] = .6
    t.panel(0, 0, 512, 160, 6); t.panel(0, 160, 512, 352, 1, col=(44, 46, 52)); t.panel(0, 352, 512, 512, 6)
    t.strip(40, 236, 472, 276, WHITE, 14)
    for x in range(0, 512, 128): t.vent(x + 16, 30, x + 112, 130, 5); t.panel(x + 12, 376, x + 116, 488, 2, 16)
    return t.finish(0.5, 0.5, 0)

@tex
def c_dunkel():
    t = Tex(512, 512, (48, 50, 56), 82); t.P[:] = .5
    for y in (0, 256):
        for x in (0, 256): t.panel(x, y, x + 256, y + 256, 4, 0, 3); t.raise_(t.rect(x + 40, y + 40, x + 216, y + 216, 34, 1), -7, 5)
    t.vent(60, 60, 196, 196, 6); t.vent(316, 316, 452, 452, 6, False)
    return t.finish(0.6, 0.6, 0.2)

# ---------------- plain metals for models and trims ----------------
def plain(name, col, seed, refl=.35, **k):
    def f():
        t = Tex(256, 256, col, seed); t.P[:] = 1; t.R[:] = refl
        return t.finish(**k)
    f.__name__ = name; T[name] = f
plain('m_stahl', (122, 126, 134), 91, .45, wear=.5, dirt=.4, brushed=.25)
plain('m_dunkel', (56, 58, 65), 92, .4, wear=.7, dirt=.4)
plain('m_schwarz', (27, 27, 31), 93, .5, wear=.5, dirt=.2)
plain('m_hell', (170, 174, 180), 94, .35, wear=.5, dirt=.35)
plain('m_bronze', (150, 112, 64), 95, .8, wear=.3, dirt=.45, bare=(200, 160, 100), brushed=.2)
plain('m_rot', (140, 36, 28), 96, .3, wear=1.0, dirt=.45)
plain('m_gelb', (196, 148, 34), 97, .3, wear=1.0, dirt=.5)
plain('m_leder', (66, 46, 36), 98, .15, wear=.2, dirt=.6, scratch=.4, bare=(110, 86, 70))
plain('m_stoff', (92, 84, 74), 99, .02, wear=0, dirt=.7, scratch=.05, grain=.16)
plain('m_gruen', (74, 86, 70), 100, .25, wear=1.0, dirt=.55)

@tex
def m_kante():  # trim with an edge every 64
    t = Tex(512, 64, (88, 92, 100), 101); t.P[:] = .6; t.R[:] = .45
    t.raise_(t.rect(0, 6, 512, 58), 4, 3)
    for x in range(0, 512, 128): t.groove([(x + 2, 0), (x + 2, 64)], 3); t.bolts([(x + 24, 32), (x + 108, 32)], 5)
    return t.finish(0.9, 0.5, 0)

@tex
def m_kante_licht():
    t = Tex(512, 64, (60, 62, 69), 102); t.P[:] = .6
    t.raise_(t.rect(0, 4, 512, 60), 3, 2); t.strip(0, 27, 512, 37, WHITE, 6)
    return t.finish(0.6, 0.4, 0)

@tex
def m_kante_rot():
    t = Tex(512, 64, (44, 45, 51), 103); t.P[:] = .6
    t.raise_(t.rect(0, 4, 512, 60), 3, 2); t.strip(0, 28, 512, 36, RED, 7, (255, 120, 90))
    return t.finish(0.6, 0.4, 0)

@tex
def m_warn():
    t = Tex(512, 64, (60, 60, 60), 104); t.P[:] = 1
    t.raise_(t.rect(0, 3, 512, 61), 3, 2); t.hazard(t.rect(0, 5, 512, 59), 32)
    return t.finish(1.4, 0.6, 0)

@tex
def m_rohr():
    t = Tex(256, 256, (104, 108, 114), 105); t.P[:] = 1; t.R[:] = .5
    for x in (0, 128): t.raise_(t.rect(x, 0, x + 26, 256), 5, 2).paint(t.rect(x, 0, x + 26, 256), (74, 77, 84), .9); t.bolts([(x + 13, y) for y in range(16, 256, 32)], 4)
    t.paint(t.rect(60, 0, 78, 256), (150, 44, 34), .9, .3, 1)
    return t.finish(0.8, 0.6, 0.3)

@tex
def m_kabel():
    t = Tex(64, 64, (30, 30, 33), 106)
    for y in range(0, 64, 8): t.raise_(t.rect(0, y + 1, 64, y + 6), 2, 1)
    return t.finish(0.3, 0.3, 0)

# ---------------- doors ----------------
@tex
def t_tuer():
    t = Tex(512, 512, (112, 117, 126), 111); t.P[:] = 1; t.R[:] = .4
    t.panel(0, 0, 256, 512, 3); t.panel(256, 0, 512, 512, 3)
    for x, s in ((0, 1), (256, 0)):
        t.panel(x + 24, 36, x + 232, 200, 4, 30); t.panel(x + 24, 312, x + 232, 476, 4, 30); t.panel(x + 24, 216, x + 232, 296, -4, 14, col=(54, 57, 64))
        for k in range(3): t.raise_(t.rect(x + 44 + k * 62, 232, x + 92 + k * 62, 280, 10, .5), 5, 2)
    t.writing(56, 90, 2, 60, (188, 60, 44), 30, .9); t.hazard(t.rect(236, 0, 276, 512), 26); t.groove([(256, 0), (256, 512)], 4, -6)
    return t.finish(0.9, 0.5, 0.4)

@tex
def t_tor():
    t = Tex(1024, 1024, (90, 95, 104), 112); t.P[:] = 1; t.R[:] = .35
    for y in range(0, 1024, 256):
        t.panel(0, y, 1024, y + 256, 8, 0, 5)
        for x in range(0, 1024, 256): t.panel(x + 18, y + 28, x + 238, y + 228, 4, 34, col=(78, 82, 91) if (x // 256 + y // 256) % 2 else (96, 101, 110)); t.bolts([(x + 8, y + 24), (x + 8, y + 232)], 6)
    t.writing(300, 330, 3, 150, (188, 192, 200), 47, .75); t.hazard(t.rect(0, 960, 1024, 1016), 40)
    return t.finish(1.0, 0.6, 0.6)

# ---------------- crates, consoles, screens ----------------
@tex
def p_kiste():
    t = Tex(512, 512, (84, 92, 86), 121); t.P[:] = 1
    t.panel(0, 0, 512, 512, 3, 0, 0); t.panel(0, 0, 512, 70, 6); t.panel(0, 442, 512, 512, 6); t.panel(0, 70, 70, 442, 6); t.panel(442, 70, 512, 442, 6)
    t.panel(90, 90, 422, 422, 2, 40, col=(98, 107, 100)); t.vent(130, 300, 382, 390, 4); t.writing(130, 130, 5, 44, (206, 206, 196), 50); t.paint(t.rect(130, 200, 382, 214), (190, 120, 30), .9)
    t.writing(130, 236, 10, 20, (206, 206, 196), 52); t.bolts([(35, 35), (477, 35), (35, 477), (477, 477), (256, 35), (256, 477)], 9)
    return t.finish(1.1, 0.7, 0.5)

@tex
def p_kiste_rot():
    t = Tex(512, 512, (52, 50, 54), 122); t.P[:] = 1
    t.panel(0, 0, 512, 512, 3, 0, 0)
    for y in (0, 171, 342): t.panel(10, y + 10, 502, y + 161, 5, 24)
    t.paint(t.rect(30, 192, 482, 320, 18), (138, 34, 28), .95, .3, 1); t.writing(60, 216, 6, 60, (226, 220, 214), 56)
    t.strip(60, 80, 150, 92, RED, 5); t.vent(300, 40, 470, 130, 4); t.bolts([(40, 380), (472, 380), (40, 470), (472, 470)], 8)
    return t.finish(0.9, 0.6, 0.4)

@tex
def p_konsole():
    t = Tex(512, 256, (46, 48, 54), 123); t.P[:] = .5; t.R[:] = .4
    t.panel(0, 0, 512, 256, 3)
    r = np.random.RandomState(9)
    for bx in range(4):
        x0 = 12 + bx * 124; t.panel(x0, 14, x0 + 116, 242, -3, 8, col=(30, 31, 36))
        k = bx % 3
        for j in range(7):
            for i in range(4):
                x, y = x0 + 12 + i * 25, 28 + j * 29; c = [WHITE, RED, AMBER, ICE, (60, 62, 70), (60, 62, 70), (90, 92, 100)][r.randint(7)]
                m = t.rect(x, y, x + 18, y + (18 if k else 10), 2)
                t.raise_(m, 3, 1); t.glow(m, c, 1.5, c) if max(c) > 200 else t.paint(m, c)
    return t.finish(0.4, 0.3, 0)

def screen(name, seed, col, draw):
    def f():
        t = Tex(256, 256, (10, 12, 16), seed); t.R[:] = .5
        c = np.array(col)
        t.G[:] = c * .07
        for y in range(0, 256, 32): t.G = np.maximum(t.G, t.rect(0, y, 256, y + 1)[..., None] * c * .22)
        for x in range(0, 256, 32): t.G = np.maximum(t.G, t.rect(x, 0, x + 1, 256)[..., None] * c * .22)
        draw(t, c)
        t.finish(0, 0, 0, scratch=0, grain=0, light=0)
        fr = np.array(t.gl, np.float32); fr[::4] *= .72; t.gl = fr.astype(np.uint8); t.out = (fr * .5).astype(np.uint8)
        return t
    f.__name__ = name; T[name] = f

def _karte(t, c):
    for r in (100, 70, 40): t.glow(np.clip(t.circ(128, 120, r) - t.circ(128, 120, r - 2), 0, 1), c, 1, c)
    t.glow(t.circ(128, 120, 16), (0, 0, 0), 0, (0, 0, 0)); t.G *= (1 - t.circ(128, 120, 15))[..., None]
    t.glow(t.circ(196, 92, 6), RED, 4, RED); t.writing(14, 232, 12, 12, c, 5, glow=True)
def _puls(t, c):
    for k in range(3):
        xs = np.arange(0, 257, 2); y = 50 + k * 68
        v = [y - 34 * np.exp(-((x % 64 - 30) / 3.) ** 2) + 14 * np.exp(-((x % 64 - 37) / 3.) ** 2) if k < 2 else y for x in xs]
        t.glow(t.mask(lambda d: d.line([(a * SS, b * SS) for a, b in zip(xs, v)], fill=255, width=3 * SS)), c if k < 2 else RED, 1.5, c)
        t.writing(8, y + 14, 6, 10, c if k < 2 else RED, k + 6, glow=True)
def _liste(t, c):
    r = np.random.RandomState(3)
    for j in range(13): t.writing(12, 12 + j * 18, r.randint(8, 20), 10, RED if j in (4, 9) else c, j + 20, glow=True)
def _grund(t, c):
    t.glow(np.clip(t.circ(128, 110, 80) - t.circ(128, 110, 77), 0, 1), c, 1, c)
    for i in range(12):
        a = i * np.pi / 6; x, y = 128 + 94 * np.cos(a), 110 + 94 * np.sin(a); t.glow(t.rect(x - 8, y - 8, x + 8, y + 8), RED if i in (2, 3, 7) else c, 1, c)
    t.glow(t.rect(124, 110, 132, 230), c, 1, c); t.writing(14, 236, 10, 12, c, 15, glow=True)
screen('s_karte', 131, ICE, _karte); screen('s_puls', 132, TEAL, _puls); screen('s_liste', 133, (255, 140, 70), _liste); screen('s_grund', 134, ICE, _grund); screen('s_alarm', 135, RED, lambda t, c: (t.glow(np.clip(t.poly([(128, 30), (226, 200), (30, 200)]) - t.poly([(128, 62), (198, 186), (58, 186)]), 0, 1), c, 3, c), t.glow(t.rect(122, 96, 134, 150), c, 2, c), t.glow(t.rect(122, 160, 134, 172), c, 2, c), t.writing(40, 220, 10, 16, c, 2, glow=True)))

@tex
def p_kokon():  # transport pod for prisoners
    t = Tex(256, 512, (58, 60, 67), 141); t.P[:] = .8; t.R[:] = .45
    t.panel(0, 0, 256, 512, 4, 30); t.panel(34, 40, 222, 300, -5, 50, col=(24, 26, 31), refl=.9); t.panel(34, 330, 222, 480, 4, 20)
    t.strip(60, 352, 196, 360, ICE, 5); t.writing(60, 384, 5, 24, (190, 194, 200), 61); t.vent(60, 430, 196, 466, 2)
    for y in (90, 180, 260): t.raise_(t.rect(0, y, 256, y + 16), 5, 2).paint(t.rect(0, y, 256, y + 16), (66, 46, 36), 1, .1, 0)
    return t.finish(0.7, 0.5, 0.3)

@tex
def p_spind():
    t = Tex(256, 512, (96, 101, 109), 142); t.P[:] = 1
    t.panel(0, 0, 128, 512, 4); t.panel(128, 0, 256, 512, 4)
    for x in (0, 128): t.vent(x + 28, 40, x + 100, 100, 4); t.writing(x + 34, 130, 3, 18, (30, 32, 36), 70 + x); t.panel(x + 96, 230, x + 112, 290, 4, 4, col=(40, 42, 48)); t.vent(x + 28, 420, x + 100, 480, 4)
    return t.finish(0.9, 0.5, 0.4)

@tex
def fels():
    t = Tex(1024, 1024, (74, 68, 66), 151); t.R[:] = .03
    H, W = t.H.shape
    a = noise(H, W, 420, 1, 6); b = noise(H, W, 130, 2, 5); r = 1 - np.abs(b * 2 - 1); st = noise(H, W, 60, 3, 4, 3, .5)
    t.H = a * 60 + r * 26 + np.floor(st * 6) * 4 + noise(H, W, 14, 4, 3) * 5
    t.C *= (0.72 + 0.5 * a + .15 * (st - .5))[..., None]
    return t.finish(0.1, 0.35, 0, scratch=0, light=1.2, grain=.1)

# ---------------- signs with alpha ----------------
def decal(name, w, h, seed, fn):
    def f():
        t = Tex(w, h, (200, 200, 200), seed); fn(t); t.finish(0, 0, 0, scratch=0, grain=0, light=0)
        n = noise(h, w, 24, seed, 5); a = 1 - np.abs(np.asarray(t.out, np.float32).mean(2) - 200) / 200
        t.alpha = (np.clip(t._down((t.A * 255)[..., None])[..., 0] * np.clip((n - .22) * 5, 0, 1), 0, 255)).astype(np.uint8); return t
    f.__name__ = name; T[name] = f

def _rad(t):  # cog of six
    m = t.circ(256, 256, 230) - t.circ(256, 256, 196)
    for i in range(6):
        a = i * np.pi / 3; c, s = np.cos(a), np.sin(a); q = lambda r, o: (256 + c * r - s * o, 256 + s * r + c * o)
        m = np.maximum(m, t.poly([q(60, -22), q(200, -48), q(200, 48), q(60, 22)]))
    m = np.clip(m - t.circ(256, 256, 52), 0, 1); t.A = np.clip(m, 0, 1); t.C[:] = (196, 200, 208)
decal('z_rad', 512, 512, 161, _rad)
def _nr(k):
    def f(t):
        t.C[:] = (200, 204, 210); t.A = np.zeros_like(t.H); keep = t.C.copy()
        t.writing(20, 20, 2, 86, (255, 0, 0), 200 + k); t.A = np.clip(np.abs(t.C - keep).max(2) / 90, 0, 1); t.C[:] = (204, 208, 214) if k != 0 else (210, 60, 44)
    return f
for k in range(4): decal('z_nr%d' % k, 128, 128, 170 + k, _nr(k))


# ---------------- after Joel's reference pictures (23.12.): machine band, hole plate, amber floor edge, green screens ----------------
@tex
def w_band():  # machinery between two mouldings
    t = Tex(1024, 256, (46, 48, 54), 23); t.P[:] = .5; t.R[:] = .4
    t.raise_(t.rect(0, 0, 1024, 28), 9, 2); t.raise_(t.rect(0, 228, 1024, 256), 9, 2)
    r = np.random.RandomState(12); x = 6
    while x < 1010:
        w = min(int(r.choice((48, 70, 96, 130))), 1018 - x)
        if w < 30: break
        k = r.randint(5); c = [(70, 73, 81), (84, 86, 92), (58, 60, 67), (92, 84, 74)][r.randint(4)]
        if k == 0:
            for j in range(4): m = t.rect(x, 40 + j * 46, x + w - 4, 72 + j * 46, 10, .5); t.raise_(m, 9, 6).paint(m, c)
        elif k == 1:
            m = t.rect(x, 38, x + w - 4, 218, 16); t.raise_(m, 5, 3).paint(m, c); t.vent(x + 12, 60, x + w - 16, 150, 6); t.bolts([(x + 12, 200), (x + w - 16, 200)], 5)
        elif k == 2:
            for j in range(max(2, w // 24)): m = t.rect(x + j * 24, 34, x + j * 24 + 16, 224, 0, .5); t.raise_(m, 9, 7).paint(m, c)
            m = t.rect(x, 110, x + w - 6, 140, 4); t.raise_(m, 6, 2).paint(m, (40, 42, 47))
        elif k == 3:
            q = min(w * .42, 60); m = t.circ(x + w / 2, 128, q, .5); t.raise_(m, 8, 4).paint(m, c); t.raise_(t.circ(x + w / 2, 128, q * .62, .5), -7, 3); m = t.circ(x + w / 2, 128, q * .3, .5); t.raise_(m, 7, 2).paint(m, (150, 112, 64))
        else:
            m = t.rect(x, 60, x + w - 4, 196, (30, 6, 30, 6)); t.raise_(m, 6, 3).paint(m, c); t.glow(t.rect(x + 14, 84, x + 26, 92, 1), RED, 3, RED); t.groove([(x + 10, 130), (x + w - 16, 130)], 4); t.groove([(x + 10, 146), (x + w - 16, 146)], 4)
        x += w + 4
    return t.finish(0.9, 0.8, 0.4)

@tex
def f_loch():  # walkway plate with six-sided holes (alpha)
    t = Tex(256, 256, (92, 95, 102), 24); t.P[:] = .5; t.R[:] = .4
    m = np.zeros_like(t.H)
    for j in range(8):
        for i in range(-1, 9):
            x, y = i * 32 + (16 if j % 2 else 0) + 8, j * 32 + 16
            m = np.maximum(m, t.poly([(x + 11.5 * np.cos(a), y + 13 * np.sin(a)) for a in np.arange(6) * np.pi / 3 + np.pi / 6]))
    t.raise_(m, -5, 2); t.finish(1.0, 0.7, 0, scratch=.5)
    t.alpha = 255 - t._down((m * 255)[..., None])[..., 0]; return t

@tex
def m_kante_bern():
    t = Tex(512, 64, (52, 50, 50), 107); t.P[:] = .6
    t.raise_(t.rect(0, 4, 512, 60), 3, 2); t.strip(0, 22, 512, 42, AMBER, 9, (255, 214, 150))
    return t.finish(0.6, 0.5, 0)

GREEN = (92, 240, 120)
screen('s_gruen1', 136, GREEN, _grund); screen('s_gruen2', 137, GREEN, _liste); screen('s_gruen3', 138, GREEN, _puls)

# ---------------- the old place below the station: stone, older than the Empire ----------------
def _bloecke(t, reihen, seed, off):
    r = np.random.RandomState(seed); h = t.h / reihen
    for j in range(reihen):
        xs = [0]; 
        while xs[-1] < t.w: xs.append(xs[-1] + r.choice((.8, 1, 1.4)) * off)
        xs = [x * t.w / xs[-1] for x in xs]
        for a, b in zip(xs, xs[1:]): m = t.panel(a, j * h, b, (j + 1) * h, 6 + r.rand() * 4, [int(x) for x in r.randint(0, 9, 4)], 2.5, bevel=5)

def _verwittern(t, seed, tief=1.0):
    H, W = t.H.shape; n = noise(H, W, 200, seed, 6); c = noise(H, W, 70, seed + 1, 5)
    t.H += (n - .5) * 9 * tief + (noise(H, W, 16, seed + 2, 4) - .5) * 5 * tief
    riss = np.clip(1 - np.abs(c - .5) * 90, 0, 1) * np.clip((n - .5) * 5, 0, 1); t.H -= riss * 5
    t.C *= (0.8 + .45 * n)[..., None]; t.C *= 1 - riss[..., None] * .6

@tex
def w_stein():
    t = Tex(1024, 1024, (128, 118, 104), 171); t.R[:] = .06
    _bloecke(t, 4, 3, 300); _verwittern(t, 40)
    fr = t.rect(0, 440, 1024, 584); t.H -= fr * 5
    for i in range(8):  # carved frieze: rings and rays
        x = 64 + i * 128
        t.raise_(np.clip(t.circ(x, 512, 50) - t.circ(x, 512, 40), 0, 1), 6, 2); t.raise_(t.circ(x, 512, 20, 1), 6, 4)
        for k in range(8):
            a = k * np.pi / 4; t.groove([(x + 24 * np.cos(a), 512 + 24 * np.sin(a)), (x + 36 * np.cos(a), 512 + 36 * np.sin(a))], 4, -3)
    return t.finish(0.15, 0.8, 0.7, scratch=.03, light=1.1, grain=.09, bare=(176, 166, 148))

@tex
def w_saeule():
    t = Tex(512, 1024, (146, 134, 116), 172); t.R[:] = .08
    for i in range(8): t.raise_(t.rect(i * 64 + 8, 60, i * 64 + 56, 964, 20, 2), -7, 7)
    for y in (0, 984): t.raise_(t.rect(0, y, 512, y + 40), 8, 4)
    _verwittern(t, 50); return t.finish(0.15, 0.7, 0.8, scratch=.03, light=1.1, grain=.09, bare=(190, 178, 158))

@tex
def f_stein():
    t = Tex(1024, 1024, (108, 100, 90), 173); t.R[:] = .22
    _bloecke(t, 4, 7, 256); _verwittern(t, 60, .7); return t.finish(0.2, 0.9, 0, scratch=.15, light=.9, grain=.07, bare=(160, 150, 134))

@tex
def g_gitter():  # lattice window, alpha
    t = Tex(512, 512, (42, 34, 28), 174); t.R[:] = .2
    m = np.zeros_like(t.H)
    def bar(p, w=16):
        return t.mask(lambda d: d.line([(x * SS, y * SS) for x, y in p], fill=255, width=w * SS))
    for ox in (0, 256):
        for oy in (0, 256):
            q = lambda *p: [(ox + a, oy + b) for a, b in p]
            for p in (q((0, 0), (256, 0)), q((0, 0), (0, 256)), q((60, 0), (60, 100), (0, 100)), q((196, 0), (196, 60), (256, 60)), q((0, 196), (100, 196), (100, 256)), q((256, 156), (156, 156), (156, 256)), q((60, 60), (128, 60), (128, 128), (60, 128), (60, 60)), q((128, 100), (196, 100), (196, 156)), q((60, 128), (60, 196)), q((196, 200), (256, 200))):
                m = np.maximum(m, bar(p))
    for p in (((512, 0), (512, 512)), ((0, 512), (512, 512))): m = np.maximum(m, bar(p))
    t.raise_(m, 6, 3); t.finish(0.6, 0.4, 0, scratch=.1, bare=(110, 92, 72)); t.alpha = t._down((m * 255)[..., None])[..., 0]; return t

# ---------------- light and air (additive pictures, black = nothing) ----------------
def fx(name, w, h, fn):
    def f():
        class R: pass
        r = R(); a = np.clip(fn(*np.mgrid[0:h, 0:w].astype(np.float32)), 0, 255).astype(np.uint8); r.out = a; r.refl = a.max(2); r.gl = np.zeros((2, 2, 3), np.uint8); return r
    f.__name__ = name; T[name] = f
_c = lambda m, c: m[..., None] * np.array(c, np.float32)
fx('x_strahl', 128, 256, lambda y, x: _c(np.sin(np.pi * (x + .5) / 128) ** 2 * (1 - y / 255) ** 1.6, (120, 130, 150)))
fx('x_strahl_warm', 128, 256, lambda y, x: _c(np.sin(np.pi * (x + .5) / 128) ** 2 * (1 - y / 255) ** 1.3, (150, 92, 40)))
fx('x_schein', 128, 128, lambda y, x: _c(np.clip(1 - np.hypot(x - 63.5, y - 63.5) / 63, 0, 1) ** 2.2, (255, 255, 255)))
def _feld(y, x):  # thin lines and soft wisps, not a wall
    n = np.abs(noise(256, 256, 80, 11, 5) - .5)
    return _c(.05 + .16 * np.clip(1 - n * 9, 0, 1) ** 2 + .11 * (y % 8 < 2) + .10 * noise(256, 256, 50, 5, 3) ** 2 + .25 * (y % 128 < 2), (255, 255, 255))
fx('x_feld', 256, 256, _feld)
fx('x_dunst', 256, 256, lambda y, x: _c(np.clip(noise(256, 256, 120, 8, 5) - .35, 0, 1) * 1.3, (120, 120, 120)))
fx('x_energie', 256, 256, lambda y, x: _c(np.clip(1 - np.abs(noise(256, 256, 90, 9, 5) - .5) * 14, 0, 1) ** 1.5, (255, 190, 110)))
fx('x_staub', 256, 256, lambda y, x: _c(np.where(np.random.RandomState(6).rand(256, 256) > .9985, 200, 0), (.8, .75, .65)))
def _env(y, x):
    n = noise(256, 256, 90, 7, 4); b = np.exp(-((y - 60) / 16) ** 2) * 150 + np.exp(-((y - 150) / 40) ** 2) * 60
    return _c((b * (0.5 + n) + 26 + 50 * n) / 255, (225, 235, 255))
fx('x_spiegel', 256, 256, _env)
fx('x_spiegel_warm', 256, 256, lambda y, x: _env(y, x) * np.array((1.15, .82, .52), np.float32))

@tex
def m_kyber():
    t = Tex(128, 256, (210, 225, 235), 181); t.R[:] = .9
    for a, b, d in ((0, 40, 0), (40, 84, 12), (84, 128, 4)): t.panel(a, 0, b, 256, d, 0, 0)
    t.G[:] = (70, 80, 96); t.finish(.2, 0, 0, scratch=.1); return t

def save(n, out):
    t = T[n]()
    al = getattr(t, 'alpha', None)
    Image.fromarray(np.dstack([t.out, al if al is not None else t.refl])).save(f'{out}/{n}.tga', compression='tga_rle')
    if t.gl.max() > 8:
        Image.fromarray(t.gl).save(f'{out}/{n}_g.jpg', quality=90)
    return n

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    names = sys.argv[2:] or list(T)
    with Pool(4) as p:
        for n in p.starmap(save, [(n, out) for n in names], chunksize=1): print(n, end=' ', flush=True)
