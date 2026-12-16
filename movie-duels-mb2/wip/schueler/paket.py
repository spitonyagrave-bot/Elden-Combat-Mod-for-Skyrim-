# v2.47 Paket: Basis = v2.46b-Paket (entpackt), dazu Schueler, neue Missionen sith3/sith4, Sicherheitsdroide.
# Aufruf: python3 -I paket.py BASIS_DIR GEN_OLD GEN_NEW WIP_DIR
import sys, os, re
B, OLD, NEW, W = sys.argv[1:5]
P = os.path.join(B, 'pk3', 'openworld')
def rd(p): return open(p, newline='').read()
def wr(p, s): open(p, 'w', newline='').write(s)
for f, t in [('quests_kampagnen.txt', os.path.join(P, 'quests_raven.txt')), ('szenen_kampagnen.txt', os.path.join(P, 'szenen.txt')),
             ('dialog_kampagnen.txt', os.path.join(B, 'openworld', 'dialoge.txt'))]:
    o, n, s = rd(os.path.join(OLD, f)), rd(os.path.join(NEW, f)), rd(t)
    assert s.count(o) == 1, f
    wr(t, s.replace(o, n))
for f in ['rm_sith3_stationen.txt', 'rm_sith4_stationen.txt']:
    wr(os.path.join(P, f), rd(os.path.join(W, f)))
d = os.path.join(B, 'openworld', 'dialoge.txt')
s = rd(d)
alt = "antwort brett | Missionsbrett.\n"
assert s.count(alt) == 1
s = s.replace(alt, alt + "antwort schuelerruf | Meine Schuelerin rufen. | braucht wert schueler 1; schueler rufen\n", 1)
s = s.replace("knoten legenden\n", "knoten schuelerruf\ntext Verbindung zu Ila Shen steht. Sie hat Euren Ruf gehoert.\nantwort ende | Verbindung beenden.\n\nknoten legenden\n", 1)
s += "\n" + rd(os.path.join(W, 'dialog_schueler.txt'))
wr(d, s)
# security droid (Joel 16.12.: found in his game, pack "New Republic Security Droid V1", NPC NRSD) on imperial maps
karten = ["CoruscantStreets", "EpIIIPalpatineRooftopFinalMap2", "ISF", "JKG_ImperialBase", "ROisd1sp", "byss_outpost", "carrack",
          "duel_coruscantcity", "duel_coruscantlp", "duel_deathstar", "duel_deathstar_tfu", "duel_executor", "duel_jeditemple",
          "duel_scarif", "duel_vad_castle", "ffa_deathstar", "ffa_sdstar", "impfact", "md_ch_palp", "mp_ImpClass1_SD", "mp_Imp_Exec",
          "mp/siege_imperial_b4", "mp/siege_imperial_facility"]
n = 0
for k in karten:
    p = os.path.join(P, k + '.txt')
    s = rd(p)
    nl = '\r\n' if '\r\n' in s else '\n'
    zeile = "npc NRSD|NRSD_RED 1 wache imperium" + nl
    if 'NRSD' in s:
        continue
    i = s.find('aera imperium' + nl)
    assert i >= 0, k
    j = i + len('aera imperium' + nl)
    s = s[:j] + "# v2.47 Sicherheitsdroide (Joels Pack New Republic Security Droid V1)" + nl + zeile + s[j:]
    wr(p, s); n += 1
print('droide auf', n, 'karten')
