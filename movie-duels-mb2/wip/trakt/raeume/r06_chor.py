# 06 DER CHOR: sixteen sides, centre (0, 400), radius 600, z 0..640. Dark wood, copper, violet. In the middle hangs what calls.
b.gruppe = 'chor'
CY, RA, DZ, DI = 400, 600, 640, 24
NISCHE, LEER = (14, 10, 8, 6), 2      # four voices, one empty place
hw = (RA + DI) * math.tan(math.pi / 16); FEN = (3, 4, 5)
with b.an(0, CY, 0):
    ringboden(140, RA + DI, -24, 0, ('f_chor', 1200, 1200, 600, 600), innen='x_caulk'); b.prisma(ring(RA + DI), DZ, DZ + 24, 'x_caulk', u='c_dunkel', detail=False)
    # the shaft under it
    ringboden(140, 164, -260, -24, 'x_caulk', innen='w_schacht_b'); b.prisma(ring(164), -284, -260, 'x_caulk', o='x_energie_boden', detail=False); b.licht((0, 0, -200), 260, LILA); b.dreh('m_kante_lila', [(139, -40), (139, -30)][::-1], 32, (128, 8))
for i in range(16):
    with b.an(0, CY, 0, 22.5 * i - 90):
        loch = [(-96, 0, 96, 160)] if i == 12 else [(-64, 0, 64, 128)] if i == 0 else [(-60, 8, 60, 148)] if i in NISCHE or i == LEER else [(-hw - 1, 130, hw + 1, 520)] if i in FEN else []
        b.wand('y', RA, RA + DI, -hw, hw, 0, DZ, 'x_caulk', loch, s='w_lamelle', o='m_dunkel', u='m_dunkel', w='m_dunkel', e='m_dunkel')
        x = RA * math.tan(math.pi / 16)
        b.kasten('w_rippe', x - 14, RA - 24, 0, x + 14, RA + 6, DZ, 6, gr=(64, 256)); b.box(x - 12, RA - 21, 0, x + 12, RA + 1, 300, 'x_clip')
        b.kasten('m_kupfer', -x + 13, RA - 5, 176, x - 13, RA, 182, 0) if i not in FEN else None; b.kasten('w_band', -x, RA - 14, DZ - 40, x, RA, DZ, 4, gr=(256, 40))
        b.rohr('m_dunkel', [(x, RA - 18, DZ - 36), (x * .7, RA * .7, DZ - 12), (x * .3, RA * .3, DZ - 6)], [14, 12, 10], 8)
        if i % 2: b.licht((0, RA - 110, 210), 175, (1, .72, .5)); b.licht((0, RA - 110, 180), 230, WARM, S_FREI)
        if i in FEN: b.box(-hw, RA + 8, 130, hw, RA + 10, 520, 'x_glas'); b.box(-hw, RA + 4, 130, hw, RA + 14, 520, 'x_clip'); b.kasten('m_dunkel', -hw, RA - 10, 120, hw, RA + 30, 134, 3); b.kasten('m_dunkel', -hw, RA - 10, 516, hw, RA + 30, 530, 3); b.kasten('m_dunkel', -4, RA, 130, 4, RA + 16, 520, 1); b.licht((0, RA + 90, 330), 900, (1, .70, .40), ziel=(0, -200, 0), radius=420)
        if i in NISCHE or i == LEER:   # a place for one voice: felt inside, a horn over the head that takes it away
            k = NISCHE.index(i) if i in NISCHE else 4; st = S_STIMME[k] if k < 4 else S_LEER; N = 'm_filz'; y0, y1 = RA + DI, RA + DI + 92
            b.box(-84, y0, -8, 84, y1, 8, 'x_caulk', False, o='f_matte'); b.box(-84, y0, 148, 84, y1, 172, 'x_caulk', False, u=N); b.box(-84, y0, 8, -60, y1, 148, 'x_caulk', False, e=N); b.box(60, y0, 8, 84, y1, 148, 'x_caulk', False, w=N); b.box(-84, y1, -8, 84, y1 + 24, 172, 'x_caulk', False, s=N)
            for s in (-1, 1): b.kasten('m_kupfer', s * 64 - 5, RA - 6, 0, s * 64 + 5, RA + 14, 154, 2)
            b.kasten('m_kupfer', -69, RA - 6, 147, 69, RA + 14, 157, 2); b.prisma([(-60, RA - 26), (60, RA - 26), (60, RA), (-60, RA)], 0, 8, 'm_dunkel', o='f_matte')
            with b.an(0, y0 + 46, 104): b.dreh('m_kupfer', [(25, 0), (15, 9), (7, 20), (4, 34), (4, 44)], 18, (64, 64)); b.dreh('m_schwarz', [(4, 44), (4, 34), (7, 20), (14, 9), (24.4, .4)][::-1] if False else [(24.4, .2), (0, 6)], 18)
            b.rohr('m_kupfer', [(0, y0 + 46, 146), (0, y0 + 46, 150), (0, RA - 8, 164), (0, RA - 20, 200), (0, RA - 40, 420), (0, 300, 560), (0, 110, 566)], [4, 4, 5, 5, 5, 5, 4], 8, (64, 32))
            b.kasten('m_schwarz', -13, y0 + 78, 8, 13, y0 + 90, 20, 1.5)
            with b.an(0, RA - 7, 164): b.kasten('m_schwarz', -34, -2, -7, 34, 4, 7, 1.4); b.quad('s_welle' if k < 4 else 's_welle2', (-31, -2.4, -5), (31, -2.4, -5), (31, -2.4, 5), (-31, -2.4, 5), (0, .3 if k < 4 else .32, 1, .42 if k < 4 else .44))
            b.licht((0, y0 + 30, 96), 130, LILA if k < 4 else WEISS, st); b.licht((0, RA - 60, 90), 90, LILA if k < 4 else WEISS, st)
            if k < 4:
                with b.ent(classname='func_usable', targetname='x_stimme%d' % k): b.box(-60, RA + 6, 8, 60, RA + 8, 148, 'x_nichts', s='x_ruf', n='x_ruf')
            else: strahl(b, (0, y0 + 46, 146), 16, (0, y0 + 46, 10), 40, 'x_strahl', 3); b.kasten('m_filz', -18, y0 + 30, 8, 18, y0 + 60, 14, 2, gr=(24, 24))
# rail round the shaft with the panel that stops it, south side
with b.an(0, CY, 0):
    RG = ring(176)
    for i in range(16): j = (i + 1) % 16; gelaender(b, (*RG[i], 0), (*RG[j], 0), 38, 'm_kupfer', grob=True, clipp=False)
    for i in range(16):
        with b.an(0, 0, 0, 22.5 * i - 90): b.box(-37, 172, 0, 37, 180, 42, 'x_clip')
    with b.an(0, -204, 0, 0): b.kasten('m_dunkel', -30, 0, 0, 30, 20, 36, 3); b.quad('p_konsole', (-28, -4, 36), (28, -4, 36), (28, 18, 46), (-28, 18, 46), (0, 0, 1, 1)); b.quad('m_dunkel', (28, 20, 0), (-28, 20, 0), (-28, 20, 46), (28, 20, 46)); b.kasten('m_kante_lila', -30, -1, 28, 30, 0, 33, 0, gr=(128, 8)); clip(b, -30, -2, 0, 30, 24, 44); b.licht((0, -30, 60), 60, LILA)
    # what calls: a copper bell, wide as a room, with the mouth down, and four forks round a heart of light
    b.gruppe = 'rufer'
    b.dreh('m_kupfer', [(150, 250), (156, 256), (150, 268), (118, 310), (92, 372), (80, 440), (84, 500), (60, 548), (24, 566), (24, DZ)], 32, (96, 96)); b.dreh('m_schwarz', [(76, 440), (88, 372), (114, 310), (146, 266), (150, 250)][::-1], 32, (96, 96)); b.dreh('m_schwarz', [(76, 440), (0, 452)], 32)
    for z, r in ((276, 145), (330, 109), (400, 87)): b.dreh('m_kante_lila', [(r + 1, z), (r - 4, z + 9)], 32, (128, 9))
    for i in range(4):
        with b.an(0, 0, 0, 45 + 90 * i):
            with b.an(56, 0, 0, 90): gabel(b, 11, 13, 214, 430, 'm_stahl', 5)
    b.dreh('x_energie_boden', [(0, 300), (17, 306), (24, 322), (17, 340), (0, 346)], 20, (64, 64))
    for a in (0, 60, 120): 
        with b.an(0, 0, 322, a): b.quad('h_lila', (-90, 0, -90), (90, 0, -90), (90, 0, 90), (-90, 0, 90), (0, 0, 1, 1), fein=999)
    for i in range(8):
        a = math.radians(45 * i + 22.5); c, s = math.cos(a), math.sin(a); b.rohr('m_dunkel', [(82 * c, 82 * s, 470), (200 * c, 200 * s, 520), (300 * c, 300 * s, DZ)], [7, 9, 11], 8, (64, 32))
    strahl(b, (0, 0, 300), 40, (0, 0, -200), 120, 'x_strahl_lila', 4)
    b.licht((0, 0, 200), 330, LILA, S_RUF); b.licht((0, 0, 120), 300, LILA, S_RUF); b.licht((0, 0, 230), 90, LILA)
    for i in range(6): a = 1.047 * i + .4; b.licht((330 * math.cos(a), 330 * math.sin(a), 90), 190, LILA, S_RUF)
    b.licht((0, 0, 600), 330, (1, .75, .55)); [b.licht((300 * math.cos(a), 300 * math.sin(a), 480), 200, (1, .7, .5)) for a in (.8, 2.4, 3.9, 5.5)]; b.licht((0, 0, 200), 420, WARM, S_FREI)
    b.gruppe = 'chor'
    for i in (13, 11, 9, 7, 4, 1):      # six screens
        a = math.radians(22.5 * i); schallwand(b, 340 * math.cos(a), 340 * math.sin(a), 22.5 * i - 90)
    for i in (15, 5):
        a = math.radians(22.5 * i); kiste(b, 520 * math.cos(a), 520 * math.sin(a), 0, 22.5 * i, 40)
    b.licht((0, -520, 130), 90, BERN)
tuer(660, 400, 0, 90, name='x_aus', tiefe=72, licht='l_weiss')
# space outside the window
gx, gy0, gy1, gz0, gz1 = 900, 1060, 2100, -400, 1000
b.wand('y', gy0 - 24, gy0, -gx, gx, gz0, gz1, 'x_caulk', [(-360, 100, 360, 560)], n='fels', w='fels', e='fels', o='fels', u='fels')
b.wand('x', -384, -360, 880, gy0 - 24, 76, 584, 'x_caulk', e='fels', detail=False); b.wand('x', 360, 384, 880, gy0 - 24, 76, 584, 'x_caulk', w='fels', detail=False); b.box(-384, 880, 76, 384, gy0 - 24, 100, 'x_caulk', False, o='fels'); b.box(-384, 880, 560, 384, gy0 - 24, 584, 'x_caulk', False, u='fels')
b.box(-gx, gy0, gz0 - 24, gx, gy1, gz0, 'himmel', False); b.box(-gx, gy0, gz1, gx, gy1, gz1 + 24, 'himmel', False); b.box(-gx - 24, gy0, gz0, -gx, gy1, gz1, 'himmel', False); b.box(gx, gy0, gz0, gx + 24, gy1, gz1, 'himmel', False); b.box(-gx, gy1, gz0, gx, gy1 + 24, gz1, 'himmel', False)
# the thick wall between crossing and choir
b.box(-140, -280, -24, 140, -224, 0, 'x_caulk', False, o='f_gang'); b.box(-140, -280, 160, 140, -224, 184, 'x_caulk', False, u='c_dunkel')
for q in (-1, 1): b.box(min(q * 96, q * 140), -280, 0, max(q * 96, q * 140), -224, 160, 'x_caulk', False)
