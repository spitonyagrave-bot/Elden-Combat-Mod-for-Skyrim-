# 06 DIE TREPPE: round a stone core down, x -72..568, y 840..1480, z 0..-960. The deeper, the more root and the less wall.
# On the last landing an Ysanna waits. Up to here one was a thief, from here on one is a guest or an enemy.
b.gruppe = 'treppe'; TX, TY, TW, TB = -72, 840, 640, 144     # corner, side, width of the flights
if not START: START = (0, 900, 40)
oeffnung('r06', 'r03', -72, 664, 0, 72, 688, 160); oeffnung('r06', 'r07', 860, 1336, U, 884, 1480, U + 176)
huelle(-72, 688, 72, 816, 0, 176, 'f_fliesen', 'c_kassette', 'w_grab', loch={'s': [(-72, 0, 72, 160)], 'n': [(-72, 0, 72, 176)]})
for s in (-1, 1): b.kasten('w_lese', s * 72 - 10, 740, 0, s * 72 + 10, 770, 176, 4); feuerschale(b, s * 52, 716, 0, 60, 9)
X9, Y9 = TX + TW, TY + TW
huelle(TX, TY, X9, Y9, U, 200, 'f_platten', 'c_kassette', 'fels_wurzel', loch={'s': [(-72, 0, 72, 176)], 'e': [(1336, U, 1480, U + 176)]})
b.box(TX + TB, TY + TB, U, X9 - TB, Y9 - TB, 200, 'x_caulk', False, seite='w_grab')    # the core
L = TW - 2 * TB; N = 16; H = 160
ECK = [(TX, TY), (X9 - TB, TY), (X9 - TB, Y9 - TB), (TX, Y9 - TB)]       # sw se ne nw
for k in range(6):
    z0, z1 = -H * k, -H * (k + 1); ex, ey = ECK[k % 4]; r = 'ensw'[0]
    if k: b.box(ex, ey, z0 - 30, ex + TB, ey + TB, z0, 'm_sand', o='f_platten', u='m_sand')
    else: b.box(ex, ey, -30, ex + TB, ey + TB, 0, 'm_sand', o='f_fliesen', u='m_sand')
    for i in range(N):
        t0, t1 = L * i / N, L * (i + 1) / N; z = z0 - H * (i + 1) / N
        q = [(TX + TB + t0, TY, TX + TB + t1, TY + TB), (X9 - TB, TY + TB + t0, X9, TY + TB + t1), (X9 - TB - t1, Y9 - TB, X9 - TB - t0, Y9), (TX, Y9 - TB - t1, TX + TB, Y9 - TB - t0)][k % 4]
        b.box(q[0], q[1], z - 30, q[2], q[3], z, 'm_sand', o='f_platten')
    # a lamp per flight, further down it is only the root that glows
    mx, my = [(TX + TW / 2, TY + 20), (X9 - 20, TY + TW / 2), (TX + TW / 2, Y9 - 20), (TX + 20, TY + TW / 2)][k % 4]
    b.licht((mx, my, z0 + 40), [330, 290, 260, 250, 260, 290][k], [WARM, WARM, SONNE, (1, .62, .3), (1, .6, .28), (1, .62, .3)][k])
    cx, cy = [(TX + TW / 2, TY + 72), (X9 - 72, TY + TW / 2), (TX + TW / 2, Y9 - 72), (TX + 72, TY + TW / 2)][k % 4]; b.licht((cx, cy, z0 + 30), 200, (1, .66, .36))
    if k < 3: b.kasten('m_bronze', mx - 5, my - 5, z0 + 20, mx + 5, my + 5, z0 + 26, 1); b.dreh('m_glut', [(0, 0)], 3) if False else b.kasten('l_bern', mx - 3, my - 3, z0 + 26, mx + 3, my + 3, z0 + 34, 1)
for k in range(34):
    s = k % 4; t = R.uniform(30, TW - 30); x, y = [(TX + t, TY + 5), (X9 - 5, TY + t), (TX + t, Y9 - 5), (TX + 5, TY + t)][s]; z = -100 - 860 * (k / 34) ** .7
    ranke(b, x, y, min(170, z + 260), z - 40, 5 + 9 * k / 34, 44, k + 100)
wurzel(b, [(X9 - 20, Y9 - 200, -640), (X9 - 40, Y9 - 130, -800), (X9 - 24, Y9 - 40, -900), (X9 - 130, Y9 - 16, -930), (X9 - 220, Y9 - 30, -955)], 30, 12, 10)
b.licht((X9 - 72, Y9 - 72, U + 120), 260, (1, .68, .36))
for x, y in ((0, 1408), (200, 1408), (0, 1160), (0, 912), (248, 912)): b.licht((x, y, U + 110), 130, (1, .62, .3))
# the last landing: a small shrine of the Ysanna, fresh leaves, a bowl
with b.an(X9 - 200, Y9 - 22, U, 0): b.kasten('m_sand', -34, -12, 0, 34, 14, 22, 3); clip(b, -34, -12, 0, 34, 14, 22); [b.rohr('m_leder', [(-20 + 13 * k, 0, 22), (-20 + 13 * k + 2, 0, 34 + 4 * (k % 2))], 1.1, 5) for k in range(4)]; b.dreh('m_bronze', [(5, 22), (9, 27), (8, 27), (0, 24)], 12); b.quad('x_laub', (-26, 4, 20), (26, 4, 20), (26, 4, 72), (-26, 4, 72), (0, 0, 1, 1), fein=999)
huelle(X9 + 24, 1336, 860, 1480, U, U + 176, 'f_platten', 'c_kassette', 'w_grab', loch={'w': [(1336, U, 1480, U + 176)], 'e': [(1336, U, 1480, U + 176)]})
b.licht((730, 1408, U + 140), 150, (1, .68, .36))
