# Expertenrunde 13: Schüler, Vaders Prüfung, Sicherheitsdroide (16.12.2026)

## Fachbegriffe (Joels Worte → Fachbegriff)
- „Schüler rufen wie das Pferd in Red Dead" → **Companion Summon / Mount Call**: Begleiter kommt aus dem Off angelaufen, nie Pop-in.
- „Jedi zur dunklen Seite umdrehen" → **Corruption Arc / Persuasion Check**: mehrstufiger Dialog, falsche Antwort bricht ab.
- „Länger, mehr Wellen" → **Gauntlet / Wave Encounter**: Abfolge eskalierender Kampfstationen mit Atempausen (Pacing).
- „Vader testet dich" → **Boss Gate / Trial Encounter**: Bosskampf, den man nicht gewinnen muss (Vader bricht ab).
- „Sicherheitsdroide" → **Security Droid Sentry**: Wachposten-NPC einer Fraktion, hier NRSD.

## Expertenteam-Review (kurz)
- **Lore:** Vaders Flaggschiff in der Imperiumszeit = *Devastator* (Kanon). Gefangene Jedi als Diener Vaders = Inquisitoren-Ursprung, passt. Ila Shen als Padawan bei Order 66, zehn Jahre auf der Flucht: passt zur Ära der Kampagne. Regel der Zwei: Vader warnt („der Imperator duldet nur zwei"), das macht den Schüler zum Risiko statt zum Gratis-Bonus.
- **Leveldesign:** Nar Shaddaa raus (Klippen). Arena Mos Eisley = flache Grube, keine Absturzkanten. Vaders Karte mp_Imp_Exec: Hangar (groß, Wellen), Treppe, langer Gang, Hauptgang, Brücke (Vader am Fenster). Gemessen in der BSP. Executrix (ROisd1sp) war zu klein: nur ein Gang und die Brücke.
- **Kampf-Pacing:** 8 Stationen, nie mehr als 4 Gegner gleichzeitig, Steigerung Droiden → Purge → Sturmtruppen → Inquisitoren → Gefallene → gemischt → Gefallene → Großinquisitor → Vader.
- **Systeme:** Schüler stirbt nie (verwundet, 3 Min Pause), keine Endlosschleifen, alles weg bei Kartenwechsel.
- **Risiko:** Movie-Duels-Figurennamen nicht lesbar (Pack zu groß zum Kopieren). Lösung: Suche per Namensteil + Liste openworld/npc_liste.txt beim ersten Start, danach exakte Namen.

## Weitere Ideen (nicht gebaut, zur Auswahl)
1. **Schüler-Treue** (Wert −10 bis +10): sanfte Antworten machen sie zweifelnd, harte gehorsam. Bei niedriger Treue: Verrat-Mission (sie stellt dich, wie Starkiller Vader).
2. **Schüler-Training** im Versteck: 3 Lektionen (Wut, Macht-Würgen, Klingenform), jede schaltet eine Kraft für sie frei.
3. **Schüler-Missionen über das Holonetz**: sie meldet Spuren (Jedi-Flüchtling, Holocron-Splitter), du entscheidest, ob ihr gemeinsam geht.
4. **Sidious-Prüfung**: der Imperator verlangt, dass du sie tötest oder versteckst (Regel der Zwei). Großer Entscheidungsmoment für Kampagne 5.
5. **Rückfall zum Licht**: Mit genug hellen Antworten kann sie wieder zur Jedi werden und geht (oder rettet dich in einem Finale).
6. **Sicherheitsdroiden mit Persönlichkeit**: trockene Sprüche wie K-2SO beim Scannen, Bestechung geht nicht, Täuschung mit Ausweis schon.

## Gemini-Prompt (kopierbar, für Deep Research)
```
<role>Star-Wars-Lore-Experte und Game-Designer für Begleiter-Systeme.</role>
<context>Mod für Jedi Academy (Movie Duels SP), Imperiumszeit, Spieler ist Sith/Inquisitor. Gebaut: gefallene Jedi wird Schülerin (Sith-Eradicator-Rüstung), Ruf über Holonetz wie Pferd in Red Dead, Vaders Prüfung auf der Devastator.</context>
<task>1) Prüfe die Lore: Gibt es im Kanon/Legends Sith oder Inquisitoren mit geheimen Schülern in dieser Zeit, und wie reagierten Sidious/Vader? 2) Schlage 5 Schüler-Missionen vor (je Ort, Ziel, Entscheidung, Folge), lore-treu, max. 4 Gegner gleichzeitig. 3) Schlage ein Treue-System mit 3 Stufen und je einem Story-Ereignis vor.</task>
<rules>Keine Verzerrung der Lore, Legends erlaubt mit Quelle. Bekannte Figuren höchstens einmal. Keine Massenschlachten.</rules>
<output_format>Deutsch, Stichpunkte, je Punkt Quelle (Wookieepedia-Artikel).</output_format>
```
