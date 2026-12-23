# 02 DER PORTALGANG: x -104..104, y -1376..-664, z 0..200. Low and narrow, so that the dome behind it is a shock.
# The masters along the wall have no faces any more. One of them is no stone: ash that kept its shape.
b.gruppe = 'portal'
huelle(-104, -1376, 104, -688, 0, 200, 'f_fliesen', 'c_kassette', 'w_lese', loch={'s': [(-104, 0, 104, 200)], 'n': [(-72, 0, 72, 160)]})
if 'r01' not in da and not START: START = (0, -1300, 40)
for i, y in enumerate((-1290, -1130, -970, -810)):
    for s in (-1, 1):
        b.kasten('w_lese', s * 104 - 15, y + 58, 0, s * 104 + 15, y + 90, 200, 4, gr=(200, 384)); b.box(min(s * 89, s * 104), y + 58, 0, max(s * 89, s * 104), y + 90, 200, 'x_clip')
    b.kasten('m_sand', -104, y + 60, 178, 104, y + 88, 200, 5); s = 1 if i % 2 else -1
    with b.an(s * 78, y, 0): b.kasten('m_sand', -22, -30, 0, 22, 30, 18, 3); clip(b, -20, -26, 0, 20, 26, 120)
    with b.an(s * 78, y, -8, s * 90 + (180 if s < 0 else 180)): 
        b.dreh('m_sand', [(17, 24), (14, 60), (11, 84), (15, 104), (17, 116), (12, 126), (5, 131)], 12, (96, 96)); b.dreh('m_russ', [(5, 130), (9, 137), (9, 148), (5, 156), (0, 157)], 10, (48, 48)) if i != 2 else None
        for q in (-1, 1): b.rohr('m_sand', [(q * 15, 0, 116), (q * 17, -9, 98), (q * 4, -17, 90)], [5, 4.4, 3], 7, (64, 64))
        with b.an(0, -18, 80): hilt(b, 0, 0, 0, 0, i, True)
truemmer(b, -60, -970, 0, 4, 24, 11, 9, 'm_russ')
# somebody died here holding the door: a shape of ash on his knees, arms open
with b.an(-58, -742, 0, 160): b.dreh('m_russ', [(15, 0), (19, 6), (13, 20), (10, 34), (13, 46), (9, 54), (4, 57), (8, 63), (7, 72), (0, 76)], 11, (64, 64), False); [b.rohr('m_russ', [(s * 11, 0, 48), (s * 24, -8, 42), (s * 34, -18, 48)], [4.4, 3.6, 2], 6, (48, 48)) for s in (-1, 1)]; clip(b, -14, -14, 0, 14, 14, 60)
for x, y, z0, z1 in ((-96, -1220, 198, 60), (98, -1040, 198, 90), (-60, -880, 198, 130), (70, -720, 190, 40), (96, -1330, 198, 110)): ranke(b, x, y, z0, z1, 5, 26)
asche(b, 40, -1200, 0, 70, 120, 7); asche(b, -50, -860, 0, 60, 110, 8)
for y in (-1210, -890): feuerschale(b, 78 if y < -1000 else -78, y + 86, 0, 120, 12)
quell((0, -1500, 170), (0, -1100, 0), 260, SONNE, 90); b.licht((0, -1050, 150), 70, WARM); b.licht((0, -730, 140), 90, TAG)
