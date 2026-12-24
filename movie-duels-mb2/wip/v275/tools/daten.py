# v2.73 "Ersatz und Kurs": daten.py QUELLE(openworld des Vorgaengers) ZIEL(openworld). Haengt texte/ an, traegt Sitze, Missionen, Funk, Front ein.
import os, sys, glob
Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); T = os.path.dirname(os.path.abspath(__file__)) + '/../texte/'
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): t.encode('ascii') if n == 'zweige.txt' else 0; open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
def ersetz(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
def nach(t, anfang, neu): # neue Zeilen hinter die eine Zeile, die so anfaengt
    z = t.split('\n'); i = [k for k, x in enumerate(z) if x.startswith(anfang)]; assert len(i) == 1, (anfang, len(i)); z[i[0] + 1:i[0] + 1] = neu; return '\n'.join(z)
teile = lambda e: ''.join('\n' + rd(p).rstrip('\n') + '\n' for p in sorted(glob.glob(T + '*.' + e)))
Z3 = [('scout', 3, 'Scouts', ['Tag eins', 'Tag zwei', 'Tag drei', 'Der Bericht']),
      ('elite', 4, 'Elite Squad', ['Nummer acht', 'Das Haus am Damm', 'Abloesung', 'Der letzte Befehl']),
      ('flotte', 5, 'Flotte', ['Zweimal derselbe Befehl', 'Geleitschutz', 'Der Empfang', 'Kurs halten'])]
# ---- Gespraeche: neue Eintraege auf vorhandenen Holonetz-Seiten stehen direkt hinter ihrer Nachbarzeile
h = 'einfuegen holo_droide start antwort '
d = rd(f'{Q}/dialoge_dienste.txt').rstrip('\n') + '\n'
d = nach(d, h + 'kus | [Leben als Separatist]', [h + 'zws | [$zw_seite] | braucht zw dabei'])
for n in (1, 2, 3, 4): # je Zweig eine eigene Szene zum neuen Rang
    alt = h + f'lr_imp{n} | [Neuer Rang] Jemand will dich sprechen. | braucht rolle bef_imp{n}'
    d = ersetz(d, alt + '\n', alt + ''.join(f'; braucht nicht imperium zweig{k}' for k in (3, 4, 5)) + '\n'
        + ''.join(h + f'lr_{w}{n} | [Neuer Rang] Jemand will dich sprechen. | braucht rolle bef_imp{n}; braucht imperium zweig{k}\n' for w, k in (('sco', 3), ('eli', 4), ('flo', 5))))
d = nach(d, h + 'ltrupp | [Begleitung] Vierzehn', [h + 'ltrupp | [Begleitung] Zwei aus deinem Zweig | braucht zw dabei; braucht rolle rang2'])
wr('dialoge_dienste.txt', d + teile('dlg'))
g = {tuple(z.split()[1:3]) for z in (d + teile('dlg')).split('\n') if z.startswith(('einfuegen ', 'ersetzen '))}; print('Einfuege-Ziele (Grenze 64):', len(g)); assert len(g) <= 64
for n, e in (('szenen.txt', 'szn'), ('quests_dienst.txt', 'qst'), ('funk.txt', 'fnk')):
    wr(n, rd(f'{Q}/{n}').rstrip('\n') + '\n' + teile(e))
wr('zweige.txt', rd(T + 'zweige.txt'))
for n in ('rollen', 'front', 'raumschlacht'): wr(n + '.txt', rd(f'{Q}/{n}.txt').rstrip('\n') + '\n\n' + rd(T + n + '_dazu.txt'))
t = rd(f'{Q}/funk.txt')
# ---- Sitze, Leute, Reihenfolge
t = rd(f'{Q}/dienst.txt')
t = ersetz(t, 'sitz hq | 1 | nachklon', '''sitz carrack | 1 | nachklon | carrack | Dein Carrack-Kreuzer | braucht wert moff
sitz scout | 1 | nachklon | byss_outpost | Aussenposten der Scouts, Byss | braucht imperium zweig3
sitz elite | 1 | nachklon | ISF | Lager der Elite Squad | braucht imperium zweig4
sitz flotte | 1 | nachklon | ROisd1sp | Bruecke der Executrix | braucht imperium zweig5
sitz hq | 1 | nachklon''')
bursche = 'im_bursche | stormtrooper | Dein Bursche, TK-2205 | |'
fenn = 'dn_verwalter | ImpOfficer,stofficer | Stabsschreiber Fenn | |'
s, e, f = 'scouttrooper,stormtrooper', 'bb_shadowclone,stormtrooper', 'stofficer,ImpOfficer'
t = nach(t, 'platz schiff | ku_r5x |', [f'''platz carrack | dn_verwalter | ImpOfficer,stofficer | Stabsschreiber Fenn | | | braucht wert moff
platz carrack | zw_koch | ImpWorker,Merchant | Der Koch | | | braucht quest rm_moff1 fertig
platz carrack | zw_iven | ImpWorker,ImpOfficer | Faehnrich Iven | | | braucht quest rm_moff1 fertig
platz scout | zw_farn | stofficer,ImpOfficer | Sergeant Farn | | |
platz scout | zw_rinde | {s} | Rinde | | | braucht quest rm_scout1 fertig; braucht nicht rolle truppda
platz scout | zw_holm | ImpCommander,stofficer | Captain Sade Holm | | | braucht quest rm_scout3 fertig
platz scout | {fenn} |
platz scout | {bursche} |
platz elite | zw_halt | md_clo2_jt,md_clo1_jt | Sergeant Halt | | | braucht nicht quest rm_elite4 fertig
platz elite | zw_zwo | {e} | ES-02, Zwo | | | braucht nicht rolle truppda
platz elite | zw_sieben | {e} | ES-07, Sieben | zw_zwo | | braucht nicht rolle truppda
platz elite | zw_vey | {f} | Leutnant Vey | | | braucht quest rm_elite1 fertig
platz elite | {fenn} |
platz flotte | zw_vorn | {f} | Commander Isha Vorn | | |
platz flotte | zw_pell | ImpWorker,ImpOfficer | Steuermann Pell | | | braucht nicht wert fl_ende 3
platz flotte | zw_steuer | ImpWorker,ImpOfficer | Steuermann Dorn | | | braucht wert fl_ende 3
platz flotte | zw_haas | stofficer,stormtrooper | Bootsfuehrer Haas | | | braucht quest rm_flotte1 fertig; braucht nicht rolle truppda
platz flotte | {fenn} |'''])
g = []
for w, z, n, l in Z3:
    for i, titel in enumerate(l, 1):
        vor = 'impaus' if i == 1 else f'{w}{i - 1}'
        g.append(f'geschichte {w}{i} | {n} {i}: {titel} | braucht imperium zweig{z}; braucht quest rm_{vor} fertig')
g.append('geschichte moff1 | Moff: Der Stuhl | braucht imperium dabei; braucht wert moff')
t = nach(t, 'geschichte impaus |', g)
wr('dienst.txt', t)
t = rd(f'{Q}/wege.txt'); g = []; v = []
wer = {'scout': 'die Scouts, die Augen des Imperiums', 'elite': 'die Elite Squad, die erste Truppe des Imperiums ohne Klone', 'flotte': 'die imperiale Flotte, von der Bruecke der Executrix'}
for w, z, n, l in Z3:
    for i in range(1, 5):
        vor = 'impaus' if i == 1 else f'{w}{i - 1}'
        g.append(f'mission {w}{i} | kampagne:Dienst | imp | {vor} | braucht imperium zweig{z} > Zweig {n} (waehlst du in deinem Hauptquartier)')
    v.append('von ' + ','.join(f'{w}{i}' for i in range(1, 5)) + f' | Den Auftrag {"gibt" if w != "scout" else "geben"} {wer[w]}.')
g.append('mission moff1 | kampagne:Dienst | imp | impaus | braucht wert moff > Der Rang Moff (hoechster Rang und genug Welten in deiner Hand)')
v.append('von moff1 | Den Auftrag gibst du dir selbst. Adjutantin Tamsin Orle hat ihn nur auf den Tisch gelegt.')
t = nach(nach(t, 'mission sturm4 |', g), 'von sturm1,', v)
wr('wege.txt', t)
wr('erholung.txt', rd(f'{Q}/erholung.txt').rstrip('\n') + '''
danach zw_farn | Im Tank sieht man nichts. Ich habe trotzdem hinausgesehen. Der Arzt hat dreimal gegaehnt.
danach zw_rinde | Punkt eins: nass. Punkt zwei: warm. Punkt drei: Ich wollte nicht mehr heraus. Punkt drei streiche ich wieder.
danach zw_holm | Mein Unfallbericht hat drei Zeilen. Ich habe zum ersten Mal gemerkt, wie wenig das ist.
danach zw_halt | Der Tank. (Er wringt den Aermel aus.) Da komme ich her. Es hat sich nichts veraendert.
danach zw_zwo | Drei Minuten! So lange war ich noch nie irgendwo!
danach zw_sieben | Ich bin mit zwei linken Handschuhen hinein und mit einem rechten wieder heraus. Ich stelle keine Fragen.
danach zw_vey | Ich habe im Tank Haltung bewahrt. Es hat niemand gesehen. Ich wollte es nur sagen.
danach zw_vorn | Neun Stunden geschlafen. Unter Wasser. Machen Sie das bei Gelegenheit bitte noch einmal.
danach zw_pell | Man treibt da so herum. Ohne Kurs. Es war schrecklich. Es war ein bisschen schoen.
danach zw_steuer | (Er sagt nichts. Er hat gelernt, dass man hier nicht fragt.)
danach zw_haas | Vierzig Landungen, und dann falle ich im Stehen um. Der Tank hatte keine Gurte.
danach zw_iven | Moff? Habe ich etwas falsch gemacht? Sie duerfen es mir ruhig sagen. Mit Worten, meine ich.
danach zw_koch | Man hat mir durch das Glas eine leere Haube gezeigt. Ich habe geweint. Man hat es nicht gesehen.
''')
t = nach(rd(f'{Q}/imperium.txt'), 'trophaee moff 1 |', [
    'trophaee sc_suppe 1 | kejim/cargo_small,imp_mine/crate_open | Ein Loeffel. Er gehoert zu einem Topf, der nicht hier ist.',
    'trophaee sc_dorf 1 | kejim/cargo_small,imp_mine/crate_open | Ein Paar handgenaehte Schuhe. Sie passen. Du ziehst sie selten an.',
    'trophaee el_halt 1 | cinematics/table,kejim/cargo_small | Eine Stoppuhr. Sie zeigt nur Sekunden. Zwischen zweien davon ist viel Platz.',
    'trophaee fl_buch 1 | cinematics/table,kejim/cargo_small | Ein Kaffeebecher mit Rand. Er passt genau auf ein kleines Buch.',
    'trophaee mo_kast 1 | kejim/cargo_small,imp_mine/tank | Ein leerer Krug. "Zum Wiederkommen", steht auf dem Zettel.'])
wr('imperium.txt', t)
print('ok')
