# Expertenrunde 12: 5 Kampagnen x 5 Missionen (16.12.2026)

Auftrag Joel: je 5 Missionen für Jedi Klonkriege, Sith Klonkriege, Jedi im Exil (Imperium, Klone), Klon, Sith Imperium (Sturmtruppen).
Korriban (sith1) ist Sith-Imperium 1. Neu: 24 Missionen. Ein Paket, nur ausliefern wenn geprüft.

## Recherche (Quellen)
- Witcher 3 / Cyberpunk (GDC 2023): Information zurückhalten, Gefühl vor Spektakel, echte Zwickmühlen, Folgen sichtbar machen (auch verzögert), nicht überladen.
  https://www.gamedeveloper.com/marketing/10-key-takeaways-from-the-quest-design-of-cyberpunk-2077-and-the-witcher-3
- WoW (Kaplan, GDC): Rätsel gehört in die Story, nicht in die Aufgabe; Aufgaben konkret; kurze Texte (max ~500 Zeichen); keine Laufwege zurück; nie zwei gleiche Aufgaben hintereinander; selbst spielen.
  https://www.gamedeveloper.com/game-platforms/gdc-learning-from-i-world-of-warcraft-i-s-quest-design-mistakes
- Quest-Lebenszyklus: Anfang, Verfolgung, Auflösung; die Mitte bringt neue Info oder Komplikation; jede Figur hat einen Grund.
  https://thomasguana.substack.com/p/what-makes-a-quest-worth-doing
- Jedi Outcast Kritik: "Sturmtruppen-Schränke und Farbschlüssel" altern schlecht; Lichtschwert muss sich verdient anfühlen.
  https://www.denofgeek.com/games/jedi-knight-ii-jedi-outcasts-worst-levels-made-it-a-great-star-wars-game/

## Regeln der Runde (alle Experten einig)
1. Jede Mission: Intro-Film mit Auftraggeber (Holo), 4-6 Stationen, eine Wendung in der Mitte, Höhepunkt (Duell oder Entscheidung), Epilog-Schnitt.
2. Stationsfolge nie zweimal gleich hintereinander (Kampf, Spur, Kontrolle, Gefangener, Sabotage, Eskorte, Halten ... wechseln).
3. Pro Mission genau EINE große Wahl. Ihre Folge erscheint in einer späteren Mission derselben Kampagne (Wert im Spielstand).
4. Max 4 Gegner gleichzeitig, keine Söldnerhorden, benannte Figuren nur lore-passend. Kanon-Figuren sterben nie gegen den Kanon (Ventress, Vizsla, Cad Bane, Großinquisitor entkommen).
5. Texte kurz (Ziel 1 Satz, Szenenzeilen max 2 Sätze). Stimmen: KI-Stimme folgt (Tageslimit), bis dahin Untertitel.
6. Missionen ändern nie Ära/Fraktion des Spielers. Keine Zufallsfiguren in Missionen.

## Technik (Experte Technik)
- Szenen-Speicher 96 -> 256, Zeilen 2048 -> 12288, Quest-Speicher 96 -> 192, Quest-Szenen 96 -> 256.
- Neue Szenenzeile "nur wert NAME N | ZEILE": Zeile läuft nur, wenn der Wert genau N ist (Folgen früherer Wahlen).
- Missionsliste aus Datei: Zeile "mission WORT KARTE" im Quest-Block; ow_mission WORT startet jede Mission.
- Stationsorte: wo Karten vorliegen von Hand (rm_NAME_stationen.txt), sonst automatisch entlang des Laufnetzes (Motor v2.39).
- Sternkarte: Seite "Missionen" mit 5 Kampagnen x 5 Knöpfen.

## Kampagne A: Jedi, Klonkriege — "Die Klinge im Schatten"
Faden: Ein Separatisten-Spion ("Der Schatten") verrät Republik-Pläne. Ventress jagt dieselbe Liste.
| # | Karte | Titel | Kern | Wahl -> Folge |
|---|---|---|---|---|
| jedi1 | duel_geonosis_hangar | Funken über Geonosis | Obi-Wan schickt dich: Droidenhangar sabotieren, gefangenen Klontrupp befreien. Wendung: Ventress stiehlt die Daten. | Ventress verfolgen (Sergeant Hatch fällt) ODER Trupp retten (Hatch lebt, hilft in jedi5) |
| jedi2 | duel_kamino | Leck in Tipoca | Codes fließen ab. Zeuge, Terminal, Hinterhalt. Wendung: ein kaminoanischer Berater verkauft sie. | An den Senat ausliefern ODER Kamino richtet still (Spur in jedi4 kürzer, aber Klone verhört) |
| jedi3 | duel_theed | Die Senatorin | Senatorin Ivra Tal (erfunden) eskortieren, Attentäter (Droiden). Wendung: ihr Berater ist "Der Schatten"-Kontakt. | Öffentlich entlarven ODER als Doppelagent umdrehen (Zugangscode in jedi5) |
| jedi4 | duel_mandalore_night | Die Nacht von Sundari | Death Watch versteckt ein Separatisten-Relais. Mandalore ist neutral. | Herzogin Satine informieren ODER heimlich zuschlagen (Propaganda gegen Republik) |
| jedi5 | duel_tradefed | Das Herz des Schattens | Entern, Hatch/Doppelagent helfen je nach Wahl, Duell Ventress (sie entkommt). Die Liste nennt einen Namen zu hoch im Senat. | Liste an den Rat ODER an Kanzler Palpatine (dunkle Ironie, Moral) |

## Kampagne B: Sith, Klonkriege — "Der Schüler des Grafen"
Faden: Du bist Dookus Dunkler Akolyth. Ventress sieht in dir ihre Ablösung.
| # | Karte | Titel | Kern | Wahl -> Folge |
|---|---|---|---|---|
| sithk1 | duel_geonosis_arena | Die Arena | Dooku prüft dich: Klon-Gefangene, ein Padawan in Ketten. Wendung: Ventress lässt den Padawan frei, um dich zu blamieren. | Padawan töten ODER als Köder laufen lassen (er führt dich in sithk4 zum Tempel-Kontakt) |
| sithk2 | duel_jabba | Der Hutten-Pakt | Dooku will Hutten-Routen. Ein Republik-Gesandter verhandelt schon. | Gesandten beseitigen ODER Jabba bestechen (Credits) und Gesandten bloßstellen |
| sithk3 | duel_mandalore | Die Todeswache | Pre Vizsla will Stärke sehen: Prüfung gegen seine Krieger. Wendung: Ventress sabotiert. | Vizsla Ventress' Verrat zeigen ODER schweigen und eigenen Vorteil sichern |
| sithk4 | duel_jeditemple | Der Holocron-Raub | Mit Cad Bane in den Tempel (Kanon: Sidious heuert Bane an). Archiv, Wachen, Flucht. | Bane die Beute lassen ODER ihn ausbooten (Bane-Kopfgeld auf dich) |
| sithk5 | duel_mustafar | Der Befehl | Sidious befiehlt Dooku: Ventress muss weg (Kanon S3). Du bist die Klinge. Duell, sie entkommt in den Lavastrom. | Dooku belügen (sie ist tot) ODER Wahrheit melden; Sidious deutet die Regel der Zwei an |

## Kampagne C: Jedi im Exil, Imperium (Klone) — "Die letzten Lichter"
Faden: Nach Order 66. Ein machtsensitives Kind, ein Leuchtfeuer für Überlebende, Inquisitoren auf deiner Spur.
| # | Karte | Titel | Kern | Wahl -> Folge |
|---|---|---|---|---|
| exil1 | mos_eisley_trap_v1 | Kein Ort zum Verstecken | Klon-Streife sucht ein machtsensitives Kind. Kontrolle ohne Lichtschwert. | Dich zeigen und kämpfen (Inquisitorin jagt dich ab exil3) ODER List (Kind entkommt leise) |
| exil2 | duel_dantooine_enclave | Das Leuchtfeuer | Verlassene Enklave, Kenobis Warnsignal (Kanon). Purge Trooper durchsuchen sie. | Warnung weiter senden (rettet andere, verrät Standort) ODER löschen |
| exil3 | ffa_bespin_city | Passage nach Bespin | Schmuggler-Pass kaufen, ISB-Agent verrät. Zweite Schwester. | Schmuggler opfern ODER mit ihm fliehen (Schuld bei Hondo in exil4) |
| exil4 | cavrilhu | Hondos Preis | Hondo Ohnaka hat einen Jedi gefangen und will verkaufen. | Mit Kyber bezahlen ODER befreien mit Gewalt (Hondo nachtragend) |
| exil5 | ISF | Die Festung | Gefangene Jedi aus imperialer Festung holen, Großinquisitor-Duell (er flieht). Vader kommt: Flucht. Das Kind aus exil1 meldet sich. | Gefangene retten ODER Archiv der Inquisition stehlen |

## Kampagne D: Klon, Klonkriege — "Nummer und Name"
Faden: Du bist ein Klon (Name "Wick"), dein Trupp: Bolt, Brille, Sarge. Von Kamino bis Order 66.
| # | Karte | Titel | Kern | Wahl -> Folge |
|---|---|---|---|---|
| klon1 | the_citadel | Die letzte Prüfung | Abschlusstest auf Kamino. Shaak Ti schaut zu. Brille bleibt zurück. | Brille helfen (Zeit verloren) ODER Test bestehen (Brille wird Wartungsklon) |
| klon2 | duel_geonosis_battle | Sand von Geonosis | Erste Schlacht. Stellung halten, Verwundete. Befehl: Rückzug, Verwundete bleiben. | Gehorchen ODER Verwundete holen (Sarge lebt, Rüge) |
| klon3 | 2010_16a | Landurlaub | Unterwelt Coruscant, Bar. Kopfgeldjäger Embo entführt Bolt. | Bolt befreien ohne Aufsehen ODER mit Gewalt (Fahndung) |
| klon4 | duel_kamino | Was Fives wusste | Nach Fives' Tod findest du seine Aufnahme über die Chips. | Aufnahme behalten und Chip entfernen lassen ODER löschen |
| klon5 | duel_utapau | Befehl 66 | Auf Utapau unter Cody. Der Befehl kommt (Kanon: Kenobi stürzt). | Ohne Chip: verweigern (Deserteur) ODER feuern; mit Chip: du feuerst, der Epilog zeigt deinen Trupp |

## Kampagne E: Sith, Imperium (Sturmtruppen) — "Das Flüstern"
Faden: Der Holocron aus Korriban flüstert. Er führt nach Malachor.
| # | Karte | Titel | Kern | Wahl -> Folge |
|---|---|---|---|---|
| sith1 | duel_korriban_sith_academy | Das Flüstern im Tal | FERTIG (v2.42e/v2.43c). Fünfter Bruder: töten / dienen / zum Imperator. | wert sith1_grau 1/2/3 |
| sith2 | 2010_16 | Der Pass-Schmied | Coruscant-Unterwelt: chiploser Klon-Fälscher macht Pässe für Jedi. ISB-Agent Vell verrät. | Fälscher dem ISB geben ODER ihn für dich arbeiten lassen |
| sith3 | ffa_ns_streets | Die Auktion | Trandoshaner versteigert eine Jedi. Crimson Dawn (Maul-Holo) bietet mit. | Jedi kaufen und verhören ODER Auktion sprengen |
| sith4 | duel_vad_castle | Vaders Prüfung | Vader prüft dich im Duell (bis 30 %). Fragt nach dem Fünften Bruder. | Lügen ODER Wahrheit (Folge aus sith1) |
| sith5 | duel_malachor_trayus_academy | Das Flüstern von Malachor | Der Holocron führt zum Sith-Tempel. Rivalin Siebte Schwester (oder Fünfter Bruder, wenn er dir dient). | Holocron dem Imperator ODER behalten ODER zerstören |

## Offene Punkte (nicht blockierend)
- Ob die Modellnamen (z.B. md_ventress, md_dooku_tcw, md_cadbane) in deiner Installation passen: Vermutung ja, weil der Mod sie schon nutzt; jede Figur hat Ersatzmodelle.
- Laufnetz auf Duell-Karten ungeprüft: Stationen können eng liegen. Test im Spiel nötig.
- Stimmen: nur Untertitel, KI-Stimmen folgen mit Tageslimit.
