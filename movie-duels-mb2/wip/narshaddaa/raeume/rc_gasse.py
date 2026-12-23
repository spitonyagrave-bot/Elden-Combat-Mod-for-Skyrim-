# GASSE  y -3000..-1200, Breite 380, mit Platz bei y -2300..-1700: eng, nass, laut
b.gruppe = 'gasse_w'
b.box(-1000, -3000, -220, 1000, -1200, 0, 'w_haus_c', False, o='f_gasse'); b.box(-998, -2998, -2600, 998, -1202, -220, 'w_turm_a', False, o='x_caulk')
# Haeuserzeilen: (y0, y1, Vorderkante, Hoehe, Bild)
W = [(-3000, -2760, -230, 520, 'w_haus_a'), (-2760, -2520, -190, 700, 'w_haus_c'), (-2520, -2300, -240, 460, 'w_haus_a')]
W2 = [(-1700, -1480, -210, 620, 'w_haus_c'), (-1480, -1200, -170, 480, 'w_haus_a')]
O = [(-3000, -2740, 200, 640, 'w_haus_c'), (-2740, -2500, 240, 430, 'w_haus_a'), (-2500, -2300, 180, 560, 'w_haus_a')]
O2 = [(-1700, -1440, 190, 440, 'w_haus_a'), (-1440, -1200, 170, 660, 'w_haus_c')]
for q, s in ((W + W2, -1), (O + O2, 1)):
    b.gruppe = 'gasse_w' if s < 0 else 'gasse_o'
    for y0, y1, x, h, t in q:
        a, e = (-1000, x) if s < 0 else (x, 1000); b.box(a, y0, 300, e, y1, h, t, False, o='f_dach'); b.box(a, y0, 0, e, y1, 300, 'w_haus_b', False, o='x_caulk')
        k = x - s * 5; b.kasten('m_dunkel', min(x, k - s * 9), y0, 292, max(x, k - s * 9), y1, 312, 3); b.kasten('m_schwarz', min(x, k), y0, h - 14, max(x, k), y1, h + 10, 2)
        for i in range(int((y1 - y0) / 90)): 
            if R.random() < .6: klima(b, x, y0 + 60 + i * 84, 330 + R.randrange(3) * 74, 90 if s < 0 else -90)
        if R.random() < .8: balkon(b, x, (y0 + y1) / 2 + R.uniform(-30, 30), 360 + R.randrange(2) * 100, 90 if s < 0 else -90, 120, 46, R.choice(('magenta', 'cyan', 'orange')))
        for i in range(2): rx = x - s * (10 + i * 10); yy = y0 + 16 + i * 14; b.rohr('m_rohr', [(rx, yy, 0), (rx, yy, h)], 5 - i, 7, fein=160)
# Platz: Rueckwand der Cantina (West) und Tor zum Hinterhof (Ost)
b.gruppe = 'platz'
b.wand('x', -300, -276, -2300, -1700, 0, 420, 'w_haus_a', [(-2064, 0, -1936, 128), (-2240, 56, -2110, 120), (-1890, 56, -1760, 120)], w='x_caulk'); b.box(-1000, -2300, 216, -300, -1700, 420, 'w_haus_a', False, o='f_dach', u='x_caulk')
b.wand('x', 470, 494, -2300, -1700, 0, 330, 'w_haus_d', [(-2070, 0, -1930, 150)], e='w_haus_d', o='m_kante'); 
for s in (-1, 1): b.box(180 if s < 0 else 190, -2300 if s < 0 else -1712, 0, 494, -2288 if s < 0 else -1700, 330, 'w_haus_b', False); b.box(-300, -2300 if s < 0 else -1712, 0, -190, -2288 if s < 0 else -1700, 420, 'w_haus_b', False)
b.gruppe = 'schilder'
# die Schilder: jedes mit eigenem Licht und Spiegelbild. Farben fuehren: kalt am Anfang, warm zum Casino hin
neon(b, -188, -2900, 210, 90, 's_hoch_cyan', 52, 208, 'cyan', 200, True, 0, 12); neon(b, 168, -2840, 176, -90, 's_teal', 128, 64, 'cyan', 170, boden=0); neon(b, 150, -2650, 250, 0, 's_hoch_rot', 50, 200, 'rot', 210, True, 0, 40); neon(b, -150, -2600, 300, 0, 's_hoch_gelb', 56, 224, 'gelb', 230, True, 0, 40)
neon(b, -236, -2410, 178, 90, 's_gruen_lang', 132, 66, 'gruen', 190, boden=0); neon(b, 120, -2430, 190, 0, 's_pfand', 96, 48, 'gruen', 150, True, 0, 10); neon(b, 177, -2380, 330, -90, 's_zeichen', 150, 150, 'gelb', 220)
neon(b, -272, -2000, 180, 90, 's_cantina', 236, 59, 'rot', 260, boden=0); neon(b, -260, -1800, 330, 90, 's_lila', 200, 100, 'lila', 260, boden=0); neon(b, 466, -2180, 230, -90, 's_drache', 150, 300, 'orange', 330, boden=0, weit=70); neon(b, 466, -1810, 200, -90, 's_kurse', 90, 180, 'orange', 160); neon(b, 466, -2000, 196, -90, 's_waffen', 120, 60, 'orange', 190, boden=0)
neon(b, -140, -1600, 262, 0, 's_hoch_mag', 54, 216, 'magenta', 240, True, 0, 40); neon(b, 140, -1520, 190, 0, 's_hotel', 104, 52, 'cyan', 150, True, 0, 30); neon(b, 164, -1330, 220, -90, 's_waben', 180, 45, 'orange', 200, boden=0); neon(b, -166, -1360, 200, 90, 's_emblem', 140, 140, 'rot', 220, boden=0); neon(b, 0, -1222, 300, 0, 's_pfeil', 150, 75, 'magenta', 200, True, 0)
b.gruppe = 'gasse_deko'
b.kasten('m_dunkel', -200, -1230, 330, 200, -1206, 352, 3); b.rohr('m_schwarz', [(-60, -1220, 334), (-60, -1220, 300)], 2, 5); b.rohr('m_schwarz', [(60, -1220, 334), (60, -1220, 300)], 2, 5)
for i in range(15):
    y = -2960 + i * 118; h = 210 + (i * 67) % 190
    if -2320 < y < -1690: kabel(b, (-276, y, 300), (470, y + 60, 260), 60, 2)
    else: kabel(b, (-200, y, h), (200, y + R.uniform(-60, 60), h + R.uniform(-40, 60)), 30, 1 + i % 3)
plane(b, -200, -2800, 196, -2700, 300, 268, 'm_plane', 46); plane(b, -300, -2140, -150, -1880, 176, 140, 'm_plane_rot', 10); plane(b, -190, -1500, 176, -1420, 282, 300, 'm_plane_rot', 40)
b.box(-190, -2574, 232, 180, -2526, 244, 'm_dunkel'); gelaender(b, (-190, -2572, 244), (180, -2572, 244), 38, clipp=False); gelaender(b, (-190, -2528, 244), (180, -2528, 244), 38, clipp=False); roehre(b, [(-190, -2575, 230), (180, -2575, 230)], 'magenta', 1.8); b.licht((0, -2590, 214), 120, N['magenta'])   # Steg ueber der Gasse
for x, y, yaw, sh in ((-228, -2880, 90, 'm_plane_rot'), (238, -2620, -90, 'm_plane'), (-208, -1590, 90, 'm_plane'), (188, -1570, -90, 'm_plane_rot')): markise(b, x, y, 146, yaw, 150, 54, sh)
# Staende unter den Markisen: Auslage, warmes Licht
for x, y, yaw, a in ((-226, -2880, 90, 'warm'), (236, -2620, -90, 'warm'), (-206, -1590, 90, 'warm'), (186, -1570, -90, 'warm')):
    with b.an(x, y, 0, yaw): b.kasten('m_holz', -66, -34, 0, 66, -8, 34, 2); clip(b, -66, -34, 0, 66, 0, 36); b.quad('s_auslage', (-64, -.8, 50), (64, -.8, 50), (64, -.8, 112), (-64, -.8, 112), (0, 0, 1, 1), fein=999); b.licht((0, -40, 84), 170, N[a]); [flasche(b, -56 + i * 9, -20 - (i * 7) % 9, 34, i) for i in range(12)]; pfuetze(b, 0, -90, 0, 'warm', 120, 120)
for x, y in ((-150, -2990), (150, -2480), (-226, -2320), (-120, -1690), (130, -1210 - 60)): dampf(b, x, y, 0, 80, 190)
for x, y, y2 in ((-206, -2700, 0), (-190, -2960, 1), (206, -2330, 0), (440, -1740, 1), (420, -2250, 0), (-250, -1740, 1), (-160, -1240, 0), (150, -1460, 1)):
    kiste(b, x, y, 0, x % 30, 44, 'p_kiste_rot' if y2 else 'p_kiste'); fass(b, x + (34 if x < 0 else -34), y + 26, 0, ('m_gelb', 'm_rohr')[y2]); 
kiste(b, 440, -1786, 0, 8, 44); kiste(b, 436, -1760, 44, 22, 40)
strassenlampe(b, 60, -2010, 0, 0, 180, 'kalt', 260); strassenlampe(b, -120, -1760, 0, 40, 180, 'warm', 200)
for x, y, z, yaw, s, w in ((-229, -2820, 90, 90, 'z_graf1', 130), (199, -2920, 110, -90, 'z_graf2', 150), (-239, -2350, 90, 90, 'z_plakat1', 60), (179, -2340, 100, -90, 'z_plakat2', 60), (469, -2100, 100, -90, 'z_graf3', 140), (-275, -2280, 90, 90, 'z_plakat2', 56), (-209, -1660, 90, 90, 'z_plakat1', 60), (189, -1660, 100, -90, 'z_graf1', 120), (-169, -1250, 90, 90, 'z_graf2', 90)):
    with b.an(x, y, z, yaw): flaeche(b, s, (-w / 2, -1), (w / 2, -1), -w / (4 if 'graf' in s else 2), w / (4 if 'graf' in s else 2), fein=999)
for x, y, f in ((-60, -2850, 'cyan'), (50, -2660, 'rot'), (-50, -2590, 'gelb'), (120, -2150, 'orange'), (-120, -2000, 'rot'), (-100, -1800, 'lila'), (40, -1600, 'magenta'), (0, -1300, 'orange')): pfuetze(b, x, y, 0, f, 110, 260, R.uniform(-12, 12))
# Muell, der eine Geschichte erzaehlt: ein umgekippter Stuhl neben Karten, ein Helm im Rinnstein
with b.an(-30, -2210, 12, 40, 90): stuhl(b, 0, 0, 0)
karten(b, 6, -2190, 1, 20); becher(b, 24, -2200, 0, um=True); becher(b, -10, -2170, 0, um=True); maske(b, -150, -1450, 0, 60, 1)
