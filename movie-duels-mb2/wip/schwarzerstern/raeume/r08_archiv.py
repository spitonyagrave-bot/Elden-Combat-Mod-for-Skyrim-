# 8 ARCHIV  x 1608..2160, y -288..288: what the Inquisitors took away: sabers, holocrons, books, masks
b.gruppe = 'archiv'
x0, y0, x1, y1, h = 1608, -288, 2160, 288, 288
if 'r07' not in da and not START: START = (1650, 0, 40)
huelle(x0, y0, x1, y1, 0, h, 'f_archiv', 'c_dunkel', 'w_archiv', loch={'w': [(-64, 0, 64, 128)]})
tuer(1584, 0, 0, 90, 128, 128, 'x_archiv')
for x in (1700, 1884, 2068):   # arches
    for s in (-1, 1): b.kasten('w_rippe', x - 16, min(s * 288, s * 250), 0, x + 16, max(s * 288, s * 250), h, 6, gr=(64, 256)); clip(b, x - 16, min(s * 288, s * 250), 0, x + 16, max(s * 288, s * 250), h)
    b.kasten('w_rippe', x - 14, y0, h - 36, x + 14, y1, h, 6, gr=(200, 64))
for i, x in enumerate((1792, 1976)):   # shelves north and south, tall cases stand free
    for s in (-1, 1): regal(b, x, s * 286, 0, 0 if s > 0 else 180, 140, 190, 28, R); b.licht((x, s * 200, 150), 85, WARM)
for x in (1660, 2116): regal(b, x, 286, 0, 0, 72, 190, 26, R); regal(b, x, -286, 0, 180, 72, 190, 26, R)
# wall of lightsabers at the east end
b.kasten('m_schwarz', x1 - 10, -150, 40, x1, 150, 220, 3); b.kasten('m_kante_bern', x1 - 12, -152, 36, x1, 152, 41, 0, gr=(128, 8))
n = 0
for r in range(4):
    for c in range(9):
        y, z = -128 + c * 32, 60 + r * 40; n += 1
        if n in (7, 14, 23, 32): b.kasten('m_kante', x1 - 14, y - 6, z + 2, x1 - 10, y + 6, z + 4, .2); continue
        hilt(b, x1 - 15, y, z, 0, n * 3 + r, True); b.kasten('m_kante', x1 - 14, y - 6, z + 2, x1 - 10, y + 6, z + 4, .2); b.quad('l_bern', *[(x1 - 10.4, y + a, z - 5 + c2) for a, c2 in ((5, 0), (-5, 0), (-5, 2), (5, 2))])
b.licht((x1 - 70, -80, 190), 95, BERN); b.licht((x1 - 70, 80, 190), 95, BERN); b.licht((x1 - 90, 0, 60), 80, WARM)
# round table of holocrons in the middle, light from above
with b.an(1884, 0, 0): b.dreh('m_schwarz', [(0, 0), (70, 0), (70, 6), (60, 10), (56, 30), (74, 34), (74, 38), (0, 38)], 28, (128, 64)); b.dreh('m_kante_bern', [(74.4, 34.4), (74.4, 37.6)], 28, (128, 6)); b.box(-56, -56, 0, 56, 56, 38, 'x_clip')
for i in range(6): a = math.radians(60 * i + 12); holocron(b, 1884 + 50 * math.cos(a), 50 * math.sin(a), 38, 4.4, i in (2, 5), 60 * i)
with b.ent(classname='func_static', targetname='x_holocron'): b.box(1883, -1, 60, 1885, 1, 61, 'x_nichts')
b.gruppe = 'holocron'; holocron(b, 1884, 0, 58, 7, False, 45); b.gruppe = 'archiv'
sockel(b, 1884, 0, 37, 18, 12); strahl(b, (1884, 0, h - 6), 26, (1884, 0, 38), 84, 'x_strahl_warm', 3); lampe(b, (1870, 0, h - 1), (1898, 0, h - 1), 'l_bern', 14, 5); b.licht((1884, 0, 230), 210, BERN, ziel=(1884, 0, 0), radius=110); b.licht((1884, 0, 90), 60, (.5, .8, 1))
# trophies on plinths
for i, (x, y) in enumerate(((1740, -120), (1740, 120), (2030, -130), (2030, 130))): sockel(b, x, y, 0, 46, 15); maske(b, x, y, 46, 90 if x < 1884 else 270, i); b.licht((x, y, 130), 50, WARM)
# desk of the archivist, papers on the floor
tisch(b, 1672, -180, 0, 90, 100, 46, 32); stuhl(b, 1636, -186, 0, 100); b.kasten('s_liste', 1662, -200, 32, 1684, -174, 33, .2, uv=(0, 0, 1, 1)); becher(b, 1680, -150, 32); lampe(b, (1672, -222, 60), (1672, -206, 60), 'l_bern', 5, 3); b.licht((1672, -200, 54), 55, BERN)
for i in range(9): 
    with b.an(1700 + R.uniform(-60, 90), -120 + R.uniform(-60, 90), .4 + i * .05, R.uniform(0, 360)): b.quad('m_stoff', (-7, -9, 0), (7, -9, 0), (7, 9, 0), (-7, 9, 0), (0, 0, .2, .2))
kiste(b, 1650, 210, 0, 12, 50); kiste(b, 1654, 206, 50, -14, 34, 'p_kiste_rot'); kiste_lang(b, 2110, -210, 0, 86)
for x in (1660, 2110): b.licht((x, 150, 180), 70, KALT, S_NORM); b.licht((x, -150, 180), 70, KALT, S_NORM)
b.licht((1884, 0, 200), 170, ROT, S_ALARM)
