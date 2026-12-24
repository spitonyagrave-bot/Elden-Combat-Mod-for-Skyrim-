# LANDEDECK  y -3760..-3000: hier kommst du an, das Ziel leuchtet schon ueber der Stadt
b.gruppe = 'deck'
b.prisma([(-420, -3560), (-300, -3760), (300, -3760), (420, -3560), (420, -3000), (-420, -3000)], -40, 0, 'm_dunkel', o='f_dach', detail=False)
b.dreh('m_dunkel', [(0, 0)], 3) if False else None
with b.an(0, -3380, 0): b.dreh('m_dunkel', [(120, -2600), (120, -300), (300, -60), (380, -40)], 16, (256, 256))
for p, q in (((-420, -3560), (-300, -3760)), ((300, -3760), (420, -3560)), ((-420, -3000), (-420, -3560)), ((420, -3560), (420, -3000)), ((-300, -3760), (300, -3760))):
    gelaender(b, (*p, 0), (*q, 0), 40); d = norm(np.subtract(q, p)); roehre(b, [(p[0] + d[1] * 6, p[1] - d[0] * 6, -20), (q[0] + d[1] * 6, q[1] - d[0] * 6, -20)], 'cyan', 2)
for i in range(16): a = i * math.pi / 8; x, y = 250 * math.cos(a), -3390 + 250 * math.sin(a); b.kasten('l_' + ('bern' if i % 2 else 'cyan'), x - 7, y - 7, 0, x + 7, y + 7, 2, .8)
for a in range(0, 360, 90): b.licht((215 * math.cos(math.radians(a + 45)), -3390 + 215 * math.sin(math.radians(a + 45)), 60), 160, N['kalt'])
gleiter(b, 40, -3420, 0, 62, 'm_rot', 20); gleiter(b, -260, -3140, 0, 100, 'm_dunkel', 14)
for x, y, s in ((330, -3080, 48), (330, -3132, 48), (326, -3096, 40), (-360, -3300, 48)): kiste(b, x, y, 48 if s == 40 else 0, x % 13, s)
fass(b, 372, -3190); fass(b, 344, -3214); fass(b, 380, -3230, 0, 'm_gelb')
strassenlampe(b, -330, -3010, 0, 0, 190); strassenlampe(b, 330, -3010, 0, 0, 190); konsole(b, -392, -3440, 0, 90, 84, ('s_kurse', 's_teal'), licht='l_cyan', farbe=N['cyan'])
neon(b, 0, -3006, 262, 0, 's_blau_gross', 420, 105, 'blau', 320, True, 0, weit=80)
for s in (-1, 1): b.kasten('m_dunkel', s * 226 - 12, -3018, 0, s * 226 + 12, -2990, 330, 3); clip(b, s * 226 - 12, -3018, 0, s * 226 + 12, -2990, 330)
b.punkt('info_player_start', (0, -3600, 24), angle=90)
