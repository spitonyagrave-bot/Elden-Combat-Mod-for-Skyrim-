# 12 WARTUNGSSCHACHT: from the hangar (x 600, y -2280..-2200) into the meeting room; crouching height, one secret niche
b.gruppe = 'schacht'
k = dict(boden='f_loch', decke='m_dunkel')
def rohrstueck(x0, y0, x1, y1, loch):
    """duct: sheet metal box, floor lattice over a glowing gap"""
    huelle(x0, y0, x1, y1, -12, 60, 'm_dunkel', 'w_schacht_b', 'w_schacht_b', loch=loch, d=12); b.box(x0, y0, -3, x1, y1, 0, 'f_loch')
rohrstueck(612, -2280, 700, -2200, {'w': [(-2280, -12, -2200, 60)], 'n': [(620, -12, 700, 60)]})
rohrstueck(620, -2188, 700, -1720, {'s': [(620, -12, 700, 60)], 'n': [(620, -12, 700, 60)], 'e': [(-1990, -12, -1920, 60)]})
rohrstueck(540, -1708, 700, -1636, {'s': [(620, -12, 700, 60)], 'n': [(556, -12, 628, 60)]})
b.box(576, -2292, -24, 612, -2188, -12, 'x_caulk', detail=False); b.box(588, -2292, 60, 612, -2188, 72, 'x_caulk', detail=False); b.wand('y', -2292, -2280, 588, 612, -12, 60, 'x_caulk', n='w_schacht_b'); b.wand('y', -2200, -2188, 588, 612, -12, 60, 'x_caulk', s='w_schacht_b')
b.box(576, -2280, -12, 612, -2200, 0, 'm_dunkel', detail=False); b.box(556, -1636, -24, 628, -1600, 0, 'm_dunkel', detail=False)
for y in range(-2150, -1730, 70): b.kasten('m_kante', 620, y - 3, 0, 624, y + 3, 60, .5); b.kasten('m_kante', 696, y - 3, 0, 700, y + 3, 60, .5); b.kasten('m_kante', 620, y - 3, 56, 700, y + 3, 60, .5)
for q, f, e in (((660, -2240, 40), BERN, 55), ((660, -2080, -8), BERN, 50), ((660, -1830, -8), BERN, 50), ((610, -1670, 40), KALT, 60), ((660, -2160, 44), KALT, 30), ((660, -1760, 44), KALT, 30)): b.licht(q, e, f)
b.rohr('m_rot', [(690, -2190, 50), (690, -1720, 50)], 4, 8); b.rohr('m_kabel', [(630, -2190, 53), (632, -2000, 50), (629, -1720, 54)], 2, 6)
# the niche: somebody lived here for a while
huelle(712, -1990, 800, -1920, -12, 60, 'm_dunkel', 'm_dunkel', 'fels', loch={'w': [(-1990, -12, -1920, 60)]}, d=12); b.box(700, -1990, -12, 800, -1920, 0, 'f_schacht')
b.kasten('m_stoff', 740, -1950, 0, 796, -1924, 5, 2); b.kasten('m_leder', 780, -1980, 0, 794, -1964, 9, 2); becher(b, 742, -1976, 0); becher(b, 752, -1984, 0, um=True); [b.kasten('m_schwarz', 799, -1984 + i * 5, 22 + (i % 3), 800, -1983.2 + i * 5, 36, 0) for i in range(11)]
b.licht((770, -1970, 24), 55, (.45, .9, 1)); kristall(b, 786, -1956, 5, 7, 1.8, 30, 74)
