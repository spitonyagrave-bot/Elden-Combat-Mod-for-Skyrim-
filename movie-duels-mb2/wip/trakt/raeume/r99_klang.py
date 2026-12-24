# sounds: only sounds of the game itself. Little of it: the quiet is the point, the choir hums
def ton(p, noise, r=None, **k):
    if r: k['radius'] = r
    b.punkt('target_speaker', p, noise=noise, spawnflags=1, **k)
WIND = 'sound/ambience/outdoor/windy1_lp.wav'; TIEF = 'sound/ambience/doom/doom_interior.wav'; HALL = 'sound/ambience/artus/artus_interior.wav'; KRAFT = 'sound/movers/doors/forcefield_lp.wav'
for r, p, n in (('r01', (0, -1400, 120), TIEF), ('r04', (330, -860, 70), KRAFT), ('r06', (0, 400, 300), KRAFT), ('r06', (0, 400, 80), TIEF), ('r06', (0, 800, 200), HALL), ('r07', (872, 0, 120), TIEF), ('r07', (872, -1000, 120), TIEF), ('r05', (-900, -330, 120), HALL)):
    if r in da: ton(p, n)
