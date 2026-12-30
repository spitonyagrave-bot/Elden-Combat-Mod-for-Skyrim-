# 05 DIE GRABUNG: x 372..1100, y 260..880, z -910..-560, east. Somebody drills here, not long ago, with good machines and no permit. Lamps, dust, one warm generator.
# Alone here: darkness you can switch off lamp by lamp, and at the end, in white rock, the crystal.
b.gruppe = 'grabung'
if not START: START = (420, 570, U1 + 40)
gang2 = lambda x0, x1: (b.box(x0, 476, U1 - 24, x1, 664, U1, 'x_caulk', False, o='f_sith'), b.box(x0, 476, U1 + 170, x1, 664, U1 + 194, 'x_caulk', False, u='m_nacht'), b.box(x0, 476, U1, x1, 500, U1 + 170, 'w_grab', False), b.box(x0, 640, U1, x1, 664, U1 + 170, 'w_grab', False))
gang2(324, 348)
huelle(372, 260, 1100, 880, U1, U1 + 330, 'm_erde', 'fels', 'fels', loch={'w': [(500, U1, 640, U1 + 170)]})
for k in range(30):     # the walls are not straight, nobody planned this room
    s = k % 3; r = R.uniform(58, 96); p = [(R.uniform(420, 1080), 258), (R.uniform(420, 1080), 882), (1102, R.uniform(280, 440) if k % 2 else R.uniform(700, 860))][s]; felsen(p[0], p[1], U1 + R.uniform(0, 260), r, k + 40, 'fels', 1.1, True, 10)
for x, y, r, k in ((610, 420, 62, 1), (760, 742, 74, 2), (900, 380, 58, 3)): felsen(x, y, U1 + 10, r, k + 90, 'fels', 1.5)
# the vein of the holy mountain in the east wall, and the crystal in it
for k, (y, z, r) in enumerate(((570, 10, 88), (505, 60, 70), (640, 80, 74), (570, 170, 78), (500, 200, 60), (650, 210, 56))): felsen(1108, y, U1 + z, r, 130 + k, 'fels_licht', 1.1, True, 12)
with gruppe('x_fundkristall@x_fundkristall'):
    funk('x_fundkristall', True, (1010, 570, U1 + 70))
    with b.an(1014, 570, U1 + 52, 0, -34): b.dreh('m_kyberblau', [(0, 0), (4.6, 5), (4.2, 20), (0, 28)], 6, (32, 32), False)
    schein(1014, 570, U1 + 66, 46, 'blau')
b.licht((980, 570, U1 + 90), 170, (.5, .76, 1), S_KRIST); b.licht((1020, 570, U1 + 190), 90, (.6, .8, 1))
for k in range(9): rl.kristalle(b, 1040 + R.uniform(-14, 18), 570 + R.uniform(-110, 110), U1 + R.uniform(0, 14), 3, .4, k, 'm_kyberblau')
# the machine: tracks, a boom, a drill head. Still warm
with b.an(860, 590, U1, -96):
    for s in (-1, 1): b.kasten('m_schwarz', s * 38 - 13, -66, 0, s * 38 + 13, 66, 26, 8, gr=(64, 64)); [b.dreh('m_rost', [(1, 1)], 3) if False else b.rohr('m_rost', [(s * 52, -48 + 32 * j, 12), (s * 54, -48 + 32 * j, 12)], 10, 10, (32, 32), True) for j in range(4)]
    b.kasten('p_konsole' if False else 'm_stahl', -34, -50, 20, 34, 58, 62, 7); b.kasten('m_warn', -34.6, -30, 30, 34.6, 40, 38); b.kasten('m_rost', -22, 20, 60, 22, 54, 92, 5); b.kasten('l_rot', -12, 18.8, 72, 12, 20, 80); b.rohr('m_stahl', [(0, -30, 62), (0, -70, 84), (0, -118, 66)], [10, 9, 8], 10); b.rohr('m_kabel', [(12, 30, 90), (20, -20, 104), (8, -80, 92), (6, -112, 72)], 3, 7)
    with b.an(0, -118, 66, 0, 0, 78): b.dreh('m_rost', [(17, 0), (18, 8), (13, 22), (7, 36), (0, 46)], 12, (48, 48)); [b.rohr('m_stahl', [(18 * math.cos(a + t), 18 * math.sin(a + t), 6) if t == 0 else ((18 - 11 * t) * math.cos(a + t * 2), (18 - 11 * t) * math.sin(a + t * 2), 6 + 32 * t) for t in (0, .33, .66, 1)], 2, 5) for a in (0, 2.1, 4.2)]
    clip(b, -52, -66, 0, 52, 66, 70); clip(b, -12, -160, 30, 12, -60, 92)
b.licht((840, 470, U1 + 110), 80, (1, .4, .2))
# lamps of the dig: three, each a pool of light (style: goes out in the game when something passes)
for x, y in ((480, 660), (700, 520), (930, 700)): laterne(b, x, y, U1, 0); b.licht((x, y - 20, U1 + 82), 230, STAUB, S_GRAB)
b.licht((560, 570, U1 + 240), 70, STAUB); b.licht((900, 570, U1 + 270), 80, STAUB)
# scaffold, crates with the finds, already labelled for somebody
for x in (640, 760):
    for y in (800, 850): b.rohr('m_stahl', [(x, y, U1), (x, y, U1 + 190)], 3, 7); clip(b, x - 4, y - 4, U1, x + 4, y + 4, U1 + 190)
b.kasten('m_leder', 630, 790, U1 + 120, 770, 858, U1 + 126, 1); b.box(630, 790, U1 + 120, 770, 858, U1 + 126, 'x_clip'); [b.rohr('m_stahl', [(640, y, U1 + 10), (760, y, U1 + 116)], 2, 6) for y in (800, 850)]; rl.urne(b, 720, 826, U1 + 126, 0, 1, .8); kiste(b, 670, 826, U1 + 126, 12, 30)
kiste(b, 520, 330, U1, 15, 48); kiste(b, 560, 380, U1, 40, 40); kiste(b, 522, 332, U1 + 48, 40, 34); kiste_lang(b, 470, 800, U1, 80); 
with b.an(980, 330, U1, 200): rl.sarkophag(b, 0, 0, 0, 0, 2, True)
rl.tafel(b, 430, 740, U1, 120, 34, 46, 14, True); rl.schwert(b, 690, 330, U1, 20, 2, 58)
rl.schaedel(b, 1000, 780, U1, -140, 1.5); truemmer(b, 820, 700, U1, 8, 90, 22, 71, 'fels'); truemmer(b, 960, 480, U1, 6, 60, 16, 72, 'fels_licht')
with b.an(560, 760, U1, 160): b.kasten('m_leder', -44, -20, 30, 44, 20, 34, 1); [b.kasten('m_stahl', q * 36 - 3, -16, 0, q * 36 + 3, 16, 30, 1) for q in (-1, 1)]; clip(b, -44, -20, 0, 44, 20, 34); rl.buch(b, -14, 0, 34, 10, True); rl.phiolen(b, 24, 4, 34, -14, 3); becher(b, 36, -10, 34)
