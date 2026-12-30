#!/usr/bin/env python3
# v2.82: Auftragsbrett und lockeres Gitter (eigene Modelle, eigene Texturen). dinge84.py ZIEL
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
exec(open(H + '/../../v267/tools/dinge.py').read().split("\nM = 'models")[0])
M = 'models/map_objects/ow/'
G = 2  # Zeichnung doppelt so gross, dann verkleinert
# ---- Brett: Vorderseite 512x512 (Zettel aus Licht, verschiedene Hoehen, einer haengt schief)
b = rausch(512, (46, 50, 58), 7); d = ImageDraw.Draw(b)
d.rectangle((0, 0, 511, 511), outline=(92, 98, 110), width=14); d.rectangle((16, 16, 495, 495), outline=(18, 20, 24), width=5)
for x, y in ((9, 9), (502, 9), (9, 502), (502, 502)): d.ellipse((x-5, y-5, x+5, y+5), fill=(150, 154, 160))
b.save(D + '/brett.tga')
l = Image.new('RGB', (512, 512)); d = ImageDraw.Draw(l)
def zettel(x, y, w, h, f, zeilen, kopf=True, grad=0):
    z = Image.new('RGB', (w, h), tuple(c // 5 for c in f)); e = ImageDraw.Draw(z)
    e.rectangle((0, 0, w-1, h-1), outline=f, width=3)
    yy = 12
    if kopf:
        e.rectangle((12, yy, 12 + w // 4, yy + w // 4), outline=f, width=3); e.ellipse((12 + w // 13, yy + 6, 12 + w // 5, yy + w // 7), fill=f)
        e.rectangle((22 + w // 4, yy + 2, w - 14, yy + 12), fill=f); e.rectangle((22 + w // 4, yy + 22, w - 14 - w // 5, yy + 28), fill=tuple(c * 2 // 3 for c in f)); yy += w // 4 + 12
    for i in range(zeilen):
        e.rectangle((12, yy, w - 14 - random.randint(0, w // 3), yy + 5), fill=tuple(c // 2 for c in f)); yy += 14
        if yy > h - 14: break
    m = Image.new('L', (w, h), 255).rotate(grad, expand=True, resample=Image.BICUBIC); z = z.rotate(grad, expand=True, resample=Image.BICUBIC)
    l.paste(z, (x, y), m)
blau, gelb, rot = (90, 190, 255), (255, 200, 90), (255, 96, 70)
d.rectangle((34, 34, 478, 62), fill=(22, 48, 66)); d.rectangle((42, 42, 210, 54), fill=blau)
for i in range(9): d.rectangle((392 + i * 9, 40, 396 + i * 9, 56), fill=blau if i < 6 else (24, 50, 70))
zettel(38, 78, 200, 176, blau, 8); zettel(262, 78, 210, 130, gelb, 5); zettel(38, 272, 128, 196, rot, 9); zettel(184, 274, 140, 120, blau, 6, False); zettel(346, 228, 120, 150, blau, 7)
zettel(196, 410, 104, 62, (150, 150, 140), 2, False, 7); zettel(340, 396, 132, 74, gelb, 3, False)
l.filter(ImageFilter.GaussianBlur(.7)).save(D + '/brett_licht.tga')
s1, s2 = S('brett', M + 'brett'), S('licht', M + 'brett_licht')
s1.box((-2.2, 0, 48), (1.8, 30, 28), uv=1.0)
for y in (-30.6, 30.6): s1.box((-1.2, y, 47), (2.6, 1.3, 31), uv=.3)
s1.box((-1.0, 0, 77.4), (3.2, 32, 1.4), uv=.3); s1.box((-1.4, 0, 19), (2.4, 32, 1.2), uv=.3)
s2.quad([(-.1, -28, 21.5), (-.1, 28, 21.5), (-.1, 28, 74.5), (-.1, -28, 74.5)], ((0, 1), (1, 1), (1, 0), (0, 0)))
md3(D + '/brett.md3', [s1, s2])
# ---- Gitter 256x256: Lamellen, eine Schraube fehlt, dahinter schwaches Licht
g = rausch(256, (84, 82, 78), 11); d = ImageDraw.Draw(g)
d.rectangle((0, 0, 255, 255), outline=(52, 50, 46), width=6); d.rectangle((26, 26, 229, 229), fill=(12, 10, 8))
for i in range(8):
    y = 32 + i * 25
    for k in range(9): d.line((28, y + k, 227, y + k + (2 if i == 5 else 0)), fill=tuple(int(c * (1.15 - k * .09)) for c in (112, 108, 100)))
    for k in range(5): d.line((28, y + 11 + k, 227, y + 11 + k), fill=(int(64 - k * 9), int(44 - k * 7), int(20 - k * 3)))
for n, (x, y) in enumerate(((14, 14), (241, 14), (14, 241), (241, 241))):
    d.ellipse((x-6, y-6, x+6, y+6), fill=(20, 18, 16) if n == 3 else (150, 146, 138))
    if n != 3: d.line((x-4, y-2, x+4, y+2), fill=(60, 58, 54), width=2)
d.line((236, 200, 250, 236), fill=(160, 156, 148), width=2); d.line((232, 206, 244, 238), fill=(150, 146, 138), width=1)
g.save(D + '/gitter.tga')
r = S('gitter', M + 'gitter')
r.quad([(-1.6, -21, 3), (-.2, 21, 3), (-.2, 21, 43), (-1.6, -21, 43)], ((0, 1), (1, 1), (1, 0), (0, 0)))  # links sitzt es fest, rechts steht es ab
r.quad([(-.2, 21, 3), (-4, 21, 3), (-4, 21, 43), (-.2, 21, 43)], ((0, 1), (.04, 1), (.04, 0), (0, 0)))
r.quad([(-4, 21, 43), (-4, -21, 43), (-1.6, -21, 43), (-.2, 21, 43)], ((0, .04), (1, .04), (1, 0), (0, 0)))
r.quad([(-4, -21, 3), (-1.6, -21, 3), (-1.6, -21, 43), (-4, -21, 43)], ((0, 1), (.04, 1), (.04, 0), (0, 0)))
md3(D + '/gitter.md3', [r])
