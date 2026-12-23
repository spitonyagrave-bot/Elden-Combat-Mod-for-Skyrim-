# 1 HANGAR  x -640..576, y -3200..-2048, z 0..480 =====================
b.gruppe = 'hangar'
hx0, hx1, hy0, hy1, hh = -640, 576, -3200, -2048, 480
b.platte(hx0, hy0, hx1, hy1 + 24, -24, 0, 'x_caulk', o='f_hangar', detail=False)
b.platte(hx0, hy0, hx1, hy1, hh, hh + 24, 'x_caulk', u='c_dunkel', detail=False)
b.wand('x', hx1, hx1 + 24, hy0, hy1, 0, hh, 'x_caulk', [(-2280, 0, -2200, 60)], w='w_hangar_b')
b.wand('y', hy0 - 24, hy0, hx0, hx1, 0, hh, 'x_caulk', n='w_hangar_a')
b.wand('y', hy1, hy1 + 24, hx0, hx1, 0, hh, 'x_caulk', [(-96, 0, 96, 176)], s='w_hangar_a')
tor = (-2976, 24, -2272, 344)   # the opening to space
b.wand('x', hx0 - 48, hx0, hy0, hy1, 0, hh, 'x_caulk', [tor], e='w_hangar_a', o='m_warn', u='m_warn', n='m_kante', s='m_kante')
b.box(hx0 - 48, tor[0], 0, hx0, tor[2], 24, 'm_warn', o='f_hangar_linie')
b.box(hx0 - 30, tor[0], 24, hx0 - 26, tor[2], 344, 'x_nichts', e='x_feld_blau', w='x_feld_blau')
b.box(hx0 - 30, tor[0], 24, hx0 - 26, tor[2], 344, 'x_clip')
# yellow lines around the landing place
b.box(-592, -3008, 0, 128, -2976, 1, 'f_hangar_linie', o=('f_hangar_linie', 64, 64, 0, 0)); b.box(-592, -2272, 0, 128, -2240, 1, 'f_hangar_linie', o=('f_hangar_linie', 64, 64)); b.box(96, -2976, 0, 128, -2272, 1, 'x_caulk', o=('f_hangar_linie', 64, 64, 0, 0, 90))
b.box(-560, -2690, 0, 96, -2558, .6, 'x_caulk', o='f_loch')
# frame of the opening: heavy ribs, amber guide lights
for y in (tor[0] - 34, tor[2] + 34): b.kasten('w_rippe', hx0 - 2, y - 34, 0, hx0 + 54, y + 34, hh, 8, gr=(64, 256)); clip(b, hx0, y - 34, 0, hx0 + 54, y + 34, hh)
b.kasten('w_band', hx0 - 2, tor[0], 344, hx0 + 40, tor[2], 420, 6, gr=(256, 76))
for i in range(12):
    y = tor[0] + 32 + i * 58; b.kasten('l_bern', hx0 + 2, y, 24, hx0 + 8, y + 26, 27, .5)
for y in range(tor[0], tor[2] + 1, 176): b.licht((hx0 + 60, y, 90), 90, KALT)
b.licht((hx0 + 120, -2624, 250), 420, (.5, .7, 1))
# ceiling: beams, long lamps, pipes, crane rail
for y in range(-3104, -2048, 192):
    b.kasten('w_rippe', hx0, y - 18, hh - 60, hx1, y + 18, hh, 4, gr=(256, 256)); 
    for x in (-420, -60): 
        lampe(b, (x - 120, y + 96, hh - 34), (x + 120, y + 96, hh - 34), 'l_weiss', 9, 6, schein='h_weiss')
        for s in (-90, 90): b.rohr('m_schwarz', [(x + s, y + 96, hh), (x + s, y + 96, hh - 34)], 2, 6)
        b.licht((x, y + 96, hh - 60), 400, KALT, S_NORM); b.licht((x, y + 96, hh - 60), 250, ROT, S_ALARM)
rohrbuendel(b, (250, hy0, hh - 90), (250, hy1, hh - 90), [(0, 0, 26, 'm_rohr'), (46, 10, 12, 'm_stahl'), (72, 16, 7, 'm_rot'), (-44, 18, 9, 'm_dunkel')], 190)
b.kasten('m_gelb', -250, hy0, hh - 104, -226, hy1, hh - 78, 2); b.kasten('m_gelb', -282, -2900, hh - 124, -194, -2820, hh - 100, 3)
for s in (-1, 1): b.seil('m_kabel', (-238 + s * 14, -2860, hh - 122), (-238, -2860, 262), -1, 2.2)
b.kasten('m_gelb', -256, -2872, 236, -220, -2848, 264, 4); b.rohr('m_stahl', [(-238, -2860, 236), (-238, -2860, 222), (-226, -2860, 212), (-226, -2860, 200), (-238, -2860, 192), (-250, -2860, 200)], 4, 8)
for a, e, d in (((250, -3100, hh - 70), (420, -2950, hh - 60), 70), ((250, -2750, hh - 80), (560, -2690, 330), 60), ((-600, -3120, hh - 60), (-300, -3000, hh - 60), 80), ((300, -2380, hh - 90), (550, -2300, 340), 50)): b.seil('m_kabel', a, e, d, 2.6)

# gallery on the east side (z 200) with stairs from the south, control room behind glass
gz = 200
b.platte(330, hy0, hx1, -2400, gz - 14, gz, 'm_dunkel', [(330, hy0 + 60, 430, hy0 + 420)], o='f_schacht', u='c_dunkel')
b.box(322, hy0 + 480, gz - 26, 332, -2400, gz + 3, 'm_warn'); b.box(330, -2408, gz - 26, hx1, -2398, gz + 3, 'm_warn')
b.treppe(336, hy0 + 60, 424, hy0 + 420, 0, gz, 15, 'm_dunkel', 's')
for x in (333, 427): b.box(x - 3, hy0 + 60, 0, x + 3, hy0 + 420, 6, 'm_dunkel'); 
gelaender(b, (333, hy0 + 420, 13), (333, hy0 + 60, gz)); gelaender(b, (330, hy0 + 424, gz), (330, -2404, gz)); gelaender(b, (330, -2404, gz), (hx1, -2404, gz)); gelaender(b, (430, hy0 + 420, gz), (430, hy0 + 60, gz)); gelaender(b, (330, hy0 + 424, gz), (430, hy0 + 424, gz))
for y in (-2760, -2580, -2420): b.kasten('w_rippe', 336, y - 16, 0, 368, y + 16, gz - 14, 4, gr=(64, 256)); clip(b, 336, y - 16, 0, 368, y + 16, gz)
for y in (-2670, -2500): b.licht((470, y, 150), 120, BERN); lampe(b, (470, y - 40, gz - 16), (470, y + 40, gz - 16), 'l_bern', 6, 4)
# control room on the gallery: green screens behind tilted glass
b.box(452, -2800, gz, 460, -2440, gz + 34, 'm_dunkel', w=('w_band', 128, 34)); b.box(452, -2800, gz + 120, 460, -2440, gz + 140, 'm_dunkel'); b.box(452, -2800, gz + 140, hx1, -2440, gz + 152, 'c_dunkel')
b.box(452, -2440, gz, hx1, -2432, gz + 152, 'w_gang_b'); b.box(452, -2808, gz, 500, -2800, gz + 152, 'w_gang_b'); b.box(500, -2808, gz + 110, hx1, -2800, gz + 152, 'w_gang_b')
b.box(454, -2800, gz + 34, 456, -2440, gz + 120, 'x_glas')
for y in (-2800, -2680, -2560, -2444): b.kasten('m_schwarz', 450, y - 4, gz + 30, 462, y + 4, gz + 124, 1)
for y in (-2740, -2620, -2500): konsole(b, 482, y, gz, 270 + 180, 100, R.choice([('s_gruen1', 's_gruen2'), ('s_gruen3', 's_gruen1')]), hoch=False, stark=0)
for y in (-2740, -2500): stuhl(b, 520, y, gz, 90)
for i, y in enumerate((-2740, -2620, -2500)): monitor(b, 560, y, gz + 128, 270, ('s_gruen2', 's_grund', 's_gruen3')[i], 80, 52, 6, 0); b.licht((520, y, gz + 90), 70, GRUEN)

# the shuttle (own model) stands on the plate; cargo tells what is flown in here
with b.an(-230, -2624, 0, 0): SHUTTLE = True; exec(open(f'{HIER}/shuttle.py').read())
for i, (x, y, w, o) in enumerate(((180, -2900, 8, 0), (236, -2888, -4, 0), (292, -2905, 3, 1))): kokon(b, x, y + 60, 0, w, True, bool(o))
schild(b, 236, -3199, 210, 180, 'z_rad', 190)
tisch(b, 236, -3120, 0, 0, 90, 44, 34); becher(b, 214, -3116, 34); b.kasten('s_liste', 230, -3132, 34.5, 262, -3108, 36, 0, uv=(0, 0, 1, 1))
for q in ((-560, -2160, 0, 64), (-486, -2150, 8, 64), (-552, -2166, 64, 48), (-560, -2090, -5, 64), (-420, -2096, 30, 48)): kiste(b, q[0], q[1], q[2] if q[2] == 64 else 0, q[2] if q[2] != 64 else 14, q[3], R.choice(['p_kiste', 'p_kiste', 'p_kiste_rot']))
kiste_lang(b, -330, -2084, 0, 0); kiste_lang(b, -330, -2084, 38, 6); kiste_lang(b, 420, -2120, 0, 90)
for q in ((-590, -3150), (-556, -3160), (-574, -3118)): fass(b, *q)
fass(b, -520, -3150, 0, 'm_gelb')
# crates hide the maintenance hatch in the east wall
for q in ((470, -2300, 0, 72), (540, -2330, 12, 56), (476, -2190, -6, 64)): kiste(b, q[0], q[1], 0, q[2], q[3])
kiste(b, 470, -2300, 72, 20, 48, 'p_kiste_rot')
b.kasten('m_gelb', 572, -2288, 58, 580, -2192, 66, 1); 
for y in (-2284, -2196): b.kasten('m_gelb', 572, y - 4, 0, 580, y + 4, 62, 1)
with b.an(548, -2246, 3, 25, 0, 0): b.kasten('f_gitter', -34, -28, 0, 34, 28, 3, 0, gr=(64, 64))
# cog and stripes on the north wall, amber floor line leads to the gate
schild(b, -330, hy1 - 1, 300, 0, 'z_rad', 200); schild(b, 330, hy1 - 1, 300, 0, 'z_nr1', 120)
for s in (-1, 1): b.kasten('m_kante_bern', s * 104 - 5, -2560, 0, s * 104 + 5, hy1, 3, 0, gr=(128, 10))
for y in (-2480, -2300, -2130): b.licht((0, y, 26), 40, BERN)
b.kasten('w_band', -160, hy1 - 22, 200, 160, hy1, 264, 4, gr=(256, 64))
for x in (-600, 540): b.kasten('w_rippe', x - 34, hy1 - 40, 0, x + 34, hy1, hh, 8, gr=(64, 256)); clip(b, x - 34, hy1 - 40, 0, x + 34, hy1, hh)

# ---- space behind the opening
b.platte(-1700, -3700, hx0 - 48, -1650, -900, -880, 'himmel', detail=False); b.platte(-1700, -3700, hx0 - 48, -1650, 1200, 1220, 'himmel', detail=False)
b.box(-1720, -3700, -900, -1700, -1650, 1220, 'himmel', detail=False); b.box(-1700, -3720, -900, hx0 - 48, -3700, 1220, 'himmel', detail=False); b.box(-1700, -1650, -900, hx0 - 48, -1630, 1220, 'himmel', detail=False)
b.wand('x', hx0 - 60, hx0 - 48, -3700, -1650, -900, 1220, 'x_caulk', [(hy0 - 24, -24, hy1 + 24, hh + 24)], w='fels')
b.wand('x', hx0 - 60, hx0 - 48, hy0 - 24, hy1 + 24, -24, hh + 24, 'x_caulk', [tor], w='w_schacht_a')

# ---- start
b.punkt('info_player_start', (60, -2700, 40), angle=90)
# light where the gallery throws its shadow
for p, e, f in (((300, -2990, 90), 130, KALT), ((240, -3080, 130), 130, KALT), ((500, -3120, 330), 110, KALT), ((400, -2620, 330), 130, KALT), ((470, -2160, 200), 150, WARM), ((-560, -3100, 200), 130, BERN), ((-480, -2140, 220), 140, KALT)): b.licht(p, e, f, S_NORM if f == KALT else None)
oeffnung('r01', 'r12', 576, -2300, -24, 620, -2180, 80)
