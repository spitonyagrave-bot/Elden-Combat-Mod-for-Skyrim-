# CASINO "Zum Durstigen Hutten": Achteck, Mitte (0, 140), halbe Weite 760, z 0..400. Gold, Rot, Bernstein
CX, CY, RA = 0, 140, 760; HH = 400
L8 = lambda r: r * math.tan(math.pi / 8)
acht = lambda r: [(CX + r / math.cos(math.pi / 8) * math.cos(math.pi / 8 + i * math.pi / 4), CY + r / math.cos(math.pi / 8) * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
b.gruppe = 'casino'
b.prisma(acht(RA + 32), -40, 0, 'm_dunkel', o='f_casino', detail=False); b.prisma(acht(RA + 32), HH, HH + 24, 'm_dunkel', u='c_casino', detail=False)
b.prisma(acht(300), -2600, -40, 'w_turm_b', o='x_caulk', u='x_caulk', detail=False)
for k in range(8):   # Waende; 6 = Eingang Sueden, 2 = Fenster der Loge, 1 und 3 = Blick auf die Stadt
    with b.an(CX, CY, 0, k * 45):
        l = L8(RA + 32); loch = {6: [(-84, 0, 84, 176)], 2: [(-120, 176, 120, 344)], 1: [(-210, 40, 210, 320)], 3: [(-210, 40, 210, 320)]}.get(k, [])
        b.wand('x', RA, RA + 32, -l, l, 0, HH, 'w_haus_d', loch, w='w_hex' if k in (5, 7) else 'w_casino', o='m_gold', u='m_gold', n='m_gold', s='m_gold')
        for s in (-1, 1): b.kasten('m_gold', RA - 22, s * L8(RA) - 14, 0, RA + 2, s * L8(RA) + 14, HH, 6, gr=(96, 192)); clip(b, RA - 22, s * L8(RA) - 14, 0, RA, s * L8(RA) + 14, HH)
        b.kasten('m_gold', RA - 12, -l, HH - 40, RA, l, HH, 4); roehre(b, [(RA - 14, -l + 20, HH - 42), (RA - 14, l - 20, HH - 42)], 'orange', 2.4)
        if k in (1, 3):
            for y in (-70, 70): b.kasten('m_gold', RA + 6, y - 5, 40, RA + 22, y + 5, 320, 2)
            b.kasten('m_gold', RA + 6, -210, 176, RA + 22, 210, 184, 2); b.quad('x_glas', (RA + 14, 210, 40), (RA + 14, -210, 40), (RA + 14, -210, 320), (RA + 14, 210, 320)); clip(b, RA + 8, -210, 40, RA + 20, 210, 320); b.licht((RA - 70, 0, 200), 150, N['magenta'])
        # aussen: Leuchtbaender am Rand
        if k != 6: roehre(b, [(RA + 36, -l, 60), (RA + 36, l, 60)], 'magenta', 3); roehre(b, [(RA + 36, -l, HH - 30), (RA + 36, l, HH - 30)], 'gelb', 3)
with b.an(CX, CY, 0):   # Schiffsrumpf darunter, Kuppel darueber
    b.dreh('m_dunkel', [(300, -520), (320, -420), (560, -200), (860, -70), (900, -30), (880, 0), (800, 0)], 32, (256, 256)); b.dreh('l_gelb', [(901, -31), (901, -24)], 32); b.dreh('m_gold', [(880, HH + 10), (900, HH + 30), (860, HH + 60), (600, HH + 130), (300, HH + 190), (0, HH + 210)], 32, (192, 192)); ring3(b, 'l_gelb', 896, HH + 26, 8, 32); ring3(b, 'l_orange', 604, HH + 132, 7, 32); ring3(b, 'l_orange', 304, HH + 192, 6, 32)
    for i in range(24):
        a = i * math.pi / 12; c, s = math.cos(a), math.sin(a); b.kasten('l_warm', 740 * c - 8, 740 * s - 8, -128, 740 * c + 8, 740 * s + 8, -120, 1)
    b.prisma([(900 * math.cos(i * math.pi / 8), 900 * math.sin(i * math.pi / 8)) for i in range(16)], HH + 24, HH + 60, 'x_clip')
neon(b, 0, -660, 262, 0, 's_casino', 380, 95, 'gelb', 420, weit=70); neon(b, 0, -668, 392, 0, 's_krone', 150, 150, 'gelb', 200, weit=60); tuerbogen(b, 0, -640, 0, 0, 160, 176, 'm_gold', 'rot', 44)
for s in (-1, 1): laterne(b, s * 118, -652, 120, 40, .8, 160, None); neon(b, s * 250, -660, 210, 0, 's_hoch_gelb' if s < 0 else 's_hoch_rot', 60, 240, 'gelb' if s < 0 else 'rot', 160)
# der rote Teppich fuehrt zur Buehne, links und rechts die Tische
b.box(-70, -620, 0, 70, -20, 1, 'm_gold', o='f_teppich'); b.box(-300, 330, 0, 300, 480, 1, 'm_gold', o='f_teppich')
BY = 100   # Buehne: Taenzerin aus Licht, darueber die Muenze der Hutten
with b.an(0, BY, 0): b.dreh('m_gold', [(120, 0), (126, 4), (118, 14), (112, 22), (108, 24)], 28); b.dreh('m_holz', [(108, 24), (0, 24)], 28); ring3(b, 'l_cyan', 119, 14, 3); b.prisma([(112 * math.cos(i * math.pi / 6), 112 * math.sin(i * math.pi / 6)) for i in range(12)], 0, 24, 'x_clip')
holofigur(b, 0, BY, 34, 200, 'x_holo', 180, stark=260)
for t in (0, 180):
    with b.an(0, BY, 330, t): flaeche(b, 's_krone', (-62, -4), (62, -4), -62, 62, fein=999); flaeche(b, 'h_gelb', (-120, -7), (120, -7), -120, 120, fein=999)
with b.an(0, BY, 330, 0, 0, 90): b.dreh('m_gold', [(64, -4), (68, 0), (64, 4)], 28)
b.rohr('m_gold', [(0, BY, 394), (0, BY, 400)], 3, 6); b.licht((0, BY, 250), 260, N['gelb'], S_NORM)
for i, (x, y) in enumerate(((-320, -190), (320, -190), (-380, 170), (380, 170))): spieltisch(b, x, y, 0, 30 * i); laterne(b, x, y, 190, 126, 1.1, 300)
for x, y in ((-150, -400), (150, -400), (-200, 340), (200, 340), (-560, -10), (560, -10), (0, -260)): laterne(b, x, y, 230, 86, 1.2, 330)
for i in range(8): a = math.radians(45 * i + 22.5); b.licht((CX + 600 * math.cos(a), CY + 600 * math.sin(a), 300), 260, N['bern'], S_NORM)
for i in range(6): a = math.radians(60 * i); b.licht((CX + 420 * math.cos(a), CY + 420 * math.sin(a), 200), 230, N['rot'], S_NOT)
b.licht((-90, 790, 310), 190, N['magenta'], S_NOT); b.licht((90, 860, 300), 170, N['rot'], S_NOT); b.licht((0, 700, 330), 130, N['bern'], S_NOT)   # die Loge im Notlicht: hier faellt die Entscheidung
# Automatenreihen vor den gruenen Waben
for k, t in ((5, 0), (7, 1)):
    with b.an(CX, CY, 0, k * 45):
        for i in range(7): automat(b, RA - 60, -186 + i * 62, 0, -90, 1 + (i + t) % 3)
        neon(b, RA - 6, 0, 200, -90, 's_waben' if t else 's_zeichen', 260 if t else 120, 65 if t else 120, 'orange' if t else 'gelb', 200, style=None)
        for y in (-150, 0, 150): b.licht((RA - 110, y, 90), 110, N['lila'])
        b.box(RA - 190, -230, 0, RA - 96, 230, 1, 'm_gold', o='f_teppich')
# Bar im Westen, Kasse im Osten (daneben der Sicherungskasten)
with b.an(CX, CY, 0, 180):
    b.kasten('m_holz', RA - 170, -190, 0, RA - 140, 190, 38, 2); b.kasten('m_gold', RA - 178, -196, 38, RA - 132, 196, 43, 2); roehre(b, [(RA - 172, -188, 34), (RA - 172, 188, 34)], 'orange', 1.6); clip(b, RA - 176, -194, 0, RA - 134, 194, 44); [hocker(b, RA - 204, -160 + i * 64) for i in range(6)]
    b.kasten('m_schwarz', RA - 26, -180, 40, RA, 180, 170, 3)
    for z in (60, 96, 132): b.kasten('m_gold', RA - 46, -176, z - 3, RA - 24, 176, z, .5); roehre(b, [(RA - 47, -176, z - 2), (RA - 47, 176, z - 2)], 'magenta', .9); [flasche(b, RA - 36, -168 + i * 13, z, i * 3 + int(z)) for i in range(26)]
    neon(b, RA - 5, 0, 220, -90, 's_lila', 190, 95, 'magenta', 220); b.licht((RA - 90, -100, 110), 150, N['warm']); b.licht((RA - 90, 100, 110), 150, N['warm'])
b.kasten('m_holz', RA - 130, 20, 0, RA - 100, 260, 40, 2); b.kasten('m_gold', RA - 138, 14, 40, RA - 92, 266, 45, 2); clip(b, RA - 136, 14, 0, RA - 94, 266, 110)
for i in range(13): b.rohr('m_gold', [(RA - 116, 24 + i * 19.3, 45), (RA - 116, 24 + i * 19.3, 112)], 1.5, 5)
b.kasten('m_gold', RA - 124, 14, 112, RA - 108, 266, 118, 1); neon(b, RA - 5, 70, 170, -90, 's_kurse', 80, 160, 'orange', 160); neon(b, RA - 5, 210, 170, -90, 's_kurse', 80, 160, 'orange', 160); b.licht((RA - 60, 140, 110), 130, N['warm'])
b.kasten('m_dunkel', RA - 16, -112, 40, RA, -52, 118, 2, flaechen={'w': ('p_kiste', (0, 0, 1, 1))}); b.kasten('l_gruen', RA - 18, -72, 100, RA - 16, -64, 106, .4); b.rohr('m_rohr', [(RA - 8, -82, 118), (RA - 8, -82, HH)], 4, 6); b.licht((RA - 40, -82, 100), 60, N['gruen'])   # Sicherungskasten
# Preis des Hauses: der Gleiter auf dem Podest, mit Leuchtseil abgesperrt (Vorlage)
b.prisma([(-400 + 105 * math.cos(i * math.pi / 6), 440 + 78 * math.sin(i * math.pi / 6)) for i in range(12)], 0, 14, 'm_gold', o='f_teppich'); gleiter(b, -400, 440, 14, 24, 'm_gold', 12); seilstaender(b, [(-510, 390), (-450, 346), (-350, 346), (-290, 390)]); b.licht((-400, 400, 170), 260, N['weiss'], ziel=(-400, 440, 14), radius=90); strahl(b, (-400, 420, 300), 16, (-400, 440, 20), 80, 'x_strahl', 2)
automat(b, 380, 450, 0, 0, 1); automat(b, 422, 450, 0, 0, 2); automat(b, 338, 450, 0, 0, 3); b.licht((380, 390, 90), 110, N['lila'])
# LOGE  z 176: y 660..900. Treppen links und rechts, Sofas, ein Tisch, das grosse Fenster
b.gruppe = 'loge'
b.box(-250, 660, 160, 250, 900, 176, 'm_gold', False, o='f_teppich', u='c_casino'); b.box(-250, 656, 0, 250, 672, 160, 'w_casino', False)
for s in (-1, 1):
    b.treppe(min(s * 250, s * 426), 664, max(s * 250, s * 426), 748, 0, 176, 11, ('f_casino', 256, 256), 'e' if s < 0 else 'w'); 
    for i in range(11): b.kasten('l_bern', min(s * (426 - i * 16) - 1, s * (426 - i * 16)), 666, i * 16 + 6, max(s * (426 - i * 16) - 1, s * (426 - i * 16)), 746, i * 16 + 8, 0)
    gelaender(b, (s * 426, 662, 14), (s * 250, 662, 176), 38, 'm_gold', feld=False, clipp=False); gelaender(b, (s * 250, 748, 176), (s * 250, 890, 176), 40, 'm_gold', feld=False)
    b.box(min(s * 250, s * 426), 660, 0, max(s * 250, s * 426), 664, 210, 'x_clip'); sofa(b, s * 176, 810, 176, 90 if s < 0 else -90, 130); laterne(b, s * 180, 760, 290, 26, .9, 210)
gelaender(b, (-250, 666, 176), (250, 666, 176), 40, 'm_gold', feld=False); roehre(b, [(-250, 655, 158), (250, 655, 158)], 'gelb', 2); neon(b, 0, 655, 90, 0, 's_rennen', 200, 100, 'magenta', 200)
tisch(b, 0, 780, 176, 0, 90, 50, 26, 'm_holz'); becher(b, 20, 776, 202, um=True); becher(b, -20, 784, 202, 'm_gold'); karten(b, 0, 770, 202.4); b.licht((0, 780, 260), 150, N['warm'], S_NORM)
for s in (-1, 1): b.kasten('m_gold', s * 126 - 6, 890, 176, s * 126 + 6, 900, 344, 2); banner(b, s * 150, 896, 340, 0, 40, 150, 'm_plane_rot', 'z_plakat2')
with b.ent(classname='func_static', targetname='ns_fenster'): b.box(-120, 908, 176, 120, 914, 344, 'x_nichts', s='x_glas', n='x_glas'); b.box(-120, 906, 176, 120, 916, 344, 'x_clip')   # zerspringt bei der Entfuehrung
