# 5 BESPRECHUNG  x 160..640, y -1600..-1088: one big ceiling light, white strips, red lamps, a hologram of the station
b.gruppe = 'besprechung'
x0, y0, x1, y1, h = 160, -1600, 640, -1088, 256
huelle(x0, y0, x1, y1, 0, h, 'f_auge', 'c_dunkel', 'w_gang_b', w=None, loch={'w': [(-1296, 0, -1168, 128)], 's': [(556, 0, 628, 60)]}) if False else huelle(x0, y0, x1, y1, 0, h, 'f_auge', 'c_dunkel', 'w_gang_b', loch={'w': [(-1296, 0, -1168, 128)], 's': [(556, 0, 628, 60)]})
tuer(148, -1232, 0, 90, 128, 128, 'x_besprechung')
if 'r03' not in da and not START: START = (220, -1232, 40)
cx, cy = 410, -1344
# the big light: a sunk octagon with ribs
O = [(cx + 150 * math.cos(math.radians(22.5 + 45 * i)), cy + 150 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
for i in range(8):
    p, q = O[i], O[(i + 1) % 8]; b.tri('l_weiss', ((cx, cy, h - 10), (*q, h - 10), (*p, h - 10)), ((.5, .5), (1, 0), (0, 0)), fein=999)
    P2, Q2 = [(cx + (v[0] - cx) * 1.16, cy + (v[1] - cy) * 1.16) for v in (p, q)]
    b.quad('m_dunkel', (*p, h - 30), (*P2, h - 30), (*Q2, h - 30), (*q, h - 30)); b.quad('m_kante', (*p, h), (*p, h - 30), (*q, h - 30), (*q, h), gr=(128, 32)); b.quad('m_dunkel', (*Q2, h), (*Q2, h - 30), (*P2, h - 30), (*P2, h))
    b.rohr('m_schwarz', [(cx, cy, h - 16), (*p, h - 16)], 4, 6)
b.dreh_mitte = None
with b.an(cx, cy, 0): b.dreh('m_dunkel', [(0, h - 34), (24, h - 34), (30, h - 24), (30, h - 10)], 16); b.quad('h_weiss', (-230, -230, h - 34), (-230, 230, h - 34), (230, 230, h - 34), (230, -230, h - 34), (0, 0, 1, 1), fein=999)
for i in range(4): a = math.radians(45 + 90 * i); b.licht((cx + 90 * math.cos(a), cy + 90 * math.sin(a), h - 50), 135, WEISS, S_NORM)
b.licht((cx, cy, h - 60), 160, ROT, S_ALARM)
strahl(b, (cx, cy, h - 32), 140, (cx, cy, 8), 230, 'x_strahl', 3)
# table: ring with the projector, hologram of the well above it
with b.an(cx, cy, 0):
    b.dreh('m_schwarz', [(0, 0), (40, 0), (34, 6), (26, 10), (26, 26), (60, 30), (0, 30)], 24); b.dreh('m_dunkel', [(26, 26), (92, 28), (98, 31), (98, 34), (92, 36), (44, 36), (40, 33), (0, 33)], 32, (64, 64)); b.dreh('m_kante_bern', [(98.4, 30.5), (98.4, 34.5)], 32, (128, 4)); b.dreh('l_kalt', [(38, 33.4), (34, 33.8)], 32)
    b.box(-70, -70, 0, 70, 70, 36, 'x_clip'); 
    with b.ent(classname='func_rotating', targetname='x_holo', speed=9, origin='%g %g %g' % (cx, cy, 80), spawnflags=0, model2='models/map_objects/ow_ss/holo_b.md3') if False else b.ent(classname='func_static', targetname='x_holo'): b.box(-1, -1, 34, 1, 1, 35, 'x_nichts')
    b.gruppe = 'holo'
    for z, r in ((46, 30), (62, 30), (78, 30), (94, 26), (106, 18)): b.dreh('x_holo_linie', [(r, z), (r, z + 1.2)], 24)
    b.dreh('x_holo', [(8, 40), (30, 46), (30, 94), (18, 106), (4, 112)], 16, (64, 64)); b.dreh('x_holo_linie', [(4, 40), (4, 124)], 8)
    for i in range(8): a = math.radians(45 * i); b.rohr('x_holo_linie', [(30 * math.cos(a), 30 * math.sin(a), 46), (30 * math.cos(a), 30 * math.sin(a), 94), (18 * math.cos(a), 18 * math.sin(a), 106)], .6, 4)
    with b.an(0, 52, 84): b.dreh('x_holo', [(0, -11), (8, -8), (11, 0), (8, 8), (0, 11)], 14, (32, 32))
    b.rohr('x_holo_linie', [(0, 6, 44), (0, 52, 74)], .7, 4)
    b.quad('h_kalt', (-60, 0, 30), (60, 0, 30), (60, 0, 130), (-60, 0, 130), (0, 0, 1, 1), fein=999); b.gruppe = 'besprechung'
    b.licht((0, 0, 70), 90, (.35, .75, 1))
    for i in range(8):
        a = 22.5 + 45 * i
        if i in (3, 6): continue
        b2 = math.radians(a); stuhl(b, 128 * math.cos(b2), 128 * math.sin(b2), 0, a - 90)
    b.kasten('s_liste', 58, -30, 36, 76, -8, 37, .2, uv=(0, 0, 1, 1)); b.kasten('s_grund', -76, 10, 36, -58, 34, 37, .2, uv=(0, 0, 1, 1)); becher(b, -30, -66, 36); becher(b, 72, 24, 36)
    with b.an(150, -70, 0, 30, 0, 88): b.kasten('m_leder', -11, 0, 0, 11, 4.5, 36, 1.8); b.kasten('m_leder', -11, -16, -4, 11, 5, 0, 1.8)
# strips of light between ribs on all walls
for i, y in enumerate(range(-1560, -1100, 96)):
    for x, s in ((x1, -1), (x0, 1)):
        if s == 1 and -1330 < y < -1130: continue
        b.kasten('w_rippe', min(x, x + s * 14), y - 18, 0, max(x, x + s * 14), y + 18, h, 3, gr=(64, 256)); b.quad('l_weiss', *[(x + s * 14.4, y + k * s * -3, z) for k, z in ((-1, 60), (1, 60), (1, 190), (-1, 190))]); b.licht((x + s * 40, y, 130), 46, KALT)
        b.quad('h_weiss', *[(x + s * 15, y + k * s * -26, z) for k, z in ((-1, 30), (1, 30), (1, 220), (-1, 220))], (0, 0, 1, 1), fein=999)
for x in (230, 330, 490, 590):
    b.kasten('w_rippe', x - 18, y1 - 14, 0, x + 18, y1, h, 3, gr=(64, 256)); 
    if x < 500: b.kasten('w_rippe', x - 18, y0, 0, x + 18, y0 + 14, h, 3, gr=(64, 256))
# north wall: star map; two red lamps
b.kasten('m_schwarz', 350, y1 - 12, 70, 470, y1, 190, 3); b.quad('s_karte', (356, y1 - 12.6, 76), (464, y1 - 12.6, 76), (464, y1 - 12.6, 184), (356, y1 - 12.6, 184), (0, 0, 1, 1)); b.licht((410, y1 - 60, 130), 80, (.5, .8, 1))
for x in (280, 540): banner(b, x, y1 - 2, 220, 0, 54, 140, 'm_schwarz'); b.licht((x, y1 - 50, 40), 60, ROT); b.kasten('l_rot', x - 24, y1 - 16, 0, x + 24, y1 - 12, 3, .5)
b.kasten('m_kante_bern', x0, y0, 0, x1, y0 + 4, 5, 0, gr=(128, 8)); b.kasten('m_kante_bern', x0, y1 - 4, 0, x1, y1, 5, 0, gr=(128, 8))
konsole(b, 330, y0 + 24, 0, 180, 120, ('s_grund', 's_puls'), stark=60, licht='l_rot', farbe=(1, .4, .3)); kiste(b, 520, y0 + 40, 0, 8, 56); kiste_lang(b, 480, y0 + 120, 0, 84)
# cover of the vent, pushed aside
with b.an(600, y0 + 30, 1, 12): b.kasten('f_gitter', -34, -28, 0, 34, 28, 3, 0, gr=(64, 64))
