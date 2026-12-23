# Plan "Leben je Rolle" (23.12.2026), voraussichtlich v2.64

**PAUSIERT am 23.12., 02:53 UTC:** Joels Testnotiz zu v2.62 geht vor. Erst weiterbauen, wenn der Koordinator es sagt, dann auf dem neuen Stand (Dialoge, HUD, Crew ändern sich vorher).

Joels Wunsch: jede Rolle führt ihr eigenes Leben, mit passenden Missionen, ausgeschmücktem Tagesablauf und so viel Spass wie "Leben als Inquisitor". Alles mit Opus 5.6, am Stück.

## Vision in einem Satz
Du wachst auf, und dein Tag gehört deiner Rolle: Morgen, Mittag, Abend und Nacht haben je etwas zu tun, das nur zu dir passt, und was du tust, verändert die Leute um dich.

## Expertenrunde
| Rolle | Rat | Entscheidung |
|---|---|---|
| Spieldesign | Vier kurze Sachen am Tag statt einer langen Liste. Nichts verfällt hart. | Tagesplan mit 4 Punkten, offen bis zum nächsten Morgen, voller Tag gibt Bonus |
| Autor | Jede Rolle braucht einen Menschen, um den man sich sorgt. | Padawan, Zuflucht, vier Brüder, Akte und Schulden, Fäden |
| Lore | Nur erfundene Figuren, keine Kanon-Figur stirbt, Ära beachten. | Rat, Dooku, Vader nur als Stimme |
| Technik | Alles muss auf jeder Karte gehen, ohne Messung. | Aufgaben entstehen dort, wo du stehst, wenige NPCs |
| Bedienung | Nicht nerven. | Eine Zeile je Tageszeit, abschaltbar, alles in Holonetz [Mein Leben] |
| Balance | Rang 4 nach etwa 4 bis 5 Spieltagen. | Aufgabe 1, voller Tag 2, Auftrag 2, eigene Mission 4 Punkte |

## Gemeinsam
Tagesplan (sechs Arten: Duell, Rundgang, Ruhe, Wache, Gespräch, Beschatten), fünf Ränge mit Vorteil, zwei eigene Missionen je Rolle (Rang 2 und 4 hängen daran), Zuhause, alle bisherigen Aufträge zählen mit.

## Je Rolle
- **Jedi:** Padawan Nima Sool kommt fest in die Crew, lernt Klinge, Ruhe und Herz von dir. Missionen: Der leere Platz, Die Prüfung.
- **Exil:** Verdacht steigt, wenn man deine Klinge sieht. Bei 100 kommt der Jäger (Daro Keth, wenn er lebt). Zuflucht wächst. Missionen: Sechs Stufen (Nima nach Order 66), Das Licht im Fenster.
- **Klon:** Trupp Rest mit Kelle, Muetze, Zahl und Flick, sie kommen mit und werden verwundet statt zu sterben. Missionen: Vier Betten, Was im Kopf ist (Hemmchip).
- **Kopfgeldjäger:** Schulden beim Hutten mit Zins, Akte mit drei Spuren, dann Zugriff: lebend, tot oder laufen lassen. Rivalin Ishka Rhal. Missionen: Der Mann, den es zweimal gibt, Dein eigener Zettel.
- **Sith:** drei Fäden (Angst, Gier, Macht), Gunst des Meisters gegen dein Geheimnis. Missionen: Der dritte Stuhl, Was der Meister fürchtet.
- **Inquisitor:** bekommt denselben Tagesplan dazu.
- **Crew:** BX-41, Jarek, Schuss und Zamba erkennen deine Rolle.

## Annahmen (jederzeit änderbar)
1. Ein Tag bleibt bei 15 Minuten. 2. Nima stirbt in keinem Fall, sie überlebt Order 66. 3. Zuflucht ist die Enklave auf Dantooine. 4. Ohne Fraktion bist du Kopfgeldjäger, wie bisher.

## Neu von Joel (über den Koordinator, 23.12.): der Jedi-Meister
- Als Jedi will Joel einen Jedi-Meister als Mentor und Begleiter, nicht als Schüler.
- Er ist auf Yavin, war eng mit Dooku befreundet und hat eigene Missionen, unabhängig von den bestehenden.
- Bei Order 66 wird er auf eine Mission geschickt, auf der man ihn nicht retten kann.
- Gebaut wird er im Thread "Testnotizen zu v2.62 umsetzen", nicht hier. Hier nur anschliessen.
- Offen vor dem Weiterbauen: Padawan Nima muss dazu passen. Vorschlag (nicht entschieden): der Meister steht im Mittelpunkt, Nima kommt erst mit höherem Rang dazu oder entfällt. Nach Order 66 trägt sie sein Andenken ins Exil.

## Stand des Codes
- Branch claude/project-thread-4159ic, Ordner movie-duels-mb2/wip/leben-v264: LIESMICH.md, g_openworld_leben.inc, leben-angefangen.patch.
- Entworfen: Tagesplan, Ränge, Trupp, Verdacht, Akte und Schulden, Netz, Anschlüsse in Dialog, Quest und Marker. Noch nicht kompiliert.
- Noch gar nicht geschrieben: leben.txt, quests_leben.txt, Dialoge, Szenen, Nima, Crew erkennt die Rolle.

## Missionsentwürfe (je Rolle 7 und 8)
- Jedi 7 "Der leere Platz": Nima ist nach Geonosis gegangen, um das Schwert ihres gefallenen Meisters zu holen. Garten im Tempel, dann duel_geonosis_battle.
- Jedi 8 "Die Prüfung": duel_onderon_palace, Geiseln, Nima entscheidet nach dem, was sie von dir gelernt hat.
- Exil 7 "Sechs Stufen": Dantooine, im Keller der Enklave versteckt sich Nima. Exil 8 "Das Licht im Fenster": Domm verrät die Zuflucht für seine Tochter Linn, Rettung auf dem Carrack.
- Klon 7 "Vier Betten": Venator, dann duel_utapau, Sanitäter Flick bleibt bei den Verwundeten. Klon 8 "Was im Kopf ist": Kamino, Zahl und der Hemmchip (setzt wert hemmchip).
- Jäger 7 "Der Mann, den es zweimal gibt": Nar Shaddaa, Mos Eisley, Rivalin Ishka Rhal. Jäger 8 "Dein eigener Zettel": der Hutte setzt ein Kopfgeld auf dich, am Ende die Schuldbücher.
- Sith 7 "Der dritte Stuhl": Senat, Coruscant Heights, Rivale Maro Thek. Sith 8 "Was der Meister fürchtet": Golf der Seelen, Geist Veshara, zerstören oder heimlich behalten.
