#!/usr/bin/env python3
# v2.83 Crew und Kopfgeldjaeger: quelle/*.py + *.txt -> openworld. Aufruf: crew.py ALT(openworld) ZIEL
import sys, os, re
H = os.path.dirname(os.path.abspath(__file__)); Q = H + '/../quelle/'; sys.path.insert(0, Q)
from schueler import M; import jaeger
from legenden import L; from legenden2 import TAT, REDE, URTEIL; from zusatz import *
alt, ziel = sys.argv[1:3]; V = '2.83'
lies = lambda n: open(Q + n, encoding='ascii').read()
A = lambda n: open('%s/%s' % (alt, n), encoding='latin-1', newline='').read().replace('\r\n', '\n')
que, dia, sze, dru, weg, ens, netz, crew, begl, gruss, ged, lad, hol = ([] for _ in range(13))
dd = A('dialoge_dienste.txt')
IDS = [x['id'] for x in L]; MI = {(m['wer'], m['s']): m for m in M}; LEG = {x['id']: x for x in L}
ENDE = {'hell': 1, 'neutral': 2, 'dunkel': 3}
def satz1(t, n=112):
    aus = ''
    for s in re.findall(r'[^.!?]+[.!?]+\s*', t):
        if len(aus + s) > n: break
        aus += s
    return aus.strip()
def nach(dialog, vor, neu, wieoft=1):
    """neue Zeilen vor der Zeile VOR im Dialog"""
    global dd
    a = dd.index('\ndialog %s\n' % dialog); e = dd.find('\ndialog ', a + 5); e = len(dd) if e < 0 else e
    b = dd[a:e]; assert vor in b, (dialog, vor)
    dd = dd[:a] + b.replace(vor, '\n'.join(neu) + '\n' + vor, wieoft) + dd[e:]
def ans_ende(dialog, neu):
    global dd
    a = dd.index('\ndialog %s\n' % dialog); e = dd.find('\ndialog ', a + 5); e = len(dd) if e < 0 else e
    b = dd[a:e].rstrip('\n'); dd = dd[:a] + b + '\n' + '\n'.join(neu) + '\n' + dd[e:]
def treue(wer, n): return 'crew treueplus %s %d' % (wer, n)

# ================= Auftraege =================
def abend(m):
    """Die Zeile am naechsten Abend an Bord: Antworten und Knoten"""
    w, s, v = m['wer'], m['s'], 'lq_%s_%s' % (m['wer'], m['s']); an, kn = [], []
    for i, z in enumerate(m['wahl'], 1):
        if not z[5]: continue
        an.append('antwort lq%s%d | [Danach] %s. Denkst du noch daran? | braucht wert %s %d; braucht nicht wert %s %d; braucht nicht wert lqe_%s_%s 1' % (s, i, m['titel'], v, i, v, i + 1, w, s))
        kn += ['knoten lq%s%d' % (s, i), 'text ' + z[5], 'antwort start | Danke, dass du es mir erzaehlst. | wert lqe_%s_%s =1' % (w, s) + ('' if w == 'ila' else '; crew treue 1')]
    return an, kn
for m in M:
    w, s = m['wer'], m['s']; k = 'lq' + w + s; v = 'lq_%s_%s' % (w, s); f = 'lqf_%s%s' % (w, s); n, T = m['n'], m['titel']
    selbst = m.get('selbst'); held = m.get('crewname', NAMEN[w])
    que += ['quest rm_' + k, 'titel ' + T, 'mission %s %s' % (k, m['karte']), 'missionsaera eigene',
            'figur %s %s %s wache keine ab 1 bis 2 einzig heisst %s' % (f, m['t'], m['karte'], n),
            'szene 1 sz_%s_intro %s' % (k, m['karte']), 'ziel 1 rede %s | %s' % (f, ('Hilf %s. Danach will er mit dir reden.' if selbst else 'Bring %s durch. Danach wartet eine Entscheidung.') % n),
            'szene 2 sz_%s_epilog %s' % (k, m['karte']), 'ziel 2 text | Der Rueckweg.']
    dazu = ''
    if m['wort']: dazu += '; wert crew_%s_l_%s =1' % (w, m['wort'])
    if selbst: dazu += '; crew dazu %s; wert lg_%s =9' % (w, w)
    if w in LEG and s == 'b': dazu += '; wert mentor_%s =1; wert crew_%s_story =1' % (w, w)
    assert sorted(z[1] for z in m['wahl']) == ['dunkel', 'hell', 'neutral'], k
    fd = ['dialog figur ' + f, 'knoten start', 'text ' + m['frage']]; aw = []
    for i, z in enumerate(m['wahl'], 1):
        aw.append('antwort ende | %s | wert lqw_%s%s =%d; quest rm_%s 2' % (z[0], w, s, i, k))
        lohn = '; credits +350; item bacta 1' if z[1] != 'dunkel' else ''
        if w not in LEG and w != 'ila': lohn += '; ' + treue(w, 1 if z[1] != 'dunkel' else -1) if 'treueplus' not in z[2] else ''
        que.append('ende %s | %s | %s; wert %s =%d%s%s' % (z[1], z[4], z[2], v, i, dazu, lohn))
    que.append(''); dia += fd + aw + ['knoten ziel1', 'text ' + m['frage']] + aw + ['']
    sze += ['szene sz_%s_intro' % k, 'blende schwarz 0.5', 'kamera spieler hoch', 'blende auf 1.2']
    for i, (wer, t) in enumerate(m['intro']):
        if i == 1: sze.append('kamera spieler nah')
        sze.append('sag spieler als %s | %s' % (wer, t))
    sze += ['kamera spieler fahrt 4', 'titel ^3%s:^7 Folge der Markierung.' % T.upper(), 'ende', '',
            'szene sz_%s_ziel' % k, 'blende schwarz 0.4', 'kamera %s totale' % f, 'blende auf 0.8', 'warte 1.4', 'kamera %s nah' % f, 'titel ^3%s:^7 Sprich mit %s.' % (T.upper(), n), 'ende', '',
            'szene sz_%s_epilog' % k, 'blende schwarz 0.5', 'kamera %s nah' % f, 'blende auf 0.8']
    sze += ['nur wert lqw_%s%s %d | sag %s als %s | %s' % (w, s, i, f, n, z[3]) for i, z in enumerate(m['wahl'], 1)]
    sze += ['kamera spieler fahrt 4', 'blende schwarz 1.5'] + ['nur wert lqw_%s%s %d | befehl quest rm_%s ende %s' % (w, s, i, k, z[1]) for i, z in enumerate(m['wahl'], 1)] + ['blende auf 1', 'ende', '']
    dru.append('druck rm_%s 1 0 %s | %s | %s | %s | sz_%s_ziel' % (k, m['karte'], T, m['feinde'], m['seite'], k))
    if selbst: dru.append('freund | %s | %s | scharf' % (m['t'].replace('|', ','), n))
    dru += [m['takte'], '']
    an, kn = abend(m)
    if w == 'ila':
        nach('ila_schiff', 'antwort k1 |', ['antwort lqa | [Ihr Auftrag] Du klopfst seit Tagen auf den Tisch. Dreimal, Pause, zweimal. | braucht wert ila_k 2; braucht nicht wert lq_ila_a 1'] + an)
        ans_ende('ila_schiff', ['knoten lqa', 'text ' + m['start'], 'antwort ende | Wir fliegen hin. Jetzt. | schueler folgen; mission lqilaa', 'antwort start | Bald.'] + kn)
        weg.append('mission lqilaa | neben:Crew | alle | ila1 | braucht wert ila_k 2 > Ila hat dir zwei Geschichten erzaehlt (sprich an Bord mit ihr)')
    elif w == 'meister':
        nach('crew_meister_bord', 'antwort k1 |', ['antwort lqa | [Sein Auftrag] Ihr habt den zweiten Stuhl weggestellt. | braucht crew treue2; braucht nicht wert lq_meister_a 1'] + an)
        ans_ende('crew_meister_bord', ['knoten lqa', 'text ' + m['start'], 'antwort ende | Gehen wir, Meister. | crew story lqmeistera', 'antwort start | Bald.'] + kn)
        weg.append('mission lqmeistera | neben:Crew | alle | | braucht wert crew_meister_treue 2 > Meister Ordan vertraut dir (Treue 2, sprich an Bord mit ihm)')
    elif not selbst and w not in LEG:
        if s == 'a':
            nach('crew_%s_bord' % w, 'antwort k1 |', ['antwort lqa | [Sein Auftrag] Dich hat jemand angerufen. Wer war das? | braucht nicht wert lq_%s_a 1' % w if w != 'nima' else 'antwort lqa | [Ihr Auftrag] Dich hat jemand angerufen. Wer war das? | braucht nicht wert lq_nima_a 1'] + an)
            ans_ende('crew_%s_bord' % w, ['knoten lqa', 'text ' + m['start'], 'antwort ende | Dann fliegen wir hin. Beide. Jetzt. | crew story lq%sa' % w, 'antwort start | Bald. Versprochen.'] + kn)
            nach('crew_%s_bord' % w, 'antwort start | Dann fliegen wir hin. Beide.', ['antwort lqa | Dann fliegen wir hin. Beide. | braucht nicht wert lq_%s_a 1' % w])
            a = dd.index('\ndialog crew_%s_bord\n' % w); e = dd.index('\ndialog ', a + 5)
            dd = dd[:a] + dd[a:e].replace('antwort start | Dann fliegen wir hin. Beide.', 'antwort start | Dann besuchen wir ihn wieder. | braucht wert lq_%s_a 1' % w) + dd[e:]
            weg.append('mission lq%sa | neben:Crew | alle | | braucht crew da_%s > %s ist noch nicht in deiner Crew' % (w, w, NAMEN[w]))
        else:
            nach('crew_%s_bord' % w, 'antwort k1 |', ['antwort lqb | [%s zweiter Auftrag] Da ist noch etwas. | braucht wert lq_%s_a 1; braucht crew treue3; braucht nicht wert lq_%s_b 1' % ('Ihr' if w == 'nima' else 'Sein', w, w)] + an)
            ans_ende('crew_%s_bord' % w, ['knoten lqb', 'text ' + m['start'], 'antwort ende | Ich bin dabei. Jetzt. | crew story lq%sb' % w, 'antwort start | Bald. Versprochen.'] + kn)
            weg.append('mission lq%sb | neben:Crew | alle | lq%sa | braucht wert crew_%s_treue 3 > %s vertraut dir noch nicht genug (Treue 3)' % (w, w, w, NAMEN[w]))
    elif selbst:
        wo = {'bossk': 'Tatooine, Nar Shaddaa oder Ebene 1313', 'dengar': 'Raumhafen, Nar Shaddaa oder in einer Stadt', 'ig88': 'Coruscants Unterwelt, Nar Shaddaa oder Ebene 1313',
              'zuckuss': 'Raumhafen, Tatooine oder Nar Shaddaa', 'lom': 'Coruscant oben, Raumhafen oder in einer Stadt'}[w]
        weg.append('mission %s | neben:Kopfgeldjaeger | alle | | braucht wert lg_%s 1 > Er wartet: %s%s' % (k, w, wo, '' if LEG[w]['aeren'] == ['alle'] else ', nicht in den Klonkriegen'))
    else:
        weg.append('mission %s | neben:Kopfgeldjaeger | alle | lq%sa | braucht wert crew_%s_k 2 > %s hat dir zwei Geschichten erzaehlt (sprich an Bord mit ihm)' % (k, w, w, NAMEN[w]))

# ================= Die Legenden =================
VORHER = {'ig88': 'dengar', 'zuckuss': 'bossk', 'lom': 'bossk'}; gast = {}
for q in L:
    k, n = q['id'], q['n']; a, b = MI[k, 'a'], MI[k, 'b']
    for s, w, ruf, d in (('a', 'wenn lg_%s 0 0 bleibt' % k, q['ruf'], 'lg_%s_a' % k), ('b', 'wenn lg_%s 1 1 bleibt' % k, satz1(q['warte']), 'lg_%s_b' % k)):
        ens += ['prefab lg_%s_%s %s' % (k, s, q['art']), 'person %s beruehmt' % k, w]
        if k in VORHER: ens.append('nicht lq_%s_a 0' % VORHER[k])
        ens += ['figur %s %d 0 0 %s blick=spieler dialog=%s heisst=%s' % (q['t'], q['x'], q['pose'], d, n), 'ruf ' + ruf]
    ens.append('')
    for g in q['gast']:
        for e in q['aeren']: gast.setdefault((g, e), []).extend(['lg_%s_a' % k, 'lg_%s_b' % k])
    fr = q['fragen']; schluss = ['antwort auftrag | Was brauchst du?', 'antwort ende | Nicht heute.']
    dia += ['dialog lg_%s_a' % k, 'knoten start', 'text ' + q['begeg']] + ['anrede %s | %s' % z for z in q['begegr'].items()] + ['antwort f%d | %s' % (i, f[0]) for i, f in enumerate(fr)] + schluss
    for i, f in enumerate(fr): dia += ['knoten f%d' % i, 'text ' + f[1]] + ['antwort f%d | %s' % (j, g[0]) for j, g in enumerate(fr) if j != i] + schluss
    dia += ['knoten auftrag', 'text ' + q['bitte'], 'antwort ende | [Aufbrechen] Jetzt gleich. | wert lg_%s =1; mission lq%sa' % (k, k), 'antwort ende | [Annehmen] Ich komme nach. | wert lg_%s =1' % k, 'antwort ende | Such dir jemand anderen.', '',
            'dialog lg_%s_b' % k, 'knoten start', 'text ' + q['warte'], 'antwort ende | [Aufbrechen] Dann los. | mission lq%sa' % k, 'antwort ende | Bald.', '']
    # ---- unterwegs
    gem = lambda: ['knoten reden', 'text ' + q['reden'], 'antwort gut | %s | crew treue 1' % q['gut'][0], 'antwort schlecht | %s | crew treue -2' % q['schlecht'][0], 'antwort start | Schon gut.',
           'knoten gut', 'text ' + q['gut'][1], 'antwort ende | Weiter.', 'knoten schlecht', 'text ' + q['schlecht'][1], 'antwort ende | Weiter.',
           'knoten uebt', 'text ' + q['uebt'], 'antwort ende | Los. Es stirbt niemand. | gefolge uebt', 'antwort start | Nein, doch nicht.']
    dia += ['dialog crew_' + k, 'knoten start'] + ['zufall ' + z for z in q['gehen']] + ['antwort mit | Weiter, komm. | braucht crew wartet', 'antwort warte | Warte hier. | braucht crew folgt',
            'antwort gefab | [Gefangener] Nimm den Festgenommenen mit aufs Schiff. Ich warte noch hier. | braucht gefangener geht', 'antwort bordg | Geh zurueck an Bord.', 'antwort reden | Kurz unter uns. | braucht crew laune',
            'antwort uebt | [Uebung] Uebt miteinander. | braucht gefolge uebt', 'antwort befehle | [Befehle] An alle, die bei mir sind.', 'antwort ende | Weitergehen.',
            'knoten mit', 'text ' + q['mit'], 'antwort ende | Los. | crew folgen', 'knoten warte', 'text ' + q['warte_'], 'antwort ende | Bis gleich. | crew hier', 'knoten bordg', 'text ' + q['bordg'], 'antwort ende | Gut. | crew bord'] + gem() + [
            'knoten befehle', 'text ' + q['befehle'], 'antwort ende | Alle mir nach. | dienst trupp folgen', 'antwort ende | Alle hier halten. | dienst trupp halten', 'antwort ende | Angriff auf das, was ich ansehe. | dienst trupp angriff',
            'antwort ende | Tuer sprengen, die ich ansehe. | dienst trupp tuer', 'antwort start | Zurueck.', 'knoten gefab', 'text ' + q['gefab'], 'antwort ende | Und lass ihn ganz. | gefangener abfuehren', '']
    # ---- an Bord
    an, kn = [], []
    for m in (a, b): x, y = abend(m); an += x; kn += y
    K = q['k']; e = q['eigena']; w = e[1]; geld = 'braucht credits 200; ' if w == 'wette' else ''
    frei = 'braucht nicht crew wette' if w == 'wette' else 'braucht crew heute_' + w
    d = ['dialog crew_%s_bord' % k, 'knoten start'] + ['zufall ' + z for z in q['bord']] + an
    d += ['antwort story | [Sein Auftrag] %s | braucht wert crew_%s_k 2; braucht crew treue3; braucht nicht wert crew_%s_story 1' % (q['fragb'], k, k)]
    for i in range(4):
        d.append('antwort k%d | [Geschichte] %s | braucht crew abend; ' % (i + 1, K[i][0]) + ('braucht crew treue%d; ' % (i + 1) if i < 3 else 'braucht wert crew_%s_story 1; ' % k) + ('braucht wert crew_%s_k %d; ' % (k, i) if i else '') + 'braucht nicht wert crew_%s_k %d' % (k, i + 1))
    d += ['antwort eigen | %s | %s' % (q['eigenq'], frei), 'antwort eigenv | %s | %s' % (q['eigenq'], frei.replace('braucht nicht', 'braucht').replace('braucht crew heute', 'braucht nicht crew heute') if w != 'wette' else 'braucht crew wette'),
          'antwort mentor | %s | braucht wert mentor_%s 1' % (q['mentorq'], k), 'antwort mit | Komm mit. | braucht crew nichtmit; braucht crew platz', 'antwort voll | Komm mit. | braucht crew nichtmit; braucht nicht crew platz', 'antwort ende | Bleib diesmal an Bord. | braucht crew mit; crew bord',
          'antwort rolle | %s, was bin ich fuer dich?' % n, 'antwort erinnern | Erzaehl noch einmal von frueher. | braucht wert crew_%s_k 1' % k, 'antwort reden | Kurz unter uns. | braucht crew laune', 'antwort spiel | [Spielen] Setz dich an den Tisch.',
          'antwort uebt | [Uebung] Uebt miteinander. | braucht gefolge uebt', 'antwort ende | Bis spaeter.']
    d += ['knoten mit', 'text ' + q['mit'], 'antwort ende | Los. | crew mit', 'knoten voll', 'text Drei sind schon bei dir. Schick erst einen von ihnen an Bord.', 'antwort start | Gut.'] + gem() + kn
    d += ['knoten story', 'text ' + b['start'], 'antwort ende | Ich bin dabei. Jetzt. | crew story lq%sb' % k, 'antwort start | Noch nicht. Bald.']
    for pre, kb in (('k', 1), ('r', 0)):
        for i, z in enumerate(K[:4 if kb else 3], 1):
            d += ['knoten %s%d' % (pre, i), 'text ' + z[1], 'antwort %s%db | %s' % (pre, i, z[2]), 'knoten %s%db' % (pre, i), 'text ' + z[3]]
            d += ['antwort start | Danke, dass du es mir sagst. | crew kapitel %d' % i, 'antwort start | Nicken. | crew kapitel %d' % i] if kb else ['antwort erinnern | Ich weiss es noch.']
    d += ['knoten erinnern', 'text Wovon?'] + ['antwort r%d | %s | braucht wert crew_%s_k %d' % (i, K[i - 1][0], k, i) for i in (1, 2, 3)] + ['antwort start | Ein andermal.']
    d += ['knoten rolle', 'text ' + q['rolle']['jaeger']] + ['anrede %s | %s' % z for z in q['rolle'].items()] + ['antwort start | Gut zu wissen.', 'antwort start | Das freut mich. | crew treue 1; einmal']
    d += ['knoten eigen', 'text ' + q['eigen'], 'antwort eigen1 | %s%s' % (e[0], ' | ' + geld + 'crew eigen ' + w if 1 else '')]
    if 'eigenz' in q: d.append('antwort eigen2 | %s | crew eigen %s; crew treue 1' % q['eigenz'][:2])
    d += ['antwort start | Heute nicht.', 'knoten eigen1', 'text ' + e[2], 'antwort ende | Bis spaeter.'] + (['knoten eigen2', 'text ' + q['eigenz'][2], 'antwort ende | Du bist ein Kuenstler.'] if 'eigenz' in q else [])
    d += ['knoten eigenv', 'text ' + q['eigenv'], 'antwort start | Schade.' if w != 'wette' else 'antwort start | Ich stehe noch.', 'knoten mentor', 'text ' + q['mentor'], 'antwort start | Danke. Fuer alles.']
    d += ['knoten spiel', 'text Der Holotisch summt. Daneben liegt ein Stapel Karten, an den Ecken schon weich. Was darf es sein?', 'antwort ende | Dejarik. | dejarik ' + k, 'antwort start | Sabacc. | laden sabaccgegen ' + k, 'antwort start | Lieber doch nicht.']
    for t, (x, y, z) in TAT[k].items(): d += ['knoten tat_' + t, 'text ' + x, 'antwort tz%s | %s' % (t[:3], y), 'antwort start | Etwas anderes.', 'knoten tz' + t[:3], 'text ' + z, 'antwort start | Gut. | crew treue 1; einmal']
    dia += d + ['', 'dialog crew_%s_weg' % k, 'knoten start', 'text ' + q['weg'], 'antwort ende | %s | crew bleibt' % q['wega'], 'antwort ende | %s | crew geht' % q['wegg'], '',
                'dialog crew_%s_aus' % k, 'knoten start', 'text ' + q['aus'], 'antwort hoer | Ich hoere zu.', 'antwort ende | Es wird besser. Mein Wort. | gefolge wort', 'antwort ende | Damit musst du leben. | gefolge aussprache -2',
                'knoten hoer', 'text ' + q['aush'], 'antwort ende | Du hast recht. Danke, dass du es sagst. | gefolge aussprache 3', 'antwort ende | Ich mache es gut. Mein Wort. | gefolge wort', '',
                'dialog crew_%s_fort' % k, 'knoten start', 'text ' + q['fort'], 'antwort ende | Deine Koje ist noch frei. | gefolge zurueck', 'antwort ende | Schoen, dass es dir gut geht. | gefolge fuerimmer', 'antwort ende | Noch nicht.', '']
    HOLT[k] = (q['holt'], q['holta'], q['holtn']); WUND[k] = (q['wund'], q['wundb'], q['wunds'])
    # ---- Kleinkram
    for an_, z in q['crew'].items(): crew += ['%s %s | %s' % (k, an_, t) for t in z]
    begl += ['steckbrief %s | %s' % (k, q['brief']), 'lehrer %s %s %s | %s | %s' % (k, a['karte'], q['t'], n, q['platz'])] + ['lehre %s %s 0 %d | %s | %s' % (k, x[0], x[1], x[2], x[3]) for x in q['lehre']]
    begl += ['rede ' + z for z in REDE[k]] + ['urteil %s %s' % (k, z) for z in URTEIL[k]] + ['']
    gruss += ['kurz gruss %s alle alle | %s' % (k, z) for z in q['gruss']] + ['kurz abschied %s alle alle | %s' % (k, z) for z in q['ab']]
    ged += ['gedanke dialog dialog:crew_%s alle | %s' % (k, q['denkt'][0])] + ['gedanke passiv crew:%s alle | %s' % (k, z) for z in q['denkt']] + ['gedanke auge crew:%s alle | %s' % (k, q['auge']), 'gedanke fratze crew:%s alle | %s' % (k, q['fratze'])]
    lad += ['satz sab_%s_%s %s' % (k, x, y) for x, y in zip(('hallo', 'gut', 'schlecht'), q['sab'])] + ['satz dej_%s_name %s' % (k, n)] + ['satz dej_%s_%s "%s"' % (k, x, y) for x, y in zip(('start', 'gut', 'schlecht', 'sieg', 'nieder'), q['dej'])]
lad += ['satz feil_crew_lom 4-LOM bewundert die Ware, dann den Haendler, dann dessen Ring. Der Haendler wird rot und sehr guenstig.', 'satz feil_crew_bossk Bossk atmet ein. Der Haendler rechnet noch einmal nach. Er hat sich vertan, sagt er.']
for (g, e), l in sorted(gast.items()): ens.append('weltgast %s %s %s' % (g, e, ' '.join(l)))

# ================= Abholen, Krankenbucht, Streit, Chronik =================
for k, (t, ja, nein) in HOLT.items(): dia += ['dialog crew_%s_holt' % k, 'knoten start', 'text ' + t, 'antwort ende | [An Bord] %s | crew eigen kommt; film reise yt2000e' % ja, 'antwort ende | %s | crew eigen spaeter' % nein, '']
for k, (t, bc, si) in WUND.items():
    dia += ['dialog crew_%s_wund' % k, 'knoten start', 'text ' + t, 'antwort bacta | [Bacta] Nimm einen von meinen. | braucht crew bacta; crew eigen bacta', 'antwort sitz | Ich setze mich zu dir. | braucht crew heute_sitzen; crew eigen sitzen', 'antwort ende | Ruh dich aus.',
            'knoten bacta', 'text ' + bc, 'antwort ende | Gern.', 'knoten sitz', 'text ' + si, 'antwort bacta | [Bacta] Nimm einen von meinen. | braucht crew bacta; crew eigen bacta', 'antwort ende | Schlaf jetzt.', '']
for i, (a, b, s, a1, a2, b1, b2, c1, c2) in STREIT.items():
    dia += ['dialog streit_%d' % i, 'knoten start', 'text ' + s, 'antwort a | ' + a1, 'antwort b | ' + b1, 'antwort beide | ' + c1, 'antwort ende | Macht das unter euch aus. | gefolge streit keiner']
    for x, y in (('a', a2), ('b', b2), ('beide', c2)): dia += ['knoten ' + x, 'text ' + y, 'antwort ende | Gut. | gefolge streit ' + x]
    dia.append('')
rl = lambda ids: ['antwort start | [%s an Bord rufen] | braucht crew fort_%s; crew eigen ruf_%s' % (NAMEN[k], k, k) for k in ids if k not in ('ila',)]
dia += ['dialog crew_chronik', 'knoten start', 'text Die Chronik an Bord. $lg_zahlen', 'antwort alt | Die alte Crew', 'antwort neu | Die Legenden', 'antwort ruf | [Rufen] Wer soll heute an Bord sein?', 'antwort ende | Weitergehen.',
        'knoten ruf', 'text Nicht alle schlafen jede Nacht hier. Wen rufst du?'] + rl(['bx', 'jarek', 'schuss', 'zamba', 'nima'] + IDS) + ['antwort start | Zurueck.']
def seiten(kn, ids):
    global dia
    dia += ['knoten ' + kn, 'text Jemand schreibt hier mit. Jede Handschrift ist anders, und jemand hat eine Kugel gemalt.']
    for k in ids:
        for m in [MI[x] for x in ((k, 'a'), (k, 'b')) if x in MI]: dia.append('antwort c_%s%s | [%s] %s | braucht wert lq_%s_%s 1' % (k, m['s'], NAMEN[k], m['titel'], k, m['s']))
    dia.append('antwort start | Zurueck.')
    for k in ids:
        for m in [MI[x] for x in ((k, 'a'), (k, 'b')) if x in MI]: dia += ['knoten c_%s%s' % (k, m['s']), 'text ' + m['chronik'], 'antwort %s | Zurueck.' % kn]
seiten('alt', CHRONIK_ALT); seiten('neu', CHRONIK_NEU)
dia += ['', 'dialog crew_bucht', 'knoten start', 'text Die Krankenbucht. $lg_wund', 'antwort ende | [Verbinden] Kurz selbst hinsetzen. | braucht crew wunde; crew eigen heilen', 'antwort ende | Weitergehen.', '']

# ================= Holonetz =================
E = 'einfuegen holo_droide start '
hol = [E + 'knoten cr_neu', E + 'text Version %s, Crew und Kopfgeldjaeger. Eins, Bossk und Dengar laufen frei herum, zum Beispiel auf Nar Shaddaa, und wollen etwas von dir. Zwei, jeder aus deiner Crew hat einen eigenen Auftrag, sprich an Bord mit ihnen. Drei, an Bord haengt jetzt eine Chronik, und wer schwer verletzt war, liegt in der Krankenbucht.' % V,
       E + 'antwort cr_wer | [Legenden] Wo finde ich sie?', E + 'antwort cr_perk | [Mentoren] Was haben sie mir beigebracht? | ' + 'braucht crew mentorda', E + 'antwort ende | [An Bord] Zu meinem Schiff | braucht nicht karte yt2000e; film reise yt2000e',
       E + 'antwort m_neu | [Version 2.82] Sieben neue Machtkraefte', E + 'antwort start | Zurueck.',
       E + 'knoten cr_wer', E + 'text Fuenf Kopfgeldjaeger, hoechstens einer je Besuch. Bossk und Dengar zu jeder Zeit, die anderen drei erst nach den Klonkriegen: IG-88 kommt nach Dengar, Zuckuss und 4-LOM kommen nach Bossk. Wer dich kennt, steht im Auftragsbuch unter Kopfgeldjaeger.']
for q in L:
    hol.append(E + 'antwort ende | [Hinfliegen] %s, %s | braucht wert lg_%s 1; braucht nicht wert lq_%s_a 1; mission lq%sa' % (q['n'], MI[q['id'], 'a']['titel'], q['id'], q['id'], q['id']))
hol += [E + 'antwort ende | [Hinfliegen] Nar Shaddaa, Strassen | braucht nicht karte ffa_ns_streets; film reise ffa_ns_streets', E + 'antwort cr_neu | Zurueck.', E + 'knoten cr_perk', E + 'text Was ein Mentor dir beibringt, bleibt. Waehl einen Namen.']
hol += [E + 'antwort cr_p%s | %s | braucht wert mentor_%s 1' % (q['id'], q['n'], q['id']) for q in L] + [E + 'antwort cr_neu | Zurueck.']
for q in L: hol += [E + 'knoten cr_p' + q['id'], E + 'text %s: %s.' % (q['n'], q['perk']), E + 'antwort cr_perk | Zurueck.']
hol += [E.replace('start ', 'start ') + 'antwort crewwahl | $bg_cw%s | braucht gefolge cw%s; gefolge cw %s' % (x, x, x) for x in ()]

a = 'antwort m_neu | [Neu in dieser Version] Sieben neue Machtkraefte'; assert dd.count(a) == 1
dd = dd.replace(a, 'antwort cr_neu | [Neu in dieser Version] Crew und Kopfgeldjaeger')
a = E + 'antwort crewwahl | $bg_cw7 | braucht gefolge cw7; gefolge cw 7\n'; assert dd.count(a) == 1
dd = dd.replace(a, a + ''.join(E + 'antwort crewwahl | $bg_cw%s | braucht gefolge cw%s; gefolge cw %s\n' % (x, x, x) for x in '89abcd'))
dd = dd.rstrip('\n') + '\n\n# ==================== v%s Crew und Kopfgeldjaeger (erzeugt: wip/v286/tools/crew.py) ====================\n' % V + '\n'.join(dia) + '\n' + lies('dialoge_duelle.txt') + '\n' + '\n'.join(hol) + '\n'
for z in ('\n'.join(dia + hol) + lies('dialoge_duelle.txt')).split('\n'):
    assert len(z) < 510, (len(z), z); z.encode('ascii')
    if z.split(' ')[0] in ('text', 'zufall', 'anrede', 'antwort'): assert '(' not in z, z
for z in sze: assert len(z) < 318, (len(z), z)
for z in ens: assert not z.startswith('ruf') or len(z) <= 122, z
os.makedirs(ziel, exist_ok=True)
S = lambda n, t: open('%s/%s' % (ziel, n), 'w', encoding='latin-1', newline='').write(t)
D = lambda n, t: S(n, A(n).rstrip('\n') + '\n\n# ---- v%s Crew und Kopfgeldjaeger (wip/v286)\n' % V + t.rstrip('\n') + '\n')
S('dialoge_dienste.txt', dd); S('quests_legenden.txt', '# v%s Auftraege der Crew und der Kopfgeldjaeger (erzeugt: wip/v286/tools/crew.py). SPOILER\n' % V + '\n'.join(que) + '\n')
D('szenen.txt', lies('szenen_duelle_film.txt') + '\n' + '\n'.join(sze)); D('druck.txt', '\n'.join(dru)); D('wege.txt', '\n'.join(weg)); D('ensembles_galaxis.txt', lies('szenen_duelle.txt') + '\n' + '\n'.join(ens))
D('crew.txt', '\n'.join(crew)); D('begleiter.txt', '\n'.join(begl)); D('grussworte.txt', '\n'.join(gruss)); D('gedanken.txt', '\n'.join(ged)); D('laden.txt', '\n'.join(lad))
t = A('netz.txt'); assert len(re.findall(r'(?m)^neu ', t)) == 1
t = re.sub(r'(?m)^neu .*$', 'neu %s | ^3NEU IN %s:^7 Bossk und Dengar sind unterwegs, und deine Crew hat eigene Auftraege. Mehr im Holonetz: [Neu in dieser Version].' % (V, V), t)
S('netz.txt', t.rstrip('\n') + '\n' + lies('netz_crew.txt'))
print('Auftraege %d, Legenden %d, Dialogzeilen %d, Szenenzeilen %d' % (len(M), len(L), len(dia), len(sze)))
