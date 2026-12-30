# sounds: only sounds of the game itself (all of them are in use on maps of the game or in its code)
def ton(p, noise, r=None, **k):
    if r: k['radius'] = r
    b.punkt('target_speaker', p, noise=noise, spawnflags=1, **k)
WIND = 'sound/ambience/outdoor/windy1_lp.wav'; TIEF = 'sound/ambience/doom/doom_interior.wav'; HALL = 'sound/ambience/artus/artus_interior.wav'; KRAFT = 'sound/movers/doors/forcefield_lp.wav'
AMB = [('r01', (0, -950, 200), HALL), ('r01', (-376, -950, 90), KRAFT), ('r02', (0, -380, 60), WIND), ('r02', (300, 0, -600), TIEF), ('r03', (0, 570, U1 + 160), TIEF), ('r04', (-720, 330, U1 + 90), KRAFT), ('r04', (-720, 800, U1 + 90), KRAFT),
       ('r05', (860, 570, U1 + 120), HALL), ('r06', (0, 1200, U1 - 60), WIND), ('r07', (0, MY, U2 + 300), TIEF), ('r07', (600, MY, U2 + 200), HALL), ('r07', (-600, MY, U2 + 200), HALL), ('r08', (0, 4020, U2 + 160), HALL), ('r08', (0, 5300, UO + 120) if 'r08' in da else (0, 0, 0), WIND)]
for r, p, n in AMB:
    if r in da: ton(p, n)
