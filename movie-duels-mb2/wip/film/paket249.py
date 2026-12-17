# v2.49 Paket: Basis = v2.48-Paket-Ordner (kopiert), pk3 entpackt nach BASIS/pk3.
# Aufruf: python3 -I paket249.py BASIS GEN_OLD GEN_NEW WIP_FILM
import sys, os
B, OLD, NEW, W = sys.argv[1:5]
P = os.path.join(B, 'pk3', 'openworld')
def rd(p): return open(p, newline='').read()
def wr(p, s): open(p, 'w', newline='').write(s)
for f, t in [('quests_kampagnen.txt', os.path.join(P, 'quests_raven.txt')), ('szenen_kampagnen.txt', os.path.join(P, 'szenen.txt')),
             ('dialog_kampagnen.txt', os.path.join(B, 'openworld', 'dialoge.txt'))]:
    o, n, s = rd(os.path.join(OLD, f)), rd(os.path.join(NEW, f)), rd(t)
    if o != n:
        assert s.count(o) == 1, f
        wr(t, s.replace(o, n))
# Korriban (Sith campaign start) gets its crawl
sz = os.path.join(P, 'szenen.txt'); s = rd(sz)
nl = '\r\n' if '\r\n' in s else '\n'
a = 'szene sz_k_intro' + nl + 'blende schwarz 0.5' + nl
assert s.count(a) == 1
wr(sz, s.replace(a, a + 'lauftext kampagne_sith' + nl, 1))
wr(os.path.join(P, 'lauftexte.txt'), rd(os.path.join(W, 'lauftexte.txt')))
# holonet: restart the mission, write the report
d = os.path.join(B, 'openworld', 'dialoge.txt'); s = rd(d)
alt = "antwort versteckreise | Zum Versteck reisen (Nar Shaddaa, Hinterzimmer). | schueler reise\n"
assert s.count(alt) == 1
s = s.replace(alt, alt + "antwort neustart | Mission neu starten (von vorn). | film neustart\n"
              "antwort bericht | Bericht fuer Claude schreiben (alle Protokolle in eine Datei). | film bericht\n", 1)
s = s.replace("knoten versteckreise\n", "knoten neustart\ntext Verstanden. Die Mission beginnt von vorn.\nantwort ende | ...\n\n"
              "knoten bericht\ntext Bericht geschrieben: Dokumente, My Games, MovieDuels, MD, openworld, bericht.txt.\nantwort ende | ...\n\nknoten versteckreise\n", 1)
wr(d, s)
# star map: travel through hyperspace
m = os.path.join(B, 'Sternkarte-v28', 'dateien', 'sternkarte.menu'); s = rd(m)
n = s.count('exec "maptransition ')
wr(m, s.replace('exec "maptransition ', 'exec "ow_reise '))
print('ok, sternkarte reisen:', n)
