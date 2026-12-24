# DIE HALLE: Schmiede in der Mitte, Galerien, Fels, links die alte Lehre, rechts die Credits, dazwischen der lange Tisch
b.gruppe = 'traeger'
for x in (-540, 540):
    for y in (-560, -80, 400, 860): gittermast(b, x, y, 0, HH)
for y in (-560, -80, 400, 860): b.kasten('m_dunkel', -720, y - 20, HH - 46, 720, y + 20, HH, 4, gr=(128, 128)); [b.rohr('m_rohr', [(s * 514, y, HH - 130), (s * 400, y, HH - 46)], 6, 5) for s in (-1, 1)]
# Galerien: West und Ost in zwei Stufen, Sued in einer, Bruecke im Norden
b.gruppe = 'galerie'
def galerie(x0, y0, x1, y1, z, kanten, licht='warm'):
    b.box(x0, y0, z - 14, x1, y1, z, 'm_dunkel', False, o='f_gitter', u='m_dunkel')
    for p, q in kanten: gelaender(b, (*p, z), (*q, z), 42, 'm_rohr'); 
    m = ((x0 + x1) / 2, (y0 + y1) / 2); lang = y1 - y0 > x1 - x0
    for t in np.arange((y0 if lang else x0) + 110, (y1 if lang else x1) - 60, 300): p = (m[0], t) if lang else (t, m[1]); lampe(b, (p[0] - (0 if lang else 34), p[1] - (34 if lang else 0), z - 15), (p[0] + (0 if lang else 34), p[1] + (34 if lang else 0), z - 15), 'l_' + licht, 5, 4); b.licht((p[0], p[1], z - 50), 230, N[licht])
galerie(-720, -800, -560, 900, G1, [((-562, -640), (-562, 250)), ((-562, 370), (-562, 896))]); galerie(560, -800, 720, 900, G1, [((562, 370), (562, 896)), ((562, -250), (562, 250)), ((562, -640), (562, -370))], 'kalt')
galerie(-560, -800, 560, -640, G1, [((-558, -642), (558, -642))]); galerie(-560, 250, 560, 370, G1, [((-560, 252), (560, 252)), ((560, 368), (-560, 368))], 'kalt')
galerie(-720, -800, -590, 700, G2, [((-592, -800), (-592, 700)), ((-592, 698), (-718, 698))], 'warm'); galerie(610, -800, 720, 500, G2, [((612, -800), (612, 500)), ((612, 498), (718, 498))], 'kalt')
b.treppe(-560, -640 + 0, -470, -640, 0, 0, 1, 'x_caulk') if False else None
b.treppe(562, -640, 652, -640, 0, 0, 1, 'x_caulk') if False else None
# Treppen: im Suedwesten an der Suedwand hinauf nach Westen, im Osten entlang der Galerie
b.treppe(-560, -790, -200, -700, 0, G1, 15, 'm_dunkel', 'w') if False else None
b.gruppe = 'treppen'
b.treppe(470, -370, 556, -20, 0, G1, 15, 'm_dunkel', 's'); gelaender(b, (468, -20, 14), (468, -366, G1), 40, 'm_rohr'); b.box(464, -372, 0, 470, -20, G1 + 40, 'x_clip'); b.box(470, -396, G1 - 14, 562, -370, G1, 'm_dunkel', o='f_gitter'); gelaender(b, (470, -394, G1), (560, -394, G1), 40, 'm_rohr'); gelaender(b, (470, -394, G1), (470, -372, G1), 40, 'm_rohr')
b.treppe(-556, 400 + 50, -470, 800, 0, G1, 15, 'm_dunkel', 's') if False else b.treppe(-558, 420, -472, 770, 0, G1, 15, 'm_dunkel', 's'); gelaender(b, (-470, 770, 14), (-470, 424, G1), 40, 'm_rohr'); b.box(-472, 420, 0, -466, 770, G1 + 40, 'x_clip'); b.box(-560, 368, G1 - 14, -466, 420, G1, 'm_dunkel', o='f_gitter')
# Fels bricht im Nordwesten und Suedosten durch die Verkleidung
b.gruppe = 'fels'
felswand(b, (-470, 900), (-722, 700), 0, HH, 60, 3); felswand(b, (-722, 760), (-722, 420), G1 + 4, HH, 46, 4, 6); felswand(b, (722, 700), (470, 900), G1, HH, 60, 5, 6); b.box(-720, 780, 0, -600, 900, HH, 'x_clip'); felswand(b, (-560, 900), (560, 900), HH - 120, HH + 30, 60, 6, 2) if False else None
felswand(b, (560, 902), (1200, 902), -40, HH, 60, 7, 7); felswand(b, (-1200, 902), (-560, 902), -40, HH, 60, 8, 7)
b.gruppe = 'rohre'
for x, z, rr in ((-330, 700, 26), (-250, 712, 14), (300, 704, 22), (360, 716, 12)): b.rohr('m_rohr', [(x, y, z) for y in range(-800, 901, 170)], rr, 10, (160, 96), fein=220)
for i in range(10): y = -720 + i * 160; kabel(b, (-540, y, 640 - i * 17 % 90), (540, y + 50, 620 - i * 23 % 100), 60, 2)
for x, y in ((-718, -600), (-718, 100), (718, -640), (718, 40)): s = 1 if x < 0 else -1; [b.rohr('m_rohr', [(x + s * (8 + 13 * i), y + 0, 0), (x + s * (8 + 13 * i), y, HH)], 6 - i, 8, fein=240) for i in range(2)]
# --- DIE SCHMIEDE, Mitte (0, 0): Podest, Esse, Rauchfang bis zur Decke, Amboss, Wasserbecken
b.gruppe = 'schmiede'
acht = lambda r: [(r * math.cos(math.radians(22.5 + 45 * i)), r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
b.prisma(acht(230), 0, 10, 'm_dunkel', o='m_dunkel'); b.prisma(acht(205), 10, 20, 'm_bronze', o='f_platte')
b.prisma(acht(74), 20, 58, 'w_beton', o='m_schwarz'); b.dreh('m_kohle_an', [(58, 58), (40, 66), (0, 70)], 16, (48, 48)); b.dreh('m_bronze', [(76, 52), (82, 54), (82, 62), (60, 64), (58, 58)], 8, (64, 64), False, 22.5, 382.5)
for i in range(9):
    a = i * .7; c, s = 28 * math.cos(a) * (i % 3) / 2, 28 * math.sin(a) * (i % 3) / 2
    with b.an(c, s, 62, i * 41): h = 34 + i * 13 % 40; b.quad('p_orange' if i % 3 else 'p_gelb', (-12, 0, -4), (12, 0, -4), (12, 0, h), (-12, 0, h), (0, 0, 1, 1), fein=999); b.quad('p_orange', (0, -12, -4), (0, 12, -4), (0, 12, h * .8), (0, -12, h * .8), (0, 0, 1, 1), fein=999)
for a in (0, 60, 120):
    with b.an(0, 0, 90, a): flaeche(b, 'h_orange', (-150, 0), (150, 0), -80, 130, fein=999)
b.dreh('m_dunkel', [(108, 196), (112, 200), (112, 214), (60, 300), (48, 330), (48, HH)], 8, (128, 128), False, 22.5, 382.5); b.dreh('m_schwarz', [(48, 330), (104, 198), (108, 196)], 8, (128, 128), False, 22.5, 382.5); b.dreh('m_bronze', [(113, 200), (117, 204), (117, 210), (113, 214)], 8, (64, 32), False, 22.5, 382.5)
for i in range(4): a = math.radians(45 + 90 * i); b.rohr('m_bronze', [(96 * math.cos(a), 96 * math.sin(a), 20), (100 * math.cos(a), 100 * math.sin(a), 204)], 6, 8, fein=70); clip(b, 90 * math.cos(a) - 9, 90 * math.sin(a) - 9, 20, 90 * math.cos(a) + 9, 90 * math.sin(a) + 9, 200)
clip(b, -70, -70, 20, 70, 70, 90)
amboss(b, 0, -146, 20, 0); amboss(b, 150, 60, 20, 60); hammer(b, -30, -128, 20.6, 40); hammer(b, 6, -150, 62.4, 100) if False else None
with b.an(-150, -20, 20): b.dreh('m_holz', [(26, 0), (28, 4), (28, 30), (24, 30), (24, 22), (0, 22)], 14, (48, 48)); b.dreh('m_stahl', [(28.6, 6), (28.6, 9)], 14); b.dreh('m_stahl', [(28.6, 24), (28.6, 27)], 14); clip(b, -22, -22, 0, 22, 22, 30); dampf(b, 0, 0, 22, 60, 90)
with b.an(-60, 150, 20, 180): tisch(b, 0, 0, 0, 0, 120, 40, 34, 'm_rohr'); [b.kasten('m_beskar', -46 + i * 20, -8, 34, -32 + i * 20, 8, 38 + i % 2 * 4, 1.2) for i in range(5)]; hammer(b, 34, -12, 34.4, 70)
b.licht((0, 0, 130), 900, (1, .52, .16), 33); b.licht((0, -120, 110), 300, (1, .5, .16), 33); b.licht((0, 120, 110), 300, (1, .5, .16), 33); b.licht((0, 0, 420), 260, (1, .6, .3), 33)
# --- DER LANGE TISCH y -470: Westseite die Wahren, Ostseite die Kopfgeldjaeger, an den Enden die Unentschiedenen
b.gruppe = 'tafel'
b.box(-64, -650, 0, 64, -290, 1, 'm_fell') if False else None
b.kasten('m_holz', -46, -636, 27, 46, -304, 34, 3, gr=(96, 192)); [b.kasten('m_schwarz', -34, y - 9, 0, 34, y + 9, 27, 3) for y in (-600, -470, -340)]; b.kasten('m_bronze', -48, -638, 29, 48, -302, 32, 0); clip(b, -48, -638, 0, 48, -302, 34)
for s in (-1, 1): b.kasten('m_holz', s * 78 - 13, -624, 15, s * 78 + 13, -316, 20, 2, gr=(96, 192)); [b.kasten('m_schwarz', s * 78 - 9, y - 6, 0, s * 78 + 9, y + 6, 15, 1) for y in (-600, -470, -340)]; clip(b, s * 78 - 13, -624, 0, s * 78 + 13, -316, 20)
for i in range(6): becher(b, (-1) ** i * 24, -600 + i * 50, 34, ('m_bronze', 'm_stahl')[i % 2], 3, 7, i == 4)
for i, (x, y) in enumerate(((-22, -560), (20, -500), (-18, -400), (24, -370))): b.dreh('m_stahl', [(0, 0)], 3) if False else None; b.kasten('m_rohr', x - 8, y - 8, 34, x + 8, y + 8, 35.4, .5); b.kasten('m_holz', x - 5, y - 4, 35.4, x + 4, y + 5, 39, 1.4)
helm(b, 0, -470, 34, 200, 'm_beskar'); laterne(b, 0, -400, 170, 300, 1.1, 250, None); laterne(b, 0, -540, 170, 300, 1.1, 250, None)
# --- DER KREIS (-330, -330)? nein: Matte im Nordwesten, wie auf Joels Bild
b.gruppe = 'kreis'
b.box(-440, 60 + 0, 0, -250, 240, 1, 'x_caulk') if False else None
with b.an(-360, 40, 0):
    b.prisma([(130 * math.cos(math.radians(i * 30)), 130 * math.sin(math.radians(i * 30))) for i in range(12)], 0, 4, 'm_schwarz', o='m_matte'); ring3(b, 'm_bronze', 131, 4, 4, 24); b.quad('z_clan2', (-80, -80, 4.7), (80, -80, 4.7), (80, 80, 4.7), (-80, 80, 4.7), (0, 0, 1, 1), fein=60)
    b.licht((0, 0, 210), 420, (1, .9, .75), ziel=(0, 0, 4), radius=150); strahl(b, (0, 0, 216), 26, (0, 0, 6), 110, 'x_strahl_warm', 2)
# --- HOLOTISCH (330, 560) mit der Karte der Rinne, davor der Schacht
b.gruppe = 'holo'
with b.an(0, 560, 0):
    b.prisma([(-96, -40), (-70, -62), (70, -62), (96, -40), (96, 40), (70, 62), (-70, 62), (-96, 40)], 0, 32, 'm_dunkel', o='m_schwarz'); b.kasten('m_stahl', -100, -66, 32, 100, 66, 37, 3); b.quad('s_rinne', (-84, -52, 37.4), (84, -52, 37.4), (84, 52, 37.4), (-84, 52, 37.4), (0, 0, 1, 1), fein=60); [flaeche(b, 'h_cyan', (-90 * math.cos(a), -90 * math.sin(a)), (90 * math.cos(a), 90 * math.sin(a)), 20, 130, fein=999) for a in (.3, 1.6)]
    b.licht((0, 0, 92), 340, N['cyan'], 32); ring3(b, 'x_holo_linie', 34, 66, 2, 20); ring3(b, 'x_holo_linie', 20, 84, 2, 16)
# Monitore an der Ostwand: Kopfgeldtafel
b.gruppe = 'tafeln'
for i, s in enumerate(('s_fahndung', 's_kurse', 's_fahndung')): monitor(b, 700, -80 + i * 78, 190, -90, s, 70, 84, 6, 0)
b.licht((640, 0, 140), 200, N['cyan']); neon(b, 716, 0, 212, -90, 's_kredit', 60, 30, 'gruen', 90) if False else None
for x, y, yaw in ((-250, 720, 200), (260, 760, 160)): kiste(b, x, y, 0, yaw, 50); kiste(b, x + 54, y + 6, 0, yaw + 8, 44, 'p_kiste_rot')
fass_feuer(b, -420, -240, 0, 260); fass_feuer(b, 420, 420, 0, 260); fass_feuer(b, -300, 840, 0, 220)
for x, y in ((-690, -300), (-690, -560), (680, -720), (660, 640), (-660, 340)): kiste(b, x, y, 0, x % 13, 46, ('p_kiste', 'p_kiste_rot')[y > 0])
for x, y, z in ((-690, -100, G1), (-690, 500, G1), (690, -200, G1), (690, 700, G1), (-400, -770, G1), (300, -770, G1), (690, -500, G1)): kiste(b, x, y, z, y % 13, 44, 'p_kiste_rot' if y > 0 else 'p_kiste')
for x, y, z, yaw in ((-719, -640, G1, 90), (-719, -180, G1, 90), (719, -500, G1, -90), (719, 130, G1, -90), (-719, -420, G2, 90), (-719, 60, G2, 90), (719, -240, G2, -90)):    # Tueren der Kammern oben, zu
    with b.an(x, y, z, yaw): b.kasten('m_dunkel', -62, -9, 0, -50, 3, 124, 2); b.kasten('m_dunkel', 50, -9, 0, 62, 3, 124, 2); b.kasten('m_dunkel', -62, -9, 116, 62, 3, 130, 2); b.quad('t_tuer', (-50, -3, 0), (50, -3, 0), (50, -3, 116), (-50, -3, 116), (0, 0, 1, 1)); b.kasten('l_bern', -24, -11, 122, 24, -9, 126, 0); b.licht((0, -30, 118), 130, N['warm'])
for x, y, s in ((-350, -480, 330), (350, -480, 330), (-350, 560, 330), (350, 200, 330), (0, -720, 280), (0, 760, 300)): b.licht((x, y, 560), s * 2.4, (1, .86, .68) if x < 1 else (.75, .9, 1))
b.licht((0, 1300, 420), 700, (.5, .95, .9)); b.licht((0, 960, 560), 520, (.5, .95, .9))
