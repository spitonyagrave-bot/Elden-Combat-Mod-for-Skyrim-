# 01 DIE BOGAN-KAMMER: x -420..420, y -1400..-500, z 0..360. Cold blue, silent, clean. Here the Jedi keep what they deny having.
# Alone here: a mask that talks. The window in the north shows a moon that does not stand there tonight.
b.gruppe = 'archiv'
if not START: START = (0, -1330, 40)
oeffnung('r01', 'r02', -72, -500, 0, 72, -476, 208)
FY = -500
huelle(-420, -1400, 420, FY, 0, 360, 'f_tempel', 'c_tempel', 'w_tempel', loch={'n': [(-72, 0, 72, 208)]})
# the way in: a plain door nobody ever asked about
with b.an(0, -1400, 0):
    b.box(-60, -2, 0, 60, 6, 150, 'm_bronze'); [b.kasten('m_bronze', s * 66 - 10, -4, 0, s * 66 + 10, 16, 160, 3) for s in (-1, 1)]; b.kasten('m_bronze', -78, -4, 150, 78, 16, 172, 3); b.kasten('m_marmor', -50, 5, 8, 50, 10, 142, 2); b.kasten('m_gold', -2, 6, 8, 2, 11, 142); b.kasten('l_blau', -40, 15.6, 158, 40, 16.6, 162); b.licht((0, 60, 130), 90, KALT)
# shelves to the ceiling, two storeys, a walkway of bronze in between that nobody can reach
for s in (-1, 1):
    for k in range(5):
        y = -1310 + 180 * k; x0, x1 = (-420, -372) if s < 0 else (372, 420); 
        if k == 2: continue
        b.box(x0, y - 74, 0, x1, y + 74, 300, 'm_marmor', seite=('w_regalblau', 296, 300)); b.kasten('m_bronze', min(x0, x0 - 4 * s), y - 80, 296, max(x1, x1 - 4 * s), y + 80, 306, 2); b.kasten('m_bronze', min(x0, x0 - 4 * s), y - 80, 0, max(x1, x1 - 4 * s), y + 80, 10, 2)
        for q in (-1, 1): b.kasten('m_bronze', s * 372 - 8, y + q * 78 - 6, 0, s * 372 + 8, y + q * 78 + 6, 306, 2)
        b.licht((s * 330, y, 210), 55, KALT, S_ARCH)
    for y in (-1220, -1040, -860, -680): b.kasten('m_marmor', s * 396 - 26, y - 15, 0, s * 396 + 26, y + 15, 360, 5)
for y in (-1220, -680):    # four columns carry the room and make lanes
    for s in (-1, 1): saeule(b, s * 210, y, 0, 360, 24, None, 'm_marmor'); b.dreh('m_gold', [(1, 1)], 3) if False else None
    b.kasten('m_marmor', -420, y - 16, 336, 420, y + 16, 361, 5); b.kasten('m_bronze', -420, y - 10, 332, 420, y + 10, 336, 1)
# five cases in a half circle: the missions fill them (names x_artefakt0..4)
ART = [(-262, -1010), (-150, -900), (0, -858), (150, -900), (262, -1010)]
INH = [lambda: rl.schwert(b, 0, 0, 0, 0, 1, 26, False) if False else rl.dolch(b, 0, 0, 0, 30, 0), lambda: rl.maske(b, 0, 0, 0, 0, 1, .8), lambda: rl.holocron_sith(b, 0, 0, 2, 8, 30, False), lambda: rl.amulett(b, 0, 0, 0, 0, 1), lambda: rl.schriftrolle(b, 0, 0, 0, 0)]
for k, (x, y) in enumerate(ART):
    w = math.degrees(math.atan2(-1180 - y, 0 - x)) + 90
    rl.vitrine(b, x, y, 0, w, 20, 44, 40, 'blau', None, 80)
    with gruppe('x_artefakt%d@x_artefakt%d' % (k, k)):
        funk('x_artefakt%d' % k, False, (x, y, 60))
        with b.an(x, y, 44, w): n9 = len(b.ziel); INH[k](); del b.ziel[n9:]     # the case itself stops the player
        schein(x, y, 60, 26, 'blau')
    with b.an(x, y, 0, w): b.quad('p_tafel', (-9, -24.6, 14), (9, -24.6, 14), (9, -24.6, 32), (-9, -24.6, 32), (0, 0, 1, 1), fein=99)
# the circle on the floor and the reading desk
b.dreh('m_bronze', [(118, 0), (118, 1), (110, 1.2), (110, 0)], 40) if False else None
with b.an(0, -1150, 0):
    b.dreh('m_marmor', [(74, 0), (76, 4), (70, 9), (24, 12), (20, 30), (52, 34), (56, 38), (52, 41), (0, 41)], 24, (96, 96)); b.dreh('m_bronze', [(56.4, 36.6), (57, 38), (56.4, 39.4)], 24); clip(b, -40, -40, 0, 40, 40, 41); clip(b, -54, -22, 0, 54, 22, 41); clip(b, -22, -54, 0, 22, 54, 41)
    rl.buch(b, 0, -14, 41, 0, True); rl.schriftrolle(b, -26, 14, 41, 40, 16, 10); rl.holocron_jedi(b, 26, 16, 41, 5, 20); rl.kerzen(b, 0, 26, 41, 3, 6, 3, 0); b.licht((0, 0, 100), 110, KALT, S_ARCH)
for k, (x, y, w) in enumerate(((-90, -1170, 80), (86, -1200, -110))): 
    with b.an(x, y, 0, w): b.kasten('m_leder', -14, -14, 0, 14, 14, 14, 5); clip(b, -12, -12, 0, 12, 12, 14)
# west niche: the mask behind red light. East niche: a robe on a stand, "found below, do not touch".
for s in (-1, 1):
    with b.an(s * 420, -950, 0, -90 if s < 0 else 90):   # -y looks into the room
        with b.an(0, 0, 0, 180):
            b.kasten('m_marmor', -80, 6, 0, 80, 30, 300, 4) if False else None
        for q in (-1, 1): b.kasten('m_bronze', q * 78 - 6, -14, 0, q * 78 + 6, 4, 250, 2)
        b.kasten('m_bronze', -84, -14, 246, 84, 4, 262, 2)
with b.an(-376, -950, 0, 90):
    rl.vitrine(b, 0, 0, 0, 0, 24, 48, 58, 'rot', lambda: rl.maske(b, 0, 0, 2, 0, 7, 1.15), 110)
with b.an(376, -950, 0, -90):
    b.kasten('m_marmor', -34, -26, 0, 34, 26, 10, 3); clip(b, -34, -26, 0, 34, 26, 10); rl.huelle_robe(b, 0, 0, 10, 0, 0, True, 1.0, False); b.licht((0, -60, 110), 90, KALT)
    for q in (-1, 1): b.dreh('m_bronze', [(5, 0), (5, 2), (1.4, 4), (1.4, 34), (2.4, 36), (0, 37)], 8) if False else None
# ---- the three reliefs, pressed in the order of the counting rhyme: moon, tree, stone (x_relief0..2 light up)
RELIEF = [(-300, 'mond'), (300, 'baum'), (-420, 'stein')]
def zeichen(k):
    if k == 0: b.rohr('m_gold', [(15 * math.cos(a), 0, 15 * math.sin(a)) for a in np.linspace(.9, 5.4, 14)], 2, 6); b.rohr('m_gold', [(8 + 11 * math.cos(a), 0, 9 * math.sin(a)) for a in np.linspace(1.5, 4.8, 9)], 1.5, 6)
    if k == 1: b.rohr('m_gold', [(0, 0, -18), (0, 0, 14)], 1.8, 6); [b.rohr('m_gold', [(0, 0, -6 + 8 * j), (s * (13 - 3 * j), 0, 4 + 8 * j)], 1.4, 6) for j in range(3) for s in (-1, 1)]
    if k == 2: rl.keil(b, 'm_gold', [(-14, -12), (12, -14), (16, 2), (4, 14), (-10, 9)], -1.5, 1, 1.5); 
for k, x in enumerate((-318, 318, -200)):
    with b.an(x, FY, 118):
        b.kasten('m_marmor', -34, -9, -44, 34, 2, 44, 4); b.kasten('m_bronze', -28, -11, -28, 28, -8, 28, 1.5); 
        with b.an(0, -13, 0): zeichen(k)
        with gruppe('x_relief%d@x_relief%d' % (k, k)): funk('x_relief%d' % k, False, (0, -20, 0)); b.quad('h_blau', (-46, -15, -46), (46, -15, -46), (46, -15, 46), (-46, -15, 46), (0, 0, 1, 1), fein=999); b.kasten('l_blau', -30, -11.6, -31, 30, -10.6, -29)
with b.an(200, FY, 118):    # a fourth one, a blade: the wrong one, the rhyme warns of it
    b.kasten('m_marmor', -34, -9, -44, 34, 2, 44, 4); b.kasten('m_bronze', -28, -11, -28, 28, -8, 28, 1.5); rl.keil(b, 'm_gold', [(-2, -20), (2, -20), (2, 14), (0, 20), (-2, 14)], -14, -11, .5); b.kasten('m_gold', -7, -14, -12, 7, -11, -9)
# ---- the window: three arches. The middle one is a door.
def fenster(u0, u1, w, h):
    b.quad('s_fenster', (-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h), (u0, 0, u1, 1), fein=999)
for k, x in enumerate((-126, 126)):
    with b.an(x, FY - 4, 22): fenster(0 if k == 0 else .72, .28 if k == 0 else 1, 84, 226)
    b.kasten('m_marmor', x - 48, FY - 16, 0, x + 48, FY + 2, 22, 3); b.kasten('m_marmor', x - 48, FY - 14, 248, x + 48, FY + 2, 262, 3)
for x in (-174, -78, 78, 174): b.kasten('m_marmor', x - 6, FY - 16, 0, x + 6, FY + 4, 268, 3); b.kasten('m_gold', x - 2, FY - 17.5, 24, x + 2, FY - 15.5, 260)
b.kasten('m_marmor', -184, FY - 18, 262, 184, FY + 2, 286, 5); b.kasten('m_gold', -184, FY - 19, 270, 184, FY - 17, 274)
with b.an(0, FY - 4, 208): fenster(.3, .7, 144, 40)
b.licht((0, FY - 110, 150), 210, MOND, S_FENSTER); b.licht((-126, FY - 60, 140), 90, MOND); b.licht((126, FY - 60, 140), 90, MOND)
with gruppe('fenster@x_fenster'):
    with b.an(0, FY - 2, 0): b.quad('s_fenster', (-72, 0, 0), (72, 0, 0), (72, 0, 208), (-72, 0, 208), (.3, .08, .7, 1), fein=999); [b.kasten('m_gold', x - 1.5, -3, 0, x + 1.5, 0, 208) for x in (-71, -24, 24, 71)]; [b.kasten('m_gold', -72, -3, z - 1.5, 72, 0, z + 1.5) for z in (2, 70, 140, 206)]
with b.ent(classname='func_door', targetname='x_fenster', angle=-1, lip=6, speed=52, wait=-1, soundset='huge_door'): b.box(-72, FY + 1, 0, 72, FY + 12, 208, 'm_marmor')
# dust in the light, urns, a ladder, and the crack in the floor that no one has written down
for x, y in ((-300, -560), (300, -560), (-300, -1350), (300, -1350)): rl.urne(b, x, y, 0, 0 if y > -900 else 180, (3 if x < 0 else 0), 1.15)
for x in (-1, 1): b.kasten('m_marmor', x * 250 - 60, -1392, 0, x * 250 + 60, -1366, 26, 4); clip(b, x * 250 - 60, -1392, 0, x * 250 + 60, -1366, 26); rl.rollen(b, x * 250 - 20, -1379, 26, 90, 6, 3 + x); rl.buch(b, x * 250 + 30, -1379, 26, 90)
for x in (-280, 0, 280):
    for y in (-1300, -950, -590): b.licht((x, y, 300), 120, KALT, S_ARCH)
b.licht((0, -1000, 150), 80, KALT)
