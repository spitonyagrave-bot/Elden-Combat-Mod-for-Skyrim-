# exec aus schiffe.py: Oberflaechen aller Planeten der Sternkarte (1024x512, Rauschen auf der Kugel, ohne Naht)
from multiprocessing import Pool
def kugel(w=1024, h=512):
    a = (np.arange(w) + .5) / w * 2 * pi; e = pi / 2 - (np.arange(h) + .5) / h * pi; A, E = np.meshgrid(a, e); return np.stack((np.cos(A) * np.cos(E), np.sin(A) * np.cos(E), np.sin(E)), -1), E
def gitter(seed): return np.random.RandomState(seed).rand(32, 32, 32)
def rausch3(V, G, f):
    q = V * f + 100; i = np.floor(q).astype(int); t = q - i; t = t * t * (3 - 2 * t); i &= 31; j = (i + 1) & 31; r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + G[(j if a else i)[..., 0], (j if b else i)[..., 1], (j if c else i)[..., 2]] * (t[..., 0] if a else 1 - t[..., 0]) * (t[..., 1] if b else 1 - t[..., 1]) * (t[..., 2] if c else 1 - t[..., 2])
    return r
def fbm(V, seed, f=2.0, n=6, g=.5): G = gitter(seed); s = 0; k = 1; m = 0; 
def fbm(V, seed, f=2.0, n=7, g=.55):
    G = gitter(seed); s = 0; k = 1.0; m = 0
    for _ in range(n): s = s + rausch3(V, G, f) * k; m += k; k *= g; f *= 2.03
    return s / m
# art, colours (low, middle, high), sea level or stripes, clouds, ice caps
PL = {'coruscant': ('stadt', (.24, .20, .18), (.36, .31, .27), (.46, .42, .38), 0, .25, .1), 'byss': ('meer', (.03, .10, .12), (.10, .20, .16), (.22, .28, .22), .5, .5, 0), 'corellia': ('meer', (.05, .13, .30), (.16, .28, .12), (.40, .36, .24), .55, .45, .15),
      'garnison': ('fels', (.20, .18, .17), (.34, .31, .28), (.52, .48, .44), 0, .2, .1), 'onderon': ('meer', (.05, .16, .22), (.08, .22, .08), (.24, .30, .14), .38, .5, .05), 'jedha': ('fels', (.34, .22, .16), (.54, .38, .28), (.80, .68, .58), 0, .15, .35),
      'naboo': ('meer', (.06, .20, .34), (.16, .34, .13), (.42, .42, .24), .48, .45, .12), 'taris': ('stadt', (.22, .21, .24), (.32, .31, .33), (.40, .40, .42), .3, .3, .1), 'malachor': ('fels', (.07, .07, .09), (.17, .17, .19), (.32, .32, .34), 0, .1, 0),
      'dantooine': ('meer', (.10, .24, .34), (.40, .38, .16), (.56, .50, .28), .36, .4, .1), 'mygeeto': ('eis', (.44, .52, .64), (.66, .74, .84), (.90, .94, 1), 0, .3, .3), 'yavin': ('meer', (.05, .16, .20), (.07, .20, .07), (.20, .28, .12), .30, .45, 0), 'yavinprime': ('gas', (.60, .24, .10), (.82, .44, .18), (.95, .70, .40), 7, 0, 0),
      'korriban': ('fels', (.26, .09, .05), (.46, .19, .10), (.66, .36, .20), 0, .1, 0), 'mandalore': ('fels', (.48, .46, .40), (.68, .66, .58), (.86, .85, .80), 0, .25, .1), 'narshaddaa': ('stadt', (.13, .14, .12), (.22, .23, .18), (.30, .30, .22), 0, .25, 0),
      'geonosis': ('fels', (.40, .16, .08), (.62, .30, .16), (.78, .48, .28), 0, .1, 0), 'tatooine': ('fels', (.58, .40, .22), (.80, .62, .38), (.94, .82, .60), 0, .1, 0), 'mustafar': ('lava', (.03, .02, .02), (.10, .07, .06), (.17, .13, .12), 0, .1, 0),
      'nur': ('meer', (.03, .08, .13), (.10, .13, .15), (.18, .20, .21), .80, .5, .1), 'utapau': ('fels', (.36, .30, .20), (.56, .48, .34), (.76, .70, .56), 0, .2, .1), 'scarif': ('meer', (.05, .42, .52), (.14, .40, .22), (.76, .72, .50), .72, .3, 0),
      'kamino': ('meer', (.10, .18, .28), (.14, .22, .32), (.2, .3, .4), .99, .9, .1), 'hoth': ('eis', (.58, .66, .76), (.82, .88, .94), (.97, .98, 1), 0, .3, .5), 'bespin': ('gas', (.80, .52, .36), (.92, .70, .52), (.98, .88, .74), 5, 0, 0),
      'ilum': ('eis', (.34, .44, .60), (.62, .74, .86), (.92, .96, 1), 0, .2, .5), 'ossus': ('meer', (.12, .20, .28), (.34, .32, .20), (.54, .46, .32), .3, .3, .1), 'mond': ('fels', (.22, .22, .23), (.40, .40, .41), (.60, .60, .60), 0, 0, 0), 'todesstern': ('stern', (.30, .31, .33), (.38, .39, .41), (.46, .47, .49), 0, 0, 0)}
def planet(n9):
    art, c0, c1, c2, meer, wolke, eis = PL[n9]; s0 = sum(map(ord, n9)) * 7 % 9973; V, E = kugel(); warp = np.stack([fbm(V, s0 + 20 + i, 2.2, 4) for i in range(3)], -1) - .5
    h = fbm(V + warp * .9, s0, 1.7, 7, .55); h = (h - h.min()) / (h.max() - h.min()); fein = fbm(V, s0 + 5, 14, 4) - .5; c0, c1, c2 = map(np.array, (c0, c1, c2)); mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]; nacht = None
    if art == 'gas': u = np.sin((E * meer + warp[..., 0] * 1.4 + (fbm(V * (1, 1, 5), s0 + 3, 3, 5) - .5) * 1.6) * 2.2) * .5 + .5; a = mix(mix(c0, c1, u * 2), c2, u * 2 - 1) if False else np.where(u[..., None] < .5, mix(c0, c1, u * 2), mix(c1, c2, u * 2 - 1)); a = a * (1 + fein[..., None] * .10)
    elif art == 'stern':
        a = np.ones(V.shape) * c1; w = np.arctan2(V[..., 1], V[..., 0]); G9 = (np.floor(w * 40) * 7.1 + np.floor(E * 40) * 3.7); a = a * (1 + .10 * np.sin(G9 * 12.9)[..., None]); a[np.abs(E) < .022] *= .25; d9 = np.array((cos(.5) * cos(.5), 0, sin(.5))); d9 = d9 / np.linalg.norm(d9); q9 = np.arccos(np.clip(V @ d9, -1, 1)); a = np.where((q9 < .34)[..., None], c0 * (.55 + 1.1 * q9 / .34)[..., None], a); a[(q9 > .33) & (q9 < .35)] = c2; a[q9 < .03] = c2
        L = np.random.RandomState(4).rand(*h.shape); nacht = (L > .985)[..., None] * np.array((.9, .85, .7)) * .5
    else:
        l = np.clip((h - meer) / max(1e-3, 1 - meer), 0, 1) if meer else h; a = np.where((l < .5)[..., None], mix(c0 if not meer else c1 * .8, c1, l * 2), mix(c1, c2, l * 2 - 1)) * (1 + fein[..., None] * .55)
        if meer: a = np.where((h < meer)[..., None], c0 * (.75 + .5 * (h / meer)[..., None]), a); a = np.where((np.abs(h - meer) < .006)[..., None], a * 1.25, a)
        else:
            for i in range(70):       # craters
                rs9 = np.random.RandomState(s0 * 100 + i); d9 = rs9.randn(3); d9 /= np.linalg.norm(d9); r9 = .02 + .10 * rs9.rand() ** 3; q9 = np.arccos(np.clip(V @ d9, -1, 1)) / r9
                if art == 'fels' and i < (60 if n9 in ('mond', 'garnison', 'malachor') else 16): a = a * (1 - .28 * np.clip(1 - q9, 0, 1) ** .5 + .22 * np.exp(-((q9 - 1.05) / .10) ** 2))[..., None]
        if art == 'stadt':
            k = np.abs(fbm(V, s0 + 9, 5, 3) - .5) < .02; w = np.arctan2(V[..., 1], V[..., 0]); a[k] *= 1.3; L = np.random.RandomState(s0).rand(*h.shape); li = (L > .80) * (.35 + .65 * (h > .42)) * L ** 6 + (np.abs(np.sin(E * 26 + warp[..., 1] * 5)) < .06) * .5 * (L > .3) + (np.abs(np.sin(w * 21 + warp[..., 2] * 6)) < .05) * .5 * (L > .3); nacht = li[..., None] * np.array((1, .72, .38) if n9 != 'narshaddaa' else (.75, 1, .45)) * .8
        if art == 'lava': r9 = np.abs(fbm(V + warp * .5, s0 + 8, 3.2, 5) - .5); g9 = np.clip(1 - r9 / .028, 0, 1) ** 1.6; nacht = g9[..., None] * np.array((1, .32, .05))
        if art == 'eis': r9 = np.abs(fbm(V + warp * .6, s0 + 8, 3, 5) - .5); a = a * (1 - .30 * np.clip(1 - r9 / .02, 0, 1))[..., None]
        if eis: k = np.clip((np.abs(np.sin(E)) - (1 - eis * .30) + (h - .5) * .12) * 14, 0, 1); a = mix(a, np.array((.90, .93, .97)), k)
    if wolke: w9 = fbm(V * (1, 1, 1.6) + warp * 1.6, s0 + 33, 2.4, 6, .55); k = np.clip((w9 - (.66 - .22 * wolke)) * 5, 0, 1) * (.55 + .4 * wolke); a = mix(a, np.array((.95, .95, .97)), k); nacht = nacht * (1 - k[..., None] * .7) if nacht is not None else None
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{D}/p_{n9}.jpg', quality=90)
    if nacht is not None: Image.fromarray((np.clip(nacht, 0, 1) * 255).astype(np.uint8)).save(f'{D}/n_{n9}.jpg', quality=90)
if not os.path.exists(f'{D}/p_yavinprime.jpg') or Image.open(f'{D}/p_mond.jpg').size[0] != 1024:
    with Pool(4) as po: po.map(planet, list(PL))
for n9 in PL: ball('p_' + n9)
