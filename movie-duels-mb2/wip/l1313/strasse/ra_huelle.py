# HUELLE, SCHACHT, FERNE.  x 900..3300 Schacht, darueber x < 900 die Decke der naechsten Ebene
b.gruppe = 'ferne'
X0, Y0, Z0, X1, Y1, Z1 = -2064, -3700, -2600, 3500, 3700, 3400
for q in ((X0 - 32, Y0, Z0, X0, Y1, Z1), (X1, Y0, Z0, X1 + 32, Y1, Z1), (X0, Y0 - 32, Z0, X1, Y0, Z1), (X0, Y1, Z0, X1, Y1 + 32, Z1), (X0, Y0, Z1, X1, Y1, Z1 + 32)): b.box(*q, 'himmel', detail=False)
b.box(X0, Y0, Z0 - 32, X1, Y1, Z0, 'x_caulk', o='m_schwarz', detail=False)
b.box(900, Y0, Z0, X1, Y1, -1150, 'x_nebel_tief'); b.box(X0, Y0, -1150, X1, Y1, Z1, 'x_nebel')      # Dunst ueberall, unten dichter
# Westufer: alles unter der Strasse ist Fels, Beton und Leitungen; der Tunnelmund liegt bei y -80..80, z -380..-210
LOCH = [(-1240, -1900, -700, -1640), (-1240, 1500, -700, 1760)]                      # Treppenschaechte im Strassenboden
b.platte(X0, -2500, 900, 2700, -130, 0, 'w_schacht', LOCH, False, o='f_strasse', u='c_13', w='x_caulk')
UNTEN = [(-1400, -1900, -700, -1640), (-1400, -1640, -1240, -500), (-1500, -500, -850, 500), (-850, -90, -780, 90), (-780, -320, -220, 320), (-220, -80, 900, 80), (-1400, 500, -1240, 1500), (-1400, 1500, -700, 1760)]
b.platte(X0, -2500, 900, 2700, -380, -130, 'w_tunnel', UNTEN, False, o='x_caulk', u='x_caulk', e='w_schacht')
b.box(X0, -2500, -2600, 900, 2700, -380, 'w_schacht', False, o='f_tunnel')
for y0, y1 in ((-3700, -2500), (2700, 3700)): b.box(X0, y0, -2600, 1100, y1, 3400, 'w_schacht', False)       # Schachtecken
# die Ebene darueber: Untersicht mit Traegern, Loch ueber dem Platz (Licht faellt herein)
b.platte(X0, -2500, 760, 2700, 1100, 1240, 'w_schacht', [(-900, -420, -60, 420)], False, u='c_13'); b.box(X0, -2500, 1240, 700, 2700, 3400, 'w_schacht', False)
for y in range(-2200, 2300, 440):
    if abs(y) > 450: b.kasten('m_dunkel', -760, y - 26, 1040, 760, y + 26, 1100, 4, gr=(128, 128)); b.kasten('m_warn', 758, y - 26, 1050, 764, y + 26, 1066, 0)
# Ostufer in der Ferne: Fensterwand mit Rippen, darin eine Kerbe voller Licht
b.grob = True
b.box(3300, Y0, Z0, 3490, Y1, 3390, 'w_ferne', False)
for i, y in enumerate(range(-3300, 3400, 700)): b.box(3180, y - 90, Z0, 3300, y + 90, 3390, 'w_ferne'); 
for s, y in ((-1, -3600), (1, 3600)): b.box(1100, min(y, y - s * -90), Z0, 3300, max(y, y + s * 90), 3390, 'w_ferne', False)
r = random.Random(4)
for y, z, w, h in ((-2600, 300, 420, 170), (-1500, -300, 520, 200), (-500, 700, 460, 180), (500, 80, 560, 220), (1600, 520, 430, 160), (2500, -260, 520, 200), (100, -700, 400, 160), (-1900, 1100, 380, 150), (1200, 1300, 420, 170)):   # Terrassen am anderen Ufer
    b.kasten('m_dunkel', 3010, y - w / 2, z - 40, 3200, y + w / 2, z, 12, gr=(256, 256)); c = r.choice(('gelb', 'cyan', 'orange', 'gruen', 'magenta')); b.kasten('l_' + c, 3006, y - w / 2 + 20, z - 22, 3011, y + w / 2 - 20, z - 14, 0); b.kasten('w_turm_a', 3110, y - w * .4, z, 3200, y + w * .4, z + h, 0, gr=(400, 800)); 
    q = r.choice((('s_hoch_sauer', .5, 2), ('s_hoch_gold', .5, 2), ('s_1313', 2, .5), ('s_hoch_cyan', .5, 2), ('s_bogen', 2, 1), ('s_schrott', 1.6, .8))); neon(b, 3090, y, z + h * .7, -90, q[0], q[1] * h * .8, q[2] * h * .8, c, 0)
    for k in range(3): b.rohr('m_schwarz', [(3020, y - w * .4 + k * w * .4, z - 40), (3200, y - w * .4 + k * w * .4, z - 190)], 9, 5)
# Rohre und Seile quer durch den Schacht
for y, z, rr in ((-2050, 520, 46), (-1960, 640, 24), (2160, 760, 40), (2230, 330, 20), (-2700, -200, 60)): b.rohr('m_rohr', [(x, y + 40 * math.sin(x / 700), z) for x in range(880, 3320, 300)], rr, 10, (256, 128), fein=400); [b.kasten('m_dunkel', x - 16, y + 40 * math.sin(x / 700) - rr - 9, z - rr - 9, x + 16, y + 40 * math.sin(x / 700) + rr + 9, z + rr + 9, 6) for x in range(1300, 3300, 600)]
for x, z, s in ((1900, 420, 1), (2050, 980, 2), (2500, -240, 2), (2650, 640, 1), (2300, 1500, 1), (1800, -640, 2)): b.quad('x_verkehr' if s == 1 else 'x_verkehr2', (x, -3500, z), (x, 3500, z), (x, 3500, z + 48), (x, -3500, z + 48), (0, 0, 8, 1), fein=9999); b.quad('x_verkehr2', (x + 2, 3500, z), (x + 2, -3500, z), (x + 2, -3500, z + 48), (x + 2, 3500, z + 48), (0, 0, 8, 1), fein=9999)
for x, y, k in ((2300, -1700, 150), (2700, 900, 210), (1900, 2700, 130)): [flaeche(b, 'x_kegel', (x - k * math.cos(a) , y - k * math.sin(a)), (x + k * math.cos(a), y + k * math.sin(a)), -1100, 3300, (0, 1, 1, 0), 9999) for a in (0, 1.05, 2.1)]    # blasses Licht faellt den Schacht hinab
for y, z in ((-1200, -520), (300, -600), (1700, -460), (-2400, -760)): b.quad('x_dunst', (920, y - 900, z), (3300, y - 900, z), (3300, y + 900, z), (920, y + 900, z), (0, 0, 4, 3), fein=9999)
b.grob = False
# ein Frachter faehrt den Schacht hinab und wieder hinauf
b.gruppe = 'zug@ow13_frachter'
with b.ent(classname='func_train', targetname='ow13_frachter', target='fr1', speed=110, dmg=0, spawnflags=1): b.box(2299, -1501, 999, 2301, -1499, 1001, 'x_nichts')
frachter(b, 2300, -1500, 860, 90, 1.5, 'm_rohr')
for i, p in enumerate(((2300, -1500, 1000), (2300, -900, 560), (2250, 300, 260), (2300, 1500, -200), (2400, 2300, -900), (2500, 1200, -1000), (2500, -900, -400), (2400, -2300, 300), (2300, -2300, 1000))): b.punkt('path_corner', p, targetname=f'fr{i + 1}', target=f'fr{(i + 1) % 9 + 1}')
