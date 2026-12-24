# 07 DER HEIMWEG: from the choir (x 720, y 400) along x 784..960 down to the lock. Service way, warm lamps: after so much felt one hears steps again.
b.gruppe = 'heim'
huelle(784, -1500, 960, 528, 0, 192, 'f_gang', 'c_gang', 'w_schacht_a', loch={'w': [(336, 0, 464, 128), (-1480, 0, -1352, 128)]})
b.box(624, 312, -24, 760, 488, 0, 'x_caulk', False, o='f_gang'); b.box(624, 312, 128, 760, 488, 152, 'x_caulk', False, u='c_dunkel'); b.box(624, 312, 0, 760, 336, 128, 'x_caulk', False, n='w_band'); b.box(624, 464, 0, 760, 488, 128, 'x_caulk', False, s='w_band')
huelle(224, -1500, 736, -1332, 0, 160, 'f_gang', 'c_dunkel', 'w_schacht_b', loch={'w': [(-1480, 0, -1352, 128)], 'e': [(-1480, 0, -1352, 128)]})
for i, y in enumerate(range(-1400, 500, 190)):
    deckenlampe(872, y, 188, 70, True, 90, (1, .82, .6), alarm=False); b.licht((872, y, 120), 105, WARM, S_AUS)
    for s in (-1, 1): b.kasten('w_rippe', 872 + s * 80 - 12, y + 90, 0, 872 + s * 80 + 12, y + 114, 192, 4, gr=(64, 256)) if y < 200 or s > 0 else None
    b.kasten('m_kante_bern', 783, y - 60, 40, 786, y + 60, 45, 0, gr=(128, 8)) if y > -1300 and not 250 < y < 500 else None
for x in range(320, 720, 130): deckenlampe(x, -1416, 156, 60, False, 74, (1, .82, .6), alarm=False); b.licht((x, -1416, 100), 90, WARM, S_AUS)
rohrbuendel(b, (930, -1500, 168), (930, 528, 168), [(0, 0, 12, 'm_rohr'), (24, 8, 6, 'm_kupfer'), (-18, -14, 4, 'm_kabel')], 150)
kiste(b, 926, -40, 0, 10, 48); kiste(b, 920, -92, 0, -8, 40); kiste(b, 926, -40, 48, 30, 32); kiste_lang(b, 812, -620, 0, 90, 110, 38, 36, 'p_kiste'); fass(b, 934, -900); fass(b, 906, -912); kiste(b, 930, 480, 0, 0, 50); kiste(b, 812, -1130, 0, 12, 44)
for a, e, d in (((800, 200, 188), (940, 60, 188), 30), ((800, -300, 188), (940, -420, 188), 34), ((940, -760, 188), (800, -860, 188), 26)): b.seil('m_kabel', a, e, d, 1.8)
