# 07b the relics of the shrine: all of them round the altar, no two alike, everything solid. The aisles to the four niches stay free (0, 45, 135, 180), so do the stairs and the north.
b.gruppe = 'relikte1'; b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = (0, MY, U2)
def ort(w, r, f, dreh=0, *a, **k):
    """thing at angle w, distance r, looking at the altar"""
    x, y, _ = drall(w, r)
    with b.an(x, y, 0, w - 90 + 180 - 180 + dreh): f(b, 0, 0, 0, *a, **k)
def auf(w, r, f, h=40, pw=17, rund=False, dreh=0, wach=True, **k):
    x, y, _ = drall(w, r)
    with b.an(x, y, 0, w - 90): rl.podest(b, 0, 0, 0, 0, pw, h, wach, rund); b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((0, 0, h)); f(); b.M.pop()
E_ = [  # inner ring: small and strange, on plinths
    (14, 380, lambda: rl.maske(b, 0, 0, 0, 0, 0, 1.1)), (31, 372, lambda: rl.phiolen(b, 0, 0, 0, 0, 4)), (59, 380, lambda: rl.holocron_sith(b, 0, 0, 0, 11, 45)), (76, 372, lambda: rl.amulett(b, 0, 0, 0, 0, 0)),
    (104, 372, lambda: rl.handschuh(b, 0, 0, 0)), (121, 380, lambda: rl.griffe(b, 0, 0, 0, 0, 3, 1)), (149, 372, lambda: rl.sanduhr(b, 0, 0, 0)), (166, 380, lambda: rl.helm(b, 0, 0, 0, 0, 0)),
    (194, 380, lambda: rl.buch(b, 0, 0, 0, 0, True)), (211, 372, lambda: rl.kelch(b, 0, 0, 0, 1.3)), (228, 380, lambda: rl.maske(b, 0, 0, 0, 0, 5, 1.1)), (245, 372, lambda: rl.waage(b, 0, 0, 0)),
    (295, 372, lambda: rl.holocron_sith(b, 0, 0, 0, 9, 45, False)), (312, 380, lambda: rl.maske(b, 0, 0, 0, 0, 3, 1.1)), (329, 372, lambda: rl.schriftrolle(b, 0, 0, 0)), (346, 380, lambda: rl.helm(b, 0, 0, 0, 0, 1)),
]
for k, (w, r, f) in enumerate(E_): auf(w, r, f, 38 + 6 * (k % 3), 17 if k % 2 else 16, k % 4 == 1)
b.gruppe = 'relikte2'
M9 = [  # middle ring: things as tall as a man
    (10, 560, lambda: rl.schwert(b, 0, 0, 0, 90, 0, 76)), (24, 590, lambda: rl.astrolab(b, 0, 0, 0, 1.7)), (36, 545, lambda: rl.axt(b, 0, 0, 0, 0, 0)), (56, 560, lambda: rl.kaefig(b, 0, 0, 0, 58, 16)), (68, 600, lambda: rl.panzer(b, 0, 0, 0, 0, 0)), (78, 540, lambda: rl.lanze(b, 0, 0, 0, 0, 0, 1)),
    (102, 540, lambda: rl.schwert(b, 0, 0, 0, 90, 1, 70)), (113, 600, lambda: rl.kugel_auge(b, 0, 0, 0, 30)), (125, 560, lambda: rl.totem(b, 0, 0, 0, 0, 118, 4)), (145, 560, lambda: rl.kristalle(b, 0, 0, 0, 11, 1.5, 7, 'm_blut', (120, ROT))), (156, 595, lambda: rl.spiegel(b, 0, 0, 0)), (169, 550, lambda: rl.zepter(b, 0, 0, 0)),
    (191, 560, lambda: rl.panzer(b, 0, 0, 0, 0, 1)), (203, 600, lambda: rl.rad(b, 0, 0, 0)), (216, 550, lambda: rl.schwert(b, 0, 0, 0, 90, 2, 74)), (230, 590, lambda: rl.glocke(b, 0, 0, 0)), (243, 545, lambda: rl.kaefig(b, 0, 0, 0, 58, 16, 'blau')),
    (297, 545, lambda: rl.tafel(b, 0, 0, 0, 0, 46, 74, 8)), (310, 595, lambda: rl.thron(b, 0, 0, 0)), (324, 550, lambda: rl.totem(b, 0, 0, 0, 0, 104, 3)), (337, 595, lambda: rl.sanduhr(b, 0, 0, 0, 2.2)), (350, 555, lambda: rl.lanze(b, 0, 0, 0, 0, 0, 0)),
]
for w, r, f in M9:
    x, y, _ = drall(w, r)
    with b.an(x, y, 0, w - 90): b.kasten('m_nacht', -34, -26, 0, 34, 26, 8, 3); b.box(-33, -25, 0, 33, 25, 8, 'm_nacht'); b.M.append(b.M[-1].copy()); b.M[-1][:3, 3] = b.pt((0, 0, 8)); f(); b.M.pop()
b.gruppe = 'relikte3'
for w, art, h in ((22.5, 0, 330), (67.5, 4, 330), (112.5, 1, 330), (157.5, 5, 330), (202.5, 2, 300), (337.5, 7, 300)): ort(w, 832, rl.koloss, 0, h, art) if False else None
for w, art, h in ((22.5, 0, 330), (67.5, 4, 330), (112.5, 7, 330), (157.5, 5, 330), (202.5, 2, 300), (337.5, 3, 300)):
    x, y, _ = drall(w, 800)
    with b.an(x, y, 0, w - 90): rl.koloss(b, 0, 0, 0, 0, h, art)
    b.licht((*drall(w, 640)[:2], 60), 120, ROT)
b.gruppe = 'relikte4'
for k, w in enumerate((11, 34, 57, 79, 101, 123, 146, 169, 191, 213, 327, 349)):    # along the wall: coffins, hounds, standards, urns
    x, y, _ = drall(w, 846 if k % 3 else 838)
    with b.an(x, y, 0, w - 90):
        if k % 3 == 0: rl.standarte(b, 0, 0, 0, 0, 210, k)
        elif k % 3 == 1: rl.hund(b, 0, 0, 0, 0, 1.25)
        else: rl.urne(b, -26, 0, 0, 0, k, 1.3); rl.urne(b, 26, 6, 0, 0, k + 1, 1.0); rl.kerzen(b, 0, -28, 0, 6, 12, k, 0)
for w, a in ((90 - 21, 2), (90 + 21, 5)): x, y, _ = drall(w, 700); b.an(x, y, 0, w).__enter__(); rl.sarkophag(b, 0, 0, 0, 0, a, a == 5); b.M.pop()
# hanging: cages between the ribs, cloth
b.gruppe = 'relikte5'
for k, w in enumerate((30, 75, 105, 150, 210, 330)):
    x, y, _ = drall(w, 690); z = 330 + 70 * (k % 3)
    with b.an(x, y, z, 30 * k): rl.kaefig(b, 0, 0, 0, 60, 20, 'rot' if k % 2 else 'blau'); b.rohr('m_rost', [(0, 0, 64), (0, 0, 1300 - z)], 2, 5, (16, 16))
for k in range(8): p, q = drall(45 * k + 11, 868, 420), drall(45 * k + 34, 868, 420); rl.knochenkette(b, p, q, 60, 26)
for z in (60, 200): [b.quad('x_motes', (*drall(w, 620)[:2], z), (*drall(w + 180, 620)[:2], z), (*drall(w + 180, 620)[:2], z + 420), (*drall(w, 620)[:2], z + 420), (0, 0, 5, 1.8), fein=9999) for w in (20, 110)] if z == 60 else None
b.M.pop()
