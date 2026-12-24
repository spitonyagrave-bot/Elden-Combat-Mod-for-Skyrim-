# 02 DER STILLE GANG: x -112..112, y -1152..-528 and the crossing x -560..560, y -480..-304. Felt to the ceiling. Steps make no sound, breath does.
b.gruppe = 'gang'
huelle(-112, -1152, 112, -528, 0, 176, 'f_matte', 'c_dunkel', 'w_polster', loch={'s': [(-64, 0, 64, 128)], 'n': [(-64, 0, 64, 128)], 'w': [(-960, 0, -832, 128)], 'e': [(-800, 0, -672, 128)]})
tuer(0, -504, 0, 0, name='x_kreuz', licht='l_bern')
for i, y in enumerate(range(-1104, -540, 124)):
    for s in (-1, 1):   # half pillars of steel between the cushions, cover for one who stands still
        if not (s < 0 and -990 < y < -800) and not (s > 0 and -830 < y < -640): b.kasten('w_rippe', s * 100 - 14, y - 12, 0, s * 100 + 14, y + 12, 176, 4, gr=(64, 256)); b.box(s * 100 - 12, y - 11, 0, s * 100 + 12, y + 11, 176, 'x_clip')
    b.kasten('m_dunkel', -112, y - 10, 160, 112, y + 10, 176, 3)
    if i < 5: deckenlampe(0, y + 62, 172, 60, True, 82, WEISS)
for s in (-1, 1): b.kasten('m_kante_lila', s * 111 - 2, -1150, 5, s * 111 + 2, -530, 11, 0, gr=(128, 8))
for y in range(-1110, -540, 110): b.licht((0, y, 40), 120, LILA, S_RUF)
rohrbuendel(b, (-78, -1152, 150), (-78, -528, 150), [(0, 0, 8, 'm_kupfer'), (15, 4, 4, 'm_kabel')], 124)
# the crossing
b.gruppe = 'kreuz'
huelle(-560, -480, 560, -304, 0, 208, 'f_matte', 'c_dunkel', 'w_polster_hoch', loch={'s': [(-64, 0, 64, 128)], 'n': [(-96, 0, 96, 160)], 'w': [(-456, 0, -328, 128)]})
tuer(-584, -392, 0, 90, name='x_betten', licht='l_kalt')
tuer(0, -252, 0, 0, 192, 160, 'x_chor', 't_tor', 20, 'huge_door', 190, 104, licht='l_lila')
for x in (-440, -300, -160, 160, 300, 440):
    deckenlampe(x, -392, 204, 60, False, 92, WEISS)
    for y in (-480, -304):
        if abs(x) != 160 or y == -480: b.kasten('w_rippe', x - 14, y - (0 if y > -400 else 12), 0, x + 14, y + (12 if y < -400 else 0), 208, 4, gr=(64, 256))
for x in range(-500, 520, 200): b.licht((x, -392, 40), 135, LILA, S_RUF)
for s in (-1, 1): b.kasten('m_kante_lila', -556, -392 + s * 87 - 2, 5, 556, -392 + s * 87 + 2, 11, 0, gr=(128, 8)) if s < 0 else [b.kasten('m_kante_lila', a, -307, 5, c, -303, 11, 0, gr=(128, 8)) for a, c in ((-556, -124), (124, 556))]
# round the big door: copper horn plates that listen
for s in (-1, 1):
    with b.an(s * 176, -305, 96, 180): b.dreh('m_kupfer', [(3, 0), (4, 6), (10, 16), (24, 24), (26, 25)], 18, (64, 64)) if False else None
    with b.an(s * 176, -305, 96, 0, 0, 90): b.dreh('m_kupfer', [(4, 0), (6, 8), (12, 18), (27, 26), (29, 27), (27, 28), (11, 20), (0, 14)], 20, (64, 64))
    with b.an(s * 176, -305, 40, 0, 0, 90): b.dreh('m_kupfer', [(3, 0), (4, 5), (8, 12), (17, 17), (18, 18), (17, 19), (7, 13), (0, 9)], 18, (64, 64))
    b.licht((s * 176, -350, 90), 60, LILA, S_RUF); b.licht((s * 150, -350, 150), 44, BERN)
with b.an(0, -304.6, 182): b.kasten('m_schwarz', -96, -3, -14, 96, 0, 14, 2); b.quad('s_welle', (-88, -3.4, -11), (88, -3.4, -11), (88, -3.4, 11), (-88, -3.4, 11), (0, .1, 1.5, .32))
# alcove in the east: a board that counts, a bench, crates
with b.an(552, -392, 0, 270): b.kasten('m_schwarz', -50, -2, 60, 50, 8, 128, 2); b.quad('s_liste', (-44, -2.4, 65), (44, -2.4, 65), (44, -2.4, 123), (-44, -2.4, 123), (0, 0, 1.4, 1)); b.licht((0, -40, 90), 60, (1, .55, .3))
kiste(b, 520, -450, 0, 10, 44); kiste_lang(b, 470, -332, 0, 0, 100, 36, 34, 'p_kiste'); kiste(b, 400, -458, 0, -6, 38)
