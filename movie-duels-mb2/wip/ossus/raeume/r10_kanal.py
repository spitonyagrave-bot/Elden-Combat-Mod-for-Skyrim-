# 10 DER WASSERKANAL: the way in for those who look. Court (-900, -1700) -> north to the reading room (-1132, -320). 96 wide, 104 high, dark.
b.gruppe = 'kanal'
if not START: START = (-1000, -1700, 40)
oeffnung('r10', 'r01', -900, -1748, 0, -876, -1652, 104)
huelle(-1180, -1748, -924, -1652, 0, 104, 'f_asche', 'fels', 'fels', loch={'e': [(-1748, 0, -1652, 104)], 'n': [(-1180, 0, -1084, 104)]})
b.wand('x', -924, -900, -1772, -1628, -24, 128, 'x_caulk', [(-1748, 0, -1652, 104)], u='fels', o='f_asche', n='fels', s='fels', e='w_ruine') if False else None
huelle(-1180, -1628, -1084, -368, 0, 104, 'f_asche', 'fels', 'fels_wurzel', loch={'s': [(-1180, 0, -1084, 104)], 'n': [(-1180, 0, -1084, 104)], 'w': [(-1040, 0, -960, 90)]})
# a hiding place on the way: somebody lived here, long after the fire; a child, by the height of the marks
huelle(-1330, -1070, -1204, -930, 0, 96, 'f_asche', 'fels', 'fels', loch={'e': [(-1040, 0, -960, 90)]})
b.kasten('m_stoff', -1322, -1062, 0, -1262, -960, 7, 3); kristall(b, -1318, -936, 34, 12, 3); b.kasten('m_sand', -1328, -948, 26, -1300, -930, 34, 2); b.licht((-1300, -950, 50), 60, (.5, .8, 1)); becher(b, -1250, -1060, 0, 'm_bronze'); [b.rohr('m_leder', [(-1244 + 9 * k, -1066, 0), (-1242 + 9 * k, -1068, 13 + 3 * (k % 2))], 1.6, 5) for k in range(3)]
for i in range(9): b.kasten('m_russ', -1329.5, -1040 + 9 * i, 30 + 2 * i, -1329, -1038 + 9 * i, 40 + 2 * i, 0)
for k in range(12): y = -1580 + 100 * k; s = 1 if k % 2 else -1; abs(y + 1000) > 60 and ranke(b, -1132 + s * 44, y, 102, 6 + (k * 17) % 40, 6, 24, k + 300)
wurzel(b, [(-1176, -1500, 100), (-1150, -1440, 60), (-1172, -1360, 20), (-1130, -1290, 2), (-1090, -1240, -8)], 16, 8, 8); wurzel(b, [(-1090, -700, 100), (-1120, -640, 80), (-1176, -590, 60), (-1180, -520, 30)], 13, 8, 8)
for y, s, f in ((-1500, 40, WARM), (-1180, 30, (.6, .8, 1)), (-760, 34, (1, .64, .3)), (-480, 46, FARBEN['blau'])): b.licht((-1132, y, 70), s * 2.2, f)
b.licht((-980, -1700, 70), 60, SONNE)
