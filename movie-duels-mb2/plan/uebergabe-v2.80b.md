# v2.80b "Kampf-Werkstatt" (30.12.2026), Branch claude/project-thread-vfw5ub, enthält v2.80
God-Prompts: spielgefuehl (N07) für die Parade, debug (G02) für den Geist. Joels Klang-Wunsch hat er selbst gestrichen.

## Parade und Rückprall
- Alle Zahlen stehen in einer Tabelle: `mb2_werte.h`, `mb2_werte[]` in wp_saber_mb2.cpp (20 Werte, cvars g_MB2W_*, dazu g_MB2ParryMs, g_MB2SwingSpeed, g_MB2AnimBlend, g_MB2Puffer). `MB2_Wert(i)` im Kampf benutzen, nie feste Zahlen.
- Fehler seit v2.78, im Testspiel gemessen: der Rückweg aus der Parade sollte 240 ms dauern, lief aber mit 100 ms. Beim Setzen der Bewegung steht in ps.saberMove noch der ALTE Zug. Jetzt über mb2_parry_neu und mb2_parry_heim.
- Neu im Standard: ein Viertel des Ausschlags ist im ersten Bild da (MW_SOFORT 25). Alles andere wie v2.78. "Wie bisher" stellt v2.78 her.
- MB2_FederStart rechnet den Anstoss so, dass der Ausschlag bei jedem Tempo und jeder Dämpfung stimmt.
- "Klinge im Handgelenk" dreht den Knochen rhand, Standard 0. Die Achse ist an echten Figuren NICHT gesehen, darum "(Versuch)".
- g_MB2Schwung wird nur noch einmal gelesen (Übernahme in g_MB2W_Gesamt).

## Werkstatt (g_openworld_werkstatt.inc)
OWKW_Eingabe, OWKW_Zeichnen, Befehl ow_werkstatt, Dialogtat "kampfwerkstatt". Setzt timescale und cg_thirdPersonAngle und nimmt sie beim Schliessen und bei neuer Karte zurück. Schliesst, wenn er getroffen wird. Klein-Modus: J (ow_buch) und Sternkarte öffnen wieder.

## Geister (g_openworld_vergehen.inc)
- Ursache (im Code belegt): OWRL_Weg vergisst den Geist sofort und schickt ihn mit OW_SendAway zu Fuss weg, ab da gilt er als Mensch.
- Regel: OW_SendAway übergibt alles, was OWMP_GeistFarbe kennt, an OWVG_Los. Marke `closetarget` = ow_geist_blau/rot wird mitgespeichert: vergisst ihn sein Modul (Laden, Missionsende), vergeht er auch.
- Betroffen waren Echos der Inquisitor-Missionen, Lehrer im Holocron, nach dem Laden die Geister der Prüfungen und Gräber. Darth Veshara wird jetzt als rotes Licht gezeichnet.

## Warnkreise
Der Raketenring aus Nar Shaddaa (v2.68) wurde aus Versehen auch um jede Wache gezeichnet, die das Funkgerät im Schwarzen Stern zeigt. OWXH_Welt: Wache = Glutpunkt, Einschlag = Lichtring am Boden (marke_wache, marke_rest).

## Geprüft (Testspiel, NICHT Joels Spiel)
Fenster mit Maus bedient (Seite, Regler ziehen, Hieb, klein, J), Zeitlupe zurückgesetzt, Block, perfekter Block und Entwaffnen mit Gegner, Geist vergeht auf beiden Wegen und ist danach entfernt, Ringe und Glutpunkte gesehen. Nicht gesehen: echte Schwert-Animationen (Ersatzskelett), Schwarzer Stern selbst.

## Testspiel neu aufsetzen (rund 10 Minuten)
libsdl2-dev, libopenal-dev, libgl-dev, libjpeg-dev, libpng-dev. mdt/src = ow + v270/testspiel/testspiel.patch, CVec.cpp std::isfinite, cmake mit -DBuildSPRend2=OFF, alle UseInternal*=OFF, -fpermissive. Dann v265/testspiel/aufbau.sh, ui/menus.txt und ingame.txt mit loadMenu, Shader `white` (map *white, blend, rgbGen vertex, alphaGen vertex) in base/shaders, sonst sind alle Flächen weiss. tk.npc nach MD/ext_data/npcs. Danach v283/testspiel/sync.sh und v276/tools/t.sh.
