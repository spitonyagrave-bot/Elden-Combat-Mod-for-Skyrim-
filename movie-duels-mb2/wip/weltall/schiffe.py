# v2.90 Weltraumkarte: Schiffe, Stationen, Asteroiden, Planeten als MD3 mit Texturen. Alles selbst gebaut. schiffe.py ZIEL
import sys, os, math, struct, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HIER = os.path.dirname(os.path.abspath(__file__)); Z = os.path.abspath(sys.argv[1]); P = 'models/ow/weltall'; D = f'{Z}/{P}'; os.makedirs(D, exist_ok=True); os.makedirs(f'{Z}/shaders', exist_ok=True)
alt = open(HIER + '/../coruscant/schiffe.py').read(); i0 = alt.index('class M:'); i1 = alt.index('# ---------- the fighter'); exec(alt[i0:i1])
i2 = alt.index('R = random.Random(5)'); i3 = alt.index("blech('huelle'"); exec(alt[i2:i3])
sin, cos, pi = math.sin, math.cos, math.pi

def scheibe(m, mat, prof, n=40, drumdreh=None):      # turned round z: profile (r, z) from below to above
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        dz, dr = z1 - z0, r1 - r0; l = math.hypot(dz, dr) or 1; nz, nr = -dr / l, dz / l
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            if drumdreh and drumdreh((a + b) / 2): continue
            q = [(r0 * cos(a), r0 * sin(a), z0), (r0 * cos(b), r0 * sin(b), z0), (r1 * cos(b), r1 * sin(b), z1), (r1 * cos(a), r1 * sin(a), z1)]
            m.quad(mat, *q, n=[(nr * cos(w), nr * sin(w), nz) for w in (a, b, b, a)])
def verschoben(dx, dy, dz, f, s=1.0, dreh=0):       # a part built round 0, put somewhere
    h = M(); f(h); c, n = cos(dreh), sin(dreh); r = lambda q: np.array((q[0] * c - q[1] * n, q[0] * n + q[1] * c, q[2]))
    return {k: [([r(p) * s + (dx, dy, dz) for p in a], [r(np.array(v, float)) for v in b], u) for a, b, u in T] for k, T in h.t.items()}
def dazu(m, t):
    for k, T in t.items(): m.t.setdefault(k, []).extend(T)

# ================= YT-2000: round hull, the pilots sit in a pod in the middle of the bow, guns beside it, a turret above and below
y = M(); Rr = 128
offen = lambda a: abs((a + pi) % (2 * pi) - pi) < .40            # the notch of the bow
scheibe(y, 'weiss', [(Rr, 7), (Rr - 6, 13), (92, 22), (60, 27), (34, 29), (0, 29)], 48, None); scheibe(y, 'unten', [(0, -27), (34, -27), (60, -25), (92, -20), (Rr - 6, -13), (Rr, -7)], 48)
scheibe(y, 'dunkel', [(Rr, -7), (Rr - 9, -4), (Rr - 9, 4), (Rr, 7)], 48)
for k in range(24):                                   # machinery in the trench of the rim
    a = 2 * pi * k / 24 + .07
    if offen(a): continue
    dazu(y, verschoben(0, 0, 0, lambda h: h.box('metall', Rr - 12, -6 - k % 3 * 2, -4, Rr - 3 - k % 2 * 2, 6, 4, .5, .5), dreh=a))
def seite(h):                                          # two short cheeks, the pod between them
    top = [(96, 20, 20), (96, 78, 17), (176, 66, 8), (186, 30, 7), (150, 21, 11)]; bot = [(x, w, -z * .85) for x, w, z in top]
    for i in range(1, 4): h.tri('weiss', top[0], top[i], top[i + 1]) if i < 3 else h.tri('weiss', top[0], top[3], top[4]) if i == 3 else None
    for i in range(1, 4): h.tri('unten', bot[0], bot[i + 1], bot[i])
    for i in range(5): j = (i + 1) % 5; h.quad('metall' if i in (2, 3) else 'weiss', bot[i], bot[j], top[j], top[i])
    h.box('rot', 112, 50, 15.2, 160, 58, 13.0, 4, 1) if False else h.quad('rot', (108, 48, 18.4), (156, 48, 12.4), (156, 57, 11.6), (108, 57, 17.8))
    for yy in (40, 47): h.rohr('dunkel', (0, yy, 0), [(178, 1.0), (178, 2.6), (206, 1.7), (206, .8)], 8)                      # the cheek guns
    h.box('dunkel', 118, 30, 14.5, 140, 42, 18, 2, 2); h.box('metall', 20, 60, 24.8, 58, 74, 28, 3, 1.5); h.box('dunkel', -60, 66, 23, -22, 78, 27.5, 3, 2); h.box('metall', -30, 34, 27, -6, 44, 31, 2, 1)
    h.quad('rot', (6, 96, 21.8), (40, 88, 21.8), (44, 99, 20.0), (6, 108, 19.2)); h.quad('rot', (-40, 84, 23.2), (-14, 92, 22.2), (-14, 102, 20.4), (-46, 92, 21.2))
    for x0 in (-86, -74, -62): h.rohr('dunkel', (x0, 0, 0), [(0, 0.1)], 6) if False else None
    h.rohr('metall', (-66, 40, 0), [(-36, 20), (-34, 23), (-10, 24)], 16, z=.55); h.rohr('dunkel', (-66, 40, 0), [(-35, 21), (-37, 19)], 16, z=.55); h.rohr('glut', (-66, 40, 0), [(-36.5, 19), (-36, 19)], 16, ende='glut', z=.55)   # the drive
y.spiegel(seite)
y.box('dunkel', -108, -78, -9, -92, 78, 9, 1, 1)
y.rohr('weiss', (0, 0, 2), [(70, 12), (100, 17), (150, 17), (166, 15)], 16); y.rohr('metall', (0, 0, 2), [(164, 15.4), (168, 15.4)], 16); y.rohr('glas', (0, 0, 2), [(168, 14.8), (178, 13), (190, 8), (195, 3), (196, .5)], 16)
for k in range(8):                                    # the frame of the pod
    w = 2 * pi * k / 8 + pi / 8; f = lambda x, r, d: (x, (r + .5) * cos(w + d), 2 + (r + .5) * sin(w + d))
    for (x0, r0), (x1, r1) in (((168, 14.8), (178, 13)), ((178, 13), (190, 8)), ((190, 8), (195, 3))): y.quad('metall', f(x0, r0, -.06), f(x0, r0, .06), f(x1, r1, .08), f(x1, r1, -.08))
for s in (1, -1):                                     # turrets, four barrels each
    y.rohr('metall', (0, 0, 0), [(0, 0)], 4) if False else None
    scheibe(y, 'metall', [(22, 27 * s), (22, 33 * s), (17, 38 * s), (0, 41 * s)][::s], 14)
    for yy in (-7, 7):
        for zz in (31, 36): y.rohr('dunkel', (0, yy, zz * s), [(8, 1.6), (44, 1.3), (44, .4)], 6)
y.rohr('metall', (-58, 34, 34), [(0, 0.1), (2, 15), (4, 16)], 16) if False else dazu(y, verschoben(-62, 52, 34, lambda h: scheibe(h, 'metall', [(0, 0), (12, 2), (19, 7), (18.5, 7.6), (11, 3.4), (0, 1.6)], 18)))
y.box('metall', -65, 50, 22, -59, 54, 35, 1, 1); y.box('dunkel', -30, -8, 28, 8, 8, 31, 3, 3) if False else None
for a, r in ((2.4, 70), (3.6, 84), (4.1, 60), (1.9, 88), (5.2, 92), (.9, 96)): dazu(y, verschoben(r * cos(a), r * sin(a), 0, lambda h: h.box('dunkel', -8, -5, 21, 8, 5, 27 if r < 80 else 24.5, 1.5, 1.5), dreh=a))
y.quad('positionrot', (0, 127, 1), (-8, 127, 1), (-8, 127, -2), (0, 127, -2)); y.quad('positionrot', (0, -127, -2), (-8, -127, -2), (-8, -127, 1), (0, -127, 1))
y.schreiben('yt2000')

# the inside of the pod round the eye (0,0,0): struts, sill, consoles
c = M()
def stab(m, a, b, d, mat='rahmen'):
    a, b = np.array(a, float), np.array(b, float); v = b - a; v /= np.linalg.norm(v); s = np.cross(v, (0, 0, 1) if abs(v[2]) < .9 else (0, 1, 0)); s /= np.linalg.norm(s); u = np.cross(s, v)
    E = [s * d + u * d, -s * d + u * d, -s * d - u * d, s * d - u * d]
    for i in range(4): j = (i + 1) % 4; m.quad(mat, a + E[i], b + E[i], b + E[j], a + E[j]); m.quad(mat, a + E[j], b + E[j], b + E[i], a + E[i])
RR = [(30, 25), (52, 21), (74, 12), (84, 5)]           # x, radius: rings that get smaller towards the nose
for k in range(8):
    w = 2 * pi * k / 8 + pi / 8
    for (x0, r0), (x1, r1) in zip(RR, RR[1:]): stab(c, (x0, r0 * cos(w), r0 * sin(w)), (x1, r1 * cos(w), r1 * sin(w)), .75 if x0 < 60 else .5)
for x, r in RR[1:]:
    for k in range(16): a, b = 2 * pi * k / 16 + pi / 8, 2 * pi * (k + 1) / 16 + pi / 8; stab(c, (x, r * cos(a), r * sin(a)), (x, r * cos(b), r * sin(b)), .6 if x < 80 else .4)
c0 = c; c = M()      # consoles, set low so the view stays free
for s in (1, -1): c.quad('rahmen', *[(24, s * 11, -13), (50, s * 9, -14), (50, s * 22, -10), (24, s * 26, -7)][::s]); c.quad('konsole', *[(24, s * 12, -12.6), (46, s * 10, -13.4), (46, s * 19, -10.6), (24, s * 23, -7.6)][::s], uv=[(0, 0), (1, 0), (1, 1), (0, 1)][::s])
c.quad('rahmen', (44, 13, -15), (44, -13, -15), (58, -11, -11.5), (58, 11, -11.5)); c.quad('konsole', (45, 11, -14.5), (45, -11, -14.5), (56, -9.5, -11.5), (56, 9.5, -11.5), uv=[(0, 1), (1, 1), (1, 0), (0, 0)]); c.quad('rahmen', (44, -13, -15), (44, 13, -15), (30, 13, -26), (30, -13, -26))

for k, T in c.t.items(): c0.t.setdefault(k, []).extend([([q - (0, 0, 6.5) for q in p9], n9, u9) for p9, n9, u9 in T])
c = c0; c.schreiben('kanzel')

# ================= fighters
t = M(); t.kuppel('grau', (0, 0, 0), (17, 17, 17), 18, 6); t.kuppel('grau', (0, 0, 0), (17, 17, -17), 18, 6)
for T9 in t.t['grau'][len(t.t['grau']) // 2:]: T9[0].reverse(); T9[1].reverse(); T9[2].reverse()
t.rohr('glas', (0, 0, 0), [(13.5, 11), (17.4, 8.5), (17.6, 0.1)], 16); t.rohr('dunkel', (0, 0, 0), [(13, 11.6), (14.5, 11.8), (14.6, 10.6)], 16)
for k in range(8): w = pi * k / 4; t.quad('dunkel', (17.7, 0, 0), (17.7, 8.5 * cos(w), 8.5 * sin(w)), (17.7, 8.5 * cos(w + .14), 8.5 * sin(w + .14)), (17.7, .2, 0))
def tie(h):
    h.rohr('grau', (0, 0, 0), [(0, 0.1)], 4) if False else None
    for i in range(10): a, b = 2 * pi * i / 10, 2 * pi * (i + 1) / 10; f = lambda r, w, yy: (r * cos(w), yy, r * sin(w)); h.quad('grau', f(9, a, 14), f(5, a, 40), f(5, b, 40), f(9, b, 14))
    S = [(24, 48), (44, 0), (24, -48), (-24, -48), (-44, 0), (-24, 48)]
    for i in range(6):
        j = (i + 1) % 6; a, b = S[i], S[j]
        for yy, r in ((41.2, 0), (43.4, 1)):
            q = [(0, yy, 0), (a[0], yy, a[1]), (b[0], yy, b[1])]; h.tri('solar', *(q if r else q[::-1]), uv=[(p[0] / 30, p[2] / 30) for p in (q if r else q[::-1])])
        A, B = np.array((a[0], 42.3, a[1])), np.array((b[0], 42.3, b[1])); stab(h, A, B, 2.0, 'grau'); stab(h, (0, 42.3, 0), A, 1.5, 'grau')
    h.kuppel('grau', (0, 42, 0), (6, 6, 6), 8, 3); h.box('dunkel', 12, 4, -11, 19, 6, -9)
t.spiegel(tie); t.rohr('rotglut', (0, 5, -4), [(-16.8, 2), (-16.7, 2)], 8, ende='rotglut'); t.rohr('rotglut', (0, -5, -4), [(-16.8, 2), (-16.7, 2)], 8, ende='rotglut'); t.schreiben('tie')

x = M()
x.rohr('weiss', (0, 0, 0), [(-48, 9), (-46, 11), (0, 11.5), (30, 9), (78, 5), (92, 3.4), (96, 1)], 8, z=.8); x.rohr('dunkel', (0, 0, 0), [(-47, 9), (-48, 9), (-48, .1)], 8, z=.8); x.kuppel('glas', (6, 0, 6), (17, 6, 8), 12, 4); x.kuppel('droide', (-16, 0, 7), (5, 5, 6), 10, 4)
def fluegel(h):
    for s in (1, -1):
        def w(q, d): return (q[0], q[1], s * (3 + (q[1] - 9) * .27) + d)
        pl = [(-10, 9), (-44, 9), (-44, 82), (-26, 82)]; o = [w(q, 1.2) for q in pl]; u = [w(q, -1.2) for q in pl]; h.quad('weiss', *o); h.quad('weiss', *u[::-1])
        for i in range(4): j = (i + 1) % 4; h.quad('metall', u[j], u[i], o[i], o[j])
        r = [(-14, 22), (-44, 22), (-44, 32), (-15, 32)]; h.quad('rot', *[w(q, 1.5) for q in r]); h.quad('rot', *[w(q, -1.5) for q in r][::-1])
        h.rohr('metall', (0, 15, s * 7.6), [(-56, 5), (-54, 6.4), (-34, 6.6), (-8, 6)], 12); h.rohr('dunkel', (0, 15, s * 7.6), [(-8, 6), (-9, 1)], 12); h.rohr('rotglut', (0, 15, s * 7.6), [(-55.5, 4.6), (-55, 4.6)], 12, ende='rotglut')
        h.rohr('metall', (0, 83, s * 23), [(-46, 1), (-45, 3), (-8, 2.6), (34, 1.6), (44, 1.1), (44, .2)], 8)
x.spiegel(fluegel); x.schreiben('xwing')

v = M()      # Vulture droid: narrow head, two pairs of split wings
v.rohr('braun', (4, 0, 0), [(-30, 5), (-24, 9), (8, 9), (30, 5), (38, 2)], 10, z=.7); v.kuppel('braun', (30, 0, 1), (12, 6, 5), 10, 3); v.box('rotglut', 40, -4, 1, 41.4, -2, 2.4); v.box('rotglut', 40, 2, 1, 41.4, 4, 2.4)
def vul(h):
    for s in (1, -1):
        o = [(26, 8, s * 3), (-20, 8, s * 3), (-34, 44, s * 9), (30, 40, s * 8)]; u = [(a, b, z2 + 2.4) for a, b, z2 in o]; h.quad('braun', *u[::-1]); h.quad('dunkel', *o); [h.quad('metall', o[i], o[(i + 1) % 4], u[(i + 1) % 4], u[i]) for i in range(4)]
        h.quad('blau', (10, 28, s * 6.4 + 2.9), (-26, 28, s * 6.4 + 2.9), (-22, 20, s * 5.3 + 2.8), (4, 20, s * 5.3 + 2.8)); h.rohr('dunkel', (0, 40, s * 8 + 1), [(26, 1.8), (44, 1.2), (44, .2)], 6)
    h.rohr('metall', (0, 10, 0), [(-36, 3), (-34, 4.6), (-14, 4)], 8); h.rohr('glut', (0, 10, 0), [(-35.5, 3.2), (-35, 3.2)], 8, ende='glut')
v.spiegel(vul); v.schreiben('vulture')

n = M()      # V-wing: wedge with the pilot in front, big fins on the wing tips
n.rohr('weiss', (0, 0, 0), [(-34, 8), (-30, 11), (10, 10), (44, 5), (60, 2)], 10, z=.7); n.kuppel('glas', (14, 0, 5), (15, 6, 7), 12, 4); n.kuppel('droide', (-8, 0, 6), (5, 5, 5), 10, 3)
def vwing(h):
    o = [(16, 8, 2), (-34, 8, 2), (-32, 40, 2), (-6, 40, 2)]; u = [(a, b, -2) for a, b, _ in o]; h.quad('weiss', *o[::-1]); h.quad('unten', *u); [h.quad('rot', u[(i + 1) % 4], u[i], o[i], o[(i + 1) % 4]) for i in range(4)]
    h.quad('rot', (1, 26, 2.4), (-32, 26, 2.4), (-32, 18, 2.4), (6, 18, 2.4))
    for s in (1, -1): F = [(10, 40, 0), (-30, 40, 0), (-44, 43, s * 34), (-24, 43, s * 34)]; h.quad('weiss', *F); h.quad('weiss', *[(a, b + .1, z2) for a, b, z2 in F][::-1]); h.quad('rot', *[(a, 41.7, z2) for a, z2 in ((-6, s * 16), (-37, s * 16), (-39, s * 22), (-12, s * 22))]); h.quad('rot', *[(a, 42.6, z2) for a, z2 in ((-6, s * 16), (-37, s * 16), (-39, s * 22), (-12, s * 22))][::-1])
    h.rohr('metall', (0, 40, 0), [(-32, 3), (-30, 4.4), (12, 4), (40, 1.4), (40, .3)], 8); h.rohr('glut', (0, 7, 0), [(-35.6, 4.6), (-35, 4.6)], 10, ende='glut')
n.spiegel(vwing); n.schreiben('vwing')

p = M()      # pirates: a patched fat fighter
p.rohr('rost', (0, 0, 0), [(-44, 12), (-38, 17), (6, 18), (34, 12), (48, 5), (50, .5)], 10, z=.75); p.kuppel('glas', (20, 0, 7), (13, 8, 8), 10, 4); p.box('gelb', -30, -5, 12, 2, 5, 15, 3, 1)
def pirat(h):
    o = [(10, 14, 0), (-34, 14, 0), (-44, 62, -10), (-18, 62, -10)]; o = [(a, b, c9 + 2) for a, b, c9 in o]; u = [(a, b, c9 - 4) for a, b, c9 in o]; h.quad('rost', *o[::-1]); h.quad('dunkel', *u); [h.quad('metall', u[(i + 1) % 4], u[i], o[i], o[(i + 1) % 4]) for i in range(4)]; h.quad('gelb', (-9, 44, -3.6), (-40, 44, -3.6), (-38, 34, -1.6), (-4, 34, -1.6))
    h.rohr('dunkel', (0, 62, -10), [(-40, 3), (-10, 3.4), (28, 1.8), (28, .4)], 8); h.rohr('metall', (0, 20, 4), [(-54, 7), (-50, 9), (-22, 9), (-8, 5)], 12); h.rohr('rotglut', (0, 20, 4), [(-53.4, 6.8), (-53, 6.8)], 12, ende='rotglut')
p.spiegel(pirat); p.schreiben('pirat')

# ================= big ones (drawn many times larger)
f = M()      # freighter: spine with containers
f.box('metall', -170, -12, -12, 120, 12, 12); f.box('weiss', 110, -34, -24, 170, 34, 26, 16, 8); f.box('glas', 158, -22, 4, 164, 22, 14, 1, 1); f.box('weiss', -210, -44, -34, -150, 44, 34, 8, 6)
for i in range(4):
    for s in (1, -1):
        for zz in (0, 1): x0 = -140 + i * 62; f.box(('rost', 'blau', 'gelb', 'grau')[(i * 2 + zz + (s > 0)) % 4], x0, s * 30 - 17, zz * 30 - 29, x0 + 56, s * 30 + 17, zz * 30 - 1, 1, 1)
for a, b in ((-26, -16), (26, -16), (-26, 16), (26, 16)): f.rohr('dunkel', (0, a, b), [(-224, 12), (-206, 14)], 12); f.rohr('glut', (0, a, b), [(-222, 11.5), (-221.5, 11.5)], 12, ende='glut')
f.schreiben('frachter')

def keil(L, B, H, mats, name, turm):      # a wedge with a city on its back
    k = M(); nase, l, r = (L * .56, 0, 0), (-L * .44, B, 0), (-L * .44, -B, 0); o1, o2, o3 = (L * .40, 0, H * .10), (-L * .42, B * .55, H * .42), (-L * .42, -B * .55, H * .42)
    e = H * .035
    for s in (1, -1):
        T = lambda q: (q[0], q[1], q[2] * s + e * s)
        w = s if s > 0 else -.72
        TT = lambda q: (q[0], q[1], q[2] * w + e * s)
        fl = [(nase, l, o2, o1), (nase, o1, o3, r)]
        for q in fl:
            q = [TT(a) for a in q]; k.quad(mats[0], *(q if s > 0 else q[::-1]), uv=[(a[0] / 90, a[1] / 90) for a in (q if s > 0 else q[::-1])])
        q = [TT(o1), TT(o2), TT(o3)]; k.tri(mats[0], *(q if s > 0 else q[::-1]), uv=[(a[0] / 90, a[1] / 90) for a in (q if s > 0 else q[::-1])])
        q = [TT(l), TT(r), TT(o3), TT(o2)]; k.quad('dunkel', *(q if s > 0 else q[::-1]))
    for a, b in ((nase, l), (r, nase)): k.quad('fenster', (*a[:2], -e), (*b[:2], -e), (*b[:2], e), (*a[:2], e), uv=[(0, 0), (12, 0), (12, 1), (0, 1)]); 
    k.quad('dunkel', (*l[:2], -e), (*r[:2], -e), (*r[:2], e), (*l[:2], e))
    def st(x0, x1, b0, z0, z1, mat=mats[0]): k.box(mat, x0, -b0, z0, x1, b0, z1, (x1 - x0) * .05, b0 * .08)
    st(-L * .40, L * .06, B * .34, H * .22, H * .50); st(-L * .38, -L * .06, B * .24, H * .48, H * .66)
    for s in (1, -1):
        k.quad('fenster', *[(-L * .39, s * B * .335, H * .33), (L * .04, s * B * .335, H * .33), (L * .04, s * B * .33, H * .37), (-L * .39, s * B * .33, H * .37)][::-s], uv=[(0, 0), (6, 0), (6, 1), (0, 1)][::-s])
        for i in range(7): xx = L * (.30 - .1 * i); k.box('metall', xx - 5, s * B * (.10 + .10 * i) - 5, H * (.12 + .045 * i), xx + 5, s * B * (.10 + .10 * i) + 5, H * (.20 + .045 * i), 1, 1)
    turm(k, L, B, H, st)
    for yy, rr in ((0, .17), (-.42, .13), (.42, .13)): k.rohr('metall', (0, yy * B, 0), [(-L * .50, H * rr), (-L * .43, H * rr * 1.15)], 16); k.rohr('glut', (0, yy * B, 0), [(-L * .495, H * rr * .93), (-L * .494, H * rr * .93)], 16, ende='glut')
    k.schreiben(name)
def tisd(k, L, B, H, st):
    st(-L * .34, -L * .24, B * .10, H * .62, H * .96); st(-L * .345, -L * .25, B * .30, H * .94, H * 1.10); k.quad('fenster', (-L * .249, B * .24, H * 1.0), (-L * .249, -B * .24, H * 1.0), (-L * .249, -B * .24, H * 1.03), (-L * .249, B * .24, H * 1.03), uv=[(0, 0), (3, 0), (3, 1), (0, 1)])
    for s in (1, -1): k.kuppel('metall', (-L * .30, s * B * .20, H * 1.09), (H * .10,) * 3, 10, 4)
def tven(k, L, B, H, st):
    for s in (1, -1):
        k.box('weiss', -L * .36, s * B * .16 - B * .05, H * .6, -L * .27, s * B * .16 + B * .05, H * .98, 3, 2); k.box('weiss', -L * .37, s * B * .16 - B * .13, H * .96, -L * .27, s * B * .16 + B * .13, H * 1.10, 3, 3)
    k.quad('rot', (L * .40, B * .012, H * .145), (-L * .05, B * .30, H * .39), (-L * .05, B * .12, H * .52) if False else (-L * .02, B * .16, H * .40), (L * .38, 0, H * .155)); k.quad('rot', (L * .40, -B * .012, H * .145), (L * .38, 0, H * .155), (-L * .02, -B * .16, H * .40), (-L * .05, -B * .30, H * .39))
keil(860, 270, 150, ['grau'], 'zerstoerer', tisd); keil(860, 210, 140, ['weiss'], 'venator', tven)

g = M()      # frigate of the Separatists: a long fish with a fork at the bow
g.rohr('braun', (0, 0, 0), [(-330, 26), (-300, 52), (-120, 60), (40, 40), (190, 26), (300, 34), (380, 16), (400, 2)], 14, z=.8); g.box('blau', -240, -20, 40, 20, 20, 64, 40, 6); g.box('braun', -200, -6, 60, -120, 6, 130, 24, 2); g.box('braun', -230, -8, -140, -130, 8, -40, 6, 1)
def fre(h):
    h.box('braun', -290, 40, -8, -90, 120, 8, 30, 4); h.rohr('metall', (0, 78, 0), [(-350, 20), (-340, 26), (-250, 24), (-220, 10)], 12); h.rohr('glut', (0, 78, 0), [(-349, 19), (-348, 19)], 12, ende='glut'); h.box('braun', 230, 24, -12, 420, 36, 12, 20, 3); h.quad('fenster', (-110, 49.6, 6), (30, 34.5, 6), (30, 34, 12), (-110, 49, 12), uv=[(0, 0), (4, 0), (4, 1), (0, 1)])
g.spiegel(fre); g.rohr('glut', (0, 0, 0), [(-329, 24), (-328, 24)], 14, ende='glut', z=.8); g.schreiben('fregatte')

s = M()      # station: a hub, two rings, spokes, arms to dock
scheibe(s, 'weiss', [(0, -300), (16, -290), (24, -200), (60, -180), (70, -90), (110, -70), (118, 0), (110, 60), (70, 80), (56, 170), (20, 190), (12, 330), (0, 336)], 28); scheibe(s, 'fenster', [(119, -24), (119.5, 8)], 28); scheibe(s, 'fenster', [(66, -150), (68, -120)], 28)
for Rg, zr, w in ((330, 0, 26), (220, 110, 16)): scheibe(s, 'grau', [(Rg - w, zr), (Rg - w * .5, zr - w), (Rg + w * .5, zr - w), (Rg + w, zr), (Rg + w * .5, zr + w), (Rg - w * .5, zr + w), (Rg - w, zr)], 40); scheibe(s, 'fenster', [(Rg + w * .98, zr - 3), (Rg + w * .98, zr + 5)], 40)
for i in range(6): a = 2 * pi * i / 6; stab(s, (100 * cos(a), 100 * sin(a), 0), (310 * cos(a), 310 * sin(a), 0), 8, 'metall'); stab(s, (60 * cos(a), 60 * sin(a), 110), (210 * cos(a), 210 * sin(a), 110), 5, 'metall') if i % 2 else None
for i in range(4): a = 2 * pi * i / 4 + pi / 4; stab(s, (350 * cos(a), 350 * sin(a), 0), (440 * cos(a), 440 * sin(a), 0), 11, 'weiss'); dazu(s, verschoben(446 * cos(a), 446 * sin(a), 0, lambda h: h.kuppel('blaulicht', (0, 0, 0), (9, 9, 9), 8, 3)))
s.schreiben('station')

q = random.Random(11)
def fels(name, seed, n=16, m=10, streck=(1, .8, .7)):
    rs9 = np.random.RandomState(seed); K = [(rs9.randn(3) / 1.0, rs9.rand() * 6.28, .30 / (1 + i * .35)) for i in range(9)]; o = M()
    def h(a, e): d = np.array((cos(a) * cos(e), sin(a) * cos(e), sin(e))); r = 100 * (1 + sum(k * math.sin(np.dot(v9, d) * (1.4 + i * .5) + ph) for i, (v9, ph, k) in enumerate(K)) * .55); return d * r * streck
    G = [[h(2 * pi * i / n, -pi / 2 + pi * j / m) for j in range(m + 1)] for i in range(n + 1)]
    for i in range(n):
        for j in range(m): a, b, c9, d = G[i][j], G[(i + 1) % n][j], G[(i + 1) % n][j + 1], G[i][j + 1]; o.quad('fels', a, b, c9, d, uv=[(i / 5, j / 3), ((i + 1) / 5, j / 3), ((i + 1) / 5, (j + 1) / 3), (i / 5, (j + 1) / 3)], n=[w / np.linalg.norm(w) for w in (a, b, c9, d)])
    return o
for i, sk in enumerate(((1, .8, .7), (.7, 1, .8), (1.1, .6, .9))): fels('', i + 1, streck=sk).schreiben(f'fels{i}')
b = fels('', 9, 22, 14, (1.6, 1.2, 1.0)); b.box('metall', -40, -40, 90, 60, 40, 130, 10, 8); b.box('fenster', -30, -42, 104, 50, 42, 112); b.box('rost', 150, -40, -20, 220, 40, 40, 6, 6); b.quad('blaulicht', (221, -26, -10), (221, 26, -10), (221, 26, 26), (221, -26, 26)); stab(b, (0, 0, 120), (0, 0, 230), 5, 'metall'); b.kuppel('rotglut', (0, 0, 232), (8, 8, 8), 8, 3); b.schreiben('nest')
k = M(); k.box('gelb', -20, -14, -14, 20, 14, 14, 2, 2); k.box('dunkel', -21, -5, -15, 21, 5, 15, 1, 1); k.kuppel('blaulicht', (0, 0, 14), (4, 4, 4), 8, 3); k.schreiben('kiste')
k = M(); k.rohr('metall', (0, 0, 0), [(-60, 4), (-40, 9), (40, 9), (60, 4)], 8); [stab(k, (0, 0, 0), (0, 70 * cos(a), 70 * sin(a)), 3, 'grau') for a in (0, 2.09, 4.19)]; k.kuppel('rotglut', (0, 0, 0), (14, 14, 14), 10, 4); k.schreiben('boje')

k = M(); scheibe(k, 'metall', [(24, 0), (24, 8), (18, 20), (0, 22)], 12); [k.rohr('dunkel', (0, yy, 14), [(10, 3), (52, 2.2), (52, .2)], 8) for yy in (-8, 8)]; k.box('rot', -14, -6, 18, 4, 6, 25, 2, 1); k.schreiben('turm')      # looks along x

# the Death Star is a planet with its own picture; every planet is one ball, 480 across, with the picture of its surface
def ball(bild, n=40, m=20):
    o = M(); R9 = 240
    for i in range(n):
        for j in range(m):
            f9 = lambda i, j: (lambda a, e: np.array((cos(a) * cos(e), sin(a) * cos(e), sin(e))))(2 * pi * i / n, -pi / 2 + pi * j / m); Q = [f9(i, j), f9(i + 1, j), f9(i + 1, j + 1), f9(i, j + 1)]; U = [(i / n, 1 - j / m), ((i + 1) / n, 1 - j / m), ((i + 1) / n, 1 - (j + 1) / m), (i / n, 1 - (j + 1) / m)]
            o.quad(bild, *[w * R9 for w in Q], uv=U, n=Q)
    o.schreiben('ball_' + bild[2:])
exec(open(HIER + '/planeten.py').read())

# ================= textures
blech('weiss', (.74, .73, .69)); blech('grau', (.50, .52, .55), teil=8); blech('unten', (.42, .42, .42), teil=7); blech('dunkel', (.12, .12, .13), teil=8); blech('metall', (.38, .38, .40), teil=7); blech('rot', (.55, .13, .10), ab=.2, teil=4); blech('blau', (.18, .27, .46), ab=.16); blech('gelb', (.72, .52, .14), ab=.2); blech('braun', (.42, .36, .30), teil=6); blech('rost', (.44, .29, .20), ab=.3, teil=8); blech('rahmen', (.17, .17, .18), teil=4); blech('droide', (.70, .72, .78), teil=4)
yy, xx = np.mgrid[0:128, 0:128]; a = np.ones((128, 128, 3)) * (.035, .04, .06); a[(yy % 8 == 0)] = (.10, .10, .13); a[:, ::32] = (.16, .16, .18); Image.fromarray((a * 255).astype(np.uint8)).save(f'{D}/solar.jpg', quality=92)
a = np.zeros((32, 256, 3)); rr = random.Random(3)
for i in range(64):
    for j in range(4):
        if rr.random() < .55: a[j * 8 + 2:j * 8 + 5, i * 4 + 1:i * 4 + 3] = np.array((1, .86, .62)) * rr.choice((.35, .7, 1))
Image.fromarray((np.clip(a + .04, 0, 1) * 255).astype(np.uint8)).save(f'{D}/fenster.jpg', quality=94)
a = np.zeros((128, 256, 3)) + (.025, .03, .038); a[::32] = a[:, ::64] = (.06, .065, .075)
for i in range(4):
    for j in range(4):
        x9, y9 = i * 64, j * 32; k = rr.random()
        if k < .35: a[y9 + 6:y9 + 26, x9 + 8:x9 + 56] = (.02, .07, .10); a[y9 + 15:y9 + 17, x9 + 10:x9 + 10 + rr.randint(10, 44)] = (.2, .7, .9); a[y9 + 21:y9 + 22, x9 + 10:x9 + 40] = (.1, .35, .45)      # a screen
        else:
            for p in range(6):
                for q9 in range(3): a[y9 + 7 + q9 * 7:y9 + 10 + q9 * 7, x9 + 9 + p * 8:x9 + 13 + p * 8] = rr.choice(((.9, .4, .1), (.75, .12, .08), (.75, .75, .65), (.08, .08, .09), (.08, .08, .09), (.08, .08, .09), (.08, .08, .09)))
Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{D}/konsole.jpg', quality=94)
n9 = np.clip(.42 + rausch(256, 8, .3) + rausch(256, 24, .25) + rausch(256, 90, .2), 0, 1)[..., None] * (1, .93, .84); Image.fromarray((n9 * 255).astype(np.uint8)).save(f'{D}/fels.jpg', quality=90)
yy, xx = np.mgrid[0:64, 0:64] / 63 - .5; qq = np.hypot(xx, yy) * 2
def bild(n, a): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{D}/{n}.jpg', quality=94)
k9 = np.clip(1.15 - qq, 0, 1)[..., None]; bild('glut', k9 ** .6 * (.35, .62, 1) + np.clip(.62 - qq, 0, 1)[..., None] * 1.6); bild('rotglut', k9 ** .6 * (1, .34, .16) + np.clip(.6 - qq, 0, 1)[..., None] * 1.4)
s9 = np.clip(1 - qq, 0, 1) ** 2.2; bild('schein', np.repeat(s9[..., None], 3, 2)); yy2, xx2 = np.mgrid[0:128, 0:128] / 127 - .5; q2 = np.hypot(xx2, yy2) * 2
ho = np.where(q2 < .80, np.clip((q2 - .60) / .20, 0, 1) ** 2 * .55, np.clip((1 - q2) / .20, 0, 1) ** 2.2); bild('hof', np.repeat(ho[..., None], 3, 2))
yy3, xx3 = np.mgrid[0:32, 0:256]; vv = np.clip(1 - np.abs(yy3 / 31 - .5) * 2, 0, 1); uu = xx3 / 255; bild('strahl', (vv ** 1.4 * np.clip(np.minimum(uu, 1 - uu) * 7, 0, 1) * 1.1)[..., None] * (1, 1, 1))
e = np.zeros((64, 64, 3)); e += (.03, .04, .06); e[:22] += np.linspace(.5, .05, 22)[:, None, None] * np.array((.7, .8, 1)); bild('spiegel', e)
wi = np.arctan2(yy2, xx2); kn = sum(np.sin(wi * k + p9) * .12 for k, p9 in ((3, .4), (7, 2.1), (11, 4.0), (19, 1.0))); fe = np.clip(1.15 - q2 * (1.25 + kn), 0, 1); bild('feuer', (fe[..., None] ** (.7, 1.5, 3.2)) * (1.2, 1.0, .9)); ri = np.exp(-((q2 - .82) / .07) ** 2); bild('welle', np.repeat(ri[..., None], 3, 2) * (1, .8, .6))
o = '// v2.90 Weltraumkarte: Schiffe, Planeten, Lichter\n'
def sh(n, *z): global o; o += f'{P}/{n}\n{{\n' + ''.join('\t' + a.replace('\n', '\n\t') + '\n' for a in z) + '}\n'
def st(*z): return '{\n' + ''.join('\t' + a + '\n' for a in z) + '}'
env = st(f'map {P}/spiegel', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .16 .16 .18 )', 'tcGen environment')
for n9 in ('weiss', 'grau', 'unten', 'dunkel', 'metall', 'rot', 'blau', 'gelb', 'braun', 'rost', 'droide', 'fels', 'solar'): sh(n9, *(['cull none'] if n9 in ('solar',) else []), st(f'map {P}/{n9}', 'rgbGen lightingDiffuse'), st(f'map {P}/{n9}', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .17 .18 .22 )'), *([env] if n9 not in ('dunkel', 'fels', 'solar') else []))
sh('rahmen', 'cull none', st(f'map {P}/rahmen', 'rgbGen const ( .62 .64 .70 )')); sh('konsole', 'cull none', st(f'map {P}/konsole', 'rgbGen wave sin .72 .05 0 .7', 'glow'))
sh('glas', st('map $whiteimage', 'rgbGen const ( .02 .03 .045 )'), st(f'map {P}/spiegel', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .8 .8 .8 )', 'tcGen environment'))
for n9 in ('glut', 'rotglut'): sh(n9, 'cull none', st(f'map {P}/{n9}', 'rgbGen identity', 'glow'))
sh('fenster', 'cull none', st(f'map {P}/fenster', 'rgbGen identity', 'glow')); sh('positionrot', 'cull none', st('map $whiteimage', 'rgbGen wave square .5 .5 0 .8', 'glow')); sh('blaulicht', 'cull none', st('map $whiteimage', 'rgbGen const ( .35 .66 1 )', 'glow'))
for n9 in ('schein', 'hof', 'fern', 'strahl', 'feuer', 'welle'): sh(n9, 'cull none', st(f"clampmap {P}/{'schein' if n9 == 'fern' else n9}", 'blendFunc GL_ONE GL_ONE', 'rgbGen vertex', 'glow'))
for n9 in PL: sh('p_' + n9, st(f'map {P}/p_{n9}', 'rgbGen lightingDiffuse'), st(f'map {P}/p_{n9}', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .06 .06 .08 )'), *([st(f'map {P}/n_{n9}', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .75 .75 .75 )' if n9 in ('mustafar', 'todesstern') else 'rgbGen const ( .42 .42 .42 )', 'glow')] if os.path.exists(f'{D}/n_{n9}.jpg') else []))
open(f'{Z}/shaders/ow_weltall.shader', 'w').write(o)
