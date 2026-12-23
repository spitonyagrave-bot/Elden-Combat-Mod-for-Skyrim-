# HIMMEL UND FERNE: Huelle, Tuerme im Dunst, Verkehrsbaender, Nebel in der Tiefe
b.gruppe = 'ferne'
X0, Y0, Z0, X1, Y1, Z1 = -3200, -4800, -2600, 3200, 4600, 3400
for q in ((X0 - 32, Y0, Z0, X0, Y1, Z1), (X1, Y0, Z0, X1 + 32, Y1, Z1), (X0, Y0 - 32, Z0, X1, Y0, Z1), (X0, Y1, Z0, X1, Y1 + 32, Z1), (X0, Y0, Z1, X1, Y1, Z1 + 32)): b.box(*q, 'himmel', detail=False)
b.box(X0, Y0, Z0 - 32, X1, Y1, Z0, 'x_caulk', o='m_schwarz', detail=False)
b.box(X0, Y0, Z0, X1, Y1, -900, 'x_nebel_tief')
b.grob = True
r = random.Random(21); FERN = []
for i in range(60):
    a = r.uniform(0, 2 * math.pi); d = r.uniform(.62, .96); x, y = math.cos(a) * 3000 * d, -100 + math.sin(a) * 4500 * d; w = r.uniform(110, 260)
    if abs(x) < 1350 and -4100 < y < 3700 or abs(x) > 2850 or y < -4500 or y > 4300: continue
    if any(math.dist((x, y), q[:2]) < w + q[2] + 60 for q in FERN): continue
    h = r.uniform(-100, 1300) * (1.25 if y > 1500 else .8); FERN.append((x, y, w, h)); turm(b, x, y, -2600, h, w, 'w_turm_' + 'abc'[i % 3], (4, 4, 6, 8)[i % 4], r.choice((45, 20, 60)), ('kuppel', 'stufe', None, 'scheibe', 'stufe')[i % 5])
    if h > 0:    # Reklame an der Seite, die zur Karte zeigt
        g = math.degrees(math.atan2(y, x)) - 90; c = R.choice([('s_drache', 1, 2, 'orange'), ('s_emblem', 1.4, 1.4, 'rot'), ('s_zeichen', 1.3, 1.3, 'gelb'), ('s_rennen', 1.8, .9, 'magenta'), ('s_hoch_cyan', .5, 2, 'cyan'), ('s_hoch_mag', .5, 2, 'magenta'), ('s_blau_gross', 2, .5, 'blau')]); k = 1 / math.hypot(x, y)
        neon(b, x - x * k * w * 1.04, y - y * k * w * 1.04, h - 260 - r.uniform(0, 300), g, c[0], c[1] * w * .8, c[2] * w * .8, c[3], 0)
for x, y0, y1, z, s, d in ((-1500, -4600, 4400, 260, 1, 0), (-1620, -4600, 4400, 700, 2, 1), (1560, -4600, 4400, 420, 2, 0), (1760, -4600, 4400, 900, 1, 1), (-1900, -4600, 4400, -200, 2, 0), (1450, -4600, 4400, -160, 1, 0)):   # Verkehr
    q = [(x, y0, z), (x, y1, z), (x, y1, z + 56), (x, y0, z + 56)]; b.quad('x_verkehr' if s == 1 else 'x_verkehr2', *q, (0, 0, 9, 1), fein=9999)
for y, z in ((3900, 500), (-4300, 300), (1500, -420), (-1000, -520)): b.quad('x_verkehr', (-3000, y, z), (3000, y, z), (3000, y, z + 56), (-3000, y, z + 56), (0, 0, 6, 1), fein=9999)
for x, y, h, s in ((-2100, 1200, 2600, .22), (2300, -300, 2800, -.26), (-2400, -2600, 2500, .18), (1900, 3500, 2700, -.2), (-900, 4200, 2600, .3), (800, 4300, 2700, -.12)):   # Suchscheinwerfer
    for a in (0, 90): 
        with b.an(x, y, -200, a): c = s * h * (1 if a == 0 else .3); b.quad('x_kegel', (-60, 0, 0), (60, 0, 0), (c + 190, 0, h), (c - 190, 0, h), (0, 0, 1, 1), fein=9999)
# zwei Vergnuegungsschiffe ueber der Stadt
for x, y, z, g in ((-1500, 600, 1500, 1.0), (1500, 1800, 1750, .8), (900, -3900, 1150, .7)):
    with b.an(x, y, z, 30):
        b.dreh('m_dunkel', [(0, -60 * g), (90 * g, -54 * g), (150 * g, -30 * g), (300 * g, 0), (310 * g, 16 * g)], 24, (256, 256)); b.dreh('l_warm', [(311 * g, 16 * g), (311 * g, 22 * g)], 24); b.dreh('m_dunkel', [(310 * g, 22 * g), (240 * g, 50 * g), (120 * g, 74 * g)], 24, (256, 256)); b.dreh('l_gelb', [(120 * g, 74 * g), (90 * g, 100 * g), (0, 116 * g)], 14, glatt=False)
        for i in range(16): a = i * math.pi / 8; b.kasten('l_' + ('magenta', 'cyan')[i % 2], 270 * g * math.cos(a) - 9, 270 * g * math.sin(a) - 9, -14 * g, 270 * g * math.cos(a) + 9, 270 * g * math.sin(a) + 9, -8 * g, 2)
        for i in range(3):
            a = i * 2.094; 
            with b.an(330 * g * math.cos(a), 330 * g * math.sin(a), 10): b.dreh('m_dunkel', [(0, -30 * g), (60 * g, -20 * g), (100 * g, 0), (60 * g, 26 * g), (0, 34 * g)], 16, (256, 256)); b.dreh('l_warm', [(101 * g, -2), (101 * g, 3)], 16)
        b.quad('h_warm', (-420 * g, -420 * g, -70 * g), (420 * g, -420 * g, -70 * g), (420 * g, 420 * g, -70 * g), (-420 * g, 420 * g, -70 * g), (0, 0, 1, 1), fein=9999)
b.grob = False
def leib(x0, y0, x1, y1, z1, tex='w_haus_c', unten='w_turm_a', dach='f_dach', hoch=520, detail=False, **s):
    """Haus bis in die Tiefe: oben genaue Wand, darunter Fensterband im Dunst"""
    b.box(x0, y0, z1 - hoch, x1, y1, z1, tex, detail, o=dach, u='x_caulk', **s); b.box(x0 + 2, y0 + 2, -2600, x1 - 2, y1 - 2, z1 - hoch, unten, detail, o='x_caulk', u='x_caulk')
