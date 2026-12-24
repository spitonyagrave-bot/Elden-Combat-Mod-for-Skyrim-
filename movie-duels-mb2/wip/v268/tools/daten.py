# v2.68: haengt die neuen Texte an die Dateien des Vorgaengers. daten.py QUELLE(openworld) ZIEL(openworld)
#   dialoge.txt: "@in DIALOG KNOTEN" + antwort-Zeilen = vor die letzte Antwort dieses Knotens, "@an DIALOG" + Knoten = ans Ende des Dialogs
import os, sys, re, shutil
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True)
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
zeilen = rd(f'{Q}/dialoge_dienste.txt').split('\n')
rein, an, frei, ziel = [], [], [], None
teile = sorted(f for f in os.listdir(D + '/daten') if f.startswith('dialoge') and f.endswith('.txt'))
for f in teile:
    ziel = None
    for z in rd(f'{D}/daten/{f}').split('\n'):
        w = z.split()
        if w and w[0] == '@in': ziel = []; rein.append((w[1], w[2], ziel)); continue
        if w and w[0] == '@an': ziel = []; an.append((w[1], ziel)); continue
        if z.startswith(('dialog ', '#', 'ersetzen', 'einfuegen')): ziel = None
        (frei if ziel is None else ziel).append(z) if z.strip() or ziel is None else None
def bereich(name):
    a = next((i for i, z in enumerate(zeilen) if z.split()[:2] == ['dialog', name]), None)
    assert a is not None, 'Dialog fehlt: ' + name
    e = a + 1
    while e < len(zeilen) and not re.match(r'(dialog|einfuegen|ersetzen|#)', zeilen[e]): e += 1
    while not zeilen[e - 1].strip(): e -= 1
    return a, e
for name, knoten, neu in rein:
    a, e = bereich(name); k = next(i for i in range(a, e) if zeilen[i].split()[:2] == ['knoten', knoten])
    k2 = k + 1
    while k2 < e and not zeilen[k2].startswith('knoten'): k2 += 1
    letzte = max(i for i in range(k, k2) if zeilen[i].startswith('antwort'))
    zeilen[letzte:letzte] = neu
for name, neu in an:
    a, e = bereich(name); zeilen[e:e] = neu
def tausch(alt, neu):
    i = zeilen.index(alt); zeilen[i:i + 1] = neu
tausch('text (Ila schlaeft im Sitzen, das Schwert im Schoss. Ein Auge geht auf.) Ich bin wach. (Sie war es nicht.)',
       ['text (Ila liegt in ihrer Koje, das Schwert im Arm. Ein Auge geht auf.) Ich bin wach. (Sie war es nicht.)'])
wr('dialoge_dienste.txt', '\n'.join(zeilen).rstrip('\n') + '\n' + '\n'.join(frei) + '\n')
for n in ('funk', 'werkbank', 'laden', 'ensembles_welt', 'szenen', 'ensemble_plaetze', 'schauplaetze'):
    if os.path.exists(f'{D}/daten/{n}.txt'): wr(n + '.txt', rd(f'{Q}/{n}.txt').rstrip('\n') + '\n' + rd(f'{D}/daten/{n}.txt'))
for f in os.listdir(D + '/openworld'): shutil.copy(f'{D}/openworld/{f}', f'{Z}/{f}')
print('Dialoge angehaengt', len(rein), len(an), sum(z.startswith('dialog ') for z in frei))
