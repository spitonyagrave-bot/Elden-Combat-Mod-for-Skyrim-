# JAGD ueber den Daechern: vom Fenster der Loge (z 176) hinauf zur Krone (z 1200). Luecken hoechstens 95, Stufen hoechstens 24
b.gruppe = 'jagd1'
b.box(-150, 932, 160, 150, 1010, 176, 'm_dunkel', o='f_gitter'); b.kasten('m_warn', -150, 1010, 160, 150, 1013, 176, 0); [b.rohr('m_schwarz', [(x, 936, 60), (x, 1006, 160)], 5, 7) for x in (-120, 0, 120)]; gelaender(b, (150, 934, 176), (150, 1008, 176)); roehre(b, [(-150, 1014, 164), (150, 1014, 164)], 'orange', 2)
with b.an(-190, 1130, 0):   # ein alter Reklameballon als Trittstein
    b.dreh('m_dunkel', [(0, 60), (40, 70), (88, 120), (96, 150), (96, 162), (0, 162)], 20); b.dreh('l_gelb', [(97, 148), (97, 154)], 20); b.prisma([(94 * math.cos(i * math.pi / 5), 94 * math.sin(i * math.pi / 5)) for i in range(10)], 130, 162, 'x_clip'); b.quad('f_loch', (-60, -60, 163), (60, -60, 163), (60, 60, 163), (-60, 60, 163), gr=(64, 64)); b.licht((0, 0, 210), 120, N['gelb']); b.rohr('m_kabel', [(0, 0, 60), (30, 60, -200), (0, 200, -500)], 3, 6)
# DACH 1  x -760..-360, y 1100..1480, z 150
leib(-760, 1100, -360, 1480, 150, 'w_haus_a')
b.gruppe = 'dach1'
for q in ((-760, 1100, -752, 1480), (-760, 1100, -440, 1108), (-752, 1472, -700, 1480), (-620, 1472, -360, 1480)): b.box(q[0], q[1], 150, q[2], q[3], 178, 'm_dunkel', o='m_kante')
kiste(b, -430, 1430, 150, 10); kiste(b, -480, 1436, 150, 0); kiste(b, -452, 1432, 198, 30, 44); klima(b, -560, 1300, 150, 0, 120, 60, 60); clip(b, -620, 1240, 150, -500, 1300, 210); b.dreh('m_dunkel', [(0, 0)], 3) if False else None
with b.an(-700, 1160, 150): b.dreh('m_rohr', [(0, 0), (34, 0), (34, 90), (28, 100), (0, 104)], 14, (96, 96)); clip(b, -30, -30, 0, 30, 30, 104)
dampf(b, -560, 1270, 210, 110, 180); dampf(b, -520, 1270, 210, 90, 160); antenne(b, -390, 1120 + 330, 150, 150); neon(b, -540, 1106, 80, 0, 's_rennen', 300, 150, 'magenta', 0); neon(b, -560, 1482, 260, 0, 's_hoch_cyan', 52, 208, 'cyan', 210); strassenlampe(b, -740, 1400, 150, 90, 130, 'warm', 190); b.licht((-480, 1200, 230), 150, N['orange'])
# HAUS mit WOHNUNG  y 1480..1900: innen z 330..470, Fenster Sued (Leiter) und Ost
b.gruppe = 'wohnung'
x0, y0, x1, y1, z0, z1 = -760, 1480, -300, 1900, 330, 470
b.box(x0, y0, -200, x1, y1, z0, 'w_haus_c', False, o='f_cantina'); b.box(x0 + 2, y0 + 2, -2600, x1 - 2, y1 - 2, -200, 'w_turm_c', False); b.box(x0, y0, z1, x1, y1, 760, 'w_haus_c', False, o='f_dach', u='c_gasse')
b.wand('y', y0, y0 + 20, x0, x1, z0, z1, 'w_haus_c', [(-704, z0, -616, z0 + 110)], n='w_wohnung'); b.wand('y', y1 - 20, y1, x0, x1, z0, z1, 'w_haus_c', s='w_wohnung'); b.wand('x', x0, x0 + 20, y0 + 20, y1 - 20, z0, z1, 'w_haus_c', e='w_wohnung'); b.wand('x', x1 - 20, x1, y0 + 20, y1 - 20, z0, z1, 'w_haus_c', [(1640, z0, 1740, z0 + 110)], w='w_wohnung')
leiter(b, -660, 1480, 150, z0)
tisch(b, -560, 1720, z0, 0, 100, 60, 30, 'm_holz'); [stuhl(b, x, y, z0, a) for x, y, a in ((-560, 1766, 0), (-560, 1674, 180), (-626, 1720, 90))]; [becher(b, x, y, z0 + 30, 'm_bronze') for x, y in ((-590, 1730), (-560, 1700), (-530, 1736))]; b.dreh('m_gold', [(0, 0)], 3) if False else None   # das Essen dampft noch
with b.an(-552, 1722, z0 + 30): b.dreh('m_bronze', [(8, 0), (12, 6), (11, 7), (0, 3)], 12)
dampf(b, -552, 1722, z0 + 36, 22, 40); lampe(b, (-590, 1720, z1 - 34), (-530, 1720, z1 - 34), 'l_bern', 6, 5); b.licht((-560, 1720, z1 - 60), 300, N['bern']); b.licht((-400, 1560, z0 + 100), 90, N['cyan']); pritsche(b, -700, 1840, z0, 0); pritsche(b, -590, 1850, z0, 0, True); regal(b, -738, 1700, z0, 90, 120, 110); neon(b, -420, 1504, z0 + 74, 180, 's_teal', 76, 38, 'cyan', 90); banner(b, -480, 1878, z0 + 120, 0, 50, 90, 'm_plane', 'z_plakat2'); kiste(b, -360, 1840, z0, 12, 40, 'p_kiste_rot'); clip(b, -612, 1690, z0, -508, 1750, z0 + 32)
b.box(-300, 1630, z0 - 12, -220, 1750, z0, 'm_dunkel', o='f_gitter'); gelaender(b, (-300, 1632, z0), (-222, 1632, z0)); gelaender(b, (-300, 1748, z0), (-222, 1748, z0)); roehre(b, [(-219, 1632, z0 - 6), (-219, 1748, z0 - 6)], 'cyan', 2); b.licht((-240, 1690, z0 + 70), 120, N['cyan'])
# drei schwebende Reklametafeln
b.gruppe = 'jagd2'
for i, x in enumerate((-116, 42, 200 - 0)):
    n = f'ns_tafel{i}'; z = 330 + 8 * i
    with b.ent(classname='func_bobbing', targetname=n, height=9, speed=4 + i * .7, phase=.3 * i, model2='', spawnflags=0): b.box(x - 58, 1632, z - 10, x + 58, 1748, z, 'm_dunkel', o='f_gitter', s='m_warn', n='m_warn', e='m_warn', w='m_warn')
    b.gruppe = f'tafel{i}@{n}'; f = ('magenta', 'orange', 'gelb')[i]; neon(b, x, 1630, z - 64, 0, ('s_waben', 's_emblem', 's_zeichen')[i], 100, (25, 100, 100)[i], f, 0); b.quad('h_' + f, (x - 80, 1610, z - 14), (x - 80, 1770, z - 14), (x + 80, 1770, z - 14), (x + 80, 1610, z - 14), (0, 0, 1, 1), fein=999); [b.dreh('l_cyan', [(0, 0)], 3) if False else b.kasten('l_cyan', x + s * 50 - 6, 1690 + t * 50 - 6, z - 14, x + s * 50 + 6, 1690 + t * 50 + 6, z - 10, 1) for s in (-1, 1) for t in (-1, 1)]
    b.gruppe = 'jagd2'; b.licht((x, 1690, z + 60), 80, N[f])
# DACH 2  x 320..760, y 1500..1960, z 356: Waescheleinen, Pflanzen, Hubschacht
leib(320, 1500, 760, 1960, 356, 'w_haus_c', 'w_turm_b'); b.gruppe = 'dach2'
for q in ((320, 1500, 760, 1508), (752, 1508, 760, 1960), (320, 1508, 328, 1620), (320, 1760, 328, 1960)): b.box(q[0], q[1], 356, q[2], q[3], 384, 'm_dunkel', o='m_kante')
for y in (1560, 1600):
    b.rohr('m_schwarz', [(420, y, 356), (420, y, 440)], 2, 5); b.rohr('m_schwarz', [(600, y, 356), (600, y, 440)], 2, 5); b.seil('m_kabel', (420, y, 438), (600, y, 438), 5, .8)
    for i in range(4): x = 436 + i * 40; b.quad(('m_plane', 'm_plane_rot', 'm_hell', 'm_stoff')[(i + y // 40) % 4], (x, y, 396), (x + 28, y, 396), (x + 28, y, 433), (x, y, 433), fein=40); b.quad(('m_plane', 'm_plane_rot', 'm_hell', 'm_stoff')[(i + y // 40) % 4], (x + 28, y, 396), (x, y, 396), (x, y, 433), (x + 28, y, 433), fein=40)
klima(b, 700, 1640, 356, 0, 80, 54, 60); clip(b, 660, 1580, 356, 740, 1640, 410); kiste(b, 480, 1900, 356, 12); kiste(b, 370, 1890, 356, 40, 44, 'p_kiste_rot'); neon(b, 756, 1720, 470, -90, 's_drache', 130, 260, 'orange', 300, weit=60); b.kasten('m_dunkel', 752, 1660, 356, 764, 1780, 600, 2); strassenlampe(b, 360, 1536, 356, 180, 130, 'kalt', 170); antenne(b, 740, 1530, 356, 170); b.licht((480, 1720, 440), 150, N['magenta'])
with b.an(620, 1870, 356): b.dreh('m_gelb', [(44, 0), (56, 0), (56, 10), (46, 12), (44, 4)], 20, (64, 64)); b.dreh('f_loch', [(44, 3), (0, 3)], 20, (64, 64)); ring3(b, 'l_cyan', 50, 13, 3, 20); strahl(b, (0, 0, 330), 60, (0, 0, 6), 40, 'x_strahl', 3); b.licht((0, 0, 60), 180, N['cyan']); b.licht((0, 0, 220), 120, N['cyan']); [roehre(b, [(52 * math.cos(a), 52 * math.sin(a), h) for a in np.linspace(0, 2 * math.pi, 17)], 'cyan', 1.4) for h in (110, 210)]; dampf(b, 0, 0, 10, 90, 260)   # Hubstrahl
# DACH 3  x 420..860, y 1960..2340, z 640
leib(420, 1960, 860, 2340, 640, 'w_haus_a', 'w_turm_c', hoch=560); b.gruppe = 'dach3'
for q in ((700, 1960, 860, 1968), (420, 1960, 560, 1968), (852, 1968, 860, 2340), (420, 2332, 852, 2340), (420, 1968, 428, 2040), (420, 2200, 428, 2332)): b.box(q[0], q[1], 640, q[2], q[3], 668, 'm_dunkel', o='m_kante')
with b.an(760, 2240, 640): b.dreh('m_dunkel', [(0, 0), (50, 0), (50, 60), (44, 70), (0, 80)], 16, (96, 96)); clip(b, -42, -42, 0, 42, 42, 80); [b.kasten('l_rot', 50 * math.cos(a) - 2, 50 * math.sin(a) - 2, 40, 50 * math.cos(a) + 2, 50 * math.sin(a) + 2, 50, .5) for a in np.linspace(0, 5.5, 8)]
kiste(b, 800, 2010, 640, 12); kiste_lang(b, 660, 2300, 640, 0); clip(b, 600, 2278, 640, 720, 2322, 676); neon(b, 640, 2338, 780, 180, 's_blau_gross', 360, 90, 'blau', 0, True); neon(b, 640, 2326, 780, 0, 's_blau_gross', 360, 90, 'blau', 260); [b.kasten('m_dunkel', x - 5, 2328, 640, x + 5, 2336, 830, 1) for x in (480, 800)]; b.licht((540, 2080, 720), 170, N['warm']); antenne(b, 840, 1984, 640, 190); fass(b, 448, 2300, 640); fass(b, 480, 2312, 640, 'm_gelb')
b.kasten('m_gelb', 430, 2068, 640, 446, 2084, 780, 2); b.kasten('m_gelb', 430, 2156, 640, 446, 2172, 780, 2); b.kasten('m_gelb', -420, 2108, 768, 450, 2132, 786, 3, gr=(64, 64)); clip(b, 430, 2068, 640, 446, 2084, 780); clip(b, 430, 2156, 640, 446, 2172, 780)   # Kranbahn
for i in range(0, 14): b.kasten('l_bern', -400 + i * 62, 2106, 775, -394 + i * 62, 2108, 780, .4)
b.gruppe = 'jagd3'
with b.ent(classname='func_bobbing', targetname='ns_kran', height=262, speed=11, spawnflags=1, phase=.25): b.box(-42, 2060, 632, 82, 2180, 642, 'm_warn', o='f_gitter', u='f_gitter')
b.gruppe = 'kran@ns_kran'; [b.rohr('m_kabel', [(20 + s * 56, 2120 + t * 54, 642), (20, 2120, 768)], 1.6, 5) for s in (-1, 1) for t in (-1, 1)]; b.kasten('m_schwarz', 0, 2100, 760, 40, 2140, 792, 3); b.kasten('l_rot', 16, 2100, 756, 24, 2108, 760, 1); b.gruppe = 'jagd3'
# DACH 4  x -1000..-340, y 1960..2360, z 646
leib(-1000, 1960, -340, 2360, 646, 'w_haus_d', 'w_turm_a'); b.gruppe = 'dach4'
for q in ((-1000, 1960, -340, 1968), (-1000, 1968, -992, 2360), (-348, 1968, -340, 2040), (-348, 2200, -340, 2360), (-820, 2352, -340, 2360)): b.box(q[0], q[1], 646, q[2], q[3], 674, 'm_dunkel', o='m_kante')
b.box(-700, 2150, 646, -560, 2290, 760, 'w_haus_b', o='f_dach'); neon(b, -630, 2148, 720, 0, 's_hotel', 100, 50, 'cyan', 150); klima(b, -630, 2230, 760, 0, 80, 50, 50); kiste(b, -480, 2300, 646, 20); kiste(b, -430, 2310, 646, 4, 44, 'p_kiste_rot'); kiste(b, -800, 2010, 646, 33); neon(b, -900, 1956, 560, 0, 's_emblem', 180, 180, 'rot', 0); b.licht((-460, 2080, 730), 180, N['orange']); strassenlampe(b, -960, 2010, 646, 180, 130, 'warm', 180); dampf(b, -740, 2320, 646, 90, 170); b.licht((-880, 2280, 740), 150, N['gelb'])
# TURM 5  x -1100..-800, y 2360..2980, z 930: Wassertanks, dann die Treppe zur Krone
b.gruppe = 'dach5'
leib(-1100, 2360, -800, 2980, 930, 'w_haus_c', 'w_turm_b', hoch=560); leiter(b, -900, 2360, 646, 930)
for q in ((-1100, 2360, -940, 2368), (-860, 2360, -800, 2368), (-1100, 2368, -1092, 2980), (-1092, 2972, -800, 2980), (-808, 2368, -800, 2836)): b.box(q[0], q[1], 930, q[2], q[3], 958, 'm_dunkel', o='m_kante')
for x, y in ((-1040, 2480), (-1040, 2640)):
    with b.an(x, y, 930): b.dreh('m_rohr', [(0, 20), (44, 20), (46, 30), (46, 120), (30, 140), (0, 146)], 16, (96, 96)); [b.rohr('m_dunkel', [(34 * math.cos(a), 34 * math.sin(a), 0), (34 * math.cos(a), 34 * math.sin(a), 24)], 3, 5) for a in (.8, 2.4, 4, 5.5)]; clip(b, -38, -38, 0, 38, 38, 140)
b.licht((-900, 2600, 1010), 190, N['magenta']); kiste(b, -850, 2500, 930, 20); neon(b, -1096, 2760, 1040, 90, 's_zeichen', 150, 150, 'gelb', 220); strassenlampe(b, -840, 2440, 930, 90, 130, 'kalt', 180)
b.treppe(-800, 2840, -512, 2960, 930, 1200, 18, 'm_dunkel', 'e'); gelaender(b, (-800, 2842, 930), (-512, 2842, 1200), 40, clipp=False); gelaender(b, (-800, 2958, 930), (-512, 2958, 1200), 40, clipp=False)
for s in (2838, 2962): b.box(-800, s - 2, 900, -512, s + 2, 1250, 'x_clip'); roehre(b, [(-800, s, 916), (-512, s, 1186)], 'magenta', 2.4)
for i in range(4): b.licht((-760 + i * 74, 2900, 1010 + i * 70), 110, N['magenta'])
