# v2.72 "Die Rechnung": daten.py QUELLE(openworld des Vorgaengers) ZIEL(openworld). Haengt texte/ an, traegt Rolle, Sitz, Missionen, Funk, Front ein.
import os, sys, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
def nach(t, anfang, neu): # neue Zeilen hinter die eine Zeile, die so anfaengt
    z = t.split('\n'); i = [k for k, x in enumerate(z) if x.startswith(anfang)]; assert len(i) == 1, (anfang, len(i)); z[i[0] + 1:i[0] + 1] = neu; return '\n'.join(z)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
N = [('rechnung1', 'Der Einzige, der atmet'), ('rechnung2', 'Niemand zaehlt B1'), ('rechnung3', 'Das dritte Mal'),
     ('rechnung4', 'Deck Vier, von aussen'), ('rechnung5', 'Rundungsfehler'), ('rechnung6', 'Speicherplatz')]
# ---- Gespraeche: neue Eintraege auf vorhandenen Holonetz-Seiten stehen direkt hinter ihrer Nachbarzeile
h = 'einfuegen holo_droide start antwort '
d = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'
d = nach(d, h + 'rbs | [Leben als Rebell]', [h + 'kus | [Leben als Separatist] | braucht kus dabei'])
d = nach(d, h + 'lr_reb4 |', [h + f'lr_kus{n} | [Neuer Rang] Jemand will dich sprechen. | braucht rolle bef_kus{n}' for n in (1, 2, 3, 4)])
d = nach(d, h + 'ltrupp | [Begleitung] Zwei aus dem Keller', [h + 'ltrupp | [Begleitung] Vierzehn und noch einer | braucht rolle kus; braucht rolle rang2'])
d = nach(d, h + 'ende | Der Tempel, Yavin 4. | braucht rolle reb', [h + 'ende | Das Flaggschiff der Separatisten. | braucht rolle kus; film reise duel_tradefed'])
wr('dialoge_dienste.txt', d + teile('dlg'))
g = {tuple(z.split()[1:3]) for z in (d + teile('dlg')).split('\n') if z.startswith(('einfuegen ', 'ersetzen '))}; print('Einfuege-Ziele (Grenze 64):', len(g)); assert len(g) <= 64
for n, e in (('szenen.txt', 'szn'), ('quests_dienst.txt', 'qst'), ('funk.txt', 'fnk')):
    wr(n, rd(f'{Q}/{n}').rstrip('\n') + '\n' + teile(e))
wr('separatisten.txt', rd(T + 'separatisten.txt'))
for n in ('rollen', 'front'): wr(n + '.txt', rd(f'{Q}/{n}.txt').rstrip('\n') + '\n\n' + rd(T + n + '_dazu.txt'))
# ---- Sitz, Leute, Reihenfolge
t = rd(f'{Q}/dienst.txt')
tx = 'platz schiff | dn_verwalter | battledroid_comm,battledroid | Taktikdroide TX-44 | |'
z14 = 'braucht kus dabei; braucht quest rm_rechnung1 fertig'
t = ersetz(t, tx + ' |', tx + ' | braucht nicht wert re_ende 2\n' + tx + ' | braucht wert re_ende 3'
    '\nplatz schiff | dn_verwalter | protocol_gold,protocol | Protokolldroide L-8 | | | braucht wert re_ende 2; braucht nicht wert re_ende 3'
    f'\nplatz schiff | ku_vierzehn | battledroid,battledroid_comm | Vierzehn | dn_verwalter | | {z14}; braucht nicht rolle truppda'
    '\nplatz schiff | ku_l8 | protocol_gold,protocol | Protokolldroide L-8 | | | braucht kus dabei; braucht nicht wert re_ende 2'
    '\nplatz schiff | ku_l8 | protocol_gold,protocol | Protokolldroide L-8 | | | braucht kus dabei; braucht wert re_ende 3'
    '\nplatz schiff | ku_r5x | r5d2,astromech | Mechanikdroide R5-X | | | braucht kus dabei')
g, vor = [], ''
for w, n in N:
    g.append(f'geschichte {w} | Die Rechnung: {n} | braucht kus dabei' + (f'; braucht quest rm_{vor} fertig' if vor else '')); vor = w
t = nach(t, 'geschichte funke8 |', g)
t = nach(t, 'kstand tx44 | 2 |', ['kstand tx44 | 1 | braucht wert ku_fehler 1; braucht nicht wert re_ende | Er hat sich deinetwegen geirrt. Er hat die Seite aufgehoben.',
    'kstand tx44 | 2 | braucht wert re_ende 1; braucht nicht wert re_ende 2 | Er kennt dich nicht mehr. Vierzehn stellt dich jeden Morgen vor.',
    'kstand tx44 | 1 | braucht wert re_ende 2; braucht nicht wert re_ende 3 | Er wohnt jetzt woanders. Er sagt, es ist eng, aber warm.'])
wr('dienst.txt', t)
t = rd(f'{Q}/wege.txt'); g, vor = [], 'weg'
for w, n in N:
    g.append(f'mission {w} | kampagne | kus | {vor} |'); vor = w
t = nach(t, 'mission funke8 |', g)
t = nach(t, 'von funke1,', ['von ' + ','.join(w for w, n in N) + ' | Den Auftrag gibt der Rat der Separatisten, ueberbracht von Taktikdroide TX-44.'])
t = ersetz(t, 'mission sithk5 | kampagne | sith,kus | sithk4 |', 'mission sithk5 | kampagne | sith,kus | sithk4 | braucht nicht wert kap_7 8 > Das hast du mit General Grievous schon erledigt')
wr('wege.txt', t)
wr('erholung.txt', rd(f'{Q}/erholung.txt').rstrip('\n') + '''
danach ku_vierzehn | Sie haben mich in einen Tank gelegt. Ich bin sofort untergegangen. Es war sehr friedlich da unten.
danach ku_l8 | Bacta zwischen den Schaltkreisen. Ich sage das Wort, das mir dazu einfaellt, nur auf Huttisch.
danach ku_r5x | (Er pfeift. Blasen kommen heraus.)
''')
wr('rm_rechnung4_stationen.txt', rd(T + 'rm_rechnung4_stationen.txt'))
print('ok')
