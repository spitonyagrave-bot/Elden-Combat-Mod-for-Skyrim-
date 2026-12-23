# 01 DER HOF: x -760..760, y -2560..-1400, open to the sky. The front of the library in the rock, the broken dome behind it.
# Alone here: daylight. The plunderers have made themselves at home, so one knows from afar that somebody was faster.
b.gruppe = 'hof'
X1, YS, YN = 760, -2560, -1400; SX, SY1, SZ = 1000, 800, 1500
START = (0, -2380, 40)
# sky and ground
b.box(-SX - 24, YS - 200, SZ, SX + 24, SY1 + 24, SZ + 24, 'himmel', False); b.box(-SX - 24, YS - 224, -40, SX + 24, YS - 200, SZ, 'himmel', False); b.box(-SX - 24, SY1, 306, SX + 24, SY1 + 24, SZ, 'himmel', False)
for s in (-1, 1):   # over the roof only above it: the forge and the reading room lie right under this line
    x0, x1 = min(s * SX, s * (SX + 24)), max(s * SX, s * (SX + 24)); b.box(x0, YS - 200, -40, x1, YN, SZ, 'himmel', False); b.box(x0, YN, 306, x1, SY1, SZ, 'himmel', False)
b.box(-SX - 24, YS - 224, -64, SX + 24, YN + 24, -40, 'x_caulk', False); b.box(-X1, YS, -40, X1, YN, 0, 'x_caulk', False, o='f_platten')
# the cliff: roof of everything inside, a hole for the dome
rahmen(664, -SX - 24, YN, SX + 24, SY1 + 24, 306, 330, 'f_asche')
b.wand('y', YN, YN + 24, -SX - 24, SX + 24, -40, 306, 'x_caulk', [(-104, 0, 104, 200)], s='w_ruine', w='m_sand', e='m_sand', u='m_sand')
# side walls of the court, broken off at different heights; west with the hole of the old water channel
def mauer(achse, p, d, a0, a1, h0, h1, n, loch=None, seed=1):
    q = random.Random(seed); ds = (a1 - a0) / n
    for i in range(n):
        a, c = a0 + i * ds, a0 + (i + 1) * ds; h = h0 + (h1 - h0) * (.5 + .5 * math.sin(i * 1.9 + seed)) + q.uniform(-24, 24); L = [l for l in (loch or []) if l[0] < c and l[2] > a]
        k = dict(o='m_russ', n='w_ruine', s='w_ruine', w='w_ruine', e='w_ruine'); p0, p1 = min(p, p + d), max(p, p + d)
        b.wand(achse, p0, p1, a, c, -40, h, 'x_caulk', L, **k)
mauer('x', -X1, -140, YS, YN, 210, 470, 7, [(-1748, 0, -1652, 104)], 2); mauer('x', X1, 140, YS, YN, 260, 520, 7, None, 5); mauer('y', YS, -140, -X1 - 140, X1 + 140, 120, 300, 9, None, 3)
# front: two rows of half columns, a frieze, steps, the portal
for x in (-620, -440, -260, 260, 440, 620):
    hb = {-620: 210, 440: 150, 620: 262}.get(x); b.kasten('m_sand', x - 40, YN - 46, 0, x + 40, YN, 30, 6)
    with b.an(x, YN - 6, 0): b.dreh('w_ruine', [(33, 30), (30, 50), (28, hb or 270)] + ([(36, 286), (38, 306)] if not hb else []), 16, (200, 300)); hb and b.dreh('m_russ', [(28, hb), (12, hb + 20), (0, hb + 6)], 9, (90, 90), False)
    b.box(x - 32, YN - 40, 0, x + 32, YN, hb or 306, 'x_clip')
b.kasten('w_fries', -SX, YN - 30, 298, SX, YN - 1, 370, 8, gr=(256, 64))
for i, h in enumerate((24, 16, 8)): pass
for s in (-1, 1):   # portal jambs with statues; one lost its head, one its body
    b.kasten('w_lese', s * 104 - 24, YN - 40, 0, s * 104 + 24, YN + 26, 236, 8, gr=(256, 384)); b.box(min(s * 80, s * 128), YN - 40, 0, max(s * 80, s * 128), YN, 236, 'x_clip'); b.kasten('m_dunkel', s * 104 - 26, YN - 42, 120, s * 104 + 26, YN - 38, 126, 0)
b.kasten('w_fries', -140, YN - 48, 200, 140, YN + 24, 264, 8, gr=(256, 64)); statue(b, -190, YN - 90, 0, 0, 1.12); statue(b, 190, YN - 90, 0, 0, 1.12, kopf=False)
truemmer(b, 214, YN - 170, 0, 5, 40, 17, 4)
with b.an(168, YN - 150, 13, 60, 80): b.dreh('m_sand', [(7, 0), (12, 14), (8, 25), (0, 28)], 12, (64, 64))
# the dome behind, from outside and inside the same shell: ten of sixteen ribs still stand
b.gruppe = 'kuppel'
for i in range(16):
    with seite16(i):
        q = 664 * math.tan(math.pi / 16); hoch = 640 + 60 * math.sin(i * 2.3) - (230 if i in (10, 11, 12, 13) else 0)
        b.box(-q, 640, 306, q, 664, hoch, 'x_caulk', False, n='w_ruine', s='w_lese', o='m_russ', w='m_sand', e='m_sand')
        b.kasten('w_ruine', q - 22, 650, 330, q + 22, 700, hoch + (14 if i not in (9, 13) else -60), 8, gr=(200, 300))
        if i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 15):   # shell segments up to the ring at the top
            PR = [(652, hoch - 4), (600, 748), (500, 838), (380, 892), (260, 918)]; bis = {0: 4, 8: 3, 15: 2, 4: 5, 3: 5}.get(i, 4)
            for (r0, z0), (r1, z1) in zip(PR[:bis], PR[1:bis]):
                w0, w1 = r0 * math.tan(math.pi / 16), r1 * math.tan(math.pi / 16); b.quad('w_ruine', (w0, r0 + 14, z0 + 8), (-w0, r0 + 14, z0 + 8), (-w1, r1 + 10, z1 + 14), (w1, r1 + 10, z1 + 14), gr=(448, 448)); b.quad('c_kassette', (-w0, r0, z0), (w0, r0, z0), (w1, r1, z1), (-w1, r1, z1), (0, 0, 2, 1))
            wurzel(b, [(q, r0, z0) for r0, z0 in PR[:bis]], 15, 9, 6, 'm_bronze')
b.gruppe = 'hof'
# ground: drifts, rubble, fallen drums of columns
for x, y, rx, ry, h, w in ((-420, -2200, 330, 190, 22, 20), (430, -2080, 260, 330, 18, -30), (60, -1880, 300, 130, 9, 8), (-610, -1560, 160, 200, 30, 0), (620, -1500, 170, 130, 34, 0), (0, -2540, 700, 90, 30, 0)): asche(b, x, y, 0, rx, ry, h, w)
truemmer(b, 610, -1520, 8, 9, 90, 34, 2, 'w_ruine'); truemmer(b, -650, -2380, 8, 8, 80, 30, 3, 'w_ruine'); truemmer(b, -330, -1480, 0, 5, 50, 20, 6); truemmer(b, 660, -2440, 0, 7, 70, 36, 8, 'w_ruine')
for x, y, w, l in ((330, -1790, 24, 150), (-250, -1690, 100, 110)):
    with b.an(x, y, 24, w, 90): b.dreh('w_ruine', [(0, -l / 2), (27, -l / 2), (25, l / 2), (0, l / 2)], 14, (200, 200))
    with b.an(x, y, 0, w): b.box(-l / 2, -22, 0, l / 2, 22, 46, 'x_clip')
# a root of the tree comes up through the slabs, as thick as a man: first sign of what sleeps below
wurzel(b, [(-560, -1410, 250), (-540, -1450, 120), (-500, -1500, 26), (-420, -1560, 10), (-300, -1600, 16), (-190, -1580, 2), (-120, -1530, -14)], 34, 9, 12); wurzel(b, [(-500, -1500, 26), (-540, -1590, 12), (-640, -1640, 20), (-700, -1690, 110), (-755, -1700, 130)], 20, 8, 10); b.box(-560, -1530, 0, -470, -1440, 60, 'x_clip')
for x, y in ((-590, -1408), (-520, -1406), (-470, -1406)): ranke(b, x, y, 290, 60, 7, 40)
# camp of the plunderers: tent, crates, a speeder load of stolen shelves
with b.an(420, -2250, 0, -24):
    for s in (-1, 1): b.quad('m_tuch', *[(s * 130, -100, 0), (s * 130, 100, 0), (0, 100, 128), (0, -100, 128)][::s], (0, 0, 2, 1.6)); b.quad('m_tuch', *[(s * 128, -100, 0), (s * 128, 100, 0), (0, 100, 126), (0, -100, 126)][::-s], (0, 0, 2, 1.6)); b.box(min(s * 60, s * 130), -100, 0, max(s * 60, s * 130), 100, 60, 'x_clip')
    b.tri('m_tuch', ((130, 100, 0), (-130, 100, 0), (0, 100, 128)), ((2, 1), (0, 1), (1, 0))); b.tri('m_tuch', ((-130, 98, 0), (130, 98, 0), (0, 98, 128)), ((0, 1), (2, 1), (1, 0))); b.box(-90, 96, 0, 90, 100, 110, 'x_clip')
    for y in (-100, 100): b.rohr('m_dunkel', [(0, y, 0), (0, y, 134)], 3, 6)
    for s in (-1, 1): b.seil('m_kabel', (0, s * 100, 128), (0, s * 200, 0), 4, .8, 4, 4)
    pritsche(b, -30, 40, 0, 90); tisch(b, 34, 20, 0, 90, 80, 40, 30); [hilt(b, 30 + 4 * k, 2 + 13 * k, 31.8, 70 + 17 * k, k) for k in range(4)]; becher(b, 40, 48, 30); becher(b, 27, 52, 30, um=True)
kiste(b, 236, -2130, 0, 14); kiste(b, 236, -2130, 48, 30, 36); kiste(b, 184, -2154, 0, -8, 40); kiste_lang(b, 560, -2010, 0, 76); kiste_lang(b, 610, -2016, 0, 82); kiste(b, -300, -1980, 0, 20); kiste(b, -346, -2010, 0, 4, 40); kiste_lang(b, -240, -2030, 0, 40)
kiste(b, 340, -1500, 0, 10); kiste(b, 392, -1514, 0, -14); kiste(b, 356, -1500, 48, 24, 34)
laterne(b, 300, -2060, 0, 150); laterne(b, 90, -1560, 0, 150); laterne(b, -210, -2090, 0, 120); feuerschale(b, 120, -2180, 0, 170)
# shelves torn out and stacked, tablets in the ash
for k in range(3):
    with b.an(500 - 14 * k, -1800, 10 + 13 * k, 100 + 4 * k): b.kasten('w_regal', -80, -36, 0, 80, 36, 12, 1, gr=(288, 288))
b.box(440, -1880, 0, 540, -1720, 46, 'x_clip')
for i in range(26): a = R.random() * 6.28; d = R.uniform(20, 170); 
for i in range(26):
    with b.an(300 + R.uniform(-160, 160), -1650 + R.uniform(-120, 130), 1, R.uniform(0, 360), R.uniform(-8, 8)): b.kasten(R.choice(('m_leder', 'm_russ', 'm_stoff')), -7, -5, 0, 7, 5, 2.4, .5)
# light: the sun does most of it
quell((-360, -2700, 700), (60, -1500, 60), 1500, SONNE, 520); b.licht((0, -2000, 700), 700, TAG); b.licht((0, -1000, 1000), 600, TAG); b.licht((0, -300, 760), 500, SONNE); quell((-300, -900, 1200), (0, 300, 500), 1600, SONNE, 420)
