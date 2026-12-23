# waypoints for the guards, from walk.txt (made by the tool "walk", see cl_shots.cpp): the walkable floor in steps of 24
WEG = {}; SCHRITT = 24
if not NUR and os.path.exists(f'{HIER}/walk.txt'):
    for l in open(f'{HIER}/walk.txt'):
        x, y, z = map(int, l.split())
        if min(abs(z - h) for h in (-320 + 40, 320 + 40, 640 + 40)) < 60: continue   # upper rings: nobody walks there
        WEG[(math.floor(x / SCHRITT), math.floor(y / SCHRITT), round(z / 100))] = (x, y, z)
    frei = {k: 0 for k in WEG}   # clearance: how many cells to the next wall or edge
    for n in range(1, 4):
        for k in WEG:
            if frei[k] == n - 1 and all(frei.get((k[0] + i, k[1] + j, k[2] + h), -1) >= n - 1 or any((k[0] + i, k[1] + j, k[2] + g) in WEG and frei[(k[0] + i, k[1] + j, k[2] + g)] >= n - 1 for g in (-1, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) for h in (0,)): frei[k] = n
    # doors: a point on both sides, never inside (the game only recognises a door between two points that stand free)
    TUER = [(0, -2036, 28, 'y'), (0, -1628, 28, 'y'), (0, -988, 28, 'y'), (-148, -1392, 28, 'x'), (148, -1232, 28, 'x'), (968, 0, 28, 'x'), (-968, 0, 28, 'x'), (1584, 0, 28, 'x'), (-1584, 0, 28, 'x'), (0, -988, -804, 'y'), (0, 1734, -804, 'y')]
    PKT = [(x + (d if a == 'x' else 0), y + (d if a == 'y' else 0), z) for x, y, z, a in TUER for d in (-52, 52)] + [(0, 1000, -804)]
    PKT[8] = (60, -1232, 28)   # further from the arch rib: the game drops a point that has no room around it
    def sicht(p, q):   # a straight walk over known floor
        n = int(math.dist(p[:2], q[:2]) / 12) + 1
        for i in range(n + 1):
            x, y, z = (p[a] + (q[a] - p[a]) * i / n for a in range(3))
            if not any((math.floor(x / SCHRITT + dx), math.floor(y / SCHRITT + dy), round(z / 100) + g) in WEG for g in (0, -1, 1) for dx in (-.4, .4) for dy in (-.4, .4)): return False
        return True
    for rand, ab in ((3, 175), (2, 160), (1, 135)):   # none right at a wall: the game finds them too narrow and they stay alone
        for k in sorted((k for k in WEG if frei[k] == rand), key=lambda k: (k[2], k[1] // 6, k[0])):
            p = WEG[k]
            if all(math.dist(p, q) > ab for q in PKT) or (rand and all(math.dist(p, q) > 260 or not sicht(p, q) for q in PKT)): PKT.append(p)
    # check: is it one net, the way the game connects it (4 nearest that are in sight)?
    nb = {i: set() for i in range(len(PKT))}; eigen = {i: [] for i in nb}   # eigen: the links a point names itself (target .. target4), the game makes no links on its own
    for i in range(0, 22, 2): nb[i].add(i + 1); nb[i + 1].add(i); eigen[i].append(i + 1)   # through the door
    for i, p in enumerate(PKT):
        for j in sorted((j for j, q in enumerate(PKT) if j != i and math.dist(p, q) < 500 and abs(p[2] - q[2]) < 60 and sicht(p, q)), key=lambda j: math.dist(p, PKT[j]))[:4]:
            if j not in nb[i] and len(eigen[i]) < 4: nb[i].add(j); nb[j].add(i); eigen[i].append(j)
    rest, teile = set(nb), []
    while rest:
        s = [rest.pop()]; t = list(s)
        while s:
            for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.append(j)
        teile.append(len(t))
        if len(t) < 20: print('  small net', [PKT[i] for i in t][:4])
        if len(t) > 20:
            for i in t: b.punkt('waypoint', (PKT[i][0], PKT[i][1], PKT[i][2] + 1), spawnflags=1, targetname=f'w{i}', **{('target', 'target2', 'target3', 'target4')[n]: f'w{j}' for n, j in enumerate(eigen[i])}) # 1 = SOLID_OK: also inside a closed door, else the game throws the point away
    print('waypoints', len(PKT), 'nets', sorted(teile, reverse=True)[:8], 'lonely', [PKT[i] for i in nb if not nb[i]][:6])
    # combat points: along walls, pillars and crates, where a soldier has something beside him. Without them the troopers only stand and shoot
    netz = set(); rest = set(nb)
    while rest:
        s = [rest.pop()]; t = list(s)
        while s:
            for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.append(j)
        if len(t) > 20: netz |= set(t)
    KP = []; tuer = PKT[:23]
    for k in sorted((k for k in WEG if frei[k] == 1), key=lambda k: (k[2], (k[0] * 7 + k[1] * 13) % 17, k)):
        p = WEG[k]
        if all(math.dist(p, q) > 330 for q in KP) and all(math.dist(p, q) > 130 for q in tuer) and any(math.dist(p, PKT[i]) < 220 and sicht(p, PKT[i]) for i in netz): KP.append(p)
    for p in KP:   # each is linked to three waypoints by name: the links the game makes by itself left some of them alone
        w = sorted((i for i in netz if math.dist(p, PKT[i]) < 260 and sicht(p, PKT[i])), key=lambda i: math.dist(p, PKT[i]))[:3]
        b.punkt('point_combat', (p[0], p[1], p[2] + 2), spawnflags=4, **{t: f'w{i}' for t, i in zip(('target', 'target2', 'target3'), w)})
    print('combat points', len(KP))
