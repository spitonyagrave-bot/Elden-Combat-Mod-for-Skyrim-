# 9 LABOR  x -1560..-1000, y -256..256: cold, white and far too clean; crystals are made to bleed here
b.gruppe = 'labor'
x0, y0, x1, y1, h = -1560, -256, -1000, 256, 224
if 'r06' not in da and not START: START = (-1040, 0, 40)
huelle(x0, y0, x1, y1, 0, h, 'f_labor', 'w_labor' if False else 'c_dunkel', 'w_labor', loch={'e': [(-64, 0, 64, 128)], 'w': [(-64, 0, 64, 128)]})
for i, x in enumerate((-1470, -1350, -1210, -1090)):
    b.kasten('m_hell', x - 40, y0 + 40, h - 12, x + 40, y1 - 40, h, 3); b.quad('l_weiss' if i != 2 else 'l_kalt', (x - 26, y0 + 60, h - 12.6), (x - 26, y1 - 60, h - 12.6), (x + 26, y1 - 60, h - 12.6), (x + 26, y0 + 60, h - 12.6)) if i != 1 else None
    if i != 1: [b.licht((x, y, h - 50), 130, WEISS, S_NORM) for y in (-110, 110)]
    b.licht((x, 0, h - 50), 90, ROT, S_ALARM)
b.quad('l_kalt', (-1376, y0 + 60, h - 12.6), (-1376, -40, h - 12.6), (-1324, -40, h - 12.6), (-1324, y0 + 60, h - 12.6))   # half of it is dead
b.kasten('m_kante_licht', x0, y0, 0, x1, y0 + 4, 5, 0, gr=(128, 8)); b.kasten('m_kante_licht', x0, y1 - 4, 0, x1, y1, 5, 0, gr=(128, 8))
# tanks along the north wall: crystals, some already red
for i, x in enumerate((-1480, -1380, -1280, -1180, -1080)):
    rot = i in (1, 2, 4)
    def innen(rot=rot, i=i):
        for k in range(3): kristall(b, (k - 1) * 9, (k * 7) % 5, 62 + k * 12, 30 - k * 5, 7 - k, k * 50, 180 + k * 14 if False else k * 9, 'm_kyber' if not rot else 'l_rot')
    tank(b, x, y1 - 50, 0, 0, 30, 168, innen, 'x_holo' if not rot else 'x_strahl_rot', (.4, .85, 1) if not rot else (1, .12, .08), 85)
# table in the middle with clamps and three arms, something was tied here
with b.an(-1290, -60, 0, 90):
    b.kasten('m_hell', -50, -20, 30, 50, 20, 38, 3); b.kasten('m_leder', -48, -17, 38, 48, 17, 42, 1.5); b.dreh('m_dunkel', [(0, 0), (22, 0), (18, 6), (9, 10), (9, 30), (0, 30)], 14); clip(b, -50, -20, 0, 50, 20, 42)
    for x in (-32, 0, 30): b.kasten('m_schwarz', x - 3, -21, 41, x + 3, 21, 44, .6)
    for i, (a, r) in enumerate(((30, 60), (150, 56), (270, 64))):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b.rohr('m_hell', [(10 * c, 10 * s, h - 10), (r * c, r * s, h - 40), (r * c, r * s, 110), (r * .4 * c, r * .4 * s, 78)], [5, 4.5, 4, 2.4], 8); b.dreh_ = 0
        with b.an(r * c, r * s, 110): b.dreh('m_dunkel', [(0, -7), (7, 0), (0, 7)], 10)
        b.rohr('m_stahl', [(r * .4 * c, r * .4 * s, 78), (r * .2 * c, r * .2 * s, 62)], [1.6, .3], 6)
    lampe(b, (-30, 0, 150), (30, 0, 150), 'l_weiss', 16, 7, schein='h_weiss'); b.rohr('m_hell', [(0, 0, 150), (0, 0, h)], 4, 8); strahl(b, (0, 0, 142), 26, (0, 0, 44), 52, 'x_strahl', 2); b.licht((0, 0, 130), 130, WEISS)
b.quad('f_loch', (-1330, -120, .5), (-1250, -120, .5), (-1250, 0, .5), (-1330, 0, .5), gr=(64, 64)) if False else None
# workbenches south
for i, x in enumerate((-1470, -1340, -1210)):
    tisch(b, x, y0 + 32, 0, 0, 118, 50, 36, 'm_hell', 'm_hell'); monitor(b, x + 24, y0 + 6, 110, 180, ('s_puls', 's_karte', 's_liste')[i], 58, 38, 6, 0)
    for k in range(4): kristall(b, x - 44 + k * 14, y0 + 28 + (k * 9) % 12, 36, R.uniform(6, 15), R.uniform(2, 3.6), k * 80, 8 * k, 'm_kyber' if (i + k) % 3 else 'l_rot'); becher(b, x + 12 + k * 9, y0 + 40 - (k * 5) % 9, 36, 'x_holo' if k % 2 else 'm_stahl', 2.4, 9)
    b.licht((x, y0 + 60, 70), 50, (.7, .9, 1))
konsole(b, -1070, y0 + 24, 0, 180, 110, ('s_puls', 's_karte'), stark=60, licht='l_kalt', farbe=(.6, .85, 1), koerper='m_hell'); stuhl(b, -1072, y0 + 82, 0, 170)
# a tank burst here: glass on the floor, one lamp hangs down
for i in range(16):
    with b.an(-1390 + R.uniform(-60, 60), 130 + R.uniform(-40, 30), .3, R.uniform(0, 360)): s = R.uniform(2, 8); b.tri('l_kalt' if i % 5 == 0 else 'm_hell', ((-s, -s, 0), (s, -s * .3, 0), (0, s, .6)), ((0, 0), (.1, 0), (.1, .1)))
for a, e, d in (((-1540, -180, h), (-1420, -120, h), 40), ((-1360, 30, h - 6), (-1300, 150, h), 60), ((-1040, 120, h), (-1010, -90, h), 30)): b.seil('m_kabel', a, e, d, 1.8)
rohrbuendel(b, (x0, 230, h - 20), (x1, 230, h - 20), [(0, 0, 9, 'm_hell'), (-20, 4, 5, 'm_rot')], 120)
kokon(b, -1530, -150, 0, 90, False, True); schild(b, x1 - 1, 160, 130, 90 + 180, 'z_nr2', 90)
