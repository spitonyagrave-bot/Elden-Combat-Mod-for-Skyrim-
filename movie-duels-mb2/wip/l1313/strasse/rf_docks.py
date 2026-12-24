# DOCKS ueber dem Schacht: Reparaturplattform x 900..1500, y -1500..-900 und Frachthafen "The Wharf" x 900..1760, y 900..1700
b.gruppe = 'dock_sued'
def plattform(poly, z=0):
    b.prisma(poly, z - 34, z, 'm_dunkel', o='f_platte', detail=False)
    for p, q in zip(poly, poly[1:] + poly[:1]):
        if p[0] <= 901 and q[0] <= 901: continue
        d = norm(np.subtract((*q, 0), (*p, 0))); n = (d[1], -d[0]); roehre(b, [(p[0] + n[0] * 3, p[1] + n[1] * 3, z - 16), (q[0] + n[0] * 3, q[1] + n[1] * 3, z - 16)], 'orange', 2)
        b.quad('m_warn', (p[0] + n[0], p[1] + n[1], z - 10), (q[0] + n[0], q[1] + n[1], z - 10), (q[0] + n[0], q[1] + n[1], z - 1), (p[0] + n[0], p[1] + n[1], z - 1), (0, 0, math.dist(p, q) / 64, 1))
P1 = [(900, -1500), (1380, -1500), (1500, -1380), (1500, -1020), (1380, -900), (900, -900)]; plattform(P1)
P2 = [(900, 900), (1620, 900), (1760, 1040), (1760, 1560), (1620, 1700), (900, 1700)]; plattform(P2)
for (x0, x1, ys) in ((900, 1400, (-1400, -1200, -1000)), (900, 1640, (1000, 1300, 1600))):
    for y in ys: b.rohr('m_dunkel', [(x1, y, -34), (902, y, -420)], 20, 8, (128, 64)); b.kasten('m_dunkel', 900, y - 30, -450, 930, y + 30, -390, 4)
for p, q in ((P1[0], P1[1]), (P1[1], P1[2]), (P1[4], P1[5]), (P1[3], P1[4]), (P2[0], P2[1]), (P2[1], P2[2]), (P2[3], P2[4]), (P2[4], P2[5])): gelaender(b, (*p, 0), (*q, 0), 40, grob=True)
b.box(1497, -1380, 0, 1503, -1020, 60, 'x_clip'); b.box(1757, 1040, 0, 1763, 1560, 60, 'x_clip')
def feld(x, y, r):     # Landekreuz
    for i in range(20):
        a = i * math.pi / 10; b.kasten('l_' + ('orange' if i % 2 else 'cyan'), x + r * math.cos(a) - 6, y + r * math.sin(a) - 6, 0, x + r * math.cos(a) + 6, y + r * math.sin(a) + 6, 2, .8)
    for a in range(45, 360, 90): b.licht((x + r * .8 * math.cos(math.radians(a)), y + r * .8 * math.sin(math.radians(a)), 70), 240, N['kalt'])
feld(1220, -1200, 200); feld(1360, 1300, 260)
strassenlampe(b, 930, -1470, 0, 180, 200, 'kalt', 320); strassenlampe(b, 1440, -930, 0, 60, 200, 'kalt', 300); fass(b, 1330, -930, 0, 'm_gelb'); fass(b, 1362, -938, 0, 'm_rohr'); kiste(b, 950, -940, 0, 8, 50); kiste(b, 1006, -938, 0, -6, 44, 'p_kiste_rot'); werkbank(b, 1010, -1462, 0, 180, 130)
gleiter(b, 1230, -1200, 0, 40, 'm_gelb', 20)
b.gruppe = 'dock_nord'
frachter(b, 1370, 1300, 0, 0, 1.0, 'm_gelb')
b.box(1140, 1208, 34, 1520, 1392, 150, 'x_clip'); b.box(1080, 1130, 48, 1440, 1210, 144, 'x_clip'); b.box(1080, 1390, 48, 1440, 1470, 144, 'x_clip'); b.box(1520, 1240, 44, 1606, 1360, 118, 'x_clip')
kran(b, 980, 960, 0, 35, 340, 330); 
for i, (x, y, z, s, a) in enumerate(((960, 1100, 0, 56, 0), (1020, 1104, 0, 52, 1), (964, 1104, 56, 48, 1), (950, 1640, 0, 56, 1), (1012, 1646, 0, 52, 0), (1070, 1640, 0, 50, 0), (980, 1642, 56, 46, 0), (1640, 960, 0, 54, 0), (1590, 940, 0, 46, 1), (1660, 1620, 0, 50, 1))): kiste(b, x, y, z, x % 17, s, ('p_kiste', 'p_kiste_rot')[a])
for x, y in ((1120, 1640), (1230, 1650), (1120, 950), (1240, 942)): kiste_lang(b, x, y, 0, x % 11, 104, 40, 36)
strassenlampe(b, 930, 1500, 0, 90, 210, 'warm', 340); strassenlampe(b, 1700, 1640, 0, 40, 210, 'kalt', 320); strassenlampe(b, 1700, 960, 0, 140, 210, 'kalt', 320); konsole(b, 1180, 1660, 0, 0, 90, ('s_kurse', 's_rinne'), licht='l_cyan', farbe=N['cyan']) if False else konsole(b, 930, 1290, 0, 90, 90, ('s_kurse', 's_rinne'), licht='l_cyan', farbe=N['cyan'])
neon(b, 1000, 1700, 150, 0, 's_klein2', 130, 65, 'gelb', 220, True, 0, 40); [b.rohr('m_schwarz', [(1000 + s * 56, 1702, 0), (1000 + s * 56, 1702, 120)], 3, 6) for s in (-1, 1)]
for x, y, s in ((1200, -1200, 520), (1300, 1100, 480), (1300, 1500, 480), (1000, 1300, 420)): b.licht((x, y, 420), s * 2.2, (.75, .95, 1))
