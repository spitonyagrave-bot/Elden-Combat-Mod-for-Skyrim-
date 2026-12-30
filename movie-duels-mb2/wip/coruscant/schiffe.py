# v2.83 Jedi-Jaeger (Pfeilform der Klonkriege, eigenes Modell), vier Gleiter, Rennring, Sendung als MD3. schiffe.py ZIEL
import sys, os, math, struct, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Z = os.path.abspath(sys.argv[1]); P = 'models/ow/jaeger'; D = f'{Z}/{P}'; os.makedirs(D, exist_ok=True); os.makedirs(f'{Z}/shaders', exist_ok=True)
class M:
    def __init__(s): s.t = {}
    def tri(s, m, a, b, c, uv=None, n=None):
        a, b, c = [np.array(q, float) for q in (a, b, c)]; k = np.cross(b - a, c - a); l = np.linalg.norm(k)
        if l < 1e-6: return
        k = k / l; uv = uv or [(q[0] / 128, q[1] / 128) if abs(k[2]) > .45 else (q[0] / 128, q[2] / 128) for q in (a, b, c)]
        s.t.setdefault(m, []).append(([a, b, c], n or [k] * 3, uv))
    def quad(s, m, a, b, c, d, uv=None, n=None): s.tri(m, a, b, c, uv and (uv[0], uv[1], uv[2]), n and [n[0], n[1], n[2]]); s.tri(m, a, c, d, uv and (uv[0], uv[2], uv[3]), n and [n[0], n[2], n[3]])
    def spiegel(s, f):      # the same thing on both sides
        h = M(); f(h)
        for m, T in h.t.items():
            for p, n, uv in T:
                s.t.setdefault(m, []).append((p, n, uv)); s.t[m].append(([q * (1, -1, 1) for q in p][::-1], [q * (1, -1, 1) for q in n][::-1], list(uv)[::-1]))
    def box(s, m, x0, y0, z0, x1, y1, z1, sx=0, sz=0):   # sx, sz: the top is that much smaller
        u = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]; o = [(x0 + sx, y0 + sz, z1), (x1 - sx, y0 + sz, z1), (x1 - sx, y1 - sz, z1), (x0 + sx, y1 - sz, z1)]
        s.quad(m, *o); s.quad(m, *u[::-1])
        for i in range(4): j = (i + 1) % 4; s.quad(m, u[i], u[j], o[j], o[i])
    def rohr(s, m, a, ringe, n=12, ende=None, z=1.0):      # along x: rings (x, r)
        a = np.array(a, float); q = lambda x, r, w: a + (x, r * math.cos(w), r * z * math.sin(w)); W = [2 * math.pi * i / n for i in range(n)]
        for (x0, r0), (x1, r1) in zip(ringe, ringe[1:]):
            for i in range(n):
                w0, w1 = W[i], W[i] + 2 * math.pi / n; g = (r0 - r1) / ((x1 - x0) or 1e-3); k = lambda w: np.array((g, math.cos(w), math.sin(w))) / math.sqrt(g * g + 1)
                s.quad(m, q(x0, r0, w0), q(x0, r0, w1), q(x1, r1, w1), q(x1, r1, w0), n=[k(w0), k(w1), k(w1), k(w0)])
        if ende:
            x, r = ringe[0]
            for i in range(n): s.tri(ende, q(x, 0, 0), q(x, r, W[i] + 2 * math.pi / n), q(x, r, W[i]), uv=[(.5, .5), (.5 + .5 * math.cos(W[i] + 2 * math.pi / n), .5 + .5 * math.sin(W[i] + 2 * math.pi / n)), (.5 + .5 * math.cos(W[i]), .5 + .5 * math.sin(W[i]))])
    def kuppel(s, m, c, r, n=12, k=5, w0=0.0):
        c, r = np.array(c, float), np.array(r, float); f = lambda i, j: (lambda a, e: (c + r * (math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)), np.array((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) / r))(2 * math.pi * i / n, w0 + (math.pi / 2 - w0) * j / k)
        for i in range(n):
            for j in range(k):
                q = [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]; N = [a[1] / np.linalg.norm(a[1]) for a in q]; s.quad(m, *[a[0] for a in q], n=N)
    def schreiben(s, name):
        fl = b''; nf = 0; alle = []
        for m, T in s.t.items():
            for o9 in range(0, len(T), 320):
                v = {}; tri = []
                for p, n, uv in T[o9:o9 + 320]: tri.append([v.setdefault((tuple(round(float(c), 2) for c in p[a]), tuple(round(float(c), 2) for c in n[a]), (round(float(uv[a][0]), 3), round(float(uv[a][1]), 3))), len(v)) for a in range(3)][::-1])
                assert len(v) < 1000; alle += [q for q, _, _ in v]; nf += 1
                def nrm(n): l = math.sqrt(sum(c * c for c in n)) or 1; x, y, z = [c / l for c in n]; return (int(math.atan2(y, x) * 255 / (2 * math.pi)) & 255) << 8 | (int(math.acos(max(-1, min(1, z))) * 255 / (2 * math.pi)) & 255)
                A = b''.join(struct.pack('<3i', *t) for t in tri); S = f'{P}/{m}'.encode().ljust(64, b'\0') + struct.pack('<i', 0); U = b''.join(struct.pack('<2f', *u) for _, _, u in v)
                X = b''.join(struct.pack('<3hH', *[round(c * 64) for c in q], nrm(k)) for q, k, _ in v); o = 108; oS = o + len(A); oU = oS + len(S); oX = oU + len(U)
                fl += b'IDP3' + (m[:50] + str(nf)).encode().ljust(64, b'\0') + struct.pack('<10i', 0, 1, 1, len(v), len(tri), o, oS, oU, oX, oX + len(X)) + A + S + U + X
        lo = [min(p[i] for p in alle) for i in range(3)]; hi = [max(p[i] for p in alle) for i in range(3)]; assert max(map(abs, lo + hi)) < 500
        fr = struct.pack('<10f', *lo, *hi, 0, 0, 0, max(math.dist((0, 0, 0), p) for p in alle)) + b'f'.ljust(16, b'\0')
        open(f'{D}/{name}.md3', 'wb').write(b'IDP3' + struct.pack('<i', 15) + f'{P}/{name}.md3'.encode().ljust(64, b'\0') + struct.pack('<9i', 0, 1, 0, nf, 0, 108, 164, 164, 164 + len(fl)) + fr + fl)
        print(name, sum(map(len, s.t.values())), 'tris', [round(a) for a in lo + hi])

# ---------- the fighter: a flat arrow head, 220 long
j = M()
ST = [(132, 1.5, 1.6, 1.2), (118, 6, 3.2, 2.2), (92, 13, 5.2, 3.4), (62, 21, 7.4, 4.8), (34, 29, 9.4, 6.0), (8, 37, 11, 7.0), (-22, 46, 12, 7.6), (-50, 55, 12, 7.6), (-66, 60, 11.4, 7.2)]   # x, half width, top, bottom
YF = [0, .24, .33, .36, .62, .74, .97, 1.0]          # cross section
def quer(x, w, h, b):
    hz = [h, h * .97, h * .90, h * .60, h * .50, h * .42, 2.0, 0.0]; return [(x, w * f, z) for f, z in zip(YF, hz)], [(x, w * f, z) for f, z in zip((0, .3, .62, 1.0), (-b, -b * .98, -b * .55, 0))]
def rumpf(h):
    for i in range(len(ST) - 1):
        (oa, ua), (ob, ub) = quer(*ST[i]), quer(*ST[i + 1])
        for k in range(len(YF) - 1):
            m = 'dunkel' if k == 2 else 'lack' if (k == 4 and i >= 2) or (k in (3, 5) and i in (5,)) or (k in (0, 1) and i in (1, 2)) or (k == 6 and i > 3) else 'huelle'
            h.quad(m, oa[k], oa[k + 1], ob[k + 1], ob[k])
        for k in range(3): h.quad('unten' if k else 'huelle', ua[k + 1], ua[k], ub[k], ub[k + 1])
    o, u = quer(*ST[-1])        # the stern
    for k in range(len(YF) - 1): h.tri('dunkel', (-66, 0, 0), o[k], o[k + 1])
    for k in range(3): h.tri('dunkel', (-66, 0, 0), u[k + 1], u[k])
    h.quad('huelle', (-66, 60, 0), (-66, 46, 3), (-94, 50, 1), (-90, 57, 0)); h.quad('unten', (-66, 60, 0), (-90, 57, 0), (-94, 50, -1), (-66, 46, -3)); h.quad('dunkel', (-66, 46, 3), (-66, 46, -3), (-94, 50, -1), (-94, 50, 1))   # wing tips reach back
    h.rohr('metall', (0, 22, 1.5), [(-92, 6.2), (-90, 8.2), (-70, 9.2), (-52, 8.4), (-34, 3.0)], 14); h.rohr('dunkel', (0, 22, 1.5), [(-88, 6.0), (-91.5, 6.0)], 14); h.rohr('glut', (0, 22, 1.5), [(-88.5, 5.8), (-88, 5.8)], 14, ende='glut')
    for x in (-60, -68, -76, -84): h.rohr('dunkel', (0, 22, 1.5), [(x, 9.35), (x + 2.2, 9.35)], 14)
    h.box('metall', 40, 13, 8.2, 58, 15.2, 9.8, 3, .4); h.box('dunkel', -44, 30, 8.6, -18, 33, 10.2, 4, .5); h.box('metall', -48, 38, 6.8, -30, 44, 8.6, 3, 1)
    for x in range(-14, 30, 9): h.box('dunkel', x, 15.5, 8.2, x + 5, 19.5, 9.7, .6, .6)      # louvres
    h.box('lack', -72, 11.4, 9, -40, 13, 20, 9, .4)                                       # two low fins behind the pilot
    h.quad('positionrot', (-60, 58.6, .8), (-66, 60.4, .8), (-66, 60.4, -.8), (-60, 58.6, -.8))
j.spiegel(rumpf)
j.kuppel('glas', (-18, 0, 9.5), (26, 8.6, 11.5), 18, 6); j.rohr('metall', (0, 0, 9.2), [(-46, 2), (-44, 9.6), (7, 9.6), (10, 2)], 14, z=.5)
for x, r in ((-26, 1.0), (-6, .9)):        # frame of the canopy
    q = math.sqrt(1 - ((x + 18) / 26) ** 2)
    for i in range(12):
        a, c = math.pi * i / 12, math.pi * (i + 1) / 12; f = lambda w, d, dx: (x + dx, (8.6 * q + d) * math.cos(w), 9.5 + (11.5 * q + d) * math.sin(w)); j.quad('metall', f(a, .5, -r), f(c, .5, -r), f(c, .5, r), f(a, .5, r)); j.quad('metall', f(a, .5, r), f(c, .5, r), f(c, -.5, r), f(a, -.5, r)); j.quad('metall', f(c, .5, -r), f(a, .5, -r), f(a, -.5, -r), f(c, -.5, -r))
j.rohr('dunkel', (0, 0, 4), [(-72, 5), (-66, 7.5), (-46, 7.5)], 10); j.box('metall', -66, -5, 11, -46, 5, 14.5, 4, 1)
j.kuppel('droide', (4, 27, 7.0), (6.6, 6.6, 6.6), 14, 5); j.rohr('metall', (4, 27, 7.4), [(-7.6, 7.4), (7.6, 7.4)], 4, z=.05) if False else None
j.kuppel('auge', (9.6, 27, 9.6), (1.5, 1.5, 1.5), 8, 3); j.box('metall', -4, 19.2, 5.5, 12, 34.8, 7.4, 1, 1)
j.schreiben('delta')

# ---------- traffic: four kinds of speeders; front light white, back light red, like every string of lights in the city
def gleiter(name, L, B, H, art):
    g = M(); x0, x1 = -L / 2, L / 2
    if art == 'taxi':
        for a, b2, z0, z1, m in ((x0, x1, 0, H * .5, 'gelack'),): g.rohr(m, (0, 0, 0), [(x0, B * .22), (x0 + 5, B * .42), (x0 * .3, B * .5), (x1 * .5, B * .44), (x1 - 4, B * .26), (x1, B * .1)], 12, z=.42)
        g.kuppel('glas', (-4, 0, B * .14), (L * .24, B * .33, H * .62), 12, 4)
        for y in (-1, 1): g.rohr('metall', (0, y * B * .5, 0), [(x0 - 2, 3), (x0 + 6, 5), (x0 + 34, 5), (x0 + 46, 2)], 10); g.rohr('rueck', (0, y * B * .5, 0), [(x0 - 2, 2.8), (x0 - 1.9, 2.8)], 10, ende='rueck')
    elif art == 'laster':
        g.box('metall', x0, -B / 2, -H * .5, x1 * .55, B / 2, -H * .25); 
        for i in range(3): a = x0 + 4 + i * (L * .24); g.box('gelack', a, -B * .48, -H * .25, a + L * .22, B * .48, H * .5, 2, 2)
        g.box('gelack', x1 * .56, -B * .4, -H * .5, x1, B * .4, H * .2, 7, 4); g.box('glas', x1 * .66, -B * .33, H * .2, x1 * .9, B * .33, H * .42, 6, 4)
        for y in (-1, 1): g.quad('rueck', (x0 - .3, y * B * .3 - 4, -H * .45), (x0 - .3, y * B * .3 - 4, -H * .3), (x0 - .3, y * B * .3 + 4, -H * .3), (x0 - .3, y * B * .3 + 4, -H * .45))
    elif art == 'limo':
        g.box('gelack', x0, -B * .36, -H * .3, x1, B * .36, H * .12, 6, 5); g.box('glas', x0 + 14, -B * .28, H * .12, x1 - 34, B * .28, H * .5, 14, 5); g.box('metall', x0 + 2, -B * .5, -H * .34, x0 + 40, B * .5, -H * .1, 6, 3)
        g.quad('rueck', (x0 - .3, -B * .34, -H * .1), (x0 - .3, -B * .34, 0), (x0 - .3, B * .34, 0), (x0 - .3, B * .34, -H * .1))
    else:       # bus
        g.rohr('gelack', (0, 0, 0), [(x0, B * .3), (x0 + 4, B * .48), (x1 - 12, B * .5), (x1 - 3, B * .38), (x1, B * .2)], 14, z=H / B)
        for y in (-1, 1): g.quad('fenster', *[(a, y * B * .52, z) for a, z in ((x0 + 10, 1), (x1 - 16, 1), (x1 - 16, H * .2), (x0 + 10, H * .2))][::y])
        g.rohr('rueck', (0, 0, 0), [(x0 - .3, B * .2), (x0 - .2, B * .2)], 10, ende='rueck', z=.4)
    for y in (-1, 1):
        q = [(x1 + .6 - (3 if art == 'taxi' else 0), y * B * .22 + d * 2.6, e * 1.6 - H * .06) for d, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; g.quad('vorn', *q)
    g.schreiben(name)
gleiter('gleiter0', 92, 46, 30, 'taxi'); gleiter('gleiter1', 190, 58, 52, 'laster'); gleiter('gleiter2', 150, 50, 34, 'limo'); gleiter('gleiter3', 230, 60, 56, 'bus')

# ---------- the ring of the races: radius 100 (scaled in the game), four arcs with gaps, seen from both sides
r = M()
for k in range(4):
    for i in range(14):
        a, c = [math.radians(k * 90 + 8 + 74 * q / 14) for q in (i, i + 1)]; f = lambda w, R, x: (x, R * math.cos(w), R * math.sin(w))
        for R0, R1, m in ((96, 100, 'ring'), (90.5, 92, 'ring')): r.quad(m, f(a, R0, 0), f(c, R0, 0), f(c, R1, 0), f(a, R1, 0), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        r.quad('ring', f(a, 98, -5), f(c, 98, -5), f(c, 98, 5), f(a, 98, 5), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    w = math.radians(k * 90); r.quad('ring', *[f(w + d, R, 0) for d, R in ((-.035, 88), (.035, 88), (.02, 103), (-.02, 103))], uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
r.schreiben('ring')
s = M(); s.box('metall', -9, -9, -5, 9, 9, 5, 2, 2); s.box('lack', -9.6, -2, -5.4, 9.6, 2, 5.6, 2, .3); s.kuppel('droide', (0, 0, 5), (5, 5, 5), 10, 4)
for y in (-1, 1): s.box('dunkel', -4, y * 13 - 3, -2, 4, y * 13 + 3, 2, 1, 1)
s.schreiben('sendung')

# ---------- textures (powers of two)
R = random.Random(5); rs = np.random.RandomState(5)
def rausch(n, s, k): a = np.asarray(Image.fromarray((rs.rand(s, s) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)).astype(float) / 255 - .5; return a * k
def blech(name, c, fug=.62, ab=.10, n=256, teil=5):
    a = np.ones((n, n, 3)) * np.array(c); q = Image.new('L', (n, n), 0); d = ImageDraw.Draw(q); X = sorted({0} | {R.randrange(8, n - 8) for _ in range(teil)}); Y = sorted({0} | {R.randrange(8, n - 8) for _ in range(teil)})
    for i, x in enumerate(X):
        for k, y in enumerate(Y): x1, y1 = (X + [n])[i + 1], (Y + [n])[k + 1]; a[y:y1, x:x1] *= R.uniform(.93, 1.05); d.rectangle((x, y, x1, y1), outline=255); [d.ellipse((u - 1, v - 1, u + 1, v + 1), fill=120) for u, v in ((x + 5, y + 5), (x1 - 5, y + 5), (x + 5, y1 - 5), (x1 - 5, y1 - 5)) if x1 - x > 24 and y1 - y > 24]
    f = np.asarray(q).astype(float)[..., None] / 255; k = np.asarray(q.filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None] / 255
    a *= (1 - f * (1 - fug)) * (1 - k * .35); a += (np.roll(np.roll(f, 1, 0), 1, 1) * (1 - f)) * .10; a *= 1 + (rausch(n, 8, ab * 2) + rausch(n, 48, ab) + rausch(n, 128, ab * .6))[..., None]
    streif = Image.new('L', (n, n), 0); d = ImageDraw.Draw(streif)
    for _ in range(26): x, y, l = R.randrange(n), R.randrange(n), R.randrange(10, 70); d.line((x, y, x + l, y + R.randint(-2, 2)), fill=R.randrange(40, 110))
    a *= 1 - np.asarray(streif.filter(ImageFilter.GaussianBlur(.7))).astype(float)[..., None] / 255 * .45
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{D}/{name}.jpg', quality=92)
blech('huelle', (.78, .75, .70)); blech('lack', (.90, .90, .90), ab=.14, teil=3); blech('unten', (.40, .39, .38), teil=7); blech('dunkel', (.13, .13, .14), teil=8); blech('metall', (.46, .45, .45), teil=6); blech('droide', (.80, .82, .86), teil=4); blech('gelack', (.86, .86, .86), teil=4)
for n in ('lack', 'gelack'): im = Image.open(f'{D}/{n}.jpg'); Image.fromarray((np.asarray(im) * .30).astype(np.uint8)).save(f'{D}/{n}d.jpg', quality=92)      # its own colour, also in the shade
y, x = np.mgrid[0:64, 0:64] / 63 - .5; q = np.hypot(x, y) * 2
def bild(n, a): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{D}/{n}.jpg', quality=94)
k9 = np.clip(1.15 - q, 0, 1)[..., None]; bild('glut', k9 ** .6 * (.35, .62, 1) + np.clip(.62 - q, 0, 1)[..., None] * 1.6)
yy, xx = np.mgrid[0:64, 0:256]; v = np.clip(1 - np.abs(yy / 63 - .5) * 2, 0, 1); u = xx / 255; bild('schweif', (np.clip(1 - u, 0, 1) ** 1.7 * (v ** 1.6 * .55 + np.clip(v * 3 - 2, 0, 1) * .8))[..., None] * (.42, .68, 1))
g = np.clip(1 - np.abs(np.mgrid[0:32, 0:32][0] / 31 - .5) * 2, 0, 1); bild('ring', np.repeat((g ** .8)[..., None], 3, 2)); s9 = np.clip(1 - q, 0, 1) ** 2.4; bild('schein', np.repeat(s9[..., None], 3, 2))
a = np.zeros((32, 256, 3)); 
for i in range(20): a[7:25, i * 13 + 2:i * 13 + 11] = np.array((1, .78, .46)) * R.choice((.25, .7, 1, 1))
bild('fenster', a); e = np.zeros((64, 64, 3)); e += (.05, .06, .08); e[:26] += np.linspace(.75, .1, 26)[:, None, None] * np.array((1, .55, .36)); e[26:29] += (.35, .24, .2); bild('spiegel', e)
o = '// v2.83 Ueber den Daechern: Jaeger, Gleiter, Ringe\n'
def sh(n, *z): global o; o += f'{P}/{n}\n{{\n' + ''.join('\t' + a.replace('\n', '\n\t') + '\n' for a in z) + '}\n'
def st(*z): return '{\n' + ''.join('\t' + a + '\n' for a in z) + '}'
env = st(f'map {P}/spiegel', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .20 .20 .20 )', 'tcGen environment')
for n in ('huelle', 'unten', 'dunkel', 'metall', 'droide'): sh(n, st(f'map {P}/{n}', 'rgbGen lightingDiffuse'), st(f'map {P}/{n}', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .24 .21 .22 )'), *([env] if n != 'dunkel' else []))
for n in ('lack', 'gelack'): sh(n, st(f'map {P}/{n}', 'rgbGen lightingDiffuseEntity'), st(f'map {P}/{n}d', 'blendFunc GL_ONE GL_ONE', 'rgbGen entity'), env)
sh('glas', st('map $whiteimage', 'rgbGen const ( .03 .035 .05 )'), st(f'map {P}/spiegel', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .75 .75 .75 )', 'tcGen environment'))
sh('glut', st(f'map {P}/glut', 'rgbGen entity', 'glow') if False else st(f'map {P}/glut', 'rgbGen identity', 'glow')); sh('auge', st('map $whiteimage', 'rgbGen const ( .9 .16 .08 )', 'glow')); sh('positionrot', 'cull none', st('map $whiteimage', 'rgbGen wave square .5 .5 0 .8', 'glow'))
sh('rueck', 'cull none', st('map $whiteimage', 'rgbGen const ( 1 .14 .05 )', 'glow')); sh('vorn', 'cull none', st('map $whiteimage', 'rgbGen const ( 1 .94 .80 )', 'glow')); sh('fenster', 'cull none', st(f'map {P}/fenster', 'rgbGen identity', 'glow'))
add = lambda n, *z: st(f'map {P}/{n}', 'blendFunc GL_ONE GL_ONE', *z, 'glow')
sh('ring', 'cull none', add('ring', 'rgbGen entity')); sh('schein', 'cull none', add('schein', 'rgbGen vertex').replace('map ', 'clampmap ')); sh('schweif', 'cull none', add('schweif', 'rgbGen vertex').replace('map ', 'clampmap '))
open(f'{Z}/shaders/ow_jaeger.shader', 'w').write(o)
