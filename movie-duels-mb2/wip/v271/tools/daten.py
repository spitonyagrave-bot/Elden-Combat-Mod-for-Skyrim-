# v2.70 "Akte Nachbar": daten.py QUELLE(openworld von v2.69c) ZIEL(openworld). Haengt texte/ an die vorhandenen Dateien an, setzt Knoten ins Holonetz.
import os, sys, re, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
P = 'einfuegen holo_droide start '
z = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'

# ---- Holonetz: Front und Frontwelt, erreichbar aus [Auftraege] und ueber den Knopf der Sternkarte
neu = ['knoten front', 'text $front'] + [f'antwort frontwelt | $frontn{i} | braucht front welt{i}; front wahl {i}' for i in range(1, 9)]
neu += ['antwort ende | [Rueckzug] Die laufende Schlacht abbrechen. | braucht front laeuft; front abbruch', 'antwort auftraege | Zurueck.']
neu += ['knoten frontwelt', 'text $frontwelt',
        'antwort ende | [Angriff] Wir nehmen diese Welt. | braucht front angriff; front angriff',
        'antwort ende | [Abwehr] Wir halten diese Welt. | braucht front abwehr; front abwehr',
        'antwort ende | [Sold] Fuer $frontb1 kaempfen. 900 Credits. | braucht front sold; front sold 1',
        'antwort ende | [Sold] Fuer $frontb2 kaempfen. 900 Credits. | braucht front sold; front sold 2',
        'antwort ende | [Himmel] Erst zum Hangar der Venator: eine gewonnene Raumschlacht schwaecht den Gegner. | braucht front luft; front luft',
        'antwort ende | [Hinfliegen] Nur ansehen. | front hin', 'antwort front | Zurueck zur Front.']
k = P + 'knoten farben'; assert z.count(k + '\n') == 1
z = z.replace(k + '\n', ''.join(P + x + '\n' for x in neu) + k + '\n')
a = P + 'antwort m_auftrag | [Alle Missionen]\n'
z = ersetz(z, a, P + 'antwort front | [Krieg] Die Front: acht Welten, zwei Seiten | braucht front da\n' + a)
exec(rd(T + '../tools/verknuepfen.py')) if os.path.exists(T + '../tools/verknuepfen.py') else None
wr('dialoge_dienste.txt', z + teile('dlg'))
s = teile('szn'); s and wr('szenen.txt', rd(f'{Q}/szenen.txt').rstrip('\n') + '\n' + s)
s = teile('qst'); s and wr('quests_dienst.txt', rd(f'{Q}/quests_dienst.txt').rstrip('\n') + '\n' + s)
print('ok')
