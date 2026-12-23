# 05 DIE SCHMIEDE: x 760..1480, y -320..320, z 0..260, east of the dome. Here they built the blades. Black stone, bronze, embers.
# Alone here: light as a tool. A beam from the great crystal has to go over three lenses to the seal.
b.gruppe = 'schmiede'
if not START: START = (900, 0, 40)
oeffnung('r05', 'r03', 664, -64, 0, 688, 64, 160)
huelle(664 + 24, -64, 736, 64, 0, 160, 'f_fliesen', 'c_kassette', 'w_schmiede', loch={'w': [(-64, 0, 64, 160)], 'e': [(-64, 0, 64, 160)]})
huelle(760, -320, 1480, 320, 0, 260, 'f_fliesen', 'c_kassette', 'w_schmiede', loch={'w': [(-64, 0, 64, 160)]})
# lenses: L0 (900, 220), L1 (1360, 220), L2 (1360, -220); crystal at (900, -220); seal at (1120, 0) in the middle
KR, LI, SI = (890, -220), [(890, 220), (1370, 220), (1370, -220)], (1130, 0); ZS = 62
with b.an(*KR, 0): b.dreh('m_bronze', [(34, 0), (36, 8), (26, 16), (20, 40), (26, 48), (0, 48)], 16, (96, 96)); clip(b, -28, -28, 0, 28, 28, 100); [kristall(b, 9 * math.cos(k * 1.26), 9 * math.sin(k * 1.26), 40, 58 - 7 * (k % 3), 6, k * 72, 14) for k in range(5)]; kristall(b, 0, 0, 44, 78, 9)
b.licht((*KR, 110), 190, (.6, .85, 1))
for k, (x, y) in enumerate(LI):
    with b.an(x, y, 0, 45 + 90 * k):
        b.dreh('m_bronze', [(24, 0), (25, 6), (10, 12), (7, 38), (14, 42)], 14, (64, 64)); clip(b, -18, -18, 0, 18, 18, 90)
        for q in (-1, 1): b.rohr('m_bronze', [(q * 10, 0, 40), (q * 21, 0, 52), (q * 21, 0, 74)], 2.4, 7)
    b.gruppe = 'linse%d@x_linse%d' % (k, k)
    with b.ent(classname='func_rotating' if False else 'func_static', targetname='x_linse%d' % k): b.box(x - 4, y - 4, ZS - 4, x + 4, y + 4, ZS + 4, 'x_nichts')
    with b.an(x, y, ZS, [-45, 225, 135][k]):
        with b.an(0, 0, 0, 0, 90): b.dreh('m_bronze', [(15, -2.4), (18, -1.6), (18, 1.6), (15, 2.4)], 20, (32, 32)); b.dreh('l_kalt', [(0, -1), (15, -.5)], 20); b.dreh('l_kalt', [(15, .5), (0, 1)], 20)
    b.gruppe = 'schmiede'; b.licht((x, y - (20 if y > 0 else -20), ZS + 30), 60, (.6, .85, 1), 44 + k)
def strahl_an(name, p, q, an):
    alt = b.gruppe
    with b.ent(classname='func_usable', targetname=name, spawnflags=0 if an else 1): m = [(p[i] + q[i]) / 2 for i in (0, 1)]; b.box(m[0] - 1, m[1] - 1, ZS - 1, m[0] + 1, m[1] + 1, ZS + 1, 'x_nichts')
    b.gruppe = name + '@' + name; A, B = np.array((*p, ZS), float), np.array((*q, ZS), float); d = norm(B - A); s = np.cross(d, (0, 0, 1))
    for w in range(3): t = s * math.cos(w * 1.047) + np.array((0, 0, 1.)) * math.sin(w * 1.047); b.quad('x_lichtstrahl', A - t * 5, A + t * 5, B + t * 5, B - t * 5, (0, 0, 1, 1), fein=9999)
    b.gruppe = alt
strahl_an('x_strahl0', KR, LI[0], True); strahl_an('x_strahl1', LI[0], LI[1], False); strahl_an('x_strahl2', LI[1], LI[2], False); strahl_an('x_strahl3', LI[2], SI, False)
with b.an(*SI, 0):  # the seal waits in a cage of bronze
    b.dreh('m_bronze', [(40, 0), (42, 8), (30, 14), (24, 34), (30, 42), (0, 42)], 18, (96, 96)); clip(b, -30, -30, 0, 30, 30, 90); b.dreh('l_orange', [(10, 52), (12, 60), (10, 68), (0, 70)], 12); b.dreh('m_schwarz', [(0, 50), (10, 52)], 12)
    for k in range(6): a = k * 1.047; b.rohr('m_bronze', [(24 * math.cos(a), 24 * math.sin(a), 40), (26 * math.cos(a), 26 * math.sin(a), 70), (6 * math.cos(a), 6 * math.sin(a), 92)], 1.8, 6)
b.licht((*SI, 120), 110, FARBEN['orange'], 47)
# work benches with half finished hilts, hearth in the east wall
for x, y, w in ((1130, 292, 0), (1130, -292, 180)):
    with b.an(x, y, 0, w):
        b.kasten('m_schwarz', -120, -24, 34, 120, 24, 42, 2); [b.kasten('m_schwarz', s * 96 - 8, -20, 0, s * 96 + 8, 20, 34, 2) for s in (-1, 1)]; clip(b, -120, -24, 0, 120, 24, 42)
        for k in range(6): hilt(b, -90 + 34 * k, -4 + 5 * (k % 3), 43.8, 50 + 31 * k, k)
        b.dreh('m_stahl', [(0, 42), (6, 42), (7, 52), (0, 52)], 10); kristall(b, 62, 6, 42, 9, 2.4); kristall(b, 70, 2, 42, 6, 2, 0, 60)
b.kasten('m_russ', 1440, -80, 0, 1482, 80, 150, 8); b.quad('m_glut', (1439, 52, 26), (1439, -52, 26), (1439, -52, 96), (1439, 52, 96), (0, 0, 1.4, 1)); b.kasten('m_bronze', 1426, -60, 14, 1444, 60, 26, 3); b.box(1424, -80, 0, 1480, 80, 150, 'x_clip'); b.licht((1400, 0, 66), 240, GLUT)
for x in (820, 1010, 1250, 1450):
    for s in (-1, 1): b.kasten('w_schmiede', x - 17, s * 320 - 13, 0, x + 17, s * 320 + 13, 260, 4, gr=(200, 320))
for y in (-160, 160): feuerschale(b, 1450, y, 0, 110)
kiste(b, 800, 270, 0, 12, 42); kiste(b, 846, 284, 0, -9, 36); laterne(b, 800, -120, 0, 110)
for x, y, z0, z1 in ((770, 180, 256, 80), (1474, 250, 256, 120), (1240, -314, 256, 150)): ranke(b, x, y, z0, z1, 6, 40)
for x in (900, 1130, 1360): b.licht((x, 0, 220), 70, WARM)
