#!/usr/bin/env python3
# v2.82: aus quelle/ -> openworld-Dateien. Aufruf: galaxis.py QUELLORDNER(openworld alt) ZIELORDNER
import sys, os, re
H = os.path.dirname(os.path.abspath(__file__)); Q = H + '/../quelle/'; sys.path.insert(0, Q)
from personen2 import P
from geruechte import NETZ
alt, ziel = sys.argv[1], sys.argv[2]
lies = lambda n: open(Q + n, encoding='ascii').read()
ens, dia, sze, dru, que, weg, loh, netz = [], [], [], [], [], [], [], []

def satz1(t, n=112):
    aus = ''
    for s in re.findall(r'[^.!?]+[.!?]+\s*', t):
        if len(aus + s) > n: break
        aus += s
    return aus.strip()

AERA = ['klon', 'order66', 'imperium']
gast = {}
for q in P:
    k, n = q['k'], q['n']
    x = q['x']
    aeren = q['a']
    promi = ' beruehmt' if q.get('promi') else ''
    for s, w, ruf in (('a', 'wenn bk_%s 0 0 bleibt', q['ruf'][0]), ('b', 'wenn bk_%s 1 1 bleibt', None),
                      ('c', 'wenn bk_%s 2 2 bleibt', satz1(q['danach'])), ('d', 'wenn bk_%s 3 2 bleibt', satz1(q['verrat']))):
        ens.append('prefab gx_%s_%s %s' % (k, s, q['art']))
        ens.append('person %s%s' % (k, promi))
        if q.get('zeit'): ens.append('zeit ' + q['zeit'])
        ens.append(w % k)
        ens.append('figur %s %d 0 0 %s blick=spieler dialog=gx_%s_%s heisst=%s' % (q['t'], x, q['pose'], k, s, n))
        if q.get('extra'): ens.append(q['extra'])
        if ruf: ens.append('ruf ' + ruf)
    ens.append('')
    for a in aeren:
        for g in q['g']:
            gast.setdefault((g, a), []).extend('gx_%s_%s' % (k, s) for s in 'abcd')
    # ---- Gespraeche
    d = ['dialog gx_%s_a' % k, 'knoten start', 'text ' + q['start']]
    d += ['anrede %s | %s' % z for z in q.get('anrede', {}).items()]
    fr = q['fragen']
    schluss = ['antwort auftrag | Was brauchst du von mir?', 'antwort ende | Ein anderes Mal.']
    d += ['antwort f%d | %s' % (i, f[0]) for i, f in enumerate(fr)] + schluss
    for i, f in enumerate(fr):
        d += ['knoten f%d' % i, 'text ' + f[1]] + ['antwort f%d | %s' % (j, g[0]) for j, g in enumerate(fr) if j != i] + schluss
    d += ['knoten auftrag', 'text ' + q['auftrag'], 'antwort ende | [Aufbrechen] Jetzt gleich. | wert bk_%s =1; mission gx%s' % (k, k),
          'antwort ende | [Annehmen] Ich komme nach. | wert bk_%s =1' % k, 'antwort ende | Nicht mein Krieg.', '']
    d += ['dialog gx_%s_b' % k, 'knoten start', 'text ' + q['warte'], 'antwort ende | [Aufbrechen] Dann los. | mission gx%s' % k, 'antwort ende | Bald.', '']
    d += ['dialog gx_%s_c' % k, 'knoten start', 'text ' + q['danach'], 'antwort frage | ' + q['danach_f'][0], 'antwort hoeren | Was erzaehlt man sich?',
          'antwort ende | Bis zum naechsten Mal.', 'knoten frage', 'text ' + q['danach_f'][1], 'antwort hoeren | Was erzaehlt man sich?', 'antwort ende | Pass auf dich auf.',
          'knoten hoeren', 'text $netz', 'antwort ende | Gut zu wissen.', '']
    d += ['dialog gx_%s_d' % k, 'knoten start', 'text ' + q['verrat'], 'antwort ende | Weitergehen.', '']
    w = 'gxw_' + k
    d += ['dialog figur gxf_' + k, 'knoten start', 'text ' + q['frage']]
    for i, (a, e, z, c, l, t) in enumerate(q['wahl']):
        d.append('antwort ende | %s | wert %s =%d; quest rm_gx%s 2' % (a, w, i + 1, k))
    d += ['knoten ziel1', 'text ' + q['frage']] + d[-len(q['wahl']):] + ['']
    dia += d
    # ---- Auftrag
    aera = 'eigene' if aeren == ['alle'] or len(aeren) > 1 else {'klon': 'klonkriege'}.get(aeren[0], aeren[0])
    que += ['quest rm_gx' + k, 'titel ' + q['titel'], 'mission gx%s %s' % (k, q['karte']), 'missionsaera ' + aera,
            'figur gxf_%s %s %s wache keine ab 1 bis 2 einzig heisst %s' % (k, q['t'], q['karte'], n)]
    if k == 'maul': que.append('figur gxf_savage md_savage_opress|md_savage|~savage_opress %s wache keine ab 1 bis 2 einzig nahe gxf_maul heisst Savage Opress' % q['karte'])
    que += ['szene 1 sz_gx%s_intro %s' % (k, q['karte']), 'ziel 1 rede gxf_%s | Hilf %s. Danach will %s mit dir reden.' % (k, n, n),
            'szene 2 sz_gx%s_epilog %s' % (k, q['karte']), 'ziel 2 text | Der Rueckweg.']
    for e in ('hell', 'neutral', 'dunkel'):
        z = [y for y in q['wahl'] if y[1] == e]
        assert len(z) == 1, (k, e)
        que.append('ende %s | %s | %s; wert bk_%s =%d%s' % (e, z[0][5], z[0][3], k, z[0][2], '' if e == 'dunkel' else '; credits +300; item bacta 1'))
    que.append('')
    # ---- Szenen
    sze += ['szene sz_gx%s_intro' % k, 'blende schwarz 0.5', 'kamera spieler hoch', 'blende auf 1.2']
    for i, (wer, t) in enumerate(q['intro']):
        if i == 1: sze.append('kamera spieler nah')
        sze.append('sag spieler als %s | %s' % (wer, t))
    sze += ['kamera spieler fahrt 4', 'titel ^3%s:^7 Folge der Markierung.' % q['titel'].upper(), 'ende', '']
    sze += ['szene sz_gx%s_ziel' % k, 'blende schwarz 0.4', 'kamera gxf_%s totale' % k, 'blende auf 0.8', 'warte 1.4', 'kamera gxf_%s nah' % k,
            'titel ^3%s:^7 Sprich mit %s.' % (q['titel'].upper(), n), 'ende', '']
    sze += ['szene sz_gx%s_epilog' % k, 'blende schwarz 0.5', 'kamera gxf_%s nah' % k, 'blende auf 0.8']
    sze += ['nur wert %s %d | sag gxf_%s als %s | %s' % (w, i + 1, k, n, y[4]) for i, y in enumerate(q['wahl'])]
    sze += ['kamera spieler fahrt 4', 'blende schwarz 1.5']
    sze += ['nur wert %s %d | befehl quest rm_gx%s ende %s' % (w, i + 1, k, y[1]) for i, y in enumerate(q['wahl'])]
    sze += ['blende auf 1', 'ende', '']
    # ---- Kampf
    dru += ['druck rm_gx%s 1 0 %s | %s | %s | %s | sz_gx%s_ziel' % (k, q['karte'], q['titel'], q['feinde'], q['seite'], k)]
    if q.get('freund'): dru.append('freund | %s | %s | %s' % (q['t'].replace('|', ','), n, q['freund']))
    dru += [q['takte'], '']
    weg.append('mission gx%s | neben:Bekannte | alle | | braucht wert bk_%s 1 > Triff %s unterwegs' % (k, k, n if False else 'das bekannte Gesicht'))
    loh.append('lohn rm_gx%s %s' % (k, q['lohn']))
    # ---- Geruechte
    hier, gut, hart, kennt = NETZ[k]
    netz += ['netz braucht gx gast %s; braucht nicht wert bk_%s 2 | - | %s' % (k, k, hier),
             'netz braucht wert bk_%s 2; braucht nicht wert bk_%s 3 | - | %s' % (k, k, gut),
             'netz braucht wert bk_%s 3 | - | %s' % (k, hart),
             'netz braucht wert bk_%s 1%s | - | %s' % (k, '; braucht aera klonkriege' if aeren == ['klon'] else '', kennt)]

for (g, a), l in sorted(gast.items()):
    for i in range(0, len(l), 12): ens.append('weltgast %s %s %s' % (g, a, ' '.join(l[i:i + 12])))
ens_t = lies('ensembles_szenen.txt') + '\n# ================= Personen, die man wiedertrifft =================\n' + '\n'.join(ens) + '\n'

dia_t = '\n# ==================== v2.82 Lebendige Galaxis: Personen ====================\n' + '\n'.join(dia) + '\n' + lies('dialoge_szenen.txt') + '\n' + lies('dialoge_zusatz.txt')
netz_t = lies('netz_welt.txt') + '\n'.join(netz) + '\n'
que_t = '# v2.82 Lebendige Galaxis: Nebenauftraege der Bekannten (erzeugt von wip/v284/tools/galaxis.py). SPOILER\n' + '\n'.join(que) + '\n' + lies('quests_spuren2.txt')

for z in netz_t.split('\n'):
    if z.startswith('netz '): assert len(z.split(' | ')) == 3 and len(z.split(' | ')[2]) <= 105, (len(z.split(' | ')[-1]), z)
for z in ens_t.split('\n'):
    if z.startswith('ruf '): assert len(z) <= 122, z
    assert len(z) < 500, z
for z in dia_t.split('\n'): assert len(z) < 510, (len(z), z)
os.makedirs(ziel, exist_ok=True)
schreib = lambda n, t: open('%s/%s' % (ziel, n), 'w', encoding='latin-1', newline='').write(t)
schreib('ensembles_galaxis.txt', ens_t); schreib('netz.txt', netz_t); schreib('quests_galaxis.txt', que_t)
def dazu(n, t):
    s = open('%s/%s' % (alt, n), encoding='latin-1', newline='').read()
    if n == 'dialoge_dienste.txt':
        for a, b in ERSATZ: assert s.count(a) >= 1, a; s = s.replace(a, b)
    nl = '\r\n' if s.count('\r\n') > s.count('\n') / 2 else '\n'
    schreib(n, s.rstrip('\r\n') + nl + t.replace('\n', nl))
ERSATZ = []
exec(lies('ersatz.py'))
dazu('dialoge_dienste.txt', dia_t); dazu('szenen.txt', '\n' + lies('szenen_welt.txt') + '\n# ---- Personen\n' + '\n'.join(sze) + '\n')
dazu('druck.txt', '\n# ============================================================================ v2.82 Bekannte\n' + '\n'.join(dru) + '\n')
dazu('wege.txt', '\n# ---- v2.82 Nebenauftraege der Bekannten\n' + '\n'.join(weg) + '\n'); dazu('lohn.txt', '\n# ---- v2.82\n' + '\n'.join(loh) + '\n')
print('Personen %d, Szenen %d, Geruechte %d, weltgast max %d' % (len(P), ens_t.count('\nprefab g') - 4 * len(P), netz_t.count('netz '), max(len(v) for v in gast.values())))
