# INNENRAEUME auf Strassenhoehe: Werkstatt, Waescherei, Cantina, Laeden, Buero, Hof, Terminal
# --- WERKSTATT x 0..376, y -1500..-1000 (+ Durchgang -1000..-880): offenes Tor zum Ufer
b.gruppe = 'werkstatt'
b.box(-300, -1500, 0, 400, -880, 1, 'x_caulk', o='f_platte')
speeder(b, 230, -1200, 0, 100, 'm_rot', False); werkbank(b, 130, -1470, 0, 180, 190); werkbank(b, 28, -1240, 0, 90, 160)
for i, (x, y) in enumerate(((320, -1450), (330, -1400), (60, -1040), (60, -1090))): fass(b, x, y, 0, ('m_gelb', 'm_rohr', 'm_rot')[i % 3])
for x, y, z, s in ((300, -1060, 0, 48), (348, -1058, 0, 44), (322, -1060, 48, 40)): kiste(b, x, y, z, x % 20, s)
with b.an(230, -1200, 0):   # Kettenzug mit Triebwerk ueber dem Speeder
    b.kasten('m_gelb', -150, -8, 236, 140, 8, 250, 2); b.rohr('m_stahl', [(20, 0, 236), (20, 0, 176)], 1.6, 5); b.rohr('m_rohr', [(-34, 0, 160), (40, 0, 160), (66, 0, 160)], [18, 19, 10], 12, kappen=True); b.rohr('m_kabel', [(66, 0, 160), (90, 10, 140), (92, 16, 90), (70, 10, 72)], 2, 6)
for x, y in ((190, -1440), (90, -1200), (290, -1240)): lampe(b, (x - 40, y, 250), (x + 40, y, 250), 'l_warm', 6, 5); b.licht((x, y, 220), 260, N['warm'])
strahl(b, (230, -1200, 250), 16, (230, -1200, 2), 90, 'x_strahl_warm', 2); regal(b, 372, -1330 - 90, 0, 90, 130, 150, 30, R); neon(b, 4, -1420, 150, 90, 's_klein2', 70, 35, 'gelb', 90); b.licht((170, -1160, 50), 90, N['orange'], 35)
for x in (-240, -60, 200): lampe(b, (x, -940, 148), (x + 50, -940, 148), 'l_gruen' if x < 0 else 'l_warm', 4, 4); b.licht((x + 25, -940, 120), 130, N['gruen' if x < 0 else 'warm'])
kiste(b, -200, -905, 0, 6, 40); fass(b, -130, -976, 0, 'm_rohr'); b.rohr('m_rohr', [(-300, -892, 130), (376, -892, 130)], 7, 8, fein=140)
# --- WAESCHEREI x -276..376, y 650..1150: Trommeln, Waesche an Leinen, Dampf; hinten die Tuer, die keiner erwaehnt
b.gruppe = 'waesche'
b.box(-300, 650, 0, 400, 1400, 1, 'x_caulk', o='f_cantina')
for i in range(6): maschine(b, -180 + i * 78, 654, 1, 180)
theke(b, 60, 900, 1, 0, 220, 34, 40, 'm_hell', 'm_stahl', 'cyan'); [b.kasten(('m_stoff', 'm_hell', 'm_leder', 'm_plane')[i % 4], -30 + i * 34, 888, 41, -6 + i * 34, 912, 50 + i % 3 * 5, 2) for i in range(6)]
for j, y in enumerate((800, 1010, 1080)):
    b.seil('m_kabel', (-270, y, 170), (370, y + 10, 172), 8, 1, 8, 5)
    for i in range(7):
        x = -220 + i * 88 + j * 20
        if x < 350 and (i + j) % 3: plane(b, x - 24, y + 2, x + 24, y + 5, 160, 158, 'm_stoff', 0, 1) if False else [b.quad(('m_stoff', 'm_plane', 'm_hell', 'm_plane_rot')[(i + j) % 4], *(q if k else q[::-1]), (0, 0, 1, 1), fein=40) for k in (0, 1) for q in [((x - 24, y + 4 + 3 * k, 104 + i * 5 % 14), (x + 24, y + 7 + 3 * k, 100 + i * 5 % 14), (x + 24, y + 5 + k, 163), (x - 24, y + 5 + k, 163))]]
for x, y, h in ((-150, 720, 150), (60, 726, 170), (240, 720, 140), (320, 1100, 160)): dampf(b, x, y, 0, 100, h)
for x, y in ((-180, 760), (60, 760), (290, 780), (-160, 1020), (80, 1040), (310, 1000)): lampe(b, (x - 46, y, 208), (x + 46, y, 208), 'l_kalt', 6, 4); b.licht((x, y, 180), 230, (.7, 1, .98))
for i in range(5): kiste(b, -250, 940 + i * 40, 1, 0, 34, 'p_kiste') if i % 2 == 0 else None
for x in (-90, 180): b.rohr('m_rohr', [(x, 650, 196), (x, 1150, 196)], 8, 8, fein=130)
tuerbogen(b, 258, 1162, 1, 0, 96, 118, 'm_dunkel', 'rot') if False else None
with b.ent(classname='func_door', targetname='ow13_waesche', angle=0, speed=90, wait=4, lip=6, team='ow13_w'): b.box(210, 1158, 1, 306, 1166, 118, 't_tuer', False)
# Hinterraum: Ware der Pykes, Zaehltisch, Karte der Rinne
for x, y, z, s, a in ((-240, 1360, 1, 50, 0), (-186, 1364, 1, 46, 1), (-232, 1310, 1, 44, 1), (-240, 1360, 51, 40, 0), (340, 1366, 1, 48, 1), (338, 1310, 1, 44, 0)): kiste(b, x, y, z, x % 20, s, ('p_kiste', 'p_kiste_rot')[a])
tisch(b, 40, 1290, 1, 0, 150, 60, 34, 'm_holz'); [b.kasten('m_gold', -10 + i * 13, 1276 + i * 7 % 22, 35, -1 + i * 13, 1284 + i * 7 % 22, 38 + i % 3 * 3, .5) for i in range(8)]; stuhl(b, 40, 1338, 1, 0); b.licht((40, 1280, 130), 260, N['bern']); lampe(b, (10, 1290, 208), (70, 1290, 208), 'l_bern', 6, 5); strahl(b, (40, 1290, 204), 16, (40, 1290, 36), 60, 'x_strahl_warm', 2)
with b.an(-90, 1250, 1): b.kasten('p_kiste', -34, -22, 0, 34, 22, 26, 2, flaechen={'o': (None, None)}); b.quad('l_orange', (-30, -18, 22), (30, -18, 22), (30, 18, 22), (-30, 18, 22), fein=99); clip(b, -34, -22, 0, 34, 22, 28); b.licht((0, 0, 46), 110, N['orange'])
neon(b, 40, 1396, 140, 0, 's_rinne', 90, 90, 'cyan', 130); b.licht((-180, 1220, 170), 150, N['rot']); b.licht((290, 1230, 170), 170, N['warm'])
# --- CANTINA "BG-RT" x -1900..-1000, y -400..400, Decke 220
b.gruppe = 'cantina'
b.box(-1900, -400, 0, -976, 400, 1, 'x_caulk', o='f_cantina'); tuerbogen(b, -988, 0, 0, 90, 140, 136, 'm_bronze', 'orange')
for y in (-225, 225): b.quad('x_glas', (-990, y + 75, 60), (-990, y - 75, 60), (-990, y - 75, 126), (-990, y + 75, 126)); clip(b, -1000, y - 75, 60, -976, y + 75, 126); b.licht((-940, y, 96), 130, N['warm']); pfuetze(b, -900, y, 0, 'warm', 110, 150, 90)
# lange Theke an der Westwand, davor Hocker, dahinter Flaschen vor einem Bernstein-Fenster
theke(b, -1770, 0, 1, 90, 460, 40, 42, 'm_holz', 'm_bronze', 'orange')
for i in range(9): hocker(b, -1716, -200 + i * 50, 1, rot=i % 2 == 0)
b.kasten('m_dunkel', -1900, -240, 0, -1866, 240, 44, 2); clip(b, -1900, -240, 0, -1866, 240, 200); b.quad('l_bern', (-1897, -230, 60), (-1897, 230, 60), (-1897, 230, 178), (-1897, -230, 178), fein=999) if False else b.box(-1900, -236, 56, -1896, 236, 182, 'l_bern')
for zz in (62, 100, 138): b.kasten('m_schwarz', -1896, -238, zz - 4, -1872, 238, zz, 0); [flasche(b, -1884 + i % 3 * 5, -226 + i * 15, zz, i * 3 + int(zz)) for i in range(31)]
for y in (-160, 0, 160): b.licht((-1820, y, 130), 260, N['bern']); b.licht((-1740, y, 190), 170, N['warm'])
b.dreh('m_dunkel', [(0, 0)], 3) if False else None
for i, y in enumerate((-180, -60, 60, 180)): laterne(b, -1770, y, 126, 20, .7, 120, None)
# Buehne in der Nordwestecke fuer die Band: Podest, Verstaerker, Trommeln, Standmikrofon aus Rohr
b.prisma([(-1660, 400), (-1660, 300), (-1590, 240), (-1370, 240), (-1300, 300), (-1300, 400)], 0, 18, 'm_holz'); roehre(b, [(-1662, 300, 14), (-1590, 238, 14), (-1370, 238, 14), (-1298, 300, 14)], 'magenta', 1.6); neon(b, -1480, 394, 150, 0, 's_bogen', 200, 100, 'lila', 260)
for x in (-1630, -1330): b.kasten('m_schwarz', x - 16, 350, 18, x + 16, 384, 92, 3); [b.dreh('m_dunkel', [(0, 0)], 3) if False else None]; clip(b, x - 16, 350, 0, x + 16, 384, 92)
with b.an(-1400, 350, 18):    # Trommelsatz
    for dx, dy, r, h in ((0, 0, 16, 20), (-26, -8, 10, 26), (24, -10, 9, 28), (6, 24, 13, 24)): 
        with b.an(dx, dy, 0): b.dreh('m_rot', [(r, 4), (r + 1, 5), (r + 1, h - 1), (r, h), (0, h)], 14, (48, 48)); b.dreh('m_gold', [(r + 1.4, h - 3), (r + 1.4, h - 1)], 14)
    [b.dreh('m_gold', [(0, 0)], 3) if False else None]
with b.an(-1560, 320, 18): b.kasten('m_schwarz', -34, -10, 30, 34, 10, 37, 2); b.quad('p_konsole', (-32, -9, 37.4), (32, -9, 37.4), (32, 9, 37.4), (-32, 9, 37.4), (0, 0, 2, .5)); [b.rohr('m_stahl', [(s * 26, 0, 0), (-s * 20, 0, 30)], 1.6, 6) for s in (-1, 1)]     # Tastenbrett
for x, f in ((-1560, 'cyan'), (-1480, 'magenta'), (-1400, 'orange')): b.licht((x, 270, 196), 190, N[f], ziel=(x, 320, 18), radius=48); strahl(b, (x, 280, 216), 8, (x, 318, 18), 44, 'x_strahl', 2)
# Nischen im Sueden, Tische in der Mitte, Sabacc hinten
for i, (x, f) in enumerate(((-1640, 'magenta'), (-1440, 'cyan'), (-1240, 'gruen'), (-1080, 'orange'))):
    with b.an(x, -372, 1, 180): sofa(b, 0, 0, 0, 0, 110 if i < 3 else 90)
    tisch(b, x, -308, 1, 0, 64, 40, 28, 'm_holz'); becher(b, x - 12, -310, 29); becher(b, x + 14, -304, 29); b.kasten('m_bronze', x + 88, -400, 0, x + 98, -300, 120, 3) if i < 3 else None; clip(b, x + 88, -400, 0, x + 98, -300, 120) if i < 3 else None; b.licht((x, -320, 110), 150, N[f]); roehre(b, [(x - 70, -330, 128), (x + 70, -330, 128)], f, 1.6)
spieltisch(b, -1130, 270, 1, 0, None, (0, 72, 144, 216, 288)); laterne(b, -1130, 270, 130, 20, .9, 170, 32)
for x, y in ((-1560, -110), (-1430, 60), (-1300, -120), (-1180, 40), (-1570, 110)): tisch(b, x, y, 1, 30, 54, 54, 28, 'm_holz'); [hocker(b, x + 46 * math.cos(a), y + 46 * math.sin(a), 1, rot=False) for a in (0.3, 2.4, 4.5)]; becher(b, x + 8, y - 6, 29); becher(b, x - 10, y + 8, 29, um=(x == -1300)); b.licht((x, y, 150), 130, N['warm'])
for x in (-1700, -1450, -1200): b.kasten('m_dunkel', x - 9, -400, 204, x + 9, 400, 220, 2)
for y in (-250, 100): b.rohr('m_rohr', [(-1900, y, 200), (-1000, y, 200)], 9, 8, fein=150)
for x, y in ((-1350, -30), (-1600, 0), (-1150, 200)): dampf(b, x, y, 90, 260, 90)
helm(b, -1880, 180, 142, 90, 'm_rohr'); helm(b, -1880, -190, 142, 90, 'm_gelb')
for x, z, s in ((-1160, 110, 'z_plakat1'), (-1240, 110, 'z_plakat2')):
    with b.an(x, 398, z): flaeche(b, s, (-28, -1), (28, -1), -28, 28, fein=999)
# --- LAEDEN an der Strasse (offen nach Osten): Raum x -834..-724, je 200 breit
b.gruppe = 'laeden'
def laden(y, f, art):
    nische(b, -712, y, 0, 90, 170, 110, 150, 'w_laden', f); b.box(-834, y - 100, 0, -700, y + 100, 1, 'x_caulk', o='f_platte')
    with b.an(-712, y, 1, 90):      # -y = Strasse, +y = hinten
        theke(b, 0, 16, 0, 0, 160, 26, 38, 'm_rohr', 'm_stahl', f if f != 'kalt' else 'cyan')
        art()
def grill():
    for i in range(3): spiess(b, -54 + i * 26, 92, 34); 
    b.kasten('m_schwarz', -80, 76, 0, 10, 112, 34, 2); b.quad('m_kohle_an', (-76, 78, 34.4), (6, 78, 34.4), (6, 110, 34.4), (-76, 110, 34.4), fein=99); b.licht((-34, 70, 60), 170, N['orange'], 35); [becher(b, 20 + i * 12, 14, 38) for i in range(4)]; b.kasten('m_holz', 30, 90, 0, 80, 114, 60, 2); [b.kasten('m_plane', 34 + i * 15, 92, 60, 46 + i * 15, 108, 70, 3) for i in range(3)]; dampf(b, -34, 80, 60, 70, 90)
def waffen(): gewehre(b, -30, 112, 60, 0, 5); gewehre(b, 50, 112, 60, 0, 3); kiste_lang(b, -40, 90, 0, 0, 80, 26, 30); [b.kasten('m_schwarz', -60 + i * 30, 10, 38, -44 + i * 30, 15, 42, .8) for i in range(5)]
def schrott(): 
    for i in range(5): droide(b, -60 + i * 30, 96, 60 + i % 2 * 26) if i % 2 == 0 else None
    regal(b, 0, 114, 0, 0, 160, 130, 26, R); [b.dreh('m_rohr', [(0, 0)], 3) if False else b.kasten(('m_rohr', 'm_gelb', 'm_stahl')[i % 3], -70 + i * 24, 8, 38, -56 + i * 24, 20, 44 + i % 3 * 4, 1.5) for i in range(6)]
def kredit(): b.kasten('m_dunkel', -70, 100, 0, 70, 114, 130, 2); b.quad('s_kurse', (-40, 99, 50), (40, 99, 50), (40, 99, 126), (-40, 99, 126), (0, 0, 1, .5), fein=99); [b.rohr('m_stahl', [(-76 + i * 19, 16, 38), (-76 + i * 19, 16, 148)], 1.6, 5) for i in range(9)]; b.licht((0, 60, 90), 120, N['gruen'])
def medizin(): regal(b, -20, 114, 0, 0, 120, 130, 24, R); tank(b, 62, 92, 0, 0, 14, 110, None, 'x_holo', (.35, .9, .8), 70); [flasche(b, -60 + i * 14, 14, 38, i) for i in range(9)]
laden(-800, 'orange', schrott); laden(-610, 'warm', grill); laden(980, 'kalt', medizin); laden(1180, 'rot', waffen); laden(1390, 'gruen', kredit)
for y in (-640, -580): hocker(b, -676, y, 0, rot=False)
markise(b, -700, -610, 158, 90, 190, 60, 'm_plane_rot'); markise(b, -700, 1180, 158, 90, 180, 50, 'm_plane')
# --- BUERO der Haendlerin: Treppe an der Westwand des Platzes, Galerie, Raum x -976..-724, y 524..856, Boden 176
b.gruppe = 'buero'
b.box(-976, 440, 160, -760, 500, 176, 'm_dunkel', False, o='f_gitter'); b.treppe(-976, 180, -900, 440, 0, 176, 11, 'm_dunkel', 'n'); b.box(-976, 440, 0, -960, 500, 160, 'm_dunkel')
gelaender(b, (-898, 440, 176), (-764, 440, 176), 40); gelaender(b, (-762, 442, 176), (-762, 498, 176), 40); gelaender(b, (-898, 186, 14), (-898, 436, 176), 40); b.box(-901, 180, 0, -895, 440, 216, 'x_clip')
[b.rohr('m_schwarz', [(x, 446, 0), (x, 446, 160)], 4, 6) for x in (-890, -770)]; tuerbogen(b, -870, 512, 176, 0, 100, 120, 'm_dunkel', 'lila'); neon(b, -870, 496, 322, 0, 's_auge', 70, 70, 'lila', 170)
b.box(-976, 524, 176, -724, 856, 177, 'x_caulk', o='f_teppich'); b.quad('x_glas', (-712, 780, 226), (-712, 600, 226), (-712, 600, 306), (-712, 780, 306)); clip(b, -724, 600, 226, -700, 780, 306)
tisch(b, -860, 720, 177, 0, 130, 56, 32, 'm_holz', 'm_gold'); stuhl(b, -860, 768, 177, 0); stuhl(b, -860, 668, 177, 180); b.quad('s_holo_tisch', (-890, 700, 214), (-830, 700, 214), (-830, 740, 214), (-890, 740, 214), (0, 0, 1, 1), fein=99); b.licht((-860, 720, 240), 150, N['lila'])
for i, s in enumerate(('s_kurse', 's_rinne', 's_fahndung', 's_teal')): monitor(b, -930 + i * 48, 846, 290 - i % 2 * 40, 0, s, 42, 36, 8, 0)
regal(b, -976, 640, 177, 90, 130, 130, 24, R); b.licht((-900, 810, 280), 170, N['cyan']); b.licht((-790, 600, 290), 170, N['magenta']); lampe(b, (-880, 700, 328), (-830, 700, 328), 'l_lila', 6, 4)
# --- HOF x -1500..-724, y -1500..-900: Schuldeneintreiber, Feuer, hinten die Tuer des Hideouts
b.gruppe = 'hof'
tuerbogen(b, -712, -1200, 0, 90, 140, 170, 'm_dunkel', 'orange')
HX = -1496
b.kasten('m_dunkel', HX - 2, -1290, 0, HX + 22, -1262, 210, 4); b.kasten('m_dunkel', HX - 2, -1138, 0, HX + 22, -1110, 210, 4); b.kasten('m_dunkel', HX - 2, -1290, 180, HX + 26, -1110, 214, 5); b.box(-1500, -1262, 0, -1490, -1138, 180, 't_tuer'); clip(b, HX, -1290, 0, HX + 22, -1262, 210); clip(b, HX, -1138, 0, HX + 22, -1110, 210)
b.kasten('l_rot', HX + 22, -1106, 100, HX + 26, -1098, 112, 0); b.licht((HX + 60, -1200, 150), 210, N['orange']); lampe(b, (HX + 24, -1240, 196), (HX + 24, -1160, 196), 'l_orange', 4, 3, richtung=(1, 0, 0))
b.box(-1500, -1500, 0, -724, -900, 1, 'x_caulk', o='f_tunnel')
fass_feuer(b, -1130, -1200, 1, 300); fass_feuer(b, -820, -1440, 1, 200)
for x, y, z, s, a in ((-1440, -1450, 1, 56, 0), (-1380, -1454, 1, 50, 1), (-1440, -1450, 57, 44, 1), (-1440, -960, 1, 52, 1), (-1384, -944, 1, 48, 0), (-800, -940, 1, 50, 0), (-860, -936, 1, 44, 1)): kiste(b, x, y, z, x % 24, s, ('p_kiste', 'p_kiste_rot')[a])
zelt(b, -1240, -1430, 1, 0, 'm_plane_rot'); speeder(b, -960, -1020, 1, 30, 'm_gelb'); hocker(b, -1080, -1230, 1, rot=False); hocker(b, -1160, -1150, 1, rot=False); becher(b, -1096, -1180, 1); klima(b, -1100, -902, 180, 0); klima(b, -1290, -902, 240, 0)
for x, y, z, yaw, s, w in ((-1300, -902, 110, 0, 'z_graf3', 190), (-1050, -1498, 110, 180, 'z_graf1', 170), (-1498, -1380, 110, 90, 'z_plakat2', 64)):
    with b.an(x, y, z, yaw): flaeche(b, s, (-w / 2, -1), (w / 2, -1), -w / (4 if 'graf' in s else 2), w / (4 if 'graf' in s else 2), fein=999)
neon(b, -1000, -1494, 260, 180, 's_kredit', 120, 60, 'gruen', 230, boden=1); strassenlampe(b, -1330, -1080, 1, 200, 180, 'warm', 260); [kabel(b, (-1500, y, 330 + y % 90), (-730, y + 60, 300 + y % 70), 40, 2) for y in (-1440, -1300, -1150, -1000)]
for x, y, s, f in ((-1300, -1200, 420, 'gruen'), (-900, -1200, 400, 'cyan'), (-1100, -1350, 330, 'orange')): b.licht((x, y, 380), s, tuple(.45 + .55 * c for c in N[f]))
# --- TERMINAL 24 x -700..900, y 1900..2500: Aufzuege, Abfahrtstafel, Kontrollschranke
b.gruppe = 'terminal'
b.box(-700, 1900, 0, 900, 2500, 1, 'x_caulk', o='f_platte')
for x in (-450, -50, 350, 700):
    for y in (2060, 2340): b.kasten('m_dunkel', x - 16, y - 16, 0, x + 16, y + 16, 268, 4); clip(b, x - 16, y - 16, 0, x + 16, y + 16, 268); b.kasten('l_blau', x - 17, y - 5, 40, x + 17, y + 5, 170, 0)
for i, x in enumerate((-560, -250, 150, 560)):       # vier Aufzuege in der Nordwand, einer defekt
    b.kasten('m_dunkel', x - 80, 2478, 0, x - 62, 2502, 190, 3); b.kasten('m_dunkel', x + 62, 2478, 0, x + 80, 2502, 190, 3); b.kasten('m_dunkel', x - 80, 2476, 160, x + 80, 2502, 192, 3); b.box(x - 62, 2492, 1, x + 62, 2500, 160, 't_tuer'); f = 'rot' if i == 2 else 'gruen'; b.kasten('l_' + f, x - 40, 2473, 172, x + 40, 2476, 180, 0); b.licht((x, 2440, 150), 160, N[f if i == 2 else 'kalt'])
for x in (-350, 250, 700): neon(b, x, 2200, 236, 0, 's_terminal', 260, 33, 'blau', 230, True); 
neon(b, -50, 2100, 214, 0, 's_kurse', 130, 100, 'orange', 200, True); 
for y in (2010, 2250, 2430):
    for x in range(-600, 900, 300): lampe(b, (x - 60, y, 266), (x + 60, y, 266), 'l_kalt', 7, 4) if (x + y) % 7 else None; b.licht((x, y, 230), 250, (.75, .92, 1), 35 if (x, y) == (0, 2250) else None)
for x in (-620, -480, 480, 820): kiste_lang(b, x, 2300, 1, 90 if x % 3 else 0, 100, 40, 34)
for x, y in ((-560, 2130), (-420, 2130), (420, 2140), (560, 2420)): 
    with b.an(x, y, 1): b.kasten('m_rohr', -60, -14, 14, 60, 14, 20, 2); b.kasten('m_schwarz', -50, -10, 0, -44, 10, 14, 0); b.kasten('m_schwarz', 44, -10, 0, 50, 10, 14, 0); clip(b, -60, -14, 0, 60, 14, 20)
with b.an(500, 1990, 1):   # Kontrolle: zwei Schranken, Pult, Kontor
    konsole(b, -40, 10, 0, 90, 80, ('s_fahndung', 's_kurse'), licht='l_blau', farbe=N['blau']); neon(b, 150, -30, 170, 0, 's_kontrolle', 180, 45, 'blau', 200, True); [b.kasten('m_warn', 40 + i * 170, -20, 36, 160 + i * 170, -14, 46, 1) for i in (0,)]; b.kasten('m_gelb', 30, -28, 0, 44, -6, 52, 2); clip(b, 30, -28, 0, 44, -6, 52)
for x in (-500, 100, 400, 650): b.quad('s_fahndung' if x == 100 else 'z_plakat1', (x - 34, 2499 if False else 1903, 90), (x - 34, 1903, 90), (x + 34, 1903, 158), (x - 34, 1903, 158), fein=999) if False else None
