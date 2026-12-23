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
    PKT = [(0, -2036, 28), (0, -1628, 28), (0, -988, 28), (-124, -1390, 28), (124, -1230, 28), (968, 0, 28), (-968, 0, 28), (1584, 0, 28), (-1584, 0, 28), (0, -988, -804), (0, 1734, -804), (0, 1000, -804)]
    def sicht(p, q):   # a straight walk over known floor
        n = int(math.dist(p[:2], q[:2]) / 12) + 1
        for i in range(n + 1):
            x, y, z = (p[a] + (q[a] - p[a]) * i / n for a in range(3))
            if not any((math.floor(x / SCHRITT + dx), math.floor(y / SCHRITT + dy), round(z / 100) + g) in WEG for g in (0, -1, 1) for dx in (-.4, .4) for dy in (-.4, .4)): return False
        return True
    for rand, ab in ((3, 175), (2, 160), (1, 135), (0, 115)):
        for k in sorted((k for k in WEG if frei[k] == rand), key=lambda k: (k[2], k[1] // 6, k[0])):
            p = WEG[k]
            if all(math.dist(p, q) > ab for q in PKT) or (rand and all(math.dist(p, q) > 260 or not sicht(p, q) for q in PKT)): PKT.append(p)
    # check: is it one net, the way the game connects it (4 nearest that are in sight)?
    nb = {i: set() for i in range(len(PKT))}
    for i, p in enumerate(PKT):
        for j in sorted((j for j, q in enumerate(PKT) if j != i and math.dist(p, q) < 500 and abs(p[2] - q[2]) < 60 and sicht(p, q)), key=lambda j: math.dist(p, PKT[j]))[:4]: nb[i].add(j); nb[j].add(i)
    rest, teile = set(nb), []
    while rest:
        s = [rest.pop()]; t = list(s)
        while s:
            for j in nb[s.pop()] & rest: rest.discard(j); s.append(j); t.append(j)
        teile.append(len(t))
        if len(t) > 20:
            for i in t: b.punkt('waypoint', (PKT[i][0], PKT[i][1], PKT[i][2] + 1))
    print('waypoints', len(PKT), 'nets', sorted(teile, reverse=True)[:8], 'lonely', [PKT[i] for i in nb if not nb[i]][:6])
