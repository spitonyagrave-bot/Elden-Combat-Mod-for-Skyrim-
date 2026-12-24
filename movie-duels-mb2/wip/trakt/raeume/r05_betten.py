# 05 DIE BETTEN: x -1200..-608, y -592..-64. Night light, blue. Every bed is made, over every pillow hangs a name.
b.gruppe = 'betten'
huelle(-1200, -592, -608, -64, 0, 224, 'f_schacht', 'c_gang', 'w_betten', loch={'e': [(-456, 0, -328, 128)], 's': [(-980, 0, -900, 60)]})
BETT = [(x, y) for y in (-150, -300) for x in (-1130, -1020, -910, -800, -690)] + [(-1130, -500), (-1020, -500), (-800, -520), (-690, -520)]
for i, (x, y) in enumerate(BETT):
    with b.an(x, y, 0, 90 if y > -400 else 270):
        b.kasten('m_dunkel', -46, -19, 14, 46, 19, 20, 1.4); b.kasten('m_hell', -44, -18, 20, 44, 18, 26, 2.4); b.kasten('m_stoff', -44, -18.4, 24, 20, 18.4, 27.4, 1.5); b.kasten('m_hell', 24, -13, 26, 42, 13, 31, 2.4)
        for a in (-42, 42): b.kasten('m_stahl', a - 2, -18, 0, a + 2, 18, 14, .6)
        b.kasten('m_stahl', 44, -19, 14, 47, 19, 56, 1); b.kasten('m_kupfer', 43, -10, 40, 44.6, 10, 50, .4); clip(b, -46, -19, 0, 46, 19, 30)
        if i in (3, 6, 8, 12): b.kasten(('m_leder', 'm_gruen', 'm_rot', 'm_bronze')[i % 4], 8, -8, 27, 18, 6, 30 + i % 3, 1)   # what one was allowed to keep
# dividers of cloth, half drawn
for x in (-1075, -965, -855, -745):
    b.rohr('m_stahl', [(x, -340, 118), (x, -110, 118)], 1.4, 6); n = 7; yy = -110 - 90 * ((x * 7) % 3) / 3 - 60
    for k in range(n): a, c = -110 - (110 + yy * 0) * k / n, -110 - 110 * (k + 1) / n; q, r = 3 * math.sin(k * 1.7), 3 * math.sin((k + 1) * 1.7); b.quad('m_stoff', (x + q, a, 30), (x + r, c, 30), (x + r, c, 117), (x + q, a, 117), gr=(64, 64), fein=80); b.quad('m_stoff', (x + r, c, 30), (x + q, a, 30), (x + q, a, 117), (x + r, c, 117), gr=(64, 64), fein=80)
# desk of the attendant, his lamp is the only warm one
tisch(b, -910, -540, 0, 0, 96, 44, 32) if False else None
konsole(b, -640, -230, 0, 90 + 180, 88, ('s_liste', 's_puls'), stark=50, licht='l_kalt', farbe=KALT); stuhl(b, -700, -226, 0, 270)
kristall(b, -1186, -404, 0, 16, 4, 20, 8); b.licht((-1176, -404, 20), 26, (.4, .9, .95))
spind(b, -1186, -220, 0, 90, 3); kiste(b, -1170, -350, 0, 8, 40)
for x in (-1090, -900, -710):
    for y in (-210, -430): b.licht((x, y, 180), 92, (.55, .7, 1), S_NORM); lampe(b, (x - 40, y, 220), (x + 40, y, 220), 'l_kalt', 4, 4); b.licht((x, y, 180), 90, ROT, S_ALARM)
b.licht((-900, -330, 50), 240, LILA, S_RUF); b.kasten('m_kante_licht', -1200, -68, 0, -608, -64, 5, 0, gr=(128, 8)); b.licht((-690, -500, 70), 50, WARM)
rohrbuendel(b, (-1200, -560, 204), (-608, -560, 204), [(0, 0, 8, 'm_kupfer'), (16, 0, 5, 'm_kabel')], 130)
