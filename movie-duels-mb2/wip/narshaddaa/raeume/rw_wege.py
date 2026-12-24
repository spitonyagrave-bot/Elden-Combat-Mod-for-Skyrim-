# waypoints for the guards, from walk.txt (made by the tool "walk", ow_twalk in the test game): the walkable floor in steps of 24
BOEDEN = [(-4000, 640, 24), (600, 1020, 200), (1020, 1262, 187), (1090, 1484, 174), (1478, 1905, 354), (1498, 1964, 380), (1958, 2345, 664), (1958, 2365, 670), (2355, 2985, 954), (2300, 3800, 1224)]
def boden(x, y, z):   # only real floor, no table tops, crates and railings; stairs stay
    if 640 < y < 770 and 220 < abs(x) < 450: return True
    if -830 < x < -480 and 2840 < y < 2960: return True
    return any(a <= y <= c and abs(z - h) < 9 for a, c, h in BOEDEN)
WEG = {}; FIT = {}; SCHRITT = 24
if not NUR and os.path.exists(f'{HIER}/walk.txt'):
    for l in open(f'{HIER}/walk.txt'):
        x, y, z, fit, bits = map(int, l.split())
        if not boden(x, y, z): continue
        k = (math.floor(x / SCHRITT), math.floor(y / SCHRITT), round(z / 100)); WEG[k] = (x, y, z)
        if fit: FIT[k] = bits   # the box of the game's navigation fits here (40 wide), and which neighbours it reaches
    frei = {k: 0 for k in WEG}   # clearance: how many cells to the next wall or edge
    for n in range(1, 4):
        for k in WEG:
            if frei[k] == n - 1 and all(frei.get((k[0] + i, k[1] + j, k[2] + h), -1) >= n - 1 or any((k[0] + i, k[1] + j, k[2] + g) in WEG and frei[(k[0] + i, k[1] + j, k[2] + g)] >= n - 1 for g in (-1, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) for h in (0,)): frei[k] = n
    # doors: a point on both sides, never inside (the game only recognises a door between two points that stand free)
    TUER = []
    PKT = [(x + (d if a == 'x' else 0), y + (d if a == 'y' else 0), z) for x, y, z, a in TUER for d in (-52, 52)]
    # nav_kaputt.txt: links the game itself refused (nav.sh asks it), by place; they are not tried again
    KAPUTT = {frozenset((tuple(map(int, l.split()[:3])), tuple(map(int, l.split()[3:])))) for l in open(f'{HIER}/nav_kaputt.txt')} if os.path.exists(f'{HIER}/nav_kaputt.txt') else set()
    def ok(p, q): return frozenset((tuple(round(a) for a in p), tuple(round(a) for a in q))) not in KAPUTT
    def sicht(p, q):   # a straight walk over known floor
        if not ok(p, q): return False
        n = int(math.dist(p[:2], q[:2]) / 12) + 1
        for i in range(n + 1):
            x, y, z = (p[a] + (q[a] - p[a]) * i / n for a in range(3))
            if not any((math.floor(x / SCHRITT + dx), math.floor(y / SCHRITT + dy), round(z / 100) + g) in WEG for g in (0, -1, 1) for dx in (-.15, .15) for dy in (-.15, .15)): return False
        return True
    for rand, ab in ((3, 175), (2, 160), (1, 135)):   # none right at a wall: the game finds them too narrow and they stay alone
        for k in sorted((k for k in WEG if frei[k] == rand and k in FIT), key=lambda k: (k[2], k[1] // 6, k[0])):
            p = WEG[k]
            if all(math.dist(p, q) > ab for q in PKT) or (rand and all(math.dist(p, q) > 260 or not sicht(p, q) for q in PKT)): PKT.append(p)
    # check: is it one net, the way the game connects it (4 nearest that are in sight)?
    nb = {i: set() for i in range(len(PKT))}; eigen = {i: [] for i in nb}   # eigen: the links a point names itself (target .. target4), the game makes no links on its own
    for i in range(0, 0, 2): nb[i].add(i + 1); nb[i + 1].add(i); eigen[i].append(i + 1)   # through the door
    for i, p in enumerate(PKT):
        for j in sorted((j for j, q in enumerate(PKT) if j != i and math.dist(p, q) < 500 and abs(p[2] - q[2]) < 200 and sicht(p, q)), key=lambda j: math.dist(p, PKT[j]))[:4]:
            if j not in nb[i] and len(eigen[i]) < 4: nb[i].add(j); nb[j].add(i); eigen[i].append(j)
    def netze():
        rest, aus = set(nb), []
        while rest:
            s = [rest.pop()]; t = set(s)
            while s:
                for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.add(j)
            aus.append(t)
        return sorted((t for t in aus if len(t) > 2), key=len, reverse=True)
    def zelle(p): return min((k for k in (FIT or WEG) if math.dist(WEG[k], p) < 60), key=lambda k: math.dist(WEG[k], p))
    runde = versuch = 0
    while len(netze()) > 1 and runde < 400:   # two nets: walk from one to the other over the floor (stairs) and leave points on the way, each in sight of the one before
        runde += 1; N = netze(); A, B = [(x, y) for i, x in enumerate(N) for y in N[i + 1:]][versuch]; ziel = {zelle(PKT[i]): i for i in B}; von = {zelle(PKT[i]): None for i in A}; start = {zelle(PKT[i]): i for i in A}; s = list(von); ende = None
        for k in s:
            if k in ziel and von[k] is not None: ende = k; break
            for b9 in (1, 3, 5, 7, 0, 2, 6, 8):
                if not FIT.get(k, 0) >> b9 & 1: continue
                for h in (0, -1, 1):
                    n = (k[0] + b9 % 3 - 1, k[1] + b9 // 3 - 1, k[2] + h)
                    if n in FIT and n not in von and abs(WEG[n][2] - WEG[k][2]) < 40: von[n] = k; s.append(n); break
        if not ende:   # not these two: the next pair
            versuch += 1
            if versuch >= len(N) * (len(N) - 1) // 2: print('  nets stay apart', [len(t) for t in N]); break
            continue
        versuch = 0
        weg = [ende]
        while von[weg[-1]] is not None: weg.append(von[weg[-1]])
        weg = weg[::-1]; letzt = start[weg[0]]; i = 0
        while i < len(weg) - 1:
            j = i + 1
            while j + 1 < len(weg) and math.dist(WEG[weg[i]], WEG[weg[j + 1]]) < 150 and sicht(WEG[weg[i]], WEG[weg[j + 1]]): j += 1
            if j == len(weg) - 1: n = ziel[ende]
            else: PKT.append(WEG[weg[j]]); n = len(PKT) - 1; nb[n] = set(); eigen[n] = []
            q, r = (n, letzt) if len(eigen[n]) < 4 else (letzt, n); eigen[q].append(r); nb[n].add(letzt); nb[letzt].add(n); letzt = n; i = j
    rest, teile = set(nb), []
    while rest:
        s = [rest.pop()]; t = list(s)
        while s:
            for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.append(j)
        teile.append(len(t))
        if len(t) < 3: print('  small net', [PKT[i] for i in t][:4])
        if len(t) > 2:
            for i in t: b.punkt('waypoint', (PKT[i][0], PKT[i][1], PKT[i][2] + 1), spawnflags=1, targetname=f'w{i}', **{('target', 'target2', 'target3', 'target4')[n]: f'w{j}' for n, j in enumerate(eigen[i])}) # 1 = SOLID_OK: also inside a closed door, else the game throws the point away
    print('waypoints', len(PKT), 'nets', sorted(teile, reverse=True)[:8], 'lonely', [PKT[i] for i in nb if not nb[i]][:6])
    # combat points: along walls, pillars and crates, where a soldier has something beside him. Without them the troopers only stand and shoot
    netz = set(); rest = set(nb)
    while rest:
        s = [rest.pop()]; t = list(s)
        while s:
            for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.append(j)
        if len(t) > 2: netz |= set(t)
    KP = []; tuer = []
    for k in sorted((k for k in WEG if frei[k] == 1), key=lambda k: (k[2], (k[0] * 7 + k[1] * 13) % 17, k)):
        p = WEG[k]
        if all(math.dist(p, q) > 330 for q in KP) and all(math.dist(p, q) > 130 for q in tuer) and any(math.dist(p, PKT[i]) < 220 and sicht(p, PKT[i]) for i in netz): KP.append(p)
    for p in KP:   # each is linked to three waypoints by name: the links the game makes by itself left some of them alone
        w = sorted((i for i in netz if math.dist(p, PKT[i]) < 260 and sicht(p, PKT[i])), key=lambda i: math.dist(p, PKT[i]))[:3]
        b.punkt('point_combat', (p[0], p[1], p[2] + 2), spawnflags=4, **{t: f'w{i}' for t, i in zip(('target', 'target2', 'target3'), w)})
    print('combat points', len(KP))
