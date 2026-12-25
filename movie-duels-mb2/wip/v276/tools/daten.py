# v2.74 "Unterwelt": daten.py QUELLE(openworld des Vorgaengers) ZIEL(openworld). Haengt texte/ an, traegt Missionen, Holonetz-Seite, Szenen, Karten ein.
import os, sys, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): t.encode('ascii') if n.startswith(('gang', 'ow_', 'rm_')) else 0; open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def nach(t, anfang, neu): # neue Zeilen hinter die eine Zeile, die so anfaengt
    z = t.split('\n'); i = [k for k, x in enumerate(z) if x.startswith(anfang)]; assert len(i) == 1, (anfang, len(i)); z[i[0] + 1:i[0] + 1] = neu; return '\n'.join(z)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
dazu = lambda n, d: wr(n, rd(f'{Q}/{n}').rstrip('\n') + '\n' + rd(T + d))
h = 'einfuegen holo_droide start antwort '
d = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'
d = nach(d, h + 'kus | [Leben als Separatist]', [h + 'clan | [Clan] $ga_clan | braucht clan da'])
# Taenzer und Band auch auf 1313
wr('dialoge_dienste.txt', d + teile('dlg'))
g = {tuple(z.split()[1:3]) for z in (d + teile('dlg')).split('\n') if z.startswith(('einfuegen ', 'ersetzen '))}; print('Einfuege-Ziele (Grenze 64):', len(g)); assert len(g) <= 64
for n, e in (('szenen.txt', 'szn'), ('quests_dienst.txt', 'qst'), ('funk.txt', 'fnk')): wr(n, rd(f'{Q}/{n}').rstrip('\n') + '\n' + teile(e))
for n in ['gang.txt', 'ow_1313.txt', 'ow_hideout.txt'] + [f'rm_clan{i}_stationen.txt' for i in (1, 2, 3, 4)]: wr(n, rd(T + n))
for n, a in (('ensembles_welt.txt', 'ensembles'), ('ensemble_plaetze.txt', 'plaetze'), ('theken.txt', 'theken'), ('lebenslinien.txt', 'lebenslinien'), ('gespraeche.txt', 'gespraeche'), ('werkbank.txt', 'werkbank')): dazu(n, a + '_dazu.txt')
M = ['Friss oder stirb', 'Die Rinne', 'Zwei Helme', 'Der Kreis']
t = rd(f'{Q}/dienst.txt').rstrip('\n') + '\n\n# v2.74 Der Clan\n'
for i, n in enumerate(M, 1): t += f'geschichte clan{i} | Der Clan {i}: {n} |' + (f' braucht quest rm_clan{i-1} fertig' if i > 1 else '') + '\n'
wr('dienst.txt', t)
t = rd(f'{Q}/wege.txt').rstrip('\n') + '\n\n# v2.74 Der Clan auf Level 1313: fuer jede Rolle\n'
for i in range(1, 5): t += f'mission clan{i} | neben:Der Clan | alle | {f"clan{i-1}" if i > 1 else ""} |\n'
t += 'von clan1,clan2,clan3,clan4 | Niemand Hohes gibt dir diesen Auftrag. Es sind Leute von Level 1313, und sie bitten nicht gern.\n'
wr('wege.txt', t)
print('ok')
