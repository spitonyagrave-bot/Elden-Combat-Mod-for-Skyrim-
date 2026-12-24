# v2.70b: the legs of the Twi'lek and Zabrak women get the five stages too. The pictures of the game (hips_01..04) are not
# copied: the shader lays a veil (pale skin, veins) over the original. usage: beine.py GESICHTER_ORDNER(entpackt) ZIEL
import sys, random, math, glob, re, os
from PIL import Image, ImageDraw, ImageFilter
quelle, ziel = sys.argv[1], sys.argv[2]
random.seed(270)
# base colour, cover and vein strength as in tf_torso_01_arms_N.png of part 2
deck = {}
for s in (2, 3, 4, 5):
    im = Image.open(f'{quelle}/models/players/k/t/tf_torso_01_arms_{s}.png').convert('RGBA')
    p = im.getpixel((5, 5))
    deck[s] = p
W = 512
def ader(d, x, y, w, len_, b, a):
    if w < 0.5 or len_ < 8: return
    pts = [(x, y)]
    for _ in range(int(len_ / 7)):
        w0 = w
        b += random.uniform(-0.28, 0.28)
        x += math.cos(b) * 7; y += math.sin(b) * 7
        pts.append((x, y))
        if random.random() < 0.16:
            ader(d, x, y, w * 0.6, len_ * 0.5, b + random.choice((-1, 1)) * random.uniform(0.4, 0.9), a)
    for ox in (-W, 0, W):
        for oy in (-W, 0, W):
            d.line([(px + ox, py + oy) for px, py in pts], fill=a, width=max(1, round(w)))
adern = []
random.seed(27)
start = [(random.uniform(0, W), random.uniform(0, W), random.uniform(1.6, 3.6), random.uniform(90, 210), random.uniform(1.1, 2.0)) for _ in range(26)]
for s, n, a in ((2, 5, 90), (3, 12, 150), (4, 20, 205), (5, 26, 235)):
    random.seed(99)
    m = Image.new('L', (W, W), 0)
    d = ImageDraw.Draw(m)
    for q in start[:n]:
        ader(d, *q, a)
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    grund = deck[s]
    haut = Image.new('RGBA', (W, W), grund)
    blau = Image.new('RGBA', (W, W), (62, 58, 108, 235))
    haut.paste(blau, (0, 0), m)
    haut.save(f'{ziel}/models/players/k/t/bein_{s}.png')
    print(s, grund)
out = ["// v2.70b: legs (tools/beine.py)\n"]
for art, nr in (('tf', ((1, True), (2, False), (3, False), (4, False))), ('zf', ((1, False), (2, False), (3, False), (4, False)))):
    for n, stoff in nr:
        for s in (2, 3, 4, 5):
            o = f'models/players/jedi_{art}/hips_0{n}'
            grund = 'lightingDiffuseEntity' if art == 'tf' else 'lightingDiffuse'
            t = f'k/{art}_hips_0{n}_{s}\n{{\n\t{{\n\t\tmap {o}\n\t\tblendFunc GL_ONE GL_ZERO\n\t\trgbGen {grund}\n\t}}\n'
            t += f'\t{{\n\t\tmap models/players/k/t/bein_{s}\n\t\tblendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA\n\t\trgbGen lightingDiffuse\n\t}}\n'
            if stoff:
                t += f'\t{{\n\t\tmap {o}\n\t\tblendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA\n\t\trgbGen lightingDiffuse\n\t}}\n'
            out.append(t + '}\n')
open(f'{ziel}/shaders/ow_k_bein.shader', 'w').write(''.join(out))
# every name the DLL may put into a skin it writes itself
namen = set()
for f in glob.glob(f'{quelle}/shaders/ow_k_*.shader') + [f'{ziel}/shaders/ow_k_bein.shader']:
    namen |= set(re.findall(r'^(k/\w+)', open(f, encoding='latin-1').read(), re.M))
namen = sorted(x[2:] for x in namen if re.search(r'_(torso|arms|hands|hips)\w*_[1-5]$', x))
open(f'{ziel}/models/players/k/flaechen.txt', 'w').write(' '.join(namen) + '\n')
print(len(namen), 'Flaechen')
