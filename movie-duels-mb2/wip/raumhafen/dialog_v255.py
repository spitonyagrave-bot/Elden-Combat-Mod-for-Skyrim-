#!/usr/bin/env python3
# v2.55: dialoge.txt von v2.53/v2.54 -> v2.55 (Raumhafen-Check-in, Garderobe auf der YT-2000, Holonetz/R5-Knoepfe).
# Aufruf: dialog_v255.py ALT NEU
import sys
alt, neu = sys.argv[1], sys.argv[2]
s = open(alt, encoding="latin-1").read()

def ersetze(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

# 1. Holonetz: auf dem Schiff die Garderobe aufstellen
ersetze("""antwort schiffreise | Zu meinem Schiff reisen (YT-2000). | film reise yt2000e
""", """antwort schiffreise | Zu meinem Schiff reisen (YT-2000). | braucht nicht karte yt2000e; film reise yt2000e
antwort garderobehier | [Schiff] Garderobe genau hier aufstellen (wo ich stehe). | braucht karte yt2000e; garderobe hier
""")
ersetze("""knoten schiffreise
text Kurs auf Euer Schiff. Die R5-Einheit erwartet Euch.
antwort ende | ...
""", """knoten schiffreise
text Kurs auf Euer Schiff. Die R5-Einheit erwartet Euch.
antwort ende | ...

knoten garderobehier
text Vermerkt. Der Garderoben-Droide nimmt seinen Platz ein, sobald Ihr ein paar Schritte zur Seite tretet. Er bleibt dort, auch bei jedem naechsten Besuch.
antwort ende | Danke.
""")

# 2. R5: Kurs setzen (Cockpit)
ersetze("""antwort brett | [Auftragsbrett] Was steht an?
antwort schmuggel | [Schmuggel] Was liegt im Frachtraum? | braucht nicht wert schmuggel 1
""", """antwort ende | [Cockpit] Kurs setzen. (Sternkarte) | garderobe karte
antwort brett | [Auftragsbrett] Was steht an?
antwort schmuggel | [Schmuggel] Was liegt im Frachtraum? | braucht nicht wert schmuggel 1
""")

# 3. Check-in und Garderobe
s = s.rstrip("\n") + """

# ===== v2.55 Raumhafen: Check-in-Beamter (Sicherheit je Sektor und Aera aus raumhaefen.txt) =====
# Befehle: raumhafen einchecken | trick | kampf | schiff | sternkarte
# $rh_hafen $rh_ziel $rh_sicherheit $rh_gebuehr $rh_bestechung $rh_grund
dialog figur rh_checkin
knoten start
zufall Willkommen in $rh_hafen. Ziel $rh_ziel? Die Faehrgebuehr betraegt $rh_gebuehr Credits.
zufall Naechster! $rh_ziel, ja? $rh_gebuehr Credits. $rh_sicherheit kontrolliert diesen Hafen, also keine Dummheiten.
zufall (Ohne aufzusehen.) Ziel $rh_ziel. Gebuehr $rh_gebuehr Credits. Papiere bereithalten.
anrede inquisitor | (Er nimmt Haltung an.) Mein Lord. Ihre Faehre nach $rh_ziel steht bereit. Das Inquisitorium wird nicht kontrolliert.
antwort ok | Einchecken. ($rh_gebuehr Credits) | braucht nicht wert rh_kontrolle 1; credits -$rh_gebuehr
antwort kontrolle | Einchecken. | braucht wert rh_kontrolle 1
antwort ziel | Ich will woanders hin.
antwort ende | Zurueck zu meinem Schiff. | raumhafen schiff
antwort ende | (Gehen.)

knoten ok
zufall Alles in Ordnung. Faehre drei wartet. Gute Reise nach $rh_ziel.
zufall Gestempelt. Ihre Faehre startet sofort. Willkommen in $rh_ziel.
antwort ende | Danke. | raumhafen einchecken

knoten kontrolle
text (Er stockt und sieht auf seinen Schirm. Die Sicherheit hinter ihm wird aufmerksam.) Einen Moment. $rh_grund
antwort bestochen | (Credits zuschieben) Vielleicht hilft das beim Vergessen. ($rh_bestechung Credits) | credits -$rh_bestechung
antwort trick | (Gedankentrick) Sie muessen meine Papiere nicht sehen. | braucht wert rh_trick 1
antwort alarm | Dann eben anders. | kampf; raumhafen kampf
antwort ende | Schon gut. Ich fliege zurueck zu meinem Schiff. | raumhafen schiff

knoten bestochen
zufall (Die Credits verschwinden in seiner Tasche.) Hm. Die Anlage spinnt heute. Faehre drei, beeilen Sie sich.
zufall (Er zaehlt nach.) Ich habe Sie nie gesehen. Und Sie mich auch nicht.
antwort ende | Gute Arbeit. | raumhafen einchecken

knoten trick
text (Sein Blick wird leer.) Ich... muss Ihre Papiere nicht sehen. Gute Reise nach $rh_ziel.
antwort ende | Gute Reise. | raumhafen trick

knoten alarm
zufall Sicherheit! Halten Sie diese Person auf!
zufall Alarm am Check-in! Waffen frei!
antwort ende | ...

knoten ziel
text Dann waehlen Sie ein neues Ziel. Ich buche um, ohne Aufpreis.
antwort ende | (Sternkarte oeffnen) | raumhafen sternkarte
antwort start | Doch nicht.

# ===== v2.55 Garderobe auf der YT-2000 (Protokolldroide, Platz mit Holonetz "Garderobe hier aufstellen") =====
dialog figur garderobe
knoten start
zufall (Der Protokolldroide verbeugt sich steif.) Willkommen in der Garderobe. Was darf ich Ihnen bereitlegen?
zufall Ah, Sie sind zurueck. Ihre Gewaender sind gereinigt, die Klinge poliert. Womit kann ich dienen?
antwort ende | Charakter und Aussehen aendern. | garderobe charakter
antwort ende | Lichtschwert waehlen. | garderobe saber
antwort ende | Lichtschwert anpassen (Griff, Farbe). | garderobe schwert
antwort ende | Heldenprofile: speichern und laden. | garderobe helden
antwort ende | Fraktion, Seite, Aera und Klasse. | garderobe spieler
antwort werkbank | Kyber-Kristall einsetzen.
antwort ende | (Gehen.)

knoten werkbank
text (Der Droide oeffnet ein samtgefuettertes Fach.) Welchen Kristall darf ich einsetzen?
antwort werkbank | Blauer Kristall | braucht item Kyber_blau; kyber blau
antwort werkbank | Gruener Kristall | braucht item Kyber_gruen; kyber gruen
antwort werkbank | Gelber Kristall | braucht item Kyber_gelb; kyber gelb
antwort werkbank | Lila Kristall | braucht item Kyber_lila; kyber lila
antwort werkbank | Oranger Kristall | braucht item Kyber_orange; kyber orange
antwort werkbank | Weisser Kristall | braucht item Kyber_weiss; kyber weiss
antwort werkbank | Roter Kristall | braucht item Kyber_rot; kyber rot
antwort start | Zurueck.
"""
open(neu, "w", encoding="latin-1").write(s)
print("ok", s.count("\ndialog "))
