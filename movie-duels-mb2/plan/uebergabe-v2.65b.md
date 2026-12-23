# Uebergabe v2.65b "Force Crush und Ego-Ansicht" (23.12.2026)

Branch `claude/project-thread-jdwsi4` (enthaelt v2.65). Patch `openworld-u8.patch` liegt auf 2ee6492 + mb2-u8.patch.
Daten: `/mnt/project-files/spieldateien/zzz_OpenWorld-v2.65b.pk3` (`shaders/ow_schutz.shader` bleibt die LETZTE Datei).
Paket: `/mnt/project-files/pakete/OpenWorld-v2.65b-Force-Crush-und-Ego-Ansicht.zip`.

## Force Crush: `code/game/g_openworld_crush.inc` (OWF_)
- Im Griff (FP_GRIP oder FP_GRASP) Angriff druecken: sofort tot, MOD_CRUSH, Knochenbruch am Opfer UND am Spieler.
- Normal ist die zerdrueckte Kehle. Der umgedrehte Kopf kommt nur mit Q_irand(1, 12) == 1 (Joel: seltene Ueberraschung wie die Nachlade-Animationen in Battlefield 4).
- Droiden sind jetzt greifbar (OWF_DroideGreifbar): die Haelfte platzt, die Haelfte faellt mit Funken um. Droideka nur ohne Schild. Nicht greifbar: MARK1, AT-ST, grosse Geschuetze.
- Kein DAMAGE_NO_PROTECTION: Figuren, die die Geschichte braucht, ueberleben.
- Nach einem Crush muss der Griff neu gedrueckt werden, der Klick loest keinen Schwerthieb aus.
- Kopfhaltung: OWF_Kopf, aufgerufen in cg_players.cpp vor den Kopfwinkeln.

## Ego-Ansicht: `code/cgame/cg_ego.inc` (OWE_)
- `ow_ego` 1 neu / 0 alt, `ow_visier` 1 mit / 0 ohne Iron Sight. Holonetz: Einrichten, "Ansicht und Iron Sight" (Dialogwort `ansicht`, Text `$ansicht`).
- Kein eigenes Waffenmodell: Es ist der echte Koerper. Er wird im Bild so gedreht und geschoben, dass die Waffe richtig liegt. Lauf, Kimme und Mitte misst OWE_Waffe aus der .glm, neue Waffen brauchen also keine Tabelle.
- Zweitangriff = Visier. Blocken + Angriff im Visier = zweiter Feuermodus. Scharfschuetzengewehr behaelt das Zielfernrohr, schwere Waffen haben kein Visier.
- ow_ego 1 schaltet cg_trueguns und cg_truebobbing ein, der alte Wert steht in `ow_ego_vorher` und kommt mit ow_ego 0 zurueck.

## Fallen
- CG_Player laeuft fuer ALLE Figuren: OWE_Bild darf den Verlauf nur beim Spieler anfassen, sonst ist jede Glaettung weg.
- Nach einem Animationswechsel 160 ms warten (`poseSeit`), sonst schwenkt der Koerper quer durchs Bild.

## Testspiel: `wip/v265b/testspiel`
- `sync.sh` (Code in den Linux-Testbau), `sp.sh SEK CFG KARTE`, `mon.sh` (Bogen nach /tmp/m.jpg). `testcrush.npc` nach ext_data/npcs.
- Echte Waffen- und Spielermodelle lassen sich aus Joels Spielordner (nur lesen) holen. Nicht weitergeben, nicht ins Repo.
- MD_Assets2.pk3 (466 MB) ist zu gross zum Kopieren: Die Bewegungen im Testspiel sind die aus Jedi Academy, nicht die neuen von Movie Duels. Zwei Pistolen liefen mit einer Ersatz-Haltung.
- Gesehen: 11 Waffen an Huefte und im Visier, zwei Pistolen, Gehen, Ducken, Blick nach oben und unten, Crush mit Griff und Grasp, Kopf nach hinten, Kopf gedreht, Droide platzt, Droide faellt, Holonetz-Schalter.
- Klaenge: `wip/v265b/tools/klaenge.py` (selbst erzeugt), Paket: `tools/packen.py`.

## Naechstes
- v2.66 = Paket 4 (Reisen, Kopfgeld, Funk) in eigenem Thread. Neue Notiz von Joel geht vor.
