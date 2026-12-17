#!/usr/bin/env python3
# v2.53: dialoge.txt von v2.52 -> v2.53 (Schiff: R5 mit Bericht, Auftragsbrett, Schmuggelrouten; Landewache;
# Verwalter zahlt je Route). Aufruf: dialog_v253.py ALT NEU
import sys
alt, neu = sys.argv[1], sys.argv[2]
s = open(alt, encoding="latin-1").read()

def ersetze(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

# 1. R5 auf dem Schiff
ersetze("""dialog figur astromech
knoten start
text (Die R5-Einheit piept fragend und dreht die Kuppel zu dir.)
antwort ende | Komm mit. Du fliegst mit mir. | begleiter aufnehmen
antwort status | Wie geht es dem Schiff?
antwort ende | (Gehen.)

knoten status
text (Zufriedene Pfeiftoene. Auf dem kleinen Schirm: HYPERANTRIEB OK. SCHILDE OK. SCHMUGGELFACH: LEER.)
antwort ende | ...
""", """dialog figur astromech
knoten start
text (Die R5-Einheit piept und dreht die Kuppel zu dir. Auf dem kleinen Schirm laeuft ihr Bericht:)\\n$r5
antwort brett | [Auftragsbrett] Was steht an?
antwort schmuggel | [Schmuggel] Was liegt im Frachtraum? | braucht nicht wert schmuggel 1
antwort start | [Schmuggel] Die Ware ist weg. Auftrag streichen. | braucht wert schmuggel 1; braucht nicht item Spice; wert schmuggel =0
antwort ende | Komm mit. Du fliegst mit mir. | begleiter aufnehmen
antwort status | Wie geht es dem Schiff?
antwort ende | (Gehen.)

knoten brett
text (Das Auftragsbrett flackert ueber dem Holotisch auf. Hoechstens drei Spuren, die wichtigsten zuerst.)
antwort ende | $haken1 | braucht wert haken1 1; haken 1
antwort ende | $haken2 | braucht wert haken2 1; haken 2
antwort ende | $haken3 | braucht wert haken3 1; haken 3
antwort ende | (Leeres Brett. Die Galaxis gehoert mir: Sternkarte.) | braucht nicht wert haken1 1
antwort start | Zurueck.

knoten schmuggel
text (R5 projiziert drei Routen. Drei Pakete Spice liegen im Versteckfach. Ziel ist immer der Verwalter in deinem Versteck auf Nar Shaddaa. Je kuerzer die Route, desto oefter wartet nach der Landung ein Kontrollposten mit Scanner.)
antwort ende | Route SICHER: Umweg durch Hutt-Raum. 350 Credits, selten Kontrollen. | schiff route 1
antwort ende | Route NORMAL: 650 Credits, manchmal Kontrollen. | schiff route 2
antwort ende | Route HEISS: mitten durch die Patrouillen. 1100 Credits, oft Kontrollen. | schiff route 3
antwort start | Zurueck.

knoten status
text (Zufriedene Pfeiftoene. HYPERANTRIEB OK. SCHILDE OK.)\\n$r5
antwort start | Zurueck.
""")

# 2. Holonetz: Schmuggel startet jetzt am Schiff
ersetze("""antwort schmuggel | [Schmuggel] Auftrag: 3 Spice zum Verwalter auf Nar Shaddaa (600 Credits). | braucht nicht wert schmuggel 1; item Spice 3; wert schmuggel =1
""", """antwort schmuggel | [Schmuggel] Gibt es Ware? | braucht nicht wert schmuggel 1
""")
ersetze("""knoten schmuggel
text Drei Pakete Spice liegen im Schmuggelfach. Liefert sie beim Verwalter im Versteck ab. Vorsicht an Kontrollposten: Die Scanner finden Spice.
antwort ende | ...
""", """knoten schmuggel
text Schmuggelware gibt es nur an Bord Eures Schiffs. Die R5-Einheit kennt drei Routen, von sicher bis heiss. Soll ich Kurs auf das Schiff setzen?
antwort ende | Ja. Zum Schiff. | film reise yt2000e
antwort start | Spaeter.
""")

# 3. Verwalter zahlt je Route
ersetze("""antwort schmuggelab | [Schmuggel] Die Ware ist da. (3 Spice gegen 600 Credits) | braucht wert schmuggel 1; nimm Spice 3; credits +600; wert schmuggel =0
""", """antwort schmuggelab | [Schmuggel] Die Ware ist da. (Route heiss: 1100 Credits) | braucht wert schmuggel 3; braucht item Spice; nimm Spice 3; credits +1100; wert schmuggel =0
antwort schmuggelab | [Schmuggel] Die Ware ist da. (Route normal: 650 Credits) | braucht wert schmuggel 2; braucht nicht wert schmuggel 3; braucht item Spice; nimm Spice 3; credits +650; wert schmuggel =0
antwort schmuggelab | [Schmuggel] Die Ware ist da. (Route sicher: 350 Credits) | braucht wert schmuggel 1; braucht nicht wert schmuggel 2; braucht item Spice; nimm Spice 3; credits +350; wert schmuggel =0
""")

# 4. Landewache am gelandeten Schiff
s = s.rstrip("\n") + """

# ===== v2.53 Landewache: zwei Leute des herrschenden Syndikats am gelandeten Schiff =====
dialog figur landewache,landewache2
knoten start
zufall Landeplatz von $syndikat. Landegebuehr $schutzgeld Credits, dann darfst du rein.
zufall Neues Schiff, neue Gebuehr. Hier kassieren $syndikat. $schutzgeld Credits.
zufall (Er tippt auf den Rumpf deines Schiffs.) Schoenes Schiff. Waere schade drum. $schutzgeld Credits.
antwort frei | (Er erkennt dich als einen von ihnen.) | braucht mitglied herr
antwort zahlen | Hier. $schutzgeld Credits. | braucht nicht mitglied herr; credits -$schutzgeld; syndikat schutzgeld
antwort bluff | Weisst du, wer ich bin? Geh aus dem Weg. | braucht nicht mitglied herr; einmal; syndikat bluff
antwort kampf | Ich zahle nicht fuer Luft. | braucht nicht mitglied herr; kampf
antwort weg | Ich ueberleg es mir. | braucht nicht mitglied herr

knoten frei
zufall Willkommen zurueck. Dein Schiff steht sicher, wir passen auf.
zufall Alles ruhig. Der Boss weiss, dass du da bist.
antwort ende | Gut.

knoten zahlen
text Gut. Dein Schiff steht sicher, und hier stoert dich kein Eintreiber mehr.
antwort ende | ...

knoten bluff
text Hmpf...
antwort ende | ...

knoten kampf
text Falsche Antwort!
antwort ende | ...

knoten weg
text Ohne Gebuehr keine Geschaefte hier. Wir sehen uns.
antwort ende | ...
"""
open(neu, "w", encoding="latin-1").write(s)
print("ok", s.count("\ndialog "))
