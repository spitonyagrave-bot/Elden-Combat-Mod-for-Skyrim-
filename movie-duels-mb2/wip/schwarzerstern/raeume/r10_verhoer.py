# 10 VERHOER  x -2070..-1608, y -224..224: nearly dark, one light, one chair, the black ball
b.gruppe = 'verhoer'
x0, y0, x1, y1, h = -2070, -224, -1608, 224, 256
if 'r09' not in da and not START: START = (-1650, 0, 40)
huelle(x0, y0, x1, y1, 0, h, 'f_auge', 'c_dunkel', 'w_auge', loch={'e': [(-64, 0, 64, 128)]})
tuer(-1584, 0, 0, 90, 128, 128, 'x_verhoer')
cx = -1850
with b.an(cx, 0, 0):
    b.dreh('m_schwarz', [(0, 0), (96, 0), (96, 6), (84, 12), (0, 12)], 24, (128, 64)); b.dreh('m_kante_rot', [(96.4, 1), (96.4, 5)], 24, (128, 6)); b.box(-66, -66, 0, 66, 66, 12, 'x_clip')
    with b.an(8, 0, 12, 90, 0, 0):   # slab with straps, tilted
        with b.an(0, 0, 0, 0, 0, -24):
            b.kasten('m_dunkel', -20, 0, 0, 20, 8, 84, 4); b.kasten('m_leder', -14, -3, 10, 14, 0, 80, 1.5)
            for z in (24, 46, 66): b.kasten('m_schwarz', -19, -6, z, 19, -2, z + 4, .8)
            for s in (-1, 1): b.kasten('m_dunkel', min(s * 20, s * 36), -4, 48, max(s * 20, s * 36), 2, 54, 1); b.kasten('m_stahl', s * 34 - 3, -8, 46, s * 34 + 3, -2, 56, 1)
        b.kasten('m_schwarz', -14, 6, 0, 14, 40, 22, 3)
    clip(b, -46, -26, 12, 16, 26, 88)
    b.dreh('m_dunkel', [(0, 170), (30, 170), (44, 186), (20, 200), (14, h), (0, h)], 16); b.dreh('l_weiss', [(0, 169.4), (28, 169.4)], 16); strahl(b, (0, 0, 168), 28, (0, 0, 12), 86, 'x_strahl', 3); b.licht((0, 0, 166), 420, WEISS, ziel=(0, 0, 0), radius=92); b.licht((0, 0, 60), 50, WEISS)
    for i in range(5): a = math.radians(72 * i + 20); b.rohr('m_kabel', [(20 * math.cos(a), 20 * math.sin(a), 196), (90 * math.cos(a), 90 * math.sin(a), 180), (150 * math.cos(a), 150 * math.sin(a), h)], 3, 6)
droide(b, cx + 70, 74, 84); b.licht((cx + 60, 60, 70), 34, ROT)
# red slits in the walls, a gallery window behind which somebody watches
for s in (-1, 1):
    for x in (-2010, -1930, -1770, -1690): b.kasten('w_rippe', x - 14, min(s * 224, s * 206), 0, x + 14, max(s * 224, s * 206), h, 5, gr=(64, 256)); clip(b, x - 14, min(s * 224, s * 206), 0, x + 14, max(s * 224, s * 206), h)
    for x in (-1970, -1730): b.quad('l_rot', *[(x + a, s * 223, z) for a, z in ((-26, 150), (26, 150), (26, 153), (-26, 153))]); b.licht((x, s * 190, 140), 70, ROT)
b.kasten('m_kante_rot', x0, -224, 0, x1, -220, 4, 0, gr=(128, 8)); b.kasten('m_kante_rot', x0, 220, 0, x1, 224, 4, 0, gr=(128, 8))
b.kasten('m_schwarz', x0, -100, 90, x0 + 6, 100, 190, 3); b.quad('x_glas', (x0 + 7, 92, 98), (x0 + 7, -92, 98), (x0 + 7, -92, 182), (x0 + 7, 92, 182)); b.kasten('l_kalt', x0 + 6, -92, 192, x0 + 10, 92, 194, 0); b.licht((x0 + 40, 0, 170), 60, (.5, .7, 1))
konsole(b, -1990, -160, 0, 180 + 45, 90, ('s_puls', 's_alarm'), stark=60, licht='l_rot', farbe=(1, .35, .25))
tisch(b, -1720, 150, 0, 20, 70, 36, 34, 'm_stahl', 'm_schwarz'); [b.rohr('m_stahl', [(-1742 + i * 9, 146 + i * 3, 35), (-1738 + i * 9, 160 + i * 3, 35)], [.9, .3], 6) for i in range(5)]; hilt(b, -1705, 150, 35.5, 60, 0); b.licht((-1720, 140, 80), 45, WARM)
stuhl(b, -1700, -120, 0, 60); b.licht((cx, 0, 190), 200, ROT, S_ALARM); b.licht((-1660, 0, 170), 60, KALT, S_NORM)
