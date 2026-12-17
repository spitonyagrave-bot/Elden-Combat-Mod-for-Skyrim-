# v2.48 Paket: Basis = v2.47b-Paket (entpackt, pk3 entpackt nach BASIS/pk3), dazu Schuelerin komplett + Versteck.
# Aufruf: python3 -I paket248.py BASIS_DIR GEN_OLD GEN_NEW WIP_DIR DLG_OLD
import sys, os
B, OLD, NEW, W, DOLD = sys.argv[1:6]
P = os.path.join(B, 'pk3', 'openworld')
def rd(p): return open(p, newline='').read()
def wr(p, s): open(p, 'w', newline='').write(s)
for f, t in [('quests_kampagnen.txt', os.path.join(P, 'quests_raven.txt')), ('szenen_kampagnen.txt', os.path.join(P, 'szenen.txt')),
             ('dialog_kampagnen.txt', os.path.join(B, 'openworld', 'dialoge.txt'))]:
    o, n, s = rd(os.path.join(OLD, f)), rd(os.path.join(NEW, f)), rd(t)
    assert s.count(o) == 1, f
    wr(t, s.replace(o, n))
d = os.path.join(B, 'openworld', 'dialoge.txt')
s = rd(d)
o, n = rd(DOLD), rd(os.path.join(W, 'dialog_schueler.txt'))
assert s.count(o) == 1, 'dialog_schueler'
s = s.replace(o, n)
alt = "antwort schuelerruf | Meine Schuelerin rufen. | braucht wert schueler 1; schueler rufen\n"
assert s.count(alt) == 1
s = s.replace(alt, alt +
    "antwort versteckreise | Zum Versteck reisen (Nar Shaddaa, Hinterzimmer). | schueler reise\n"
    "antwort schuelermission | Ila meldet eine Spur: Jedha (Mission \"Der alte Meister\"). | braucht wert schueler 1; braucht nicht wert schueler_missionen 1; schueler mission schueler1\n"
    "antwort schuelermission | Ila meldet eine Spur: Ilum (Mission \"Die blutende Ader\"). | braucht wert schueler 1; braucht wert schueler_missionen 1; braucht nicht wert schueler_missionen 2; schueler mission schueler2\n"
    "antwort schuelermission | Der Imperator ruft dich (Mission \"Die Regel der Zwei\"). | braucht wert schueler 1; braucht wert schueler_missionen 2; braucht nicht wert schueler_missionen 3; schueler mission schueler3\n", 1)
s = s.replace("knoten legenden\n", "knoten versteckreise\ntext Kurs auf Nar Shaddaa gesetzt. Euer Versteck: das Hinterzimmer der Muellanlage.\nantwort ende | ...\n\n"
              "knoten schuelermission\ntext Ich stelle die Verbindung her. Die Mission beginnt.\nantwort ende | ...\n\nknoten legenden\n", 1)
wr(d, s)
# the hideout manager (missing in the lists: no figure was named "verwalter") + the room
h = os.path.join(P, 'ffa_ns_hideout.txt')
s = rd(h)
nl = '\r\n' if '\r\n' in s else '\n'
assert 'name verwalter' not in s
s = s.rstrip('\r\n') + nl + nl + "# v2.48 DEIN VERSTECK: Hinterzimmer im Suedwesten (Boden -128). Verwalter an der Ostseite, Schuelerin an der Westwand." + nl + \
    "aera alle" + nl + "platz Ugnaught 700 -1790 -104 180 buerger name verwalter heisst Verwalter" + nl
wr(h, s)
print('ok')
