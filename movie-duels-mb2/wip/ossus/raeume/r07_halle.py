# 07 DIE HALLE DER KLINGEN: x 884..1284, y -200..1480, z -960..-660. Every blade in it belonged to somebody who died.
# Alone here: the blades are the light. Whoever leaves them burning is seen, whoever puts them out does not see either.
b.gruppe = 'halle'; HX0, HX1, HY0, HY1, HZ = 884, 1284, -200, 1480, U + 300
if not START: START = (1080, 1400, U + 40)
oeffnung('r07', 'r08', 784, -72, U, 808, 72, U + 176)
huelle(HX0, HY0, HX1, HY1, U, HZ, 'f_platten', 'c_kassette', 'w_grab', loch={'w': [(1336, U, 1480, U + 176), (-72, U, 72, U + 176)]})
huelle(808, -72, 860, 72, U, U + 176, 'f_platten', 'c_kassette', 'w_grab', loch={'e': [(-72, U, 72, U + 176)], 'w': [(-72, U, 72, U + 176)]})
LICHT4 = ['blau', 'gruen', 'gelb', 'lila']; MITTE = [1180, 800, 420, 60]
for k, (f, y) in enumerate(zip(LICHT4, MITTE)):
    orte = []
    for s in (-1, 1):
        yy = y if not (k == 3 and s < 0) else -140; x = 1084 + s * 178
        b.kasten('m_sand', x - 26, yy - 26, U, x + 26, yy + 26, U + 34, 5); b.dreh('m_bronze', [(9, U + 34), (6, U + 40), (0, U + 40)], 12) if False else None
        with b.an(x, yy, U): b.dreh('m_bronze', [(10, 34), (6, 40), (3, 42), (0, 42)], 12); clip(b, -24, -24, 0, 24, 24, 90)
        orte.append((x, yy, U + 42, f, k + (s > 0) * 2)); b.licht((x - s * 14, yy, U + 84), 210, FARBEN[f], S_HALLE[k]); b.licht((x - s * 60, yy, U + 150), 130, FARBEN[f], S_HALLE[k])
    b.licht((1084, y, U + 210), 150, FARBEN[f], S_HALLE[k]); schaltklinge(b, 'x_halle%d' % k, orte, S_HALLE[k], 50); b.gruppe = 'halle'
    # between the parts: a gate of two pillars and a stone wing that hides what comes
    yt = y - 190
    if k < 3:
        for s in (-1, 1): b.box(min(1084 + s * 78, 1084 + s * 200), yt - 14, U, max(1084 + s * 78, 1084 + s * 200), yt + 14, HZ, 'x_caulk', True, n='w_grab', s='w_grab', w='w_lese', e='w_lese'); b.kasten('w_lese', 1084 + s * 78 - 17, yt - 26, U, 1084 + s * 78 + 17, yt + 26, HZ, 5, gr=(200, 384)); b.box(1084 + s * 78 - 17, yt - 26, U, 1084 + s * 78 + 17, yt + 26, HZ, 'x_clip')
        b.kasten('w_fries', 984, yt - 20, HZ - 74, 1184, yt + 20, HZ, 5, gr=(256, 74))
# sarcophagi: long, waist high, something to crouch behind; one is open and empty
for i, (x, y, w) in enumerate(((1030, 1290, 0), (1140, 1080, 0), (1010, 880, 0), (1160, 720, 0), (1020, 520, 0), (1150, 330, 0), (1030, 130, 0))):
    with b.an(x, y, U, 90 + w):
        b.kasten('m_sand', -58, -24, 0, 58, 24, 40, 4); b.box(-58, -24, 0, 58, 24, 50, 'x_clip')
        if i != 3: b.kasten('w_fries', -62, -28, 40, 62, 28, 50, 4, gr=(256, 56))
        else: b.kasten('m_schwarz', -50, -17, 38, 50, 17, 40.6, 0); 
    if i == 3:
        with b.an(x + 48, y + 10, U + 20, 90, 0, 58): b.kasten('w_fries', -62, -28, -5, 62, 28, 5, 4, gr=(256, 56))
for x, y, yaw in ((1084, 1456, 180), (1084, -176, 0)): statue(b, x, y, U, yaw, 1.25) if y < 0 else None
statue(b, 1244, -160, U, 90 + 180, 1.1, False); 
# roots come through from the west: that is where the tree is
for k in range(26): y = HY0 + 40 + k * 63; y < 1300 and abs(y) > 80 and ranke(b, HX0 + 5, y, HZ - 4, U + 60 + (k * 41) % 150, 5 + 5 * (1 - abs(y) / 1500), 44, k + 200)
for y, l in ((300, 170), (620, 110), (-150, 210)): wurzel(b, [(HX0 - 4, y, U + 190), (HX0 + 20, y + 10, U + 90), (HX0 + 50, y - 8, U + 20), (HX0 + 50 + l * .6, y + 14, U + 8), (HX0 + 50 + l, y - 6, U - 6)], 20, 6, 9)
truemmer(b, 1240, 940, U, 5, 34, 16, 31); truemmer(b, 930, 200, U, 5, 30, 15, 32); asche(b, 1084, 900, U, 120, 160, 6); asche(b, 1060, 380, U, 110, 150, 7)
# what the plunderers left: empty stands, a box half full of hilts, their lamp
kiste(b, 1230, 1400, U, 14, 44); kiste(b, 1190, 1430, U, -10, 36); [hilt(b, 1230 + 5 * k - 10, 1392 + 9 * (k % 3), U + 45.8, 30 + 41 * k, k) for k in range(5)]; laterne(b, 1160, 1390, U, 120); kiste_lang(b, 930, 660, U, 84); kiste(b, 1244, 270, U, 6, 40)
# never quite black: a breath of amber along the floor from the west
for y in (1000, 610, 240, 0): b.licht((900, y, U + 40), 26, (1, .6, .28))
b.licht((830, 0, U + 130), 90, (1, .66, .32))
