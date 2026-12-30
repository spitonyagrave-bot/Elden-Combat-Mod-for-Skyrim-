# v2.81 acht Masken der Huellen als MD3 (models/ow/schrein/maske0..7.md3) aus denselben Formen wie die Relikte der Karte. masken.py ZIEL
import sys, os, math, struct
Z = os.path.abspath(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../schrein')
import numpy as np, bau
from PIL import Image
import relikte as rl
D = f'{Z}/models/ow/schrein'; os.makedirs(D, exist_ok=True); os.makedirs(f'{Z}/shaders', exist_ok=True)
T0 = sys.argv[2]   # textures/ow_sr of the map
for k in range(8):
    b = bau.Bau(); rl.gesicht(b, k, .60, True, False); al = {}
    for T in b.mesh.values():
        for s, p, n, uv in T: al.setdefault(s, []).append((p, n, uv))
    fl = b''; nf = 0; alle = []
    for s, T in al.items():
        for o9 in range(0, len(T), 320):
            t9 = T[o9:o9 + 320]; v = {}; tri = []
            for p, n, uv in t9:
                e = []
                for a in range(3):
                    q = tuple(round(float(c), 2) for c in (-p[a][1], p[a][0], p[a][2])); m = tuple(round(float(c), 2) for c in (-n[a][1], n[a][0], n[a][2])); e.append(v.setdefault((q, m, (round(float(uv[a][0]), 3), round(float(uv[a][1]), 3))), len(v)))
                tri.append(e[::-1])     # md3 winds the other way round than the map models
            assert len(v) < 1000; alle += [q for q, _, _ in v]; nf += 1
            def nrm(n): l = math.sqrt(sum(c * c for c in n)) or 1; x, y, z = [c / l for c in n]; return (int(math.atan2(y, x) * 255 / (2 * math.pi)) & 255) << 8 | (int(math.acos(max(-1, min(1, z))) * 255 / (2 * math.pi)) & 255)
            A = b''.join(struct.pack('<3i', *t) for t in tri); S = ('models/ow/schrein/' + s).encode().ljust(64, b'\0') + struct.pack('<i', 0)
            U = b''.join(struct.pack('<2f', *u) for _, _, u in v); X = b''.join(struct.pack('<3hH', *[round(c * 64) for c in q], nrm(m)) for q, m, _ in v); o = 108; oS = o + len(A); oU = oS + len(S); oX = oU + len(U)
            fl += b'IDP3' + (s[:50] + str(nf)).encode().ljust(64, b'\0') + struct.pack('<10i', 0, 1, 1, len(v), len(tri), o, oS, oU, oX, oX + len(X)) + A + S + U + X
    lo = [min(p[i] for p in alle) for i in range(3)]; hi = [max(p[i] for p in alle) for i in range(3)]
    fr = struct.pack('<10f', *lo, *hi, 0, 0, 0, max(math.dist((0, 0, 0), p) for p in alle)) + b'f'.ljust(16, b'\0')
    open(f'{D}/maske{k}.md3', 'wb').write(b'IDP3' + struct.pack('<i', 15) + f'models/ow/schrein/maske{k}.md3'.encode().ljust(64, b'\0') + struct.pack('<9i', 0, 1, 0, nf, 0, 108, 164, 164, 164 + len(fl)) + fr + fl)
    print(k, sorted(al), len(alle), [round(a, 1) for a in lo + hi])
    globals().setdefault('MAT', set()).update(al)
o = '// v2.81 Unter dem Tempel: Masken und Saum der Huellen, der Faden\n'
for s in sorted(MAT):
    if os.path.exists(f'{T0}/{s}.tga') and not s.startswith('l_'):
        im = Image.open(f'{T0}/{s}.tga').convert('RGB'); w = min(256, im.width); im.resize((w, max(8, im.height * w // im.width)), Image.LANCZOS).save(f'{D}/{s}.jpg', quality=90)
        o += f'models/ow/schrein/{s}\n{{\n\t{{\n\t\tmap models/ow/schrein/{s}\n\t\trgbGen lightingDiffuse\n\t}}\n\t{{\n\t\tmap models/ow/schrein/{s}\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen const ( .16 .15 .15 )\n\t}}\n}}\n'
    else:
        c = '1 .16 .06' if 'rot' in s else '.4 .65 1' if 'blau' in s else '0 0 0' if 'schwarz' in s else '1 .5 .2'
        o += f'models/ow/schrein/{s}\n{{\n\tcull none\n\t{{\n\t\tmap $whiteimage\n\t\trgbGen const ( {c} )\n' + ('' if 'schwarz' in s else '\t\tglow\n') + '\t}\n}\n'
im = Image.new('RGB', (64, 64))     # the edge: bright only where the surface turns away
for y in range(64):
    for x in range(64): r = math.hypot(x - 31.5, y - 31.5) / 31.5; g = max(0, min(1, (r - .55) / .45)) ** 1.6; im.putpixel((x, y), (int(230 * g), int(34 * g), int(14 * g)))
os.makedirs(f'{Z}/gfx/ow', exist_ok=True); im.save(f'{Z}/gfx/ow/huelle_rand.jpg', quality=95)
im = Image.new('RGB', (32, 128))
for y in range(128):
    for x in range(32): d = abs(x - 15.5) / 15.5; k = .55 + .45 * math.sin(y / 128 * 2 * math.pi * 3); g = max(0, 1 - d) ** 2.4; h9 = max(0, 1 - d * 3.4) * k; im.putpixel((x, y), tuple(min(255, int(a)) for a in (230 * g + 255 * h9, 26 * g + 190 * h9, 10 * g + 150 * h9)))
im.save(f'{Z}/gfx/ow/faden_rot.jpg', quality=95)
o += '''gfx/ow/huelle_rand
{
	{
		map gfx/ow/huelle_rand
		blendFunc GL_ONE GL_ONE
		tcGen environment
		rgbGen wave sin .34 .12 0 .31
	}
}
gfx/ow/faden_rot
{
	cull none
	nopicmip
	{
		map gfx/ow/faden_rot
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
		tcMod scroll 0 -1.1
		glow
	}
	{
		map gfx/ow/faden_rot
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
		tcMod scale 1 2
		tcMod scroll 0 -2.3
	}
}
'''
open(f'{Z}/shaders/ow_huellen.shader', 'w').write(o)
