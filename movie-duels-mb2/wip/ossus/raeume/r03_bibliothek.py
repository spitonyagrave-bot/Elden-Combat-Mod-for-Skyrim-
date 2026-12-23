# 03 DIE BIBLIOTHEK: round hall under the broken dome, gallery z 0 between the hole (apothem 440) and the shelves (640).
# The knot of the level. Look down: far below, in amber light, the crown of a tree. One sees it now and reaches it last.
b.gruppe = 'bibliothek'; RI, RA = 440, 640
if not START: START = (0, -540, 40)
TUERO = {12: 72, 8: 64, 0: 64, 4: 72}   # south portal, west reading room, east forge, north seal
ringboden(RI, RA + 24, -24, 0, 'f_fliesen', innen='m_sand')
for i in range(16):
    with seite16(i):
        q = (RA + 24) * math.tan(math.pi / 16); x = RA * math.tan(math.pi / 16); w = TUERO.get(i); loch = [(-w, 0, w, 160)] if w else []
        b.wand('y', RA, RA + 24, -q, q, 0, 306, 'x_caulk', loch, s='w_lese', n='m_sand', w='m_sand', e='m_sand', u='m_sand', o='m_sand')
        if not w and i not in (11,): b.kasten('w_regal', -x + 26, RA - 14, 8, x - 26, RA + 1, 264, 1, gr=(288, 288), flaechen={'s': ('w_regal', (i * .37 % 1, 0, i * .37 % 1 + .72, .89))}); b.box(-x + 26, RA - 14, 0, x - 26, RA, 264, 'x_clip')
        if w: b.kasten('w_fries', -w - 20, RA - 16, 160, w + 20, RA + 2, 208, 5, gr=(256, 48)); [b.kasten('m_sand', s * (w + 9) - 11, RA - 15, 0, s * (w + 9) + 11, RA + 2, 160, 4) for s in (-1, 1)]; [b.box(min(s * w, s * (w + 20)), RA - 15, 0, max(s * w, s * (w + 20)), RA, 160, 'x_clip') for s in (-1, 1)]
        # pilasters carry the upper ring
        b.kasten('w_lese', x - 24, RA - 40, 0, x + 24, RA + 6, 306, 8, gr=(200, 384)); b.box(x - 20, RA - 36, 0, x + 20, RA, 306, 'x_clip'); b.kasten('m_dunkel', x - 26, RA - 43, 262, x + 26, RA - 36, 270, 0)
        b.kasten('w_fries', -x, RA - 34, 270, x, RA + 2, 330, 6, gr=(256, 60))
        b.kasten('w_regal', -x + 26, RA - 8, 372, x - 26, RA + 1, 560, 1, gr=(288, 288)) if i not in (10, 11, 12, 13, 5) else None
        # broken balustrade
        xi = RI * math.tan(math.pi / 16)
        if i not in (12, 6, 15): b.kasten('m_sand', -xi + 8, RI + 3, 34, xi - 8, RI + 19, 44, 3); [b.dreh('m_sand', [(0, 0)], 3) if False else b.kasten('m_sand', k - 4, RI + 7, 0, k + 4, RI + 15, 36, 1.5) for k in range(int(-xi) + 16, int(xi) - 8, 24)]
        else: [b.kasten('m_sand', k - 4, RI + 7, 0, k + 4, RI + 15, 12 + (k * 7 % 17), 1.5) for k in range(int(-xi) + 16, int(xi) - 8, 24)]
        b.kasten('m_sand', xi - 12, RI + 1, 0, xi + 12, RI + 24, 56, 4); b.box(-xi, RI + 3, 0, xi, RI + 19, 46 if i not in (12, 6, 15) else 24, 'x_clip'); b.kasten('w_fries', -xi, RI - 4, -58, xi, RI + 4, -2, 3, gr=(256, 56))
# upper ring, out of reach, broken in the south where the dome came down
b.gruppe = 'oben'
I, A = ring(560), ring(RA)
for i in range(16):
    if i in (10, 11, 12, 13): continue
    j = (i - 1) % 16; b.prisma([I[j], A[j], A[i], I[i]], 330, 344, 'm_sand', o='f_fliesen', u='c_kassette')
b.gruppe = 'bibliothek'
# the shaft: old foundation, rock, roots, all the way down to the roof of the chamber
for i in range(16):
    with seite16(i): q = (RI + 24) * math.tan(math.pi / 16); b.box(-q, RI, H_KAMMER, q, RI + 24, -24, 'x_caulk', False, s='fels_wurzel')
for k in range(30):
    a = k * 2.4; r = RI - 6 - (k * 5 % 9); z = -20 - (k * 37 % 60); ranke(b, r * math.cos(a), r * math.sin(a), z, z - 190 - (k * 53 % 170), 6 + k % 5, 50, k + 3)
for k, (a, l) in enumerate(((205, 1), (260, .7), (330, 1), (20, .8), (75, 1), (140, .8))):    # thick ones climb over the edge on to the gallery
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); P = [(430, -330), (420, -190), (432, -60), (448, 24), (486, 40), (530 + 50 * l, 16), (590 + 40 * l, 34), (628, 130 * l + 40), (634, 240 * l)]
    wurzel(b, [(r * c - (10 * math.sin(j * 2 + k)) * s, r * s + 10 * math.sin(j * 2 + k) * c, z) for j, (r, z) in enumerate(P)], 20, 5, 9)
    with b.an(0, 0, 0, a): b.box(440, -34, 0, 622, 34, 14, 'x_clip'); b.box(440, -12, 14, 560, 12, 29, 'x_clip')   # a step up and over, for guards too
# what fell from the roof
truemmer(b, 330 * 1.62, -380 * .62, 0, 6, 46, 24, 12); truemmer(b, -250, -500, 0, 7, 44, 22, 13); truemmer(b, 130, 560, 0, 4, 34, 18, 14); asche(b, -300, -470, 0, 110, 70, 10, 30); asche(b, 440, 340, 0, 120, 60, 9, 40); asche(b, -330, 460, 0, 90, 70, 8, -50)
with b.an(384, -400, 0, 44): b.kasten('c_kassette', -80, -46, 0, 80, 46, 26, 5, gr=(128, 128)); b.box(-76, -42, 0, 76, 42, 26, 'x_clip')
# reading desks at the edge: open books, one lamp somebody left burning
for a, voll in ((160, 1), (200, 0), (40, 1), (112, 0), (68, 1)):
    with b.an(588 * math.cos(math.radians(a)), 588 * math.sin(math.radians(a)), 0, a + 90):
        b.kasten('m_russ' if not voll else 'm_leder', -40, -16, 34, 40, 16, 39, 1.5); [b.kasten('m_russ', s * 32 - 4, -13, 0, s * 32 + 4, 13, 34, 1) for s in (-1, 1)]; clip(b, -40, -16, 0, 40, 16, 39)
        [b.kasten('m_stoff' if k % 2 else 'm_leder', -30 + 17 * k, -8, 39, -17 + 17 * k, 6, 42 + k % 3, .5) for k in range(4 if voll else 1)]
laterne(b, 500, 356, 0, 130); laterne(b, -540, 230, 0, 120); kiste(b, 566, 246, 0, 20, 40); kiste(b, -470, 380, 0, 40); kiste_lang(b, -420, 440, 0, 130)
# rope and winch of the plunderers: they wanted to go straight down, and somebody did not come up again
with b.an(-300, 396, 0, 127): b.rohr('m_dunkel', [(-30, 0, 0), (0, -30, 92)], 4, 6); b.rohr('m_dunkel', [(30, 0, 0), (0, -30, 92)], 4, 6); b.rohr('m_dunkel', [(0, 50, 0), (0, -30, 92)], 3, 6); b.dreh('m_stahl', [(0, 84), (9, 86), (9, 98), (0, 100)], 10); b.rohr('m_kabel', [(0, -30, 88), (0, -34, -40), (4, -36, -190)], 1.2, 5); b.kasten('m_rot', -2, -40, -196, 10, -32, -190, 1)
# light: a slanted shaft of sun from the broken side, the glow from below
strahl(b, (-250, -420, 800), 120, (130, 330, 4), 190, 'x_strahl_warm', 4); strahl(b, (-120, -330, 760), 80, (90, 90, -520), 200, 'x_strahl_warm', 3)
quell((-250, -480, 900), (190, 480, 0), 2600, SONNE, 260); b.licht((0, 0, 520), 420, TAG); b.licht((0, 0, 200), 260, TAG); b.licht((0, 0, -180), 320, (1, .66, .3)); b.licht((0, -470, 150), 110, WARM); b.licht((0, 560, 190), 120, KALT); b.licht((-470, -300, 160), 90, WARM); b.licht((470, 300, 160), 90, WARM); b.licht((430, -350, 160), 90, WARM)
b.quad('x_asche', (-420, 0, -40), (420, 0, -40), (420, 0, 460), (-420, 0, 460), (0, 0, 4, 2.4), fein=999); b.quad('x_asche', (0, -420, -40), (0, 420, -40), (0, 420, 460), (0, -420, 460), (0, 0, 4, 2.4), fein=999)
# the sealed door in the north: a slab with two empty eyes, one for each seal
with b.ent(classname='func_door', targetname='x_tor', angle=-1, lip=6, speed=36, wait=-1, spawnflags=0, soundset='huge_door'): b.box(-72, 642, 0, 72, 660, 160, 'm_russ', s=('w_fries', 144, 160), n=('w_fries', 144, 160))
for s, n in ((-1, 'x_siegel0'), (1, 'x_siegel1')):
    b.gruppe = 'bibliothek'
    with b.an(s * 104, 622, 96): b.kasten('m_bronze', -13, -4, -13, 13, 4, 13, 3); b.kasten('m_schwarz', -7, -6, -7, 7, 0, 7, 2)
    b.licht((s * 104, 600, 96), 90, FARBEN['blau' if s < 0 else 'orange'], 41 if s < 0 else 42)
    with b.ent(classname='func_usable', targetname=n, spawnflags=1): b.box(s * 104 - 6, 612, 90, s * 104 + 6, 618, 102, 'l_blau' if s < 0 else 'l_orange')
b.gruppe = 'bibliothek'
