# Map builder: brushes (Valve 220 text) and meshes (OBJ) from Python. Units are game units, z is up, yaw 90 = +y = north.
import math, os
import numpy as np

P = 'textures/ow_13/'
# how large one picture is in the world (width, height)
GR = {'w_hangar_a': (448, 448), 'w_hangar_b': (448, 448), 'w_rippe': (64, 256), 'w_gang_a': (448, 224), 'w_gang_b': (224, 224), 'w_band': (256, 64),
      'w_schacht_a': (320, 320), 'w_schacht_b': (160, 320), 'w_zelle': (128, 128), 'w_archiv': (144, 288), 'w_labor': (576, 288), 'w_auge': (512, 512),
      'w_stein': (384, 384), 'w_saeule': (201, 402), 'f_stein': (320, 320), 'f_hangar': (512, 512), 'f_hangar_linie': (256, 256), 'f_gang': (128, 128),
      'f_gitter': (64, 64), 'f_loch': (64, 64), 'f_schacht': (192, 192), 'f_labor': (256, 256), 'f_archiv': (192, 192), 'f_auge': (192, 192), 'f_ring': (1024, 1024),
      'c_gang': (192, 192), 'c_dunkel': (192, 192), 'fels': (640, 640), 't_tuer': (160, 160), 't_tor': (320, 320), 'g_gitter': (128, 128),
      'm_kante': (128, 16), 'm_kante_licht': (128, 16), 'm_kante_rot': (128, 16), 'm_kante_bern': (128, 16), 'm_warn': (128, 16), 'x_feld': (128, 128)}
PX = {}  # picture size, filled by karte.py


def norm(v):
    v = np.asarray(v, float); l = np.linalg.norm(v)
    return v / l if l > 1e-9 else np.array([0, 0, 1.0])


def dreh_y(p): return (p[0], p[2], -p[1])  # OBJ files are y-up


class Bau:
    def __init__(self):
        self.welt, self.ents, self.M = [], [], [np.eye(4)]
        self.mesh = {}      # group -> list of (shader, 3 points, 3 normals, 3 uv)
        self.gruppe = 'welt'
        self.ziel = self.welt; self.grob = False

    # -- placing: with b.an(x, y, z, yaw):
    def an(self, x=0, y=0, z=0, yaw=0, pitch=0, roll=0):
        b = self
        class K:
            def __enter__(s):
                c, n = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
                m = np.array([[c, -n, 0, x], [n, c, 0, y], [0, 0, 1, z], [0, 0, 0, 1]], float)
                if pitch:
                    c, n = math.cos(math.radians(pitch)), math.sin(math.radians(pitch)); m = m @ np.array([[c, 0, n, 0], [0, 1, 0, 0], [-n, 0, c, 0], [0, 0, 0, 1]])
                if roll:
                    c, n = math.cos(math.radians(roll)), math.sin(math.radians(roll)); m = m @ np.array([[1, 0, 0, 0], [0, c, -n, 0], [0, n, c, 0], [0, 0, 0, 1]])
                b.M.append(b.M[-1] @ m)
            def __exit__(s, *a): b.M.pop()
        return K()

    def pt(self, p): return (self.M[-1] @ np.array([p[0], p[1], p[2], 1.0]))[:3]
    def vk(self, v): return self.M[-1][:3, :3] @ np.asarray(v, float)

    # everything inside goes into an entity: with b.ent(classname=..., ...):
    def ent(self, **k):
        b = self
        class K:
            def __enter__(s): s.alt = b.ziel; b.ziel = []; return s
            def __exit__(s, *a): b.ents.append((k, b.ziel)); b.ziel = s.alt
        return K()

    def punkt(self, classname, p, **k):
        q = self.pt(p); k = dict(k); k['classname'] = classname; k['origin'] = '%g %g %g' % tuple(np.round(q, 2))
        if 'angle' in k:
            d = self.vk((math.cos(math.radians(k['angle'])), math.sin(math.radians(k['angle'])), 0)); k['angle'] = round(math.degrees(math.atan2(d[1], d[0]))) % 360
        self.ents.append((k, []))

    def licht(self, p, staerke, farbe=(1, 1, 1), style=None, ziel=None, radius=None, **k):
        k.update(light=staerke, _color='%g %g %g' % tuple(farbe))
        if style is not None: k['style'] = style
        if ziel is not None:
            q = self.pt(p); z = self.pt(ziel); d = z - q; L = np.linalg.norm(d)
            k['_spot'] = 1; n = 'sp%d' % len(self.ents); k['target'] = n; k['radius'] = radius or L * .5
            self.ents.append(({'classname': 'info_null', 'targetname': n, 'origin': '%g %g %g' % tuple(np.round(z, 2))}, []))
        self.punkt('light', p, **k)

    # -- brushes -------------------------------------------------------
    def face(self, v, tex, detail, anker=None):
        """v: points as seen from outside, counter-clockwise; tex: name or (name, w, h) or (name, w, h, u, v offset)"""
        if isinstance(tex, str): tex = (tex,)
        name = tex[0]; w, h = (tex[1], tex[2]) if len(tex) > 2 else GR.get(name, (128, 128)); ou, ov = (tex[3], tex[4]) if len(tex) > 4 else (0, 0)
        a, b_, c = v[0], v[1], v[2]
        n = norm(np.cross(b_ - a, c - a))
        if abs(n[2]) > 0.999:
            u = np.array([1., 0, 0]); d = np.array([0., -1 if n[2] > 0 else 1, 0]); 
            if len(tex) > 5: r = math.radians(tex[5]); u, d = u * math.cos(r) + d * math.sin(r), d * math.cos(r) - u * math.sin(r)
        else:
            u = norm(np.cross(-n, [0, 0, 1])); d = np.cross(-n, u) * -1; d = d if d[2] < 0 else -d
            if len(tex) > 5: r = math.radians(tex[5]); u, d = u * math.cos(r) + d * math.sin(r), d * math.cos(r) - u * math.sin(r)
        px, py = PX.get(name, (64, 64)); su, sv = w / px, h / py
        ank = np.zeros(3) if anker is None else anker
        offu = -np.dot(ank, u) / su + ou / su; offv = -np.dot(ank, d) / sv + ov / sv
        f = lambda p: '( %.4f %.4f %.4f )' % tuple(p)
        return '%s %s %s %s [ %.6f %.6f %.6f %.3f ] [ %.6f %.6f %.6f %.3f ] 0 %.6f %.6f %d 0 0' % (f(a), f(c), f(b_), 'ow_13/' + name, *u, offu, *d, offv, su, sv, 134217728 if detail else 0)

    def koerper(self, faces, detail=True):
        """faces: list of (points, tex, anchor); local coordinates"""
        s = ['{']
        for v, tex, ank in faces:
            s.append(self.face([self.pt(p) for p in v], tex or 'x_caulk', detail, None if ank is None else self.pt(ank)))
        self.ziel.append('\n'.join(s + ['}']))

    def box(self, x0, y0, z0, x1, y1, z1, t='x_caulk', detail=True, **s):
        """t: all sides; o/u top/bottom, n/s/w/e sides. A wall texture ends at the upper edge of the box"""
        g = lambda k: s.get(k, s.get('seite', t) if k in 'nswe' else t)
        A = (x0, y0, z1); a = s.get('anker', A)
        q = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
        self.koerper([((q[4], q[5], q[7], q[6]), g('o'), a), ((q[2], q[3], q[1], q[0]), g('u'), a), ((q[0], q[1], q[5], q[4]), g('s'), a),
                      ((q[3], q[2], q[6], q[7]), g('n'), (x1, a[1], a[2]) if 'anker' not in s else a), ((q[2], q[0], q[4], q[6]), g('w'), (a[0], y1, a[2]) if 'anker' not in s else a), ((q[1], q[3], q[7], q[5]), g('e'), a)], detail)

    def prisma(self, poly, z0, z1, t='x_caulk', o=None, u=None, detail=True, zo=None, zu=None):
        """convex outline counter-clockwise; t one texture or a list per side; zo/zu: functions for sloped top/bottom"""
        zo = zo or (lambda p: z1); zu = zu or (lambda p: z0); n = len(poly)
        top = [(p[0], p[1], zo(p)) for p in poly]; bot = [(p[0], p[1], zu(p)) for p in poly]
        F = [(top, o or (t if isinstance(t, (str, tuple)) else 'x_caulk'), (0, 0, 0)), (bot[::-1], u or (t if isinstance(t, (str, tuple)) else 'x_caulk'), (0, 0, 0))]
        for i in range(n):
            j = (i + 1) % n; F.append(((bot[i], bot[j], top[j], top[i]), t[i] if isinstance(t, list) else t, top[i]))
        self.koerper(F, detail)

    def platte(self, x0, y0, x1, y1, z0, z1, t, loch=(), detail=True, **s):
        """slab with rectangular holes (x0,y0,x1,y1)"""
        self._teile(x0, y0, x1, y1, loch, lambda a, b, c, d: self.box(a, b, z0, c, d, z1, t, detail, **s))

    def wand(self, achse, p0, p1, a0, a1, z0, z1, t, loch=(), detail=False, **s):
        """wall normal to 'x' or 'y' between p0 and p1, along a0..a1, with holes (a0,z0,a1,z1)"""
        def f(a, b, c, d):
            if achse == 'x': self.box(p0, a, b, p1, c, d, t, detail, **{'anker': (p0, a0, z1), **s})
            else: self.box(a, p0, b, c, p1, d, t, detail, **{'anker': (a0, p0, z1), **s})
        self._teile(a0, z0, a1, z1, loch, f)

    def _teile(self, x0, y0, x1, y1, loch, f):
        ys = sorted({y0, y1, *[min(max(v, y0), y1) for l in loch for v in (l[1], l[3])]})
        for b, d in zip(ys, ys[1:]):
            L = sorted((l[0], l[2]) for l in loch if l[1] < d and l[3] > b); x = x0
            for a, c in L:
                if a > x: f(x, b, a, d)
                x = max(x, c)
            if x < x1: f(x, b, x1, d)

    def treppe(self, x0, y0, x1, y1, z0, z1, n, t, richtung='n'):
        for i in range(n):
            f0, f1 = i / n, (i + 1) / n; z = z0 + (z1 - z0) * f1
            if richtung == 'n': q = (x0, y0 + (y1 - y0) * f0, x1, y0 + (y1 - y0) * f1)
            if richtung == 's': q = (x0, y1 - (y1 - y0) * f1, x1, y1 - (y1 - y0) * f0)
            if richtung == 'e': q = (x0 + (x1 - x0) * f0, y0, x0 + (x1 - x0) * f1, y1)
            if richtung == 'w': q = (x1 - (x1 - x0) * f1, y0, x1 - (x1 - x0) * f0, y1)
            self.box(q[0], q[1], z - (z1 - z0) / n - 8, q[2], q[3], z, t)

    # -- meshes ----------------------------------------------------------
    def tri(self, sh, p, uv, nr=None, fein=72):
        p = [np.asarray(x, float) for x in p]; uv = [np.asarray(x, float) for x in uv]
        if nr is None: k = norm(np.cross(p[1] - p[0], p[2] - p[0])); nr = [k] * 3
        nr = [np.asarray(x, float) for x in nr]
        if np.linalg.norm(np.cross(p[1] - p[0], p[2] - p[0])) < 1e-3: return
        L = [np.linalg.norm(p[(i + 1) % 3] - p[i]) for i in range(3)]; i = int(np.argmax(L))
        if L[i] > fein and not self.grob:  # vertex light needs vertices
            j, k = (i + 1) % 3, (i + 2) % 3; m, mu, mn = (p[i] + p[j]) / 2, (uv[i] + uv[j]) / 2, norm(nr[i] + nr[j])
            self.tri(sh, (p[i], m, p[k]), (uv[i], mu, uv[k]), (nr[i], mn, nr[k]), fein); self.tri(sh, (m, p[j], p[k]), (mu, uv[j], uv[k]), (mn, nr[j], nr[k]), fein); return
        self.mesh.setdefault(self.gruppe, []).append((sh, [self.pt(x) for x in p], [norm(self.vk(x)) for x in nr], uv))

    def quad(self, sh, a, b_, c, d, uv=None, nr=None, fein=88, gr=None):
        """a b c d counter-clockwise seen from the front; uv = (u0,v0,u1,v1), v0 at the top"""
        if uv is None:
            w, h = gr or (128, 128); la, lb = np.linalg.norm(np.subtract(b_, a)), np.linalg.norm(np.subtract(d, a)); uv = (0, 0, la / w, lb / h)
        u0, v0, u1, v1 = uv; A, B, C, D = (u0, v1), (u1, v1), (u1, v0), (u0, v0); nr = nr or [None] * 4
        P4 = [np.asarray(x, float) for x in (a, b_, c, d)]
        if nr[0] is None: k = norm(np.cross(P4[2] - P4[0], P4[3] - P4[1])); N4 = [k] * 4
        else: N4 = [np.asarray(x, float) for x in nr]
        lu = max(np.linalg.norm(P4[1] - P4[0]), np.linalg.norm(P4[2] - P4[3])); lv = max(np.linalg.norm(P4[3] - P4[0]), np.linalg.norm(P4[2] - P4[1]))
        nu, nv = (max(1, min(10, int(math.ceil(l / fein - .01)))) for l in (lu, lv))  # vertex light needs vertices: an even grid
        g = lambda q, s, t: (q[0] * (1 - s) + q[1] * s) * (1 - t) + (q[3] * (1 - s) + q[2] * s) * t
        U4 = [np.asarray(x, float) for x in (A, B, C, D)]; ng = nu * nv == 1 and max(lu, lv) < fein * 1.05
        for i in range(nu):
            for j in range(nv):
                e = [(i / nu, j / nv), ((i + 1) / nu, j / nv), ((i + 1) / nu, (j + 1) / nv), (i / nu, (j + 1) / nv)]
                p = [g(P4, *x) for x in e]; t = [g(U4, *x) for x in e]; m = [g(N4, *x) for x in e]
                self.tri(sh, (p[0], p[1], p[2]), (t[0], t[1], t[2]), (m[0], m[1], m[2]), 1e9); self.tri(sh, (p[0], p[2], p[3]), (t[0], t[2], t[3]), (m[0], m[2], m[3]), 1e9)

    def kasten(self, sh, x0, y0, z0, x1, y1, z1, fase=0, gr=(128, 128), flaechen=None, uv=None):
        """mesh box, bevelled edges; flaechen: {'n': (shader, uv)} for single sides"""
        fl = flaechen or {}; f = fase
        def seite(k, a, b_, c, d):
            s, u = fl.get(k, (sh, uv)); 
            if s: self.quad(s, a, b_, c, d, u, gr=gr)
        X0, Y0, Z0, X1, Y1, Z1 = x0 + f, y0 + f, z0 + f, x1 - f, y1 - f, z1 - f
        seite('s', (X0, y0, Z0), (X1, y0, Z0), (X1, y0, Z1), (X0, y0, Z1)); seite('n', (X1, y1, Z0), (X0, y1, Z0), (X0, y1, Z1), (X1, y1, Z1))
        seite('w', (x0, Y1, Z0), (x0, Y0, Z0), (x0, Y0, Z1), (x0, Y1, Z1)); seite('e', (x1, Y0, Z0), (x1, Y1, Z0), (x1, Y1, Z1), (x1, Y0, Z1))
        seite('o', (X0, Y0, z1), (X1, Y0, z1), (X1, Y1, z1), (X0, Y1, z1)); seite('u', (X0, Y1, z0), (X1, Y1, z0), (X1, Y0, z0), (X0, Y0, z0))
        if f:
            e = [((x0, Y0), (X0, y0)), ((X1, y0), (x1, Y0)), ((x1, Y1), (X1, y1)), ((X0, y1), (x0, Y1))]
            for p, q in e: self.quad(sh, (*p, Z0), (*q, Z0), (*q, Z1), (*p, Z1), gr=gr)
            for z, zz, up in ((Z1, z1, 1), (Z0, z0, 0)):
                r = [((X0, y0), (X1, y0), (X1, Y0), (X0, Y0)), ((x1, Y0), (x1, Y1), (X1, Y1), (X1, Y0)), ((X1, y1), (X0, y1), (X0, Y1), (X1, Y1)), ((x0, Y1), (x0, Y0), (X0, Y0), (X0, Y1))]
                for a, b_, c, d in r:
                    q = ((*a, z), (*b_, z), (*c, zz), (*d, zz)); self.quad(sh, *(q if up else (q[1], q[0], q[3], q[2])), gr=gr)
                for (a, b_), c in zip(e, ((X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1))):
                    q = ((*a, z), (*b_, z), (*c, zz)); q = q if up else (q[1], q[0], q[2]); self.tri(sh, q, ((0, 0), (.05, 0), (.05, .05)))

    def rohr(self, sh, pfad, r, seg=10, gr=(64, 64), kappen=False, fein=96):
        """tube along points, bends are rounded by the points themselves"""
        P_ = [np.asarray(p, float) for p in pfad]; n = len(P_); ringe = []; up = np.array([0, 0, 1.0]); L = 0
        for i in range(n):
            t = norm((P_[min(i + 1, n - 1)] - P_[max(i - 1, 0)])); 
            if i == 0: s = np.cross(t, up); s = np.array([1.0, 0, 0]) if np.linalg.norm(s) < .05 else norm(s)
            s = norm(s - t * np.dot(s, t)); q = np.cross(s, t); R = r[i] if hasattr(r, '__len__') else r
            if i: L += np.linalg.norm(P_[i] - P_[i - 1])
            ringe.append([(P_[i] + (s * math.cos(a) + q * math.sin(a)) * R, s * math.cos(a) + q * math.sin(a), L) for a in np.arange(seg + 1) * 2 * math.pi / seg])
        um = 2 * math.pi * (max(r) if hasattr(r, '__len__') else r) / gr[1]
        for A, B in zip(ringe, ringe[1:]):
            for i in range(seg):
                a, b_, c, d = A[i], A[i + 1], B[i + 1], B[i]; v0, v1 = i / seg * um, (i + 1) / seg * um; u0, u1 = a[2] / gr[0], d[2] / gr[0]
                self.tri(sh, (a[0], c[0], b_[0]), ((u0, v0), (u1, v1), (u0, v1)), (a[1], c[1], b_[1]), fein); self.tri(sh, (a[0], d[0], c[0]), ((u0, v0), (u1, v0), (u1, v1)), (a[1], d[1], c[1]), fein)
        if kappen:
            for R, z in ((ringe[0], 0), (ringe[-1], 1)):
                m = sum(x[0] for x in R[:-1]) / seg
                for i in range(seg): q = (m, R[i][0], R[i + 1][0]); self.tri(sh, q if z == 0 else (q[0], q[2], q[1]), ((.5, .5), (.2, .2), (.8, .2)))

    def dreh(self, sh, profil, seg=20, gr=(64, 64), glatt=True, w0=0, w1=360, um=None):
        """turned body round z: profile [(r, z)] from bottom to top, outside right"""
        n = len(profil); L = [0]
        for a, b_ in zip(profil, profil[1:]): L.append(L[-1] + math.hypot(b_[0] - a[0], b_[1] - a[1]))
        rm = max(p[0] for p in profil); um = um or max(1, round(2 * math.pi * rm / gr[0]))
        for i in range(n - 1):
            (r0, z0), (r1, z1) = profil[i], profil[i + 1]; d = math.hypot(r1 - r0, z1 - z0)
            if d < 1e-6: continue
            nr, nz = (z1 - z0) / d, -(r1 - r0) / d
            for k in range(seg):
                a, b_ = (math.radians(w0 + (w1 - w0) * (k + e) / seg) for e in (0, 1)); ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b_), math.sin(b_)
                q = ((r0 * ca, r0 * sa, z0), (r0 * cb, r0 * sb, z0), (r1 * cb, r1 * sb, z1), (r1 * ca, r1 * sa, z1)); N = ((nr * ca, nr * sa, nz), (nr * cb, nr * sb, nz))
                if not glatt: m = (a + b_) / 2; N = ((nr * math.cos(m), nr * math.sin(m), nz),) * 2
                u0, u1, v0, v1 = k / seg * um, (k + 1) / seg * um, -L[i] / gr[1], -L[i + 1] / gr[1]
                if r0 > 1e-6: self.tri(sh, (q[0], q[1], q[2]), ((u0, v0), (u1, v0), (u1, v1)), (N[0], N[1], N[1]), 200)
                if r1 > 1e-6: self.tri(sh, (q[0], q[2], q[3]), ((u0, v0), (u1, v1), (u0, v1)), (N[0], N[1], N[0]), 200)

    def seil(self, sh, a, b_, durchhang, r=1.6, n=10, seg=6):
        a, b_ = np.asarray(a, float), np.asarray(b_, float)
        self.rohr(sh, [a + (b_ - a) * t - np.array([0, 0, durchhang * 4 * t * (1 - t)]) for t in np.linspace(0, 1, n)], r, seg, (16, 16))

    # -- writing --------------------------------------------------------
    def schreiben(self, base, name, weltkeys, innen=(0, 0, 0)):
        # innen: a point inside the map; the models get it as origin, otherwise q3map2 reports a leak
        mp = f'{base}/models/map_objects/ow_13/{name}'; os.makedirs(mp, exist_ok=True); os.makedirs(f'{base}/maps', exist_ok=True)
        for g, T in self.mesh.items():
            ziel = g.split('@')  # "name@targetname": belongs to the brush entity with this targetname
            T.sort(key=lambda t: t[0]); f = open(f'{mp}/{ziel[0]}.obj', 'w'); f.write(f'mtllib {ziel[0]}.mtl\no {ziel[0]}\n'); i = 1; last = None; sh = sorted({t[0] for t in T})
            open(f'{mp}/{ziel[0]}.mtl', 'w').write(''.join(f'newmtl {P}{s}\nmap_Kd {P}{s}.tga\n' for s in sh))
            for s, p, n, uv in T:
                if s != last: f.write(f'usemtl {P}{s}\n'); last = s
                f.write(''.join('v %.3f %.3f %.3f\n' % dreh_y(x - np.asarray(innen, float)) for x in p) + ''.join('vt %.5f %.5f\n' % (x[0], 1 - x[1]) for x in uv) + ''.join('vn %.4f %.4f %.4f\n' % dreh_y(x) for x in n) + 'f %d/%d/%d %d/%d/%d %d/%d/%d\n' % (i, i, i, i + 1, i + 1, i + 1, i + 2, i + 2, i + 2)); i += 3
            k = {'classname': 'misc_model', 'origin': '%g %g %g' % tuple(innen), 'model': f'models/map_objects/ow_13/{name}/{ziel[0]}.obj'}
            if len(ziel) > 1: k['target'] = ziel[1]
            self.ents.append((k, []))
        with open(f'{base}/maps/{name}.map', 'w') as f:
            def e(k, br): f.write('{\n' + ''.join(f'"{a}" "{v}"\n' for a, v in k.items()) + ('\n'.join(br) + '\n' if br else '') + '}\n')
            e({'classname': 'worldspawn', 'mapversion': 220, **weltkeys}, self.welt)
            for k, br in self.ents: e(k, br)
        return {g: len(t) for g, t in self.mesh.items()}, len(self.welt), len(self.ents)
