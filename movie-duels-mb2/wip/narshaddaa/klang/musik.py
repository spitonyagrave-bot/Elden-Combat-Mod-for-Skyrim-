# own music for Nar Shaddaa, made from nothing but sine waves and noise. python3 musik.py ZIEL
#   sound/ow_ns/cantina.wav  the band of the "Roter Rancor"   (mono loop, comes from the stage)
#   sound/ow_ns/casino.wav   the lounge of the casino          (mono loop)
#   music/ow_ns/nacht.mp3    the city itself: rumble, traffic, a far club (stereo, no melody, all in D)
# Every loop is seamless: notes and reverb that run over the end come back at the beginning.
import numpy as np, sys, os, subprocess, wave
Z = sys.argv[1]; SR = 22050; R = np.random.default_rng(5)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def env(n, a, d, s=0.0, r=.02):
    t = np.arange(n) / SR; e = np.minimum(t / a, 1) * (s + (1 - s) * np.exp(-t / d)); k = min(n, int(r * SR)); e[-k:] *= np.linspace(1, 0, k); return e
def filt(x, lo=0, hi=1e9, k=2):   # soft band, circular
    X = np.fft.rfft(x); w = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9; return np.fft.irfft(X / np.sqrt(1 + (w / hi) ** (2 * k)) / np.sqrt(1 + (lo / w) ** (2 * k)), len(x))
class Spur:
    def __init__(s, beats, bpm): s.b = 60 / bpm; s.n = int(round(beats * s.b * SR)); s.x = np.zeros(s.n)
    def add(s, beat, y, g=1.0): i = int(beat * s.b * SR) % s.n; np.add.at(s.x, (i + np.arange(len(y))) % s.n, y * g)
    def t(s, beats): return np.arange(int(beats * s.b * SR)) / SR
def hall(x, sek=1.6, hell=3000, g=.25):   # circular reverb
    n = len(x); m = int(sek * SR); h = np.zeros(n); h[:m] = R.standard_normal(m) * np.exp(-np.arange(m) / SR * 6.9 / sek); h = filt(h, 150, hell); h /= np.sqrt((h ** 2).sum())
    return x + g * np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(h), n)
def rohrblatt(t, m, vib=5.5):  # clarinet of somewhere else: odd harmonics, a bent start
    p = 2 * np.pi * np.cumsum(f(m) * (1 - .03 * np.exp(-t / .03)) * (1 + .006 * np.sin(2 * np.pi * vib * t) * np.minimum(t / .25, 1))) / SR
    return sum(np.sin(k * p) * a for k, a in ((1, 1), (2, .08), (3, .5), (5, .28), (7, .13), (9, .06))) * env(len(t), .012, .5, .65, .03)
def bass(t, m): p = 2 * np.pi * f(m) * t; return (np.sin(p) + .5 * np.sin(2 * p) * np.exp(-t / .12) + .2 * np.sin(3 * p) * np.exp(-t / .05)) * env(len(t), .005, .35)
def glocke(t, m, i=2.2): p = 2 * np.pi * f(m) * t; return np.sin(p + i * np.exp(-t / .25) * np.sin(3.5 * p)) * env(len(t), .003, .55)
def epiano(t, m): p = 2 * np.pi * f(m) * t; return np.sin(p + .9 * np.exp(-t / .4) * np.sin(p) + .25 * np.exp(-t / .06) * np.sin(14 * p)) * (1 + .12 * np.sin(2 * np.pi * 4.8 * t)) * env(len(t), .006, 1.1, .1, .08)
def orgel(t, m): p = 2 * np.pi * f(m) * t; return (np.sin(p) + .6 * np.sin(2 * p) + .35 * np.sin(3 * p) + .2 * np.sin(6 * p)) * env(len(t), .004, .09)
def holz(m, d=.05): t = np.arange(int(.2 * SR)) / SR; return np.sin(2 * np.pi * f(m) * t) * np.exp(-t / d)
def besen(d=.05, lo=4000): n = int(.25 * SR); return filt(R.standard_normal(n), lo) * np.exp(-np.arange(n) / SR / d)
def pauke(d=.14): t = np.arange(int(.5 * SR)) / SR; return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t / .03)))) * np.exp(-t / d)
def wav(name, x, pegel=.8):
    x = np.tanh(x / np.abs(x).max() * 1.5); x = x / np.abs(x).max() * pegel; os.makedirs(os.path.dirname(name), exist_ok=True)
    with wave.open(name, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    print(name, round(len(x) / SR, 1), 's rms', round(float(np.sqrt((x ** 2).mean())), 3))

# ---------------------------------------------------------------- cantina: 16 bars, 2/4 feeling, swung, D minor with the wrong notes in the right places
S = Spur(64, 168); L = Spur(64, 168); sw = lambda b: b if b % 1 == 0 else b // 1 + .64
AK = [(38, (62, 65, 69)), (38, (62, 65, 69)), (43, (62, 67, 70)), (45, (61, 64, 67)), (38, (62, 65, 69)), (46, (62, 65, 70)), (45, (61, 64, 67)), (38, (62, 65, 69)),
      (43, (62, 67, 70)), (43, (62, 67, 70)), (38, (62, 65, 69)), (38, (62, 65, 68)), (39, (63, 67, 70)), (45, (61, 64, 67)), (38, (62, 65, 69)), (45, (61, 64, 70))]
for i, (g, ak) in enumerate(AK):
    o = i * 4
    S.add(o, bass(S.t(1.6), g), .9); S.add(o + 2, bass(S.t(1.6), g + (7 if i % 4 != 3 else -5)), .8)
    if i % 4 == 3: S.add(o + 3, bass(S.t(.9), g - 1 if i % 8 == 3 else g + 4), .7)
    for b in (1, 3):
        for m in ak: S.add(o + b, orgel(S.t(.45), m), .16)
        S.add(o + b, besen(.05), .3)
    for b in range(4): S.add(o + b + .64, besen(.02, 6000), .12)
    S.add(o, pauke(.1), .5); S.add(o + 2, pauke(.1), .35)
    for b in ((1.64, 86), (2.64, 81), (3.0, 86)) if i % 2 else ((0.64, 81),): S.add(o + b[0], holz(b[1], .03), .16)
A = [(0, 74, .5), (.5, 73, .5), (1, 74, .9), (2, 77, .5), (2.5, 76, .5), (3, 74, .5), (3.5, 69, .9), (4.5, 70, .5), (5, 69, .9), (6, 65, 1.6),
     (8, 67, .5), (8.5, 70, .5), (9, 74, .9), (10, 73, .5), (10.5, 74, .5), (11, 70, .9), (12, 69, .5), (12.5, 73, .5), (13, 76, .9), (14, 79, 1.7)]
B = [(16, 81, .5), (16.5, 80, .5), (17, 81, .9), (18, 77, .5), (18.5, 74, .5), (19, 77, .9), (20, 82, .5), (20.5, 81, .5), (21, 77, .5), (21.5, 74, .9), (22.5, 70, 1.2),
     (24, 73, .5), (24.5, 76, .5), (25, 79, .5), (25.5, 76, .5), (26, 73, .9), (27, 70, .9), (28, 69, .5), (28.5, 65, .5), (29, 62, 1.8)]
C = [(32, 79, 1.4), (33.5, 77, .5), (34, 74, .9), (35, 70, .9), (36, 74, .5), (36.5, 75, .5), (37, 74, .5), (37.5, 70, .5), (38, 67, 1.6), (40, 77, 1.4), (41.5, 76, .5), (42, 74, .9), (43, 69, .9), (44, 68, .5), (44.5, 69, .5), (45, 68, .5), (45.5, 65, .5), (46, 62, 1.6),
     (48, 75, .5), (48.5, 79, .5), (49, 82, .9), (50, 79, .5), (50.5, 75, .9), (52, 76, .5), (52.5, 73, .5), (53, 70, .9), (54, 67, .5), (54.5, 64, .9), (56, 74, .5), (56.5, 73, .5), (57, 74, .5), (57.5, 77, .5), (58, 81, 1.7), (60, 82, .5), (60.5, 81, .5), (61, 79, .5), (61.5, 76, .5), (62, 73, .9), (63, 69, .8)]
for b, m, d in A + B + C: L.add(sw(b) + R.normal(0, .012), rohrblatt(L.t(d), m), .30)
for b, m, d in B + C[18:]: L.add(sw(b) + .02, rohrblatt(L.t(d), m - (4 if m % 12 in (9, 2, 5) else 3), 4.9), .15)   # the second horn, never quite together
wav(f'{Z}/sound/ow_ns/cantina.wav', hall(S.x + filt(L.x, 180, 3600), 1.1, 2500, .22), .7)

# ---------------------------------------------------------------- casino: 16 bars, slow, expensive
S = Spur(64, 100); K = [(38, (60, 64, 65, 69)), (43, (59, 65, 69, 76)), (36, (59, 64, 67, 74)), (41, (57, 60, 64, 67)), (46, (57, 62, 65, 69)), (40, (58, 62, 67, 74)), (45, (61, 67, 70, 72)), (38, (60, 64, 65, 69))]
G = [(0, 81, 1), (1.5, 79, .5), (2, 76, 1.5), (4.5, 77, .5), (5, 76, .5), (5.5, 74, 2), (8, 76, 1), (9.5, 74, .5), (10, 71, 1.5), (12.5, 72, .5), (13, 74, .5), (13.5, 69, 2), (16, 77, 1), (17.5, 76, .5), (18, 74, .5), (18.5, 69, 1), (20, 70, .5), (20.5, 74, .5), (21, 79, 2), (24, 82, .5), (24.5, 81, .5), (25, 78, .5), (25.5, 76, .5), (26, 73, 1.5), (28, 74, 3)]
for r in range(2):
    for i, (g, ak) in enumerate(K):
        o = r * 32 + i * 4; q = K[(i + 1) % 8][0]
        for j, m in enumerate((g, g + 7, g + 12, q + (1 if q < g + 6 else -1) + (12 if q + 1 < g else 0))): S.add(o + j, bass(S.t(.95), m), .55)
        for b, d in ((0, 1.4), (1.64, 2.2)):
            for j, m in enumerate(ak): S.add(o + b + j * .015, epiano(S.t(d), m), .13)
        for b in range(4): S.add(o + b, besen(.03, 6500), .07); S.add(o + b + .64, besen(.02, 7500), .045)
        for b in (1, 3): S.add(o + b, besen(.12, 2200), .06)
        S.add(o, pauke(.12), .4); S.add(o + 2.64, pauke(.1), .25)
for b, m, d in G: S.add(sw(b), glocke(S.t(d + 1.2), m), .2)
for b, m, d in G[:16]: S.add(sw(b) + 32 + (.5 if b % 8 > 3 else 0), rohrblatt(S.t(d), m - 12, 4.5), .11)
for k in range(9):   # somewhere a machine pays, politely in the right key
    o = R.uniform(0, 64); [S.add(o + j * .125, glocke(S.t(.5), 86 + (0, 3, 7, 12, 7, 12)[j % 6], 1.2), .035) for j in range(R.integers(5, 12))]
wav(f'{Z}/sound/ow_ns/casino.wav', hall(S.x, 1.9, 4200, .3), .62)

# ---------------------------------------------------------------- the city, 80 seconds, two channels
N = SR * 80; t = np.arange(N) / SR; T = N / SR; per = lambda hz: round(hz * T) / T   # whole periods only: the loop closes
rausch = lambda lo, hi: (lambda x: x / x.std())(filt(R.standard_normal(N), lo, hi)); W = lambda hz, p=0: .5 + .5 * np.sin(2 * np.pi * per(hz) * t + p)
drohne = sum(np.sin(2 * np.pi * per(h) * t + R.uniform(0, 6)) * a * (.55 + .45 * np.sin(2 * np.pi * per(v) * t + R.uniform(0, 6))) for h, a, v in ((36.7, 1, .05), (73.4, .8, .03), (73.8, .5, .04), (110, .35, .025), (146.8, .22, .05), (220.2, .08, .06), (174.6, .07, .0375)))
grund = .3 * rausch(28, 90) + .16 * rausch(120, 420) * (.6 + .4 * W(.05)) + .22 * drohne; ka = [grund.copy(), .3 * rausch(28, 90) + .16 * rausch(120, 420) * (.6 + .4 * W(.05, 2)) + .22 * drohne]
def dazu(at, y, pan, g):
    i = (int(at * SR) + np.arange(len(y))) % N
    for c in (0, 1): np.add.at(ka[c], i, y * g * (np.sqrt(1 - pan) if c == 0 else np.sqrt(pan)))
for at in np.arange(2, 80, 6.3):   # speeders pass, far away: up close they fall in pitch
    d = R.uniform(4, 7); n = int(d * SR); u = np.linspace(-1, 1, n); hoch = R.uniform(70, 150); p = 2 * np.pi * np.cumsum(hoch * (1 - .16 * np.tanh(u * 4))) / SR
    y = (sum(np.sin(k * p) / k for k in range(1, 7)) * .5 + filt(R.standard_normal(n), 200, 900) * 1.6) * np.exp(-(u * 2.4) ** 2); pan = np.linspace(.1, .9, n) if R.random() < .5 else np.linspace(.9, .1, n); dazu(at + R.uniform(-1, 1), filt(y, 60, 1400), pan, R.uniform(.16, .34))
for k in range(int(80 / .6)):   # a club, three streets down: only the bass gets through the walls
    a = .10 + .09 * np.sin(2 * np.pi * k * .6 / 80); dazu(k * .6, pauke(.09), .3, a * 1.6)
for at, m in ((17, 74), (58, 69)):   # a siren that is not for you
    y = np.zeros(int(6 * SR)); tt = np.arange(len(y)) / SR; p = 2 * np.pi * np.cumsum(f(m) * (1 + .09 * np.sign(np.sin(2 * np.pi * .9 * tt)))) / SR; dazu(at, filt(np.sin(p) + .3 * np.sin(3 * p), 300, 900) * np.sin(np.pi * tt / 6) ** 2, .8, .055)
for at in (9.5, 33, 47.5, 71):   # metal, somewhere
    tt = np.arange(int(2.5 * SR)) / SR; dazu(at, sum(np.sin(2 * np.pi * h * tt) * np.exp(-tt * k) for h, k in ((311, 2.2), (523, 3), (817, 4), (1290, 6))), R.uniform(.1, .9), .03)
ka = [hall(x, 3.0, 1800, .35) for x in ka]; g = max(np.abs(x).max() for x in ka); st = np.stack([np.tanh(x / g * 1.6) for x in ka], 1); st = (st / np.abs(st).max() * .62 * 32767).astype('<i2')
os.makedirs(f'{Z}/music/ow_ns', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '128k', '-write_xing', '0', '-id3v2_version', '0', f'{Z}/music/ow_ns/nacht.mp3'], input=st.tobytes(), check=True)
print('nacht rms', round(float(np.sqrt((st / 32767.) ** 2).mean()), 3), os.path.getsize(f'{Z}/music/ow_ns/nacht.mp3'))
