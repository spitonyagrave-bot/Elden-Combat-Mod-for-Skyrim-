# 08 DER RÜCKWEG: north out of the shrine, y 3484..5400, up again. The old water way of the first temple: earth, roots, brick. Three wait here for whoever took something.
# Alone here: daylight, small and far away at the end, the whole time.
b.gruppe = 'rueckweg'
if not START: START = (0, 3520, U2 + 40)
UO = -1240
def rohrgang(x0, x1, y0, y1, z, h, w='w_alt', f='m_erde'):
    b.box(x0 - 24, y0, z - 24, x1 + 24, y1, z, 'x_caulk', False, o=f); b.box(x0 - 24, y0, z + h, x1 + 24, y1, z + h + 24, 'x_caulk', False, u=w); b.box(x0 - 24, y0, z, x0, y1, z + h, 'x_caulk', False, e=w); b.box(x1, y0, z, x1 + 24, y1, z + h, 'x_caulk', False, w=w)
rohrgang(-80, 80, 3484, 3776, U2, 190)
huelle(-240, 3800, 240, 4240, U2, U2 + 300, 'm_erde', 'w_alt', 'w_alt', loch={'s': [(-80, U2, 80, U2 + 190)], 'n': [(-80, U2, 80, U2 + 190)]})
n = 52; y0, y1 = 4264, 4760
for s in (-1, 1): b.box(min(s * 80, s * 104), 4264, U2 - 24, max(s * 80, s * 104), 4776, UO + 214, 'x_caulk', False, w='w_alt' if s > 0 else 'x_caulk', e='w_alt' if s < 0 else 'x_caulk')
b.prisma([(-80, y0), (80, y0), (80, y1), (-80, y1)], U2 + 190, UO + 214, 'x_caulk', u='w_alt', detail=False, zu=lambda p: U2 + 190 + (p[1] - y0) / (y1 - y0) * (UO - U2)); b.prisma([(-80, y0), (80, y0), (80, y1), (-80, y1)], U2 - 24, UO, 'x_caulk', detail=False, zo=lambda p: U2 - 12 + (p[1] - y0) / (y1 - y0) * (UO - U2))
b.box(-80, y1, UO - 24, 80, 4776, UO, 'x_caulk', False, o='m_erde'); b.box(-80, y1, UO + 190, 80, 4776, UO + 214, 'x_caulk', False, u='w_alt')
for i in range(n): z = U2 + (UO - U2) * (i + 1) / n; y = y0 + (y1 - y0) * i / n; b.box(-80, y, z - 22, 80, y + (y1 - y0) / n, z, 'm_alt')
huelle(-280, 4800, 280, 5400, UO, UO + 340, 'm_erde', 'fels', 'w_alt', n='fels', loch={'s': [(-80, UO, 80, UO + 190)]})
# first chamber: a cistern with columns, dry
for x in (-130, 130):
    for y in (3910, 4130): saeule(b, x, y, U2, 300, 24, 170 if (x, y) == (130, 4130) else None, 'm_alt')
truemmer(b, 170, 4180, U2, 8, 60, 26, 51); truemmer(b, -190, 3860, U2, 5, 40, 20, 52)
rl.huelle_robe(b, -205, 4020, U2, 90, 6, False, .9, False); rl.kerzen(b, 200, 3850, U2, 6, 14, 3, 80); rl.kerzen(b, -200, 4200, U2, 7, 14, 4, 80)
b.licht((0, 4020, U2 + 230), 330, (.8, .8, .9)); b.licht((0, 3640, U2 + 130), 170, STAUB, S_AUS); b.licht((0, 4470, U2 + 270), 260, STAUB); b.licht((0, 4720, UO + 140), 230, STAUB)
# second chamber: roots of the garden, light falls in; behind the grille the stair to the garden
def wurz(P, r0, r1): m = len(P); b.rohr('m_leder', P, [r0 + (r1 - r0) * i / (m - 1) for i in range(m)], 8, (96, 96))
for k in range(16):
    x = R.uniform(-260, 260); y = R.uniform(4860, 5380); z = UO + 344; P_ = [(x, y, z)]
    for j in range(5): x += R.uniform(-26, 26); y += R.uniform(-26, 26); z -= R.uniform(20, 52); P_.append((x, y, z))
    wurz(P_, 8, 1.4)
for s in (-1, 1): wurz([(s * 276, 5000, UO + 330), (s * 250, 5060, UO + 190), (s * 266, 5130, UO + 80), (s * 220, 5200, UO + 6)], 20, 8); felsen(s * 270, 5330, UO + 30, 84, 160 + s, 'fels'); felsen(s * 190, 5392, UO + 120, 80, 170 + s, 'fels')
with b.an(0, 5400, UO):
    for s in (-1, 1): b.kasten('m_alt', s * 76 - 14, -26, 0, s * 76 + 14, 4, 176, 4); b.box(s * 76 - 12, -24, 0, s * 76 + 12, 0, 176, 'x_clip')
    b.kasten('m_alt', -100, -28, 170, 100, 4, 200, 5); b.quad('l_weiss', (-62, -3, 60), (62, -3, 60), (62, -3, 170), (-62, -3, 170), fein=999); b.quad('m_alt', (-62, -3.2, 0), (62, -3.2, 0), (62, -3.2, 60), (-62, -3.2, 60), fein=99)
    for i in range(4): b.kasten('m_alt', -62, -20 + 5 * i, 14 * i, 62, 0, 14 * i + 14, 1)
    for x in (-48, -24, 0, 24, 48): b.rohr('m_rost', [(x, -22, 0), (x, -22, 172)], 2.2, 6, (16, 16))
    for z in (50, 110): b.rohr('m_rost', [(-62, -22, z), (62, -22, z)], 2.2, 6, (16, 16))
    b.box(-62, -24, 0, 62, 0, 172, 'x_clip'); b.quad('h_weiss', (-150, -30, 0), (150, -30, 0), (150, -30, 240), (-150, -30, 240), (0, 0, 1, 1), fein=999)
b.licht((0, 5330, UO + 120), 420, (.92, .96, 1)); b.licht((0, 5060, UO + 240), 200, (.86, .92, 1)); strahl(b, (0, 5394, UO + 170), 30, (0, 5080, UO + 10), 110, 'x_strahl_warm', 3)
truemmer(b, -150, 4960, UO, 7, 70, 26, 53); truemmer(b, 170, 5150, UO, 6, 60, 24, 54); rl.schaedel(b, 200, 4880, UO, 30, 1.2)
