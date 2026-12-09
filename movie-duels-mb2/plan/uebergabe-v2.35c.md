# Uebergabe Open World v2.35c (Thread "Open World v2.35 bauen und Testnotizen", geschlossen 9.12.)

## Stand
- Branch: claude/project-thread-t2aqez (Repo spitonyagrave-bot/Elden-Combat-Mod-for-Skyrim-).
  Code commit 7f9a3c4 (openworld-u8.patch + mb2-u8.patch v41), DLL-Build 53e7024 (movie-duels-mb2/build-u8/).
- Ausgeliefert, alles UNGETESTET im Spiel: OpenWorld-v2.35.zip, v2.35b.zip, v2.35c.zip, Sternkarte-v19.zip, Sternkarte-v20.zip
  (in /mnt/project-files/movie-duels-openworld/).
- Daten (Listen, dialoge.txt, ext_data, sternkarte-gen.py v20): movie-duels-openworld/wip-v2.35/.
- Bau-Ablauf: base MD 2ee6492 + mb2-u8.patch + openworld-u8.patch; Workflow md-mb2.yml (workflow_dispatch auf dem Branch).
  Lokaler Baum /home/user/md (mb2 = HEAD, openworld = Arbeitskopie) ist im naechsten Container weg: Baum neu aus 2ee6492 + Patches aufsetzen.
- Details v2.35 / v2.35b / v2.35c: plan/uebergabe-v2.35.md (inkl. v2.35b- und v2.35c-Abschnitt).

## Was v2.35c enthaelt (Joel 9.12. 09:34)
- Story-Befehle UND freie Auftraege (OWE_F_FREI): Dialog-Antworten "[Story] ..." und "[Freier Auftrag] ...", Konsole ow_auftrag,
  Sternkarte v20 Seite 8 Knopf "Freier Auftrag". Freier Auftrag = ohne Kapitel, auf dem aktuellen Planeten, Bericht persoenlich.
- Nur Phase-2-Klone (md_clo_212th) in Missionen und Listen.
- Separatist in Klonkriegen: dreifache Klon-Patrouillen/Wachen auf Karten mit Klonen (OW_TypeWeight).

## Offene Fragen an Joel
1. Klone ignorieren sein Lichtschwert als Separatist (Coruscant, Darkside): Ursache NICHT verifiziert (Vermutung).
   Zwei moegliche Stellen geaendert (Klasse Klon machte ihn zum Freund; Republik-Ruf >= 50 beruhigte Klone).
   Gefragt: Steht seine Klasse auf "Klon"? Ergebnis seines Tests mit v2.35c abwarten.
2. Zwei Lichtschwerter (double hand, zweites aus): gelb/blau/cyan spielen alle denselben Sprungangriff (blau).
   Code gibt gelb FLIP_SLASH, blau/cyan FLIP_STAB; MD-U8-.sab haben kein jumpAtkFwdMove. Ursache unbekannt.
   Wir brauchen seine mb2_schlaglog.txt (Dokumente\My Games\MovieDuels\MD) nach je einem Sprungangriff pro Stance.
   Wunsch: cyan gerader Stich, lila Umdrehung, rot Launch, gelb eigener. Nichts bauen ohne verifizierte Ursache.
   Rot/Lila-Sprungangriff war gesperrt (verifiziert, in v41 gefixt, ungetestet).
3. Frage von Joel beantwortet: laufende/abgeschlossene Quests bleiben (alte Finales unveraendert, v2.35b).

## Testnotizen Joel (9.12.), Stand
- Quest-NPCs zu nah: v2.35b 550-1400 Einheiten, sichtbar beim Ankommen (ungetestet).
- Alle Punkte von 09:12 und 09:34 bearbeitet, siehe oben.

## Noch nicht gebaut (Runde 6 und Liste)
- Echte Fallen (Minen), Gruppendruck, Rang-Belohnungen, umgekehrte Jagd fuer Jedi im Exil.
- Vergessene-Wuensche-Liste: plan/vergessene-wuensche-stand-v2.32.md.
- Joel 9.12. 17:24 neu: Experten-Durchgang des ganzen Gameplay-Verlaufs (Endnutzer-Sicht), Luecken finden, Mindmaps.
