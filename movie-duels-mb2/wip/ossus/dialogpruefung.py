# dialogpruefung.py DIALOG.txt GAME_INC: every goal of an answer exists, every "ossus WORT" is known to the code, line lengths, ascii
import re, sys
T = open(sys.argv[1], 'rb').read(); C = open(sys.argv[2]).read(); f = []
if any(c > 126 for c in T): f.append('Umlaute')
bef = set(re.findall(r'Q_stricmp\(w, "(\w+)"\)', C.split('void OWOS_Befehl')[1])); chk = set(re.findall(r'Q_stricmp\(w, "(\w+)"\)', C.split('int OWOS_Check')[1].split('void OWOS_Befehl')[0]))
D, d, k, n = {}, None, None, 0
for i, l in enumerate(T.decode().split('\n'), 1):
    l = l.strip()
    if len(l) > 500: f.append(f'{i}: zu lang {len(l)}')
    m = re.match(r'einfuegen (\w+) (\w+) (.*)', l)
    if m: d, l = 'einfuegen', m[3]; k = k if k and k[0] == d else (d, 'x'); D.setdefault(d, {}).setdefault(k[1], [])
    w = l.split(' ', 1)
    if w[0] == 'dialog': d = w[1]; D[d] = {}
    elif w[0] == 'knoten': k = (d, w[1]); D[d][w[1]] = []
    elif w[0] in ('text', 'zufall', 'anrede') and len(l) > 330: f.append(f'{i}: Text {len(l)}')
    elif w[0] == 'antwort':
        t = [x.strip() for x in w[1].split('|')]; D[d][k[1]].append((i, t[0])); n += 1
        for c in (t[2].split(';') if len(t) > 2 else []):
            c = c.split()
            if c[0] == 'ossus' and c[1] not in bef: f.append(f'{i}: Befehl {c[1]}')
            if c[:2] == ['braucht', 'ossus'] and c[2] not in chk or c[:3] == ['braucht', 'nicht', 'ossus'] and c[3] not in chk: f.append(f'{i}: Bedingung {c}')
for a, ks in D.items():
    for b, z in ks.items():
        if not z: f.append(f'{a}/{b}: keine Antwort')
        for i, g in z:
            if g != 'ende' and g not in ks and a != 'einfuegen': f.append(f'{i}: {a}/{b} -> {g} fehlt')
for x in re.findall(r'"(ossus_\w+)"', C):
    if x not in D and 'figur ' + x not in D and re.search(r'DialogStartMit\([^;]*"%s"' % x, C): f.append('Dialog fehlt ' + x)
print(len(D), 'Dialoge', n, 'Antworten', 'Fehler:', f)
