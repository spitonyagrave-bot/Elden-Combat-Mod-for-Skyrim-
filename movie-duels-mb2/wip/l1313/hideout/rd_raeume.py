# RUESTKAMMER (Westen), SCHLAFRAUM (Osten), ZIMMER DES ANFUEHRERS (Osten), SCHLEUSE, PLATTFORM
for x, y, f in ((-740, -430, 'bern'), (740, -430, 'warm'), (740, 440, 'orange')): b.gruppe = 'tueren'; tuerbogen(b, x, y, 0, 90, 140 if y < 0 else 120, 150 if y < 0 else 140, 'm_dunkel', f)
b.gruppe = 'ruestkammer'
for i in range(7): staender(b, -1120 + 0, -640 + i * 70, 0, 90, i)
for i, y in enumerate((-640, -500, -360, -220)): b.licht((-1060, y, 150), 200, (1, .8, .55)); strahl(b, (-1110, y + 30, 206), 8, (-1118, y + 30, 4), 34, 'x_strahl_warm', 2)
gewehre(b, -1000, -701, 60, 180, 6); gewehre(b, -870, -701, 60, 180, 5); gewehre(b, -900, -159, 60, 0, 7); werkbank(b, -930, -430, 0, 90, 170) if False else tisch(b, -930, -430, 0, 90, 170, 60, 36, 'm_rohr', 'm_dunkel'); helm(b, -930, -470, 36, 90, 'm_beskar'); hammer(b, -940, -420, 36.4, 80); [b.kasten('m_beskar', -944 + i * 12, -390, 36, -934 + i * 12, -376, 39, .6) for i in range(3)]
b.licht((-900, -430, 150), 260, N['warm']); lampe(b, (-900, -480, 208), (-900, -380, 208), 'l_warm', 6, 5); neon(b, -1156, -170, 150, 90, 's_zeichen', 40, 40, 'gelb', 0) if False else None; kiste_lang(b, -820, -660, 0, 0, 90, 36, 30); 
b.gruppe = 'schlafraum'
for i, (x, y) in enumerate(((800, -676), (920, -676), (1040, -676), (860, -184), (1000, -184))): pritsche(b, x, y, 0, 0, True)
spind(b, 1159, -430, 0, -90, 5); tisch(b, 930, -430, 0, 0, 90, 50, 30, 'm_holz'); hocker(b, 930, -386, 0, rot=False); hocker(b, 880, -470, 0, rot=False); karten(b, 916, -430, 30.4); becher(b, 960, -424, 30); helm(b, 862, -676, 25 if False else 0, 120, 'm_gelb') if False else None
tank(b, 1110, -640, 0, 0, 26, 170, None, 'x_holo', (.35, .8, 1), 200)
for x in (820, 1040): lampe(b, (x, -480, 198), (x, -380, 198), 'l_bern', 6, 5); b.licht((x, -430, 160), 260, (1, .78, .5))
b.gruppe = 'anfuehrer'
tisch(b, 980, 560, 0, 0, 150, 60, 34, 'm_holz', 'm_bronze'); stuhl(b, 980, 612, 0, 0); b.quad('s_holo_tisch', (950, 540, 60), (1010, 540, 60), (1010, 580, 60), (950, 580, 60), (0, 0, 1, 1), fein=99); becher(b, 1030, 556, 34); pritsche(b, 1110, 260, 0, 90); staender(b, 820, 640, 0, 200, 0); regal(b, 1160, 480, 0, -90, 140, 140, 26, R); gewehre(b, 900, 699, 70, 0, 3); b.quad('z_clan1' if False else 's_rinne', (1060, 698.6, 90), (1150, 698.6, 90), (1150, 698.6, 180), (1060, 698.6, 180), (0, 0, 1, 1), fein=99); sofa(b, 900, 190, 0, 180, 120)
b.licht((980, 500, 160), 300, N['warm']); b.licht((1100, 300, 140), 190, N['orange']); b.licht((840, 260, 140), 190, N['cyan']); laterne(b, 980, 470, 130, 20, .8, 200, None)
b.gruppe = 'schleuse'
for y in (-1240, -1080, -920): b.kasten('m_dunkel', -92, y - 12, 0, -78, y + 12, 190, 3); b.kasten('m_dunkel', 78, y - 12, 0, 92, y + 12, 190, 3); b.kasten('m_dunkel', -92, y - 12, 176, 92, y + 12, 192, 3); lampe(b, (-30, y + 50, 188), (30, y + 50, 188), 'l_orange' if y != -1080 else 'l_rot', 6, 4); b.licht((0, y + 50, 150), 210, N['orange'])
b.box(-62, -1300, 0, 62, -1292, 160, 't_tuer'); b.kasten('l_gruen', -30, -1291, 166, 30, -1288, 172, 0); kabelbaum(b, 86, -1290, -850, 160, 4)
b.kasten('m_dunkel', -100, -812, 0, -84, -788, 190, 4); b.kasten('m_dunkel', 84, -812, 0, 100, -788, 190, 4); b.kasten('m_dunkel', -104, -814, 168, 104, -786, 200, 4); b.kasten('l_orange', -80, -786, 176, 80, -784, 184, 0)
b.gruppe = 'plattform'
Q = [(-560, 960), (-560, 1420), (-440, 1560), (440, 1560), (560, 1420), (560, 960)]
for p, q in zip(Q, Q[1:]):
    if p[1] == q[1] == 1560: gelaender(b, (*p, 0), (-160, 1560, 0), 40, 'm_rohr'); gelaender(b, (160, 1560, 0), (*q, 0), 40, 'm_rohr'); clip(b, -160, 1557, 0, 160, 1563, 60)
    else: gelaender(b, (*p, 0), (*q, 0), 40, 'm_rohr')
    d = norm(np.subtract((*q, 0), (*p, 0))); roehre(b, [(p[0] - d[1] * 4, p[1] + d[0] * 4, -18), (q[0] - d[1] * 4, q[1] + d[0] * 4, -18)], 'orange', 2)
for s in (-1, 1): b.box(s * 640 - 80, 957, 0, s * 640 + 80, 963, 60, 'x_clip'); gelaender(b, (s * 640 - 78, 958, 0), (s * 640 + 78, 958, 0), 40, 'm_rohr')
for i in range(18): a = i * math.pi / 9; b.kasten('l_' + ('orange' if i % 2 else 'cyan'), 190 * math.cos(a) - 6, 1250 + 190 * math.sin(a) - 6, 0, 190 * math.cos(a) + 6, 1250 + 190 * math.sin(a) + 6, 2, .8)
for x, y in ((-300, 1300), (300, 1300), (0, 1450)): b.licht((x, y, 160), 340, (.7, .95, 1))
kran(b, -470, 1000, 0, 60, 360, 260); strassenlampe(b, 480, 1000, 0, 200, 200, 'warm', 320); fass(b, -500, 1200, 0, 'm_gelb'); fass(b, -500, 1240, 0, 'm_rohr'); kiste(b, 470, 1380, 0, 40, 50); konsole(b, 520, 1160, 0, -90, 90, ('s_rinne', 's_kurse'), licht='l_cyan', farbe=N['cyan'])
[b.rohr('m_dunkel', [(x, 1480, -40), (x, 902, -420)], 20, 8, (128, 64)) for x in (-380, 0, 380)]
# Traum vom Schacht: das alte Frachttor, halb oben, haengt ueber der Oeffnung
b.kasten('m_rohr', -520, 876, HH - 150, 520, 900, HH, 4, gr=(160, 160)); b.kasten('m_warn', -520, 872, HH - 152, 520, 876, HH - 136, 0)
