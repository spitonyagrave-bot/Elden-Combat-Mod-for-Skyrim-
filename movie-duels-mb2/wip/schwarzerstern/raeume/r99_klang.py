# sounds and effects: only sounds and effects of the game itself
def ton(p, noise, r=None, **k):
    if r: k['radius'] = r
    b.punkt('target_speaker', p, noise=noise, spawnflags=1, **k)
def fx(p, name, delay=400, rnd=300, winkel=(-90, 0, 0), **k): b.punkt('fx_runner', p, fxFile=name, delay=delay, random=rnd, angles='%g %g %g' % winkel, **k)
AMB = [('r01', (-660, -2624, 180), 'sound/movers/doors/forcefield_lp.wav'), ('r01', (-230, -2624, 90), 'sound/ambience/artus/artus_interior.wav'), ('r01', (520, -2620, 270), 'sound/ambience/prototype/busyroom.wav'),
       ('r02', (0, -1835, 90), 'sound/movers/doors/forcefield_lp.wav'), ('r03', (0, -1300, 100), 'sound/ambience/doom/doom_interior.wav'), ('r04', (-480, -1410, 100), 'sound/ambience/prototype/busyroom.wav'),
       ('r05', (410, -1344, 100), 'sound/ambience/kejim/kejim_hub.wav'), ('r06', (0, 0, 640), 'sound/ambience/doomgiver/doom_powercore.wav'), ('r06', (0, 850, 100), 'sound/ambience/doom/doom_interior.wav'), ('r06', (0, 0, -440), 'sound/movers/doors/forcefield_lp.wav'), ('r06', (0, -500, -760), 'sound/ambience/artus/artus_interior.wav'),
       ('r07', (1280, 0, 100), 'sound/ambience/kejim/kejim_hub.wav'), ('r07', (1280, 220, 80), 'sound/ambience/prototype/busyroom.wav'), ('r08', (1884, 0, 80), 'sound/ambience/artus/artus_interior.wav'), ('r09', (-1280, 100, 100), 'sound/ambience/kejim/kejim_hub.wav'), ('r10', (-1850, 0, 100), 'sound/ambience/doom/doom_interior.wav'),
       ('r11', (0, 1400, -740), 'sound/ambience/doom/doom_interior.wav'), ('r11', (0, 2400, -500), 'sound/ambience/doomgiver/doom_powercore.wav'), ('r13', (0, -1190, -760), 'sound/movers/doors/forcefield_lp.wav'), ('r12', (660, -1950, 30), 'sound/ambience/artus/artus_interior.wav')]
for r, p, n in AMB:
    if r in da: ton(p, n)
if 'r01' in da: fx((250, -2500, 400), 'env/mini_gasjet.efx', 6000, 5000, (90, 0, 0)); fx((-150, -2560, 34), 'env/mini_gasjet.efx', 4000, 3000, (90, 0, 0))
if 'r07' in da: fx((1180, -150, 180), 'env/mini_gasjet.efx', 5000, 4000, (90, 0, 0))
if 'r06' in da: fx((300, 300, -826), 'env/mini_gasjet.efx', 5000, 5000, (-90, 0, 0)); fx((-420, -260, -826), 'env/mini_gasjet.efx', 7000, 5000, (-90, 0, 0))
