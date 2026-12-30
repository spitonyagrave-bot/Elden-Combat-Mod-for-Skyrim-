# Übergabe: Ragdolls Runde 2 (Stand 30.12.2026)

Branch `claude/project-thread-qzqt46`. Runde 1 (v2.85) steckt im Paket v2.86 und ist bei Joel.
Runde 2 ist GESCHRIEBEN, ABER NIE GELAUFEN: der Code übersetzt für das Testspiel, keine einzige Szene wurde gesehen. Keine Windows-DLL gebaut (Commit mit [skip ci]), kein Paket.

## Joels Wünsche im Wortlaut
30.12., 14:00 Zürich, mit seinen Nachträgen ("am boden ..." und "am tot boden"), letzte Fassung:

> Okay die ragdoll muss auf treffer reagieren, heisst wenn ein npc getroffent wird in die beine oder so taumelt er, genau so bei der schulter usw. Der ragdoll fühlt sich beim hochheben mit würgegriff noch sehr leicht and fast schon federleicht, der körper ist solala aber die arme und beine schwingen zu stark herum. Näher am referenz material bringen. Bei machtblitzen sollen die npcs entweder rumtwitchen oder die balance langsam verlieren und danach am boden twitchen. bei einem treffer mit blaster taumelt er und probiert sich wieder zu balancieren. Schau für mehr referenz wie red dead, max payne und gta 4 die ragdoll gemacht haben denn das ist alles die gleiche engine, the force unleashed übrigens auch, bei einer kante oder einem anderen npc stehen neben dran soll er ihn packen wenn er in der luft würgend schwebt. in der luft soll er sich auch nicht so stark bewegen mit armen und beinen. Mache es 1 zu 1 wie im referenz und wie beschrieben. /god-prompt, am tot boden sollen die ragdoll weiterhin packbar sein mit dem würgegriff und sollen auf push und pull reagieren.

Lesart (Annahme): "am tot boden" = auch tote Körper am Boden.

Frühere Wünsche aus dem Thread, weiter gültig:

> was kommt als nächstes in die planung? muss sagen deine neuen gameplay vorschläge sind lahm. Wie bauen wir ragdolls ein wie von the force unleashed? es gibt einen dude auf jkhub welcher WIP ragdoll physiccs hat und diese sehen progressiv besser und besser aus. am anfang hatte der körper mühe mit der kollision und später wurde er immer besser mit der ragdoll. Sie haben selbst lebend in der luft ragdolled und wenn man sie rumgeworfen hat, die ragdolll hat sich auch an kanten geklammert und an anderen gegner. Bei treffer auf die richtige stelle hat sich die ragdoll auf die getroffene stelle gefasst etc. Schau nach wie man das auch einbauen könnte.

> hier hast du das referenz material es solll am ende mindistens so aussehen

(Video: `/mnt/project-files/referenzen/ragdoll/Jedi Academy ragdoll physics 9.mp4`, ffmpeg mit `-map 0:0`)

> wichtig ab jetzt nur noch neue dateien herausgeben nicht immer die gesamte mod. Poste sie immer hier im grund chat die pakete damit ich sie richtig sehe und es nicht untergeht so sparen wir kosten und tokens was meinst du?

> Bitte mache es als option im spiel wie das mb combat. wenn du fertig bist

(Option "Living Ragdolls" ist seit Runde 1 gebaut.)

God-Prompt zu diesem Auftrag: spielgefuehl (N07), von Claude gewählt.

## Fertig
- Video Bild für Bild: Schüsse = er bleibt zuerst stehen, krümmt sich, sinkt nach mehreren Treffern zusammen. Würgegriff = wird vom Boden gepackt, hängt schwer, Beine schwingen als Ganzes mit, wird geschwenkt und geworfen. Schüsse und Würgegriff als Bögen angesehen, die Blitz-Stelle (21 bis 24 s) nicht einzeln.
- Recherche Euphoria (Verhalten und Werte, SHVDN-Doku zu NaturalMotion): Vorausschau 0,2 s; nach Treffer 0,4 s schlaff; Hand nach 0,2 s an die Wunde; Schmerzkrümmung 0,2 s rein, 1,5 s raus; Beinverletzung 0,4 s, Bein auf 30 % Kraft; Blitz: Richtungswechsel alle 0,1 s, grosser Ruck alle 1 bis 2 s. Quellen: https://docs.ragecoop.com/SHVDN/GTA.NaturalMotion.html (Seiten ShotHelper, StaggerFallHelper, ConfigureShotInjuredLegHelper, ElectrocuteHelper), https://gta.wiki/w/Euphoria
- Code-Stand zusammengeführt mit v2.86 und v2.86b (Branch 3y7cz5, e89b284). NICHT drin: Jedi-Tempel v2.87 (zliefa).

## Nur geschrieben, ungetestet
Fast alles in `code/game/g_openworld_ragdoll.inc` (im `openworld-u8.patch`):
- **Taumeln** `RD_Taumel`, `RD_TaumelOben`, `RD_Stolper`: Hüfte als Pendel über zwei Füssen, die in der Welt stehen, echte Schritte, Knie aus der Fussstellung gerechnet, Oberkörper bleibt Physik. Bein = knickt ein und hinkt, Schulter = dreht weg, Brust/Bauch = Schritte und Krümmen. Zu weit weg, über 9 Schritte oder kein Boden = fällt. Endgegner fallen nicht, geschützte Figuren stolpern nicht über Kanten. Schwertkämpfer reagieren auf Schüsse schwächer.
- **Blitze** `RD_Zucken`, `RD_Blitz`, Anfang von `OWRD_Treffer`: 60 % verlieren langsam die Balance, sonst Zucken im Stand und dann Sturz, am Boden Nachzucken (lebend 2,8 s, tot 2,0 s).
- **Würgegriff schwer** `OWRD_Griff`, `OWRD_VorPmove`: Feder mit begrenzter Kraft, Körper hängt unter dem Hals, Glieder gedämpft, müde Tritte statt Strampeln. In der Luft kein Rudern mehr.
- **Packen im Griff** `RD_Haende`, `RD_Kante`: eine Hand greift Kante oder Nachbarn, die andere bleibt am Hals. Der Nachbar taumelt mit und wird erst bei starkem Zug umgerissen.
- **Tote am Boden** `RD_Weck`, `OWRD_Leiche`: schlafende Körper wachen bei Push/Pull und Griff auf. Zielhilfe für den Griff auf Tote. Gefundene Ursache im Code (nicht im Spiel nachgestellt): ein eingeschlafener Körper nahm Stösse nie an.
- Haken: `wp_saber.cpp` (ForceGrip, ForceGrasp, beide Griff-Läufe; Tote nehmen keinen Würgeschaden und reissen sich nicht los), `g_active.cpp` (Taumelnde laufen und schiessen kurz nicht).
- Testszenen in `wip/v288-ragdoll/testspiel/szenen.py`: t_schulter, t_bein, t_brust, t_bauch, t_salve, blitz, blitzk, grnach, stoss, echt (echte Machtkräfte), dazu griff, kante, ander, grtot, viele aus Runde 1.

## Fehlt
1. Szenen laufen lassen, ansehen, mit dem Video vergleichen, Werte nachziehen. Auch prüfen: alte Szenen, 0 Abstürze, Schalter an/aus, Laden, Zeit je Körper.
2. Knöpfe auf der Werkstatt-Seite "Körper" für Blitz und Taumeln (Idee, nicht begonnen).
3. Neuesten Stand einmergen, freie Versionsnummer nehmen (`/channel_private/mod-codestand.md`), Holonetz-Seite "Neu in dieser Version", LIESMICH, DLL-Bau, Paket nur mit geänderten Dateien seit v2.82, Whiteboards 10 und 11, Gedächtnis.
4. Ergebnis an Joel mit drei sichtbaren Dingen samt Ort und 10/10-Check.

## Fallen
- Der letzte Testlauf endete viermal mit Code 3, "could not load OpenGL subsystem". Ursache nicht untersucht. Vermutung: der virtuelle Bildschirm (Xvfb :71 bis :74) lief nicht, `t.sh` startet ihn nur, wenn `/tmp/.X11-unix/X7N` fehlt. Es sagt also nichts über den neuen Code.
- Arbeitsordner `/home/user/work` und `/tmp` gibt es im neuen Thread nicht. Aufbau des Testspiels: `plan/uebergabe-v2.85.md`. Hilfsskripte liegen jetzt in `wip/v288-ragdoll/helfer/` (bau, vier, lauf, sichern, merge3 = 3-Wege-Merge des Codes) und rechnen mit den alten Pfaden.
- Jeder Push mit geändertem Patch ohne [skip ci] baut die DLL. Der neue Branch muss dafür in `.github/workflows/md-mb2.yml` stehen. Während des Baus nichts pushen.
- `patchwindows.sh` muss "passt" melden.
- Physikfallen aus Runde 1 (90-Grad-Wurzel, Engine-Glättung, Stösse nach Masse skalieren, Paare nur als Tempo koppeln): `plan/uebergabe-v2.85.md`.
- `RD_Neu` ersetzt den Datensatz und erhöht `marke`: Zeiger danach neu holen.
