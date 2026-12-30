# Klaenge der neuen Machtkraefte, vollstaendig gerechnet (keine fremden Aufnahmen). klang.py ZIEL
import sys, os, wave, numpy as np
Z = sys.argv[1]; os.makedirs(Z, exist_ok=True); SR = 22050; R = np.random.default_rng(11)
T = lambda s: np.arange(int(s * SR)) / SR
def rausch(s): return R.standard_normal(int(s * SR))
def band(x, lo, hi, w=.25):  # weicher Bandpass im Frequenzraum
    n = len(x); F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR) + 1e-3
    g = 1 / (1 + (lo / f) ** (2 / w)) / (1 + (f / hi) ** (2 / w)); return np.fft.irfft(F * g, n)
def norm(x, p=.9): return x / (np.abs(x).max() + 1e-9) * p
def huell(n, an, ab, k=3.0):  # an/ab in Sekunden, exponentiell aus
    t = np.arange(n) / SR; e = np.clip(t / max(an, 1e-4), 0, 1) ** 1.5; r = np.clip((n / SR - t) / max(ab, 1e-4), 0, 1) ** k; return e * r
def hall(x, s=1.4, an=.35, lo=120, hi=4200):  # Nachhall als Faltung mit abklingendem Rauschen
    ir = band(rausch(s), lo, hi) * np.exp(-T(s) * 5.5 / s); ir /= np.sqrt((ir ** 2).sum()); n = len(x) + len(ir); N = 1 << (n - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:n]; o = np.zeros(n); o[:len(x)] = x; return o + an * y * (np.abs(x).max() / (np.abs(y).max() + 1e-9)) 
def ton(freq, form='sin'):  # freq = Kurve
    p = np.cumsum(freq) / SR * 2 * np.pi
    return np.sin(p) if form == 'sin' else 2 * ((p / 2 / np.pi) % 1) - 1
def satt(x, g): return np.tanh(x * g) / np.tanh(g)
def mix(*a):
    n = max(len(x) for x in a); o = np.zeros(n)
    for x in a: o[:len(x)] += x
    return o
def spaet(x, s): return np.concatenate([np.zeros(int(s * SR)), x])
def schreib(n, x, p=.9):
    x = norm(x, p); k = min(200, len(x) // 4); x[-k:] *= np.linspace(1, 0, k)
    w = wave.open(f'{Z}/{n}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
def schleife(n, x, p=.7, u=.5):  # nahtlos: Ende in den Anfang blenden
    k = int(u * SR); a = np.linspace(0, 1, k); y = x[:-k].copy(); y[:k] = x[:k] * np.sqrt(a) + x[-k:] * np.sqrt(1 - a); y = norm(y, p)
    w = wave.open(f'{Z}/{n}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype('<i2').tobytes()); w.close()
def bums(s, f0, f1, k=5): t = T(s); return ton(f1 + (f0 - f1) * np.exp(-t * 9)) * np.exp(-t * k)

def stimme(s, f0, f1, rau, saat):  # Schrei: raue Kehle durch wandernde Formanten
    q = np.random.default_rng(saat); t = T(s); n = len(t); k = t / s
    zitter = np.interp(t, np.linspace(0, s, int(s * 38)), q.normal(0, 1, int(s * 38)))
    f = (f0 + (f1 - f0) * np.sin(np.pi * np.clip(k * 1.15, 0, 1)) ** .8) * (1 + .018 * zitter + .012 * np.sin(2 * np.pi * 6.3 * t))
    x = ton(f, 's') + .7 * ton(f * 1.006, 's') + .55 * ton(f * .5, 's') + rau * q.standard_normal(n) * (.6 + .4 * np.sign(ton(f * .5)))
    out = np.zeros(n)
    for a, b, g in ((620, 1050, 1), (1150, 1750, .85), (2500, 3300, .75), (3600, 4300, .3)): out += norm(band(x, a, b, .16), 1) * g
    return satt(norm(out, 1), 2.6) * huell(n, .035, s * .45, 1.4)

# --- Machtschrei
t = T(.75); schreib('schrei_atem', band(rausch(.75), 700, 3800) * (t / .75) ** 2.2 + .3 * band(rausch(.75), 200, 700) * (t / .75) ** 2, .6)
for st, (s, a, b, tief) in enumerate(((1.15, 330, 560, .5), (1.75, 300, 640, .8), (2.5, 260, 720, 1.0)), 1):
    v = mix(stimme(s, a, b, .5, st), .75 * spaet(stimme(s * .95, a * .5, b * .5, .8, st + 10), .02), .5 * spaet(stimme(s * .9, a * 1.34, b * 1.5, .5, st + 20), .05))
    welle = band(rausch(s), 60, 900) * huell(int(s * SR), .01, s * .9, 2) * .55
    schreib(f'schrei{st}', satt(hall(mix(norm(v, .8), tief * bums(1.3, 120, 34, 3.4), norm(welle, .5)), .9 + .5 * st, .30 + .1 * st), 1.6), .95)
t = T(.35); schreib('leer', ton(150 - 60 * t / .35) * np.exp(-t * 11) + .4 * band(rausch(.35), 300, 900) * np.exp(-t * 16), .5)
# --- Machtsturm
def donner(s, hart, saat):
    global R; R = np.random.default_rng(saat); n = int(s * SR); t = T(s)
    kn = band(rausch(s), 900, 7500) * np.exp(-t * 26) * hart; ri = band(rausch(s), 1500, 6500) * (R.random(n) > .93) * np.exp(-t * 9) * hart * 1.3
    gr = band(rausch(s), 35, 260) * np.exp(-t * 2.6) * (1 + .7 * np.interp(t, np.linspace(0, s, int(s * 9)), R.normal(0, 1, int(s * 9))))
    return hall(satt(norm(kn + ri, 1) + norm(gr, .95) + .9 * bums(s, 95, 30, 4), 2.0), 1.6, .3, 50, 2200)
for i in (1, 2, 3): schreib(f'sturm_blitz{i}', donner((1.5, 1.8, 2.1)[i - 1], (1.2, 1, .8)[i - 1], 30 + i), .92)
t = T(3.0); k = t / 3; schreib('sturm_auf', hall(norm(band(rausch(3.0), 40, 420) * k ** 1.5 * np.clip((1 - k) * 5, 0, 1), .9) + .55 * ton(38 + 26 * k) * np.sin(np.pi * k) + .35 * norm(band(rausch(3.0), 500, 1600), 1) * k ** 3 * np.clip((1 - k) * 8, 0, 1), 1.8, .4), .85)
s = 6.5; t = T(s); lfo = .65 + .35 * np.sin(2 * np.pi * t / 3.0 + 1); schleife('sturm_wind', norm(band(rausch(s), 45, 260), 1) * lfo + .35 * norm(band(rausch(s), 420, 900, .12), 1) * (1.3 - lfo) + .25 * ton(np.full(len(t), 41.)), .6)
# --- Mahlstrom
t = T(1.6); k = t / 1.6; schreib('mahl_auf', hall(norm(band(rausch(1.6), 90, 1100), .8) * k * np.clip((1 - k) * 6, 0, 1) + .7 * ton(48 + 90 * k ** 2) * np.clip((1 - k) * 6, 0, 1) * k ** .6, 1.2, .35), .85)
s = 4.5; t = T(s); m = .5 + .5 * np.sin(2 * np.pi * 2 * t); schleife('mahl_wind', norm(band(rausch(s), 110, 520), 1) * (.45 + .55 * m) + .6 * norm(band(rausch(s), 700, 1500, .1), 1) * (.2 + .5 * (1 - m)) + .45 * ton(56 + 5 * np.sin(2 * np.pi * 2 * t)), .62, .5)
t = T(.9); schreib('mahl_zu', norm(band(rausch(.9), 80, 700), .8) * np.exp(-t * 5) + .6 * ton(110 - 70 * t / .9) * np.exp(-t * 4), .6)
v = donner(2.4, 1.3, 44); R = np.random.default_rng(5); schreib('mahl_los', satt(mix(norm(v, .8), 1.1 * bums(2.0, 170, 28, 2.8), .6 * norm(band(rausch(1.4), 150, 2400) * np.exp(-T(1.4) * 4), 1)), 1.8), .98)
# --- Todesfeld
def chor(s, noten, saat, hell=1600):
    q = np.random.default_rng(saat); t = T(s); o = np.zeros(len(t))
    for f in noten:
        for _ in range(4): o += ton(f * (1 + q.normal(0, .006)) * (1 + .006 * np.sin(2 * np.pi * q.uniform(4, 6) * t + q.uniform(0, 6))), 's')
    x = norm(band(o, 350, 850, .2), 1) + .5 * norm(band(o, 950, hell, .2), 1); return norm(x, 1)
s = 2.8; n = int(s * SR); schreib('feld_auf', hall(chor(s, (65.4, 69.3, 98, 103.8), 3) * huell(n, .5, 1.6, 1.5) * .7 + .9 * mix(bums(s, 130, 32, 2.2), np.zeros(n)), 2.0, .5), .9)
s = 5.1; t = T(s); o = np.zeros(len(t))
for b in np.arange(0, s, 1.15):
    for d, g in ((0, 1), (.24, .7)):
        i = int((b + d) * SR); x = bums(.5, 90, 38, 9) * g; e = min(len(o), i + len(x)); o[i:e] += x[:e - i]
schleife('feld_herz', o * .95 + .16 * chor(s, (65.4, 77.8), 8), .8, .5)
s = 1.7; t = T(s); f = 240 + 380 * (t / s) ** 1.5; q = norm(band(ton(f, 's') + ton(f * 1.02, 's') + 1.3 * rausch(s), 600, 1900, .15), 1) * huell(len(t), .25, 1.1, 1.6); schreib('feld_seele', hall(q, 1.8, .8), .6)
# --- Qual der Erinnerung
def fluestern(s, saat, dicht):  # Silben aus Luft, kein Wort erkennbar
    q = np.random.default_rng(saat); n = int(s * SR); o = np.zeros(n + SR)
    p = 0.0
    while p < s:
        d = q.uniform(.06, .2); m = int(d * SR); x = q.standard_normal(m); lo = q.choice([500, 900, 1500, 2300, 3300]); x = band(x, lo, lo * 1.7, .2); x = x / (np.abs(x).max() + 1e-9) * np.sin(np.pi * np.arange(m) / m) ** .7 * q.uniform(.4, 1); i = int(p * SR); o[i:i + m] += x; p += d * q.uniform(.7, 1.6) / dicht + (q.random() < .12) * .22
    return o[:n]
s = 2.4; n = int(s * SR); t = T(s); r = hall(stimme(1.1, 210, 380, .6, 91), 1.2, .9); r = r[:n]; r = np.pad(r, (0, n - len(r)))[::-1]
schreib('qual_auf', r * .6 + .8 * np.pad(bums(1.0, 100, 36, 4), (0, n - SR)) + .35 * fluestern(s, 4, 2) , .85)
s = 7.0; schleife('qual_stimmen', fluestern(s, 1, 1.2) + .8 * fluestern(s, 2, 1.2) + .6 * fluestern(s, 3, 1) + .5 * chor(s, (58.3, 61.7), 12, 1200) * (.6 + .4 * np.sin(2 * np.pi * T(s) / 3.2)), .6)
# --- Machtseuche
def blasen(s, saat, z):
    q = np.random.default_rng(saat); n = int(s * SR); o = np.zeros(n + SR)
    for _ in range(z):
        d = q.uniform(.03, .11); tt = T(d); f = q.uniform(160, 620); x = np.sin(2 * np.pi * (f * tt + f * 3.5 * tt ** 2)) * np.sin(np.pi * tt / d) * q.uniform(.3, 1); i = q.integers(0, n); o[i:i + len(x)] += x
    return o[:n]
s = 1.9; n = int(s * SR); t = T(s); schreib('seuche_auf', hall(norm(band(rausch(s), 250, 1700, .2), .7) * huell(n, .3, 1.5, 1.8) + .6 * norm(blasen(s, 5, 34), 1) * huell(n, .1, 1.2) + .5 * ton(72 - 26 * t / s) * huell(n, .1, 1.6), 1.0, .3), .8)
s = 1.0; n = int(s * SR); schreib('seuche_sprung', norm(band(rausch(s), 500, 2600, .2), .7) * huell(n, .12, .8, 2) + .7 * norm(blasen(s, 6, 14), 1) * huell(n, .02, .8), .7)
s = 1.6; n = int(s * SR); schreib('seuche_ende', hall(bums(s, 120, 34, 4) + .6 * norm(blasen(s, 7, 40), 1) * huell(n, .01, 1.3, 2) + .5 * norm(band(rausch(s), 150, 900), 1) * huell(n, .01, 1.0, 2.5), 1.0, .3), .85)
# --- Kampfmeditation: warm, offene Quinten
def klar(s, noten, saat):
    q = np.random.default_rng(saat); t = T(s); o = np.zeros(len(t))
    for f in noten:
        for h, g in ((1, 1), (2, .35), (3, .12)): o += g * np.sin(2 * np.pi * f * h * (1 + q.normal(0, .0012)) * t + q.uniform(0, 6)) * (.8 + .2 * np.sin(2 * np.pi * q.uniform(.2, .5) * t + q.uniform(0, 6)))
    return norm(o, 1)
def glocke(f, s=3.0): t = T(s); return sum(g * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, g, d in ((1, 1, 1.3), (2.01, .5, 2.2), (2.76, .35, 3), (5.4, .15, 6)))
s = 3.2; n = int(s * SR); schreib('med_auf', hall(mix(.6 * klar(s, (146.8, 220, 293.7, 440), 1) * huell(n, 1.0, 1.4, 1.4), .4 * chor(s, (146.8, 220), 5, 2200) * huell(n, 1.2, 1.4, 1.4), .7 * glocke(587.3), .4 * spaet(glocke(880, 2.4), .35)), 2.2, .6), .8)
s = 7.0; schleife('med_chor', klar(s, (146.8, 220, 293.7), 2) + .45 * chor(s, (146.8, 220, 293.7), 6, 1900), .5, 1.0)
s = 1.6; n = int(s * SR); schreib('med_zu', hall(mix(.6 * klar(s, (146.8, 220), 3) * huell(n, .02, 1.5, 1.8), .5 * glocke(440, 1.6)), 1.6, .5), .6)
s = 3.4; n = int(s * SR); t = T(s); schreib('lernen', hall(mix(.8 * bums(2.0, 110, 36, 2.4), .55 * chor(s, (73.4, 110, 146.8), 9, 1900) * huell(n, .8, 1.8, 1.4), .5 * spaet(glocke(293.7), .5), norm(band(rausch(1.2), 200, 2000), .35) * (T(1.2) / 1.2) ** 2), 2.2, .5), .9)
