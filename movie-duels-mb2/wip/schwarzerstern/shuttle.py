# a small prisoner shuttle: three wings folded up, blunt nose to the west (-x = way out). Runs inside b.an(...)
H = 'm_hell'; D = 'm_dunkel'
def rumpf(sh, r0, r1, x0, x1, gr=(96, 96)):
    """body segment between two outlines (y, z) of equal length"""
    n = len(r0)
    for i in range(n):
        j = (i + 1) % n; q = ((x0, *r0[i]), (x1, *r1[i]), (x1, *r1[j]), (x0, *r0[j])); b.quad(sh, *q, gr=gr)
def profil(w, z0, z1, k): return [(-w, z0 + k), (-w, z1 - k), (-w + k, z1), (w - k, z1), (w, z1 - k), (w, z0 + k), (w - k, z0), (-w + k, z0)]
n0, n1, n2, n3, n4 = profil(16, 62, 84, 6), profil(34, 48, 104, 12), profil(46, 40, 128, 16), profil(46, 40, 132, 16), profil(36, 52, 120, 14)
rumpf(H, n0, n1, -210, -150); rumpf(H, n1, n2, -150, -84); rumpf(H, n2, n3, -84, 110); rumpf(D, n3, n4, 110, 150)
m = np.mean(n0, 0)
for i in range(8): j = (i + 1) % 8; b.tri(D, ((-210, *m), (-210, *n0[i]), (-210, *n0[j])), ((0, 0), (.1, 0), (.1, .1)))
m = np.mean(n4, 0)
for i in range(8): j = (i + 1) % 8; b.tri(D, ((150, *m), (150, *n4[j]), (150, *n4[i])), ((0, 0), (.1, 0), (.1, .1)))
for s in (-1, 0, 1): b.kasten('l_kalt', 149, s * 20 - 7, 66, 152, s * 20 + 7, 104, 1); 
b.quad('h_kalt', (153, -90, 40), (153, 90, 40), (153, 90, 132), (153, -90, 132), (0, 0, 1, 1), fein=999)
# cockpit glass, panels, lamps
for s in (-1, 1):
    q = [(-196, s * 21, 82), (-152, s * 34.6, 94), (-152, s * 25, 105), (-196, s * 14, 90)]; b.quad('m_schwarz', *(q if s > 0 else q[::-1])[::-1])
    for x in (-60, 10, 72): b.kasten('m_kante', x, s * 46 - 1.5, 62, x + 44, s * 46 + 1.5, 108, 1, gr=(64, 32))
    b.kasten('m_rot', -84, s * 46.4 - 1, 50, 108, s * 46.4 + 1, 56, 0); b.kasten('l_rot', -120, s * 40 - 2, 70, -112, s * 42 + 2, 74, 0)
    # side wings folded up, like a closed hand
    W = [(-40, 0), (92, 0), (74, 196), (18, 210)]
    with b.an(20, s * 50, 116, 0, 0, s * -9):
        for o in (-1, 1):
            q = [(x, o * 3, z) for x, z in W]; b.quad(H, *(q if o < 0 else q[::-1]), gr=(128, 128))
        for i in range(4):
            j = (i + 1) % 4; q = ((W[i][0], 3, W[i][1]), (W[i][0], -3, W[i][1]), (W[j][0], -3, W[j][1]), (W[j][0], 3, W[j][1])); b.quad(D, *q[::-1])
        b.kasten('m_kante', -20, -5, 20, 80, 5, 32, 1); b.kasten('m_rot', 6, -3.8, 120, 78, 3.8, 132, 0)
    b.kasten(D, -30, s * 40 - 10, 108, 120, s * 40 + 16, 132, 4); b.rohr('m_schwarz', [(-60, s * 62, 122), (-150, s * 62, 122)], 3, 8, kappen=True); b.kasten(D, -70, s * 62 - 7, 114, -10, s * 62 + 7, 130, 2)
# back fin
W = [(-30, 0), (112, 0), (118, 150), (52, 166)]
with b.an(10, 0, 130):
    for o in (-1, 1): q = [(x, o * 4, z) for x, z in W]; b.quad(H, *(q if o < 0 else q[::-1]), gr=(128, 128))
    for i in range(4): j = (i + 1) % 4; q = ((W[i][0], 4, W[i][1]), (W[i][0], -4, W[i][1]), (W[j][0], -4, W[j][1]), (W[j][0], 4, W[j][1])); b.quad(D, *q[::-1])
    b.kasten('m_kante', 0, -6, 24, 100, 6, 36, 1)
schild(b, 70, -4.6 + 0, 224, 0, 'z_rad', 44); schild(b, 70, 4.6, 224, 180, 'z_rad', 44)
# legs and ramp (open, to the east side)
for x, y in ((-120, 0), (60, -34), (60, 34)):
    b.rohr('m_stahl', [(x, y, 50), (x + 6, y, 8)], 5, 8); b.kasten('m_schwarz', x - 14, y - 12, 0, x + 24, y + 12, 8, 3); b.kasten(D, x - 10, y - 9, 34, x + 12, y + 9, 50, 2)
q = [(-34, -22, 42), (-34, 22, 42), (-104, 22, 2), (-104, -22, 2)]; b.quad('f_schacht', *q[::-1], gr=(96, 96)); b.quad(D, *[(x, y, z - 3) for x, y, z in q], gr=(96, 96))
for s in (-1, 1): b.kasten('l_kalt', -100, s * 25 - 1, 3, -96, s * 25 + 1, 6, 0)
b.licht((-70, 0, 34), 60, KALT); b.licht((190, 0, 80), 90, KALT)
clip(b, -210, -46, 40, 150, 46, 134); clip(b, -84, -60, 104, 130, 60, 340); clip(b, -136, -12, 0, -90, 12, 40); clip(b, 46, -46, 0, 84, 46, 40)
b.koerper([(((-34, -22, 42), (-104, -22, 0), (-104, 22, 0), (-34, 22, 42)), 'x_clip', None), (((-104, -22, 0), (-34, -22, 0), (-34, 22, 0), (-104, 22, 0))[::-1], 'x_clip', None), (((-34, -22, 0), (-34, -22, 42), (-34, 22, 42), (-34, 22, 0))[::-1], 'x_clip', None), (((-104, -22, 0), (-34, -22, 42), (-34, -22, 0))[::-1], 'x_clip', None), (((-104, 22, 0), (-34, 22, 0), (-34, 22, 42))[::-1], 'x_clip', None)])
