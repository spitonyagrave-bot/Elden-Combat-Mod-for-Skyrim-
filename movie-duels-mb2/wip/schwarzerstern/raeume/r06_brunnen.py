# 6 DER BRUNNEN: octagonal well, apothem 960, z -832..1300; the whole north side is a window to the Maw
b.gruppe = 'brunnen'
A6, ZU, ZO, DW = 960, -832, 1300, 16
T8 = math.tan(math.radians(22.5)); HB = A6 * T8        # half side
if 'r03' not in da and not START: START = (0, -900, 40)
def okt(r): return [(r / math.cos(math.radians(22.5)) * math.cos(math.radians(22.5 + 45 * i)), r / math.cos(math.radians(22.5)) * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
RINGE = (640, 320, 0, -320)
ZX = (-232, -56, 120)    # cells of one diagonal wall start here, 112 wide
def seite(i): return b.an(0, 0, 0, 45 * i - 90)   # local frame: wall along x, outside is +y; i = 0 east, 2 north, 4 west, 6 south
# --- shell
b.prisma(okt(A6 + DW), ZU - 24, ZU, 'x_caulk', o='f_stein', detail=False); b.prisma(okt(A6 + DW), ZO, ZO + 24, 'x_caulk', u='c_dunkel', detail=False)
for i in range(8):
    with seite(i):
        q = (A6 + DW) * T8; loch = []
        if i % 2:
            loch = [(x, z, x + 112, z + 136) for z in RINGE for x in ZX]
        elif i == 2: loch = [(-HB + 40, -160, HB - 40, ZO), (-160, ZU, 160, ZU + 320)]
        elif i == 6: loch = [(-64, 0, 64, 128), (-96, ZU, 96, ZU + 176)]
        else: loch = [(-64, 0, 64, 128)]
        b.wand('y', A6, A6 + DW, -q, q, ZU, ZU + 384, 'x_caulk', loch, s='w_stein', o='f_stein', u='m_dunkel', w='m_dunkel', e='m_dunkel')
        b.wand('y', A6, A6 + DW, -q, q, ZU + 384, ZO, 'x_caulk', loch, s='w_schacht_a', o='m_dunkel', u='m_dunkel', w='m_dunkel', e='m_dunkel')
        # corner pillars
        b.kasten('w_schacht_b', HB - 34, A6 - 40, ZU + 384, HB + 34, A6 + 30, ZO, 14, gr=(80, 320)); b.kasten('w_saeule', HB - 46, A6 - 54, ZU, HB + 46, A6 + 40, ZU + 384, 18, gr=(100, 400))
        b.kasten('m_kante_bern', HB - 5, A6 - 43, -300, HB + 5, A6 - 40, ZO - 60, 0, gr=(10, 128))
        b.box(HB - 40, A6 - 46, ZU, HB + 40, A6 + 1, ZU + 384, 'x_clip')
        if i % 2:   # cells
            b.box(-300, A6 + DW + 150, -340, 300, A6 + DW + 166, 640 + 160, 'x_caulk', detail=False, s='w_zelle')
            for z in RINGE:
                b.box(-300, A6 + DW, z - 24, 300, A6 + DW + 150, z, 'x_caulk', detail=False, o='f_schacht'); b.box(-300, A6 + DW, z + 136, 300, A6 + DW + 150, z + 160, 'x_caulk', detail=False, u='c_dunkel')
                xs = [-300] + [v for x in ZX for v in (x, x + 112)] + [300]
                for a, c in zip(xs[::2], xs[1::2]): b.box(a, A6 + DW, z, c, A6 + DW + 150, z + 136, 'x_caulk', detail=False, w='w_zelle', e='w_zelle')
                for k, x in enumerate(ZX):
                    nr = (i // 2) * 12 + RINGE.index(z) * 3 + k; c = x + 56; offen = (i, z, k) in ((7, 0, 1), (3, 320, 0), (1, -320, 2), (5, 0, 2))
                    leer = nr % 5 == 0
                    b.kasten('m_kante', x - 8, A6 - 6, z, x, A6 + 20, z + 142, 2); b.kasten('m_kante', x + 112, A6 - 6, z, x + 120, A6 + 20, z + 142, 2); b.kasten('m_warn', x - 8, A6 - 6, z + 134, x + 120, A6 + 20, z + 144, 2, gr=(128, 16))
                    if z in (0, -320) or k == 1:
                        with b.an(x + 24, A6 + DW + 88, z, 90): pritsche(b, 0, 0)
                        b.kasten('m_dunkel', x + 74, A6 + DW + 128, z, x + 104, A6 + DW + 150, z + 18, 2)
                    if not offen:
                        with b.ent(classname='func_static' if z else 'func_usable', targetname='x_zelle%d_%d' % (i, k)) if z == 0 else b.ent(classname='func_static'):
                            b.box(x, A6 + 6, z, x + 112, A6 + 8, z + 136, 'x_nichts', s='x_feld_rot' if not leer else 'x_feld_blau', n='x_feld_rot' if not leer else 'x_feld_blau')
                            if z == 0: b.box(x, A6 + 4, z, x + 112, A6 + 10, z + 136, 'x_clip')
                        if z: b.box(x, A6 + 4, z, x + 112, A6 + 10, z + 136, 'x_clip')
                    b.kasten('l_rot' if not leer else 'l_kalt', c - 14, A6 - 8, z + 146, c + 14, A6 - 4, z + 150, .5)
                    b.licht((c, A6 + 110, z + 118), 85, (.75, .85, 1) if not leer else (.3, .5, 1))
                    if z in (0, 320): b.licht((c, A6 - 20, z + 30), 34, ROT if not leer else (.4, .65, 1))
        # walkways
        for z in RINGE:
            if i == 2 and z != 0: continue
            r0 = A6 - 128; poly = [(-r0 * T8, r0), (r0 * T8, r0), (HB, A6), (-HB, A6)]
            b.prisma(poly, z - 14, z, 'm_dunkel', o='f_schacht', u='c_dunkel')
            tor = i in (0, 4, 6) or i == 2
            g = [(-r0 * T8, r0 * T8)]
            if z == 0 and i % 2 == 0: g = [(-r0 * T8, -72), (72, r0 * T8)]
            for a, c in g: gelaender(b, (a, r0 + 5, z), (c, r0 + 5, z), grob=z != 0, feld=z == 0)
            b.kasten('m_warn', -r0 * T8, r0 - 3, z - 18, r0 * T8, r0 + 3, z + 2, 1, gr=(128, 20)); b.kasten('w_band', -r0 * T8 + 20, r0 + 8, z - 34, r0 * T8 - 20, r0 + 40, z - 14, 3, gr=(256, 24))
            for x in (-200, 200):   # brackets under the walkway
                p = [(r0 + 12, z - 16), (A6, z - 16), (A6, z - 96)]
                for s in (-5, 5): t = tuple((x + s, y, zz) for y, zz in p); b.tri('m_dunkel', t if s > 0 else (t[0], t[2], t[1]), ((0, 0), (1, 0), (1, 1)))
                b.quad('m_kante', (x + 5, r0 + 12, z - 16), (x - 5, r0 + 12, z - 16), (x - 5, A6, z - 96), (x + 5, A6, z - 96))
            if z >= 0: lampe(b, (-70, r0 + 70, z - 15), (70, r0 + 70, z - 15), 'l_kalt', 6, 4); b.licht((0, r0 + 60, z - 60), 260, KALT, S_NORM); b.licht((0, r0 + 60, z - 60), 120, ROT, S_ALARM)
        if i in (0, 4, 6):  # long vertical light strips beside the doors
            for x in (-150, 150):
                b.kasten('w_rippe', x - 22, A6 - 16, 336, x + 22, A6, 620, 5, gr=(64, 256)); b.quad('l_kalt', (x - 4, A6 - 17, 350), (x + 4, A6 - 17, 350), (x + 4, A6 - 17, 606), (x - 4, A6 - 17, 606)); b.quad('h_kalt', (x - 34, A6 - 18, 300), (x + 34, A6 - 18, 300), (x + 34, A6 - 18, 656), (x - 34, A6 - 18, 656), (0, 0, 1, 1), fein=999); b.licht((x, A6 - 60, 480), 320, KALT, S_NORM)
            banner(b, 0, A6 - 4, 300, 0, 110, 150, 'm_rot' if i != 6 else 'm_schwarz')
tuer(968, 0, 0, 90, 128, 128, 'x_ost'); tuer(-968, 0, 0, 90, 128, 128, 'x_west')
schild(b, 640, -640, 230, 225 - 180 - 90, 'z_nr1', 90) if False else None
# --- bridges and the platform in the middle, lift disc
PR, LR = 232, 104
P8 = okt(PR); L8 = okt(LR)
for i in range(8):
    j = (i + 1) % 8; b.prisma([L8[i], P8[i], P8[j], L8[j]], -22, 0, 'm_dunkel', o='f_schacht', u='c_dunkel')
    if i % 2 == 0: gelaender(b, (*np.array(P8[i]) * .985, 0), (*np.array(P8[j]) * .985, 0))
    b.quad('m_kante_bern', *[(*p, z) for p, z in ((P8[i], -14), (P8[j], -14), (P8[j], -8), (P8[i], -8))], gr=(128, 10)); b.quad('l_bern', *[(*(np.array(p) * k), .8) for p, k in ((L8[i], 1.02), (P8[i], 0), (P8[i], 0), (L8[j], 1.02))]) if False else b.quad('l_bern', (*np.array(L8[i]) * 1.02, .8), (*np.array(L8[i]) * 1.045, .8), (*np.array(L8[j]) * 1.045, .8), (*np.array(L8[j]) * 1.02, .8))
for i in (0, 2, 4, 6):
    with seite(i):
        b.box(-64, PR - 2, -14, 64, A6 - 126, 0, 'm_dunkel', o='f_loch', u='f_loch'); [b.box(min(s * 64, s * 72), PR - 2, -22, max(s * 64, s * 72), A6 - 126, 3, 'm_dunkel') for s in (-1, 1)]
        for s in (-1, 1): gelaender(b, (s * 68, PR - 4, 0), (s * 68, A6 - 124, 0)); b.kasten('m_kante_bern', s * 60 - 3, PR, 0, s * 60 + 3, A6 - 126, 2, 0, gr=(128, 8)); b.rohr('m_rohr', [(s * 40, PR, -30), (s * 40, A6 - 120, -30)], 9, 10, (128, 64))
        for y in (380, 640): b.licht((0, y, 30), 45, BERN)
# lift: a disc that sinks to the bottom
with b.ent(classname='func_door', targetname='x_lift', angle=-2, lip=-832 + 22, speed=120, wait=-1, dmg=0, spawnflags=32, soundset='medium_platform'):
    b.prisma(okt(LR - 2), -22, 0, 'm_dunkel', o='f_ring' if False else ('f_ring', 208, 208, 104, 104), u='c_dunkel')
b.gruppe = 'brunnen'
for i in range(8): b.licht((*np.array(P8[i]) * .8, 40), 40, BERN)
konsole(b, 0, 196, 0, 180, 84, ('s_alarm', 's_liste'), hoch=False, stark=50, licht='l_rot', farbe=(1, .5, .3)) if False else None
# guide rails of the lift down to the ruin, and the great machine above (hangs from the ceiling, looks like an iris)
for i in range(0, 8, 2):
    p = np.array(okt(LR + 14)[i]); b.rohr('m_stahl', [(*p, ZU), (*p, -22)], 6, 8, (64, 32)); 
    for z in range(ZU + 120, -60, 150): b.rohr('m_dunkel', [(*p, z), (*p, z + 14)], 11, 8, kappen=True)
with b.an(0, 0, 0):
    b.dreh('w_schacht_b', [(120, 760), (170, 800), (170, 1010), (230, 1060), (230, ZO)], 16, (160, 320)); b.dreh('m_kante', [(0, 742), (60, 742), (96, 752), (120, 760)], 16); b.dreh('l_energie', [(0, 738), (44, 738), (52, 744)], 16); b.dreh('m_kante_bern', [(171, 804), (174, 808), (174, 816), (171, 820)], 16, (128, 16)); b.dreh('w_band', [(236, 1070), (240, 1074), (240, 1130), (236, 1134)], 24, (256, 64))
    for i in range(8):
        a = math.radians(45 * i); c, s = math.cos(a), math.sin(a); b.rohr('m_rohr', [(150 * c, 150 * s, 830), (330 * c, 330 * s, 900), (420 * c, 420 * s, 1100), (440 * c, 440 * s, ZO)], 20, 12, (128, 64)); b.rohr('m_kabel', [(120 * c + 30 * s, 120 * s - 30 * c, 770), (260 * c + 80 * s, 260 * s - 80 * c, 740), (520 * c + 60 * s, 520 * s - 60 * c, 860), (820 * c, 820 * s, 1010), (950 * c, 950 * s, 1040)], 5, 6, (32, 16))
        with b.an(0, 0, 752, 45 * i): b.kasten('m_dunkel', 60, -10, -46, 118, 10, 12, 4); b.kasten('l_bern', 80, -11, -30, 108, 11, -27, 0)
strahl(b, (0, 0, 736), 46, (0, 0, 2), 150, 'x_strahl_warm', 4)
b.licht((0, 0, 650), 520, (1, .72, .42), ziel=(0, 0, 0), radius=260); b.licht((0, 0, 700), 260, (1, .72, .42)); b.licht((0, 0, 1000), 360, KALT, S_NORM); b.licht((0, 0, 900), 500, ROT, S_ALARM)
# hanging cables, two broken lamps
for a, e, d in (((-700, -500, 1290), (300, -760, 1290), 260), ((600, -600, 1290), (780, 380, 1290), 300), ((-760, 300, 1290), (-420, -700, 1290), 220), ((-60, -930, 640 - 34), (420, -800, 640 - 34), 70), ((-840, -100, 320 - 30), (-690, -560, 320 - 30), 80)): b.seil('m_kabel', a, e, d, 4, 14)
# --- energy field that catches everybody who falls
with b.ent(classname='func_usable', targetname='x_netz'): b.prisma(okt(A6 - 2), -472, -468, 'x_nichts', o='x_feld_gold', u='x_feld_gold')
for i in range(8):
    with seite(i): b.kasten('w_band', -HB + 40, A6 - 24, -492, HB - 40, A6, -448, 5, gr=(256, 44)); b.quad('l_energie', (-HB + 60, A6 - 25, -474), (HB - 60, A6 - 25, -474), (HB - 60, A6 - 25, -466), (-HB + 60, A6 - 25, -466)); b.licht((0, A6 - 120, -430), 120, (1, .6, .25))
# --- window: frame, ribs, glass
with seite(2):
    w0, w1, z0, z1 = -HB + 40, HB - 40, -160, ZO
    b.box(w0, A6 + 6, z0, w1, A6 + 8, z1, 'x_glas'); b.box(w0, A6 + 4, z0, w1, A6 + 10, z1, 'x_clip')
    for x in (w0, w0 + (w1 - w0) / 3, w0 + 2 * (w1 - w0) / 3, w1): b.kasten('w_rippe', x - 16, A6 - 12, z0, x + 16, A6 + 40, z1, 6, gr=(64, 256))
    for z in (z0, 420, 860): b.kasten('w_band', w0, A6 - 18, z - 20, w1, A6 + 44, z + 20, 6, gr=(256, 40))
    for s in (-1, 1): b.rohr('m_dunkel', [(s * (w1 - w0) / 6, A6 - 4, 420), (s * 20, A6 - 4, 860)], 9, 8); b.rohr('m_dunkel', [(s * (w1 - w0) / 6, A6 - 4, 860), (s * 330, A6 - 4, 420)], 9, 8)
# light of the glowing disc falls through the window
with seite(2):
    for x in (-220, 0, 220):
        b.licht((x, A6 + 60, 520), 900, (1, .70, .40), ziel=(x * .8, -300, -60), radius=520)
    for z in (120, 620, 1040): b.licht((0, A6 - 60, z), 300, (1, .70, .40))
b.licht((0, 0, 1180), 420, KALT, S_NORM)
for i in (1, 3, 5, 7):
    with seite(i): b.licht((0, 620, 980), 420, KALT, S_NORM); b.licht((0, 700, 500), 170, KALT, S_NORM); b.licht((0, 740, 160), 150, KALT, S_NORM); b.licht((0, 740, -160), 170, KALT, S_NORM)
# --- space outside, black rock all round the window
sx, sy0_, sy1_, sz0, sz1 = 2600, 1060, 4300, -1700, 2300
b.wand('y', sy0_ - 24, sy0_, -sx, sx, sz0, sz1, 'x_caulk', [(-HB + 40, -160, HB - 40, ZO), (-184, ZU - 24, 184, ZU + 344)], n='fels')
b.box(-HB, A6 + DW, -184, HB, sy0_, -160, 'x_caulk', o='w_schacht_b', detail=False); b.box(-HB, A6 + DW, ZO, HB, sy0_, ZO + 24, 'x_caulk', u='w_schacht_b', detail=False)
for s in (-1, 1): b.box(min(s * (HB - 40), s * HB), A6 + DW, -184, max(s * (HB - 40), s * HB), sy0_, ZO + 24, 'w_schacht_b', detail=False)
b.platte(-sx, sy0_, sx, sy1_, sz0 - 24, sz0, 'himmel', detail=False); b.platte(-sx, sy0_, sx, sy1_, sz1, sz1 + 24, 'himmel', detail=False)
for s in (-1, 1): b.box(min(s * sx, s * (sx + 24)), sy0_, sz0, max(s * sx, s * (sx + 24)), sy1_, sz1, 'himmel', detail=False)
b.box(-sx, sy1_, sz0, sx, sy1_ + 24, sz1, 'himmel', detail=False)
# =============== the bottom: an old temple the station was drilled into ===============
b.gruppe = 'grund'
with b.an(0, 0, ZU):
    for i in range(8):   # broken columns
        a = math.radians(22.5 + 45 * i); x, y = 560 * math.cos(a), 560 * math.sin(a); h = (330, 150, 300, 210, 330, 96, 330, 250)[i]
        b.dreh_ = 0
        with b.an(x, y, 0, 45 * i + 22.5):
            b.kasten('w_stein', -64, -64, 0, 64, 64, 26, 8, gr=(384, 384)); b.dreh('w_saeule', [(50, 26), (54, 34), (46, 46), (43, h)], 14, (201, 402)); b.dreh('w_stein', [(43, h), (20, h + 9), (0, h - 5)], 14, (300, 300)); b.box(-44, -44, 0, 44, 44, h, 'x_clip')
            if h < 320: 
                with b.an(80, 30, 26, 40, 90, 12): b.dreh('w_saeule', [(0, 0), (43, 0), (43, 120), (24, 132), (0, 126)], 12, (201, 402))
                b.box(70, -20, 0, 200, 110, 60, 'x_clip') if False else None
    # steps to a round dais under the lift
    for k in range(3): b.prisma(okt(300 - 44 * k), k * 10, k * 10 + 10, 'w_stein', o='f_stein') if k < 2 else None
    for i in range(8):
        a = math.radians(45 * i); b.licht((420 * math.cos(a), 420 * math.sin(a), 60), 130, (.35, .85, .8) if i % 2 else BERN)
    for i in range(18):    # rubble
        a, r = R.uniform(0, 6.28), R.uniform(640, 880); s = R.uniform(10, 40)
        with b.an(r * math.cos(a), r * math.sin(a), -4, R.uniform(0, 360), R.uniform(-25, 25), R.uniform(-25, 25)): b.kasten('w_stein', -s, -s * .7, 0, s, s * .7, s * 1.1, s * .2, gr=(300, 300))
    for i in range(14):    # kyber grows through the cracks
        a = R.uniform(0, 6.28); r = R.uniform(700, 900); x, y = r * math.cos(a), r * math.sin(a)
        for k in range(4): kristall(b, x + R.uniform(-16, 16), y + R.uniform(-16, 16), -2, R.uniform(18, 60), R.uniform(4, 9), R.uniform(0, 360), R.uniform(5, 35))
        if i % 2: b.licht((x * .95, y * .95, 40), 70, (.4, .9, .95))
b.licht((0, 0, ZU + 260), 420, (1, .62, .3)); b.licht((0, 700, ZU + 200), 170, (.4, .75, .9)); b.licht((0, -700, ZU + 200), 130, BERN)
with b.ent(classname='func_static') if False else b.an(): b.box(-900, -900, ZU, 900, 900, ZU + 90, 'x_nebel_tief') if False else None
