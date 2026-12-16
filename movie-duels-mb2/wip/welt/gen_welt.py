# v2.43 Weltszenen Baustein A: scenes (openworld/szenen.txt) + dialogues (openworld/dialoge.txt)
# Arrest scenes: max ~8 s. Quiet moments: live (no camera), subtitles only.
FEST = {
 'klon': ('Klon-Sergeant', 'Buerger', [
   ('Identitaetskontrolle. Ihre Papiere sind gefaelscht, Buerger.', 'Das ist ein Irrtum! Ich arbeite fuer einen Senator!'),
   ('Sie wurden mit Separatisten-Funkgeraeten gesehen. Haende hoch.', 'Ich repariere nur Funkgeraete! Fuer jeden!'),
   ('Sperrzone der Republik. Sie haben hier nichts verloren.', 'Ich wohne hier! Seit zwanzig Jahren!')]),
 'imp': ('Imperialer Offizier', 'Buerger', [
   ('Ihr Name steht auf einer Liste des ISB. Mitkommen.', 'Welche Liste? Ich habe nichts getan!'),
   ('Sie haben Rebellenflugblaetter verteilt. Wir haben Zeugen.', 'Das war ich nicht! Das muss ein anderer gewesen sein!'),
   ('Sperrstunde. Und Sie haben keine Genehmigung.', 'Meine Tochter ist krank, ich hole nur Medizin!')]),
 'droide': ('Kampfdroide', 'Buerger', [
   ('Roger roger. Sie sind verhaftet. Widerstand ist... aeh... zwecklos.', 'Ich zahle meine Steuern an die Konfoederation!'),
   ('Ihr Gesicht passt zu einem Fahndungsbild. Vermutlich.', 'Vermutlich?! Ihr seht doch alle Menschen gleich!')]),
 'unter': ('Schlaeger', 'Schuldner', [
   ('Der Hutte will sein Geld. Heute. Nicht morgen.', 'Ich brauche nur noch eine Woche! Bitte!'),
   ('Du hast in unserem Revier ohne Erlaubnis verkauft.', 'Niemand hat mir gesagt, dass das euer Revier ist!')]),
}
RAUB = [
 ('Dieb', 'Hey, Freund. Ganz ruhig. Die Credits. Alle.'),
 ('Dieb', 'Nicht schreien. Das Messer ist schneller als du. Credits her.'),
 ('Dieb', 'Schoene Gegend, oder? Gefaehrlich auch. Zahl, dann bleibt es schoen.'),
]
RUHIG = {
 'klon': ('Klon', [
   ('Hast du gehoert? Die Zweihunderteinundvierzigste kriegt neue Ruestungen.', 'Und wir? Wir kriegen neue Kratzer.'),
   ('Manchmal frage ich mich, was nach dem Krieg mit uns passiert.', 'Nicht fragen. Atmen. Weitermachen.'),
   ('Der General hat heute gelaechelt. Glaube ich.', 'Bei Jedi weiss man das nie so genau.')]),
 'imp': ('Sturmtruppler', [
   ('Wieder Doppelschicht. Der Kommandant hasst uns.', 'Der Kommandant hasst jeden. Das ist sein Job.'),
   ('Hast du das neue Zielsystem schon getestet?', 'Ja. Trifft trotzdem nichts.'),
   ('Meine Mutter fragt, wann ich heimkomme.', 'Sag ihr, das Imperium braucht dich. Das stimmt sogar.')]),
 'droide': ('Kampfdroide', [
   ('Roger roger. Patrouille beendet.', 'Wir haben aber noch gar nicht angefangen.'),
   ('Warum muessen immer wir vorne gehen?', 'Weil wir billig sind. Roger roger.')]),
 'unter': ('Passant', [
   ('Die Preise auf dem Markt steigen jede Woche.', 'Wenigstens ist das Bier noch billig. Und schlecht.'),
   ('Ich habe gehoert, ein Jedi wurde hier gesehen.', 'Pssst. Solche Sachen sagt man hier nicht laut.'),
   ('Mein Bruder fliegt jetzt fuer die Schmuggler.', 'Dann sieh zu, dass er nicht fuer die Hutten fliegt.')]),
}
sz = ['# ===== v2.43 Weltszenen (Festnahme, Raub, ruhige Momente). w1..w4 = die Leute der Szene. =====']
for seite, (wer1, wer2, lines) in FEST.items():
    for i, (a, b) in enumerate(lines, 1):
        sz += [f'szene welt_fest_{seite}_{i}', 'kamera w2 totale', 'warte 1.2',
               'kamera w1 nah', f'sag w1 als {wer1} dauer 3.2 | {a}',
               'kamera w2 nah', f'sag w2 als {wer2} dauer 3 | {b}',
               'titel ^3WELT:^7 Sprich mit ihnen, oder geh weiter.', 'ende', '']
for i, (wer, t) in enumerate(RAUB, 1):
    sz += [f'szene welt_raub_{i}', 'kamera w1 nah', f'sag w1 als {wer} dauer 3.5 | {t}', 'ende', '']
for seite, (wer, lines) in RUHIG.items():
    for i, (a, b) in enumerate(lines, 1):
        sz += [f'szene welt_ruhig_{seite}_{i}', f'sag w1 als {wer} dauer 3.5 | {a}',
               f'sag w2 als {wer} dauer 3 | {b}', 'ende', '']
open('szenen_welt.txt', 'w').write('\n'.join(sz) + '\n')

dl = r'''# =====================================================================
# v2.43 Weltszenen: Festnahme (Offizier/Wache und der Festgenommene) und Raub. Befehl "welt WORT".
# =====================================================================
dialog welt_fest
knoten start
zufall Weitergehen. Das hier geht dich nichts an.
zufall Abstand halten. Das ist eine Festnahme.
zufall Haben Sie ein Problem? Nein? Dann weiter.
antwort was | Was hat er getan?
antwort ende | [Ueberreden] Ich kenne ihn. Er ist harmlos. Lasst ihn gehen. | chance 45 nein; welt frei; moral +2
stil jedi,exil,orden | [Machttrick] Ihr lasst ihn gehen. Er hat nichts getan. | chance 85 nein; welt frei; moral +2
stil inquisitor,sith | [Befehl] Er gehoert jetzt mir. Verschwindet. | chance 80 nein; welt frei
antwort ende | [Bestechen] 100 Credits, und ihr habt heute niemanden gesehen. | braucht credits 100; credits -100; welt frei; moral +1
antwort ende | Er gehoert euch. Ich halte ihn fest. | welt helfen; credits +50; moral -2
antwort ende | (Waffe ziehen.) Lasst ihn los. Sofort. | welt kampf; moral +2
antwort ende | (Weitergehen.) | welt weiter

knoten was
zufall Fehlende Papiere. Und er laeuft weg, wenn man ihn fragt.
zufall Er steht auf einer Liste. Mehr musst du nicht wissen.
zufall Diebstahl. Sagen die Zeugen jedenfalls.
antwort ende | [Ueberreden] Das klingt nach einem Irrtum. Lasst ihn gehen. | chance 45 nein; welt frei; moral +2
stil jedi,exil,orden | [Machttrick] Das hier ist nicht der, den ihr sucht. | chance 85 nein; welt frei; moral +2
antwort ende | [Bestechen] 100 Credits fuer einen Irrtum. | braucht credits 100; credits -100; welt frei; moral +1
antwort ende | Dann macht eure Arbeit. Ich helfe. | welt helfen; credits +50; moral -2
antwort ende | (Waffe ziehen.) Nicht mit mir. | welt kampf; moral +2
antwort ende | (Weitergehen.) | welt weiter

knoten nein
text Netter Versuch. Weitergehen, sonst nehmen wir dich gleich mit.
antwort ende | (Gehen.) | welt weiter
antwort ende | (Waffe ziehen.) Dann eben anders. | welt kampf; moral +2

dialog welt_fest_zivil
knoten start
zufall Bitte... helft mir. Ich habe nichts getan!
zufall Sagt ihnen, dass ich unschuldig bin! Bitte!
antwort ende | Ich rede mit ihnen.
antwort ende | (Schweigen und gehen.)

dialog welt_raub
knoten start
text (Eine Klinge blitzt.) Ganz ruhig. Die Credits. Alle. Und keiner wird verletzt.
antwort ende | (Zahlen.) Schon gut. Hier. | welt zahlen
antwort ende | [Ueberreden] Du willst keinen Aerger. Steck das weg und geh. | chance 40 trick_nein; welt trick
stil jedi,exil,orden | [Machttrick] Du willst mich gar nicht ausrauben. Du willst nach Hause gehen. | chance 85 trick_nein; welt trick; moral +1
antwort ende | [Einschuechtern] Weisst du eigentlich, wen du da ausraubst? | chance 70 drohen_nein; welt drohen
stil sith,inquisitor | [Furcht] (Die Macht schnuert ihm die Kehle zu.) Lauf. Solange du noch kannst. | welt drohen; moral -1
antwort ende | Falsche Wahl, Freund. (Kaempfen.) | welt kampf

knoten trick_nein
text (Er lacht.) Hat bei mir noch nie geklappt. Die Credits!
antwort ende | (Zahlen.) | welt zahlen
antwort ende | Dann eben anders. (Kaempfen.) | welt kampf

knoten drohen_nein
text Grosse Worte. Ich hab schon Groessere ausgeraubt. Credits!
antwort ende | (Zahlen.) | welt zahlen
antwort ende | Dann eben anders. (Kaempfen.) | welt kampf
'''
open('dialog_welt.txt', 'w').write(dl)
