# wegpruefung.py INC: are the guards' routes, doors, consoles and checkpoints of the game code on walkable floor (walk.txt), and are the routes straight?
import re, sys, math, os
H = os.path.dirname(os.path.abspath(__file__)); S = open(sys.argv[1]).read(); G = 24
W = {}
for l in open(f'{H}/walk.txt'):
    x, y, z = map(int, l.split()[:3]); W.setdefault((math.floor(x / G), math.floor(y / G)), []).append(z)
def nah(x, y, z, r=1):
    return any(abs(q - z) < 40 for i in range(-r, r + 1) for j in range(-r, r + 1) for q in W.get((math.floor(x / G) + i, math.floor(y / G) + j), ()))
num = r'-?\d+(?:\.\d+)?'; dreier = re.compile(r'\{ (%s), (%s), (%s) \}' % (num, num, num)); schlecht = 0
def teil(a, e='\n\t};'): return S.split(a, 1)[1].split(e, 1)[0]
for i, l in enumerate(x for x in teil('owo_posten[] = {').split('\n') if '{ XB' in x):
    P = [tuple(map(float, m)) for m in dreier.findall(l)]
    for k, p in enumerate(P):
        if not nah(*p, 0): schlecht += 1; print('Posten', i, 'Punkt', k, p, 'nicht begehbar', 'nah' if nah(*p, 2) else '')
        q = P[(k + 1) % len(P)]; n = int(math.dist(p, q) / 12)
        b = [j for j in range(n) if not nah(*(p[a] + (q[a] - p[a]) * j / n for a in range(3)), 1)]
        if b: schlecht += 1; print('Posten', i, 'Strecke', k, p, q, 'unterbrochen bei', [round(p[a] + (q[a] - p[a]) * b[0] / n) for a in range(3)])
for name, r in (('owo_hilfe_ort[][3] = {', 0), ('owo_punkte[] = {', 3), ('owo_sicher[][4] = {', 0)):
    t = teil(name)
    for m in (dreier.findall(t) if '[4]' not in name else [x[:3] for x in re.findall(r'\{ (%s), (%s), (%s), (%s) \}' % ((num,) * 4), t)]):
        p = tuple(map(float, m))
        if not nah(*p, r): schlecht += 1; print(name[:12], p, 'nicht begehbar')
print('Fehler', schlecht)
