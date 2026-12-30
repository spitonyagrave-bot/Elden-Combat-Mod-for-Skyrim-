# 07 DER SCHREIN: sixteen sides round (0, 2500), 960 to the wall, z -1500..-200. From the ceiling hangs, tip down, the greatest holocron anybody ever hid. Under the tip the altar.
# The room is the opponent: the thing above breathes, the threads hang on the relics, four niches of the Jedi can lock them away.
b.gruppe = 'schrein'
if not START: START = (0, 1600, ZB + 40)
oeffnung('r07', 'r08', -80, 3460, U2, 80, 3484, U2 + 190)
b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = (0, MY, 0)      # everything below is round the centre
KR_ = ring(RK + 24); BOD = U2
for k in range(4): b.prisma([(0, 0)] + [KR_[(4 * k + j - 1) % 16] for j in range(5)], U2 - 24, U2, 'x_caulk', o='f_sith', detail=False)
b.prisma(KR_, ZD, ZD + 24, 'x_caulk', u='w_grab', detail=False)
NISCHE = [0, 2, 6, 8]; NW = [0, 45, 135, 180]
for i in range(16):
    with seite16(i):
        q = (RK + 24) * math.tan(math.pi / 16); x = RK * math.tan(math.pi / 16); loch = [(-80, U2, 80, U2 + 190)] if i == 4 else [(-80, ZB, 80, ZB + 190)] if i == 12 else [(-72, U2 + 24, 72, U2 + 190)] if i in NISCHE else []
        b.wand('y', RK, RK + 24, -q, q, U2, U2 + 416, 'x_caulk', loch, s='w_sith_tot', n='x_caulk', w='m_nacht', e='m_nacht', u='m_nacht', o='m_nacht'); b.wand('y', RK, RK + 24, -q, q, U2 + 416, ZD, 'x_caulk', [], s='w_stufe_tot' if i % 2 == 0 else 'w_grab', n='x_caulk')
        b.kasten('m_nacht', -x, RK - 26, U2 + 404, x, RK + 2, U2 + 432, 6, gr=(192, 192)); b.quad('m_glyph_tot', (-x, RK - 26.6, U2 + 408), (x, RK - 26.6, U2 + 408), (x, RK - 26.6, U2 + 428), (-x, RK - 26.6, U2 + 428), (0, 0, 2, 1), fein=80)
        with gruppe('x_schrift@x_schrift'):    # the walls begin to speak: asleep until the crystal lies on the altar
            y9 = RK - 1.2; w9 = x - 24; v9 = lambda a, c, z0, z1, z9: (a / 416 , (z9 - z1) / 416, c / 416, (z9 - z0) / 416)
            for a, c in ([(-w9, w9)] if not loch else [(-w9, -86), (86, w9)]): b.quad('w_sith_wach', (a, y9, U2 + 30), (c, y9, U2 + 30), (c, y9, U2 + 400), (a, y9, U2 + 400), ((a + q) / 416, 16 / 416, (c + q) / 416, 386 / 416), fein=999)
            if i % 2 == 0: b.quad('w_stufe_wach', (-w9, y9, U2 + 434), (w9, y9, U2 + 434), (w9, y9, ZD - 4), (-w9, y9, ZD - 4), ((-w9 + q) / 512, 4 / 256, (w9 + q) / 512, (ZD - U2 - 434) / 256), fein=999)
        # pylons, leaning in like ribs: from the floor to the ceiling
        for a, c, za, zc in ((RK - 74, RK - 60, U2, U2 + 420), (RK - 60, RK - 150, U2 + 420, U2 + 900), (RK - 150, RK - 330, U2 + 900, ZD)):
            hb = 24; P = [((x - hb, a, za), (x + hb, a, za), (x + hb, c, zc), (x - hb, c, zc))]; b.quad('m_nacht', *P[0], gr=(192, 192), fein=140)
            for s in (-1, 1): e = ((x + s * hb, a, za), (x + s * hb, a + 90, za), (x + s * hb, c + 90, zc), (x + s * hb, c, zc)); b.quad('m_nacht', *(e if s > 0 else e[::-1]), gr=(192, 192), fein=140)
            b.quad('m_glyph_tot', (x - 5, a - .8, za + 40), (x + 5, a - .8, za + 40), (x + 5, c - .8, zc - 30), (x - 5, c - .8, zc - 30), fein=200) if za != U2 else None
        b.box(x - 24, RK - 72, U2, x + 24, RK, U2 + 420, 'x_clip')
        b.kasten('m_nacht', x - 36, RK - 90, U2, x + 36, RK - 4, U2 + 30, 6, gr=(192, 192)); b.box(x - 34, RK - 88, U2, x + 34, RK, U2 + 30, 'x_clip')
funk('x_schrift', False, (0, 0, U2 + 300))
# ---- four niches of the Jedi: bronze and blue inside the black
for k, i in enumerate(NISCHE):
    with seite16(i):
        z = U2 + 24; a, e = RK + 24, RK + 150
        b.box(-96, a, z - 24, 96, e, z, 'x_caulk', False, o='f_tempel'); b.box(-96, a, z + 166, 96, e, z + 190, 'x_caulk', False, u='m_marmor'); b.box(-96, a, z, -72, e, z + 166, 'x_caulk', False, e='w_alt'); b.box(72, a, z, 96, e, z + 166, 'x_caulk', False, w='w_alt'); b.box(-96, e, z - 24, 96, e + 24, z + 190, 'x_caulk', False, s='w_alt')
        b.box(-92, RK - 40, U2, 92, RK, U2 + 12, 'm_nacht'); b.box(-88, RK - 20, U2 + 12, 88, RK, U2 + 24, 'm_nacht')
        for s in (-1, 1): b.kasten('m_bronze', s * 76 - 8, RK - 12, U2 + 24, s * 76 + 8, RK + 26, U2 + 196, 2); b.kasten('l_blau', s * 67 - .8, RK + 2, U2 + 40, s * 67 + .8, RK + 8, U2 + 176)
        b.kasten('m_bronze', -86, RK - 12, U2 + 184, 86, RK + 26, U2 + 200, 2)
        rl.podest(b, 0, RK + 88, z, 0, 17, 36, False)
        with b.an(0, RK + 88, z + 36):
            if k == 0: rl.krone(b, 0, 0, 0)
            if k == 1: rl.maske(b, 0, 0, 0, 0, 2, 1.1)
            if k == 2: rl.hand(b, 0, 0, 0, 0, 1.4)
            if k == 3: rl.wuerfel(b, 0, 0, 0, 20, 10)
        nm = 'x_nische%d' % k
        with b.ent(classname='func_usable', targetname=nm, spawnflags=1): b.box(-72, RK + 10, z, 72, RK + 14, z + 166, 'x_nichts'); b.box(-72, RK + 10, z, 72, RK + 14, z + 166, 'x_clip')
        with gruppe(nm + '@' + nm): b.quad('x_feld_blau', (-72, RK + 10, z), (72, RK + 10, z), (72, RK + 10, z + 166), (-72, RK + 10, z + 166), (0, 0, 2, 2.2), fein=9999); schein(0, RK + 60, z + 70, 60, 'blau')
        b.licht((0, RK + 50, z + 130), 80, ROT, 0 if False else None); b.licht((0, RK - 60, z + 90), 190, BLAU, S_NISCHE[k])
# ---- balcony in the south and two flights along the wall
def wand_r(a): m = 22.5 * round(a / 22.5); return RK / math.cos(math.radians(a - m))
def stufe(a0, a1, ri, z0, z1, o, innen='m_nacht', cl=False):
    A, B = drall(a0, 1), drall(a1, 1); r0, r1 = wand_r(a0 + 1e-4) + 2, wand_r(a1 - 1e-4) + 2
    b.prisma([(A[0] * ri, A[1] * ri), (A[0] * r0, A[1] * r0), (B[0] * r1, B[1] * r1), (B[0] * ri, B[1] * ri)], z0, z1, 'x_clip' if cl else ['m_nacht', 'x_caulk', 'm_nacht', innen], o='x_clip' if cl else o, u='x_clip' if cl else 'm_nacht')
RI = 806
for a in (258.75, 270): stufe(a, a + 11.25, RI - 34, U2, ZB, 'f_sith', ('w_stufe_tot', 160, 320))
for s in (-1, 1):
    for i in range(20):
        a = 270 + s * (11.25 + 2.25 * i); c = a + s * 2.25; z = ZB - 16 * (i + 1); stufe(min(a, c), max(a, c), RI, U2, z, 'f_sith') if z > U2 else None
    for i in range(10):    # parapet along the flight
        a = 270 + s * (11.25 + 4.5 * i); c = a + s * 4.5; z = ZB - 32 * i; p, q = drall(a, RI + 6, z + 8), drall(c, RI + 6, z - 24); b.rohr('m_nacht', [(p[0], p[1], p[2] + 34), (q[0], q[1], q[2] + 34)], 6, 6, (64, 64)); b.rohr('m_nacht', [(p[0], p[1], p[2] - 40), (p[0], p[1], p[2] + 34)], 5, 6, (64, 64)); stufe(min(a, c), max(a, c), RI - 4, z - 40, z + 44, None, cl=True) if False else None
    for i in range(20): a = 270 + s * (11.25 + 2.25 * i); c = a + s * 2.25; A, B = drall(min(a, c), 1), drall(max(a, c), 1); z = ZB - 16 * i; b.prisma([(A[0] * (RI - 2), A[1] * (RI - 2)), (A[0] * (RI + 8), A[1] * (RI + 8)), (B[0] * (RI + 8), B[1] * (RI + 8)), (B[0] * (RI - 2), B[1] * (RI - 2))], z - 40, z + 40, 'x_clip')
P = [drall(a, RI - 28, ZB) for a in np.linspace(259, 281, 7)]     # balustrade of the balcony
for p, q in zip(P, P[1:]): b.kasten('m_nacht', 0, 0, 0, .1, .1, .1) if False else b.rohr('m_nacht', [(p[0], p[1], ZB + 36), (q[0], q[1], ZB + 36)], 7, 6, (64, 64))
for p in P: b.rohr('m_nacht', [(p[0], p[1], ZB), (p[0], p[1], ZB + 36)], 6, 6, (64, 64)); b.dreh('l_rot', [(0, 0)], 3) if False else None
b.box(-154, -RI + 10, ZB, 154, -RI + 26 + 4, ZB + 40, 'x_clip')
for x in (-166, 166): rl.hund(b, x * .72, -RK + 74, ZB, 180, .8)
# ---- floor: the circle round the altar, channels of light
b.dreh('m_nacht', [(330, 0)], 3) if False else None
b.prisma([(236 * math.cos(math.radians(a)), 236 * math.sin(math.radians(a))) for a in np.arange(11.25, 371, 22.5)], U2, U2 + 10, 'm_nacht', o=('f_kreis', 480, 480, 240, 240))
b.prisma([(150 * math.cos(math.radians(a)), 150 * math.sin(math.radians(a))) for a in np.arange(11.25, 371, 22.5)], U2 + 10, U2 + 22, 'm_nacht', o='f_sith')
for w in (0, 45, 135, 180): p, q = drall(w, 246, U2 + .6), drall(w, 900, U2 + .6); n9 = drall(w + 90, 4); b.quad('m_glyph_tot', (p[0] - n9[0] * 2.4, p[1] - n9[1] * 2.4, p[2]), (p[0] + n9[0] * -0 + n9[0] * 2.4, p[1] + n9[1] * 2.4, p[2]), (q[0] + n9[0] * 2.4, q[1] + n9[1] * 2.4, q[2]), (q[0] - n9[0] * 2.4, q[1] - n9[1] * 2.4, q[2]), fein=88) if False else b.quad('l_rot', (q[0] - n9[0] * .4, q[1] - n9[1] * .4, q[2]), (p[0] - n9[0] * .4, p[1] - n9[1] * .4, p[2]), (p[0] + n9[0] * .4, p[1] + n9[1] * .4, p[2]), (q[0] + n9[0] * .4, q[1] + n9[1] * .4, q[2]), fein=300)
# ---- the altar: round stone, red cuts, a bowl of claws for one crystal
b.gruppe = 'altar'; ZA = U2 + 22
with b.an(0, 0, ZA):
    b.dreh('m_nacht', [(84, 0), (86, 6), (72, 14), (58, 22), (56, 34), (70, 44), (76, 50), (76, 58), (66, 62), (0, 62)], 32, (128, 128)); b.dreh('m_glyph', [(76.5, 50), (76.5, 58)], 32, (128, 8)); b.dreh('l_rot', [(56.6, 27), (56.6, 29)], 32); clip(b, -54, -54, 0, 54, 54, 62); clip(b, -72, -26, 0, 72, 26, 62); clip(b, -26, -72, 0, 26, 72, 62)
    b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((0, 0, 62.6)); [b.tri('f_kreis', ((0, 0, 0), (66 * math.cos(a), 66 * math.sin(a), 0), (66 * math.cos(a + .19635), 66 * math.sin(a + .19635), 0)), ((.5, .5), (.5 + .5 * math.cos(a), .5 - .5 * math.sin(a)), (.5 + .5 * math.cos(a + .19635), .5 - .5 * math.sin(a + .19635)))) for a in np.arange(32) * .19635]; b.M.pop()
    for k in range(6): a = 60 * k + 30; b.rohr('m_gold', [drall(a, 24, 62), drall(a, 26, 72), drall(a, 18, 84), drall(a, 8, 88)], [3.4, 2.8, 2, .3], 7, (24, 24))
    for k, a in enumerate((15, 75, 165, 195, 285, 345)): [rl.dolch, rl.kelch, rl.schriftrolle, rl.amulett, rl.kelch, rl.dolch][k](b, *drall(a, 50, 63), *(() if k in (1, 4) else (a + 90,)))
    for k in range(4): 
        with b.an(*drall(45 + 90 * k, 128), 45 + 90 * k + 90): rl.kerzen(b, 0, 0, 0, 9, 17, 20 + k, 60)
KRI = [(0, 'x_kristall', 'm_kyberblau', 'blau'), (1, 'x_blutkristall', 'm_blut', 'rot')]
for _, nm, sh, f in KRI:
    with gruppe(nm + '@' + nm): funk(nm, False, (0, 0, ZA + 80)); b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((0, 0, ZA + 72)); b.dreh(sh, [(0, 0), (6, 7), (5.4, 27), (0, 38)], 6, (32, 32), False); b.M.pop(); schein(0, 0, ZA + 92, 54, f)
# ---- THE GREAT HOLOCRON. Steps of black stone, then the frame, then the tip. It hangs from chains as thick as a man, but they are slack.
b.gruppe = 'pyramide'
STUF = [(ZD, 640, 640, 60), (ZD - 60, 600, 560, 90), (ZD - 150, 520, 480, 90), (ZD - 240, 446, 412, 90)]
for z, r0, r1, h in STUF:      # r0 above, r1 below
    for j in range(4):
        with b.an(0, 0, 0, 90 * j): b.quad('w_stufe', (-r1, -r1, z - h), (r1, -r1, z - h), (r0, -r0, z), (-r0, -r0, z), (0, 0, round(r0 / 170) or 1, 1), fein=150); b.quad('m_nacht', (-r1, -r1, z - h), (-r1 + 60, -r1 + 60, z - h), (r1 - 60, -r1 + 60, z - h), (r1, -r1, z - h), fein=150, gr=(192, 192)); b.kasten('m_gold', -r1, -r1 - 3, z - h - 3, r1, -r1 + 4, z - h + 5, 1); b.quad('m_nacht', (-r1 + 60, -r1 + 60, z - h), (r1 - 60, -r1 + 60, z - h), (r1 - 60, -r1 + 60, z - h + 1), (-r1 + 60, -r1 + 60, z - h + 1), fein=300)
Z0, Z1, B0 = ZD - 330, -1252, 392; ZT = -1040       # glass from Z0 (half width B0) to the tip; below ZT the tip that comes down
br = lambda z: B0 * (z - Z1) / (Z0 - Z1)
pf = lambda u, z, o=0: (u * br(z), -br(z) - o * .92, z - o * .39)     # point on the south pane: u -1..1
b.quad('m_nacht', (-B0 - 20, B0 + 20, Z0), (B0 + 20, B0 + 20, Z0), (B0 + 20, -B0 - 20, Z0), (-B0 - 20, -B0 - 20, Z0), fein=150)
def scheibe(sh, za, zb, n=4):
    for i in range(n):
        z1, z0 = za + (zb - za) * i / n, za + (zb - za) * (i + 1) / n; t = lambda u, z: (.5 + u * br(z) / B0 * .5, (Z0 - z) / (Z0 - Z1)); q = [pf(-1, z0), pf(1, z0), pf(1, z1), pf(-1, z1)]; T = [t(-1, z0), t(1, z0), t(1, z1), t(-1, z1)]
        b.tri(sh, (q[0], q[1], q[2]), (T[0], T[1], T[2]), None, 220); b.tri(sh, (q[0], q[2], q[3]), (T[0], T[2], T[3]), None, 220)
def rippe(p, q, r, sh='m_nacht'): b.rohr(sh, [p, q], r, 6, (96, 96), True)
for teil, za, zb in (('koerper', Z0, ZT), ('spitze', ZT, Z1 + .01)):
    for wach in (0, 1):
        nm = f'x_{teil}{wach}'
        with gruppe(nm + '@' + nm):
            if teil == 'koerper' or wach is None: funk(nm, not wach, (0, 0, Z0 - 60))
            else: funk(nm, not wach, (0, 0, ZT - 40))
            for j in range(4):
                with b.an(0, 0, 0, 90 * j): scheibe('s_glas_wach' if wach else 's_glas', za, zb)
for j in range(4):       # frame and signs on the panes
    with b.an(0, 0, 0, 90 * j):
        rippe(pf(-1, Z0), pf(-1, ZT), 19); rippe(pf(-1, Z0, 3), pf(-1, ZT, 3), 7, 'm_gold'); rippe(pf(-1, Z0), pf(1, Z0), 21); rippe(pf(-1, Z0 - 26, 8), pf(1, Z0 - 26, 8), 4, 'm_gold'); rippe(pf(-1, ZT + 4), pf(1, ZT + 4), 12)
        # big triangle, tip down like the whole; three small ones at the corners
        D = [pf(-.62, Z0 - 90, 5), pf(.62, Z0 - 90, 5), pf(0, ZT + 90, 5)]
        for p, q in zip(D, D[1:] + D[:1]): rippe(p, q, 8, 'm_nacht')
        M_ = sum(np.array(p) for p in D) / 3; I_ = [tuple(M_ + (np.array(p) - M_) * .55) for p in D]
        for p, q in zip(I_, I_[1:] + I_[:1]): rippe(p, q, 5, 'm_gold')
        for p in I_: rippe(p, tuple(M_ + (np.array(p) - M_) * .98), 4, 'm_gold')
        for u in (-.84, .84):
            k = [pf(u - .10, Z0 - 40, 4), pf(u + .10, Z0 - 40, 4), pf(u, Z0 - 120, 4)]; [rippe(p, q, 4.4, 'm_gold') for p, q in zip(k, k[1:] + k[:1])]
with gruppe('x_spitze@x_spitze'):     # the tip: frame, comes down by itself (both glass tips go with it, the game moves them)
    with b.ent(classname='func_door', targetname='x_spitze', angle=-2, lip=-90, speed=26, wait=-1, soundset='huge_door'): b.box(-3, -3, ZT - 60, 3, 3, ZT - 54, 'x_nichts')
    for j in range(4):
        with b.an(0, 0, 0, 90 * j): rippe(pf(-1, ZT - 8), pf(-1, Z1 + 10), 9); rippe(pf(-1, ZT - 8), pf(1, ZT - 8), 11); rippe(pf(-1, ZT - 8, 6), pf(1, ZT - 8, 6), 4, 'm_gold')
with gruppe('x_kern@x_kern'):     # what one sees in the gap when it opens: a core
    funk('x_kern', False, (0, 0, ZT))
    b.quad('s_kern', (-90, -90, ZT - 20), (90, -90, ZT - 20), (90, 90, ZT - 20), (-90, 90, ZT - 20), (0, 0, 1, 1), fein=999); [b.quad('s_kern', (-110 * math.cos(a), -110 * math.sin(a), ZT - 150), (110 * math.cos(a), 110 * math.sin(a), ZT - 150), (110 * math.cos(a), 110 * math.sin(a), ZT + 70), (-110 * math.cos(a), -110 * math.sin(a), ZT + 70), (0, 0, 1, 1), fein=999) for a in (0, 1.047, 2.094)]
    schein(0, 0, Z1, 210); rl.strahl_ = None; strahl(b, (0, 0, Z1), 10, (0, 0, ZA + 60), 40, 'x_strahl_rot', 3)
b.gruppe = 'pyramide'
for j in range(4):     # chains from the pylons
    for s in (-1, 1): w = 45 + 90 * j + 9 * s; p, q = drall(w, 720, ZD - 40), drall(45 + 90 * j + 2 * s, 560, ZD - 230); b.rohr('m_rost', [p, tuple((np.array(p) + q) / 2 - (0, 0, 60)), q], 9, 6, (48, 48))
# ---- light: cold and even from high up, so that every relic has an edge; one pool of warm light per aisle; the red belongs to the thing above
for w in range(0, 360, 45): x, y, _ = drall(w + 22, 640); b.licht((x, y, U2 + 330), 520, (.66, .70, 1), S_RUHE); x, y, _ = drall(w, 330); b.licht((x, y, U2 + 260), 300, (.80, .76, 1), S_RUHE)
for w in range(0, 360, 60): x, y, _ = drall(w + 10, 700); b.licht((x, y, ZD - 380), 620, (.50, .54, .95), S_RUHE)
for w in range(0, 360, 90): x, y, _ = drall(w + 45, 520); b.licht((x, y, -1010), 330, (1, .60, .36)); x, y, _ = drall(w, 560); b.licht((x, y, -820), 420, (1, .5, .28))     # the great one always has a little light of its own
for w in range(0, 360, 90): x, y, _ = drall(w, 560); b.licht((x, y, -760), 900, ROT, S_KERN); x, y, _ = drall(w + 45, 360); b.licht((x, y, -1200), 700, (1, .24, .09), S_KERN)
b.licht((0, 0, ZA + 150), 260, (1, .46, .26)); b.licht((0, 0, Z1 - 30), 800, (1, .26, .1), S_KERN)
b.licht((0, -RK + 80, ZB + 150), 130, (1, .5, .4)); b.licht((0, RK - 90, U2 + 130), 160, STAUB)
b.M.pop()
