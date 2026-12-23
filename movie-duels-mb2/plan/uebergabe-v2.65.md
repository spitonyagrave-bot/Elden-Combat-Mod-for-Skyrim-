# Uebergabe v2.65 "Laeden, Dienste, Gegenstaende" (23.12.2026)

Branch `claude/project-thread-19rfzu` (enthaelt v2.64c). Patch `openworld-u8.patch` liegt auf 2ee6492 + mb2-u8.patch.
Daten: `/mnt/project-files/spieldateien/zzz_OpenWorld-v2.65.pk3` (`shaders/ow_schutz.shader` bleibt die LETZTE Datei).
Paket: `/mnt/project-files/pakete/OpenWorld-v2.65-Laeden-und-Dienste.zip`.

## Code
- `g_openworld_laden.inc` (OWLA_): Preise, Einstecken, Lehrer, Arena, Tresor, Schiff, zweiter Atem, "Laeden und Dienste hier", Platzhalter `$la...`.
- `g_openworld_sabacc.inc` (OWLA_Feil*, OWSA_): Feilschen und Sabacc. `g_openworld_dinge.inc` (OWDI_): Gegenstaende und Fracht.
- Haken: OWD_BuildEffective (Preis), OWD_Run (Stammkunde), OW_DialogInput (OWLA_Taste), OWB_Expand, OWE_StoryFrame (Duell-Art 16 Lehre, 17 Arena), OWC_Toedlich, G_Damage, OWLD_Hitze.
- `OW_HoloObjekt(dialog, titel)`: Gegenstaende sprechen ueber den Holo-Droiden. `OWD_Wechsel`: anderes Gespraech mit derselben Person und zurueck.
- Dialogworte: `laden WORT [N]`, `braucht laden WORT`. Gespeicherte Zahlen: `la_*`. Konsole: `ow_laden`, `ow_laden befehl WORT ARG`.

## Daten
- `openworld/laden.txt` (Aufbau steht oben in der Datei), `ensembles_laden.txt` (Plaene wechseln je Spieltag), Dialoge `la_*` am Ende von `dialoge_dienste.txt`.
- Trenner ist " | " MIT Leerzeichen, "A|B" ohne Leerzeichen ist eine Liste.
- Neue Preise: Kauf mindestens Verkauf geteilt durch 0.75, sonst entsteht eine Geldmaschine (guenstigster Faktor 78 Prozent).
- Pruefen: `wip/v265/tools/check65.py` (wie check64, kennt `laden`), `wip/v264/tools/check_shader.py`.

## Testspiel
- `wip/v265/testspiel`: `testlauf65.patch` auf den Code legen, `kisten.py` macht Ersatz-Kisten, `cfg65/` sind die Laeufe.
- `ow_tmenu npc NAME | ort DIALOG | liste | wahl TEXT | ding N | fracht | ziel | gegner 1 | treffer N`.
- Durchgespielt: Kaufen, Verkaufen, Angebot, Feilschen, Erwischt, Einstecken, Sabacc, Lehre, Arena mit Wette, Fracht, Terminal, Werkbank, Paket, Mechaniker-Umbau, zweiter Atem.
- Nicht durchgespielt: Taxi, Bett, Tresor, Fracht-Wendungen, Geldverlust beim Fallen, Aussehen der Modelle (fehlen hier).

## Fallen
- `pl->enemy` ist beim Spieler auch bei Unbeteiligten gesetzt: immer `OWCR_Kampf(pl)` nehmen.
- Gibt OWC_Toedlich true zurueck, bleibt genau 1 Leben. Mehr erst im naechsten Bild geben.
- Oeffnet ein Tastendruck ein Gespraech, muss derselbe Druck geschluckt werden, sonst waehlt er die erste Antwort.

## Offen
- Absturz an der roten Holowand (Station): wartet auf absturz.txt. Adressen mit `build-u8/MovieDuels-gamex86_64.map.gz` aufloesen.
- Bewusst weggelassen: Dejarik, Bauplaene, Lager-Kiste (kommen mit Inventar, Paket 5), Speeder-Rennen, Trainer fuer Begleiter.
- Annahmen: 10 Prozent Verlust (hoechstens 300), Hausverbot einen Tag, Figuren in Mos Espa unveraendert.
