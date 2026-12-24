# v2.69: haengt die neuen Texte an die Dateien des Vorgaengers. daten.py QUELLE(openworld) ZIEL(openworld)
#   "einfuegen DIALOG KNOTEN antwort ..." in einen Bildschirm, der selbst eingefuegt ist (holo_droide): der Code kennt dort nur "start",
#   darum wird die Zeile hier vor die letzte Antwort dieses Blocks gesetzt
import os, sys, re, shutil
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True)
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
alt = rd(f'{Q}/dialoge_dienste.txt').split('\n')
frei, rein = [], []
for f in sorted(f for f in os.listdir(D + '/daten') if f.startswith('dialoge') and f.endswith('.txt')):
    for z in rd(f'{D}/daten/{f}').split('\n'):
        m = re.match(r'einfuegen (\S+) (\S+) (antwort .*)', z)
        (rein.append(m.groups()) if m and m[2] != 'start' else frei.append(z))
P = 'einfuegen holo_droide start '
# das Hauptmenue: [Dienst] statt sechs Zeilen, nichts geht verloren (haken2, haken3 liegen jetzt unter [Weitere Missionen])
kopf = alt.index(P + 'text $holostand'); ende = next(i for i in range(kopf, len(alt)) if alt[i].startswith(P + 'knoten'))
def block(a, e, wort): return [i for i in range(a, e) if re.match(re.escape(P) + 'antwort ' + wort, alt[i])]
weg = [i for i in range(kopf, ende) if re.search(r'antwort (m_auftrag|leben|laufbahn) \| \[|antwort ende \| Weiter: \$haken[23]', alt[i])]
assert len(weg) == 5, weg
haken = [alt[i].replace('Weiter: ', '') for i in weg if 'haken' in alt[i]]
erste = min(i for i in weg if 'm_auftrag' in alt[i])
neu = [P + 'antwort dienst | [Dienst] $dn_stand' if False else P + 'antwort dienst | [Dienst]', P + 'antwort ende | [Duell aufgeben] | braucht dienst duell; dienst aufgeben']
alt = [y for i, z in enumerate(alt) for y in (neu if i == erste else [] if i in weg else [z])]
k = alt.index(P + 'knoten m_auftrag'); alt[k + 2:k + 2] = haken
for d, kn, zeile in rein:
    p = f'einfuegen {d} start '; k = alt.index(p + 'knoten ' + kn); e = k + 1
    while e < len(alt) and alt[e].startswith(p) and not alt[e].startswith(p + 'knoten'): e += 1
    a = [i for i in range(k, e) if alt[i].startswith(p + 'antwort')]
    alt.insert(a[-1] if a else e, p + zeile)
wr('dialoge_dienste.txt', '\n'.join(alt).rstrip('\n') + '\n\n' + '\n'.join(frei).rstrip('\n') + '\n')
for n in ('funk', 'szenen', 'rollen', 'laufbahn'):
    if os.path.exists(f'{D}/daten/{n}.txt'): wr(n + '.txt', rd(f'{Q}/{n}.txt').rstrip('\n') + '\n' + rd(f'{D}/daten/{n}.txt'))
# der Werber auf Coruscant Heights
t = rd(f'{Q}/spice.txt'); W = 'held stofficer|ImpOfficer wache imperium name im_werber heisst Werber des Imperiums\n'
for a in ('aera imperium\n', 'aera order66\n'): assert t.count(a) == 1; t = t.replace(a, a + W)
wr('spice.txt', t)
for f in os.listdir(D + '/openworld'): shutil.copy(f'{D}/openworld/{f}', f'{Z}/{f}')
print('eingefuegt', len(rein), 'neue Dialoge', sum(z.startswith('dialog ') for z in frei))
