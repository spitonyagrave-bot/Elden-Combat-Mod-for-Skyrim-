# Schriftatlas fuer Sternkarte, Dialogbox, HUD: gfx/ow/nk/schrift.tga (2048x1024) + schatten.tga (weich, 1024x512, gleiche Koordinaten)
# und die Masse als g_openworld_schrift_daten.inc.   python3 schrift.py ZIEL.inc
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACES = ["barlow500", "rajdhani700", "rajdhani600"]
SIZES = [22, 36, 60]
CODES = [c for c in range(33, 127)] + [0x84, 0x85, 0x91, 0x92, 0x93, 0x95, 0x96, 0xB0, 0xB7, 0xC4, 0xD6, 0xDC, 0xD7, 0xDF, 0xE4, 0xE9, 0xF6, 0xFC]
W, H = 2048, 1024
a = Image.new("L", (W, H), 0); d = ImageDraw.Draw(a)
adv, tab, asc = [], [], []
x = y = 2; zeile = 0
for g, px in sorted(enumerate(SIZES), key=lambda t: -t[1]):
    pad = 2 + px // 9
    for f, name in enumerate(FACES):
        font = ImageFont.truetype(f"{D}/schrift/{name}.ttf", px, layout_engine=ImageFont.Layout.BASIC)
        asc_px = font.getmetrics()[0]
        for c in CODES:
            ch = bytes([c]).decode("cp1252")
            l, t, r, b = font.getbbox(ch)
            w, h = r - l + 2 * pad, b - t + 2 * pad
            if x + w + 1 > W:
                x = 2; y += zeile + 1; zeile = 0
            assert y + h < H, "Atlas voll"
            d.text((x + pad - l, y + pad - t), ch, font=font, fill=255)
            tab.append((f, g, c, x, y, w, h, l - pad, t - pad - asc_px))
            x += w + 1; zeile = max(zeile, h)
print("belegt bis", y + zeile, "von", H)
for f, name in enumerate(FACES):
    font = ImageFont.truetype(f"{D}/schrift/{name}.ttf", 1000, layout_engine=ImageFont.Layout.BASIC)
    adv.append([round(font.getlength(bytes([c]).decode("cp1252"))) if c in CODES or c == 32 else 0 for c in range(256)])
def rgba(al, pfad):
    im = Image.new("RGBA", al.size, (255, 255, 255, 0)); im.putalpha(al); im.save(pfad)
rgba(a, f"{D}/gfx/ow/nk/schrift.tga")
s = np.minimum(255, np.asarray(a.resize((W // 2, H // 2), Image.BOX).filter(ImageFilter.GaussianBlur(1.3)), dtype=np.float32) * 1.7).astype(np.uint8)
rgba(Image.fromarray(s), f"{D}/gfx/ow/nk/schatten.tga")
with open(sys.argv[1], "w", newline="\n") as o:
    o.write("// erzeugt von wip/sternkarte-neu/tools/schrift.py: Masse der Schrift in gfx/ow/nk/schrift.tga (Rajdhani, Barlow Semi Condensed, freie Lizenz OFL)\n")
    o.write("constexpr int OWT_NZ = %d; // letters\nconstexpr int OWT_GROESSEN = 3, OWT_FACES = 3;\nconst short owt_px[OWT_GROESSEN] = { %s };\n" % (len(CODES), ", ".join(map(str, SIZES))))
    nr = [-1] * 256
    for i, c in enumerate(CODES): nr[c] = i
    o.write("const signed char owt_nr[256] = {\n" + "".join("\t" + " ".join("%d," % v for v in nr[i:i + 32]) + "\n" for i in range(0, 256, 32)) + "};\n")
    o.write("const short owt_adv[OWT_FACES][256] = { // width of a letter, 1000 = height of the font\n")
    for z in adv: o.write("\t{\n" + "".join("\t\t" + " ".join("%d," % v for v in z[i:i + 32]) + "\n" for i in range(0, 256, 32)) + "\t},\n")
    o.write("};\nstruct owt_glyph_t { short x, y; unsigned char w, h; signed char ox, oy; };\nconst owt_glyph_t owt_glyph[OWT_FACES][OWT_GROESSEN][OWT_NZ] = {\n")
    m = {(t[0], t[1], t[2]): t[3:] for t in tab}
    for f in range(3):
        o.write("\t{\n")
        for g in range(3):
            o.write("\t\t{\n")
            z = ["{ %d, %d, %d, %d, %d, %d }," % m[f, g, c] for c in CODES]
            for i in range(0, len(z), 6): o.write("\t\t\t" + " ".join(z[i:i + 6]) + "\n")
            o.write("\t\t},\n")
        o.write("\t},\n")
    o.write("};\n")
assert max(t[5] for t in tab) < 256 and max(t[6] for t in tab) < 256 and min(t[8] for t in tab) > -128
