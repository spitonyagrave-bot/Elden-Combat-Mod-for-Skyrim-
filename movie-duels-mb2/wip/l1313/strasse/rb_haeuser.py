# HAEUSERBLOECKE: Strasse x -700..-300, Ufer x 400..900, Platz (-500, 0), Querwege im Norden und Sueden
H = 1100; KL = 214     # KL: Hoehe der Innenraeume
b.gruppe = 'bloecke'
def oben(x0, y0, x1, y1, t='w_13_a', z0=300): b.box(x0, y0, z0, x1, y1, H, t, False, u='c_13', o='x_caulk')
def raum(x0, y0, x1, y1, z1, wand, boden, decke='c_13'):      # Innenhaut: duenne Schalen an Wand, Boden, Decke
    pass
# --- Suedost: Werkstatt x 0..376, y -1500..-900; Durchgang zur Strasse y -1000..-880
b.box(-300, -1640, 0, 400, -1500, 300, 'w_13_b', False); b.box(-300, -1500, 0, 0, -1000, 300, 'w_13_b', False, e='w_laden'); b.box(-300, -880, 0, 400, -500, 300, 'w_13_b', False)
b.wand('x', 376, 400, -1500, -880, 0, 300, 'w_13_b', [(-1330, 0, -1070, 190)], w='w_laden'); b.box(0, -1500, 256, 376, -1000, 300, 'x_caulk', False, u='c_13'); b.box(-300, -1000, 150, 376, -880, 300, 'w_13_b', False, u='c_13')
oben(-300, -1640, 400, -500, 'w_13_c')
b.box(0, -500, 0, 400, -180, 300, 'w_13_b', False); oben(0, -500, 400, -180); b.box(0, 180, 0, 400, 500, 300, 'w_13_b', False); oben(0, 180, 400, 500)
b.box(0, -180, 230, 400, 180, 300, 'm_dunkel', False, u='c_13'); oben(0, -180, 400, 180, 'w_13_c')              # Torhaus zwischen Platz und Ufer
# --- Nordost: Waescherei x -276..376, y 650..1150, Hinterraum y 1174..1400
b.box(-300, 500, 0, 400, 650, 300, 'w_13_b', False, n='w_fliesen'); b.box(-300, 1400, 0, 400, 1500, 300, 'w_13_b', False, s='w_laden')
b.wand('x', -300, -276, 650, 1400, 0, 300, 'w_13_b', [(760, 0, 888, 128)], e='w_fliesen'); b.wand('x', 376, 400, 650, 1400, 0, 300, 'w_13_b', [(930, 0, 1058, 128)], w='w_fliesen')
b.wand('y', 1150, 1174, -276, 376, 0, 300, 'w_fliesen', [(210, 0, 306, 118)], n='w_laden'); b.box(-276, 650, KL, 376, 1400, 300, 'x_caulk', False, u='c_13')
oben(-300, 500, 400, 1500, 'w_13_a'); 
# --- Norden: Riegel und Terminal 24 (x -700..900, y 1900..2500)
b.box(-300, 1760, 0, 400, 1900, 300, 'w_13_b', False, n='w_schacht'); oben(-300, 1760, 400, 1900, 'w_13_c')
b.wand('y', 1880, 1900, -700, -300, 0, 300, 'w_13_b', [(-590, 0, -410, 160)], n='w_schacht'); b.wand('y', 1880, 1900, 400, 900, 0, 300, 'w_13_b', [(560, 0, 740, 160)], n='w_schacht'); oben(-700, 1880, -300, 1900, 'w_13_b'); oben(400, 1880, 900, 1900, 'w_13_b')
b.box(-724, 1880, 0, -700, 2524, 300, 'w_schacht', False); b.box(900, 1880, 0, 924, 2524, 300, 'w_schacht', False); b.box(-700, 2500, 0, 900, 2524, 300, 'w_schacht', False); b.box(-724, 1900, 268, 924, 2524, 300, 'x_caulk', False, u='c_13'); oben(-724, 1900, 924, 2700, 'w_schacht'); b.box(-724, 2524, 0, 924, 2700, 300, 'x_caulk', False, e='w_schacht')
# --- Sueden: Riegel mit Tor am Ende des Ufers
b.box(-724, -2100, 0, 400, -1900, 300, 'w_13_b', False); oben(-724, -2100, 400, -1900, 'w_13_c'); b.box(X0, -2500, 0, 900, -2100, H, 'w_schacht', False); b.box(400, -2100, 0, 900, -2060, H, 'w_schacht', False)
# --- Westen: Cantina x -1900..-1000, y -400..400; Laeden an der Strasse; Hof x -1500..-724, y -1500..-900
NI = [(-1360, 0, -1190, 150)]
b.box(X0, -2100, 0, -724, -1900, H, 'w_13_c', False); b.box(X0, -1900, 0, -1400, -1500, H, 'w_13_c', False); b.box(-1400, -1640, 0, -700, -1500, 300, 'w_13_b', False); oben(-1400, -1640, -700, -1500, 'w_13_a'); b.box(-1400, -1900, 0, -1240, -1640, H, 'w_13_c', False, e='w_tunnel')
b.wand('x', -724, -700, -1500, -900, 0, 300, 'w_13_b', [(-1270, 0, -1130, 170)]); b.box(-724, -1500, 300, -700, -900, 620, 'w_13_a', False)
b.box(X0, -1500, 0, -1500, -900, H, 'w_13_c', False)
# y -900..-500 (zwei Laeden zur Strasse), y 500..1500 (vier Laeden, oben das Buero der Haendlerin)
def zeile_west(y0, y1, laeden, t):
    b.wand('x', -724, -700, y0, y1, 0, 300, 'w_13_b', [(y - 85, 0, y + 85, 150) for y in laeden], w='x_caulk'); b.platte(-1000, y0, -724, y1, 0, 300, 'w_laden', [(-834, y - 100, -724, y + 100) for y in laeden], False)
    for y in laeden: b.box(-834, y - 100, 150, -724, y + 100, 300, 'x_caulk', False, u='c_13')
zeile_west(-900, -500, (-800, -610), 'w_13_a'); b.box(X0, -900, 0, -1000, -424, H, 'w_13_c', False); oben(-1000, -900, -700, -500, 'w_13_a')
zeile_west(880, 1500, (980, 1180, 1390), 'w_13_c'); b.box(X0, 880, 0, -1000, 1500, H, 'w_13_c', False); oben(-1000, 880, -700, 1500, 'w_13_c')
# Buero: x -976..-724, y 524..856, Boden z 176
b.box(-1000, 500, 0, -700, 880, 176, 'w_13_b', False, o='f_teppich'); b.wand('y', 500, 524, -1000, -700, 176, 400, 'w_13_b', [(-920, 176, -820, 296)], n='w_laden'); b.wand('x', -724, -700, 524, 880, 176, 400, 'w_13_b', [(600, 226, 780, 306)], w='w_laden'); b.box(-1000, 524, 176, -976, 880, 400, 'w_laden', False); b.box(-976, 856, 176, -724, 880, 400, 'w_laden', False)
b.box(-1000, 500, 330, -724, 880, 400, 'x_caulk', False, u='c_13'); b.box(-1000, 500, 400, -700, 880, H, 'w_13_a', False, u='c_13'); b.box(X0, 424, 0, -1000, 880, H, 'w_13_c', False)
b.box(X0, 1500, 0, -1240, 1760, H, 'w_13_c', False, e='w_tunnel'); b.box(X0, 1760, 0, -700, 1900, H, 'w_13_c', False, e='w_13_b'); b.box(X0, 1900, 0, -724, 2700, H, 'x_caulk', False)
# Cantina-Schale
b.wand('x', -1000, -976, -424, 424, 0, 300, 'w_13_b', [(-70, 0, 70, 136), (-300, 60, -150, 126), (150, 60, 300, 126)], w='w_trommel'); b.box(X0, -424, 0, -1900, 424, H, 'x_caulk', False, e='w_trommel'); b.box(-1900, -424, 0, -1000, -400, 300, 'x_caulk', False, n='w_trommel'); b.box(-1900, 400, 0, -1000, 424, 300, 'x_caulk', False, s='w_trommel'); b.box(-1900, -424, 220, -1000, 424, 300, 'x_caulk', False, u='c_gasse'); oben(-1900, -500, -1000, 500, 'w_13_c')
b.box(-1000, -500, 0, -976, -424, 300, 'w_13_b', False); b.box(-1000, 424, 0, -976, 500, 300, 'w_13_b', False)
# ueber den Treppen und der Strasse bleibt es offen bis unter die Decke
# --- der Rundbau mitten auf dem Platz (Joels Bild 2)
b.gruppe = 'trommel'
TR = 214; b.prisma([(-500 + TR * math.cos(i * math.pi / 8), TR * math.sin(i * math.pi / 8)) for i in range(16)], 0, 3300, 'x_caulk', detail=False)
with b.an(-500, 0, 0):
    b.dreh('w_13_b', [(TR + 2, 0), (TR + 2, 170)], 32, (268, 320), um=5); b.dreh('m_dunkel', [(TR + 2, 170), (TR + 44, 180), (TR + 44, 200), (TR + 20, 212), (TR + 6, 216)], 32, (128, 64)); b.dreh('l_gelb', [(TR + 45, 184), (TR + 45, 192)], 32)
    for i, z in enumerate((216, 620)):
        b.dreh('w_trommel', [(TR + 6, z), (TR + 6, z + 340)], 32, (400, 340), um=4); b.dreh('m_dunkel', [(TR + 6, z + 340), (TR + 34, z + 350), (TR + 34, z + 392), (TR + 6, z + 404)], 32, (128, 64)); b.dreh('l_' + ('cyan', 'orange')[i], [(TR + 35, z + 366), (TR + 35, z + 374)], 32)
    b.dreh('w_schacht', [(TR + 6, 1024), (TR + 6, 3300)], 24, (560, 560), um=3)
    for a in range(0, 360, 45): b.licht(((TR + 70) * math.cos(math.radians(a)), (TR + 70) * math.sin(math.radians(a)), 178), 150, N['gelb']); b.licht(((TR + 90) * math.cos(math.radians(a + 22)), (TR + 90) * math.sin(math.radians(a + 22)), 590), 170, N['cyan'])
    b.prisma([((TR + 5) * math.cos(i * math.pi / 8), (TR + 5) * math.sin(i * math.pi / 8)) for i in range(16)], 0, 216, 'x_clip')
for z in (1100, ): b.licht((-500, -330, 1160), 700, (.6, .95, .9)); b.licht((-500, 330, 1160), 700, (.6, .95, .9))     # Licht durch das Loch der Decke
# --- Stuetzen der Oberstadt, quer durch die Haeuser
b.gruppe = 'stuetzen'
for x, y in ((-700, -1420), (-300, 1240), (400, -640), (400, 1330), (-700, 840), (400, 400), (900, -640), (900, 520)): stuetze(b, x, y, -130 if x == 900 else 0, 1100, 58 if x != 900 else 70)
