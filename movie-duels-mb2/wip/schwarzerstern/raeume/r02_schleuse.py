# 2 SCHLEUSE  x -192..192, y -2024..-1640 =====================
b.gruppe = 'schleuse'
sy0, sy1, sh_ = -2024, -1640, 232
b.platte(-192, sy0, 192, sy1, -24, 0, 'x_caulk', o='f_gang', detail=False); b.platte(-192, sy0, 192, sy1, sh_, sh_ + 24, 'x_caulk', u='c_dunkel', detail=False)
b.wand('x', -216, -192, sy0, sy1, 0, sh_, 'x_caulk', e='w_gang_a'); b.wand('x', 192, 216, sy0, sy1, 0, sh_, 'x_caulk', [(-1920, 44, -1744, 132)], w='w_gang_b', o='m_dunkel', u='m_dunkel', n='m_dunkel', s='m_dunkel')
b.wand('y', sy0 - 0, sy0 + 8, -192, 192, 0, sh_, 'w_gang_b', [(-96, 0, 96, 176)], detail=True); b.wand('y', sy1, sy1 + 24, -192, 192, 0, sh_, 'x_caulk', [(-64, 0, 64, 128)], s='w_gang_b')
tuer(0, -2036, 0, 0, 192, 156, 'x_tor', 't_tor', 20, 'large_door', 160, 40)
# scanner: ring of light one has to walk through
for y in (-1870, -1800):
    for s in (-1, 1): b.kasten('w_rippe', s * 112 - 18, y - 12, 0, s * 112 + 18, y + 12, 190, 5, gr=(64, 256)); clip(b, s * 112 - 18, y - 12, 0, s * 112 + 18, y + 12, 190)
    b.kasten('w_band', -130, y - 14, 168, 130, y + 14, 206, 5, gr=(256, 38))
for s in (-1, 1): b.kasten('l_rot', s * 93 - 1, -1838, 20, s * 93 + 1, -1832, 164, 0); b.kasten('m_schwarz', s * 100 - 5, -1846, 8, s * 100 + 5, -1824, 170, 1)
with b.ent(classname='func_wall', targetname='x_scan'): b.box(-92, -1836, 0, 92, -1834, 168, 'x_nichts', s='x_feld_rot', n='x_feld_rot')
b.licht((0, -1835, 120), 170, ROT); b.licht((-120, -1950, 200), 120, KALT, S_NORM); b.licht((120, -1700, 200), 150, KALT, S_NORM); b.licht((0, -1700, 200), 120, ROT, S_ALARM)
lampe(b, (-60, -1950, sh_ - 1), (60, -1950, sh_ - 1), schein='h_weiss'); lampe(b, (-60, -1710, sh_ - 1), (60, -1710, sh_ - 1), schein='h_weiss')
rohrbuendel(b, (-165, sy0, 205), (-165, sy1, 205), [(0, 0, 13, 'm_rohr'), (-24, 4, 5, 'm_rot')], 120); rohrbuendel(b, (165, sy0, 205), (165, sy1, 205), [(0, 0, 13, 'm_rohr')], 120)
for s in (-1, 1): b.kasten('m_kante_bern', s * 190 - 3, sy0, 0, s * 190 + 3, sy1, 6, 0, gr=(128, 6)); [b.licht((s * 176, y, 16), 24, BERN) for y in (-1960, -1700)]
# guard booth
b.platte(216, -1960, 420, -1700, -24, 0, 'x_caulk', o='f_schacht', detail=False); b.platte(216, -1960, 420, -1700, 176, 200, 'x_caulk', u='c_dunkel', detail=False); b.wand('x', 420, 444, -1960, -1700, 0, 176, 'x_caulk', w='w_schacht_a')
b.wand('y', -1984, -1960, 216, 420, 0, 176, 'x_caulk', n='w_gang_b'); b.wand('y', -1700, -1676, 216, 420, 0, 176, 'x_caulk', s='w_gang_b')
b.box(203, -1920, 44, 205, -1744, 132, 'x_glas'); b.box(203, -1920, 44, 205, -1744, 132, 'x_clip')
konsole(b, 236, -1832, 0, 90, 150, ('s_grund', 's_liste', 's_puls'), False, stark=0); stuhl(b, 290, -1832, 0, 90); monitor(b, 412, -1832, 150, 270, 's_grund', 96, 60, 8, 0)
b.licht((330, -1832, 120), 110, (.5, .75, 1)); spind(b, 340, -1700, 0, 0, 2); becher(b, 250, -1880, 34); b.kasten('m_schwarz', 312, -1955, 0, 372, -1930, 40, 2)

