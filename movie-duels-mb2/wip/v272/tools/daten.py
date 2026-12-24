# v2.70b "Testnotizen zu v2.70": daten.py QUELLE(openworld von v2.70) ZIEL(openworld). Dazu kommen die fertigen Dateien in ../openworld.
import os, sys, re, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b, n=1): assert t.count(a) == n, (a, t.count(a)); return t.replace(a, b)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
P = 'einfuegen holo_droide start '
z = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'

# ---- Holonetz: Charaktere auf der ersten Seite, neue Ruinen unter [Weg der Macht]
a = P + 'antwort ende | [Charakter] Ausruestung und Werte | werkbank charakter\n'
z = ersetz(z, a, a + P + 'antwort charaktere | [Charaktere] Wechseln, sichern, neu anfangen\n')
a = P + 'antwort ende | Was habe ich gelernt? | grab status\n'
ruinen = ['Stufe 1, Korriban: Die Gruft des Ajunta Pall', 'Stufe 2, Prakith: Die Katakomben des Darth Andeddu', 'Stufe 3, Korriban: Das Grab des Tulak Hord',
          'Stufe 4, Malachor V: Der Kern', 'Stufe 5, Exegol: Der leere Thron']
z = ersetz(z, a, P + 'antwort ruinen | [Machtkorruption] Ruinen, die nur du hoerst | braucht grab ruinen\n' + a)
a = P + 'knoten basen\n'
z = ersetz(z, a, P + 'knoten ruinen\n' + P + 'text Jede Stufe der Machtkorruption oeffnet einen Ort. In jedem liegt ein Holocron und etwas, das es sonst nirgends gibt.\n'
           + ''.join(P + f'antwort ende | {n} | braucht grab offen_macht{i}; grab reise macht{i}\n' for i, n in enumerate(ruinen, 1)) + P + 'antwort graeber | Zurueck.\n' + a)

# ---- Crew: Befehle und Kleidung in jedem Gespraech, drei statt zwei, Kojen
def dialog(t, name):
    m = re.search(rf'^dialog {name}\n', t, re.M); assert m, name
    e = re.search(r'^(dialog |# =)', t[m.end():], re.M)
    return m.start(), m.end() + e.start() if e else len(t)
BEF = ('knoten befehle\ntext {}\nantwort ende | Alle mir nach. | dienst trupp folgen\nantwort ende | Alle hier halten. | dienst trupp halten\n'
       'antwort ende | Angriff auf das, was ich ansehe. | dienst trupp angriff\nantwort ende | Tuer sprengen, die ich ansehe. | dienst trupp tuer\nantwort start | Zurueck.\n')
WORT = {'crew_bx': 'Befehlskanal offen. (Seine Optik wird heller.) Endlich.', 'crew_jarek': 'Ich? Ich soll das weitersagen? Na schoen. Aber freundlicher, als du es sagst.',
        'crew_schuss': '(Er steht sofort gerade.) Ich gebe es weiter.', 'crew_zamba': 'ICH SAG ES ALLEN! (Er holt Luft.)',
        'crew_nima': '(Sie zaehlt an den Fingern mit.) Ja. Merke ich mir. Sagt es langsam.', 'crew_meister': 'Ich bin alt, aber ich hoere gut. Was sollen sie tun?',
        'ila': '(Sie legt zwei Finger an den Kom.) Alle hoeren zu.'}
for n, w in WORT.items():
    for d in (n, 'ila_schiff' if n == 'ila' else n + '_bord'):
        x, y = dialog(z, d); t = z[x:y]
        ende = re.search(r'^antwort ende \| \((Gehen|Weitergehen)\.\)\n', t, re.M); assert ende, d
        neu = 'antwort ende | [Kleidung] Zieh dir etwas anderes an. | gefolge kleider\n'
        neu = ('antwort befehle | [Befehle] An alle, die bei mir sind.\n' if d == n else '') + ('' if d == 'ila_schiff' else neu)
        t = t[:ende.start()] + neu + t[ende.start():]
        if d == n: t = t.rstrip('\n') + '\n' + BEF.format(w) + '\n'
        z = z[:x] + t + z[y:]
z = ersetz(z, 'Zwei sind schon bei dir. Schick erst einen', 'Drei sind schon bei dir. Schick erst einen', 4)
z = ersetz(z, 'Ihr habt schon zwei dabei.', 'Ihr habt schon drei dabei.')
z = ersetz(z, 'Zwei hast du schon um dich. Beim dritten faengt', 'Drei hast du schon um dich. Beim vierten faengt')
z = ersetz(z, 'Mitnehmen kannst du zwei auf einmal, und Ila dazu.', 'Mitnehmen kannst du drei auf einmal. Wer mitkommt, fragt dich das Schiff beim Aussteigen.')

# ---- Ila: Kleidung (drei Arten und alles andere auf der Crew-Seite), Demut an Bord
K = ('antwort ende | [Eradicator] Die alte Ruestung. | schueler kleid eradicator\nantwort ende | [Sith] Das rote Gewand. | schueler kleid sith\n'
     'antwort ende | [Jedi] Das, was du bei unserer ersten Begegnung getragen hast. | schueler kleid jedi\nantwort ende | Zeig mir alles, was in der Koje haengt. | gefolge kleider\n')
z = ersetz(z, 'antwort ende | Die alte Ruestung. | schueler kleid 1\nantwort ende | Das, was du bei unserer ersten Begegnung getragen hast. | schueler kleid 2\n', K, z.count('schueler kleid 1\nantwort ende'))
z = ersetz(z, 'Es haengt beides noch in der Koje. Das eine fluestert. Das andere riecht nach Rauch.', 'Es haengt alles noch in der Koje. Eins davon fluestert. Eins riecht nach Rauch. Eins ist rot.', 2)
x, y = dialog(z, 'schueler_schiff'); t = z[x:y]
t = ersetz(t, 'antwort aussehen | Aendern wir', 'antwort demut | [Demut] Zieh deine Klinge. Ich weiss, was du denkst. | braucht leben demut\nantwort aussehen | Aendern wir')
t = ersetz(t, 'knoten kleid\n', 'knoten demut\ntext (Einen Herzschlag lang ist ihr Gesicht vollkommen leer.) ... Was denke ich denn, Meister?\n'
           'antwort ende | (Klinge zuenden. Ihr den Willen brechen. Es stirbt niemand.) | leben demut\nantwort start | Noch nicht.\nknoten kleid\n')
z = z[:x] + t + z[y:]
z = ersetz(z, 'film reise duel_korriban_sith_academy', 'film reise mp/ffa_korac')
assert 'sith_academy' not in z and 'Palpatinerooftop' not in z
wr('dialoge_dienste.txt', z + teile('dlg'))
wr('szenen.txt', rd(f'{Q}/szenen.txt').rstrip('\n') + '\n' + teile('szn'))
wr('werkbank.txt', rd(f'{Q}/werkbank.txt').rstrip('\n') + '\n' + rd(T + 'werkbank.add'))
wr('gedanken.txt', rd(f'{Q}/gedanken.txt').rstrip('\n') + '\n' + rd(T + 'gedanken.add'))
# ---- auf Coruscant stehen Coruscant Guards (Joel 24.12.), nur im Jedi-Tempel weiter die 501.
for k in ('duel_senate', 'duel_coruscantcity', 'duel_coruscantlp', 'CoruscantStreets', 'dex_club', 'corheights2', 'spice', 'bacrana', '2010_16', '2010_16a'):
    alt = rd(f'{Q}/{k}.txt'); neu = re.sub(r'^npc (md_clo_212th|md_clo1_jt\S*) ', 'npc md_clo_red_player ', alt, flags=re.M); assert alt != neu, k; wr(k + '.txt', neu)
print('ok')
