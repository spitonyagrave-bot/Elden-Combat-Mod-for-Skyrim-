# 04 DER LESESAAL: x -1480..-760, y -320..320, z 0..280, west of the dome. Quiet blue: the only room whose memory still works.
# Alone here: a voice that asks. In the middle the desk of the archivist with his holocron; the seal lies under it.
b.gruppe = 'lesesaal'
if not START: START = (-900, 0, 40)
oeffnung('r04', 'r03', -688, -64, 0, -664, 64, 160); oeffnung('r04', 'r10', -1180, -368, 0, -1084, -344, 104)
huelle(-736, -64, -664, 64, 0, 160, 'f_fliesen', 'c_kassette', 'w_lese', loch={'w': [(-64, 0, 64, 160)], 'e': [(-64, 0, 64, 160)]})
huelle(-1480, -320, -760, 320, 0, 280, 'f_fliesen', 'c_kassette', 'w_lese', loch={'e': [(-64, 0, 64, 160)], 's': [(-1180, 0, -1084, 104)]})
for x in (-1300, -940):     # rows of shelves make lanes: one can go round everybody
    for y in (-180, 180):
        b.kasten('w_regal', x - 20, y - 96, 0, x + 20, y + 96, 196, 2, gr=(288, 220)); b.box(x - 20, y - 96, 0, x + 20, y + 96, 196, 'x_clip'); b.kasten('m_sand', x - 25, y - 100, 196, x + 25, y + 100, 208, 3)
with b.an(-1120, 236, 30, 14, 0, 62): b.kasten('w_regal', -20, -96, 0, 20, 96, 180, 2, gr=(288, 220))   # one has fallen against the wall
b.box(-1310 + 40, 170, 0, -1000 - 30, 320, 90, 'x_clip') if False else None; b.box(-1200, 220, 0, -960, 320, 60, 'x_clip')
for s in (-1, 1):
    for x in (-1420, -1240, -1000, -820): b.kasten('w_regal', x - 66, s * 320 - (0 if s < 0 else 12), 0, x + 66, s * 320 + (12 if s < 0 else 0), 236, 1, gr=(288, 288)) if not (s < 0 and -1240 <= x <= -1000) else None
for y in (-300, -100, 100, 300): b.kasten('w_lese', -1482, y - 16, 0, -1462, y + 16, 280, 4, gr=(200, 384))
# the desk
with b.an(-1390, 0, 0):
    b.kasten('m_sand', -46, -80, 0, 30, 80, 10, 3); b.box(-46, -80, 0, 30, 80, 10, 'x_clip'); b.dreh('m_sand', [(26, 10), (18, 18), (16, 40), (24, 50), (26, 56), (0, 56)], 14, (96, 96)); clip(b, -20, -20, 10, 20, 20, 58)
    holocron(b, 0, 0, 58, 6, False, 0); b.licht((0, 0, 96), 170, FARBEN['blau'], S_AUSGANG + 3); b.licht((26, 0, 90), 90, FARBEN['blau'])
    b.quad('h_blau', (-44, 0, 22), (44, 0, 22), (44, 0, 110), (-44, 0, 110), (0, 0, 1, 1), fein=999); b.quad('h_blau', (0, -44, 22), (0, 44, 22), (0, 44, 110), (0, -44, 110), (0, 0, 1, 1), fein=999)
with b.an(-1470, 0, 0): b.kasten('w_fries', -10, -120, 200, 14, 120, 262, 5, gr=(256, 62))
statue(b, -1440, -190, 0, 90, .95); statue(b, -1440, 190, 0, 90, .95)
# reading places, chairs pushed back in a hurry four thousand years ago
for x, y, w in ((-1120, -40, 4), (-1120, 70, -6), (-830, -220, 90), (-830, 226, 88)):
    with b.an(x, y, 0, w): b.kasten('m_leder', -44, -18, 32, 44, 18, 37, 1.5); [b.kasten('m_russ', s * 34 - 4, -14, 0, s * 34 + 4, 14, 32, 1) for s in (-1, 1)]; clip(b, -44, -18, 0, 44, 18, 37); [b.kasten(R.choice(('m_stoff', 'm_leder', 'm_russ')), -34 + 19 * k, -9, 37, -20 + 19 * k, 8, 39 + k % 3, .5) for k in range(4)]; b.kasten('l_blau', 20, -7, 41, 30, 0, 41.6, 0)
    b.licht((x, y, 70), 50, FARBEN['blau'])
laterne(b, -1030, -130, 0, 110); kiste(b, -850, 100, 0, 20, 40); [b.kasten('m_leder', -870 + 12 * k, 70 + 5 * k, 0, -862 + 12 * k, 90 + 3 * k, 14, 1) for k in range(3)]
for x, y, z0, z1 in ((-1470, 60, 276, 150), (-1200, -314, 276, 120), (-780, 300, 276, 40), (-1050, 316, 276, 60)): ranke(b, x, y, z0, z1, 6, 40)
asche(b, -1000, 40, 0, 120, 70, 6, 20); asche(b, -1300, 270, 0, 90, 40, 9)
for x in (-1330, -1120, -900): b.licht((x, 0, 240), 95, KALT)
b.licht((-1130, -230, 170), 60, KALT); b.licht((-900, 250, 170), 60, KALT); b.licht((-700, 0, 130), 50, WARM)
