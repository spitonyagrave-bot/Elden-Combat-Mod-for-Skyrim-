# v2.50 Paket: Basis = v2.49-Paket-Ordner (kopiert), pk3 entpackt nach BASIS/pk3.
# Aufruf: python3 -I paket250.py BASIS GEN_OLD GEN_NEW WIP_FILM
import sys, os
B, OLD, NEW, W = sys.argv[1:5]
P = os.path.join(B, 'pk3', 'openworld')
D = os.path.join(B, 'openworld', 'dialoge.txt')
def rd(p): return open(p, newline='', encoding='latin1').read()
def wr(p, s): open(p, 'w', newline='', encoding='latin1').write(s)
def nlx(s): return '\r\n' if '\r\n' in s else '\n'
def rep(s, o, n, what):
    assert s.count(o) == 1, (what, s.count(o))
    return s.replace(o, n, 1)

# 1) campaign generator output (new apprentice missions, Blick des Imperators, Traktorstrahl)
for f, t in [('quests_kampagnen.txt', os.path.join(P, 'quests_raven.txt')), ('szenen_kampagnen.txt', os.path.join(P, 'szenen.txt')),
             ('dialog_kampagnen.txt', D)]:
    o, n, s = rd(os.path.join(OLD, f)), rd(os.path.join(NEW, f)), rd(t)
    if o != n:
        wr(t, rep(s, o, n, f))
wr(os.path.join(P, 'lauftexte.txt'), rd(os.path.join(W, 'lauftexte.txt')))

# 2) holonet: the apprentice chain (one entry at a time), ship, smuggling, bonus mission, the encrypted channel
s = rd(D)
alt = [l for l in s.split('\n') if l.startswith('antwort schuelermission |')]
assert len(alt) == 3, alt
kette = [
    ("schueler1", 0, "Ila meldet eine Spur: Jedha (Mission \"Der alte Meister\")."),
    ("schueler4", 1, "Ila meldet eine Spur: Coruscant, The Works (Mission \"Schatten in The Works\")."),
    ("schuelere1", 2, "Ein Horchposten hat Ilas Signal aufgefangen (Mission \"Echo der Umerziehung\")."),
    ("schueler2", 3, "Ila meldet eine Spur: Ilum (Mission \"Die blutende Ader\")."),
    ("schueler5", 4, "Ila meldet eine Spur: Murkhana (Mission \"Funkstille auf Murkhana\")."),
    ("schuelere2", 5, "NOTRUF von Ila: Landeplattform (Mission \"Rivalitaet im Orden\")."),
    ("schueler6", 6, "Ila meldet eine Spur: Firrhana (Mission \"Asche von Firrhana\")."),
    ("schueler7", 7, "Ila meldet eine Spur: Ziost (Mission \"Schrein von Ziost\")."),
    ("schueler8", 8, "Der Grossinquisitor will Ila sehen (Mission \"Inspektion im Zentralhangar\")."),
    ("schueler3", 9, "Der Imperator meldet sich (Mission \"Blick des Imperators\")."),
]
neu = []
for w, n, t in kette:
    c = "braucht wert schueler 1; " + (f"braucht wert schueler_missionen {n}; " if n else "") + f"braucht nicht wert schueler_missionen {n + 1}; "
    neu.append(f"antwort schuelermission | {t} | {c}schueler mission {w}")
neu.append("antwort schiffreise | Zu meinem Schiff reisen (YT-2000). | film reise yt2000e")
neu.append("antwort schmuggel | [Schmuggel] Auftrag: 3 Spice zum Verwalter auf Nar Shaddaa (600 Credits). | braucht nicht wert schmuggel 1; item Spice 3; wert schmuggel =1")
neu.append("antwort bonus | [Bonus] Jedi im Exil: \"Der Traktorstrahl\" (Todesstern, auf Zeit). | braucht wert exil_bonus 0; schueler mission exil6")
block = '\n'.join(alt)
s = rep(s, block, '\n'.join(neu), 'holonet chain')
s = rep(s, "knoten schuelerruf\ntext Verbindung zu Ila Shen steht. Sie hat Euren Ruf gehoert.\n",
        "knoten schuelerruf\ntext Verschluesselter Unterraumkanal des Inquisitoriums. Das ISB hoert alles andere mit, diesen nicht. Ila Shen hat Euren Ruf gehoert.\n",
        'schuelerruf')
s = rep(s, "knoten schuelermission\n", "knoten schiffreise\ntext Kurs auf Euer Schiff. Die R5-Einheit erwartet Euch.\nantwort ende | ...\n\n"
        "knoten schmuggel\ntext Drei Pakete Spice liegen im Schmuggelfach. Liefert sie beim Verwalter im Versteck ab. Vorsicht an Kontrollposten: Die Scanner finden Spice.\nantwort ende | ...\n\n"
        "knoten bonus\ntext Ich stelle die Verbindung her. Die Mission beginnt.\nantwort ende | ...\n\nknoten schuelermission\n", 'holonet nodes')
# 3) Verwalter takes the smuggled Spice
s = rep(s, "antwort werkbank | [Werkbank] Mein Lichtschwert. | braucht wert v_besitz 1\n",
        "antwort werkbank | [Werkbank] Mein Lichtschwert. | braucht wert v_besitz 1\n"
        "antwort schmuggelab | [Schmuggel] Die Ware ist da. (3 Spice gegen 600 Credits) | braucht wert schmuggel 1; nimm Spice 3; credits +600; wert schmuggel =0\n",
        'verwalter')
s = rep(s, "knoten ausbau\n", "knoten schmuggelab\ntext (Er zaehlt die Pakete, riecht an einem.) Erste Ware. Die Kunden werden zufrieden sein. Mehr davon, wann immer du willst.\nantwort ende | ...\n\nknoten ausbau\n", 'verwalter node')
# 4) Ila: who she is officially, where the armour comes from (lore 9 BBY)
s = rep(s, "antwort sanft | Erzaehl mir von deinem alten Meister. | schueler licht 1\n",
        "antwort sanft | Erzaehl mir von deinem alten Meister. | schueler licht 1\n"
        "antwort tarnung | Wer bist du, wenn jemand fragt?\nantwort ruestung | Deine Ruestung. Woher stammt sie?\n", 'ila reden')
s = rep(s, "knoten stolz\ntext (Ein kurzes Laecheln.)", "knoten tarnung\ntext Ila Shen, Kandidatin des Inquisitoriums, ausgebildet auf Nur. Die Akte ist gut. Wer genau hinsieht, sieht, dass es Nur nie von innen gesehen hat. (Ein schiefes Laecheln.) Also sieht niemand genau hin.\nantwort ende | ...\n\n"
        "knoten ruestung\ntext Eine Reliquie. Eradicator-Ruestung, tausend Jahre alt, aus einem Grab geborgen. Die Abzeichen des Inquisitoriums sind nur aufgemalt. Darunter ist etwas Aelteres. Es fluestert, wenn ich schlafe.\nantwort ende | ...\n\nknoten stolz\ntext (Ein kurzes Laecheln.)", "ila nodes")
s = s.rstrip('\n') + '\n' + rd(os.path.join(W, 'dialog_v250.txt'))
wr(D, s)

# 5) scenes: force visions (once, at moral -50 / +50)
sz = os.path.join(P, 'szenen.txt'); s = rd(sz); nl = nlx(s)
s = s.rstrip() + nl + nl + nl.join([
    "# v2.50 Macht-Vision (einmal, wenn die Moral -50 oder +50 erreicht)",
    "szene sz_vision_dunkel", "blende schwarz 1", "holo md_jedimaster3_jt|md_jed15|Jedi", "kamera holo nah", "blende auf 1.5",
    "sag holo als Eine Stimme aus der Macht | Ich sehe dich. Ich sehe, wohin dein Weg fuehrt. Jeder Schritt macht den naechsten leichter.",
    "sag holo als Eine Stimme aus der Macht | Es ist nie zu spaet umzukehren. Aber irgendwann wirst du es nicht mehr wollen.",
    "holoweg", "blende schwarz 1", "blende auf 1", "",
    "szene sz_vision_hell", "blende schwarz 1", "holo md_darkjedi|Reborn", "kamera holo nah", "blende auf 1.5",
    "sag holo als Eine Stimme aus der Dunkelheit | So viel Licht. So viel Zurueckhaltung. Spuerst du nicht, wie viel staerker du sein koenntest?",
    "sag holo als Eine Stimme aus der Dunkelheit | Wenn sie dich verraten, und sie werden es, dann komm zu mir.",
    "holoweg", "blende schwarz 1", "blende auf 1", ""])
wr(sz, s)

# 6) fixed places: honour duels and checkpoints (measured spots of earlier places)
sp = os.path.join(P, 'schauplaetze.txt'); s = rd(sp); nl = nlx(s)
s = s.rstrip() + nl + nl + nl.join([
    "# v2.50 Ehrenduell (Herausforderer nach deinem Weg) und Kontrollposten (Papiere, Bestechung, Gedankentrick, Spice-Scan)",
    "schauplatz JKG_Mos_Eisley_Arena duell 300 0 24 180 radius 600 name mea_grube_duell",
    "schauplatz corheights2 duell -1100 2020 1820 90 radius 450 name ch_terrasse_duell",
    "schauplatz 2010_16 duell -3200 -1580 -50 0 radius 500 name cu_outlander_duell",
    "schauplatz tatooine_rpg kontrolle 7200 -5900 200 90 radius 600 name tat_kontrollposten",
    "schauplatz 2010_16 kontrolle -10300 13400 -215 0 radius 600 name cu_raumhafen_kontrolle",
    "schauplatz 2010_16a kontrolle -10300 13400 -215 0 radius 600 name cua_raumhafen_kontrolle", ""])
wr(sp, s)

# 7) your ship: the astromech
yt = os.path.join(P, 'yt2000e.txt'); s = rd(yt); nl = nlx(s)
s = s.rstrip() + nl + nl.join([
    "# v2.50 (P2 #12): Heimat. Boden der Lounge z 0 (gemessen in der BSP), Ankunft 0 -1264.",
    "platz R5D2 -330 -680 8 90 buerger name astromech heisst R5-Einheit", ""])
wr(yt, s)

# 8) creatures (P3 #14): Tusken in the desert, wampa on Hoth
for karte, zeile in [("duel_tusken", "begegnung 3 Tusken|tusken 3 bande"),
                     ("duel_lars_homestead_day", "begegnung 2 Tusken|tusken 2 bande"),
                     ("duel_tatooine_outpost", "begegnung 2 Tusken|tusken 2 bande"),
                     ("JKG_Jawa_Fortress", "begegnung 2 Tusken|tusken 3 bande"),
                     ("duel_hoth", "begegnung 1 wampa 1 bande"),
                     ("hoth_assault", "begegnung 1 wampa 1 bande")]:
    f = os.path.join(P, karte + '.txt'); s = rd(f); nl = nlx(s)
    wr(f, s.rstrip() + nl + "# v2.50 (P3): Kreaturen" + nl + zeile + nl)
print('ok')
