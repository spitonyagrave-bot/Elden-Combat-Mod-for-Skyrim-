# AUSBAU: was der Clan sich erarbeitet. Jede Gruppe ist ein eigenes Stueck (func_static), das Spiel zeigt oder versteckt es
from contextlib import contextmanager
@contextmanager
def stueck(name, x, y, z):
    alt = b.gruppe; b.gruppe = f'{name}@{name}'
    with b.ent(classname='func_static', targetname=name):
        b.box(x - 1, y - 1, z, x + 1, y + 1, z + 1, 'x_nichts'); echt, b.licht = b.licht, lambda *a, **k: None    # Licht steckt in der Karte und bleibt
        try: yield
        finally: del b.licht
    b.gruppe = alt
# Zeichen des Clans: vier zur Wahl
for k in range(1, 5):
    with stueck(f'hq_bn_{k}', 0, -560, 500):
        for x, y, yaw in ((-508, -560, 90), (508, -560, -90), (-508, -80, 90), (508, -80, -90), (508, 400, -90)):
            with b.an(x, y, 470, yaw):
                P_ = lambda i: (-44 + 88 * i / 6, -5 - 2.6 * math.sin(i * 1.7))
                for i in range(6): (a, p), (c, q) = P_(i), P_(i + 1); b.quad(f'b_clan{k}', (a, p, -176), (c, q, -176), (c, q, 0), (a, p, 0), (i / 6, 0, (i + 1) / 6, 1), fein=80)
                b.rohr('m_stahl', [(-48, -5, 1), (48, -5, 1)], 2, 8, kappen=True)
        b.quad(f'z_clan{k}', (120, -798.6, 260), (-120, -798.6, 260), (-120, -798.6, 500), (120, -798.6, 500), (0, 0, 1, 1), fein=80)
        b.quad(f'z_clan{k}', (-70, -930, 1.2), (70, -930, 1.2), (70, -790, 1.2), (-70, -790, 1.2), (0, 0, 1, 1), fein=60)
# Helmwand (alte Lehre), Westwand unter der Galerie: drei Reihen, eine je Stufe
b.gruppe = 'helmwand'
b.kasten('m_schwarz', -722, 40 - 200, 40, -708, 40 + 170, 190, 2); [b.kasten('m_holz', -716, -156, 58 + i * 46, -690, 206, 62 + i * 46, 1) for i in range(3)]; [b.licht((-650, y, 170), 170, N['warm']) for y in (-90, 60, 170)]; b.licht((-660, 25, 90), 130, N['orange'])
for i in range(3):
    with stueck(f'hq_helme_{i + 1}', -700, 0, 60 + i * 46): [helm(b, -703, -134 + j * 45, 62 + i * 46, 90, ('m_hell', 'm_rohr', 'm_gruen', 'm_gelb', 'm_beskar', 'm_dunkel', 'm_rot')[(i * 3 + j) % 7]) for j in range(8)]
# Bar der Kopfgeldjaeger (Osten)
with stueck('hq_bar', 620, -620, 0):
    theke(b, 470, -640, 0, -90, 230, 34, 42, 'm_holz', 'm_bronze', 'orange'); [hocker(b, 432, -730 + i * 46, 0) for i in range(5)]; b.kasten('m_dunkel', 640, -760, 0, 700, -520, 40, 2); clip(b, 640, -760, 0, 700, -520, 90)
    for zz in (44, 80, 116): b.kasten('m_schwarz', 690, -756, zz - 3, 716, -524, zz, 0); [flasche(b, 702 + i % 2 * 5, -748 + i * 15, zz, i * 3 + int(zz)) for i in range(15)]
    b.box(714, -752, 42, 717, -528, 156, 'l_bern')
b.licht((590, -640, 150), 230, N['bern']); b.licht((440, -640, 150), 170, N['warm'])
with stueck('hq_spiel', 330, -250, 0): spieltisch(b, 300, -210, 0, 0, None, (0, 72, 144, 216, 288))
b.licht((300, -210, 150), 190, N['cyan'])
with stueck('hq_band', 300, 60, 0): b.prisma([(330, 20), (450, 20), (450, 180), (330, 180)], 0, 10, 'm_holz'); b.kasten('m_schwarz', 420, 30, 10, 446, 60, 80, 3); b.kasten('m_gold', 424, 130, 10, 446, 170, 60, 3); b.dreh('m_rot', [(0, 0)], 3) if False else None
# Beute: drei Haufen wachsen mit der Clan-Kasse
for i, (x, y, n) in enumerate(((130, 560, 5), (170, 610, 9), (180, 500, 14))):
    with stueck(f'hq_beute_{i + 1}', x, y, 0):
        kiste(b, x, y, 0, i * 20, 40, 'p_kiste_rot'); [b.kasten('m_gold', x - 16 + j * 9 % 30, y - 16 + j * 13 % 30, 40 + j // 5 * 4, x - 7 + j * 9 % 30, y - 11 + j * 13 % 30, 44 + j // 5 * 4, .5) for j in range(n)]
# Wohnlich: Felle und Teppiche, bessere Lampen
with stueck('hq_felle', 0, -470, 0):
    b.quad('m_fell', (-150, -660, .8), (150, -660, .8), (150, -280, .8), (-150, -280, .8), fein=90); b.quad('f_teppich', (-60, -1290, .8), (60, -1290, .8), (60, -850, .8), (-60, -850, .8), fein=90); [b.quad('m_fell', (x - 60, y - 40, .8), (x + 60, y - 40, .8), (x + 60, y + 40, .8), (x - 60, y + 40, .8), fein=60) for x, y in ((900, -300), (1000, 420))]
with stueck('hq_schiff', 0, 1240, 0): gleiter(b, 260, 1240, 0, 70, 'm_rohr', 14); speeder(b, -330, 1130, 0, 60, 'm_rot')
