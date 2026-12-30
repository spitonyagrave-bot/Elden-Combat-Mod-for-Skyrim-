# 06 DIE TREPPE ZUM SCHREIN: narrow, low, x -80..80, y 924..1516, z -910..-1180. Nothing to see and nothing to do: the room after it needs a breath before it.
b.gruppe = 'gang'
if not START: START = (0, 980, U1 + 40)
oeffnung('r06', 'r07', -80, 1516, ZB, 80, 1540, ZB + 190)
n = 27; y0, y1 = 990, 1422
for s in (-1, 1): b.box(min(s * 80, s * 104), 924, ZB - 24, max(s * 80, s * 104), 1516, U1 + 214, 'x_caulk', False, w='w_grab' if s > 0 else 'x_caulk', e='w_grab' if s < 0 else 'x_caulk')
b.box(-80, 924, U1 - 24, 80, y0, U1, 'x_caulk', False, o='f_sith'); b.box(-80, 924, U1 + 190, 80, y0, U1 + 214, 'x_caulk', False, u='w_grab'); b.box(-80, y1, ZB - 24, 80, 1516, ZB, 'x_caulk', False, o='f_sith'); b.box(-80, y1, ZB + 190, 80, 1516, U1 + 214, 'x_caulk', False, u='w_grab', s='w_grab')
b.prisma([(-80, y0), (80, y0), (80, y1), (-80, y1)], U1, U1 + 214, 'x_caulk', u='w_grab', detail=False, zu=lambda p: U1 + 190 - (p[1] - y0) / (y1 - y0) * (U1 - ZB))
b.prisma([(-80, y0), (80, y0), (80, y1), (-80, y1)], ZB - 24, U1, 'x_caulk', detail=False, zo=lambda p: U1 - 12 - (p[1] - y0) / (y1 - y0) * (U1 - ZB))
for i in range(n): z = U1 - (U1 - ZB) * (i + 1) / n; y = y0 + (y1 - y0) * i / n; b.box(-80, y, z - 22, 80, y + (y1 - y0) / n, z, 'm_nacht', o='f_sith')
for i in range(6):
    y = 1000 + 84 * i; z = U1 - max(0, min(1, (y - y0) / (y1 - y0))) * (U1 - ZB)
    for s in (-1, 1): b.kasten('m_nacht', min(s * 72, s * 82), y - 8, z, max(s * 72, s * 82), y + 8, z + 190, 2, gr=(192, 192)); b.kasten('l_rot', s * 71.4 - .6, y - 1.4, z + 40, s * 71.4 + .6, y + 1.4, z + 96) if i % 2 else None
    b.licht((0, y, z + 120), 42 + 8 * i, ROT)
