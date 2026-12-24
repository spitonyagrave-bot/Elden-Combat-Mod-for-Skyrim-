# v2.70c "Klarer Weg": daten.py QUELLE(openworld der Vorversion) ZIEL(openworld). Haengt texte/ an und sortiert das Holonetz neu.
import os, sys, glob, re
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
P = 'einfuegen holo_droide start '
zeilen = (rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n').split('\n')

def seite(name):  # erste und letzte Zeile (exklusiv) einer Holonetz-Seite
    a = zeilen.index(P + 'knoten ' + name); e = a + 1
    while zeilen[e].startswith(P) and not zeilen[e].startswith(P + 'knoten '): e += 1
    return a, e
def weg(name, teil):  # Zeilen mit diesem Inhalt aus einer Seite nehmen
    a, e = seite(name); alt = [i for i in range(a, e) if teil in zeilen[i]]
    assert alt, (name, teil)
    for i in reversed(alt): del zeilen[i]
def vor(name, teil, neu):
    a, e = seite(name); i = next(i for i in range(a, e) if teil in zeilen[i]); zeilen[i:i] = [P + n for n in neu]
def tausch(name, teil, neu):
    a, e = seite(name); i = next(i for i in range(a, e) if teil in zeilen[i]); zeilen[i] = P + neu

# ---- [Auftraege]: oben was als Naechstes kommt, darunter Kampagne, Nebenmissionen, Auftraege, Fraktionen
weg('auftraege', 'dienst gesch')
tausch('auftraege', 'antwort m_auftrag |', 'antwort m_auftrag | [Weitere Auftraege] Syndikate, Schmuggel, Spuren, Graeber, Basen')
vor('auftraege', '[Weitere Auftraege]', ['antwort wegliste | [Kampagne] Deine Geschichte, der Reihe nach | weg liste kampagne',
    'antwort wegliste | [Nebenmissionen] Abseits der Kampagne | weg liste neben',
    'antwort wegfraktionen | [Fraktionen] Wer nimmt mich auf, und wie komme ich hin?'])
# ---- [Weitere Auftraege]: was jetzt eine Zeile in Kampagne oder Nebenmissionen hat, steht hier nicht noch einmal
tausch('m_auftrag', 'einfuegen holo_droide start text', 'text Auftraege, die man immer wieder annehmen kann, und offene Faeden. Missionen stehen unter [Kampagne] und [Nebenmissionen].')
for t in ('mission start1', 'start1_weg =1', '; mission inq1', '; mission fang1', '; mission meister4'): weg('m_auftrag', t)
tausch('m_auftrag', 'schueler mission exil6', 'antwort bonus | [Geschichte] Jedi im Exil: Der Traktorstrahl (auf Zeit) | braucht rolle exil; braucht wert exil_bonus 0; schueler mission exil6')
# ---- neue Seiten
neu = ['knoten wegliste', 'text $weg_liste']
neu += [f'antwort wegmission | $weg_z{i} | braucht weg zeile{i}; weg zeile {i}' for i in range(1, 8)]
neu += ['antwort wegliste | Weiter. | braucht weg mehr; weg mehr', 'antwort wegliste | Vorige Seite. | braucht weg vorher; weg vorher', 'antwort auftraege | Zurueck.',
    'knoten wegmission', 'text $weg_mission', 'antwort ende | [Losfliegen] Diese Mission beginnen. | braucht weg startbar; weg start',
    'antwort ende | [Zeig mir zuerst] $weg_noetig | braucht weg noetig; weg noetig', 'antwort wegliste | Zurueck zur Liste.', 'antwort start | Zum Hauptmenue.',
    'knoten wegfraktionen', 'text Jede Fraktion hat ihre eigene Tuer. Waehle eine, dann siehst du, wie man hineinkommt.']
neu += [f'antwort wegfraktion | $weg_f{i} | braucht weg f{i}; weg fraktion {i}' for i in range(1, 10)] + ['antwort auftraege | Zurueck.',
    'knoten wegfraktion', 'text $weg_fraktion', 'antwort ende | [Hinfliegen] Dort faengt es an. | braucht weg beitritt; weg hin',
    'antwort ende | [Merken] Nur die Markierung setzen. | braucht weg beitritt; weg merken', 'antwort ende | [Hinfliegen] Zum Auftraggeber. | braucht weg danach; weg hin',
    'antwort wegfraktionen | Zurueck zu den Fraktionen.', 'antwort start | Zum Hauptmenue.']
i = zeilen.index(P + 'knoten farben'); zeilen[i:i] = [P + n for n in neu]
vor('m_werk', 'antwort start |', ['antwort m_werk | Fuehrung: an. Missionen kommen der Reihe nach. (Ausschalten) | braucht weg fuehrung; weg fuehrung aus',
    'antwort m_werk | Fuehrung: aus. Alle Missionen sind offen. (Einschalten) | braucht nicht weg fuehrung; weg fuehrung an'])
# Antworten fuer eine vorhandene Seite muessen VOR dem ersten eingefuegten Knoten derselben Person stehen (danach gehoeren sie zu ihm)
kopf, rest, letzt, imknoten = [], [], None, False
for z in teile('dlg').split('\n'):
    w = z.split(' ', 4)
    if w[0] != 'einfuegen': letzt = None; rest.append(z); continue
    ziel = (w[1], w[2])
    if ziel != letzt: letzt, imknoten = ziel, False
    imknoten |= w[3] == 'knoten'
    (rest if imknoten else kopf).append(z)
for z in kopf:
    v = ' '.join(z.split(' ', 3)[:3]) + ' knoten '
    i = next((i for i, x in enumerate(zeilen) if x.startswith(v)), None)
    if i is None: rest.insert(0, z)
    else: zeilen.insert(i, z)
wr('dialoge_dienste.txt', '\n'.join(zeilen) + '\n' + '\n'.join(rest))

# ---- Korriban: es muss klar sein, wem die Mission gehoert (Joel 24.12.2026)
s = rd(f'{Q}/szenen.txt').rstrip('\n') + '\n'
s = ersetz(s, 'sag spieler als Du | Er hat Euch verraten, Meister.\nkamera holo nah\n', 'sag spieler als Du | Er hat Euch verraten, Meister.\nkamera holo nah\n'
    'sag holo als Darth Sidious | Weder das Imperium noch sein ISB weiss, dass ich dich schicke. Sie werden dich fuer einen Feind halten. Lass sie. Du dienst nur mir.\n')
a = s.index('szene sz_k_tor\n'); e = s.index('\nende', a)
s = s[:a] + s[a:e].replace('als ISB-Offizier', 'als Offizier des Fuenften Bruders') + s[e:]
wr('szenen.txt', s + teile('szn'))
q = rd(f'{Q}/quests_raven.txt')
wr('quests_raven.txt', ersetz(q, 'Ein ISB-Offizier und Purge Trooper sperren das Tor zur Akademie.', 'Der Fuenfte Bruder laesst das Tor zur Akademie sperren: ein Offizier und Purge Trooper.'))
wr('lauftexte.txt', rd(f'{Q}/lauftexte.txt').rstrip('\n') + '\n' + teile('lauf'))
g = {tuple(z.split()[1:3]) for z in '\n'.join(zeilen + teile('dlg').split('\n')).split('\n') if z.startswith(('einfuegen ', 'ersetzen '))}
print('Einfuege-Ziele (Grenze 64):', len(g)); assert len(g) <= 64
