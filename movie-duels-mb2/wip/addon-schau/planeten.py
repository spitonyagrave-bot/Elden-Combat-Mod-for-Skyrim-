# Optionales Schau-Paket: fuenf Welten der Karte ow_weltall, 2048x1024, Wolken, Randlicht, Mond.
# planeten.py ZIELORDNER
# Baut nur Daten. Die alten Dateien in zzz_OpenWorld_Weltall.pk3 bleiben, dieses Paket legt sich spaeter darueber.
import os, sys, math, struct
import numpy as np
from PIL import Image

Z = os.path.abspath(sys.argv[1])
P = 'models/ow/weltall'
D = os.path.join(Z, P)
os.makedirs(D, exist_ok=True)
os.makedirs(os.path.join(Z, 'shaders'), exist_ok=True)
os.makedirs(os.path.join(Z, 'vorschau'), exist_ok=True)

W, H = 2048, 1024
pi = math.pi


def kugel(w=W, h=H):
    a = (np.arange(w) + .5) / w * 2 * pi
    e = pi / 2 - (np.arange(h) + .5) / h * pi
    A, E = np.meshgrid(a, e)
    return np.stack((np.cos(A) * np.cos(E), np.sin(A) * np.cos(E), np.sin(E)), -1), E, A


def gitter(seed, n=32):
    return np.random.RandomState(seed).rand(n, n, n)


def rausch3(V, G, f):
    n = G.shape[0]
    q = V * f + 100
    i = np.floor(q).astype(int)
    t = q - i
    t = t * t * (3 - 2 * t)
    i0 = np.mod(i, n)
    i1 = np.mod(i + 1, n)
    r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                ia = i1[..., 0] if a else i0[..., 0]
                ib = i1[..., 1] if b else i0[..., 1]
                ic = i1[..., 2] if c else i0[..., 2]
                wa = t[..., 0] if a else 1 - t[..., 0]
                wb = t[..., 1] if b else 1 - t[..., 1]
                wc = t[..., 2] if c else 1 - t[..., 2]
                r = r + G[ia, ib, ic] * wa * wb * wc
    return r


def fbm(V, seed, f=2.0, n=6, g=.55):
    G = gitter(seed)
    s = 0
    k = 1.0
    m = 0
    for _ in range(n):
        s = s + rausch3(V, G, f) * k
        m += k
        k *= g
        f *= 2.03
    return s / m


def mix(a, b, t):
    t = np.clip(t, 0, 1)
    if np.ndim(t) == 2:
        t = t[..., None]
    return a + (b - a) * t


def speichern_rgb(name, a, q=92):
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(os.path.join(D, name), quality=93)


def speichern_rgba(name, rgb, alpha):
    a = np.dstack((np.clip(rgb, 0, 1), np.clip(alpha, 0, 1)))
    im = Image.fromarray((a * 255).astype(np.uint8), 'RGBA')
    im = im.resize((1024, 512), Image.Resampling.LANCZOS)
    im.save(os.path.join(D, name))


V, E, A = kugel()
warp = None


def basis_warp(seed):
    return np.stack([fbm(V, seed + i, 2.2, 4) for i in range(3)], -1) - .5


def coruscant():
    wp = basis_warp(11)
    h = fbm(V + wp * .55, 17, 1.5, 6)
    bezirk = fbm(V + wp * .3, 18, 4.5, 4)
    # Stadtbloecke: zwei gekreuzte Raster, vom Orbit als helle Adern lesbar
    gx = np.abs(np.sin(A * 28 + wp[..., 0] * 3.2))
    gy = np.abs(np.sin(E * 36 + wp[..., 1] * 2.6))
    ader = np.clip(1 - np.minimum(gx, gy) / .11, 0, 1)
    stadt = np.clip((h - .34) * 2.1, 0, 1)
    boden = mix(np.array((.28, .25, .22)), np.array((.52, .47, .40)), stadt)
    boden = mix(boden, np.array((.62, .56, .46)), np.clip(bezirk - .48, 0, 1))
    boden = mix(boden, np.array((.78, .70, .52)), ader * (.35 + .45 * stadt))
    industrie = np.clip((.42 - h) * 3.2, 0, 1) * (1 - ader)
    boden = mix(boden, np.array((.22, .21, .20)), industrie * .55)
    pol = np.clip((np.abs(np.sin(E)) - .78) * 7, 0, 1)
    boden = mix(boden, np.array((.82, .84, .88)), pol * .7)
    L = np.random.RandomState(21).rand(H, W)
    fenster = (L > .55) * (.25 + .75 * stadt)
    nacht = (fenster * .55 + ader * .85)[..., None] * np.array((1.0, .76, .42))
    nacht = nacht * (1 - pol[..., None] * .75)
    wolke = np.clip((fbm(V * (1, 1, 1.45) + wp, 33, 2.4, 5) - .56) * 3.6, 0, 1) * .42
    return boden, nacht, wolke, np.array((.93, .94, .97)), (.42, .62, 1.0), 'mond'


def tatooine():
    wp = basis_warp(41)
    h = fbm(V + wp * .7, 43, 1.45, 6)
    # Duenen folgen dem Wind, keine harten Sinusstreifen
    wind = fbm(V * (1.0, 1.0, 2.4) + wp * .4, 44, 2.8, 4)
    duene = .5 + .5 * np.sin(A * 9 + wind * 7.5 + E * 2.2)
    fels = np.clip((h - .56) * 2.6, 0, 1)
    sand = mix(np.array((.70, .50, .28)), np.array((.93, .78, .50)), .35 + .65 * duene)
    sand = mix(sand, np.array((.52, .34, .20)), fels * .85)
    # Schluchten als Grate, keine geschlossenen Isolinien
    grat = 1 - np.abs(fbm(V + wp * .35, 47, 2.4, 5) * 2 - 1)
    schlucht = np.clip((grat - .78) / .22, 0, 1) ** 1.3
    sand = sand * (1 - .20 * schlucht)[..., None]
    salz = np.clip((fbm(V, 48, 3.2, 3) - .62) * 4, 0, 1) * (1 - fels)
    sand = mix(sand, np.array((.86, .80, .66)), salz * .45)
    funke = np.random.RandomState(49).rand(H, W)
    nacht = ((funke > .9935) & (h > .42) & (fels < .55))[..., None] * np.array((1.0, .74, .40)) * .85
    wolke = np.clip((fbm(V + wp, 53, 2.0, 4) - .72) * 4.5, 0, 1) * .16
    return sand, nacht, wolke, np.array((.94, .87, .72)), (1.0, .78, .42), 'mond'


def kamino():
    wp = basis_warp(61)
    h = fbm(V + wp * .45, 63, 1.8, 6)
    meer = mix(np.array((.04, .09, .18)), np.array((.12, .24, .38)), h)
    # Sturmbaender, vom Orbit als helle Boegen
    band = np.clip(np.sin(E * 7 + wp[..., 0] * 2.4 + fbm(V, 66, 2.2, 4) * 3) * .5 + .5, 0, 1)
    meer = mix(meer, np.array((.28, .40, .52)), band * .35)
    schaum = np.clip((fbm(V, 67, 7, 4) - .58) * 3.5, 0, 1)
    meer = mix(meer, np.array((.62, .72, .80)), schaum * .4)
    d = np.array((.2, .9, .15))
    d = d / np.linalg.norm(d)
    q = np.arccos(np.clip(V @ d, -1, 1))
    meer = np.where((q < .028)[..., None], np.array((.70, .74, .76)), meer)
    nacht = (q < .024)[..., None] * np.array((.55, .78, 1.0)) * .9
    wolke = np.clip((fbm(V * (1, 1, 1.7) + wp * 1.2, 71, 1.9, 6) - .38) * 3.1, 0, 1) * .95
    return meer, nacht, wolke, np.array((.80, .86, .92)), (.35, .55, .95), None


def mustafar():
    wp = basis_warp(81)
    h = fbm(V + wp * .5, 83, 1.55, 6)
    kruste = mix(np.array((.05, .035, .03)), np.array((.20, .14, .11)), h)
    aderfeld = fbm(V + wp * .45, 87, 2.4, 5)
    lava = np.clip(1 - np.abs(aderfeld - .5) / .055, 0, 1) ** 1.15
    glut = np.clip(1 - np.abs(aderfeld - .5) / .11, 0, 1) ** 2
    kruste = mix(kruste, np.array((.55, .16, .04)), glut * .55)
    kruste = mix(kruste, np.array((1.0, .42, .08)), lava * .9)
    nacht = (lava * .95 + glut * .25)[..., None] * np.array((1.0, .36, .07))
    wolke = np.clip((fbm(V + wp, 91, 2.2, 5) - .58) * 3.2, 0, 1) * .34
    return kruste, nacht, wolke, np.array((.30, .22, .18)), (1.0, .38, .12), None


def bespin():
    wp = basis_warp(101)
    wirb = fbm(V * (1, 1, 4.2), 103, 2.6, 5) - .5
    band = np.sin((E * 5.4 + wp[..., 0] * 1.3 + wirb * 2.1) * 2.4) * .5 + .5
    fein = fbm(V, 107, 9, 4) - .5
    c0, c1, c2 = np.array((.74, .44, .28)), np.array((.92, .68, .46)), np.array((.98, .88, .72))
    a = np.where(band[..., None] < .5, mix(c0, c1, band * 2), mix(c1, c2, band * 2 - 1))
    a = a * (1 + fein[..., None] * .10)
    d = np.array((.7, -.4, .2))
    d = d / np.linalg.norm(d)
    q = np.arccos(np.clip(V @ d, -1, 1))
    wirbel = np.clip(1 - q / .32, 0, 1)
    ring = np.clip(1 - np.abs(q - .16) / .05, 0, 1)
    a = mix(a, np.array((.68, .34, .24)), wirbel * .5)
    a = mix(a, np.array((.96, .78, .58)), ring * .35)
    nacht = np.zeros((H, W, 3))
    wolke = np.clip((fbm(V * (1, 1, 2.0) + wp, 109, 1.8, 5) - .46) * 2.8, 0, 1) * .62
    return a, nacht, wolke, np.array((.98, .90, .80)), (1.0, .70, .42), 'mond'


WELTEN = {
    'coruscant': coruscant,
    'tatooine': tatooine,
    'kamino': kamino,
    'mustafar': mustafar,
    'bespin': bespin,
}


# ---------- MD3, gleiches Format wie wip/weltall/schiffe.py ----------
class M:
    def __init__(s):
        s.t = {}

    def tri(s, m, a, b, c, uv=None, n=None):
        a, b, c = [np.array(q, float) for q in (a, b, c)]
        k = np.cross(b - a, c - a)
        l = np.linalg.norm(k)
        if l < 1e-6:
            return
        k = k / l
        uv = uv or [(0, 0), (1, 0), (0, 1)]
        s.t.setdefault(m, []).append(([a, b, c], n or [k] * 3, uv))

    def quad(s, m, a, b, c, d, uv=None, n=None):
        s.tri(m, a, b, c, uv and (uv[0], uv[1], uv[2]), n and [n[0], n[1], n[2]])
        s.tri(m, a, c, d, uv and (uv[0], uv[2], uv[3]), n and [n[0], n[2], n[3]])

    def schreiben(s, name):
        fl = b''
        nf = 0
        alle = []
        for m, T in s.t.items():
            for o9 in range(0, len(T), 280):
                v = {}
                tri = []
                for p, n, uv in T[o9:o9 + 280]:
                    tri.append([v.setdefault((tuple(round(float(c), 2) for c in p[a]), tuple(round(float(c), 2) for c in n[a]), (round(float(uv[a][0]), 3), round(float(uv[a][1]), 3))), len(v)) for a in range(3)][::-1])
                assert len(v) < 1000, (name, m, len(v))
                alle += [q for q, _, _ in v]
                nf += 1

                def nrm(n):
                    l = math.sqrt(sum(c * c for c in n)) or 1
                    x, y, z = [c / l for c in n]
                    return (int(math.atan2(y, x) * 255 / (2 * math.pi)) & 255) << 8 | (int(math.acos(max(-1, min(1, z))) * 255 / (2 * math.pi)) & 255)

                A_ = b''.join(struct.pack('<3i', *t) for t in tri)
                S = f'{P}/{m}'.encode().ljust(64, b'\0') + struct.pack('<i', 0)
                U = b''.join(struct.pack('<2f', *u) for _, _, u in v)
                X = b''.join(struct.pack('<3hH', *[round(c * 64) for c in q], nrm(k)) for q, k, _ in v)
                o = 108
                oS = o + len(A_)
                oU = oS + len(S)
                oX = oU + len(U)
                fl += b'IDP3' + (m[:50] + str(nf)).encode().ljust(64, b'\0') + struct.pack('<10i', 0, 1, 1, len(v), len(tri), o, oS, oU, oX, oX + len(X)) + A_ + S + U + X
        lo = [min(p[i] for p in alle) for i in range(3)]
        hi = [max(p[i] for p in alle) for i in range(3)]
        assert max(map(abs, lo + hi)) < 500, (name, lo, hi)
        fr = struct.pack('<10f', *lo, *hi, 0, 0, 0, max(math.dist((0, 0, 0), p) for p in alle)) + b'f'.ljust(16, b'\0')
        open(os.path.join(D, name + '.md3'), 'wb').write(b'IDP3' + struct.pack('<i', 15) + f'{P}/{name}.md3'.encode().ljust(64, b'\0') + struct.pack('<9i', 0, 1, 0, nf, 0, 108, 164, 164, 164 + len(fl)) + fr + fl)
        print(name, sum(map(len, s.t.values())), 'tris')


def kugelnetz(m, mat, R, n=48, k=24, innen=False):
    def pkt(i, j):
        a = 2 * pi * i / n
        e = -pi / 2 + pi * j / k
        p = np.array((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        return p * R, p
    for i in range(n):
        for j in range(k):
            q = [pkt(i, j), pkt(i + 1, j), pkt(i + 1, j + 1), pkt(i, j + 1)]
            uv = [(i / n, 1 - j / k), ((i + 1) / n, 1 - j / k), ((i + 1) / n, 1 - (j + 1) / k), (i / n, 1 - (j + 1) / k)]
            nn = [w[1] * (-1 if innen else 1) for w in q]
            pts = [w[0] for w in q]
            if innen:
                m.quad(mat, pts[0], pts[3], pts[2], pts[1], uv=[uv[0], uv[3], uv[2], uv[1]], n=[nn[0], nn[3], nn[2], nn[1]])
            else:
                m.quad(mat, *pts, uv=uv, n=nn)


def mondnetz(m, mat, mitte, R, n=16, k=10):
    mitte = np.array(mitte, float)

    def pkt(i, j):
        a = 2 * pi * i / n
        e = -pi / 2 + pi * j / k
        p = np.array((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        return mitte + p * R, p
    for i in range(n):
        for j in range(k):
            q = [pkt(i, j), pkt(i + 1, j), pkt(i + 1, j + 1), pkt(i, j + 1)]
            uv = [(i / n, 1 - j / k), ((i + 1) / n, 1 - j / k), ((i + 1) / n, 1 - (j + 1) / k), (i / n, 1 - (j + 1) / k)]
            m.quad(mat, *[w[0] for w in q], uv=uv, n=[w[1] for w in q])


def mondtextur():
    V2, E2, A2 = kugel(256, 128)
    h = fbm(V2, 5, 2.4, 6)
    a = mix(np.array((.28, .28, .29)), np.array((.62, .61, .58)), h)
    for i in range(18):
        rs = np.random.RandomState(200 + i)
        d = rs.randn(3)
        d /= np.linalg.norm(d)
        r = .04 + .08 * rs.rand()
        q = np.arccos(np.clip(V2 @ d, -1, 1)) / r
        a = a * (1 - .25 * np.clip(1 - q, 0, 1) ** .5 + .18 * np.exp(-((q - 1.05) / .12) ** 2))[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(os.path.join(D, 'p_schau_mond.jpg'), quality=90)


def weiss():
    Image.fromarray(np.full((64, 64, 3), 255, np.uint8)).save(os.path.join(D, 'a_weiss.jpg'), quality=90)


vorschau = []
for name, bau in WELTEN.items():
    flaeche, nacht, wolke, wfarbe, atmo, extra = bau()
    speichern_rgb(f'p_{name}.jpg', flaeche)
    if np.max(nacht) > .02:
        speichern_rgb(f'n_{name}.jpg', nacht)
    rgb = np.ones((H, W, 3)) * wfarbe
    speichern_rgba(f'w_{name}.tga', rgb, wolke)
    vorschau.append((name, flaeche, wolke, wfarbe))
    o = M()
    kugelnetz(o, 'p_' + name, 240, 48, 24)
    kugelnetz(o, 'w_' + name, 248, 40, 20)
    kugelnetz(o, 'a_' + name, 258, 32, 16)
    kugelnetz(o, 'a_' + name, 258, 32, 16, innen=True)
    if extra == 'mond':
        mondnetz(o, 'p_schau_mond', (332, 40, 28), 26)
    o.schreiben('ball_' + name)

mondtextur()
weiss()

# Vorschau: Tagseite, ohne Spiel
blatt = Image.new('RGB', (5 * 320, 200), (8, 10, 16))
for i, (name, flaeche, wolke, wfarbe) in enumerate(vorschau):
    klein = Image.fromarray((np.clip(flaeche, 0, 1) * 255).astype(np.uint8)).resize((320, 160), Image.Resampling.LANCZOS)
    wolk = Image.fromarray((np.clip(wolke, 0, 1) * 255).astype(np.uint8)).resize((320, 160), Image.Resampling.LANCZOS)
    overlay = Image.new('RGB', (320, 160), tuple(int(c * 255) for c in wfarbe))
    klein = Image.composite(overlay, klein, wolk)
    blatt.paste(klein, (i * 320, 28))
blatt.save(os.path.join(Z, 'vorschau', 'planeten.jpg'), quality=90)

# Kugelvorschau, kein Spielbild: Tagseite von schraeg oben
kugelbild = Image.new('RGB', (5 * 220, 220), (6, 8, 14))
yy, xx = np.mgrid[0:200, 0:200]
nx = (xx - 100) / 92
ny = (100 - yy) / 92
rr = nx * nx + ny * ny
sicht = rr <= 1
nz = np.sqrt(np.clip(1 - rr, 0, 1))
for i, (name, flaeche, wolke, wfarbe) in enumerate(vorschau):
    lon = np.arctan2(nx, nz)
    lat = np.arcsin(np.clip(ny, -1, 1))
    u = ((lon / (2 * pi) + .5) * (W - 1)).astype(int)
    v = ((.5 - lat / pi) * (H - 1)).astype(int)
    farbe = flaeche[np.clip(v, 0, H - 1), np.clip(u, 0, W - 1)]
    wk = wolke[np.clip(v, 0, H - 1), np.clip(u, 0, W - 1)]
    farbe = farbe * (1 - wk[..., None] * .75) + wfarbe * (wk[..., None] * .75)
    licht = np.clip(nx * .35 + ny * .15 + nz * .9, .08, 1)
    rgb = np.zeros((200, 200, 3))
    rgb[sicht] = np.clip(farbe[sicht] * licht[sicht, None], 0, 1)
    kugelbild.paste(Image.fromarray((rgb * 255).astype(np.uint8)), (i * 220 + 10, 10))
kugelbild.save(os.path.join(Z, 'vorschau', 'kugeln.jpg'), quality=90)

# Shader. Dieselben Namen wie bisher, damit das alte Modell beim Entfernen wieder greift.
ATMO = {
    'coruscant': (.38, .58, 1.0),
    'tatooine': (1.0, .74, .38),
    'kamino': (.32, .52, .95),
    'mustafar': (1.0, .36, .12),
    'bespin': (1.0, .68, .40),
}
WOLK = {
    'coruscant': '0.006 0.001',
    'tatooine': '0.004 0.000',
    'kamino': '0.012 0.002',
    'mustafar': '0.007 0.001',
    'bespin': '0.010 0.001',
}
NACHT = {
    'coruscant': '.70 .70 .70',
    'tatooine': '.55 .55 .55',
    'kamino': '.62 .62 .62',
    'mustafar': '.90 .90 .90',
    'bespin': None,
}

o = '// Optionales Schau-Paket: fuenf Welten, Wolken, Randlicht. Loeschen stellt den alten Stand her.\n'
for name in WELTEN:
    o += f'{P}/p_{name}\n{{\n\t{{\n\t\tmap {P}/p_{name}\n\t\trgbGen lightingDiffuse\n\t}}\n\t{{\n\t\tmap {P}/p_{name}\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen const ( .05 .05 .07 )\n\t}}\n'
    if NACHT[name]:
        o += f'\t{{\n\t\tmap {P}/n_{name}\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen const ( {NACHT[name]} )\n\t\tglow\n\t}}\n'
    o += '}\n'
    r, g, b = ATMO[name]
    o += f'{P}/w_{name}\n{{\n\tcull none\n\t{{\n\t\tmap {P}/w_{name}.tga\n\t\tblendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA\n\t\trgbGen lightingDiffuse\n\t\ttcMod scroll {WOLK[name]}\n\t}}\n}}\n'
    o += f'{P}/a_{name}\n{{\n\tcull none\n\t{{\n\t\tmap {P}/a_weiss\n\t\tblendFunc GL_SRC_ALPHA GL_ONE\n\t\trgbGen const ( {r:.2f} {g:.2f} {b:.2f} )\n\t\talphaGen lightingSpecular\n\t}}\n}}\n'
o += f'{P}/p_schau_mond\n{{\n\t{{\n\t\tmap {P}/p_schau_mond\n\t\trgbGen lightingDiffuse\n\t}}\n}}\n'
open(os.path.join(Z, 'shaders', 'ow_schau.shader'), 'w', newline='\n').write(o)
print('planeten fertig')
