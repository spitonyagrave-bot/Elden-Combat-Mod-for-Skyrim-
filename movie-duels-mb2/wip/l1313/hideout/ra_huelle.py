# HIDEOUT: verlassene Frachtstation im Fels hinter der Schachtwand. Halle x -720..720, y -800..800, Hoehe 760; Norden offen zum Schacht (Vorlage: Joels Bild der Halle)
HH = 760; G1, G2 = 232, 470       # Hoehe der Galerien
b.gruppe = 'ferne'
X0, Y0, Z0, X1, Y1, Z1 = -2600, -1500, -2000, 2600, 3600, 2600
for q in ((X0 - 32, Y0, Z0, X0, Y1, Z1), (X1, Y0, Z0, X1 + 32, Y1, Z1), (X0, Y0 - 32, Z0, X1, Y0, Z1), (X0, Y1, Z0, X1, Y1 + 32, Z1), (X0, Y0, Z1, X1, Y1, Z1 + 32)): b.box(*q, 'himmel', detail=False)
b.box(X0, Y0, Z0 - 32, X1, Y1, Z0, 'x_caulk', o='m_schwarz', detail=False)
b.box(X0, 1640, Z0, X1, Y1, Z1, 'x_nebel'); b.box(X0, Y0, -200, X1, 1640, HH + 40, 'x_nebel_warm')
b.box(X0, Y0, Z0, X1, 900, -40, 'w_schacht', False); b.box(X0, Y0, HH, X1, 900, Z1, 'w_schacht', False, u='c_13')          # Fels darunter und darueber
b.platte(X0, Y0, X1, 900, -40, 0, 'w_schacht', (), False, o='f_hq')
# Waende der Halle
RK, RS, RC = (-1160, -700, -720, -160), (720, -700, 1160, -160), (720, 160, 1160, 700)     # Ruestkammer, Schlafraum, Zimmer des Anfuehrers
b.wand('x', -760, -720, -840, 900, 0, HH, 'w_hq_a', [(-500, 0, -360, 150), (-440 + 800, G1, 460, G1 + 130) if False else (-9000, 0, -8999, 1)], w='w_hq_b'); b.wand('x', 720, 760, -840, 900, 0, HH, 'w_hq_a', [(-500, 0, -360, 150), (380, 0, 500, 140)], e='w_hq_b')
b.wand('y', -840, -800, -720, 720, 0, HH, 'w_hq_a', [(-90, 0, 90, 170)], s='w_tunnel'); 
b.box(X0, Y0, 0, -1200, 900, HH, 'x_caulk', False, n='w_schacht'); b.box(1200, Y0, 0, X1, 900, HH, 'x_caulk', False, n='w_schacht')
def zimmer(x0, y0, x1, y1, h, t):     # Raum hinter der Hallenwand, Tuerseite offen
    s = -1 if x0 < 0 else 1
    if s < 0: b.box(-1200, y0 - 40, 0, x0, y1 + 40, HH, t, False)
    else: b.box(x1, y0 - 40, 0, 1200, y1 + 40, HH, t, False)
    a, e = (x0, -760) if s < 0 else (760, x1); b.box(a, y0 - 40, 0, e, y0, HH, t, False); b.box(a, y1, 0, e, y1 + 40, HH, t, False); b.box(a, y0, h, e, y1, HH, 'x_caulk', False, u='c_13')
zimmer(*RK, 210, 'w_hq_b'); zimmer(*RS, 200, 'w_hq_b'); zimmer(*RC, 220, 'w_hq_b')
b.box(-1200, -120, 0, -760, 900, HH, 'x_caulk', False, n='w_schacht'); b.box(760, -120, 0, 1200, 120, HH, 'x_caulk', False); b.box(760, 740, 0, 1200, 900, HH, 'x_caulk', False, n='w_schacht'); [b.box(x0, Y0, 0, x1, -740, HH, 'x_caulk', False) for x0, x1 in ((-1200, -760), (760, 1200))]
# Zugang im Sueden: Schleuse x -90..90, y -1300..-840
b.box(-760, Y0, 0, -90, -840, HH, 'w_tunnel', False); b.box(90, Y0, 0, 760, -840, HH, 'w_tunnel', False); b.box(-90, Y0, 0, 90, -1300, HH, 'w_tunnel', False); b.box(-90, -1300, 190, 90, -840, HH, 'x_caulk', False, u='c_13')
# Schacht im Norden: Plattform, Gegenwand, Seiten
b.prisma([(-560, 900), (560, 900), (560, 1420), (440, 1560), (-440, 1560), (-560, 1420)], -40, 0, 'm_dunkel', o='f_platte', detail=False); b.box(-720, 900, -40, -560, 960, 0, 'm_dunkel', o='f_platte'); b.box(560, 900, -40, 720, 960, 0, 'm_dunkel', o='f_platte')
b.grob = True; b.box(X0, 3400, Z0, X1, 3590, Z1, 'w_ferne', False)
for x in range(-2300, 2500, 640): b.box(x - 80, 3270, Z0, x + 80, 3400, Z1, 'w_ferne')
for s in (-1, 1): b.box(min(s * 2590, s * 2400), 900, Z0, max(s * 2590, s * 2400), 3400, Z1, 'w_ferne', False)
r = random.Random(9)
for x, z, w, h in ((-1600, 200, 460, 180), (-700, -340, 520, 200), (100, 420, 480, 170), (900, 60, 560, 210), (1700, 620, 420, 170), (-1300, 900, 400, 160), (600, 1150, 420, 160)):
    b.kasten('m_dunkel', x - w / 2, 3120, z - 40, x + w / 2, 3290, z, 12, gr=(256, 256)); c = r.choice(('gelb', 'cyan', 'orange', 'gruen')); b.kasten('l_' + c, x - w / 2 + 20, 3116, z - 22, x + w / 2 - 20, 3121, z - 14, 0); b.kasten('w_turm_a', x - w * .4, 3210, z, x + w * .4, 3290, z + h, 0, gr=(400, 800)); q = r.choice((('s_hoch_sauer', .5, 2), ('s_hoch_gold', .5, 2), ('s_1313', 2, .5), ('s_schrott', 1.6, .8))); neon(b, x, 3190, z + h * .7, 0, q[0], q[1] * h * .8, q[2] * h * .8, c, 0)
for y, z, s in ((2100, 520, 1), (2400, -160, 2), (2700, 900, 2), (2200, 1300, 1), (2900, 260, 1)): b.quad('x_verkehr' if s == 1 else 'x_verkehr2', (-2400, y, z), (2400, y, z), (2400, y, z + 46), (-2400, y, z + 46), (0, 0, 6, 1), fein=9999)
for x, y, k in ((-900, 2200, 180), (700, 2600, 240)): [flaeche(b, 'x_kegel', (x - k * math.cos(a), y - k * math.sin(a)), (x + k * math.cos(a), y + k * math.sin(a)), -900, 2500, (0, 1, 1, 0), 9999) for a in (0, 1.05, 2.1)]
for x, z, rr in ((-1300, 300, 40), (1500, 560, 30)): b.rohr('m_rohr', [(x, y, z) for y in range(880, 3500, 300)], rr, 10, (256, 128), fein=400)
b.grob = False
b.punkt('info_player_start', (0, -1240, 24), angle=90)
