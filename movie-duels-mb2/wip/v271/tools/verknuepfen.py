# laeuft in daten.py (Q, Z, rd, wr, ersetz, z): die neuen Missionen haengen an Sitz, Kontakten und Funk
d = rd(f'{Q}/dienst.txt'); f = rd(f'{Q}/funk.txt')
zusatz = {  # Zeile, die so anfaengt: weitere Bedingungen
    'platz isb | im_teuk |': 'braucht nicht wert teuk_weg', 'platz isb | im_karsh |': 'braucht nicht wert karsh_weg',
    'platz isb | im_tilla |': 'braucht nicht wert tilla_weg', 'ruf im_teuk |': 'braucht nicht wert teuk_weg', 'ruf im_karsh |': 'braucht nicht wert karsh_weg'}
def bedingung(t, anfang, neu):
    zl = t.split('\n'); i = [k for k, x in enumerate(zl) if x.startswith(anfang)]; assert len(i) == 1, (anfang, i)
    x = zl[i[0]].rstrip(); zl[i[0]] = x + (' ' if x.endswith('|') else '; ') + neu
    return '\n'.join(zl)
for a, n in zusatz.items():
    if a.startswith('platz'): d = bedingung(d, a, n)
    else: f = bedingung(f, a, n)
d = ersetz(d, '| braucht quest rm_isb1 fertig | im_teuk |', '| braucht quest rm_isb1 fertig; braucht nicht wert teuk_weg | im_teuk |')
d = ersetz(d, '| braucht quest rm_isb2 fertig | im_karsh |', '| braucht quest rm_isb2 fertig; braucht nicht wert karsh_weg | im_karsh |')
isb = ['Zimmer mit Fenster', 'Handschriften', 'Der Etat', 'Zehn Tage', 'Dein eigenes Verhoer']
sturm = ['Die Ruestung', 'Die Tuer', 'Vier Sekunden', 'Dieselbe Tuer']
g = [f'geschichte isb{n} | Akte Nachbar {n}: {t} | braucht imperium zweig1; braucht quest rm_isb{n - 1} fertig' for n, t in enumerate(isb, 4)]
g += [f'geschichte sturm{n} | Sturmtruppen {n}: {t} | braucht imperium dabei; braucht quest rm_{"impaus" if n == 1 else f"sturm{n - 1}"} fertig' for n, t in enumerate(sturm, 1)]
k = [x for x in d.split('\n') if x.startswith('geschichte isb3 |')][0]; d = ersetz(d, k + '\n', k + '\n' + '\n'.join(g) + '\n')
k = [x for x in d.split('\n') if x.startswith('platz hq | dn_verwalter |')][0]
d = ersetz(d, k + '\n', k + '\nplatz hq | im_mutter | stormtrooper | TK-4468, Mutter | im_bursche | | braucht quest rm_sturm1 fertig\n')
k = [x for x in d.split('\n') if x.startswith('kstand karsh | 1 |')][0]
d = ersetz(d, k + '\n', k + '''
kstand teuk | 1 | braucht wert isb6_wahl 3 | Drei Leute, ein Bericht. Er hat dir die Schublade ueberlassen, die nicht klemmt.
kstand karsh | 1 | braucht wert isb6_wahl 3 | Sie hat zum ersten Mal ein Stueck Kuchen genommen. Es steht in keinem Bericht.
''')
wr('dienst.txt', d)
f = f.rstrip('\n') + '''
# ---- v2.70 ----
ruf is_leer | Agentin Vesk | ow_z_beamter_f2,ImpOfficer | Die Wochenseite | pause 5; braucht wert nachbar_ende 1; braucht nicht wert nachbar_ende 2
ruf is_sendung | Dein Bodenbrett | protocol,protocol_gold | Vier Uhr frueh | pause 4; gewicht 2; braucht wert nachbar_ende 2; braucht nicht wert nachbar_ende 3
ruf is_karte | Vermittlung | protocol,protocol_gold | Eine Postkarte | einmal; braucht wert nachbar_ende 2; braucht wert nachbar_echt
ruf st_klopf | Kein Bild | human_merc,ow_z_dock_m1,Merchant | Jemand klopft | nur; pause 0
'''
wr('funk.txt', f)
