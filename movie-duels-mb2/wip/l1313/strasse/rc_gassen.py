# STRASSE, PLATZ, UFER: was an den Waenden haengt und auf dem Boden liegt
b.gruppe = 'ufer'
for y0, y1 in ((-2060, -1500), (-900, -710), (-570, 450), (590, 900), (1700, 1880)): gelaender(b, (900, y0, 0), (900, y1, 0), 42, grob=True); roehre(b, [(903, y0, -10), (903, y1, -10)], 'orange', 2)
b.gruppe = 'schilder'
nz = lambda *a, **k: neon(b, *a, **k)
# Strasse Sued bis Nord: kalt und kaputt am Ende, warm am Platz
nz(-694, -1560, 190, 90, 's_hoch_sauer', 50, 200, 'gruen', 210, boden=0, weit=40); nz(-306, -1440, 230, -90, 's_kredit', 128, 64, 'gruen', 200, boden=0); nz(-500, -1480, 330, 0, 's_hoch_rot', 60, 240, 'rot', 240, True, 0, 150); nz(-693, -1200, 214, 90, 's_schrott', 128, 64, 'gruen', 210, boden=0)
nz(-306, -940, 190, -90, 's_pfeil', 100, 50, 'magenta', 160, boden=0); nz(-420, -760, 250, 0, 's_hoch_gelb', 56, 224, 'gelb', 240, True, 0, 100); nz(-692, -800, 186, 90, 's_waben', 170, 44, 'orange', 190, boden=0); nz(-692, -610, 190, 90, 's_ronto', 140, 70, 'orange', 230, boden=0); nz(-306, -620, 300, -90, 's_zeichen', 130, 130, 'gelb', 200)
nz(-306, 824, 170, -90, 's_wasch', 140, 70, 'cyan', 230, boden=0); nz(-692, 690, 420, 90, 's_auge', 150, 150, 'lila', 260); nz(-600, 620, 300, 0, 's_hoch_mag', 58, 232, 'magenta', 240, True, 0, 70); nz(-692, 980, 190, 90, 's_klein1', 100, 50, 'cyan', 170, boden=0); nz(-692, 1180, 190, 90, 's_klein3', 100, 50, 'magenta', 170, boden=0); nz(-692, 1390, 190, 90, 's_gruen_lang', 130, 65, 'gruen', 180, boden=0)
nz(-306, 1060, 330, -90, 's_hoch_gold', 70, 280, 'gelb', 250, boden=0); nz(-420, 1420, 260, 0, 's_hoch_cyan', 56, 224, 'cyan', 230, True, 0, 100); nz(-500, 1872, 214, 0, 's_terminal', 300, 38, 'blau', 230, boden=0); nz(-306, 560, 210, -90, 's_lila', 130, 65, 'lila', 180)
# Platz
nz(-994, 0, 190, 90, 's_taverne', 200, 100, 'orange', 280, boden=0); nz(6, 0, 262, 90, 's_1313', 300, 75, 'gelb', 330, weit=70) if False else None; nz(-6, -330, 260, -90, 's_1313', 280, 70, 'gelb', 330, boden=0, weit=70); nz(-6, 330, 300, -90, 's_teal', 180, 90, 'cyan', 260, boden=0, weit=60)
for a, s, w, h, f, z in ((200, 's_hoch_sauer', 60, 240, 'gruen', 430), (325, 's_hoch_rot', 56, 224, 'rot', 420), (80, 's_hoch_mag', 60, 240, 'magenta', 430), (270, 's_auge', 130, 130, 'lila', 420)):
    x, y = -500 + (TR + 12) * math.cos(math.radians(a)), (TR + 12) * math.sin(math.radians(a)); nz(x, y, z, a + 90, s, w, h, f, 260, weit=60)
# Ufer
nz(394, -1200, 226, -90, 's_schrott', 180, 90, 'gruen', 280, boden=0); nz(520, -420, 330, 0, 's_hoch_gold', 80, 320, 'gelb', 330, True, 0, 120); nz(394, 0, 380, -90, 's_1313', 420, 105, 'gelb', 420, boden=0, weit=90); nz(394, 1000, 176, -90, 's_wasch', 128, 64, 'cyan', 200, boden=0); nz(560, 700, 350, 0, 's_hoch_sauer', 74, 296, 'gruen', 300, True, 0, 120)
nz(394, -1780, 200, -90, 's_kontrolle', 180, 45, 'blau', 200, boden=0) if False else None; nz(650, 1872, 214, 0, 's_terminal', 320, 40, 'blau', 260, boden=0); nz(394, -1590, 420, -90, 's_hoch_cyan', 70, 280, 'cyan', 260); nz(650, -2052, 260, 180, 's_bogen', 360, 180, 'lila', 360, boden=0, weit=80)
nz(394, 640, 500, -90, 's_teal', 260, 130, 'cyan', 260); nz(-296, -1770, 170, 90, 's_pfeil', 90, 45, 'magenta', 0) if False else None
b.gruppe = 'balkone'
for x, y, z, yaw, w, l in ((-700, -1400, 330, 90, 150, 'gelb'), (-300, -1250, 330, -90, 190, 'orange'), (-700, -1030, 340, 90, 170, 'cyan'), (-300, -720, 420, -90, 150, 'gelb'), (-700, -720, 330, 90, 200, 'gelb'), (-300, 660, 320, -90, 150, 'magenta'), (-700, 1080, 330, 90, 200, 'orange'), (-300, 1340, 340, -90, 160, 'gelb'), (-700, 1330, 430, 90, 160, 'cyan'), (400, -1420, 330, -90, 180, 'orange'), (400, -860, 330, -90, 160, 'gelb'), (400, -340, 330, -90, 180, 'cyan'), (400, 290, 340, -90, 170, 'gelb'), (400, 780, 330, -90, 180, 'orange'), (400, 1180, 420, -90, 160, 'gelb'), (0, -390, 330, 90, 140, 'orange'), (0, 390, 400, 90, 140, 'gelb'), (-1000, -300, 330, 90, 180, 'gelb'), (-1000, 280, 360, 90, 200, 'cyan')): balkon13(b, x, y, z, yaw if x not in (0,) else 90 - 180, w, 54, l)
b.gruppe = 'waende'
for x, s, y0, y1 in ((-700, 1, -1500, -500), (-300, -1, -1640, -500), (-700, 1, 900, 1500), (-300, -1, 500, 1500), (400, 1, -1640, -500), (400, 1, 500, 1500)):
    b.kasten('m_dunkel', min(x, x + s * 14), y0, 292, max(x, x + s * 14), y1, 312, 3, gr=(128, 128)); kabelbaum(b, x + s * 6, y0 + 10, y1 - 10, 284, 3); b.rohr('m_rohr', [(x + s * 16, y, 322) for y in np.linspace(y0, y1, 6)], 9, 8, (128, 64), fein=200)
    for y in np.arange(y0 + 70, y1 - 40, 170):
        if R.random() < .62: klima(b, x, y + R.uniform(-20, 20), 340 + R.randrange(4) * 96, 90 if s > 0 else -90, 58, 48)
        if R.random() < .4: k = R.randrange(3); b.rohr('m_rohr', [(x + s * 9, y + 60 + k * 14, 312), (x + s * 9, y + 60 + k * 14, 1040)], 6 - k, 7, fein=240)
b.gruppe = 'kabel'
for i in range(26):
    y = -1600 + i * 128; h = 320 + (i * 97) % 330
    if abs(y) > 480: kabel(b, (-694, y, h), (-306, y + R.uniform(-90, 90), h + R.uniform(-60, 80)), 34, 2 + i % 3)
for i in range(9): a = i * .7; kabel(b, (-500 + TR * math.cos(a), TR * math.sin(a), 400 + i * 40), (-500 + 640 * math.cos(a) * (.78), 500 * math.sin(a), 330 + i * 35), 40, 2)
for y, z in ((-1100, 640), (640, 720), (1290, 560), (-560, 800)): b.box(-700, y - 30, z, -300, y + 30, z + 10, 'm_dunkel'); gelaender(b, (-700, y - 27, z + 10), (-300, y - 27, z + 10), 38, clipp=False, grob=True); roehre(b, [(-700, y - 31, z - 3), (-300, y - 31, z - 3)], ('magenta', 'cyan', 'orange', 'gelb')[int(z) % 4], 1.8); b.licht((-500, y - 50, z - 24), 150, N[('magenta', 'cyan', 'orange', 'gelb')[int(z) % 4]])   # Stege hoch ueber der Strasse
for y, z in ((-1900, 520), (-240, 900), (1560, 620)): b.kasten('m_dunkel', 400, y - 22, z, 1500, y + 22, z + 34, 5, gr=(160, 160)); [b.rohr('m_schwarz', [(xx, y, z), (xx, y, z - 130)], 1.8, 5) for xx in (700, 1000, 1300)]; nz(1000, y - 8, z - 210, 0, 's_hoch_' + ('cyan', 'gold', 'mag')[int(z) % 3], 90, 300, ('cyan', 'gelb', 'magenta')[int(z) % 3], 240, True, None, 120)   # Ausleger ueber dem Schacht mit Bannern
b.gruppe = 'boden'
for x, y, sh in ((-250, 0, 0), (-640, 440, 0)): pass
for x, y in ((-640, -1330), (560, -520), (-360, 1000), (480, 1420), (-900, -430), (600, 700)): fass_feuer(b, x, y)
for x, y, h in ((-350, -1560, 200), (-660, -960, 180), (-340, 700, 220), (-330, 1470, 190), (440, 560, 220), (430, -1560, 200), (-60, -460, 190), (-960, 460, 200), (870, -1000, 170)): dampf(b, x, y, 0, 84, h)
for x, y, y2 in ((-660, -1450, 0), (-330, -1180, 1), (-340, -560, 0), (-664, 1300, 1), (-330, 1180, 0), (440, -760, 1), (440, -1700, 0), (450, 1240, 1), (860, 1780, 0), (-40, 440, 1), (-40, -250, 0), (-950, -200, 1), (860, -1960, 1)):
    kiste(b, x, y, 0, x % 30, 44, 'p_kiste_rot' if y2 else 'p_kiste'); fass(b, x + (32 if x < -500 or x > 400 and x < 600 else -32), y + 34, 0, ('m_gelb', 'm_rohr')[y2]);  kiste(b, x + 3, y + 2, 44, x % 50, 34) if y2 else None
for x, y, yaw, f in ((420, -60, -90, 'warm'), (840, -300, 90, 'kalt'), (840, 380, 90, 'kalt'), (840, 1300, 90, 'warm'), (840, -1700, 90, 'kalt'), (-680, -480, 90, 'kalt'), (-20, 300, -90, 'warm')): strassenlampe(b, x, y, 0, yaw, 190, f, 230)
for x, y, z, yaw, s, w in ((-299, -1330, 100, -90, 'z_graf2', 150), (-701 + 2, -1050, 110, 90, 'z_graf1', 150), (401, -760, 110, -90 + 180, 'z_graf3', 170), (-299, 610, 100, -90, 'z_plakat1', 60), (-299, 700, 100, -90, 'z_plakat2', 60), (401, 1460, 110, 90, 'z_graf2', 150), (-1, -260, 110, -90, 'z_plakat2', 70), (-1, 240, 110, -90, 'z_graf1', 130)):
    with b.an(x + (-1 if yaw < 0 else 1) * 1.5, y, z, yaw): flaeche(b, s, (-w / 2, -1), (w / 2, -1), -w / (4 if 'graf' in s else 2), w / (4 if 'graf' in s else 2), fein=999)
for x, y, f in ((-560, -1300, 'gruen'), (-440, -1100, 'orange'), (-520, -640, 'orange'), (-400, 860, 'cyan'), (-560, 1000, 'cyan'), (-460, 1240, 'gelb'), (-600, 1500, 'magenta'), (640, -1100, 'gruen'), (600, -200, 'gelb'), (700, 200, 'orange'), (620, 1000, 'cyan'), (650, 1600, 'blau'), (-860, 200, 'orange'), (-150, 420, 'cyan')): pfuetze(b, x, y, 0, f, 130, 280, R.uniform(-14, 14))
# Spuren: ein Bett unter der Treppe, Spielkarten am Feuer, ein vergessener Helm
zelt(b, -840, -440, 0, 0, 'm_plane') if False else None; karten(b, -616, -1296, .6, 20); becher(b, -606, -1360, 0); becher(b, -668, -1300, 0, um=True); hocker(b, -600, -1330, 0, rot=False); kiste(b, -640, -1380, 0, 20, 26)
kiste(b, 520, -560, 0, 14, 26); kiste(b, 606, -540, 0, 50, 26); becher(b, 520, -560, 26); maske(b, -350, 1452, -6, 40, 3)
# Schieber der Viertel: je Viertel vier Banner, das Spiel zeigt nur das eigene Zeichen
VIERTEL = {1: ((394, -1590, 268, 90), (394, -700, 268, 90)), 2: ((-306, -1160, 268, -90), (-306, 940, 280, -90)), 3: ((394, 1420, 268, 90), (394, 560, 268, 90)), 4: ((-1392, -200, -150, 90),)}
for v, orte in VIERTEL.items():
    for k in range(1, 5):
        x, y, z, yaw = orte[0]; n = f'ow13_bn_{v}_{k}'
        with b.ent(classname='func_static', targetname=n): b.box(x - 1, y - 1, z - 1, x + 1, y + 1, z + 1, 'x_nichts')
        b.gruppe = f'bn_{v}_{k}@{n}'
        for x, y, z, yaw in orte:
            with b.an(x, y, z, 90 if x > 0 or x < -1300 else -90): 
                for i in range(5): P_ = lambda i: (-34 + 68 * i / 5, -9 - 2.4 * math.sin(i * 1.7)); (a, p), (c, q) = P_(i), P_(i + 1); b.quad(f'b_clan{k}', (a, p, -136), (c, q, -136), (c, q, 0), (a, p, 0), (i / 5, 0, (i + 1) / 5, 1), fein=70)
                b.rohr('m_stahl', [(-38, -9, 1), (38, -9, 1)], 2, 8, kappen=True); [b.rohr('m_stahl', [(s * 36, 0, 1), (s * 36, -9, 1)], 1.6, 6) for s in (-1, 1)]
b.punkt('info_player_start', (100, 2200, 24), angle=270)
# weiches Licht: Schein der Stadt, damit nichts schwarz absaeuft
for x, y, z, s, f in ((-500, -1350, 440, 380, 'gruen'), (-500, -1000, 520, 380, 'orange'), (-500, -650, 420, 360, 'gelb'), (-500, 720, 440, 380, 'cyan'), (-500, 1050, 520, 380, 'orange'), (-500, 1400, 440, 360, 'cyan'), (650, -1800, 420, 420, 'cyan'), (650, -1300, 460, 420, 'gelb'), (650, -700, 440, 420, 'cyan'), (650, -100, 480, 460, 'gelb'), (650, 500, 460, 420, 'cyan'), (650, 1100, 440, 420, 'orange'), (650, 1650, 420, 400, 'cyan'), (-500, 420, 420, 340, 'cyan'), (-500, -420, 420, 340, 'gelb'), (-880, 0, 420, 320, 'orange'), (-120, 0, 420, 320, 'cyan'), (0, 1630, 300, 330, 'cyan'), (0, -1770, 300, 330, 'gruen'), (200, 0, 190, 260, 'warm')): b.licht((x, y, z), s * (1.9 if x > 500 else 1.2), tuple(.45 + .55 * c for c in N[f]))
