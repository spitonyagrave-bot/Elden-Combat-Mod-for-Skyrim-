# 4 WACHSTUBE  x -640..-160, y -1600..-1216: lived in, warm, a sabacc game somebody left in a hurry
b.gruppe = 'wache'
x0, y0, x1, y1, h = -640, -1600, -160, -1216, 176
huelle(x0, y0, x1, y1, 0, h, 'f_gang', 'c_dunkel', 'w_gang_a', e='w_gang_b', s='w_schacht_a', loch={'e': [(-1456, 0, -1328, 128)]})
tuer(-148, -1392, 0, 90, 128, 128, 'x_wache')
if 'r03' not in da: START = (-300, -1300, 40)
for x in (-560, -400, -240): b.kasten('w_rippe', x - 12, y0, h - 22, x + 12, y1, h, 3, gr=(200, 64))
for x, y in ((-480, -1500), (-480, -1310), (-320, -1500)): lampe(b, (x - 34, y, h - 1), (x + 34, y, h - 1), 'l_bern', 6, 4, schein='h_bern')
b.licht((-480, -1410, 150), 170, WARM, S_NORM); b.licht((-250, -1400, 150), 120, WARM, S_NORM); b.licht((-560, -1540, 120), 70, BERN); b.licht((-400, -1410, 150), 120, ROT, S_ALARM)
# table with the game
tisch(b, -470, -1420, 0, 8, 116, 74, 33); 
for a, (px, py) in enumerate(((-470, -1482), (-470, -1356), (-556, -1420), (-388, -1424))): stuhl(b, px, py, 0, (180, 0, 90 - 180, 90)[a] + (0, 24, -12, 30)[a])
karten(b, -492, -1440, 33.2, 0); karten(b, -462, -1398, 33.2, 170); karten(b, -440, -1432, 33.2, 80, 3)
for q in ((-508, -1412, 0), (-446, -1444, 0), (-432, -1402, 1)): becher(b, q[0], q[1], 33, um=bool(q[2]))
for i in range(9): b.dreh_an = None; b.kasten('m_bronze', -476 + (i * 7) % 17, -1424 + (i * 5) % 13, 33 + (i % 3) * .8, -473 + (i * 7) % 17, -1421 + (i * 5) % 13, 33.8 + (i % 3) * .8, .2)
lampe(b, (-500, -1420, 128), (-440, -1420, 128), 'l_bern', 12, 5); [b.rohr('m_schwarz', [(x, -1420, 128), (x, -1420, h)], 1.4, 6) for x in (-490, -450)]; b.licht((-470, -1420, 104), 95, BERN)
strahl(b, (-470, -1420, 122), 18, (-470, -1420, 36), 58, 'x_strahl_warm')
# lockers and the uniform (disguise)
spind(b, -300, y1 - 24, 0, 0, 4); spind(b, -500, y1 - 24, 0, 0, 3); uniform(b, -402, y1 - 26, 0, 0); b.licht((-402, y1 - 60, 120), 85, WEISS); lampe(b, (-420, y1 - 6, 120), (-384, y1 - 6, 120), 'l_weiss', 4, 3)
b.kasten('m_dunkel', -350, -1290, 0, -230, -1268, 17, 2); clip(b, -350, -1290, 0, -230, -1268, 17); b.kasten('m_leder', -300, -1284, 17, -270, -1272, 21, 1.5)
# bunks and duty board
pritsche(b, -590, -1560, 0, 0, True); pritsche(b, -590, -1262, 0, 0, True); b.kasten('m_stoff', -640, -1530, 0, -600, -1510, 12, 4)
gewehre(b, -300, y0, 52, 180, 6); konsole(b, -430, y0 + 24, 0, 180, 110, ('s_liste', 's_grund'), stark=60, licht='l_kalt', farbe=(.6, .8, 1)); stuhl(b, -424, y0 + 78, 0, 190)
banner(b, x0 + 4, -1410, 150, 90, 60, 120); monitor(b, -230, y0 + 10, 140, 180, 's_puls', 60, 40, 10, 0)
fass(b, -190, -1560, 0, 'm_dunkel', 12, 40); kiste(b, -196, -1250, 0, 12, 44); kiste(b, -190, -1246, 44, -10, 30, 'p_kiste_rot')
rohrbuendel(b, (x0, -1580, 150), (x1, -1580, 150), [(0, 0, 8, 'm_rohr'), (-14, 6, 4, 'm_rot')], 120); b.seil('m_kabel', (-620, -1480, 172), (-480, -1420, 172), 22, 1.6)
