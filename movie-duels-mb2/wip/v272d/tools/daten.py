# v2.70d "Der Verborgene Pfad": daten.py QUELLE(openworld des Vorgaengers) ZIEL(openworld). Haengt texte/ an, traegt die Missionen in Dienst und Funk ein.
import os, sys, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
# Antworten fuer eine vorhandene Seite muessen VOR dem ersten eingefuegten Knoten derselben Seite stehen (danach gehoeren sie zu ihm)
zeilen = (rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n').split('\n'); kopf, rest, letzt, imknoten = [], [], None, False
for z in teile('dlg').split('\n'):
    w = z.split(' ', 4)
    if w[0] != 'einfuegen': letzt = None; rest.append(z); continue
    if (w[1], w[2]) != letzt: letzt, imknoten = (w[1], w[2]), False
    imknoten |= w[3] == 'knoten'; (rest if imknoten else kopf).append(z)
for z in kopf:
    v = ' '.join(z.split(' ', 3)[:3]) + ' knoten '; i = next((i for i, x in enumerate(zeilen) if x.startswith(v)), None)
    if i is None: rest.insert(0, z)
    else: zeilen.insert(i, z)
wr('dialoge_dienste.txt', '\n'.join(zeilen) + '\n' + '\n'.join(rest) + '\n')
g = {tuple(z.split()[1:3]) for z in zeilen + rest if z.startswith(('einfuegen ', 'ersetzen '))}; print('Einfuege-Ziele (Grenze 64):', len(g)); assert len(g) <= 64
for n, e in (('szenen.txt', 'szn'), ('quests_dienst.txt', 'qst'), ('funk.txt', 'fnk')):
    wr(n, rd(f'{Q}/{n}').rstrip('\n') + '\n' + teile(e))
d = rd(f'{Q}/dienst.txt'); k = [x for x in d.split('\n') if x.startswith('geschichte exil5 |')][0]
g = ['geschichte zeit | Jahre im Versteck | braucht rolle exil; braucht aera order66; braucht quest rm_exil5 fertig',
     'geschichte zeit | Jahre im Versteck (Rueckblick) | braucht rolle exil; braucht aera imperium']
vor = 'zeit'
for n, t in enumerate(['Die leere Station', 'Unter dem Auge', 'Zu viele fuer ein Schiff', 'Zwei Feuer'], 1):
    g.append(f'geschichte pfad{n} | {t} | braucht rolle exil; braucht quest rm_{vor} fertig'); vor = f'pfad{n}'
wr('dienst.txt', ersetz(d, k + '\n', k + '\n' + '\n'.join(g) + '\n'))
print('ok')
