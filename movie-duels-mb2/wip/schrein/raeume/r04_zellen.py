# 04 DIE ZELLEN: x -1024..-372, y 330..810, z -910..-670, west. Blue fields that breathe. The Jedi built these into the old walls, to keep things in.
# Alone here: one mask behind the glass that does what you do (the game puts it there). The seal lies in the open middle.
b.gruppe = 'zellen'
if not START: START = (-420, 570, U1 + 40)
huelle(-348, 500, -324, 640, U1, U1 + 170, 'f_sith', 'm_nacht', 'w_grab', loch={'w': [(500, U1, 640, U1 + 170)], 'e': [(500, U1, 640, U1 + 170)]}, d=.5) if False else None
def gang(x0, x1):
    b.box(x0, 476, U1 - 24, x1, 664, U1, 'x_caulk', False, o='f_sith'); b.box(x0, 476, U1 + 170, x1, 664, U1 + 194, 'x_caulk', False, u='m_nacht'); b.box(x0, 476, U1, x1, 500, U1 + 170, 'w_grab', False); b.box(x0, 640, U1, x1, 664, U1 + 170, 'w_grab', False)
gang(-348, -324)
huelle(-1024, 420, -372, 720, U1, U1 + 240, 'f_sith', 'w_grab', 'w_alt', loch={'e': [(500, U1, 640, U1 + 170)], 's': [(-980, U1, -840, U1 + 160), (-790, U1, -650, U1 + 160), (-600, U1, -460, U1 + 160)], 'n': [(-980, U1, -840, U1 + 160), (-790, U1, -650, U1 + 160), (-600, U1, -460, U1 + 160)]})
for j, y0 in enumerate((272, 744)):     # six cells
    for i, x in enumerate((-910, -720, -530)):
        n = j * 3 + i; y1 = y0 + 124; offen = n in (1,)
        b.box(x - 94, y0, U1 - 24, x + 94, y1, U1, 'x_caulk', False, o='f_sith'); b.box(x - 94, y0, U1 + 160, x + 94, y1, U1 + 184, 'x_caulk', False, u='w_grab'); b.box(x - 94, y0, U1, x - 70, y1, U1 + 160, 'x_caulk', False, e='w_grab'); b.box(x + 70, y0, U1, x + 94, y1, U1 + 160, 'x_caulk', False, w='w_grab')
        yb = y0 if j == 0 else y1; b.box(x - 94, min(yb, yb - 24) if j == 0 else yb, U1 - 24, x + 94, yb if j == 0 else yb + 24, U1 + 184, 'x_caulk', False, n='w_sith' if j == 0 else 'x_caulk', s='w_sith' if j else 'x_caulk')
        F = 408 if j == 0 else 732; s = 1 if j == 0 else -1     # the frame of the field
        with b.an(x, F, U1, 0 if j else 180):
            for q in (-1, 1): b.kasten('m_bronze', q * 72 - 7, -18, 0, q * 72 + 7, 8, 166, 2); b.kasten('l_blau', q * 64 - 1, -14, 12, q * 64 + 1, -8, 150)
            b.kasten('m_bronze', -80, -18, 156, 80, 8, 172, 2); b.kasten('m_bronze', -70, -14, 0, 70, 6, 3, 1)
        nm = 'x_zelle%d' % n
        with b.ent(classname='func_usable', targetname=nm, spawnflags=1 if offen else 0): b.box(x - 70, F - 2, U1, x + 70, F + 2, U1 + 160, 'x_nichts'); b.box(x - 70, F - 2, U1, x + 70, F + 2, U1 + 160, 'x_clip')
        with gruppe(nm + '@' + nm):
            for q in (F - 1, F + 1): p = ((x - 70, q, U1), (x + 70, q, U1), (x + 70, q, U1 + 160), (x - 70, q, U1 + 160)); b.quad('x_feld_blau', *(p if q < F else (p[1], p[0], p[3], p[2])), (0, 0, 2, 2.2), fein=9999)
        if not offen: b.licht((x, F + 34 * s, U1 + 90), 70, BLAU)
        c = y0 + 58
        if n == 0: rl.kristalle(b, x, c, U1, 8, 1.2, 4, 'm_blut', (90, ROT))
        if n == 1: rl.podest(b, x, c, U1, 0, 15, 34, False); rl.schaedel(b, x, c, U1 + 34, 180, .8); b.licht((x, c + 30, U1 + 120), 60, WARM)      # open, empty but for the skull: the wrong place to feel safe
        if n == 2: rl.thron(b, x, c - 10, U1, 180)
        if n == 3: rl.kugel_auge(b, x, c + 6, U1, 26, 0)
        # n == 4 is left free: here stands the one who mirrors you
        if n == 5: [rl.huelle_robe(b, x + d, c + 12 * abs(d) / 30, U1, a, 3 + d % 5, True, .98, True) for d, a in ((-34, 20), (0, 0), (34, -20))]
# the middle: a console of the Jedi, a plinth with the seal
rl.podest(b, -720, 570, U1, 0, 18, 38, False)
with gruppe('x_siegelw@x_siegelw'):
    funk('x_siegelw', True, (-720, 570, U1 + 60))
    with b.an(-720, 570, U1 + 58, 30, 0, 12): rl.keil(b, 'm_gold', [(-12, -9), (0, 13), (12, -9)][::-1], -2, 2, 1); rl.keil(b, 'l_rot', [(-6, -5), (0, 7), (6, -5)][::-1], -3.4, 3.4)
    schein(-720, 570, U1 + 58, 30)
b.licht((-720, 570, U1 + 110), 90, ROT)
with b.an(-990, 570, U1, 90): b.kasten('m_bronze', -60, -14, 0, 60, 18, 34, 3); b.kasten('m_marmor', -64, -18, 34, 64, 20, 40, 2); clip(b, -60, -14, 0, 60, 20, 40); [rl.holocron_jedi(b, q * 38, 2, 40, 5, 20 * q) for q in (-1, 1)]; rl.phiolen(b, 0, 2, 40, 0, 5); b.kasten('l_blau', -50, -18.6, 36, 50, -17.8, 38); b.licht((0, -40, 90), 100, BLAU)
b.licht((-560, 570, U1 + 200), 120, KALT); b.licht((-880, 570, U1 + 200), 120, KALT)
for x in (-625, -815): rl.totem(b, x, 434 if x < -700 else 706, U1, 180 if x < -700 else 0, 120, 4) if False else None
knoch = [(-1010, 440, U1 + 210), (-820, 700, U1 + 215), (-620, 440, U1 + 212), (-400, 700, U1 + 216)]
[rl.knochenkette(b, p, q, 22, 18) for p, q in zip(knoch, knoch[1:])]
