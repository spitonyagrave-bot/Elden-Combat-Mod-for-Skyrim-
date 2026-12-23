# v2.67: drei kleine eigene Dinge (Meditationsstein, Holocron auf Sockel, verstecktes Buendel) als MD3 mit eigenen Texturen
import struct, math, random, os, sys
from PIL import Image, ImageDraw, ImageFilter
Z = sys.argv[1]; D = Z + '/models/map_objects/ow'; os.makedirs(D, exist_ok=True)
random.seed(7)

def enc(n):
    x, y, z = n
    l = math.sqrt(x*x+y*y+z*z) or 1; x, y, z = x/l, y/l, z/l
    if x == 0 and y == 0: return (0 if z > 0 else 128) << 8 | 0  # lat low byte
    lng = int(math.degrees(math.atan2(y, x)) * 255/360) & 255
    lat = int(math.degrees(math.acos(max(-1, min(1, z)))) * 255/360) & 255
    return lng << 8 | lat

class S:  # one surface
    def __init__(s, name, shader): s.n, s.sh, s.v, s.t = name, shader, [], []
    def quad(s, p, uv=((0,0),(1,0),(1,1),(0,1))):
        a, b, c = p[0], p[1], p[2]
        u = [b[i]-a[i] for i in range(3)]; w = [c[i]-a[i] for i in range(3)]
        n = (u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0])
        i = len(s.v)
        for q, t in zip(p, uv): s.v.append((q, n, t))
        for k in range(1, len(p)-1): s.t.append((i, i+k+1, i+k))
    def dreh(s, prof, seg, cx=0, cy=0, uvs=1.0):  # lathe; prof = [(r,z)...] from below to the top
        for k in range(len(prof)-1):
            (r0, z0), (r1, z1) = prof[k], prof[k+1]
            for i in range(seg):
                a, b = 2*math.pi*i/seg, 2*math.pi*(i+1)/seg
                P = lambda r, z, w: (cx+r*math.cos(w), cy+r*math.sin(w), z)
                q = [P(r0,z0,a), P(r0,z0,b), P(r1,z1,b), P(r1,z1,a)]
                f = lambda p: ((p[0]-cx)/60*uvs+.5, (p[1]-cy)/60*uvs+.5) if abs(z1-z0) < abs(r1-r0) else None
                uv = [f(p) for p in q]
                if uv[0] is None: uv = [(i/seg*4, z0/30), ((i+1)/seg*4, z0/30), ((i+1)/seg*4, z1/30), (i/seg*4, z1/30)]
                if r1 < .01: q, uv = q[:3], uv[:3]
                if r0 < .01: q, uv = [q[0], q[2], q[3]], [uv[0], uv[2], uv[3]]
                s.quad(q, uv)
    def box(s, c, h, yaw=0, uv=1.0):
        cs, sn = math.cos(yaw), math.sin(yaw)
        def P(x, y, z): return (c[0]+x*cs-y*sn, c[1]+x*sn+y*cs, c[2]+z)
        a, b, d = h
        F = [[(-a,-b,d),(a,-b,d),(a,b,d),(-a,b,d)], [(-a,b,-d),(a,b,-d),(a,-b,-d),(-a,-b,-d)],
             [(a,-b,-d),(a,b,-d),(a,b,d),(a,-b,d)], [(-a,b,-d),(-a,-b,-d),(-a,-b,d),(-a,b,d)],
             [(-a,-b,-d),(a,-b,-d),(a,-b,d),(-a,-b,d)], [(a,b,-d),(-a,b,-d),(-a,b,d),(a,b,d)]]
        for q in F: s.quad([P(*p) for p in q], ((0,uv),(uv,uv),(uv,0),(0,0)))

def md3(path, surfs):
    al = [q for s in surfs for q, _, _ in s.v]
    mn = [min(p[i] for p in al) for i in range(3)]; mx = [max(p[i] for p in al) for i in range(3)]
    r = max(math.sqrt(sum(c*c for c in p)) for p in al)
    fr = struct.pack('<3f3f3ff16s', *mn, *mx, 0, 0, 0, r, b'ow')
    out = b''
    for s in surfs:
        nv, nt = len(s.v), len(s.t); assert nv < 1000 and nt < 2000
        sh = struct.pack('<64si', s.sh.encode(), 0); tr = b''.join(struct.pack('<3i', *t) for t in s.t)
        st = b''.join(struct.pack('<2f', *t) for _, _, t in s.v)
        xy = b''.join(struct.pack('<3hH', *[int(round(c*64)) for c in p], enc(n)) for p, n, _ in s.v)
        ot = 108; os_ = ot+len(tr); ost = os_+len(sh); ox = ost+len(st); end = ox+len(xy)
        out += struct.pack('<4s64siiiiiiiiii', b'IDP3', s.n.encode(), 0, 1, 1, nv, nt, ot, os_, ost, ox, end) + tr + sh + st + xy
    ofr = 108; otg = ofr+len(fr)
    h = struct.pack('<4si64siiiiiiiii', b'IDP3', 15, os.path.basename(path).encode(), 0, 1, 0, len(surfs), 0, ofr, otg, otg, otg+len(out))
    open(path, 'wb').write(h+fr+out); print(path, len(al), mn, mx)

def rausch(g, basis, streu, blur=1.2):
    im = Image.new('RGB', (g, g)); px = im.load()
    for y in range(g):
        for x in range(g):
            k = random.gauss(0, streu); px[x, y] = tuple(max(0, min(255, int(c+k))) for c in basis)
    gross = Image.new('L', (g//8, g//8)); gx = gross.load()
    for y in range(g//8):
        for x in range(g//8): gx[x, y] = random.randint(90, 165)
    gross = gross.resize((g, g), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(blur))
    a, b = im.load(), gross.load()
    for y in range(g):
        for x in range(g): a[x, y] = tuple(min(255, c*b[x, y]//128) for c in a[x, y])
    return im

M = 'models/map_objects/ow/'
stein = rausch(256, (122, 114, 100), 22); d = ImageDraw.Draw(stein)
for r, w, c in ((108, 5, (70, 63, 52)), (104, 2, (165, 154, 130)), (52, 4, (72, 65, 54))): d.ellipse((128-r, 128-r, 128+r, 128+r), outline=c, width=w)
for i in range(8):
    a = i*math.pi/4; p = lambda r, q: (128+r*math.cos(a+q), 128+r*math.sin(a+q))
    d.line([p(58, 0), p(98, 0)], fill=(76, 68, 56), width=3); d.line([p(70, -.12), p(86, 0), p(70, .12)], fill=(76, 68, 56), width=2)
stein.filter(ImageFilter.GaussianBlur(.6)).save(D+'/stein.tga')
rausch(64, (222, 206, 170), 8).save(D+'/wachs.tga')
fl = Image.new('RGB', (32, 64)); fd = fl.load()
for y in range(64):
    for x in range(32):
        t = y/63; b = max(0, 1-abs(x-15.5)/(3+11*math.sin(math.pi*min(1, t**.8))))
        k = b*min(1, t*2.2)*(1 if t < .92 else .5); fd[x, y] = (int(255*k), int(190*k**1.3), int(90*k**2))
fl.save(D+'/flamme.tga')
h = Image.new('RGB', (128, 128), (20, 60, 120)); d = ImageDraw.Draw(h)
for r in range(60, 0, -4): d.ellipse((64-r, 64-r, 64+r, 64+r), fill=(30+int(2.2*(60-r)), 90+int(2.4*(60-r)), 170+int(1.4*(60-r))))
gold = (196, 158, 84); dk = (92, 66, 30)
d.rectangle((0, 0, 127, 127), outline=gold, width=13); d.rectangle((13, 13, 114, 114), outline=dk, width=2)
for a, b, sx, sy in ((0, 0, 1, 1), (127, 0, -1, 1), (0, 127, 1, -1), (127, 127, -1, -1)): d.polygon([(a, b), (a+44*sx, b), (a, b+44*sy)], fill=gold); d.line([(a+44*sx, b), (a, b+44*sy)], fill=dk, width=2)
d.ellipse((46, 46, 82, 82), outline=gold, width=5); d.line((64, 20, 64, 46), fill=gold, width=4); d.line((64, 82, 64, 108), fill=gold, width=4)
h.save(D+'/holocron.tga')
tuch = rausch(128, (84, 70, 52), 12, .7); d = ImageDraw.Draw(tuch)
for i in range(0, 128, 3): d.line((0, i, 127, i), fill=tuple(int(c*.86) for c in (84, 70, 52)))
for x in (30, 34, 92, 96): d.line((x, 0, x, 127), fill=(44, 34, 24), width=2)
tuch.save(D+'/buendel.tga')

s = S('stein', M+'stein'); s.dreh([(27, 0), (28, 5), (25, 8), (0.001, 8)], 20)
w = S('wachs', M+'wachs'); f = S('flamme', M+'flamme')
for i, (a, ho) in enumerate(((2.4, 9), (2.9, 6), (3.4, 11), (3.85, 7))):  # four candles at the wall side
    x, y = 21*math.cos(a), 21*math.sin(a); w.dreh([(2.1, 8), (1.9, 8+ho), (0.001, 8+ho-.4)], 7, x, y)
    for q in (0, math.pi/2):
        cx, cy = 1.6*math.cos(q), 1.6*math.sin(q); z = 8+ho-.5
        for sgn in (1, -1): f.quad([(x-cx*sgn, y-cy*sgn, z), (x+cx*sgn, y+cy*sgn, z), (x+cx*sgn, y+cy*sgn, z+5.5), (x-cx*sgn, y-cy*sgn, z+5.5)], ((0, 1), (1, 1), (1, 0), (0, 0)))
md3(D+'/meditation.md3', [s, w, f])
s = S('sockel', M+'stein'); s.dreh([(15, 0), (15, 4), (9, 8), (8, 32), (13, 36), (13, 39), (0.001, 39)], 12, uvs=1.6)
k = S('holocron', M+'holocron'); k.box((0, 0, 44.5), (5, 5, 5), .5)
md3(D+'/holocron.md3', [s, k])
b = S('buendel', M+'buendel'); b.box((0, 0, 6), (13, 9, 6), .2); b.box((3, 1, 14), (8, 6, 2.6), -.35); b.box((-14, 7, 3), (4, 5, 3), .9)
md3(D+'/buendel.md3', [b])
open(Z+'/shaders/ow_v267.shader', 'w').write('''// v2.67: Kerzenflamme und Holocron
models/map_objects/ow/flamme
{
	cull	twosided
	{
		map models/map_objects/ow/flamme.tga
		blendFunc GL_ONE GL_ONE
		rgbGen wave noise 0.75 0.25 0 3
	}
}

models/map_objects/ow/holocron
{
	{
		map models/map_objects/ow/holocron.tga
		rgbGen lightingDiffuse
	}
	{
		map models/map_objects/ow/holocron.tga
		blendFunc GL_ONE GL_ONE
		rgbGen wave sin 0.45 0.2 0 0.35
	}
}
''')
