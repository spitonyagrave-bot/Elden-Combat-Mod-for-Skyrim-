# DIE KRONE: Dach mit Mitte (0, 2900), halbe Weite 512, z 1200. Muenze und Taenzerin sieht man seit dem Landedeck
KX, KY, KZ, KR = 0, 2900, 1200, 512
b.gruppe = 'krone'
ka = lambda r: [(KX + r / math.cos(math.pi / 8) * math.cos(math.pi / 8 + i * math.pi / 4), KY + r / math.cos(math.pi / 8) * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
b.prisma(ka(KR), KZ - 40, KZ, 'm_dunkel', o='f_dach', detail=False); b.prisma(ka(KR - 60), -2600, KZ - 40, 'w_turm_b', detail=False)
with b.an(KX, KY, KZ): b.dreh('m_dunkel', [(450, -260), (470, -200), (560, -46), (560, -20), (520, -4)], 32, (256, 256)); ring3(b, 'l_magenta', 562, -34, 9, 32); ring3(b, 'l_gelb', 474, -200, 7, 32)
for k in range(8):   # Bruestung; Luecken: 4 = Treppe (Westen), 2 = Anleger (Norden)
    with b.an(KX, KY, KZ, k * 45):
        l = KR * math.tan(math.pi / 8)
        for a, e in (((-l, -66), (66, l)) if k in (2, 4) else ((-l, l),)):
            b.box(KR - 16, a, 0, KR, e, 30, 'm_dunkel', o='m_kante'); roehre(b, [(KR - 17, a, 24), (KR - 17, e, 24)], 'cyan' if k % 2 else 'magenta', 1.6)
        b.licht((KR - 70, 0, 70), 150, N['cyan' if k % 2 else 'magenta'], S_KRONE)
# Mast mit der Taenzerin, 700 hoch
with b.an(KX, KY, KZ): b.dreh('m_dunkel', [(96, 0), (96, 14), (70, 30), (60, 70), (76, 90), (76, 104), (0, 104)], 20, (128, 128)); ring3(b, 'l_cyan', 77, 97, 6, 20); ring3(b, 'l_orange', 97, 7, 3, 20); b.prisma([(90 * math.cos(i * math.pi / 5), 90 * math.sin(i * math.pi / 5)) for i in range(10)], 0, 104, 'x_clip')
holofigur(b, KX, KY, KZ + 104, 720, 'x_holo', 180, sockel=False, stark=0); b.licht((KX, KY - 130, KZ + 260), 420, N['cyan'], S_KRONE); b.licht((KX, KY + 130, KZ + 260), 420, N['cyan'], S_KRONE)
# die goldene Muenze am Suedrand, zeigt zur Gasse
b.gruppe = 'muenze'
with b.an(0, KY - KR - 26, KZ + 190):
    for t in (0, 180):
        with b.an(0, 0, 0, t): flaeche(b, 's_krone', (-200, -12), (200, -12), -200, 200, fein=9999); flaeche(b, 'h_gelb', (-420, -20), (420, -20), -420, 420, fein=9999)
    with b.an(0, 0, 0, 0, 0, 90): b.dreh('m_gold', [(200, -14), (214, -8), (214, 8), (200, 14)], 40, (128, 128))
    for s in (-1, 1): b.rohr('m_dunkel', [(s * 120, 4, -250), (s * 120, 4, -160)], 12, 8)
b.licht((0, KY - KR + 80, KZ + 160), 360, N['gelb'], S_KRONE)
# drei Reklame-Projektoren: aus ihnen kommen die Trugbilder
b.gruppe = 'krone2'
for i, g in enumerate((30, 150, 270)):
    x, y = KX + 330 * math.cos(math.radians(g)), KY + 330 * math.sin(math.radians(g))
    with b.an(x, y, KZ, g): b.dreh('m_dunkel', [(0, 0), (30, 0), (30, 8), (16, 18), (14, 40), (24, 48), (24, 54), (0, 54)], 14, (64, 64)); ring3(b, 'l_orange', 25, 51, 3, 14); clip(b, -22, -22, 0, 22, 22, 54)
    with b.ent(classname='func_static', targetname=f'ns_strahl{i + 1}'): b.box(x - 1, y - 1, KZ + 56, x + 1, y + 1, KZ + 57, 'x_nichts')
    b.gruppe = f'strahl{i + 1}@ns_strahl{i + 1}'
    with b.an(x, y, KZ): strahl(b, (0, 0, 190), 60, (0, 0, 54), 12, 'x_strahl_warm', 3); b.quad('h_orange', (-50, -50, 56), (50, -50, 56), (50, 50, 56), (-50, 50, 56), (0, 0, 1, 1), fein=999)
    b.gruppe = 'krone2'; b.licht((x, y, KZ + 90), 150, N['orange'], S_KRONE)
# Winde am Nordrand und der Fluchtgleiter
b.box(-66, KY + KR, KZ - 14, 66, KY + KR + 150, KZ, 'm_warn', o='f_gitter'); 
with b.an(-150, KY + 400, KZ, 0): b.kasten('m_dunkel', -30, -20, 0, 30, 20, 20, 3); b.rohr('m_gelb', [(-26, 0, 36), (26, 0, 36)], 16, 12, kappen=True); b.rohr('m_kabel', [(-18, 0, 36), (18, 0, 36)], 19, 12, kappen=True); b.kasten('m_gelb', -34, -8, 0, -28, 8, 44, 1); b.kasten('m_gelb', 28, -8, 0, 34, 8, 44, 1); b.kasten('l_rot', 36, -4, 30, 40, 4, 38, 1); clip(b, -34, -20, 0, 34, 20, 54)
b.licht((-150, KY + 370, KZ + 70), 110, N['rot'])
with b.ent(classname='func_static', targetname='ns_skiff', origin=''): b.box(-60, KY + KR + 160, KZ - 6, 60, KY + KR + 420, KZ, 'm_dunkel', o='f_gitter')
b.ents[-1][0].pop('origin'); b.gruppe = 'skiff@ns_skiff'
with b.an(0, KY + KR + 290, KZ, 90):
    q = [(-130, 40), (-150, 0), (-130, -40)]; b.kasten('m_rot', -130, -62, -26, 130, 62, -6, 8, gr=(96, 96)); [b.kasten('m_rot', -128, s * 60 - 4, -8, 100, s * 60 + 4, 26, 3) for s in (-1, 1)]; b.kasten('m_gold', -134, -60, -8, -122, 60, 26, 3); b.kasten('m_schwarz', 96, -40, -10, 150, 40, 40, 6); b.kasten('l_orange', 150, -30, 0, 153, 30, 26, 2); b.quad('h_orange', (160, -80, -50), (160, 80, -50), (160, 80, 76), (160, -80, 76), (0, 0, 1, 1), fein=999)
    b.kasten('m_dunkel', 60, -16, 0, 80, 16, 40, 2); b.rohr('m_stahl', [(56, -12, 42), (50, 0, 46), (56, 12, 42)], 1.6, 6); [b.rohr('m_schwarz', [(x, s * 30, -26), (x, s * 30, -36)], 12, 8, kappen=True) for x in (-70, 60) for s in (-1, 1)]; [flaeche(b, 'h_cyan', (x - 30, s * 30), (x + 30, s * 30), -66, -6, fein=999) for x in (-70, 60) for s in (-1, 1)]
# die Schwebekapsel (Senatorin): wartet unsichtbar unter dem Deck, der Spielcode holt sie
b.gruppe = 'kapsel@ns_kapsel'
with b.ent(classname='func_static', targetname='ns_kapsel'): b.box(-1, -3331, -181, 1, -3329, -179, 'x_nichts')
with b.an(0, -3330, -180): b.kasten('m_dunkel', -44, -18, -10, 44, 18, 2, 4); b.kasten('m_gold', -46, -20, -2, 46, 20, 1, 1); b.kasten('l_cyan', -40, -19, -11, 40, 19, -9, 1); b.quad('h_cyan', (-60, -40, -14), (-60, 40, -14), (60, 40, -14), (60, -40, -14), (0, 0, 1, 1), fein=99); b.dreh('x_glas', [(0, 0)], 3) if False else [b.rohr('m_gold', [(x, -18, 0), (x, -14, 22), (x, 0, 30), (x, 14, 22), (x, 18, 0)], 1.2, 5) for x in (-42, 0, 42)]
# weiches Fuelllicht: der Schein der Stadt auf Daechern und Fassaden, damit nichts schwarz absaeuft
for x, y, z, s, f in ((-560, 1200, 420, 330, 'magenta'), (-480, 1380, 380, 220, 'warm'), (540, 1640, 620, 330, 'magenta'), (460, 1860, 560, 240, 'warm'), (640, 2140, 900, 330, 'orange'), (520, 2020, 860, 220, 'kalt'), (-560, 2120, 900, 330, 'warm'), (-860, 2160, 900, 300, 'magenta'), (-950, 2560, 1200, 330, 'warm'), (-920, 2860, 1180, 300, 'cyan'),
    (0, -3300, 330, 420, 'kalt'), (-240, -3120, 330, 380, 'magenta'), (240, -3120, 330, 380, 'orange'), (0, -2880, 470, 300, 'magenta'), (0, -2660, 420, 280, 'orange'), (0, -2400, 420, 300, 'warm'), (100, -2000, 400, 420, 'magenta'), (0, -1560, 400, 320, 'warm'), (0, -1330, 420, 280, 'orange'), (0, -900, 330, 300, 'magenta'),
    (620, -1900, 170, 260, 'warm'), (900, -2100, 170, 260, 'orange'), (900, -1880, 170, 230, 'warm'), (620, -2200, 190, 200, 'warm'), (-560, 1720, 400, 420, 'warm'), (-420, 1800, 420, 240, 'warm'), (-660, 1560, 420, 240, 'warm'), (-440, -2000, 170, 230, 'warm'), (-820, -2000, 170, 230, 'warm')): b.licht((x, y, z), s, N[f])
