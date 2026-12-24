# EBENE 1312, z -380: unter der Strasse. Treppen, Tunnel, Schwarzmarkt, Kampfgrube, Tunnelmund zum Schacht
U = -380
b.gruppe = 'treppen'
for y0, y1 in ((-1900, -1640), (1500, 1760)):
    b.treppe(-1240, y0, -700, y1, U, 0, 24, 'w_beton', 'e')
    for y in (y0 + 8, y1 - 8): b.rohr('m_stahl', [(-1240, y, U + 40), (-700, y, 40)], 3, 6, fein=90); [b.rohr('m_schwarz', [(x, y, U + (x + 1240) * .704), (x, y, U + 40 + (x + 1240) * .704)], 2, 5) for x in range(-1200, -700, 90)]
    for i, x in enumerate((-1150, -970, -790)): z = U + (x + 1240) * .704 + 160; lampe(b, (x, y0 + 2, z), (x + 60, y0 + 2, z + 42), 'l_' + ('gelb', 'gruen')[y0 > 0], 4, 4, richtung=(0, 1, 0)); b.licht((x + 30, y0 + 60, z), 210, N[('gelb', 'gruen')[y0 > 0]])
    neon(b, -760, y0 + 3 if y0 > 0 else y1 - 3, 150, 180 if y0 > 0 else 0, 's_pfeil', 100, 50, 'magenta', 160)
b.gruppe = 'tunnel'
def gang(x0, y0, x1, y1, f, laengs='y'):   # Tunnel: Rippen, Rohre, Rinne, Lampen
    m = (x0 + x1) / 2 if laengs == 'y' else (y0 + y1) / 2; a, e = (y0, y1) if laengs == 'y' else (x0, x1)
    for i, t in enumerate(np.arange(a + 90, e - 40, 220)):
        P_ = (lambda u, z: (u, t, z)) if laengs == 'y' else (lambda u, z: (t, u, z)); l, r = (x0, x1) if laengs == 'y' else (y0, y1)
        b.rohr('m_dunkel', [P_(l + 6, U), P_(l + 6, U + 170), P_(l + 40, U + 226), P_(m, U + 242), P_(r - 40, U + 226), P_(r - 6, U + 170), P_(r - 6, U)], 9, 6, (96, 64), fein=80)
        if i % 2 == 0: q = P_(m, U + 236); lampe(b, (q[0] - (26 if laengs == 'x' else 0), q[1] - (26 if laengs == 'y' else 0), q[2]), (q[0] + (26 if laengs == 'x' else 0), q[1] + (26 if laengs == 'y' else 0), q[2]), 'l_' + f, 5, 4); b.licht((q[0], q[1], q[2] - 34), 240, N[f], 35 if i == 2 else None)
    for k, (o, z, rr) in enumerate(((14, 200, 11), (16, 172, 7), (12, 150, 4))): b.rohr('m_rohr', [((x0 + o, t, U + z) if laengs == 'y' else (t, y0 + o, U + z)) for t in np.linspace(a, e, max(2, int((e - a) / 150)))], rr, 8, (128, 64), fein=200)
    kabelbaum(b, x1 - 6, y0 + 10, y1 - 10, U + 196, 4) if laengs == 'y' else None
gang(-1400, -1640, -1240, -500, 'gelb'); gang(-1400, 500, -1240, 1500, 'gruen'); gang(-220, -80, 900, 80, 'orange', 'x')
# Suedtunnel: Unterschluepfe derer, die oben nichts mehr zahlen koennen
zelt(b, -1354, -1300, U, 90, 'm_plane') if False else None
for y, s in ((-1420, 'm_plane'), (-1180, 'm_plane_rot'), (-880, 'm_plane')):
    with b.an(-1398, y, U): plane(b, 0, -56, 58, 56, 96, 60, s, 5, 4); b.kasten('m_stoff', 4, -40, 0, 34, 40, 6, 2); b.kasten('m_hell', 6, 24, 6, 30, 40, 11, 2); b.kasten('l_bern', 40, -46, 0, 46, -40, 9, 1); b.licht((50, -30, 40), 130, N['bern'])
    becher(b, -1356, y + 30, U); 
fass_feuer(b, -1270, -1040, U, 260, 35); kiste(b, -1270, -1100, U, 10, 28); kiste(b, -1262, -980, U, 40, 26); pfuetze(b, -1320, -700, U, 'gelb', 90, 240); pfuetze(b, -1320, 900, U, 'gruen', 100, 300); pfuetze(b, -1320, 1300, U, 'gruen', 90, 200)
for x, y in ((-1390, 720), (-1392, 1180), (-1250, 1400), (-1390, -620)): dampf(b, x, y, U, 90, 190)
for x, y, z, yaw, s, w in ((-1241, -1240, U + 90, -90, 'z_graf1', 170), (-1241, -760, U + 90, -90, 'z_graf2', 150), (-1399, 1060, U + 90, 90, 'z_graf3', 190), (-1241, 700, U + 90, -90, 'z_graf2', 150)):
    with b.an(x, y, z, yaw): flaeche(b, s, (-w / 2, -1), (w / 2, -1), -w / 4, w / 4, fein=999)
# Nordtunnel: gebrochenes Rohr, Wasser in der Rinne
b.rohr('m_rohr', [(-1390, 960, U + 60), (-1330, 965, U + 58), (-1300, 980, U + 40)], 16, 10, kappen=False); b.kasten('m_rohr', -1300, 1040, U, -1262, 1090, U + 34, 6); clip(b, -1300, 1040, U, -1262, 1090, U + 34)
# SCHWARZMARKT x -1500..-850, y -500..500: Staende im Halbdunkel, jeder mit eigener Farbe
b.gruppe = 'markt'
for x, y in ((-1290, -250), (-1290, 250), (-1040, -250), (-1040, 250)): stuetze(b, x, y, U, -130, 34); b.kasten('m_dunkel', x - 60, y - 60, -146, x + 60, y + 60, -130, 3)
def stand(x, y, yaw, f, sh, kram):
    with b.an(x, y, U, yaw):
        [b.rohr('m_rohr', [(sx * 74, sy, 0), (sx * 74, sy, 128 if sy > 0 else 108)], 2.4, 6) for sx in (-1, 1) for sy in (-30, 60)]
        with b.an(0, 0, 0, 90): plane(b, -34, -78, 64, 78, 108, 130, sh, 6, 5)
        theke(b, 0, -14, 0, 0, 144, 28, 36, 'm_holz', 'm_holz', None); b.kasten('l_' + f, -60, 40, 106, 60, 44, 109, 0); b.licht((0, 6, 96), 240, N[f]); b.licht((0, -60, 70), 120, N[f]); kram(); pfuetze(b, 0, -90, 0, f, 130, 120)
def spice(): [b.kasten(('l_orange', 'l_bern', 'l_magenta')[i % 3], -56 + i * 24, -22, 36, -42 + i * 24, -8, 39 + i % 2 * 2, 2) for i in range(5)]; kiste(b, 40, 44, 0, 8, 38); kiste(b, -10, 48, 0, 20, 34)
def waffe(): gewehre(b, 0, 60, 40, 0, 6); [b.kasten('m_schwarz', -60 + i * 30, -18, 36, -38 + i * 30, -12, 40, .8) for i in range(5)]; kiste_lang(b, 0, 36, 0, 0, 110, 26, 26)
def ruestung(): [helm(b, -48 + i * 32, -12, 36, 0, ('m_beskar', 'm_rohr', 'm_gelb', 'm_dunkel')[i]) for i in range(4)]; uniform(b, 48, 34, 0, 0); uniform(b, -48, 34, 0, 0)
def droid(): [droide(b, -44 + i * 44, 30, 56 + i % 2 * 30) for i in range(3)]; [b.kasten(('m_stahl', 'm_rohr', 'm_gelb')[i % 3], -60 + i * 22, -20, 36, -48 + i * 22, -8, 42 + i % 3 * 5, 1.4) for i in range(6)]
def pilz(): [b.dreh('m_hell' if i % 2 else 'm_holz', [(0, 0)], 3) if False else flasche(b, -56 + i * 11, -14, 36, i) for i in range(11)]; [b.dreh('m_gruen', [(0, 0)], 3) if False else kiste(b, -44 + i * 44, 40, 0, i * 9, 32, 'p_kiste') for i in range(3)]
stand(-1420, -120, 90, 'orange', 'm_plane_rot', spice); stand(-1420, 140, 90, 'cyan', 'm_plane', droid); stand(-1170, 420, 0, 'gruen', 'm_plane', pilz); stand(-1170, -420, 180, 'rot', 'm_plane_rot', waffe); stand(-960, -420, 180, 'bern', 'm_plane', ruestung); stand(-960, 420, 0, 'lila', 'm_plane_rot', spice)
neon(b, -858, 200, U + 170, -90, 's_waben', 150, 38, 'orange', 200, boden=U); neon(b, -858, -210, U + 160, -90, 's_teal', 130, 65, 'cyan', 210, boden=U); neon(b, -1494, 330, U + 150, 90, 's_drache' if 's_drache' in T_DA else 's_zeichen', 120, 120, 'gelb', 210, boden=U)
fass_feuer(b, -1165, 0, U, 300); [hocker(b, -1165 + 62 * math.cos(a), 62 * math.sin(a), U, rot=False) for a in (.6, 2.2, 4.1)]
for i in range(7): kabel(b, (-1500, -420 + i * 140, -160), (-850, -360 + i * 120, -156), 26, 2)
for x, y, s in ((-1400, -430, 260), (-1400, 430, 260), (-1165, 170, 260), (-1165, -170, 260), (-930, 0, 260)): b.licht((x, y, -190), s, (.65, .95, .85))
# KAMPFGRUBE unter dem Rundbau x -780..-220, y -320..320
b.gruppe = 'grube'
for i in range(12):
    a, e = math.radians(i * 30 + 15), math.radians(i * 30 + 45); offen = i in (5, 11); p, q = (-500 + 176 * math.cos(a), 176 * math.sin(a)), (-500 + 176 * math.cos(e), 176 * math.sin(e))
    b.kasten('m_rohr', p[0] - 5, p[1] - 5, U, p[0] + 5, p[1] + 5, U + 62, 1); clip(b, p[0] - 5, p[1] - 5, U, p[0] + 5, p[1] + 5, U + 62)
    if not offen:
        for z in (20, 40, 58): b.rohr('m_kabel' if z != 58 else 'm_rot', [(*p, U + z), (*q, U + z)], 2.4 if z == 58 else 1.8, 6)
        d = norm((q[1] - p[1], p[0] - q[0], 0)); b.prisma([(p[0], p[1]), (q[0], q[1]), (q[0] - d[0] * 5, q[1] - d[1] * 5), (p[0] - d[0] * 5, p[1] - d[1] * 5)] if False else [(q[0], q[1]), (p[0], p[1]), (p[0] + d[0] * 5, p[1] + d[1] * 5), (q[0] + d[0] * 5, q[1] + d[1] * 5)][::-1], U, U + 62, 'x_clip')
b.prisma([(-500 + 170 * math.cos(math.radians(15 + i * 30)), 170 * math.sin(math.radians(15 + i * 30))) for i in range(12)], U, U + 2, 'm_dunkel', o='m_matte')
with b.an(-500, 0, U + 2.6): b.quad('z_clan3', (-90, -90, 0), (90, -90, 0), (90, 90, 0), (-90, 90, 0), (0, 0, 1, 1), fein=60)
for s in (-1, 1):    # Raenge
    for k in range(3): b.box(-740 if k < 2 else -720, s * (232 + k * 28) if s > 0 else -320, U, -260, 320 if s > 0 else -(232 + k * 28), U + 14 + k * 14, 'm_rohr', o='m_warn' if k == 9 else 'm_dunkel')
with b.an(-500, 0, 0):
    b.kasten('m_schwarz', -90, -90, -168, 90, 90, -152, 4); [b.rohr('m_stahl', [(sx * 80, sy * 80, -152), (sx * 80, sy * 80, -130)], 2, 5) for sx in (-1, 1) for sy in (-1, 1)]
    for sx in (-1, 1):
        for sy in (-1, 1): b.kasten('l_weiss', sx * 60 - 16, sy * 60 - 16, -170, sx * 60 + 16, sy * 60 + 16, -168, 0); strahl(b, (sx * 60, sy * 60, -170), 14, (sx * 70, sy * 70, U + 4), 54, 'x_strahl', 2)
    b.licht((0, 0, -180), 620, (1, .95, .85), ziel=(0, 0, U), radius=190)
for yaw, y in ((180, -316), (0, 316)): neon(b, -500, y, U + 190, yaw, 's_grube', 80, 80, 'rot', 240)
for x, y in ((-740, -140), (-740, 140), (-250, -170), (-250, 170)): b.licht((x, y, U + 150), 190, N['orange']); lampe(b, (x, y - 30, -134), (x, y + 30, -134), 'l_orange', 5, 4)
theke(b, -262, -210 + 60, U, -90, 90, 26, 40, 'm_rohr', 'm_stahl', 'gruen') if False else None
kiste(b, -250, 200, U, 12, 44); kiste(b, -756, -200, U, 5, 40)
# TUNNELMUND: Ende am Schacht, Sims mit Gelaender. Von hier fallen die Kisten der Schmuggler in den Sensorschatten
b.gruppe = 'mund'
b.box(900, -200, U - 26, 1080, 200, U, 'm_dunkel', False, o='f_gitter'); gelaender(b, (1076, -196, U), (1076, 196, U), 42); gelaender(b, (904, -196, U), (1076, -196, U), 42); gelaender(b, (1076, 196, U), (904, 196, U), 42)
[b.rohr('m_dunkel', [(1060, y, U - 26), (904, y, U - 190)], 9, 6) for y in (-150, 0, 150)]; b.dreh('m_dunkel', [(0, 0)], 3) if False else None
with b.an(902, 0, U): b.kasten('m_dunkel', 0, -110, 0, 26, -80, 200, 5); b.kasten('m_dunkel', 0, 80, 0, 26, 110, 200, 5); b.kasten('m_warn', 24, -110, 170, 30, 110, 186, 0); b.kasten('m_dunkel', 0, -110, 186, 30, 110, 216, 5)
for x, y, z, s, a in ((950, 160, 0, 48, 1), (1000, 164, 0, 44, 0), (960, 160, 48, 38, 1), (950, -160, 0, 50, 0)): kiste(b, x, y, U + z, x % 22, s, ('p_kiste', 'p_kiste_rot')[a])
b.licht((980, 0, U + 130), 300, N['orange']); b.licht((980, 140, U + 90), 160, N['cyan']); kran(b, 1040, -140, U, 0, 220, 200)
