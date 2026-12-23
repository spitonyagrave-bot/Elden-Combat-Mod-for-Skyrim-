# 11 VORHALLE x -160..160, y 1000..1712 and DAS AUGE: round hall, centre (0, 2400), radius 640, z -832..-200
b.gruppe = 'vorhalle'
Z, CY, RA = -832, 2400, 640; HULL = 'w_schacht_a'
if 'r06' not in da and not START: START = (0, 1060, Z + 40)
def ring_(r, n=16, o=0): return [(r / math.cos(math.pi / n) * math.cos(math.pi / n * (2 * i + 1) + o), r / math.cos(math.pi / n) * math.sin(math.pi / n * (2 * i + 1) + o)) for i in range(n)]
huelle(-160, 1000, 160, 1712, Z, Z + 320, 'f_stein', 'c_dunkel', 'w_stein', loch={'s': [(-160, Z, 160, Z + 320)], 'n': [(-128, Z, 128, Z + 224)]}, aus=HULL)
for i, y in enumerate(range(1070, 1700, 150)):    # colonnade, half stone half station
    for s in (-1, 1):
        with b.an(s * 118, y, Z): b.kasten('w_stein', -34, -34, 0, 34, 34, 18, 6, gr=(384, 384)); b.dreh('w_saeule', [(28, 18), (30, 24), (25, 34), (24, 250), (32, 268), (32, 320)], 14, (201, 402)); b.box(-26, -26, 0, 26, 26, 320, 'x_clip'); b.dreh('m_bronze', [(26.5, 120), (26.5, 130)], 14, (64, 32))
        b.kasten('l_bern', s * 92 - 2, y - 12, Z + 18.5, s * 92 + 2, y + 12, Z + 21, 0); b.licht((s * 80, y, Z + 40), 75, BERN)
    if i < 4: b.kasten('w_rippe', -160, y + 62, Z + 292, 160, y + 88, Z + 320, 5, gr=(200, 64)); b.licht((0, y + 75, Z + 230), 80, KALT, S_NORM); b.licht((0, y + 75, Z + 230), 110, ROT, S_ALARM)
for s in (-1, 1): b.rohr('m_rohr', [(s * 60, 1000, Z + 300), (s * 60, 1712, Z + 300)], 12, 10, (128, 64)); b.kasten('m_kante_bern', s * 66 - 4, 1000, Z, s * 66 + 4, 1712, Z + 1.5, 0, gr=(128, 8))
for s in (-1, 1):   # two guards of stone
    with b.an(s * 100, 1640, Z, s * 90 + 180): b.kasten('w_stein', -26, -26, 0, 26, 26, 30, 4, gr=(300, 300)); b.dreh('w_stein', [(24, 30), (26, 40), (17, 86), (20, 116), (22, 132), (10, 142)], 12, (300, 300)); b.dreh('w_stein', [(10, 140), (15, 148), (15, 164), (9, 176), (0, 180)], 12, (300, 300)); b.quad('l_bern', (-6, -15.4, 157), (6, -15.4, 157), (6, -15.4, 159), (-6, -15.4, 159)); clip(b, -26, -26, 0, 26, 26, 180)
tuer(0, 1734, Z, 0, 256, 204, 'x_auge', 't_tor', 24, 'huge_door', 110, 30)
# ---------- shell of the hall
b.gruppe = 'auge'
PIT, DZ, DICK = -1180, -200, 40
with b.an(0, CY, 0):
    b.prisma(ring_(RA + DICK), PIT - 40, PIT, HULL, o='x_energie_boden', u=HULL, detail=False); b.prisma(ring_(RA + DICK), DZ, DZ + 40, HULL, o=HULL, u='c_dunkel', detail=False)
hw = (RA + DICK) * math.tan(math.pi / 16); AUG = (3, 4, 5)
for i in range(16):
    az = 22.5 * i
    with b.an(0, CY, 0, az - 90):
        loch = [(-128, Z, 128, Z + 224)] if i == 12 else [(-hw - 1, Z + 40, hw + 1, Z + 540)] if i in AUG else []
        b.wand('y', RA, RA + DICK, -hw, hw, PIT, DZ, HULL, loch, s='w_auge', o='m_dunkel', u='m_dunkel')
        x = RA * math.tan(math.pi / 16)
        if i not in (3, 4): b.kasten('w_rippe', x - 17, RA - 26, Z if i not in (2, 5) else Z, x + 17, RA + 8, DZ, 7, gr=(64, 256)); b.box(x - 14, RA - 22, Z, x + 14, RA + 2, DZ, 'x_clip')
        else: b.kasten('m_dunkel', x - 9, RA - 6, Z, x + 9, RA + 30, DZ, 4)
        b.kasten('m_kante_bern', -x + 14, RA - 5, Z + 34, x - 14, RA, Z + 40, 0, gr=(128, 8)); b.kasten('w_band', -x, RA - 14, DZ - 44, x, RA, DZ, 4, gr=(256, 44))
        b.rohr('m_dunkel', [(x, RA - 20, DZ - 40), (x * .72, RA * .72, DZ - 14), (x * .4, RA * .4, DZ - 6)], [16, 14, 12], 8)
        if i % 2 == 0 and i != 12 and i not in AUG: b.quad('l_bern', (-5, RA - 1, Z + 90), (5, RA - 1, Z + 90), (5, RA - 1, Z + 470), (-5, RA - 1, Z + 470)); b.quad('h_bern', (-46, RA - 2, Z + 40), (46, RA - 2, Z + 40), (46, RA - 2, Z + 520), (-46, RA - 2, Z + 520), (0, 0, 1, 1), fein=999); b.licht((0, RA - 60, Z + 260), 190, BERN, S_NORM)
        if i % 2: b.licht((0, RA - 130, Z + 170), 300, BERN, S_NORM)
        if i in AUG:
            with b.ent(classname='func_door', targetname='x_blende', team='blende', angle=-2, lip=4, speed=60, wait=3, spawnflags=8, soundset='large_door', _cs=1): b.box(-hw, RA + DICK + 2, Z + 30, hw, RA + DICK + 14, Z + 552, 'm_dunkel', s=('w_auge', 400, 522), n=HULL, anker=(-hw, RA, Z + 552))
            b.box(-hw, RA + 16, Z + 40, hw, RA + 18, Z + 540, 'x_nichts', s='x_feld_blau'); b.box(-hw, RA + 10, Z + 40, hw, RA + 24, Z + 540, 'x_clip')
            b.licht((0, RA + 330, Z + 300), 2600, (1, .72, .42), S_LOCH, ziel=(0, 0, Z), radius=620)
        # broken walls of the pit glow
        b.quad('l_energie', (-x, RA - 1, PIT + 90), (x, RA - 1, PIT + 90), (x, RA - 1, PIT + 96), (-x, RA - 1, PIT + 96))
        if i % 2: b.licht((0, RA - 90, PIT + 70), 230, (1, .55, .2), S_AUGE)
# ---------- floor: a fixed disc, the rest can fall
RI = 372
I16, A16 = ring_(RI), ring_(RA - 1)
with b.an(0, CY, 0):
    b.prisma(ring_(RI), PIT, Z, 'w_schacht_b', o=('f_ring', 744, 744, 372, 372)); b.dreh('m_kante_bern', [(RI + 1, Z - 10), (RI + 1, Z - 2)], 32, (128, 8))
    for seg in range(8):    # segment seg covers the sides 2*seg-1 .. 2*seg  (centre 45 * seg)
        name = 'x_boden%d' % seg; k = [(2 * seg - 2) % 16, (2 * seg - 1) % 16, (2 * seg) % 16]
        def stueck():
            for a, c in zip(k, k[1:]): b.prisma([I16[a], A16[a], A16[c], I16[c]], Z - 40, Z, 'm_dunkel', o='f_auge', u='m_dunkel')
        if seg == 6:
            for a, c in zip(k, k[1:]): b.prisma([I16[a], A16[a], A16[c], I16[c]], PIT, Z, 'w_schacht_b', o='f_auge')
        else:
            with b.ent(classname='func_door', targetname=name, angle=-2, lip=-240, speed=150, wait=3, spawnflags=8, soundset='huge_door', team=name): stueck()
    b.box(-128, -RA - DICK, Z - 24, 128, -RA + 4, Z, 'm_dunkel', o='f_schacht')
    # four pylons, they feed the keeper of the Eye
    for j in range(4):
        a = math.radians(45 + 90 * j); px, py = 270 * math.cos(a), 270 * math.sin(a)
        with b.an(px, py, Z, 45 + 90 * j + 90):
            b.kasten('m_schwarz', -34, -34, 0, 34, 34, 20, 6); b.kasten('m_kante_bern', -35, -35, 8, 35, 35, 12, 0, gr=(128, 8)); clip(b, -32, -32, 0, 32, 32, 22)
            for s in (-1, 1): b.rohr('m_dunkel', [(s * 22, 0, 16), (s * 34, 0, 70), (s * 24, 0, 130), (s * 8, 0, 158)], [9, 8, 6, 2.5], 8)
            b.licht((0, 0, 90), 90, (.45, .85, 1), S_AUGE)
            with b.ent(classname='func_usable', targetname='x_pylon%d' % j): b.koerper([(((-13, -13, 60), (13, -13, 60), (0, 0, 22))[::-1], 'm_kyber', None), (((13, -13, 60), (13, 13, 60), (0, 0, 22))[::-1], 'm_kyber', None), (((13, 13, 60), (-13, 13, 60), (0, 0, 22))[::-1], 'm_kyber', None), (((-13, 13, 60), (-13, -13, 60), (0, 0, 22))[::-1], 'm_kyber', None), (((-13, -13, 60), (13, -13, 60), (0, 0, 140)), 'm_kyber', None), (((13, -13, 60), (13, 13, 60), (0, 0, 140)), 'm_kyber', None), (((13, 13, 60), (-13, 13, 60), (0, 0, 140)), 'm_kyber', None), (((-13, 13, 60), (-13, -13, 60), (0, 0, 140)), 'm_kyber', None)])
    # the Eye
    EZ = Z + 330
    b.gruppe = 'stern'; b.an_ = 0
    with b.an(0, 0, EZ): b.dreh('x_stern', [(78 * math.cos(math.radians(t)), 78 * math.sin(math.radians(t))) for t in range(-90, 91, 12)], 28, (128, 128)); b.quad('h_energie', (-190, 0, -190), (190, 0, -190), (190, 0, 190), (-190, 0, 190), (0, 0, 1, 1), fein=999); b.quad('h_energie', (0, -190, -190), (0, 190, -190), (0, 190, 190), (0, -190, 190), (0, 0, 1, 1), fein=999)
    b.gruppe = 'auge'
    b.licht((0, 0, EZ - 130), 900, (1, .74, .42), S_AUGE); b.licht((0, 0, EZ + 130), 260, (1, .74, .42), S_AUGE); b.licht((0, 0, Z + 110), 190, (1, .74, .42), S_AUGE)
    for k, (r, ax, sp) in enumerate(((118, 4, 26), (146, 8, -19), (176, 0, 14))):
        n = 'x_ring%d' % k
        with b.ent(classname='func_rotating', targetname=n, speed=sp, spawnflags=ax | 1): b.box(-8, -8, EZ - 8, 8, 8, EZ + 8, 'x_origin'); b.box(-2, -2, EZ - 2, 2, 2, EZ + 2, 'x_nichts')
        b.gruppe = 'ring%d@%s' % (k, n)
        with b.an(0, 0, EZ, 0, 0 if ax == 0 else 90 if ax == 8 else 0, 90 if ax == 4 else 0):
            b.dreh('m_bronze', [(r, -9), (r + 13, -6), (r + 13, 6), (r, 9), (r, -9)], 40, (128, 32)); b.dreh('l_bern', [(r - .5, -2), (r - .5, 2)][::-1], 40)
            for q in range(6): 
                with b.an(0, 0, 0, 60 * q): b.kasten('m_dunkel', r - 4, -12, -12, r + 17, 12, 12, 3)
        b.gruppe = 'auge'
    for i in range(4): a = math.radians(90 * i); b.rohr('m_rohr', [(210 * math.cos(a), 210 * math.sin(a), DZ), (200 * math.cos(a), 200 * math.sin(a), EZ + 190), (120 * math.cos(a), 120 * math.sin(a), EZ + 150)], [16, 13, 5], 10, (128, 64))
    strahl(b, (0, 0, EZ - 70), 30, (0, 0, Z + 2), 120, 'x_strahl_warm', 4)
    b.licht((0, 0, DZ - 90), 300, KALT, S_NORM); 
    for i in range(12): a = math.radians(30 * i + 9); b.seil('m_kabel', (600 * math.cos(a), 600 * math.sin(a), DZ - 30), (230 * math.cos(a + .3), 230 * math.sin(a + .3), DZ - 6), 90, 4, 10)
# outside: feet and lamps of the hall, seen from the big window
b.gruppe = 'aussen'
with b.an(0, CY, 0):
    for i in range(8): 
        a = 45 * i + 11.25
        with b.an(0, 0, 0, a): b.kasten('m_dunkel', RA - 80, -26, DZ + 38, RA + 60, 26, DZ + 74, 8); b.kasten('l_rot', RA + 40, -6, DZ + 74, RA + 52, 6, DZ + 80, 2); b.rohr('m_rohr', [(RA + 46, 0, DZ), (RA + 60, 0, PIT), (RA + 20, 0, PIT - 120)], 18, 10, (128, 64))
    b.dreh('w_band', [(300, DZ + 40), (280, DZ + 70), (120, DZ + 96), (0, DZ + 100)], 24, (256, 64)); b.dreh('l_energie', [(120, DZ + 98), (90, DZ + 99.4)], 24)
b.licht((0, 1500, 100), 500, KALT); b.licht((-500, 1700, 200), 500, KALT)
for x, z in ((-700, -300), (820, 200), (-1100, 500), (560, 700), (-360, -760), (1200, -500)): b.kasten('l_bern', x - 14, 1058, z - 4, x + 14, 1062, z + 4, 0); b.kasten('w_hangar_b', x - 60, 1050, z - 70, x + 60, 1070, z + 40, 8, gr=(448, 448))
