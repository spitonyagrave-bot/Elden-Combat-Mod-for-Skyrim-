# Projekt Schwarzer Stern: texture kit. Every texture is drawn as a height field plus paint, then lit once (edges,
# wear, dirt, light from above), so all of them look like one family. No foreign pictures are used.
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom

SS = 2  # drawn at double size


def noise(h, w, cell, seed, octaves=4, sx=1.0, sy=1.0):
    """tileable value noise, 0..1"""
    r = np.random.RandomState(seed)
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        gh = max(1, int(round(h / (cell * sy) * 2 ** o)))
        gw = max(1, int(round(w / (cell * sx) * 2 ** o)))
        if gh > h or gw > w:
            break
        g = r.rand(gh, gw).astype(np.float32)
        yy = np.arange(h, dtype=np.float32) * gh / h
        xx = np.arange(w, dtype=np.float32) * gw / w
        y0, x0 = yy.astype(int), xx.astype(int)
        fy, fx = yy - y0, xx - x0
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        y1, x1 = (y0 + 1) % gh, (x0 + 1) % gw
        a = g[y0][:, x0] * (1 - fx) + g[y0][:, x1] * fx
        b = g[y1][:, x0] * (1 - fx) + g[y1][:, x1] * fx
        out += amp * (a * (1 - fy)[:, None] + b * fy[:, None])
        tot += amp
        amp *= 0.55
    return out / tot


class Tex:
    def __init__(self, w, h, base=(120, 122, 126), seed=1):
        self.w, self.h, self.seed = w, h, seed
        W, H = w * SS, h * SS
        self.H = np.zeros((H, W), np.float32)      # height in pixels of the final picture
        self.C = np.empty((H, W, 3), np.float32)
        self.C[:] = base
        self.G = np.zeros((H, W, 3), np.float32)   # light it gives
        self.R = np.full((H, W), 0.25, np.float32)  # how much it mirrors
        self.P = np.zeros((H, W), np.float32)       # 1 = painted (wears off at edges), 0 = bare

    # -- masks ---------------------------------------------------------
    def mask(self, fn, blur=0.0):
        im = Image.new('L', (self.w * SS, self.h * SS), 0)
        d = ImageDraw.Draw(im)
        fn(d)
        m = np.asarray(im, np.float32) / 255
        return gaussian_filter(m, blur * SS, mode='wrap') if blur else m

    def poly(self, pts, blur=0.0):
        return self.mask(lambda d: d.polygon([(x * SS, y * SS) for x, y in pts], fill=255), blur)

    def rect(self, x0, y0, x1, y1, cut=0, blur=0.0):
        """rectangle, cut = 45 degree corners (number or 4 numbers lo ro ru lu)"""
        c = [cut] * 4 if np.isscalar(cut) else cut
        p = [(x0 + c[0], y0), (x1 - c[1], y0), (x1, y0 + c[1]), (x1, y1 - c[2]), (x1 - c[2], y1), (x0 + c[3], y1), (x0, y1 - c[3]), (x0, y0 + c[0])]
        return self.poly(p, blur)

    def circ(self, x, y, r, blur=0.0):
        return self.mask(lambda d: d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=255), blur)

    # -- building ------------------------------------------------------
    def raise_(self, m, dh, bevel=2.0):
        if bevel:
            m = gaussian_filter(m, bevel * SS * 0.5, mode='wrap')
        self.H += m * dh
        return self

    def paint(self, m, col, a=1.0, refl=None, painted=None):
        k = (m * a)[..., None]
        self.C = self.C * (1 - k) + np.array(col, np.float32) * k
        if refl is not None:
            self.R = self.R * (1 - m) + refl * m
        if painted is not None:
            self.P = self.P * (1 - m) + painted * m
        return self

    def glow(self, m, col, halo=0.0, face=(250, 250, 250)):
        c = np.array(col, np.float32)
        self.G = np.maximum(self.G, m[..., None] * c)
        self.paint(m, face)
        if halo:
            self.G = np.maximum(self.G, gaussian_filter(m, halo * SS, mode='wrap')[..., None] * c * 0.55)
        return self

    def panel(self, x0, y0, x1, y1, dh=3, cut=0, gap=2.5, col=None, bevel=2.0, refl=None):
        m = self.rect(x0 + gap, y0 + gap, x1 - gap, y1 - gap, cut)
        self.raise_(m, dh, bevel)
        r = np.random.RandomState(int(x0 * 7 + y0 * 13 + self.seed) & 0xffff)
        self.C *= (1 + (m * (r.rand() - 0.5) * 0.10))[..., None]
        if col is not None:
            self.paint(m, col, 1, refl, 1)
        return m

    def groove(self, pts, w=2, dh=-3):
        m = self.mask(lambda d: d.line([(x * SS, y * SS) for x, y in pts], fill=255, width=int(w * SS), joint='curve'))
        self.raise_(m, dh, 1.0)
        self.paint(m, (18, 18, 20), 0.75, 0.05, 0)
        return m

    def bolts(self, pts, r=3, dh=2.0):
        def f(d):
            for x, y in pts:
                d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=255)
        ring = self.mask(lambda d: [d.ellipse([(x - r - 1.5) * SS, (y - r - 1.5) * SS, (x + r + 1.5) * SS, (y + r + 1.5) * SS], fill=255) for x, y in pts])
        self.raise_(ring, -1.5, 1).raise_(self.mask(f), dh + 1.5, 1.2)
        return self

    def vent(self, x0, y0, x1, y1, n, horiz=True, depth=-7, col=(20, 21, 24)):
        m = self.rect(x0, y0, x1, y1, 3)
        self.raise_(m, depth, 1.5)
        self.paint(m, col, 0.9, 0.02, 0)
        for i in range(n):
            if horiz:
                a = y0 + (i + 0.25) * (y1 - y0) / n
                s = self.rect(x0 + 3, a, x1 - 3, a + (y1 - y0) / n * 0.45)
            else:
                a = x0 + (i + 0.25) * (x1 - x0) / n
                s = self.rect(a, y0 + 3, a + (x1 - x0) / n * 0.45, y1 - 3)
            self.raise_(s, -depth * 0.75, 1.6)
            self.paint(s, (92, 95, 100), 0.85, 0.2)
        return self

    def strip(self, x0, y0, x1, y1, col, halo=5, face=(255, 255, 255), frame=4):
        m = self.rect(x0 - frame, y0 - frame, x1 + frame, y1 + frame, 3)
        self.raise_(m, -4, 1.5).paint(m, (16, 17, 20), 0.95, 0.05, 0)
        self.glow(self.rect(x0, y0, x1, y1, min(x1 - x0, y1 - y0) * 0.3), col, halo, face)
        return self

    def hazard(self, m, step=32, a=(214, 160, 24), b=(26, 26, 28), alpha=0.95):
        yy, xx = np.mgrid[0:self.h * SS, 0:self.w * SS]
        s = ((xx + yy) // (step * SS)) % 2
        self.paint(m * (s == 0), a, alpha, 0.1, 1).paint(m * (s == 1), b, alpha, 0.1, 1)
        return self

    # invented signs (blocky strokes, reads as writing without being readable)
    def writing(self, x, y, n, size, col, seed=0, alpha=0.9, glow=False):
        r = np.random.RandomState(seed + 91)
        S = size

        def f(d):
            cx = x
            for i in range(n):
                k = r.randint(0, 9)
                w = max(1, int(S * 0.16 * SS))
                P = lambda pts: d.line([((cx + a * S * 0.62) * SS, (y + b * S) * SS) for a, b in pts], fill=255, width=w)
                if k == 0: P([(0, 0), (1, 0), (1, 1)]); P([(0, .5), (.6, .5)])
                if k == 1: P([(0, 0), (0, 1), (1, 1)]); P([(1, 0), (1, .55)])
                if k == 2: P([(0, 1), (0.5, 0), (1, 1)]); P([(.5, .5), (.5, 1)])
                if k == 3: P([(0, 0), (1, 0)]); P([(0, .5), (1, .5)]); P([(0, 1), (1, 1)])
                if k == 4: P([(1, 0), (0, 0), (0, 1), (1, 1), (1, .5)])
                if k == 5: P([(0, 0), (1, 1)]); P([(1, 0), (.5, .5)])
                if k == 6: P([(0, 0), (0, 1)]); P([(0, .5), (1, 0)]); P([(1, .5), (1, 1)])
                if k == 7: P([(0, 1), (0, 0), (1, 0), (1, .5), (0, .5)])
                if k == 8: P([(0.5, 0), (0.5, 1)]); P([(0, .3), (1, .3)])
                cx += S * (0.95 if r.rand() > 0.16 else 1.6)
        m = self.mask(f)
        if glow:
            self.glow(m, col, 1.5, col)
        else:
            self.paint(m, col, alpha, None, 1)
        return self

    # -- finishing -----------------------------------------------------
    def finish(self, wear=0.55, dirt=0.5, drips=0.35, grain=0.05, light=0.9, scratch=0.25, tint=(1, 1, 1), brushed=0.0, rust=0.0, bare=(150, 152, 156)):
        H, W = self.H.shape
        s = self.seed * 17
        n1 = noise(H, W, 220, s + 1, 5)
        n2 = noise(H, W, 40, s + 2, 4)
        n3 = noise(H, W, 5, s + 3, 2)
        hf = self.H * SS + (n3 - 0.5) * 0.9 * SS * grain * 10
        gx = (np.roll(hf, -1, 1) - np.roll(hf, 1, 1)) * 0.5
        gy = (np.roll(hf, -1, 0) - np.roll(hf, 1, 0)) * 0.5
        inv = 1 / np.sqrt(gx * gx + gy * gy + 1)
        # light from above, slightly left
        L = np.array([-0.30, -0.62, 0.72]); L /= np.linalg.norm(L)
        nl = (-gx * inv) * L[0] + (-gy * inv) * L[1] + inv * L[2]
        shade = 1 + (nl / L[2] - 1) * light * 0.62
        bl = gaussian_filter(self.H, 7 * SS, mode='wrap')
        bs = gaussian_filter(self.H, 1.6 * SS, mode='wrap')
        ao = np.clip(1 - np.clip(bl - self.H, 0, 12) * 0.055, 0.35, 1)
        convex = np.clip((self.H - bs) * 0.9, 0, 1)
        C = self.C * (0.76 + 0.34 * n1 + 0.16 * n2)[..., None]
        C *= 1 + (n1[..., None] - 0.5) * np.array((0.10, 0.0, -0.12), np.float32)  # old paint is not one colour
        if brushed:
            C *= (1 + (noise(H, W, 6, s + 9, 2, 30, 0.5) - 0.5) * brushed)[..., None]
        # paint is gone on the edges
        w = np.clip(convex * (0.35 + 1.5 * n2) * wear * 1.8, 0, 1)
        chips = np.clip((n2 * 0.65 + noise(H, W, 11, s + 4, 3) * 0.5 + convex * 0.35 - 0.80) * 9, 0, 1) * self.P * wear
        w = np.maximum(w, chips * 0.8)[..., None]
        C = C * (1 - w) + np.array(bare, np.float32) * w
        # dirt sits in the corners and runs down
        cav = np.clip((bl - self.H) * 0.13, 0, 1)
        d = np.clip(cav * (0.5 + n2) + np.clip(n1 - 0.55, 0, 1) * 0.9, 0, 1) * dirt
        if drips:
            col = noise(H, W, 9, s + 5, 3, 1, 60)
            d = np.clip(d + np.clip(col - 0.62, 0, 1) * 2.2 * n1 * drips, 0, 1)
        dc = np.array((26, 23, 20), np.float32)
        C = C * (1 - d[..., None] * 0.75) + dc * d[..., None] * 0.75
        if rust:
            rr = np.clip((noise(H, W, 90, s + 6, 5) - 0.56) * 6, 0, 1) * (0.5 + n2) * rust
            C = C * (1 - rr[..., None]) + np.array((96, 52, 26), np.float32) * rr[..., None]
        if scratch:
            r = np.random.RandomState(s + 7)
            im = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(im)
            for _ in range(int(W * H / 26000)):
                x, y = r.rand() * W, r.rand() * H
                a = r.normal(0, 0.5) + (np.pi / 2 if r.rand() < .3 else 0)
                l = r.exponential(26) * SS
                dr.line([(x, y), (x + np.cos(a) * l, y + np.sin(a) * l)], fill=int(60 + 120 * r.rand()), width=1)
            sc = np.asarray(im, np.float32)[..., None] / 255 * scratch
            C = C * (1 - sc) + np.array(bare, np.float32) * 1.1 * sc
        C = C * (shade * ao)[..., None] * (1 + (n3 - 0.5) * grain * 2)[..., None] * np.array(tint, np.float32)
        lit = np.clip(self.G.max(2) / 255, 0, 1)[..., None]
        C = C * (1 - lit * 0.6) + self.G * lit * 0.6
        R = np.clip(self.R * (1 - d * 0.8) * (0.75 + 0.5 * n2) + w[..., 0] * 0.15, 0, 1)
        self.out = self._down(np.clip(C, 0, 255))
        self.refl = self._down((np.clip(R, 0, 1) * 255)[..., None])[..., 0]
        self.gl = self._down(np.clip(self.G, 0, 255))
        return self

    def _down(self, a):
        h, w = self.h, self.w
        return a.reshape(h, SS, w, SS, -1).mean((1, 3)).round().astype(np.uint8)
