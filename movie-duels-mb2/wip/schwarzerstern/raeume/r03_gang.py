# 3 RIPPENGANG  x -112..112, y -1616..-1000 =====================
b.gruppe = 'gang'
gy0, gy1, gh = -1616, -1000, 208
b.platte(-136, gy0, 136, gy1 + 24, -40, -16, 'x_caulk', o='c_dunkel', detail=False); b.platte(-112, gy0, 112, gy1, gh, gh + 24, 'x_caulk', u='c_dunkel', detail=False)
for s in (-1, 1): b.box(min(s * 112, s * 64), gy0, -16, max(s * 112, s * 64), gy1, 0, 'f_gang')
b.box(-64, gy0, -4, 64, gy1, 0, 'x_caulk', o='f_loch', u='f_loch'); 
b.wand('x', -136, -112, gy0, gy1, -16, gh, 'x_caulk', [(-1456, -16, -1328, 128)], e='w_gang_a'); b.wand('x', 112, 136, gy0, gy1, -16, gh, 'x_caulk', [(-1296, -16, -1168, 128)], w='w_gang_a')
for x0, y in ((-136, -1456), (112, -1296)): b.box(x0, y, -16, x0 + 24, y + 128, 0, 'f_gang')
b.wand('y', gy1, gy1 + 24, -112, 112, -16, gh, 'x_caulk', [(-64, -16, 64, 128)], s='w_gang_b'); b.box(-64, gy1, -16, 64, gy1 + 24, 0, 'f_gang')
tuer(0, -1628, 0, 0, 128, 128, 'x_gang'); tuer(0, -988, 0, 0, 128, 128)
for y in range(-1584, -1000, 124): rippe_gang(y, 112, gh)
for i, y in enumerate(range(-1522, -1010, 124)):
    b.licht((0, y, 160), 105, KALT, S_NORM); b.licht((0, y, 160), 90, ROT, S_ALARM); lampe(b, (-34, y, gh - 6), (34, y, gh - 6), breit=5, tief=4, schein='h_weiss'); b.licht((0, y, -11), 34, BERN); b.kasten('l_bern', -40, y - 2, -15, 40, y + 2, -13, 0)
rohrbuendel(b, (-84, gy0, 172), (-84, gy1, 172), [(0, 0, 11, 'm_rohr'), (22, 8, 5, 'm_rot'), (-14, -16, 4, 'm_kabel')], 124); rohrbuendel(b, (84, gy0, 172), (84, gy1, 172), [(0, 0, 11, 'm_rohr'), (-20, 9, 4, 'm_stahl')], 124)
for a, e in (((-60, -1500, 180), (40, -1400, 190)), ((60, -1180, 184), (-30, -1080, 190))): b.seil('m_kabel', a, e, 34, 1.8)

oeffnung('r03', 'r04', -160, -1470, -40, -136, -1310, 150)
oeffnung('r03', 'r05', 136, -1310, -40, 160, -1150, 150)
oeffnung('r03', 'r06', -80, -976, -40, 80, -960, 150)
b.box(-136, gy0 - 24, -40, 136, gy0, 0, 'x_caulk', detail=False, o='f_gang')
