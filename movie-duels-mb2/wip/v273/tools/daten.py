# v2.71 "Der Funke": daten.py QUELLE(openworld des Vorgaengers) ZIEL(openworld). Haengt texte/ an, traegt Rolle, Sitz, Missionen, Funk ein.
import os, sys, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
def nach(t, anfang, neu): # neue Zeilen hinter die eine Zeile, die so anfaengt
    z = t.split('\n'); i = [k for k, x in enumerate(z) if x.startswith(anfang)]; assert len(i) == 1, (anfang, len(i)); z[i[0] + 1:i[0] + 1] = neu; return '\n'.join(z)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
N = [('funke1', 'Unter dem Wasserwerk'), ('funke2', 'Stiefel'), ('funke3', 'Jeder dritte Satz'), ('funke4', 'Zelle sechs'),
     ('funke5', 'Der leere Platz'), ('funke6', 'Die Rede'), ('funke7', 'Niemand erwaehnt euch'), ('funke8', 'Das Haus mit den vielen Tueren')]
# ---- Gespraeche: neue Eintraege auf vorhandenen Holonetz-Seiten stehen direkt hinter ihrer Nachbarzeile
h = 'einfuegen holo_droide start antwort '
d = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'
d = nach(d, h + 'laufbahn | [Leben als Inquisitor]', [h + 'rbs | [Leben als Rebell] | braucht rebell zelle'])
d = nach(d, h + 'lr_imp4 |', [h + f'lr_reb{n} | [Neuer Rang] Jemand will dich sprechen. | braucht rolle bef_reb{n}' for n in (1, 2, 3, 4)])
d = nach(d, h + 'ltrupp | [Trupp] Deine Rekruten', [h + 'ltrupp | [Begleitung] Zwei aus dem Keller | braucht rolle reb; braucht rolle rang2'])
d = nach(d, h + 'ende | Die Akademie, Korriban. | braucht rolle sith', [h + 'ende | Der Keller, Corellia. | braucht rolle reb; braucht nicht quest rm_funke7 fertig; film reise cwtp',
     h + 'ende | Der Tempel, Yavin 4. | braucht rolle reb; braucht quest rm_funke7 fertig; film reise the_academy_v3'])
# Antworten fuer eine vorhandene Seite muessen VOR dem ersten eingefuegten Knoten derselben Seite stehen (danach gehoeren sie zu ihm)
zeilen = d.split('\n'); kopf, rest, letzt, imknoten = [], [], None, False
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
wr('rebellen.txt', rd(T + 'rebellen.txt'))
wr('rollen.txt', rd(f'{Q}/rollen.txt').rstrip('\n') + '\n' + rd(T + 'rollen_dazu.txt'))
# ---- Sitz, Leute, Reihenfolge
t = rd(f'{Q}/dienst.txt')
t = ersetz(t, 'sitz yavin |', 'sitz keller | 2 | nachklon | cwtp | Der Keller unter dem Wasserwerk | braucht quest rm_funke1 fertig; braucht nicht quest rm_funke7 fertig\nsitz yavin |')
leute = [('kl_sefa', 'ow_z_schmugglerin_f3,ow_z_dock_m1,human_merc', 'Sefa Orlun', '', ''),
         ('kl_ino', 'ow_z_beamter_m2,Merchant,human_merc', 'Ino Vale', 'kl_sefa', 'braucht nicht wert rb_weg_ino'),
         ('kl_kesh', 'human_merc,ow_z_dock_m1,rebel2', 'Kesh Dorrel', '', 'braucht nicht wert rb_weg_kesh'),
         ('kl_amar', 'ow_z_kauffrau_f2,ow_z_beamter_f2,Merchant', 'Dr. Osa Amar', '', 'braucht nicht wert rb_weg_amar'),
         ('kl_teela', 'ow_z_schmugglerin_f1,rebel2,rebel', 'Teela', 'kl_amar', 'braucht quest rm_funke4 fertig; braucht nicht wert rb_weg_teela'),
         ('kl_pegel', 'gonk,r5d2,astromech', 'Pumpendroide Pegel', '', '')]
p = [f'platz keller | {a} | {b} | {c} | {n} | | {w}' for a, b, c, n, w in leute] + ['platz keller | kl_bilke | ow_z_kauffrau_f1,Merchant,civilian_f | Kellerwaerterin Bilke | | |']
yv = 'braucht rolle reb; braucht quest rm_funke7 fertig'
p += [f'platz yavin | {a} | {b} | {c} | {n} | | {yv}{"; " + w if w else ""}' for a, b, c, n, w in leute]
t = nach(t, 'platz yavin | dn_verwalter', p)
g, vor = [], ''
for w, n in N:
    g.append(f'geschichte {w} | Der Funke: {n} | braucht rebell dabei' + (f'; braucht quest rm_{vor} fertig' if vor else '')); vor = w
t = nach(t, 'geschichte pfad4 |', g)
t = nach(t, 'kontakt nachtwind |', ['kontakt sefa | Sefa Orlun | ow_z_schmugglerin_f3,ow_z_dock_m1,human_merc | cwtp | braucht rebell zelle | rb_sefa | item bacta 2 | Zwei Bacta, ein Loeffel. Den Loeffel will ich wiederhaben.'])
t = nach(t, 'kstand nachtwind | 2 |', ['kstand sefa | 1 | | Sie hat dich mitgezaehlt. Das macht sie nur bei Leuten, die sie auch wieder hinausfahren will.'])
wr('dienst.txt', t)
t = rd(f'{Q}/wege.txt'); g, vor = [], 'weg'
for w, n in N:
    g.append(f'mission {w} | kampagne | reb,exil | {vor} | braucht rebell dabei > Als Rebell auf Yavin 4 bei Mon Mothma aufgenommen, oder als Jedi im Exil nach "Zwei Feuer"'); vor = w
t = nach(t, 'mission pfad4 |', g)
t = nach(t, 'von pfad1,pfad2,pfad3,pfad4 |', ['von ' + ','.join(w for w, n in N) + ' | Den Auftrag gibt Mon Mothma, an eine Zelle, die auf keiner Liste steht.'])
wr('wege.txt', t)
t = rd(f'{Q}/senat.txt')
wr('senat.txt', ersetz(t, 'braucht nicht wert mothma_weg;', 'braucht nicht wert mothma_weg; braucht nicht quest weg_reb aktiv;'))
t = rd(f'{Q}/erholung.txt').rstrip('\n')
wr('erholung.txt', t + '''
danach kl_sefa | Eine Nacht im Tank. Eine einzige Oeffnung, oben. (Sie schuettelt sich.) Schlag mich nie wieder so, dass ich da hineinmuss.
danach kl_kesh | Der Tank hatte einen imperialen Stempel. Ich habe strammgestanden, bis ich gemerkt habe, dass ich schwimme.
danach kl_ino | Sie haben mich beim Aufwachen unterschreiben lassen. Mit nassen Fingern! Es ist die schoenste, die ich je gemacht habe.
danach kl_amar | Jetzt weiss ich, wie es von innen aussieht. Es ist schlecht beleuchtet. Ich habe einen Zettel geschrieben.
danach kl_teela | Runde Tuer. Dreht nach links. (Sie nickt anerkennend.) Sehr gute Angeln.
danach kl_pegel | WASSERSTAND: UEBER KOPF. BEWERTUNG: ENTSPANNEND.
''')
for n in (3, 4, 5, 6): wr(f'rm_funke{n}_stationen.txt', rd(T + f'rm_funke{n}_stationen.txt'))
print('ok')
