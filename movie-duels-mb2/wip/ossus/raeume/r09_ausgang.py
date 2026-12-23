# 09 DER RISS: west of the chamber, x -1160..-784. A root broke the rock long ago; daylight falls through it. The way home, short and quiet.
b.gruppe = 'riss'
if not START: START = (-900, 0, U + 40)
huelle(-1160, -90, -808, 90, U, U + 190, 'f_asche', 'fels', 'fels_wurzel', loch={'e': [(-64, U, 64, U + 150)]}, dl=[(-1130, -50, -1030, 50)])
huelle(-1130, -50, -1030, 50, U + 190 + 24, U + 560, 'x_caulk', 'l_weiss', 'fels', dl=None, bl=[(-1154, -74, -1006, 74)])
with b.ent(classname='func_door', targetname='x_riss', angle=-2, lip=4, speed=30, wait=-1, soundset='huge_door'): b.box(-806, -64, U, -786, 64, U + 150, 'fels_wurzel')
for k in range(9): w = k * .7; wurzel(b, [(-1080 + 40 * math.cos(w), 40 * math.sin(w), U + 550), (-1080 + 34 * math.cos(w + 1), 34 * math.sin(w + 1), U + 330), (-1080 + 44 * math.cos(w + 2), 44 * math.sin(w + 2), U + 150), (-1080 + (60 + 6 * k) * math.cos(w + 2.6), (50 + 3 * k) * math.sin(w + 2.6), U - 6)], 10, 6, 7)
strahl(b, (-1080, 0, U + 540), 40, (-1080, 0, U + 2), 84, 'x_strahl_warm', 4); b.licht((-1080, 0, U + 420), 500, SONNE); b.licht((-1080, 0, U + 120), 190, SONNE); b.licht((-900, 0, U + 110), 60, SONNE); asche(b, -1070, 0, U, 80, 74, 12); truemmer(b, -960, 60, U, 4, 24, 13, 51)
