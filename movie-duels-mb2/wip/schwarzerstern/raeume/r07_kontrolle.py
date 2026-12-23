# 7 KONTROLLE  x 1000..1560, y -256..256: control bridge; hole plates over a lit gap, pipes, cables, green screens, stars in the south window
b.gruppe = 'kontrolle'
x0, y0, x1, y1, h = 1000, -256, 1560, 256, 240
if 'r06' not in da and not START: START = (1040, 0, 40)
F = (1080, 40, 1480, 200)
huelle(x0, y0, x1, y1, 0, h, 'f_schacht', 'c_dunkel', 'w_schacht_a', n='w_gang_b', s='w_schacht_b', loch={'w': [(-64, 0, 64, 128)], 'e': [(-64, 0, 64, 128)], 's': [(F[0], F[1], F[2], F[3])]}, dl=[(x0, -96, x1, 96)])
b.box(x0 - 24, -96, -64, x1 + 24, 96, -40, 'x_caulk', o='c_dunkel', detail=False)
for s in (-1, 1): b.box(x0 - 24, min(s * 96, s * 120), -64, x1 + 24, max(s * 96, s * 120), -24, 'x_caulk', n='w_band', s='w_band', detail=False); b.kasten('m_kante_bern', x0, s * 99 - 4, -2, x1, s * 99 + 4, 2, 1, gr=(128, 8))
for x in (x0, x1): b.box(min(x, x + (24 if x > x0 else -24)), -96, -40, max(x, x + (24 if x > x0 else -24)), 96, 0, 'm_dunkel', detail=False)
b.box(x0, -96, -5, x1, 96, 0, 'm_dunkel', o='f_loch', u='f_loch')
for x in range(1050, 1560, 100): b.licht((x, 0, -28), 55, BERN); b.kasten('l_bern', x - 3, -80, -39, x + 3, 80, -37, 0); b.kasten('m_dunkel', x - 54, -96, -16, x - 48, 96, -5, 1)
for y, r in ((-60, 8), (-30, 5), (48, 11)): b.rohr('m_rohr' if r > 7 else 'm_rot', [(x0, y, -26), (x1, y, -26)], r, 8, (128, 64))
# window to the stars and its sky
fx0, fz0, fx1, fz1 = F
b.box(fx0, y0 - 14, fz0, fx1, y0 - 12, fz1, 'x_glas'); b.box(fx0, y0 - 16, fz0, fx1, y0 - 10, fz1, 'x_clip')
for x in (fx0, 1213, 1347, fx1): b.kasten('m_dunkel', x - 9, y0 - 24, fz0, x + 9, y0 + 6, fz1, 3)
for z in (fz0, fz1): b.kasten('m_warn', fx0 - 10, y0 - 2, z - 9, fx1 + 10, y0 + 9, z + 9, 2, gr=(128, 18))
for z in (-300, 500): b.box(1060, -900, z, 1600, y0 - 24, z + 24, 'himmel', detail=False)
b.box(1060, -924, -300, 1600, -900, 524, 'himmel', detail=False); b.box(1036, -900, -300, 1060, y0 - 24, 524, 'himmel', detail=False); b.box(1600, -900, -300, 1624, y0 - 24, 524, 'himmel', detail=False)
b.wand('y', y0 - 48, y0 - 24, 1036, 1624, -300, 524, 'x_caulk', [(fx0, fz0, fx1, fz1)], s='w_schacht_a', o='m_dunkel', u='m_dunkel', w='m_dunkel', e='m_dunkel')
# desks: a row at the window, a row at the north wall, the officer's post in the middle
for i, x in enumerate((1130, 1240, 1350, 1440)): konsole(b, x, y0 + 40, 0, 180, 104, R.choice([('s_gruen1', 's_gruen2'), ('s_gruen3', 's_gruen1')]), hoch=False, stark=55); stuhl(b, x + 4, y0 + 96, 0, 180 + (i * 37 % 50) - 25)
for i, x in enumerate((1090, 1200, 1310, 1420)): konsole(b, x, y1 - 26, 0, 0, 108, (('s_gruen2', 's_gruen3'), ('s_gruen1',), ('s_gruen3', 's_gruen1'), ('s_gruen2', 's_liste'))[i], stark=95)
for i, x in enumerate((1090, 1310)): stuhl(b, x, y1 - 82, 0, i * 30 - 10)
for i, (x, y) in enumerate(((1120, 150), (1230, 170), (1370, 150), (1480, 60))): monitor(b, x, y, h - 8 - 0, 0 if i < 3 else 270, ('s_gruen1', 's_gruen3', 's_gruen2', 's_grund')[i], 64, 42, 16, 0); [b.rohr('m_dunkel', [(x + s * 12, y, h), (x + s * 12, y, h - 14)], 2, 6) for s in (-1, 1)]
# the "eye" display: big round screen on the east end above the door
with b.an(x1 - 3, 0, 190, 270): b.kasten('m_schwarz', -70, -3, -44, 70, 2, 42, 3); b.quad('s_karte', (-64, -3.4, -40), (64, -3.4, -40), (64, -3.4, 38), (-64, -3.4, 38), (0, .1, 1, .8))
# ceiling: pipes, a cable tray, many loose cables
rohrbuendel(b, (x0, -150, h - 40), (x1, -150, h - 40), [(0, 0, 18, 'm_rohr'), (30, 8, 7, 'm_rot'), (-28, 6, 9, 'm_stahl')], 140); rohrbuendel(b, (x0, 214, h - 30), (x1, 214, h - 30), [(0, 0, 12, 'm_rohr'), (-22, 8, 5, 'm_gelb')], 140)
b.kasten('m_dunkel', x0, -30, h - 22, x1, 30, h - 16, 1); 
for i in range(15):
    x = x0 + 24 + i * 36; a = R.uniform(-26, 26); b.seil('m_kabel', (x, a, h - 22), (x + R.uniform(60, 160), a + R.uniform(-60, 60), h - 18), R.uniform(14, 46), R.uniform(1.2, 2.6))
for i in range(6): x = x0 + 70 + i * 85; b.rohr('m_kabel', [(x, -28, h - 20), (x + 6, -50, h - 60), (x + 2, -52, h - 90 - i * 7 % 30)], 1.7, 6)
for x in (1060, 1280, 1500): b.kasten('w_rippe', x - 12, y0, h - 30, x + 12, y1, h, 4, gr=(200, 64))
for x, s in ((1170, -1), (1390, -1), (1170, 1), (1390, 1)): b.kasten('m_dunkel', x - 20, s * 70 - 7, h - 34, x + 20, s * 70 + 7, h - 22, 2); b.kasten('l_rot', x - 16, s * 70 - 5, h - 37, x + 16, s * 70 + 5, h - 34, 1); b.licht((x, s * 70, h - 60), 80, ROT); b.quad('h_rot', (x - 60, s * 70 - 60, h - 40), (x - 60, s * 70 + 60, h - 40), (x + 60, s * 70 + 60, h - 40), (x + 60, s * 70 - 60, h - 40), (0, 0, 1, 1), fein=999)
b.licht((1280, 0, 170), 110, KALT, S_NORM); b.licht((1280, 0, 170), 170, ROT, S_ALARM); b.licht((1280, -160, 150), 90, (.6, .75, 1)); b.licht((1040, 0, 150), 60, WARM); b.licht((1520, -190, 120), 70, BERN)
for s in (-1, 1): gelaender(b, (1130, s * 108, 0), (1430, s * 108, 0), 38) if s < 0 else None
spind(b, 1520, y0, 0, 180, 1); kiste(b, 1524, 216, 0, 9, 48, 'p_kiste_rot'); fass(b, 1024, -226, 0, 'm_dunkel', 12, 42)
