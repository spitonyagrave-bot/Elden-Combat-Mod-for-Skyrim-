# 13 ZELLE NULL  x -160..160, y -1320..-1000, z -832..: the one cell without a number on any list
b.gruppe = 'null'
Z = -832; x0, y0, x1, y1, h = -160, -1320, 160, -1000, 256
huelle(x0, y0, x1, y1, Z, Z + h, 'f_ring', 'c_dunkel', 'w_auge', loch={'n': [(-96, Z, 96, Z + 176)]})
tuer(0, -988, Z, 0, 192, 156, 'x_null', 't_tor', 20, 'huge_door', 90, 40)
with b.an(0, -1190, Z):
    for k, (r, z) in enumerate(((118, 0), (100, 8), (82, 16))): b.prisma([(r * math.cos(math.radians(30 * i)), r * math.sin(math.radians(30 * i))) for i in range(12)], z, z + 8, 'm_schwarz', o='f_auge')
    b.dreh('m_kante_bern', [(82.6, 18), (82.6, 23)], 24, (128, 6)); b.dreh('l_energie', [(70, 24.4), (66, 24.4)], 24)
    # cage of light: three rings, eight bars, chains of cable up to the ceiling
    for z in (40, 100, 160): b.dreh('m_bronze', [(66, z), (70, z), (70, z + 6), (66, z + 6), (66, z)], 24, (64, 32))
    for i in range(8):
        a = math.radians(45 * i + 22.5); c, s = math.cos(a), math.sin(a)
        if i not in (1, 2): b.rohr('m_bronze', [(68 * c, 68 * s, 24), (68 * c, 68 * s, 166)], 2.4, 8)
        b.seil('m_kabel', (68 * c, 68 * s, 164), (140 * c, 140 * s, h - 2), 18, 3)
    with b.ent(classname='func_usable', targetname='x_nullfeld'): b.prisma([(60 * math.cos(math.radians(30 * i)), 60 * math.sin(math.radians(30 * i))) for i in range(12)], 26, 164, 'x_feld_gold')
    b.licht((0, 0, 130), 140, (1, .72, .42)); b.licht((0, 0, 210), 260, (1, .75, .45), ziel=(0, 0, 0), radius=80); strahl(b, (0, 0, h - 4), 30, (0, 0, 26), 62, 'x_strahl_warm', 3)
for s in (-1, 1):
    for k in range(5): kristall(b, s * (118 + k * 9), -1290 + (k * 13) % 30, Z, 26 + (k * 17) % 34, 6, k * 60, s * 12); 
    b.licht((s * 124, -1270, Z + 40), 80, (.4, .9, .95)); konsole(b, s * 130, -1060, Z, -90 * s, 80, ('s_puls',), hoch=False, stark=45, licht='l_kalt', farbe=(.5, .9, 1))
[b.kasten('m_schwarz', -40 + i * 7, -1319.5, Z + 60 + (i * 5) % 9, -39 + i * 7, -1318, Z + 96, 0) for i in range(12)]
