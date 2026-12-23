# BRUECKE  y -1200..-620: roter Teppich ueber dem Abgrund, zum ersten Mal sieht man die ganze Stadt
b.gruppe = 'bruecke'
b.box(-120, -1200, -26, 120, -600, 0, 'm_dunkel', False, o='f_dach'); b.box(-60, -1200, 0, 60, -600, 1, 'm_gold', o='f_teppich')
for s in (-1, 1):
    gelaender(b, (s * 114, -1200, 0), (s * 114, -626, 0), 42, 'm_gold', feld=False); roehre(b, [(s * 121, -1200, -8), (s * 121, -610, -8)], 'magenta', 2.4); roehre(b, [(s * 62, -1200, 1.4), (s * 62, -610, 1.4)], 'gelb', 1)
    for y in range(-1130, -640, 160):
        with b.an(s * 92, y, 0): b.dreh('m_gold', [(0, 0), (12, 0), (12, 5), (5, 10), (4, 92), (8, 98), (0, 98)], 10); clip(b, -9, -9, 0, 9, 9, 98)
        laterne(b, s * 92, y, 96, 0, .8, 170, None); pfuetze(b, s * 80, y - 40, 0, 'bern', 50, 110)
    b.rohr('m_dunkel', [(s * 90, -1200, -160), (s * 90, -900, -70), (s * 90, -600, -160)], 12, 8); [b.rohr('m_schwarz', [(s * 90, y, -26), (s * 90, y, -160 + 90 * (1 - ((y + 900) / 300) ** 2))], 4, 6) for y in range(-1150, -640, 100)]
holofigur(b, -330, -700, 40, 330, 'x_holo_pink', 200, stark=320, f='magenta'); holofigur(b, 330, -700, 40, 330, 'x_holo', 160, stark=320, f='cyan')
for s in (-1, 1):
    with b.an(s * 330, -700, 0): b.dreh('m_dunkel', [(20, -2600), (20, -120), (60, 0), (60, 30), (0, 30)], 12, (128, 128))
