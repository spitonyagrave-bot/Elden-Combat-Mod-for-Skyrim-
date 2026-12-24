# v2.70: daten.py QUELLE(openworld von v2.69) ZIEL(openworld). Schreibt nur die geaenderten Dateien.
#   Holonetz: neues Hauptmenue, eine Seite [Auftraege] mit Leitfaden, Nachrichten zum Anklicken; Sprecher in den Gespraechen an Bord; Meister Toren
import os, sys, re
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True)
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
P = 'einfuegen holo_droide start '
z = rd(f'{Q}/dialoge_dienste.txt').split('\n')

def spanne(k):  # Zeilen eines Knotens (ohne die Kopfzeile) im Holonetz
    a = z.index(P + ('text $holostand' if k == 'start' else 'knoten ' + k)) + (k != 'start'); e = a
    while e < len(z) and z[e].startswith(P) and not z[e].startswith(P + 'knoten'): e += 1
    return a, e
def zeilen(k): a, e = spanne(k); return [x[len(P):] for x in z[a:e]]
def setze(k, neu): a, e = spanne(k); z[a:e] = [P + x for x in neu]
def nimm(l, muster):  # genau eine Zeile
    t = [x for x in l if re.search(muster, x)]; assert len(t) == 1, (muster, t); l.remove(t[0]); return t[0]

# ---- Hauptmenue: oben was gerade laeuft, dann wenige feste Punkte
s = zeilen('start'); n = [nimm(s, r'text \$holostand')]
haken1 = nimm(s, r'\$haken1')
n += [nimm(s, m) for m in (r'Landen:', r'Zur Faehre', r'Shuttle nach Nur', r'Shuttle warten', r'\[Mission\]', r'Duell aufgeben')]
nimm(s, r'antwort dienst'); nimm(s, r'antwort m_funk')
n += ['antwort auftraege | [Auftraege]', 'antwort m_funk | [Nachrichten und Funk]', 'antwort dienst | [Mein Leben und Dienst]']
n += [nimm(s, m) for m in (r'\[Charakter\]', r'Laeden und Dienste', r'\[Reisen\]', r'\[Warten\]')]
n += [nimm(s, r'\[Ila rufen\]').replace('schueler 1;', 'schueler 1; braucht nicht aera klonkriege;')]
n += [nimm(s, m) for m in (r'Etwas in dir', r'Gefangener:', r'\[Einrichten\]', r'Schliessen')]
assert not s, s
setze('start', n)

# ---- [Dienst]: nur noch Leben, Rang, Sitz, Trupp. Die Auftraege stehen auf der Auftragsseite
s = zeilen('dienst')
auf = [nimm(s, m) for m in (r'\[Geschichte\]', r'\[Einsatz\]', r'\[Tagespunkt\]', r'Zu Protokoll', r'\[Senat\]', r'\[Razzia\]')]
nimm(s, 'm_auftrag'); setze('dienst', s)

# ---- alle Missionen, nach Art gekennzeichnet
s = zeilen('m_auftrag'); s = [x for x in s if '$haken' not in x]
def art(x):
    if 'text ' == x[:5]: return 'text Alle Missionen. Die Farbe zeigt die Art.'
    if 'schuelermission |' in x: return x.replace('schuelermission | ', 'schuelermission | [Crew] ')
    for a, b in (('Einstieg: ', '[Geschichte] Einstieg: '), ('Einstieg ausblenden.', '[Geschichte] Einstieg ausblenden.'), ('Ordans letzte', '[Weg der Macht] Ordans letzte'),
                 ('Der grosse Fang', '[Kopfgeld] Der grosse Fang'), ('[Basen] ', '[Krieg] '), ('Inquisitorius: ', '[Dienst] Inquisitorius: '),
                 ('Jedi im Exil: ', '[Geschichte] Jedi im Exil: '), ('| Schmuggelware', '| [Schmuggel] Schmuggelware'), ('Offene Spuren', '[Spuren] Offene Spuren')):
        if a in x: return x.replace(a, b, 1)
    return x
s = [art(x) for x in s]; zur = nimm(s, 'Zurueck'); neust = nimm(s, 'Letzte Mission neu')
s += ['antwort graeber | [Weg der Macht] Graeber und Holocrons', 'antwort unterwelt | [Unterwelt] Syndikate und Aufstieg', neust, 'antwort auftraege | Zurueck.']
ordnung = ['[Geschichte]', '[Crew]', '[Dienst]', '[Kopfgeld]', '[Schmuggel]', '[Unterwelt]', '[Spuren]', '[Weg der Macht]', '[Krieg]']
kopf = s.pop(0); s.sort(key=lambda x: next((i for i, o in enumerate(ordnung) if o in x), 99))
setze('m_auftrag', [kopf] + s)

# ---- Nachrichten: Ueberschriften zum Anklicken, jede auf eigener Seite
s = zeilen('m_funk'); nimm(s, 'text '); zur = nimm(s, 'Zurueck'); hin = nimm(s, 'newsort')
hin = hin.replace('[Nachricht]', '[Hinfliegen]')
ruf = [x.replace('| $funk', '| [Anruf] $funk') for x in s if '$funk' in x]; rest = [x for x in s if '$funk' not in x]
rest = [x.replace('| Geruecht:', '| [Geruecht]').replace('| Aeltere', '| [Archiv] Aeltere') for x in rest]
setze('m_funk', ['text $funkstand'] + ruf + [f'antwort news{i} | [Nachricht] $newst{i} | braucht funk news{i}' for i in (1, 2, 3)] + [hin] + rest + [zur])

neu = ['knoten auftraege', 'text $leitfaden'] + [f'antwort ende | $haken{i} | braucht wert haken{i} 1; haken {i}' for i in (1, 2, 3)] + auf
neu += ['antwort m_auftrag | [Alle Missionen]', 'antwort ende | [Questlog] Was laeuft, was ist fertig? | questlog', 'antwort farben | Was bedeuten die Farben?', 'antwort start | Zurueck.']
neu += ['knoten farben', 'text Jede Farbe ist eine Art von Auftrag. Sie ist hier und im Questlog gleich.']
neu += [f'antwort farben | {t}' for t in ('[Geschichte] Deine grosse Geschichte.', '[Crew] Ila und alle, die mit dir fliegen.', '[Dienst] Dein Leben, dein Rang, deine Befehle.',
        '[Unterwelt] Kopfgeld, Schmuggel, Syndikate.', '[Spuren] Geruechte und offene Faeden.', '[Weg der Macht] Graeber, Holocrons, dein Meister.', '[Krieg] Schlachten und Basen.')]
neu += ['antwort auftraege | Zurueck.']
for i in (1, 2, 3):
    neu += [f'knoten news{i}', f'text $news{i}'] + ([hin] if i == 1 else []) + ['antwort m_funk | Zurueck zu den Nachrichten.', 'antwort start | Zum Hauptmenue.']
neu += ['knoten aerafrage', 'text $aerafrage', 'antwort ende | [Rueckblende] Ich erinnere mich daran, wie es war. | rueckblende', 'antwort start | Nein, ich bleibe in meiner Zeit.']
k = z.index(P + 'knoten m_auftrag'); z[k:k] = [P + x for x in neu]

# ---- wer spricht? "(Name) " vor den Satz, nur in seinem Block
def spr(dialog, knoten, satz, wer):
    a = next(i for i, x in enumerate(z) if re.match(r'dialog (figur )?' + re.escape(dialog) + r'\s*$', x)); e = a + 1; kn = None
    while e < len(z) and not z[e].startswith('dialog '):
        if z[e].startswith('knoten '): kn = z[e].split()[1]
        if (knoten is None or kn == knoten) and satz in z[e] and z[e].startswith('text '):
            assert z[e].count(satz) == 1, (dialog, satz); z[e] = z[e].replace(satz, f'({wer}) {satz}'); return
        e += 1
    fehlt.append((dialog, knoten, satz))
fehlt = []
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprecher.py')).read())
for f in fehlt: print('SPRECHER FEHLT', f)
wr('dialoge_dienste.txt', '\n'.join(z))

t = rd(f'{Q}/quests_raven.txt'); a = 's_toren ~kotor+jedi|md_jedimaster3_jt|md_jedimaster5_jt|md_jed15|Jedi '; assert t.count(a) == 1
wr('quests_raven.txt', t.replace(a, 's_toren md_jedimaster3_jt|md_jedimaster5_jt|md_jediveteran3_jt|md_jed15|md_jed4|jeditrainer|Jedi '))
print('ok')
