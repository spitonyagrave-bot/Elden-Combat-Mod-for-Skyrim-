# sounds: own music (klang/musik.py) and sounds of the game itself. A loop is heard about 1600 units far, so the street hears the cantina through the wall
def ton(p, noise, **k): b.punkt('target_speaker', p, noise=noise, spawnflags=1, **k)
WIND = 'sound/ambience/outdoor/windy1_lp.wav'; TIEF = 'sound/ambience/doom/doom_interior.wav'; KRAFT = 'sound/movers/doors/forcefield_lp.wav'
ton((-420, -1790, 90), 'sound/ow_ns/cantina.wav'); ton((0, 140, 230), 'sound/ow_ns/casino.wav', targetname='ns_musik')
for p in ((0, -3500, 160), (0, -900, 120), (-560, 1290, 330), (-600, 2100, 800), (0, 2900, 1420)): ton(p, WIND)
ton((0, -1500, -150), TIEF); ton((0, 2900, 1240), KRAFT)
