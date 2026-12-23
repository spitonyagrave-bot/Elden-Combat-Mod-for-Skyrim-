# Sternkarte v33 (Schwarzes Loch "loch"), sonst wie v29: Galaxie-Hintergrund + Planetenbilder + Markierungen. Alles Zweierpotenz (Crash 15.12. bei 1024x768).
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, __import__("os").path.dirname(__file__))
from daten import P
out = sys.argv[1]
import os; os.makedirs(out + "/gfx/ow/sk", exist_ok=True)
rng = np.random.RandomState(17)
S = 1.6  # 640x480 -> 1024x768

# ---------- galaxy 1024x768 drawn, saved as 1024x1024 (stretched back to 4:3 by the menu)
W, H = 1024, 768
cx, cy = 228 * S, 262 * S
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dx, dy = (xx - cx), (yy - cy) * 1.35
r = np.sqrt(dx * dx + dy * dy); th = np.arctan2(dy, dx)
arms = (np.cos(2 * th - r / 62.0) + 1) / 2
n1 = np.array(Image.fromarray((rng.rand(48, 64) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
dens = np.exp(-r / 300.0) * (0.25 + 0.75 * arms ** 3) * (0.6 + 0.6 * n1) + np.exp(-(r / 55.0) ** 2) * 1.3
img = np.zeros((H, W, 3), np.float32)
img += dens[..., None] * np.array([0.30, 0.52, 0.95]) * 0.75
img += np.exp(-(r / 85.0) ** 2)[..., None] * np.array([1.0, 0.92, 0.75]) * 0.55
img += 0.03 * np.array([0.2, 0.3, 0.6])
st = rng.rand(H, W)
img[st > 0.9975] += 0.75
img[(st > 0.9955) & (st <= 0.9975)] += 0.35
img = np.clip(img, 0, 1)
im = Image.fromarray((img * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
d = ImageDraw.Draw(im, "RGBA")
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
# grid
for gx in range(0, W, 64):
    d.line([(gx, 0), (gx, H)], fill=(90, 160, 230, 22), width=1)
for gy in range(0, H, 64):
    d.line([(0, gy), (W, gy)], fill=(90, 160, 230, 22), width=1)
# region rings
for rad, name in [(48, "TIEFKERN"), (100, "KERNWELTEN"), (150, "KOLONIEN"), (200, "INNERER RAND"), (250, "EXPANSIONSREGION"),
                  (310, "MITTLERER RAND"), (400, "AEUSSERER RAND")]:
    ry = rad / 1.35
    d.ellipse([cx - rad, cy - ry, cx + rad, cy + ry], outline=(120, 200, 255, 70), width=1)
    if name == "AEUSSERER RAND":
        d.text((cx - 50, cy + ry + 2), name, fill=(150, 215, 255, 110), font=f)
d.text((14, 330), "UNBEKANNTE\nREGIONEN", fill=(150, 215, 255, 110), font=fb)
hx, hy = 372 * S, 252 * S
d.ellipse([hx - 70, hy - 50, hx + 70, hy + 55], outline=(255, 190, 90, 110), width=2)
d.text((hx - 40, hy + 58), "HUTT-RAUM", fill=(255, 200, 110, 170), font=f)
pos = {p["key"]: (p["x"] * S, p["y"] * S) for p in P}
def route(keys, name, lab):
    pts = [pos[k] for k in keys]
    lab = (lab[0] * S, lab[1] * S)
    d.line(pts, fill=(255, 220, 140, 90), width=2)
    d.text(lab, name, fill=(255, 220, 140, 150), font=f)
route(["coruscant", "corellia", "geonosis", "tatooine"], "CORELLIANISCHER RUN", (283, 280))
route(["coruscant", "garnison", "mandalore", "korriban"], "PERLEMIANISCHE ROUTE", (330, 136))
route(["mygeeto", "garnison", "flotte", "narshaddaa", "scarif"], "HYDIANISCHER WEG", (150, 182))
route(["coruscant", "onderon", "bespin", "hoth"], "RIMMA-HANDELSROUTE", (40, 372))
im.resize((1024, 1024), Image.LANCZOS).save(out + "/gfx/ow/sk/galaxis.jpg", quality=90)

# ---------- planets 128x128 RGBA
def planet(p, seed):
    N = 128; rs = np.random.RandomState(seed)
    y, x = np.mgrid[0:N, 0:N].astype(np.float32)
    R = 50.0 if p["art"] == "ring" else 58.0
    u = (x - 64) / R; v = (y - 64) / R; rr = u * u + v * v
    m = rr <= 1; z = np.sqrt(np.clip(1 - rr, 0, 1))
    shade = np.clip(0.18 + 0.9 * (-0.55 * u - 0.45 * v + 0.75 * z), 0, 1)
    def noise(k):
        return np.array(Image.fromarray((rs.rand(k, k) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)).astype(np.float32) / 255
    n = noise(10) * 0.6 + noise(24) * 0.4
    base = np.array(p["farbe"], np.float32)[None, None, :]
    col = base * (0.7 + 0.6 * n[..., None])
    art = p["art"]
    if art == "erde":
        water = n < 0.5
        col[water] = np.array([0.15, 0.3, 0.6])
        cloud = noise(16) > 0.68
        col[cloud] = col[cloud] * 0.3 + 0.7
    elif art == "gas":
        band = (np.sin(v * 14 + n * 3) + 1) / 2
        col = base * (0.6 + 0.6 * band[..., None])
    elif art == "lava":
        crack = np.abs(n - 0.5) < 0.05
        col = np.array([0.18, 0.1, 0.08]) * (0.7 + 0.6 * n[..., None])
        col[crack] = [1.0, 0.45, 0.1]
    elif art == "eis":
        col = base * (0.85 + 0.25 * n[..., None])
    elif art == "dunkel":
        col = base * (0.5 + 0.5 * n[..., None])
    elif art == "todesstern":
        col = base * (0.85 + 0.2 * n[..., None])
        trench = np.abs(v) < 0.035
        col[trench] *= 0.4
        dish = ((u + 0.35) ** 2 + (v + 0.38) ** 2) < 0.06
        col[dish] *= 0.55
        panels = ((x.astype(int) // 6 + y.astype(int) // 6) % 2 == 0)
        col[panels] *= 0.93
    elif art == "stadt":
        col = base * (0.55 + 0.4 * n[..., None])
    o = np.zeros((N, N, 4), np.float32)
    o[..., :3] = col * shade[..., None]
    if art == "stadt":
        lt = (rs.rand(N, N) > 0.86) & (shade < 0.55) & m
        o[lt, :3] = [1.0, 0.85, 0.5]
    rim = np.clip(1 - np.abs(np.sqrt(rr) - 1) * 18, 0, 1) * 0.55
    o[..., :3] += rim[..., None] * np.array([0.4, 0.7, 1.0])
    o[..., 3] = np.clip(m * 1.0 + rim, 0, 1)
    if art == "ring":
        img2 = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8), "RGBA")
        rg = Image.new("RGBA", (N, N), (0, 0, 0, 0)); dr = ImageDraw.Draw(rg)
        dr.ellipse([4, 52, 124, 76], outline=(220, 170, 120, 230), width=4)
        # front half of the ring over the planet
        front = Image.new("RGBA", (N, N), (0, 0, 0, 0)); front.paste(rg.crop((0, 64, N, N)), (0, 64))
        back = Image.new("RGBA", (N, N), (0, 0, 0, 0)); back.paste(rg.crop((0, 0, N, 64)), (0, 0))
        res = Image.alpha_composite(back, img2); res = Image.alpha_composite(res, front)
        return res
    if art == "loch": # black hole seen edge-on: dark core, photon ring, glowing disk, light bent over the top
        q = np.sqrt(rr); w = np.arctan2(v, u)
        o = np.zeros((N, N, 4), np.float32)
        def add(a, c):
            o[..., :3] += a[..., None] * np.array(c, np.float32); o[..., 3] += a
        halo = np.exp(-((q - 0.60) / 0.11) ** 2) * (0.55 + 0.45 * np.cos(w + 2.6)) # brighter on the side that turns towards us
        add(np.clip(halo * (0.75 + 0.5 * n), 0, 1), [1.0, 0.55, 0.22])
        add(np.exp(-((q - 0.47) / 0.022) ** 2), [1.0, 0.9, 0.72])
        o[q < 0.44] = [0, 0, 0, 1]
        e = np.sqrt((u / 1.05) ** 2 + ((v - 0.06) / 0.16) ** 2)
        disk = np.clip(1 - np.abs(e - 0.72) * 2.6, 0, 1) * ((v > 0.04) | (q > 0.46)) * (0.6 - 0.35 * u)
        add(np.clip(disk * (0.8 + 0.6 * n), 0, 1), [1.0, 0.72, 0.4])
        return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8), "RGBA")
    if art == "schiff":
        img2 = Image.new("RGBA", (N, N), (0, 0, 0, 0)); dr = ImageDraw.Draw(img2)
        dr.polygon([(10, 90), (118, 64), (10, 38)], fill=(150, 155, 165, 255), outline=(200, 225, 255, 255))
        dr.polygon([(30, 64), (70, 56), (70, 72)], fill=(110, 115, 125, 255))
        dr.rectangle([18, 58, 34, 70], fill=(90, 95, 105, 255))
        dr.ellipse([6, 58, 16, 70], fill=(120, 190, 255, 255))
        return img2
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8), "RGBA")

for i, p in enumerate(P):
    planet(p, 100 + i).save(out + "/gfx/ow/sk/p_%s.tga" % p["key"])

# ---------- marks 64x64
def mark(name, draw):
    im2 = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); draw(ImageDraw.Draw(im2)); im2.save(out + "/gfx/ow/sk/%s.tga" % name)
mark("ring", lambda d: [d.ellipse([3, 3, 60, 60], outline=(120, 220, 255, 255), width=3),
                        d.line([(32, 0), (32, 8)], fill=(120, 220, 255, 255), width=3), d.line([(32, 56), (32, 64)], fill=(120, 220, 255, 255), width=3),
                        d.line([(0, 32), (8, 32)], fill=(120, 220, 255, 255), width=3), d.line([(56, 32), (64, 32)], fill=(120, 220, 255, 255), width=3)])
mark("haken", lambda d: [d.polygon([(32, 2), (62, 32), (32, 62), (2, 32)], fill=(255, 190, 40, 235), outline=(255, 240, 180, 255)),
                         d.rectangle([28, 14, 36, 40], fill=(40, 20, 0, 255)), d.rectangle([28, 45, 36, 53], fill=(40, 20, 0, 255))])
mark("hier", lambda d: [d.polygon([(32, 62), (8, 14), (56, 14)], fill=(90, 255, 130, 235), outline=(220, 255, 230, 255))])
# v34: a legend was seen (golden star), a bounty hides (red cross hairs)
import math as _m
mark("legende", lambda d: [d.polygon([(32 + (30 if i % 2 == 0 else 13) * _m.sin(i * _m.pi / 5), 33 - (30 if i % 2 == 0 else 13) * _m.cos(i * _m.pi / 5)) for i in range(10)],
                                     fill=(255, 215, 90, 245), outline=(255, 250, 210, 255))])
mark("ziel", lambda d: [d.ellipse([10, 10, 54, 54], outline=(255, 80, 60, 255), width=6), d.ellipse([27, 27, 37, 37], fill=(255, 80, 60, 255)),
                        d.line([(32, 0), (32, 18)], fill=(255, 80, 60, 255), width=5), d.line([(32, 46), (32, 64)], fill=(255, 80, 60, 255), width=5),
                        d.line([(0, 32), (18, 32)], fill=(255, 80, 60, 255), width=5), d.line([(46, 32), (64, 32)], fill=(255, 80, 60, 255), width=5)])
# 1x1-ish solid for panel glow (16x16)
Image.new("RGBA", (16, 16), (40, 120, 200, 255)).save(out + "/gfx/ow/sk/fuellung.tga")
print("ok")
