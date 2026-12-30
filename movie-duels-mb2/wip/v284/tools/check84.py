#!/usr/bin/env python3
# v2.82: haengt alles zusammen? check84.py ORDNER(openworld)
import sys, os, re, glob
O = sys.argv[1]; F = []; f = F.append
L = lambda n: open(O + '/' + n, encoding='latin-1').read().replace('\r', '').split('\n')
modelle = set(x.strip().lower() for x in open('/tmp/modelle.txt', encoding='latin-1')) if os.path.exists('/tmp/modelle.txt') else set()
dia, kn = set(), {}
for d in glob.glob(O + '/dialoge*.txt') + glob.glob('/mnt/project-files/spieldateien/openworld/dialoge.txt'):
    cur = None
    for z in open(d, encoding='latin-1'):
        w = z.split()
        if len(w) > 1 and w[0] == 'dialog': cur = ' '.join(w[1:3]) if w[1] == 'figur' and len(w) > 2 else w[1]; dia.add(cur); kn.setdefault(cur, {})
        elif cur and len(w) > 1 and w[0] == 'knoten': k = w[1]; kn[cur][k] = 0
        elif cur and w and w[0] == 'antwort' and kn[cur]: kn[cur][k] += 1; f('Ziel ohne Knoten: %s -> %s' % (cur, w[1])) if 0 else None
sz = {}
for z in L('szenen.txt'):
    w = z.split()
    if len(w) > 1 and w[0] == 'szene':
        if w[1] in sz: f('Szene doppelt ' + w[1])
        sz[w[1]] = 1
pre, cur, grp, film = {}, None, {}, {}
for n in ('ensembles.txt', 'ensembles_laden.txt', 'ensembles_theken.txt', 'ensembles_welt.txt', 'ensembles_galaxis.txt'):
    for z in L(n):
        w = z.split()
        if not w or w[0][0] == '#': continue
        if w[0] == 'prefab':
            if w[1] in pre: f('prefab doppelt ' + w[1])
            cur = w[1]; pre[cur] = dict(fig=0, datei=n, person=None, wenn=None)
        elif w[0] == 'figur':
            pre[cur]['fig'] += 1
            m = re.search(r'\bdialog=(\S+)', z); g = re.search(r'\bdanach=(\S+)', z)
            for x in (m, g):
                if x and x.group(1) not in dia: f('%s: Dialog fehlt %s' % (cur, x.group(1)))
            if 'heisst=' not in z: f('ohne Namen: ' + z)
        elif w[0] == 'person': pre[cur]['person'] = w[1]
        elif w[0] == 'wenn': pre[cur]['wenn'] = w
        elif w[0] == 'film' and w[1] not in sz: f('Film fehlt ' + w[1])
        elif w[0] in ('weltfolge', 'weltfilm', 'weltgast'): grp.setdefault((w[0], w[1], w[2]), []).extend(w[3:])
        elif w[0] == 'weltleise': grp.setdefault((w[0], w[1], w[2]), []).extend(w[4:])
for k, l in grp.items():
    for p in l:
        if p not in pre: f('%s kennt %s nicht' % (' '.join(k), p))
    if k[0] == 'weltgast':
        for p in l:
            if p in pre and (not pre[p]['person'] or 'bleibt' not in (pre[p]['wenn'] or [])): f('Gast ohne person/bleibt ' + p)
drin = {p for l in grp.values() for p in l}
for p, v in pre.items():
    if v['datei'] == 'ensembles_galaxis.txt' and p not in drin: f('nie benutzt: ' + p)
# Dialoge dieser Lieferung: Ziele, Laengen, Klammern
cur = None; ziele = []
for i, z in enumerate(L('dialoge_dienste.txt'), 1):
    w = z.split()
    if len(w) > 1 and w[0] == 'dialog': cur = ' '.join(w[1:3]) if w[1] == 'figur' and len(w) > 2 else w[1]
    if not cur or not (cur.startswith('gx_') or re.match(r'figur (gxf_|sp_g[ir])', cur)) or z.startswith('einfuegen'): continue
    if len(z) > 505: f('zu lang Zeile %d' % i)
    if w and w[0] == 'antwort' and w[1] != 'ende' and w[1] not in kn[cur]: f('%s: Knoten fehlt %s' % (cur, w[1]))
    if w and w[0] in ('text', 'zufall', 'anrede') and re.search(r'\([^)]*\)', z): f('Klammer im Text: ' + z[:90])
for d, k in kn.items():
    if d.startswith('gx_') or d.startswith('figur gxf_'):
        for n, a in k.items():
            if not a: f('%s/%s ohne Antwort' % (d, n))
# jeder ws folge-Wert hat eine Szene
fol = set(re.findall(r'ws folge (g[cir]o?\d) (\d)', '\n'.join(L('dialoge_dienste.txt'))))
wen = {(v['wenn'][1], v['wenn'][2]) for v in pre.values() if v['wenn']}
for k, n in sorted(fol):
    if (k, n) not in wen: print('Hinweis: %s = %s ohne Wiedersehen' % (k, n))
print('Galaxis: %d Szenen, %d Gaeste, %d Fehler' % (sum(v['datei'] == 'ensembles_galaxis.txt' for v in pre.values()), sum(bool(v['person']) for v in pre.values()) // 4, len(F)))
for x in F[:40]: print('  !!', x)
sys.exit(bool(F))
