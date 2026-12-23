# sounds: only sounds of the game itself (all of them are in use on maps of the game or in its code)
def ton(p, noise, r=None, **k):
    if r: k['radius'] = r
    b.punkt('target_speaker', p, noise=noise, spawnflags=1, **k)
WIND = 'sound/ambience/outdoor/windy1_lp.wav'; TIEF = 'sound/ambience/doom/doom_interior.wav'; HALL = 'sound/ambience/artus/artus_interior.wav'; KRAFT = 'sound/movers/doors/forcefield_lp.wav'
AMB = [('r01', (-500, -2100, 200), WIND), ('r01', (500, -2100, 200), WIND), ('r01', (0, -1600, 260), WIND), ('r03', (0, 0, 460), WIND), ('r03', (0, 0, -120), TIEF), ('r04', (-1200, 0, 120), HALL),
       ('r05', (1130, 0, 90), KRAFT), ('r05', (1130, 0, 140), HALL), ('r06', (0, 1100, -200), TIEF), ('r07', (1084, 1180, -820), HALL), ('r07', (1084, 420, -820), HALL),
       ('r08', (0, 420, -700), HALL), ('r08', (0, -420, -700), TIEF), ('r08', (0, 0, -300), WIND), ('r09', (-1000, 0, -880), TIEF), ('r10', (-1132, -1300, 90), WIND)]
for r, p, n in AMB:
    if r in da: ton(p, n)
