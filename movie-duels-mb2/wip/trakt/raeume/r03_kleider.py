# 03 DIE KLEIDERKAMMER: x -640..-160, y -1152..-640. Green light of a wash room. Eleven pairs of shoes in a row.
b.gruppe = 'kleider'
huelle(-640, -1152, -160, -640, 0, 192, 'f_schacht', 'c_gang', 'w_zelle', loch={'e': [(-960, 0, -832, 128)], 'w': [(-730, 0, -650, 60)]})
tuer(-136, -896, 0, 90, name='x_kleid', licht='l_gruen')
# the row: a low shelf along the north wall
b.kasten('m_kante', -600, -672, 10, -214, -642, 14, 1); b.box(-600, -672, 0, -214, -640, 13, 'x_clip')
for k in range(12): (k != 4) and schuhe(b, -582 + 32 * k, -656, 14, 4 * math.sin(k * 5), k * 3 + k // 2)
b.kasten('l_gruen', -600, -643, 60, -214, -641, 62, 0); [b.licht((x, -690, 70), 74, (.6, 1, .72)) for x in (-540, -400, -270)]
for k in range(9): hemd(b, -582 + 44 * k, -641, 132, 0, 'm_hell', 58)
# steel tables in the middle, folded clothes, a crate that is not full yet
for y in (-1010, -850):
    tisch(b, -430, y, 0, 0, 180, 60, 34, 'm_hell', 'm_dunkel')
    for k in range(6): b.kasten(('m_stoff', 'm_hell', 'm_gruen', 'm_leder', 'm_stoff', 'm_rot')[k], -506 + 27 * k, y - 14, 34, -484 + 27 * k, y + 14, 34 + 4 + (k * 5) % 9, 1.4)
spind(b, -616, -950, 0, 90, 4); spind(b, -330, -1140, 0, 180, 4); spind(b, -520, -1140, 0, 180, 3)
kiste(b, -196, -1110, 0, 6, 50, 'p_kiste_rot'); kiste(b, -196, -1050, 0, -10, 40); kiste_lang(b, -210, -720, 0, 90, 90, 36, 32)
# ear protectors on hooks: helmets without a face
for k in range(5):
    with b.an(-161, -1090 + 26 * k, 96, 90): b.dreh('m_schwarz', [(7, -6), (8.6, 0), (8, 8), (4, 13), (0, 14)], 12, (32, 32)) if k != 2 else b.kasten('m_stahl', -1, -4, 0, 1, 1, 3, .3)
b.licht((-200, -1040, 130), 70, LILA)
for x in (-520, -300):
    for y in (-1040, -820): deckenlampe(x, y, 188, 90, True, 92, (.74, 1, .82), 'l_gruen' if False else 'l_weiss')
b.licht((-400, -900, 60), 170, LILA, S_RUF)
rohrbuendel(b, (-640, -760, 170), (-160, -760, 170), [(0, 0, 9, 'm_rohr'), (20, 3, 5, 'm_kupfer')], 130)
# service shaft behind a grate that somebody left open: into the dormitory
b.gruppe = 'schacht'
sx0, sx1, z1 = -980, -664, 60
b.box(sx0 - 16, -746, -16, sx1, -634, 0, 'x_caulk', False, o='f_gitter'); b.box(sx0 - 16, -746, z1, sx1, -634, z1 + 16, 'x_caulk', False, u='c_dunkel'); b.box(sx0 - 16, -746, 0, sx1, -730, z1, 'x_caulk', False, n='w_band'); b.wand('y', -650, -634, sx0 - 16, sx1, 0, z1, 'x_caulk', [(-980, 0, -900, z1)], s='w_band', w='w_band', e='w_band'); b.box(sx0 - 16, -746, 0, sx0, -634, z1, 'x_caulk', False, e='w_band')
b.box(-996, -634, -16, -884, -616, 0, 'x_caulk', False, o='f_gitter'); b.box(-996, -634, z1, -884, -616, z1 + 16, 'x_caulk', False, u='c_dunkel'); b.box(-996, -634, 0, -980, -616, z1, 'x_caulk', False, e='w_band'); b.box(-900, -634, 0, -884, -616, z1, 'x_caulk', False, w='w_band')
b.licht((-820, -690, 44), 50, LILA); b.licht((-940, -660, 44), 40, BERN); rohrbuendel(b, (-976, -724, 50), (-664, -724, 50), [(0, 0, 4, 'm_kupfer')], 90)
with b.an(-634, -648, 0, 30): b.kasten('m_dunkel', -2, -36, 0, 0, 36, 56, .5); [b.kasten('m_schwarz', -3, -30, 8 + 9 * k, 1, 30, 12 + 9 * k, .5) for k in range(5)]
