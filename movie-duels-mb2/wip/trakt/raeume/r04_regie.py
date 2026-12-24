# 04 DER HOERRAUM: x 160..720, y -1120..-560. Amber. Walls of copper reels; here somebody sits and tunes a voice.
b.gruppe = 'regie'
huelle(160, -1120, 720, -560, 0, 208, 'f_gang', 'c_dunkel', 'w_regie', loch={'w': [(-800, 0, -672, 128)]})
tuer(136, -736, 0, 90, name='x_hoer', licht='l_bern')
# the desk: three consoles in an arc, one chair
for a in (-34, 0, 34):
    with b.an(560, -800, 0, 90): 
        with b.an(130 * math.sin(math.radians(a)), 100 - 130 + 130 * math.cos(math.radians(a)) - 10, 0, -a): konsole(b, 0, 0, 0, 0, 92, ('s_welle', 's_welle2') if a else ('s_welle2',), stark=70, licht='l_bern', farbe=BERN)
stuhl(b, 540, -800, 0, 90)
# a glass disc on a post: the pattern of the call as a picture in the air
with b.an(330, -860, 0):
    b.dreh('m_schwarz', [(0, 0), (50, 0), (50, 6), (44, 16), (30, 22), (0, 22)], 20); b.dreh('m_kante_bern', [(50.4, 1), (50.4, 5)], 20, (128, 8)); clip(b, -40, -40, 0, 40, 40, 24)
    for k in range(5): b.dreh('x_holo_linie', [(12 + 8 * k, 48 + 9 * k), (13 + 8 * k, 48 + 9 * k)], 28); 
    for k in range(20): a = k * .314; r = 26 + 9 * math.sin(k * 1.9); b.kasten('x_strahl_lila', r * math.cos(a) - .8, r * math.sin(a) - .8, 30, r * math.cos(a) + .8, r * math.sin(a) + .8, 60 + 26 * abs(math.sin(k * .8)), 0)
    strahl(b, (0, 0, 24), 12, (0, 0, 104), 48, 'x_strahl_lila', 3); b.licht((0, 0, 70), 120, LILA)
# work table with two reel machines
tisch(b, 300, -1080, 0, 0, 220, 54, 36, 'm_dunkel'); 
for x in (240, 340):
    with b.an(x, -1078, 36, 180): 
        b.kasten('m_schwarz', -40, -4, 0, 40, 20, 54, 3)
        for s in (-1, 1):
            with b.an(s * 18, -4, 34, 0, 0, 90): b.dreh('m_kupfer', [(0, 0), (15, 0), (15, 2.4), (0, 2.4)], 18, (32, 32)); b.dreh('m_schwarz', [(4, 2.4), (4, 3.4), (0, 3.4)], 10)
        b.quad('s_welle2', (-30, -4.3, 4), (30, -4.3, 4), (30, -4.3, 14), (-30, -4.3, 14), (0, .1, 1, .3)); b.licht((0, -40, 30), 46, BERN)
for k in range(5):
    with b.an(200 + 17 * (k % 3), -1088 + 9 * (k // 3), 36 + 3 * (k // 3), k * 40): b.dreh('m_kupfer', [(0, 0), (8, 0), (8, 2), (0, 2)], 14, (32, 32))
# a listening cabin: glass box, felt inside, headset on the chair
with b.an(640, -1040, 0):
    b.kasten('m_dunkel', -70, -70, 0, 70, 60, 5, 2); [b.kasten('m_dunkel', x - 4, y - 4, 0, x + 4, y + 4, 150, 1.4) for x in (-66, 66) for y in (-66, 56)]; b.kasten('m_dunkel', -70, -70, 146, 70, 60, 154, 2)
    b.quad('x_glas', (-62, 56, 6), (-62, -62, 6), (-62, -62, 146), (-62, 56, 146)); b.quad('x_glas', (62, 58, 6), (-62, 58, 6), (-62, 58, 146), (62, 58, 146)); clip(b, -70, -70, 0, 70, 60, 150); b.kasten('m_filz', 54, -62, 6, 62, 54, 140, 2, gr=(64, 64)); b.kasten('m_filz', -60, -64, 6, 60, -58, 140, 2, gr=(64, 64))
    stuhl(b, 10, -10, 5, 200); b.rohr('m_kupfer', [(4, -14, 44), (4, -8, 54), (12, 0, 57), (18, 4, 50)], 1.2, 6); b.licht((0, 0, 120), 74, BERN)
tisch(b, 420, -600, 0, 0, 150, 50, 32); [becher(b, 380 + 13 * k, -596 + 5 * (k % 2), 32) for k in range(4)]; monitor(b, 460, -590, 96, 0, 's_puls', 48, 34, 6, 0); kiste(b, 690, -590, 0, 6, 44); gewehre(b, 250, -563, 60, 0, 4)
for x, y in ((260, -960), (260, -680), (470, -960), (470, -680), (640, -900), (640, -680)): deckenlampe(x, y, 204, 70, False, 88, (1, .78, .5), 'l_bern')
b.licht((400, -840, 60), 210, LILA, S_RUF); b.kasten('m_kante_bern', 160, -1120, 0, 720, -1116, 6, 0, gr=(128, 8)); b.kasten('m_kante_bern', 160, -564, 0, 720, -560, 6, 0, gr=(128, 8))
rohrbuendel(b, (190, -1120, 186), (190, -560, 186), [(0, 0, 9, 'm_kupfer'), (20, 6, 5, 'm_kabel')], 130)
