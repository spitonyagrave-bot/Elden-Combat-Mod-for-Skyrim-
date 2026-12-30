# 02 DER ABSTIEG: round the peak of the holy mountain down, x -72..568, y -452..188, z 0..-910. Marble, then old brick, then rock, then black masonry: four temples on top of each other.
# Down there the light gets redder; the rock in the middle does not care, it glows by itself.
b.gruppe = 'abstieg'; TX, TY, TW, TB = -72, -452, 640, 144
if not START: START = (0, -380, 40)
oeffnung('r02', 'r03', -72, 188, U1, 72, 212, U1 + 176)
X9, Y9 = TX + TW, TY + TW; H, N, L = 130, 16, TW - 2 * TB
ZON = [(200, -130, 'w_tempel', 'f_tempel', 'm_marmor'), (-130, -390, 'w_alt', 'w_alt', 'm_alt'), (-390, -650, 'fels', 'm_alt', 'm_alt'), (-650, U1, 'w_grab', 'f_sith', 'm_nacht')]
b.box(TX - 24, TY - 24, U1 - 24, X9 + 24, Y9 + 24, U1, 'x_caulk', False, o='f_sith'); b.box(TX - 24, TY - 24, 200, X9 + 24, Y9 + 24, 224, 'x_caulk', False, u='c_tempel')
for z1, z0, w, f, m in ZON:
    k = dict(o=m, u=m)
    b.wand('x', TX - 24, TX, TY - 24, Y9 + 24, z0, z1, 'x_caulk', e=w, **k); b.wand('x', X9, X9 + 24, TY - 24, Y9 + 24, z0, z1, 'x_caulk', w=w, **k)
    b.wand('y', TY - 24, TY, TX - 24, X9 + 24, z0, z1, 'x_caulk', [(-72, 0, 72, 200)] if z1 > 0 else [], n=w, w=m, e=m, **k); b.wand('y', Y9, Y9 + 24, TX - 24, X9 + 24, z0, z1, 'x_caulk', [(-72, U1, 72, U1 + 176)] if z0 == U1 else [], s=w, w=m, e=m, **k)
    if z1 < 200:
        for a in ((TX, TY, X9, TY + 8), (TX, Y9 - 8, X9, Y9), (TX, TY, TX + 8, Y9), (X9 - 8, TY, X9, Y9)): b.kasten(m, a[0], a[1], z1 - 7, a[2], a[3], z1 + 7, 2)
b.box(TX + TB, TY + TB, U1, X9 - TB, Y9 - TB, 200, 'x_caulk', False, seite='fels_licht')
for k in range(26):    # the peak itself: rock bulging out of the straight core
    s = k % 4; t = R.uniform(40, L - 40); d = R.uniform(-8, 6); p = [(TX + TB + t, TY + TB - d), (X9 - TB + d, TY + TB + t), (TX + TB + t, Y9 - TB + d), (TX + TB - d, TY + TB + t)][s]; felsen(p[0], p[1], 150 - 1020 * k / 25, R.uniform(26, 44), k + 5, 'fels_licht', 1.5, False, 9)
ECK = [(TX, TY), (X9 - TB, TY), (X9 - TB, Y9 - TB), (TX, Y9 - TB)]
stoff = lambda z: next(q for q in ZON if q[1] <= z + 1 <= q[0] + 2)
for k in range(8):
    z0 = -H * k; ex, ey = ECK[k % 4]; q9 = stoff(z0 - 1) if k else ZON[0]
    if k < 7: b.box(ex, ey, z0 - 30, ex + TB, ey + TB, z0, q9[4], o=q9[3], u=q9[4])
    if k == 7: break
    for i in range(N):
        t0, t1 = L * i / N, L * (i + 1) / N; z = z0 - H * (i + 1) / N; m = stoff(z)
        q = [(TX + TB + t0, TY, TX + TB + t1, TY + TB), (X9 - TB, TY + TB + t0, X9, TY + TB + t1), (X9 - TB - t1, Y9 - TB, X9 - TB - t0, Y9), (TX, Y9 - TB - t1, TX + TB, Y9 - TB - t0)][k % 4]
        z > U1 and b.box(q[0], q[1], max(U1, z - 30), q[2], q[3], z, m[4], o=m[3])
    mx, my = [(TX + TW / 2, TY + 30), (X9 - 30, TY + TW / 2), (TX + TW / 2, Y9 - 30), (TX + 30, TY + TW / 2)][k % 4]; f = [KALT, KALT, STAUB, WARM, GLUT, GLUT, ROT][k]
    b.licht((mx, my, z0 + 50), [170, 150, 150, 130, 130, 120, 120][k], f); cx, cy = [(TX + TW / 2, TY + TB - 26), (X9 - TB + 26, TY + TW / 2), (TX + TW / 2, Y9 - TB + 26), (TX + TB - 26, TY + TW / 2)][k % 4]; b.licht((cx, cy, z0 + 20), 130, (.7, .82, 1)); ex9, ey9 = ECK[(k + 1) % 4]; b.licht((ex9 + 72, ey9 + 72, z0 - H + 110), 90, f)
    lx, ly = [(TX + TW / 2, TY + 8), (X9 - 8, TY + TW / 2), (TX + TW / 2, Y9 - 8), (TX + 8, TY + TW / 2)][k % 4]
    if k < 2: b.kasten('m_bronze', lx - 9, ly - 9, z0 + 18, lx + 9, ly + 9, z0 + 24, 1); b.kasten('l_blau', lx - 4, ly - 4, z0 + 24, lx + 4, ly + 4, z0 + 44, 1); schein(lx, ly, z0 + 34, 30, 'blau')
    elif k < 6: b.kasten('m_rost', lx - 12, ly - 12, z0 + 6, lx + 12, ly + 12, z0 + 10, 1); rl.kerzen(b, lx, ly, z0 + 10, 4, 7, k, 0)
# traces: a scratch of something with treads down all stairs (left side), a lost training sphere, a child's drawing of the window
for k in range(7):
    ex, ey = ECK[k % 4]; z = -H * k + .4
    if k > 1:
        for q in (52, 74): b.quad('m_erde', (ex + q, ey + 10, z), (ex + q + 7, ey + 10, z), (ex + q + 7, ey + TB - 10, z), (ex + q, ey + TB - 10, z), fein=99)
with b.an(X9 - 40, TY + 40, -H): rl.kugel(b, 'm_stahl', 0, 0, 7, 7, 12); [rl.kugel(b, 'm_schwarz', 6.4 * math.cos(a), 6.4 * math.sin(a), 7, 1.5, 6) for a in (0, 1.5, 3, 4.5)]
truemmer(b, X9 - 60, Y9 - 60, -H * 2, 5, 40, 18, 9); truemmer(b, TX + 40, Y9 - 40, -H * 3, 4, 26, 16, 10, 'm_alt')
b.licht((0, Y9 - 72, U1 + 120), 150, ROT)
