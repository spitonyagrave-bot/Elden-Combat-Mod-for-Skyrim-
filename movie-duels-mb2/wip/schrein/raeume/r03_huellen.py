# 03 DIE HALLE DER HÜLLEN: x -300..300, y 236..900, z -910..-590. Robes with masks stand in two rows, nobody in them. Mostly.
# Alone here: they turn their masks when you do not look (x_huelle0..5). At the gate somebody lies who learned the rule too late.
b.gruppe = 'huellen'
if not START: START = (0, 280, U1 + 40)
oeffnung('r03', 'r04', -348, 500, U1, -324, 640, U1 + 170); oeffnung('r03', 'r05', 324, 500, U1, 348, 640, U1 + 170); oeffnung('r03', 'r06', -80, 924, U1, 80, 948, U1 + 190)
huelle(-72, 212, 72, 236, U1, U1 + 176, 'f_sith', 'm_nacht', 'w_grab', loch={'s': [(-72, U1, 72, U1 + 176)], 'n': [(-72, U1, 72, U1 + 176)]}, d=.01) if False else None
b.box(-96, 212, U1 - 24, 96, 236, U1, 'x_caulk', False, o='f_sith'); b.box(-96, 212, U1 + 176, 96, 236, U1 + 200, 'x_caulk', False, u='m_nacht'); [b.box(min(s * 72, s * 96), 212, U1, max(s * 72, s * 96), 236, U1 + 176, 'w_grab', False) for s in (-1, 1)]
huelle(-300, 260, 300, 900, U1, U1 + 320, 'f_sith', 'w_grab', 'w_sith', loch={'s': [(-72, U1, 72, U1 + 176)], 'w': [(500, U1, 640, U1 + 170)], 'e': [(500, U1, 640, U1 + 170)], 'n': [(-80, U1, 80, U1 + 190)]})
for s in (-1, 1):
    for y in (276, 482, 658, 884): b.prisma([(s * 300, y - 16), (s * 250, y - 14), (s * 250, y + 14), (s * 300, y + 16)][::(1 if s > 0 else -1)][::-1], U1, U1 + 320, 'w_grab', zo=None) if False else (b.kasten('m_nacht', min(s * 256, s * 304), y - 16, U1, max(s * 256, s * 304), y + 16, U1 + 320, 5, gr=(192, 192)), b.box(min(s * 260, s * 300), y - 14, U1, max(s * 260, s * 300), y + 14, U1 + 320, 'x_clip'), b.quad('m_glyph', *[(s * 255.4, yy, zz) for yy, zz in ((y - 7 * -s, U1 + 40), (y + 7 * -s, U1 + 40), (y + 7 * -s, U1 + 220), (y - 7 * -s, U1 + 220))][::1], (0, 0, 1, 1), fein=60) if False else None)
for y in (330, 430, 720, 820): b.kasten('m_nacht', -304, y - 9, U1 + 290, 304, y + 9, U1 + 322, 4, gr=(192, 192))
HU = [(-196, 340), (196, 340), (-196, 430), (196, 430), (-196, 720), (196, 720), (-196, 810), (196, 810)]
for k, (x, y) in enumerate(HU):   # every second one turns
    w = 90 if x < 0 else -90
    b.kasten('m_nacht', x - 30, y - 30, U1, x + 30, y + 30, U1 + 10, 3); b.box(x - 28, y - 28, U1, x + 28, y + 28, U1 + 10, 'm_nacht'); b.licht((x * .62, y, U1 + 120), 46, ROT if k % 3 else KALT)
    with gruppe('x_huelle%d@x_huelle%d' % (k, k)):
        with b.ent(classname='func_rotating' if False else 'func_static', targetname='x_huelle%d' % k): b.box(x - 1, y - 1, U1 + 10, x + 1, y + 1, U1 + 12, 'x_nichts'); b.box(x - 1, y - 1, U1 + 10, x + 1, y + 1, U1 + 12, 'x_origin')
        rl.huelle_robe(b, x, y, U1 + 10, w, k, True, 1.04, True, 'm_robe' if k % 3 else 'm_blutstoff', False)
    clip(b, x - 13, y - 13, U1 + 10, x + 13, y + 13, U1 + 80)
b.licht((0, 300, U1 + 250), 130, (1, .5, .4)); b.licht((0, 570, U1 + 270), 230, (.8, .72, .9)); b.licht((0, 850, U1 + 240), 150, ROT)
for s in (-1, 1): feuerschale(b, s * 120, 880, U1, 150, 14); feuerschale(b, s * 110, 276, U1, 100, 12)
# the gate: two slots for the seals, a slab that goes up
with b.an(0, 912, U1): 
    for s in (-1, 1): b.kasten('m_nacht', s * 96 - 18, -26, 0, s * 96 + 18, 14, 230, 6, gr=(192, 192)); b.box(s * 96 - 16, -24, 0, s * 96 + 16, 12, 230, 'x_clip')
    b.kasten('m_nacht', -120, -28, 190, 120, 14, 250, 7, gr=(192, 192)); b.quad('m_glyph', (-100, -28.6, 204), (100, -28.6, 204), (100, -28.6, 229), (-100, -28.6, 229), (0, 0, 1, 1), fein=60)
    for k, s in enumerate((-1, 1)):
        with b.an(s * 96, -28, 84): rl.keil(b, 'm_gold', [(-13, -10), (0, 14), (13, -10)][::-1], -2, 1, 1); rl.keil(b, 'm_schwarz', [(-7, -6), (0, 8), (7, -6)][::-1], -3, 0)
        with gruppe('x_siegel%d@x_siegel%d' % (k, k)):
            with b.an(s * 96, -28, 84): funk('x_siegel%d' % k, False, (0, -6, 0)); rl.keil(b, 'l_rot', [(-6, -5), (0, 7), (6, -5)][::-1], -4, 0); b.quad('h_rot', (-40, -6, -40), (40, -6, -40), (40, -6, 40), (-40, -6, 40), (0, 0, 1, 1), fein=999)
with b.ent(classname='func_door', targetname='x_tor', angle=-1, lip=6, speed=46, wait=-1, soundset='huge_door'): b.box(-80, 902, U1, 80, 922, U1 + 190, 'm_nacht', s=('w_sith', 160, 190), n=('w_sith', 160, 190))
# the explorer: an archivist in grey. He held a lamp. Around him the robes stand closer than they should.
with b.an(-60, 800, U1, 35):
    rl.schaedel(b, 0, 0, 0, 0, .01, False) if False else None
    b.kasten('m_leder', -30, -11, 0, 12, 11, 9, 4); b.rohr('m_leder', [(-8, 8, 6), (6, 24, 4), (24, 30, 3)], [5, 4, 3], 8); b.rohr('m_leder', [(-26, -5, 5), (-46, -10, 4), (-66, -6, 4)], [7, 6, 5], 8); b.rohr('m_leder', [(-26, 6, 5), (-44, 14, 5), (-60, 26, 4)], [7, 6, 5], 8); rl.kugel(b, 'm_knochen', 22, 0, 8, 7.4, 10); rl.buch(b, 40, 26, 0, 30, True)
    b.kasten('l_blau', 44, -12, 0, 50, -6, 8, 1); schein(47, -9, 6, 26, 'blau'); b.licht((47, -9, 26), 45, BLAU)
