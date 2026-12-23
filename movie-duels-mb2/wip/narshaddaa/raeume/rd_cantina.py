# CANTINA "Zum Roten Rancor"  x -1000..-300, y -2300..-1700, z 0..200; HINTERHOF  x 494..1000
b.gruppe = 'cantina'
x0, y0, x1, y1, h = -976, -2276, -300, -1724, 200
b.box(-1000, y0 - 24, 0, x0, y1 + 24, 216, 'w_haus_c', False, e='w_cantina', o='x_caulk'); b.box(x0, y0 - 24, 0, x1, y0, 216, 'w_haus_c', False, n='w_cantina', o='x_caulk'); b.box(x0, y1, 0, x1, y1 + 24, 216, 'w_haus_c', False, s='w_cantina', o='x_caulk'); b.box(x0, y0, h, x1, y1, 216, 'x_caulk', False, u='c_gasse')
b.box(x0, y0, 0, x1, y1, 1, 'x_caulk', o='f_cantina')
tuerbogen(b, -288, -2000, 0, 90, 128, 128, 'm_bronze', 'rot')
for y in (-2175, -1825): b.quad('x_glas', (-289, y + 65, 56), (-289, y - 65, 56), (-289, y - 65, 120), (-289, y + 65, 120)); clip(b, -296, y - 65, 56, -282, y + 65, 120); b.licht((-250, y, 90), 110, N['warm']); pfuetze(b, -170, y, 0, 'warm', 100, 150, 90)
# runde Theke in der Mitte, Flaschen im Licht
with b.an(-660, -2000, 1):
    b.dreh('m_holz', [(84, 0), (92, 0), (92, 4), (88, 6), (88, 34)], 24); b.dreh('m_gold', [(88, 8), (90, 10), (88, 12)], 24); b.dreh('m_leder_rot', [(60, 38), (94, 38), (97, 41), (94, 44), (60, 44), (60, 0)], 24); roehre(b, [(91 * math.cos(a), 91 * math.sin(a), 32) for a in np.linspace(0, 2 * math.pi, 25)], 'orange', 1.4)
    b.dreh('m_schwarz', [(0, 0), (30, 0), (30, 52), (26, 54), (26, 90), (34, 94), (34, 98), (0, 98)], 14); b.dreh('l_orange', [(27, 58), (27, 60)], 14); b.dreh('l_cyan', [(27, 78), (27, 80)], 14)
    for i in range(22): a = i * 2 * math.pi / 22; flasche(b, 28.5 * math.cos(a), 28.5 * math.sin(a), 60 if i % 2 else 81, i)
    b.dreh('m_bronze', [(0, h), (110, h), (104, 176), (88, 168), (60, 168)], 24); b.dreh('l_bern', [(86, 167.6), (62, 167.6)], 24); roehre(b, [(107 * math.cos(a), 107 * math.sin(a), 174) for a in np.linspace(0, 2 * math.pi, 25)], 'rot', 1.8)
    for a in range(0, 360, 60): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b.licht((74 * c, 74 * s, 150), 130, N['bern']); hocker(b, 118 * math.cos(math.radians(a + 25)), 118 * math.sin(math.radians(a + 25)))
    for a in range(0, 360, 45):
        with b.an(0, 0, 0, a): b.box(56, -38, 0, 92, 38, 46, 'x_clip')
    clip(b, -30, -30, 0, 30, 30, 100)
# Nischen an den Waenden, jede mit eigener Farbe
for i, (x, y, yaw, f) in enumerate(((-880, -2240, 0, 'magenta'), (-700, -2240, 0, 'cyan'), (-520, -2240, 0, 'gruen'), (-880, -1760, 180, 'orange'), (-700, -1760, 180, 'lila'))):
    with b.an(x, y, 1, yaw + 180): sofa(b, 0, 0, 0, 0, 110)
    s = 1 if yaw == 0 else -1; tisch(b, x, y + s * 62, 1, 0, 64, 40, 28, 'm_holz'); becher(b, x - 12, y + s * 60, 29); becher(b, x + 14, y + s * 66, 29); b.dreh('m_gold', [(0, 0)], 3) if False else None
    with b.an(x, y + s * 62, 29): b.dreh('l_' + f, [(3, 0), (4, 5), (2, 8), (0, 8)], 8)
    for t in (-1, 1): b.kasten('m_bronze', x + t * 84 - 5, min(y - s * 34, y + s * 44), 0, x + t * 84 + 5, max(y - s * 34, y + s * 44), 110, 3); clip(b, x + t * 84 - 5, min(y - s * 34, y + s * 44), 0, x + t * 84 + 5, max(y - s * 34, y + s * 44), 110)
    b.licht((x, y + s * 40, 96), 120, N[f]); roehre(b, [(x - 78, y + s * 40, 112), (x + 78, y + s * 40, 112)], f, 1.6)
# Buehne im Nordosten: drei Musiker, dahinter Schild
b.box(-560, -1840, 0, -330, -1724, 16, 'm_holz'); b.kasten('l_magenta', -560, -1842, 12, -330, -1840, 15, 0); neon(b, -445, -1730, 130, 0, 's_lila', 150, 75, 'magenta', 200)
for i, x in enumerate((-520, -445, -370)): b.licht((x, -1800, 170), 150, N[('cyan', 'magenta', 'orange')[i]], ziel=(x, -1780, 16), radius=44); strahl(b, (x, -1800, 196), 7, (x, -1784, 16), 40, 'x_strahl', 2)
for s in (-1, 1): b.kasten('m_schwarz', -445 + s * 106 - 11, -1760, 16, -445 + s * 106 + 11, -1728, 84, 3)
# Dejarik-Ecke, Hinterzimmer-Vorhang, ein Steckbrief
spieltisch(b, -880, -2000, 1, 0, None, (0, 120, 240)); b.licht((-880, -2000, 130), 170, N['cyan']); banner(b, x0 + 4, -2000, 180, 90, 120, 176, 'm_plane_rot', 'z_plakat1')
for x, y in ((-820, -2120), (-480, -2110), (-430, -1920)): tisch(b, x, y, 1, 30, 54, 54, 28, 'm_holz'); hocker(b, x + 46, y + 10, 1, rot=False); hocker(b, x - 40, y - 24, 1, rot=False); becher(b, x + 8, y - 6, 29); becher(b, x - 10, y + 8, 29); b.licht((x, y, 120), 70, N['warm'])
for x in (-900, -780, -540, -420): b.rohr('m_rohr', [(x, y0, 188), (x, y1, 188)], 7, 8, fein=140)
dampf(b, -760, -2140, 90, 200, 100); dampf(b, -560, -1880, 90, 220, 100)
# --- Hinterhof: Jabbas Lager. Kisten voller Ware, ein Kaefig, ein Tisch mit Geld
b.gruppe = 'hof'
X0, Yy0, X1, Yy1 = 494, -2276, 976, -1724
b.box(X1, Yy0 - 24, 0, 1000, Yy1 + 24, 330, 'w_haus_d', False); b.box(494, Yy0 - 24, 0, X1, Yy0, 330, 'w_haus_d', False); b.box(494, Yy1, 0, X1, Yy1 + 24, 330, 'w_haus_d', False)
b.box(700, Yy0, 220, X1, Yy1, 232, 'c_gasse', o='f_dach'); tuerbogen(b, 482, -2000, 0, 90, 140, 150, 'm_dunkel', 'orange')
for x in (700, 840): 
    for y in (Yy0 + 10, Yy1 - 10): b.kasten('m_dunkel', x - 10, y - 10, 0, x + 10, y + 10, 220, 2); clip(b, x - 10, y - 10, 0, x + 10, y + 10, 220)
for x, y, z, w, s, a in ((930, -2230, 0, 4, 56, 0), (930, -2230, 56, 12, 50, 1), (866, -2236, 0, 20, 52, 1), (934, -2164, 0, -8, 54, 0), (930, -1770, 0, 3, 56, 1), (872, -1772, 0, 14, 52, 0), (902, -1772, 54, 30, 48, 0), (560, -2240, 0, 0, 50, 0), (614, -2246, 0, 12, 46, 1)): kiste(b, x, y, z, w, s, ('p_kiste', 'p_kiste_rot')[a])
with b.an(620, -2130, 0, 14):   # offene Kiste: Spice
    b.kasten('p_kiste', -34, -22, 0, 34, 22, 26, 2, flaechen={'o': (None, None)}); b.quad('l_orange', (-30, -18, 22), (30, -18, 22), (30, 18, 22), (-30, 18, 22), fein=99); clip(b, -34, -22, 0, 34, 22, 28); flaeche(b, 'h_orange', (-60, 0), (60, 0), 0, 70, fein=999)
b.licht((620, -2130, 52), 120, N['orange'])
tisch(b, 800, -2000, 0, 90, 130, 64, 32, 'm_holz'); stuhl(b, 852, -2000, 0, 90); karten(b, 794, -1970, 32.4); [b.kasten('m_gold', 788 + i * 7 % 24, -2030 + i * 6, 32, 798 + i * 7 % 24, -2024 + i * 6, 35 + i % 3 * 2, .5) for i in range(7)]; lampe(b, (770, -2000, 212), (830, -2000, 212), 'l_bern', 6, 5); strahl(b, (800, -2000, 206), 20, (800, -2000, 32), 66, 'x_strahl_warm', 2); b.licht((800, -2000, 190), 330, N['bern'], ziel=(800, -2000, 0), radius=110); b.licht((800, -2000, 70), 90, N['bern'])
banner(b, X1 - 2, -2000, 214, -90, 130, 170, 'm_plane_rot', 'z_plakat2'); neon(b, X1 - 4, -1880, 150, -90, 's_krone', 90, 90, 'gelb', 170)
with b.an(600, -1790, 0):   # Kaefig, leer; die Tuer steht offen
    b.kasten('m_dunkel', -50, -40, 0, 50, 40, 5, 1); b.kasten('m_dunkel', -50, -40, 92, 50, 40, 98, 1)
    for i in range(11): [b.rohr('m_stahl', [(-48 + i * 9.6, s * 38, 5), (-48 + i * 9.6, s * 38, 92)], 1.5, 5) for s in ((-1, 1) if i > 5 else (1,))]
    for i in range(7): [b.rohr('m_stahl', [(s * 48, -36 + i * 12, 5), (s * 48, -36 + i * 12, 92)], 1.5, 5) for s in (-1, 1)]
    clip(b, -50, 36, 0, 50, 40, 98); clip(b, -50, -40, 0, -46, 40, 98); clip(b, 46, -40, 0, 50, 40, 98)
b.licht((600, -1850, 120), 130, N['gruen']); lampe(b, (560, Yy1 - 6, 150), (640, Yy1 - 6, 150), 'l_gruen', 4, 4, richtung=(0, -1, 0)); dampf(b, 540, -1900, 0, 90, 160); strassenlampe(b, 560, -2090, 0, 200, 170, 'warm', 220)
