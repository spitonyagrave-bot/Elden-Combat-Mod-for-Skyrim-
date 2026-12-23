# 08 DIE KAMMER: round, centre (0, 0), apothem 760, z -960..-320, over it the hole and the sky. In the middle Ood Bnar, asleep as a tree.
# Four burning blades on stands (styles 36..39) light a quarter each. The keeper of nobody takes them one after the other.
b.gruppe = 'kammer'; RK = 760
if not START: START = (600, 0, U + 40)
oeffnung('r08', 'r09', -808, -64, U, -784, 64, U + 150)
KR_ = ring(RK + 24)
for k in range(4): b.prisma([(0, 0)] + [KR_[(4 * k + j - 1) % 16] for j in range(5)], U - 24, U, 'x_caulk', o=('f_sonne', 1240, 1240, 620, 620), detail=False)   # four pieces: only so many light styles fit on one face
ringboden(RI if 'r03' in da else 440, RK + 24, H_KAMMER, H_KAMMER + 24, 'x_caulk', 'fels_wurzel')
if 'r03' not in da: b.prisma(ring(464), H_KAMMER + 24, H_KAMMER + 48, 'x_caulk', u='fels', detail=False)
for i in range(16):
    with seite16(i):
        q = (RK + 24) * math.tan(math.pi / 16); x = RK * math.tan(math.pi / 16); loch = [(-72, U, 72, U + 176)] if i == 0 else [(-64, U, 64, U + 150)] if i == 8 else []
        b.wand('y', RK, RK + 24, -q, q, U, H_KAMMER, 'x_caulk', loch, s='w_grab' if i % 2 else 'fels_wurzel', n='m_sand', w='m_sand', e='m_sand', u='m_sand', o='m_sand')
        b.kasten('w_lese', x - 30, RK - 44, U, x + 30, RK + 6, H_KAMMER, 9, gr=(240, 384)); b.box(x - 26, RK - 40, U, x + 26, RK, H_KAMMER, 'x_clip'); b.kasten('m_dunkel', x - 33, RK - 47, U + 200, x + 33, RK - 36, U + 210, 0)
        b.kasten('w_fries', -x, RK - 20, U + 250, x, RK + 2, U + 314, 5, gr=(256, 64)); wurzel(b, [(x, RK - 30, H_KAMMER - 6), (x * .8, 600, H_KAMMER - 40), (x * .62, 470, H_KAMMER + 4)], 22, 14, 8, 'm_sand')
        if i in (0, 8): b.kasten('w_fries', -100, RK - 24, U + (176 if i == 0 else 150), 100, RK + 2, U + (232 if i == 0 else 206), 5, gr=(256, 56)); [b.kasten('m_sand', s * 84 - 12, RK - 22, U, s * 84 + 12, RK + 2, U + 176, 4) for s in (-1, 1)]
# ---- the tree
b.gruppe = 'baum'; Q = random.Random(77)
def drall(w, r, z): return (r * math.cos(math.radians(w)), r * math.sin(math.radians(w)), z)
for k in range(9):     # strands of the trunk, wound around each other
    w = 40 * k; P = [drall(w + 9 * j, r, U + z) for j, (r, z) in enumerate(((118, -8), (92, 34), (72, 90), (60, 170), (54, 260), (60, 350), (82, 430), (128, 500)))]; wurzel(b, P, 46, 24, 11)
wurzel(b, [(0, 0, U - 10), (4, 2, U + 150), (0, -4, U + 320), (0, 0, U + 480)], 84, 52, 14); clip(b, -96, -96, U, 96, 96, U + 420); b.box(-70, -120, U, 70, 120, U + 160, 'x_clip'); b.box(-120, -70, U, 120, 70, U + 160, 'x_clip')
AEST = []
for k in range(15):    # branches up through the hole
    w = 24 * k + Q.uniform(-9, 9); r1 = Q.uniform(220, 400); z1 = Q.uniform(U + 610, U + 800); P = [drall(w, 80, U + 440), drall(w + 8, 130, U + 520), drall(w + 4, r1 * .62, (z1 + U + 540) / 2 + 20), drall(w + 14, r1 * .85, z1 - 20), drall(w + 20, r1, z1 + 40)]; wurzel(b, P, 24, 5, 8); AEST += [P[2], P[3], P[4]]
    for j in range(2): u = w + Q.uniform(-40, 40); e = drall(u, r1 * Q.uniform(.5, 1.05), z1 + Q.uniform(20, 130)); wurzel(b, [P[2], tuple((np.array(P[2]) + e) / 2 + (0, 0, 24)), e], 10, 2.4, 6); AEST.append(e)
b.gruppe = 'laub'
for k, p in enumerate(AEST):
    for j in range(3):
        s = Q.uniform(62, 104)
        with b.an(p[0] + Q.uniform(-34, 34), p[1] + Q.uniform(-34, 34), p[2] + Q.uniform(-10, 46), Q.uniform(0, 360), Q.uniform(-70, 70), Q.uniform(-30, 30)): b.quad('x_laub', (-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0), (0, 0, 1, 1), fein=60)
b.gruppe = 'baum'
# roots over the floor; between them the hilts he has kept for four thousand years. None of them can be reached.
for k in range(20):
    w = 18 * k + Q.uniform(-5, 5); L_ = Q.uniform(260, 640) if k % 2 else Q.uniform(200, 380)
    if abs((w + 180) % 360 - 180) < 14 or abs((w % 360) - 180) < 14: L_ = min(L_, 230)
    P = [drall(w, 96, U + 70), drall(w + 4, 140, U + 26), drall(w - 3, 200, U + 12)] + [drall(w + Q.uniform(-7, 7), 200 + (L_ - 200) * t, U + (9 if i % 2 else 3) * (1 - t * .8)) for i, t in enumerate((.3, .6, .85, 1))]; wurzel(b, P, 32, 5, 9)
    with b.an(0, 0, U, w): b.box(90, -16, 0, 160, 16, 30, 'x_clip')
for k in range(34):
    w, r = Q.uniform(0, 360), Q.uniform(92, 128); z = Q.uniform(40, 210) if k < 22 else Q.uniform(18, 60); r = r - z * .22 + 16
    with b.an(*drall(w, r, U + z), w, Q.uniform(-50, 50), Q.uniform(-70, 70)): hilt(b, 0, 0, -5, 0, k, True)
    if k % 3 == 0: wurzel(b, [drall(w - 7, r - 10, U + z - 16), drall(w, r + 5, U + z), drall(w + 7, r - 10, U + z + 17)], 3.4, 2.4, 6)
# a face, asleep, looking east to the door. One sees it only from there.
with b.an(0, 0, U + 186, 0):
    for s in (-1, 1): b.rohr('m_rinde', [(74, s * 7, 14), (82, s * 17, 19), (78, s * 30, 16), (66, s * 38, 6)], [5, 7, 6, 3], 7, (64, 64)); b.rohr('m_russ', [(80, s * 8, 3), (83, s * 17, -1), (78, s * 27, 3)], 1.8, 6, (32, 32))
    b.rohr('m_rinde', [(76, 0, 16), (90, 0, -4), (92, 0, -18), (80, 0, -24)], [5, 7, 9, 5], 8, (64, 64)); b.rohr('m_russ', [(82, -13, -36), (86, 0, -34), (82, 13, -36)], 1.8, 6, (32, 32))
    for s in range(-4, 5): b.rohr('m_rinde', [(78 - abs(s) * 2, s * 7, -42), (84 - abs(s) * 2, s * 9, -80), (82, s * 13, -126), (96, s * 20, -170)], [5, 5, 4, 2], 6, (64, 64))
b.licht((190, 0, U + 236), 70, (1, .74, .42))
# ---- in front of him the tiled hollow of the legend: cracked, light under it, and one blade that no root holds
b.gruppe = 'kammer'
with b.an(0, -262, U):
    for s in (-1, 1): b.kasten('f_fliesen', s * 34 - 30, -52, -4, s * 34 + 30, 52, 5, 2, gr=(200, 200))
    b.quad('l_bern', (-3, -50, 1), (3, -50, 1), (3, 50, 1), (-3, 50, 1), (0, 0, 1, 1)); b.quad('h_bern', (-60, 0, -10), (60, 0, -10), (60, 0, 66), (-60, 0, 66), (0, 0, 1, 1), fein=999)
b.licht((0, -262, U + 40), 90, (1, .7, .32))
b.gruppe = 'fund@x_fund'
with b.ent(classname='func_usable', targetname='x_fund', spawnflags=0): b.box(-1, -263, U + 20, 1, -261, U + 22, 'x_nichts')
with b.an(0, -262, U + 5, 30, 24): hilt(b, 0, 0, -3, 0, 3, True)
b.gruppe = 'kammer'
# ---- four stands
for k, (w, f) in enumerate(zip((45, 135, 225, 315), LICHT4 if 'r07' in da else ['blau', 'gruen', 'gelb', 'lila'])):
    x, y, _ = drall(w, 520, 0)
    with b.an(x, y, U, w): b.kasten('m_sand', -34, -34, 0, 34, 34, 16, 5); b.kasten('m_sand', -22, -22, 16, 22, 22, 44, 4); b.dreh('m_bronze', [(12, 44), (7, 52), (3, 54), (0, 54)], 12); clip(b, -30, -30, 0, 30, 30, 100)
    schaltklinge(b, 'x_stand%d' % k, [(x, y, U + 54, f, k)], S_STAND[k], 54); b.gruppe = 'kammer'
    for r, z, s in ((480, 110, 330), (400, 210, 240), (640, 150, 200)): xx, yy, _ = drall(w, r, 0); b.licht((xx, yy, U + z), s, FARBEN[f], S_STAND[k])
# hollows in the wall where blades lay, now empty: this is why one is too late
for i in (2, 3, 5, 6, 10, 11, 13, 14):
    with seite16(i):
        for x in (-70, 0, 70): b.kasten('m_schwarz', x - 24, RK - 2, U + 70, x + 24, RK + 2, U + 120, 0); b.kasten('m_bronze', x - 27, RK - 6, U + 64, x + 27, RK, U + 70, 1); (x + i) % 3 or hilt(b, x - 6, RK - 6, U + 71.8, 90, i)
truemmer(b, 330, -560, U, 6, 60, 30, 41); truemmer(b, -420, 500, U, 7, 70, 32, 42); truemmer(b, -600, -260, U, 5, 50, 26, 43); asche(b, 200, 560, U, 150, 90, 8, 20); asche(b, -300, -560, U, 160, 80, 8, -20)
kiste(b, 640, 250, U, 24, 44); kiste(b, 660, 300, U, 60, 36); kiste_lang(b, 610, -270, U, 70); [hilt(b, 632 + 6 * k, 244 + 6 * k, U + 45.8, 60 * k, k) for k in range(4)]
# light that always stays: amber round the tree, a last thread of day from above
strahl(b, (0, 0, -330), 210, (0, 0, U + 40), 420, 'x_strahl_warm', 4)
for k in range(5): x, y, _ = drall(72 * k + 20, 170, 0); b.licht((x, y, U + 60), 150, (1, .64, .28))
b.licht((0, 0, U + 700), 420, (1, .72, .4)); quell((0, 0, -200), (0, 0, U), 1300, SONNE, 420)
for w in range(0, 360, 45): x, y, _ = drall(w + 22, 560, 0); b.licht((x, y, U + 190), 70, (.86, .66, .46))   # nothing is ever quite black, also with all blades out
b.quad('x_asche', (-380, 0, U + 10), (380, 0, U + 10), (380, 0, U + 510), (-380, 0, U + 510), (0, 0, 4, 2.6), fein=999); b.quad('x_asche', (0, -380, U + 10), (0, 380, U + 10), (0, 380, U + 510), (0, -380, U + 510), (0, 0, 4, 2.6), fein=999)
# doors: behind him in the east, the rock in the west
with b.ent(classname='func_door', targetname='x_kammer', angle=-1, lip=8, speed=130, wait=-1, soundset='huge_door'): b.box(-0 + 762, -72, U, 780, 72, U + 176, 'm_russ', w=('w_fries', 144, 176), e=('w_fries', 144, 176))
