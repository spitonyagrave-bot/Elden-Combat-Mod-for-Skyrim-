# 01 DIE SCHLEUSE: x -176..176, y -1560..-1200. Tight and cold. A window to the hole, one lamp, and a sign: no sound beyond this door.
b.gruppe = 'schleuse'
START = (0, -1500, 40)
huelle(-176, -1560, 176, -1200, 0, 208, 'f_gang', 'c_gang', 'w_schacht_a', loch={'n': [(-64, 0, 64, 128)], 'e': [(-1480, 0, -1352, 128)], 'w': [(-1500, 56, -1340, 152)]})
tuer(0, -1176, 0, 0, name='x_ein', licht='l_bern'); tuer(200, -1416, 0, 90, name='x_heim', licht='l_kalt')
# window west: black rock and the glowing disc far away
b.box(-190, -1500, 56, -188, -1340, 152, 'x_glas'); b.box(-194, -1500, 56, -184, -1340, 152, 'x_clip')
b.box(-900, -2100, -500, -200, -2076, 700, 'himmel', False); b.box(-900, -800, -500, -200, -776, 700, 'himmel', False) if False else None
b.wand('y', -1700, -1676, -700, -200, -300, 500, 'himmel', detail=False); b.wand('y', -1190, -1166, -700, -200, -300, 500, 'himmel', detail=False); b.wand('x', -724, -700, -1700, -1166, -300, 500, 'himmel', detail=False)
b.box(-724, -1700, -324, -200, -1166, -300, 'himmel', False); b.box(-724, -1700, 500, -200, -1166, 524, 'himmel', False)
b.wand('x', -224, -200, -1700, -1166, -300, 500, 'x_caulk', [(-1510, 46, -1330, 162)], w='fels', n='fels', s='fels', o='fels', u='fels'); b.box(-200, -1510, 30, -200 + 1, -1330, 56, 'fels') if False else None
for y in (-1504, -1420, -1336): b.kasten('m_kante', -190, y - 5, 50, -172, y + 5, 158, 2)
b.kasten('w_band', -186, -1510, 40, -168, -1330, 56, 3, gr=(256, 16)); b.kasten('w_band', -186, -1510, 152, -168, -1330, 168, 3, gr=(256, 16))
b.licht((-260, -1420, 110), 240, (1, .70, .40)); quell((-420, -1420, 260), (0, -1420, 0), 700, (1, .70, .40), 170)
# the hatch he came through, south
with b.an(0, -1560, 0):
    b.kasten('m_dunkel', -88, 0, 0, -64, 22, 150, 4); b.kasten('m_dunkel', 64, 0, 0, 88, 22, 150, 4); b.kasten('m_dunkel', -88, 0, 128, 88, 22, 152, 4); b.quad('t_tor', (64, 6, 0), (-64, 6, 0), (-64, 6, 128), (64, 6, 128), (0, 0, 1, 1)); b.kasten('m_warn', -90, 18, 126, 90, 26, 136, 2); b.kasten('l_gruen', -20, 22, 140, 20, 25, 145, .5); b.licht((0, 60, 120), 60, GRUEN)
# benches, felt slippers for visitors, two coats
for s in (-1, 1): b.kasten('m_kante', s * 128 - 40, -1238, 26, s * 128 + 40, -1206, 32, 2); b.kasten('m_schwarz', s * 128 - 34, -1230, 0, s * 128 - 28, -1210, 26, 1); b.kasten('m_schwarz', s * 128 + 28, -1230, 0, s * 128 + 34, -1210, 26, 1); clip(b, s * 128 - 40, -1238, 0, s * 128 + 40, -1204, 34)
for k in range(4): schuhe(b, -152 + 17 * k, -1222, 32, 180, 2)
hemd(b, 112, -1201, 118, 0, 'm_schwarz', 66); hemd(b, 146, -1201, 118, 0, 'm_schwarz', 66)
with b.an(0, -1200.6, 164): b.kasten('m_schwarz', -70, -3, -14, 70, 0, 14, 2); b.quad('s_welle', (-60, -3.4, -11), (60, -3.4, -11), (60, -3.4, 11), (-60, -3.4, 11), (0, .1, 1, .32))
kiste(b, 134, -1520, 0, 8, 44); kiste(b, 140, -1522, 44, 24, 30); konsole(b, -120, -1534, 0, 180, 84, ('s_liste',), stark=46, licht='l_kalt', farbe=KALT)
deckenlampe(0, -1380, 202, 84, True, 95, KALT); b.licht((0, -1240, 130), 60, BERN)
rohrbuendel(b, (-150, -1560, 184), (-150, -1200, 184), [(0, 0, 9, 'm_rohr'), (18, 8, 4, 'm_kabel')], 120)
for s in (-1, 1): b.kasten('m_filz', s * 84 - 14, -1206, 0, s * 84 + 14, -1199, 150, 3, gr=(28, 40))   # felt round the door
