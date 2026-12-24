# Bilder der neuen Sternkarte: Planeten 256x256, Galaxie 4096x2048 (Mitte = Coruscant, 1 Einheit = 1.7 Punkte), Zeichen 64x64.  python3 bilder.py
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = D + "/gfx/ow/nk/"
sys.path.insert(0, D)
from daten import P
def smooth(t): return t * t * (3 - 2 * t)
def rausch3(p, rs, k): # value noise on a k^3 grid, p = 3 arrays in -1..1
    g = rs.rand(k + 2, k + 2, k + 2).astype(np.float32)
    q = [(a * 0.5 + 0.5) * k for a in p]; i = [np.clip(a.astype(int), 0, k) for a in q]; f = [smooth(np.clip(a - b, 0, 1)) for a, b in zip(q, i)]
    o = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                o = o + g[i[0] + dx, i[1] + dy, i[2] + dz] * (f[0] if dx else 1 - f[0]) * (f[1] if dy else 1 - f[1]) * (f[2] if dz else 1 - f[2])
    return o
def frac(p, rs, k, n=5):
    s = a = 0; w = 1.0
    for _ in range(n):
        s = s + rausch3(p, rs, k) * w; a += w; w *= 0.52; k = int(k * 2)
    return s / a
def mix(a, b, t): return a * (1 - t[..., None]) + b * t[..., None]
def stufe(x, a, b): return smooth(np.clip((x - a) / (b - a), 0, 1))
C = lambda *v: np.array(v, np.float32)
def planet(p, seed):
    N = 512; rs = np.random.RandomState(seed); art = p["art"]
    y, x = np.mgrid[0:N, 0:N].astype(np.float32); M = N / 2 - .5
    if art == "schiff": return schiff()
    if art == "loch": return loch()
    R = N * (0.292 if art == "ring" else 0.455)
    u, v = (x - M) / R, (y - M) / R; rr = u * u + v * v; z = np.sqrt(np.clip(1 - rr, 0, 1))
    n = frac((u, v, z), rs, 3); n = np.clip((n - 0.5) * 1.9 + 0.5, 0, 1)
    f = frac((u, v, z), rs, 9, 4); f = np.clip((f - 0.5) * 2 + 0.5, 0, 1)
    b = C(*p["farbe"]); licht = -0.58 * u - 0.5 * v + 0.64 * z
    tag = np.clip(licht * 1.25 + 0.08, 0.035, 1.25); glanz = None; nacht = 0
    if art == "erde":
        land = mix(b * 0.75, b * C(1.35, 1.15, 0.9) + 0.05, f); meer = C(0.05, 0.17, 0.36) * (0.7 + 0.6 * f[..., None])
        if p["key"] == "kamino": land = meer * 1.25
        k = stufe(n, 0.5, 0.54) if p["key"] not in ("naboo", "scarif") else stufe(n, 0.58, 0.62)
        if p["key"] in ("yavin", "onderon"): k = stufe(n, 0.36, 0.4)
        col = mix(meer, land, k); w = frac((u * 0.8, v * 1.7 + 0.1 * u, z), rs, 5, 5)
        col = mix(col, np.ones(3, np.float32) * 0.95, stufe(w, 0.5 if p["key"] != "kamino" else 0.44, 0.68) * 0.85)
        col = mix(col, np.ones(3, np.float32) * 0.93, stufe(np.abs(v) + 0.1 * f, 0.9, 0.98)); glanz = (1 - k) * 0.35; atm = C(0.35, 0.62, 1.0)
    elif art == "eis": col = mix(b * C(0.62, 0.78, 0.95), b * 1.08, stufe(n * 0.6 + f * 0.4, 0.35, 0.6)); atm = C(0.6, 0.85, 1.0)
    elif art == "gas":
        t = v * 9 + (n - 0.5) * 2.2; band = (np.sin(t) * 0.6 + np.sin(t * 2.3 + 1) * 0.4 + 1) / 2
        col = mix(b * 0.62, b * 1.2 + 0.04, band); atm = C(1.0, 0.75, 0.5)
    elif art == "lava":
        riss = np.exp(-(np.abs(n - 0.5) / 0.035) ** 2) + 0.6 * np.exp(-(np.abs(f - 0.5) / 0.03) ** 2) * stufe(n, 0.4, 0.6)
        col = C(0.17, 0.09, 0.08) * (0.6 + 0.9 * f[..., None]); nacht = np.clip(riss, 0, 1)[..., None] * C(1.0, 0.42, 0.08); atm = C(1.0, 0.4, 0.15)
    elif art == "stadt":
        gitter = (np.sin(np.arctan2(u, z + .2) * 46) * np.sin(np.arcsin(np.clip(v, -1, 1)) * 40) > 0.35)
        col = mix(b * 0.45, b * 1.1, stufe(f, 0.3, 0.7)) * (1 - 0.18 * gitter[..., None])
        korn = np.asarray(Image.fromarray((rs.rand(N // 3, N // 3) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), np.float32) / 255
        nacht = (stufe(korn, 0.66, 0.85) * stufe(f, 0.42, 0.6) * stufe(0.35 - licht, 0, 0.5))[..., None] * C(1.0, 0.78, 0.38) * 1.5; atm = C(0.75, 0.75, 0.95) if p["key"] == "coruscant" else b + 0.35
    elif art == "todesstern":
        plat = ((np.floor(np.arctan2(u, z + 1e-3) * 13) + np.floor(np.arcsin(np.clip(v, -1, 1)) * 13)) % 2) * 0.07
        col = b * (0.92 + 0.12 * f[..., None] - plat[..., None]); col[np.abs(v) < 0.022] *= 0.3
        dd = np.sqrt((u + 0.34) ** 2 + (v + 0.42) ** 2); col = np.where((dd < 0.24)[..., None], col * (0.5 + 1.6 * dd[..., None]), col); atm = C(0.5, 0.55, 0.65)
    else: # wueste, mond, grau, dunkel, ring
        krater = 1.0
        if art in ("mond", "grau", "dunkel"):
            for _ in range(34):
                a, e, g = rs.uniform(-.9, .9), rs.uniform(-.9, .9), rs.uniform(0.03, 0.13); q = np.sqrt((u - a) ** 2 + (v - e) ** 2) / g
                krater = krater * (1 - 0.3 * np.exp(-(q / 0.75) ** 4)) * (1 + 0.22 * np.exp(-((q - 1) / 0.2) ** 2))
        streif = (np.sin(v * 13 + n * 9) + 1) / 2 if art in ("wueste", "ring") else n
        col = mix(b * 0.58, b * 1.22, stufe(0.5 * streif + 0.5 * f, 0.2, 0.8)) * (krater[..., None] if not np.isscalar(krater) else 1)
        if art == "dunkel": nacht = (np.exp(-(np.abs(n - 0.5) / 0.012) ** 2) * 0.35)[..., None] * (C(0.9, 0.15, 0.1) if p["key"] == "malachor" else C(0.7, 0.3, 1.0))
        atm = b * 0.7 + 0.25
    o = col * tag[..., None]
    if glanz is not None: o += (np.clip(licht, 0, 1) ** 18 * glanz)[..., None]
    o += nacht if not np.isscalar(nacht) else 0
    rand = (1 - z) ** 2.6; o += rand[..., None] * atm * np.clip(licht + 0.45, 0, 1)[..., None] * 0.75
    r = np.sqrt(rr) * R; al = np.clip(R - r + 0.5, 0, 1)
    if art not in ("todesstern", "dunkel", "grau", "mond"): # thin air around it
        h = np.exp(-np.clip(r - R, 0, None) / (N * 0.014)) * np.clip(licht + 0.55, 0, 1) * 0.55; aus = al < 1
        o = np.where(aus[..., None], o * al[..., None] + atm * (1 - al[..., None]), o); al = np.maximum(al, h * (r > R - 1))
    if art == "ring":
        w = math.radians(-14); a = u * math.cos(w) + v * math.sin(w); e = (-u * math.sin(w) + v * math.cos(w)) / 0.2; q = np.sqrt(a * a + e * e)
        dicht = stufe(q, 1.18, 1.23) * (1 - stufe(q, 1.62, 1.66)) * (0.45 + 0.5 * np.abs(np.sin(q * 34))); dicht = dicht * ((rr > 1) | (e > 0)) * 0.85
        o = o * (1 - dicht[..., None]) + C(0.86, 0.66, 0.48) * dicht[..., None]; al = np.maximum(al, dicht)
    return fertig(o, al)
def fertig(o, al):
    im = Image.fromarray((np.clip(np.dstack([np.clip(o, 0, 1) ** 0.9, al]), 0, 1) * 255).astype(np.uint8), "RGBA")
    q = np.asarray(im, np.float32); a = q[..., 3:]; pm = np.dstack([q[..., :3] * a / 255, a[..., 0]]); pm = np.asarray(Image.merge("RGBA", [Image.fromarray(pm[..., i].astype(np.uint8)) for i in range(4)]).resize((256, 256), Image.BOX), np.float32)
    a = pm[..., 3:]; rgb = np.where(a > 0, pm[..., :3] * 255 / np.maximum(a, 1), 0); return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a[..., 0]]).astype(np.uint8), "RGBA")
def schiff():
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def dreieck(cx, cy, s, hell):
        f = lambda *p: [(cx + a * s, cy + b * s) for a, b in p]; g = lambda v: tuple(int(v * hell * c) for c in (0.96, 0.98, 1.04)) + (255,)
        d.polygon(f((1.0, 0.06), (-0.9, -0.34), (-0.9, 0.06)), fill=g(188)); d.polygon(f((1.0, 0.06), (-0.9, 0.06), (-0.9, 0.36)), fill=g(112))
        d.polygon(f((0.55, 0.0), (-0.86, -0.24), (-0.86, 0.02)), fill=g(214)); d.polygon(f((0.1, -0.08), (-0.8, -0.26), (-0.8, -0.05)), fill=g(170))
        d.rectangle([cx - 0.74 * s, cy - 0.46 * s, cx - 0.5 * s, cy - 0.2 * s], fill=g(200)); d.rectangle([cx - 0.8 * s, cy - 0.55 * s, cx - 0.42 * s, cy - 0.44 * s], fill=g(226))
        for i in range(26): t = i / 26; d.rectangle([cx + (-0.8 + 1.55 * t) * s, cy + 0.075 * s, cx + (-0.79 + 1.55 * t) * s, cy + 0.095 * s], fill=(255, 226, 150, 255))
        for k in (-0.2, 0.0, 0.2): d.ellipse([cx - 0.99 * s, cy + (k - 0.06) * s, cx - 0.87 * s, cy + (k + 0.06) * s], fill=(150, 215, 255, 255))
    dreieck(640, 330, 190, 0.6); dreieck(330, 740, 210, 0.72); dreieck(540, 545, 400, 1.0)
    a = np.asarray(im.resize((512, 512), Image.LANCZOS), np.float32) / 255
    return fertig(a[..., :3], a[..., 3])
def loch():
    N = 512; y, x = np.mgrid[0:N, 0:N].astype(np.float32); u, v = (x - 255.5) / 256, (y - 255.5) / 256; r = np.sqrt(u * u + v * v); w = np.arctan2(v, u)
    ring = np.exp(-((r - 0.47) / 0.035) ** 2) * (0.75 + 0.4 * np.cos(w + 2.4)); hof = np.exp(-np.clip(r - 0.45, 0, None) / 0.13) * (r > 0.44) * (0.55 + 0.35 * np.sin(w * 2 + r * 26))
    e = np.sqrt(u * u + (v / 0.17) ** 2); scheibe = np.exp(-((e - 0.72) / 0.17) ** 2) * ((r > 0.45) | (v > 0)) * (1 - 0.35 * u)
    al = np.clip(np.maximum(np.maximum(ring, hof * 0.8), scheibe), 0, 1) * np.clip((1 - r) / 0.12, 0, 1); hell = np.clip(ring + scheibe, 0, 1.3)[..., None]
    o = C(1.0, 0.5, 0.16) * (1 - np.clip(hell - 0.4, 0, 1)) + C(1.0, 0.9, 0.68) * np.clip(hell - 0.4, 0, 1); innen = r < 0.44
    vorn = (scheibe * (v > 0))[..., None]; o = np.where(innen[..., None], o * np.clip(vorn, 0, 1), o); al = np.where(innen, np.maximum(np.clip((0.445 - r) * 200, 0, 1), al), al)
    return fertig(o, al)
def galaxie():
    W, H = 2048, 1024; rs = np.random.RandomState(7); y, x = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = x - W / 2, (y - H / 2) / 0.62; r = np.sqrt(dx * dx + dy * dy); w = np.arctan2(dy, dx)
    def r2(k, n=5):
        s = 0; a = 0; g = 1.0
        for i in range(n): s = s + np.asarray(Image.fromarray((rs.rand(k * 2 ** i, 2 * k * 2 ** i) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255 * g; a += g; g *= 0.55
        return s / a
    n1, n2 = r2(4), r2(6); arm = ((np.cos(2 * w - r / 118 + (n1 - .5) * 3) + 1) / 2) ** 1.8
    arm = arm * np.clip(r / 170, 0, 1) + 0.45 * (1 - np.clip(r / 170, 0, 1)); dicht = np.exp(-r / 400) * (0.22 + 0.95 * arm) * np.clip(n1 * 2.1 - 0.35, 0, 1.5); kern = np.exp(-(r / 95) ** 2)
    o = np.zeros((H, W, 3), np.float32) + C(0.010, 0.017, 0.034)
    o += dicht[..., None] * C(0.17, 0.30, 0.62) * 0.95 + kern[..., None] * C(0.62, 0.66, 0.86) * 0.5 + np.exp(-(r / 260) ** 2)[..., None] * C(0.10, 0.17, 0.36) * 0.6
    o += (np.clip(n2 - 0.52, 0, 1) * 1.5 * np.exp(-r / 620))[..., None] * C(0.30, 0.12, 0.42)
    im = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).resize((4096, 2048), Image.BICUBIC); a = np.asarray(im).astype(np.int16).copy()
    a += rs.randint(-1, 2, a.shape[:2])[..., None].astype(np.int16) # no bands
    for zahl, hell in ((9000, 70), (2200, 140), (420, 230)):
        X, Y = rs.randint(2, 4093, zahl), rs.randint(2, 2045, zahl); f = np.array([[1, .92, .8], [.82, .9, 1], [1, 1, 1]])[rs.randint(0, 3, zahl)] * (hell * rs.uniform(.5, 1, zahl))[:, None]
        for ax, ay, s in ((0, 0, 1), (1, 0, .45), (0, 1, .45), (-1, 0, .3), (0, -1, .3)) if hell > 100 else ((0, 0, 1),): a[Y + ay, X + ax] += (f * s).astype(np.int16)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); lin = Image.new("L", im.size, 0); d = ImageDraw.Draw(lin); e = 4096 / 2400
    for q in (130, 230, 330, 430, 530, 640): d.ellipse([2048 - q * e, 1024 - q * .62 * e, 2048 + q * e, 1024 + q * .62 * e], outline=40, width=2)
    im.paste(Image.new("RGB", im.size, (110, 160, 215)), (0, 0), lin); im.save(Z + "galaxie.jpg", quality=88)
def zeichen():
    S = 512
    def neu(): im = Image.new("L", (S, S), 0); return im, ImageDraw.Draw(im)
    def ab(im, n, g=64): im = im.resize((g, g), Image.BOX); o = Image.new("RGBA", (g, g), (255, 255, 255, 0)); o.putalpha(im); o.save(Z + n + ".tga")
    raute = lambda r: [(256, 256 - r), (256 + r, 256), (256, 256 + r), (256 - r, 256)]
    im, d = neu(); d.polygon(raute(236), fill=255); d.polygon(raute(158), fill=0); ab(im, "raute")
    im, d = neu(); d.polygon(raute(240), fill=255); ab(im, "rautevoll")
    im, d = neu(); d.polygon([(0, S), (S, 0), (S, S)], fill=255); ab(im, "ecke")
    im, d = neu(); b = int(S * 1.5 / 14 * 1.414); d.polygon([(0, S), (S, 0), (S, b), (b, S)], fill=255); ab(im, "eckl")
    im, d = neu(); d.ellipse([60, 60, 452, 452], fill=255); ab(im, "punkt")
    im, d = neu(); d.ellipse([60, 60, 452, 452], outline=255, width=52); d.line([256, 0, 256, 170], fill=255, width=52); d.line([256, 342, 256, 512], fill=255, width=52); d.line([0, 256, 170, 256], fill=255, width=52); d.line([342, 256, 512, 256], fill=255, width=52); ab(im, "kreuz")
    im, d = neu(); d.polygon([(256 + (250 if i % 2 == 0 else 105) * math.sin(i * math.pi / 5), 270 - (250 if i % 2 == 0 else 105) * math.cos(i * math.pi / 5)) for i in range(10)], fill=255); ab(im, "stern")
    im, d = neu(); d.polygon([(90, 40), (430, 256), (90, 472)], fill=255); ab(im, "pfeil")
    im, d = neu(); d.polygon([(70, 30), (70, 430), (165, 345), (232, 490), (300, 458), (235, 318), (365, 312)], fill=255); ab(im, "zeiger")
    im, d = neu(); d.polygon([(40, 0), (40, 490), (155, 390), (222, 512), (340, 470), (285, 350), (440, 340)], fill=255); ab(im, "zeigerrand")
    im, d = neu(); d.line([110, 270, 220, 380, 410, 130], fill=255, width=70, joint="curve"); ab(im, "haken")
    y, x = np.mgrid[0:64, 0:64].astype(np.float32); r = np.sqrt((x - 31.5) ** 2 + (y - 31.5) ** 2) / 31.5
    for n, a in (("schein", np.clip(1 - r, 0, 1) ** 1.6), ("verlauf", np.clip(1 - np.abs(x - 31.5) / 31.5, 0, 1) ** 0.8)):
        o = np.full((64, 64, 4), 255, np.uint8); o[..., 3] = (a * 255).astype(np.uint8); Image.fromarray(o).save(Z + n + ".tga")
def ringe(): # 32 Boegen (0/31 bis 31/31, oben beginnend), ein Bild 1024x512 mit 8x4 Feldern
    a = np.zeros((512, 1024), np.float32); y, x = np.mgrid[0:128, 0:128].astype(np.float32); u, v = x - 63.5, y - 63.5; r = np.sqrt(u * u + v * v); w = (np.arctan2(u, -v) % (2 * math.pi)) / (2 * math.pi)
    band = np.clip(3.6 - np.abs(r - 57), 0, 1)
    for i in range(32): t = i / 31; a[i // 8 * 128:i // 8 * 128 + 128, i % 8 * 128:i % 8 * 128 + 128] = band * (1 if i == 31 else np.clip((t - w) * 358 + 0.5, 0, 1) if i else 0)
    o = np.full((512, 1024, 4), 255, np.uint8); o[..., 3] = (a * 255).astype(np.uint8); Image.fromarray(o).save(Z + "ringe.tga")
if __name__ == "__main__":
    zeichen(); ringe()
    if "zeichen" in sys.argv: sys.exit()
    galaxie()
    for i, p in enumerate(P): planet(p, 100 + i * 7).save(Z + "p_" + p["key"] + ".tga")
    for f in os.listdir(Z):
        w, h = Image.open(Z + f).size; assert not (w & (w - 1) or h & (h - 1)), f
