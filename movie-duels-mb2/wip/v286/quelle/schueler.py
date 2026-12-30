# v2.83 Auftraege der Crew bei ihren Lehrern. SPOILER: voller Wendungen. Gebaut von ../tools/crew.py
# wer: Crew-Kennung, t/n: Figur am Ende, wahl: [(Antwort, ende, Befehle, letzter Satz der Figur, Endtext, was er abends an Bord dazu sagt)]
M = []
def m(**k): M.append(k)

# ---------------------------------------------------------------- BX-41
m(wer='bx', s='a', n='Tikka Orr', t='ugnaught|ow_z_mechaniker', karte='ffa_bespin_city', titel='Drei Umdrehungen zu viel', feinde='human_merc,Rodian,Weequay', seite='bande', wort='nahkampf',
  start='Tikka Orr. Sie hat meine Baureihe gewartet und dabei geflucht. Sie sendet seit heute frueh auf der alten Wartungsfrequenz. Nur ein Wort. Es lautet: Hilfe. Das Fluchen fehlt.',
  intro=[('BX-41', 'Die Plattform neigt sich um null Komma vier Grad. Das ist nicht viel. Das ist nur nie gut.'), ('Du', 'Wo ist Tikka?'), ('BX-41', 'Dort, wo es am lautesten ist. Sie nennt das Arbeiten.')],
  takte='''takt vor 5 alarm | Zu Tikkas Werkstatt
sag an | Tikka Orr | Wer da? Wenn ihr zu Vell gehoert: Der Schraubenschluessel hier wiegt vier Kilo!
sag mitte | BX-41 | Sie flucht wieder. Ich bin erleichtert.
sag ende | Tikka Orr | Ein BX? Ein STEHENDER BX? Nicht bewegen. Doch, bewegen! Hinter dir!
takt sprengen 3 beschuss | Vells Bremsklammern von den Schwebern loesen | Klammer loesen...
sag an | Tikka Orr | Schrotthaendler Vell drosselt meine Schweber. Wenn das Viertel sinkt, gehoert ihm alles, was unten ankommt.
sag mitte | BX-41 | Zweitausend Bewohner. Ich habe sie nicht gezaehlt. Ich habe die Fenster gezaehlt.
takt halten 38 beben | Den Hauptschweber halten, bis er greift
sag an | Tikka Orr | Er laeuft an! Vierzig Sekunden, und keiner tritt mir auf die Leitung!
sag mitte | BX-41 | Ich trete auf jemand anderen.
takt boss 620 regel=helfer,schild,wut | Schrotthaendler Vell | Trandoshan,human_merc | Schrotthaendler Vell
sag an | Schrotthaendler Vell | Eine Kommandoeinheit, in dem Zustand? Kleiner, ich zahle dir das Dreifache von dem, was du wiegst.
sag ende | BX-41 | Er hat mich nach Gewicht bewertet. Ich habe ihn nach Lautstaerke bewertet. Er ist jetzt null.''',
  frage='In meinem Lager liegen vierzig Koepfe seiner Baureihe, ausgeschaltet. Einer ist vorhin beim Beben aufgewacht. Er fragt nach seinen Befehlen. Ich weiss nicht, was ich ihm sagen soll. Sag du es mir.',
  wahl=[('Sagt ihm, dass es keine mehr gibt. Und dass das gut ist.', 'hell', 'moral +2', 'Keine Befehle. Das hat ihm in seinem Leben noch keiner gesagt. Er hat gerade gefragt, ob er sich setzen darf.', 'In Tikkas Werkstatt sitzt ein BX-Kopf im Regal und sieht aus dem Fenster. Er hat darum gebeten.', 'Der Kopf auf Bespin hat mir geschrieben. Drei Worte. Wolken bewegen sich. Ich habe geantwortet: Bestaetigt. Ich lese es oefter, als noetig waere.'),
        ('BX soll entscheiden. Es ist seine Baureihe.', 'neutral', 'crew treueplus bx 1', 'Er hat sich vor das Regal gestellt und nichts gesagt. Dann hat er ihm gezeigt, wie man eine Tasse haelt. Leer. Ich verstehe es nicht. Aber ich habe geheult.', 'BX-41 hat fuer beide entschieden. Der Kopf bleibt wach. Und er uebt jetzt mit einer Tasse.', 'Sie haben mich entscheiden lassen. Es dauerte vier Sekunden. Vier Sekunden sind fuer mich ein sehr langer Spaziergang.'),
        ('Schalte ihn ab. Wach sein ohne Aufgabe ist grausam.', 'dunkel', 'moral -1; credits +400', 'Ja. Vielleicht. Er hat gesagt: Verstanden. Das sagen sie immer, das ist ja das Schlimme.', 'Der Kopf schlaeft wieder. Auf dem Regal hat Tikka einen Platz freigelassen, genau so breit wie er.', 'Ich habe zehn Jahre ohne Aufgabe gestanden. In Jahr sieben kam ein Vogel. Ich haette ihn nicht verpassen wollen. Ich sage das nur zur Vervollstaendigung.')],
  chronik='Bespin. Ein Viertel sank, und Tikka Orr fluchte es wieder nach oben. BX-41 trat dabei auf mehrere Personen.')
m(wer='bx', s='b', n='Regler Oss', t='ow_z_mechaniker|ImpWorker|human_merc_key', karte='duel_geonosis_hangar', titel='Neun antworten', feinde='battledroid,bxdroid,battledroid_comm', seite='separatisten', wort='kopplung',
  start='Ich habe in der Nacht achtmal in die leere Leitung geantwortet, wie immer. Diesmal hat jemand mitgezaehlt. Die neunte Stimme war meine. Ich habe sie nicht benutzt.',
  intro=[('BX-41', 'Jemand gibt mit meiner Stimme Befehle. Sie sind schlecht formuliert.'), ('Du', 'Woher hat er deine Stimme?'), ('BX-41', 'Schrotthaendler Vell hat sie auf Bespin aufgenommen. Er hat mich doch nicht nur nach Gewicht bewertet.')],
  takte='''takt sturm 6 alarm | Die Einheit, die auf BX hoert
sag an | Falsche Stimme | Einheit acht. Hier spricht BX-41. Schiesst auf den, der neben mir steht.
sag mitte | BX-41 | Das ist meine Stimme. Der Satzbau ist von einem Organischen. Ich wuerde nie "schiesst" sagen. Ich wuerde "bitte" sagen.
takt sprengen 2 hinten | Sender der falschen Stimme zerstoeren | Sender abreissen...
sag an | BX-41 | Zwei Sender. Beim ersten verliert er die Haelfte der Halle. Beim zweiten hoeren sie die Pause.
sag ende | BX-41 | Achtung an alle. Hier spricht das Original. Ihr duerft aufhoeren.
takt halten 40 beschuss feinde=bxdroid,battledroid | Bis BX alle erreicht hat
sag an | BX-41 | Vierhundert Adressen. Ich sage jedem einzeln Bescheid. Das ist hoeflicher.
sag mitte | BX-41 | Zweihundertzwoelf haben sich hingesetzt. Einer hat gefragt, ob es Wolken gibt.
takt boss 680 regel=schild,helfer,wut | Der Letzte, der nicht hoeren will | md_sbd_am,assassin_droid,bxdroid | Einheit Null
sag an | Einheit Null | Bitte lehne ich ab. Bitte ist kein Befehl.
sag ende | BX-41 | Das stimmt. Es ist besser.''',
  frage='Ich habe nur die Aufnahme bedient. Vell zahlt gut, ich habe drei Kinder. Aber dein Droide hat vierhundert Maschinen hingesetzt, ohne einen Schuss. Weisst du, was so eine Stimme wert ist? Das Band liegt hier.',
  wahl=[('Gib es ihm. Es ist seine Stimme.', 'hell', 'moral +3', 'Er hat es genommen und gefragt, ob er es loeschen oder behalten soll. Er. Mich. Ich habe gesagt: behalten. Man hat ja nur die eine.', 'BX-41 traegt das Band in seinem leeren Rucksack. Er ist jetzt nicht mehr leer.', None),
        ('Loesch es. Hier und jetzt.', 'neutral', 'credits +400', 'Geloescht. Wisst ihr, es war eine angenehme Stimme. Ich haette ihr auch zugehoert.', 'Auf Geonosis sitzen vierhundert Droiden und warten auf nichts. Es scheint ihnen zu gefallen.', None),
        ('Das Band behalte ich. Fuer alle Faelle.', 'dunkel', 'moral -4; credits +900', 'Fuer alle Faelle. Das hat Vell auch gesagt.', 'Du hast das Band. BX-41 hat gesehen, wie du es eingesteckt hast. Er hat nichts gesagt.', None)],
  chronik='Geonosis. Vierhundert Droiden haben aufgehoert, weil einer hoeflich gefragt hat.')

# ---------------------------------------------------------------- Jarek
m(wer='jarek', s='a', n='Die alte Senna', t='rodian_female|ow_z_wirtin_f1|Rodian', karte='rpg_yalara_2_5', titel='Sennas Tisch', feinde='human_merc,Rodian,Trandoshan', seite='bande', wort='schnell',
  start='Die alte Senna hat mir eine Karte geschickt. Eine Spielkarte. Den Narren. Weisst du, wann sie den Narren schickt? Ich auch nicht. Sie hat ihn noch nie jemandem geschickt.',
  intro=[('Jarek', 'Siehst du das Licht ueber der Tuer? Rot heisst: Das Spiel laeuft. Es ist rot.'), ('Du', 'Dann spielt sie eben.'), ('Jarek', 'Sie spielt nie bei Rot. Rot ist, wenn jemand sie zwingt.')],
  takte='''takt sturm 6 beschuss | Die Tuersteher
sag an | Jarek | Guten Abend, die Herren! Wir haben reserviert! Auf Narr!
sag mitte | Die alte Senna | Jarek? Zieh frueher! FRUEHER! Zwoelf Jahre, und er zieht immer noch wie ein Buchhalter!
takt vor 5 hinten | Durch die Hinterhoefe zum Tisch
sag an | Jarek | Der Mann drinnen heisst Ressik. Er sammelt Spielhaeuser. Er gewinnt sie nie. Er laesst sie gewinnen.
sag ende | Jarek | Da. Ihr Stuhl. Er hat ihren Stuhl genommen. Jetzt wird es persoenlich.
takt retten 55 key=lq_jarek_koch | Den Koch unter dem Tresen herausholen | ow_z_wirt|Merchant | Koch Benno
sag an | Koch Benno | Hier unten! Ich hab mich hinter die Suppe geworfen! Die Suppe hats erwischt!
takt boss 600 regel=doppel,helfer,wut | Ressik und sein Schatten | human_merc_key,human_merc | Ressik | Trandoshan:Der stille Partner
sag an | Ressik | Setz dich, Pilot. Um das Haus. Eine Karte. Du ziehst, ich schiesse.
sag mitte | Jarek | Weisst du, was mein Fehler war? Ich bin immer aufgestanden, bevor die letzte Karte lag.
sag ende | Jarek | Sitzen geblieben! Senna, hast du das gesehen? Ich bin SITZEN geblieben!''',
  frage='Er hat gezogen, bevor er gedacht hat. Endlich. Jetzt liegt da Ressiks Mappe: vierzehn Spielhaeuser, alle erpresst. Der Junge sieht mich an, als waere er wieder neunzehn. Was machen wir mit vierzehn Haeusern?',
  wahl=[('Jedes bekommt der zurueck, dem es gehoert hat.', 'hell', 'moral +3', 'Vierzehn Briefe. Ich diktiere, er schreibt. Er hat eine schoene Schrift, wenn er nicht faelscht.', 'Vierzehn Wirte haben Post bekommen. In jedem Umschlag lag ein Narr.', 'Vierzehn Briefe. Beim neunten hab ich gemerkt, dass ich das Datum richtig hinschreibe. Das echte. Ist mir seit Jahren nicht passiert.'),
        ('Senna behaelt sie. Und zahlt den Wirten Miete.', 'neutral', 'credits +450', 'Ein Imperium aus Teppichen und schlechtem Licht. Auf meine alten Tage. Ich nenne es: Der Narr.', 'Senna besitzt jetzt vierzehn Tueren. Die Wirte sagen, sie sei die erste Chefin, die verliert, wenn sie es ankuendigt.', 'Sie hat mir einen Schluessel gegeben. Fuer alle vierzehn. Ich hab gefragt, was ich dafuer tun muss. Sie hat gesagt: vorbeikommen. Das ist der teuerste Vertrag, den ich je unterschrieben habe.'),
        ('Wir verkaufen sie. Heute noch.', 'dunkel', 'moral -3; credits +1100', 'Heute noch. Ja. So hat er damals auch immer geredet. Bevor er etwas hatte, das man verlieren kann.', 'Vierzehn Haeuser, ein Kaeufer, kein Name. Senna hat den Narren wieder in den Stapel gesteckt.', 'Das Geld ist in Ordnung. Es ist echtes Geld. Ich hab es zweimal gezaehlt und beide Male gehofft, dass was fehlt.')],
  chronik='Nar Shaddaa. Jarek blieb sitzen, bis die letzte Karte lag. Zum ersten Mal.')
m(wer='jarek', s='b', n='Tomas Reve', t='Merchant|ImpWorker|human_merc_key', karte='duel_telos_citadel_station', titel='Die zwei, die fehlen', feinde='human_merc,human_merc_key,Trandoshan', seite='bande', wort='taschen',
  start='Neun von elf leben noch. Alle freuen sich ueber die neun. Ich rechne aber. Der zehnte hat einen Bruder. Er arbeitet an der Zollstation. An derselben. Ich hab ihm geschrieben, dass ich komme. Ich hab nicht geschrieben, wer ich bin.',
  intro=[('Jarek', 'Genau hier. Da vorne stand mein Schiff. Da hinten standen die elf. Und ich habe die Luke zugemacht.'), ('Du', 'Du musst da nicht rein.'), ('Jarek', 'Doch. Das ist ja das Neue.')],
  takte='''takt vor 6 alarm | Ueber das Landedeck, das er damals verlassen hat
sag an | Jarek | Falsche Zoellner! Die Uniformen sind gemietet. Ich erkenne gemietet. Ich HABE solche gemietet!
sag mitte | Lautsprecher | An alle: Der Beamte Reve hat Unterlagen gestohlen. Er verlaesst die Station nicht lebend.
sag ende | Jarek | Reve. Das ist der Bruder. Natuerlich ist das der Bruder.
takt retten 60 key=lq_jarek_deck | Die Technikerin am Frachtkran | ow_z_kauffrau_f1|Merchant | Technikerin Ilse
sag an | Jarek | Da liegt jemand. Ich warte hier. Hoerst du? ICH WARTE.
takt halten 42 beschuss | Die Luke offen halten
sag an | Jarek | Die Luke geht zu! Nein! Diese nicht! Ich halte sie, und wenn mir der Arm abfaellt!
sag mitte | Jarek | Noch einer! Rein mit dir! Und du! Alle! ICH ZAEHLE DIESMAL!
takt boss 660 regel=beschuss,helfer,jagd | Der Zollhauptmann von damals | human_merc_key,human_merc | Hauptmann Gerrik
sag an | Hauptmann Gerrik | Der Pilot mit den Kuehlaggregaten. Du bist damals so schoen schnell weggeflogen. Ich habe das nie jemandem erzaehlt.
sag ende | Jarek | Dann erzaehl ichs jetzt selbst.''',
  frage='Ihr habt hier vierzig Leute rausgebracht. Euer Pilot hat die Luke mit den Haenden gehalten. Er sagt, er muss mir etwas ueber meinen Bruder sagen, und dann sagt er nichts. Weisst du, was er mir sagen will?',
  wahl=[('Das muss er selbst sagen. Ich bleibe neben ihm stehen.', 'hell', 'moral +2; crew treueplus jarek 1', 'Er hat es gesagt. Alles. Mit Datum. Ich habe ihm eine geknallt. Und dann habe ich ihn gefragt, ob er etwas essen will. Mein Bruder haette gelacht.', 'Jarek hat ein blaues Auge und einen Freund auf Telos. Er sagt, beides tue gleich weh.', None),
        ('Dein Bruder war nicht allein. Jarek kennt seinen Namen.', 'neutral', 'credits +300', 'Seinen Namen. Nach neun Jahren sagt ihn einer laut, der nicht zur Familie gehoert. Das reicht mir fuer heute.', 'Tomas Reve hat nicht weiter gefragt. Jarek schon. Er fliegt nun jeden Monat vorbei und bringt schlechten Kaf.', None),
        ('Nichts. Er ist muede. Wir fliegen.', 'dunkel', 'moral -3; credits +600', 'Muede. Ja. Guten Flug.', 'Jarek hat die Luke zugemacht. Vorsichtig. Als haette sie gebissen.', None)],
  chronik='Telos. Jarek hielt eine Luke offen. Vierzig Leute gingen durch. Er hat mitgezaehlt.')

# ---------------------------------------------------------------- Schuss
m(wer='schuss', s='a', n='Rav Torrek', t='md_mando_dw|war_mando|human_merc_key', karte='duel_mandalore', titel='Vierzig Jungen', feinde='human_merc,human_merc_bow,Trandoshan', seite='bande', wort='schatten',
  start='Ausbilderin Torrek hat das Notzeichen der Kaserne gesendet. Zwei lang, einmal kurz. Es heisst: aufstehen, leise. Ich bin um vier Uhr aufgestanden. Leise. Ich warte seitdem auf Sie.',
  intro=[('Schuss', 'Sie bildet wieder aus. Zwoelf Findelkinder. Ich hoere sie im Gelaende. Sie sind gut. Man hoert fast nichts.'), ('Du', 'Und wer ist hinter ihnen her?'), ('Schuss', 'Werber. Leute, die Soldaten kaufen, solange sie noch klein sind. Ich kenne die Preise.')],
  takte='''takt vor 5 fern | Die Kinder zuerst finden
sag an | Rav Torrek | Wer durch mein Gelaende geht, geht leise oder gar nicht mehr.
sag mitte | Schuss | Elf Achtzig meldet sich. Links laufen drei Kinder. Rechts liegt ein Werber. Der laeuft nicht mehr.
takt sturm 7 beschuss hinten | Die Werber aufhalten
sag an | Werber Drask | Zwoelf Stueck, gesund, ohne Eltern! Wisst ihr, was die wert sind?
sag mitte | Schuss | Ich weiss es. Ich hatte eine Nummer. Mir war sie immer zu niedrig.
takt halten 40 beben | Am Bunker, bis alle zwoelf drin sind
sag an | Rav Torrek | Zaehlen, Elf Achtzig! Laut!
sag mitte | Schuss | Neun. Zehn. Elf. Sie warten auf einen. Den Letzten in der Reihe. Ich gehe ihn holen.
sag ende | Schuss | Zwoelf.
takt boss 640 regel=jagd,schild,wut | Der Mann mit der Liste | human_merc_key,human_merc | Werber Drask
sag an | Werber Drask | Torrek! Vor zwanzig Jahren hast du vierzig verkauft und unterschrieben! Was ist an zwoelf so anders?
sag ende | Rav Torrek | Dass ich jetzt schlecht schlafe.''',
  frage='Er hat recht gehabt. Vierzig Jungen, eine Unterschrift. Ich habe die Liste noch, alle Nummern. Der Junge will sie sehen. Ich weiss nicht, ob man einem Soldaten zeigen darf, wer von seinen Bruedern noch lebt.',
  wahl=[('Zeig sie ihm. Er sucht sie sowieso schon.', 'hell', 'moral +2', 'Er hat mit dem Finger jede Zeile gelesen. Bei sieben hat er kurz genickt. Bei einer hat er gelaechelt. Ich wusste nicht, dass er das kann.', 'Sieben Nummern haben keinen Strich. Schuss kennt sie jetzt auswendig.', 'Sieben. Von vierzig leben sieben. Ich habe die Nummern an die Wand ueber meiner Koje geschrieben. Klein. Wenn es Sie stoert, schreibe ich kleiner.'),
        ('Verbrennt sie zusammen.', 'neutral', 'crew treueplus schuss 1', 'Wir haben sie verbrannt. Er hat gesagt, er wisse sie ohnehin noch vom Appell. Alle vierzig. In der richtigen Reihenfolge.', 'Von der Liste ist Asche geblieben. Und zwei, die sie auswendig koennen.', 'Papier brennt langsam, wenn es dick ist. Ich hatte Zeit, jeden einmal leise zu rufen. Es kam mir vor wie der letzte Appell. Sie waren vollzaehlig.'),
        ('Verkauf mir die Liste. Klone ohne Herrn sind selten.', 'dunkel', 'moral -5; credits +800', 'Ich habe schon einmal jemandem so eine Liste gegeben. Nimm sie. Dann hassen wir uns wenigstens beide.', 'Du hast eine Liste mit vierzig Nummern. Eine davon steht neben dir und sieht geradeaus.', 'Ich habe gesehen, dass Sie sie eingesteckt haben. Ich habe eine Bitte. Falls Sie sie verkaufen, sagen Sie es mir vorher. Ich moechte dann schon weg sein.')],
  chronik='Mandalore. Zwoelf Kinder in einem Bunker. Schuss holte den Letzten in der Reihe.')
m(wer='schuss', s='b', n='Archivwart Sel', t='ow_z_mechaniker|ImpWorker|Merchant', karte='duel_kamino', titel='Sieben Nummern', feinde='human_merc,bxdroid,Rodian', seite='bande', wort='feldsan',
  start='Drei Nachrichten auf der alten Frequenz. Drei verschiedene Nummern, ein Satz: Jemand kauft unsere Tankakten. Wer die Akten hat, kennt den Chip. Wer den Chip kennt, kann ihn wieder einschalten.',
  intro=[('Schuss', 'Regen. Ich habe ihn nicht vermisst. Doch. Ein wenig.'), ('Du', 'Wie viele Akten sind es?'), ('Schuss', 'Millionen. Mir geht es um sieben. Ich weiss, dass das nicht viel ist.')],
  takte='''takt sturm 6 dunkel | Die Datendiebe im Dunkeln
sag an | Schuss | Lichter aus. Das ist gut. Wir haben im Dunkeln geschlafen gelernt.
sag mitte | Schuss | Der Gang hier war kuerzer. Oder ich war kleiner.
takt sprengen 3 beben | Kopiergeraete an den Akten zerstoeren | Kopiergeraet abreissen...
sag an | Archivwart Sel | Nicht die Tanks! Bitte nicht die Tanks! Die Geraete daneben!
sag mitte | Schuss | Tank Reihe neun. Meiner war der vierte. Riss war der fuenfte. Er hat gegen das Glas geklopft. Ich dachte, das ist mein Herz.
takt halten 42 beschuss hinten | Den Aktenraum halten
sag an | Schuss | Hier gehen sie nicht durch. Hierher schauen! Alle hierher!
takt boss 700 regel=schild,helfer,wut | Der Aufkaeufer | human_merc_key,bxdroid | Aufkaeufer Nehl
sag an | Aufkaeufer Nehl | Ein Schalter im Kopf, mein Freund, und jemand hat ihn schon einmal gedrueckt. Glaubst du, das will keiner noch einmal?
sag ende | Schuss | Meiner ist kaputt. Schon immer gewesen. Das hat mir noch nie so gut gefallen.''',
  frage='Die sieben Akten, die er sucht, liegen hier. Ich kann sie loeschen. Dann gibt es diese Maenner nirgends mehr. Kein Kopfgeld, kein Schalter. Aber auch kein Geburtstag. Was soll ich tun?',
  wahl=[('Loeschen. Sie leben ja. Das reicht als Beweis.', 'hell', 'moral +3', 'Geloescht. Er hat salutiert. Nicht vor mir. Vor dem leeren Bildschirm.', 'Sieben Klone sind heute spurlos verschwunden. Zwei davon haben Schuss ein Bild geschickt. Einer hat eine Ziege.', None),
        ('Gib sie Schuss. Er passt darauf auf.', 'neutral', 'crew treueplus schuss 1', 'Er hat sie unter die Brustplatte geschoben. Links. Da, wo bei anderen ein Bild ist.', 'Schuss traegt sieben Akten bei sich. Seine eigene war die achte. Er hat sie dir gegeben.', None),
        ('Kopien fuer mich. Man weiss nie.', 'dunkel', 'moral -5; credits +1000', 'Man weiss nie. Doch. Bei solchen Akten weiss man es eigentlich immer.', 'Du hast sieben Leben auf einer Karte. Schuss geht seit heute zwei Schritte weiter links als sonst.', None)],
  chronik='Kamino. Sieben Akten, sieben Leben. Es regnete.')

# ---------------------------------------------------------------- Zamba
m(wer='zamba', s='a', n='Onkel Jukka', t='Weequay2|Weequay', karte='tatooine_rpg', titel='Neun Finger', feinde='human_merc,Trandoshan,Rodian', seite='bande', wort='haft',
  start='ONKEL JUKKA HAT GERUFEN! Ueber Funk! Er hat ganz leise geredet! FREUND! Der Mann ist taub, er redet NIE leise! Entweder ist er krank, oder es ist eine Bombe im Zimmer!',
  intro=[('Zamba', 'Riechst du das? Das ist Bergbau-Pulver! Altes! Das gute alte schlimme!'), ('Du', 'Wo kommt es her?'), ('Zamba', 'Von unter dem Brunnen. Freund. Unter dem BRUNNEN. Da trinken Leute.')],
  takte='''takt sturm 6 alarm | Die Bande am Brunnen
sag an | Onkel Jukka | ZAMBA! SIE HABEN MEIN PULVER! UND SIE LAGERN ES FALSCH!
sag mitte | Zamba | FALSCH GELAGERT! Jetzt bin ich wirklich wuetend!
takt sprengen 3 beben | Zuender aus den Ladungen ziehen | Zuender ziehen...
sag an | Zamba | Nicht sprengen! Hoerst du, was ich sage? ICH sage: NICHT sprengen! Merk dir den Tag!
sag mitte | Zamba | Vier. Fuenf. Sechs. Red weiter, Freund, sonst komm ich bei sieben an.
sag ende | Onkel Jukka | ER HAT DREI ZUENDER GEZOGEN UND KEINER HAT EINEN FINGER VERLOREN! WAS IST NUR AUS DER JUGEND GEWORDEN!
takt vor 5 hinten | Dem Boss den Weg abschneiden
sag an | Zamba | Der Kerl heisst Gorv! Er will das Dorf durstig machen und dann Wasser verkaufen! Das ist nicht mal ein GUTER Plan!
takt boss 620 regel=beschuss,wut,helfer | Der Wasserhaendler | Trandoshan,human_merc | Gorv der Trockene
sag an | Gorv der Trockene | Ein Knopf, Weequay. Ich habe noch einen Knopf.
sag ende | Zamba | HAST DU NICHT! Den hab ich vorhin gegen eine Olive getauscht!''',
  frage='ER HAT SIE ALLE GEZOGEN! Und jetzt liegt da eine Tonne Pulver, und das Dorf sieht MICH an. MICH! Ich habe neun Finger, wer sieht denn MICH an! Was machen wir mit einer Tonne, Freund?',
  wahl=[('Ein Feuerwerk. Heute Abend. Fuers ganze Dorf.', 'hell', 'moral +2; crew treueplus zamba 1', 'EIN FEUERWERK! Zamba, hol die Farbe! NEIN, NICHT DIE SUPPE! DIE FARBE!', 'Man hat es bis Mos Espa gesehen. Zamba hat nicht gezaehlt. Er hat einfach nach oben gesehen.', 'Das Feuerwerk. Weisst du noch, das Blaue? Es ist hochgegangen, und ich habe nach oben gesehen, und ich habe geklatscht. Und diesmal WAR es fuer mich!'),
        ('Einen zweiten Brunnen. Tief genug bohrt keiner von Hand.', 'neutral', 'credits +300', 'Einen Brunnen SPRENGEN? Mit dem Pulver, das den Brunnen sprengen sollte? Zamba! Der Freund ist KLUG! Behalt ihn!', 'Im Dorf gibt es jetzt zwei Brunnen. Der zweite heisst Rumms.', 'Der Brunnen heisst Rumms! Nach dem Geraeusch! Ein Kind hat das gesagt! Jetzt trinken Leute aus etwas, das ich kaputt gemacht habe. Freund, was BIN ich denn jetzt?'),
        ('Verkaufen. Die Hutten zahlen dafuer.', 'dunkel', 'moral -4; credits +1200', 'An die Hutten. Na ja. Geld ist Geld. Er lacht gerade nicht, siehst du das? Ich hoere schlecht. Aber das hoere ich.', 'Das Pulver ist fort. Irgendwo wird es knallen, und Zamba wird wissen, dass es seines war.', 'Jemand hat heute gefragt, wo das Pulver hingegangen ist. Ich habe einen Witz gemacht. Er war gut. Ich habe nur nicht zugehoert.')],
  chronik='Tatooine. Eine Tonne Pulver, drei Zuender, eine Olive. Kein Knall. Fast kein Knall.')
m(wer='zamba', s='b', n='Pell', t='ow_z_mechaniker|human_merc_key|Merchant', karte='CoruscantStreets', titel='Der achte Mann', feinde='human_merc,Rodian,Weequay', seite='bande', wort='fell',
  start='Ich zaehle immer bis sieben, Freund. Sieben Mann auf der Lustigen Witwe. Gestern schreibt mir einer: Du hast dich verzaehlt. Es gab einen Schiffsjungen. Er stand auf keiner Liste. Er hat in der Rettungskapsel geschlafen, weil sie warm war.',
  intro=[('Zamba', 'Ich hab keinen Witz dabei. Ich hab in allen Taschen nachgesehen.'), ('Du', 'Er hat dir geschrieben. Das heisst, er will reden.'), ('Zamba', 'Oder er will zielen. Beides waere in Ordnung.')],
  takte='''takt vor 5 | Zu dem Treffpunkt in der Unterstadt
sag an | Zamba | Sieh mal, eine tragende Wand. Und ich sag gar nichts dazu. Merkst du, wie schlimm es ist?
sag mitte | Pell | Bleib da stehen, Rokk. Ich will dein Gesicht sehen, wenn sie kommen.
takt sturm 8 beschuss hinten | Pell hat die Falle bezahlt
sag an | Zamba | Er hat sie fuer uns bestellt! Der Kleine hat SOELDNER bestellt! Freund, er ist gross geworden!
sag mitte | Pell | Warum schiesst du nicht auf MICH? Schiess doch auf mich!
sag ende | Zamba | Weil du schlafend in einer Kapsel lagst, Junge. Weil einer von acht noch da ist.
takt halten 40 alarm | Pell beschuetzen
sag an | Pell | Sie nehmen auch das Kopfgeld auf mich? Ich habe sie doch bezahlt!
sag mitte | Zamba | Das machen sie immer! Kopf runter! Hinter mich! Ich bin BREIT!
takt boss 680 regel=helfer,beschuss,wut | Der Mann, den Pell bezahlt hat | human_merc_key,human_merc | Sprenger Holt
sag an | Sprenger Holt | Zwei zum Preis von einem. Und ich mag deine Arbeit, Rokk. Die Witwe war ein Meisterstueck.
sag ende | Zamba | Nein. War sie nicht. Sie war ein Schiff.''',
  frage='Er hat sich vor mich gestellt. Er hat nicht einmal gelacht dabei. Ich habe mir zehn Jahre lang ausgemalt, was ich zu ihm sage. Jetzt steht er da, und er ist einfach nur alt. Was mache ich mit ihm?',
  wahl=[('Frag ihn nach den Namen. Er kennt sie alle.', 'hell', 'moral +3', 'Er kennt sogar das Lied, das der Koch immer gesungen hat. Er singt furchtbar. Ich hatte es vergessen. Ich hatte das Lied vergessen.', 'Zamba zaehlt jetzt bis acht. Beim Achten lacht er.', None),
        ('Nichts. Geh nach Hause, Pell. Er traegt es schon.', 'neutral', 'credits +300', 'Ja. Das sieht man. Ich glaube, ich nehme den Zug. Sagt ihm, die Kapsel war wirklich warm.', 'Pell ist gegangen. Er hat Zamba ein altes Muetzenband dagelassen. Darauf steht: Lustige Witwe.', None),
        ('Er schuldet dir nichts. Du hast Moerder bezahlt.', 'dunkel', 'moral -3; credits +500', 'Stimmt. Und ihr habt sie umsonst bekommen. Auf Wiedersehen, Rokk.', 'Zamba hat auf dem Heimweg drei Witze gemacht. Du hast keinen davon behalten.', None)],
  chronik='Coruscant. Es waren acht. Zamba hat sich zehn Jahre lang verzaehlt.')

# ---------------------------------------------------------------- Nima
m(wer='nima', s='a', n='Waechter Toram', t='md_chirrut|monk|Jedi', karte='jedhacity', titel='Die laute Glocke', feinde='human_merc,Trandoshan,Rodian', seite='bande', wort='haende', aera='eigene',
  start='Der Waechter auf Jedha! Der blinde! Er laesst jeden Abend eine Glocke laeuten, und gestern NICHT! Ein Pilger hats erzaehlt! Wenn ein Blinder die Glocke vergisst, ist entweder er krank oder die Glocke! ICH HAB SCHON DIE SCHUHE AN!',
  intro=[('Nima', 'Es ist so still hier. Ich mag still nicht. Darf ich pfeifen?'), ('Du', 'Leise.'), ('Nima', 'Ich KANN nicht leise pfeifen! Oh. Da drueben. Da bohrt jemand. Unter dem Tempel!')],
  takte='''takt vor 5 | Zum Glockenplatz
sag an | Nima | Kristallraeuber! Die graben sich von unten in den Tempel! Wie WUERMER!
sag mitte | Waechter Toram | Ich hoere vierzehn fremde Stiefel. Und ein Paar, das sich freut. Du musst Nima sein.
takt retten 55 key=lq_nima_pilger | Die verschuettete Pilgerin | ow_z_kauffrau_f1|Merchant | Pilgerin Aru
sag an | Nima | Da ist jemand drunter! ICH HOERE DICH! WIR KOMMEN! HOER AUF DIE LAUTE STIMME!
sag ende | Nima | Ich war auch mal unter so was. Man hoert dann alles. Und man hofft, dass einer laut ist.
takt sprengen 2 beben | Bohrkoepfe zerstoeren | Bohrkopf blockieren...
sag an | Waechter Toram | Sie bohren in eine Ader. Der Stein schreit. Ich hatte gehofft, nur ich hoere es.
sag mitte | Nima | Ich hoers auch! Es klingt wie ICH!
takt boss 620 regel=schild,helfer,wut | Der Vorarbeiter | Trandoshan,human_merc | Vorarbeiter Krell Dun
sag an | Vorarbeiter Krell Dun | Ein Blinder und ein Schreihals. Der Tempel war auch schon besser bewacht.
sag ende | Nima | ER IST SEHR GUT BEWACHT! Entschuldigung. Er kann mich ja nicht mehr hoeren.''',
  frage='Unter uns liegt noch eine Ader, so lang wie zehn Maenner. Niemand wusste davon. Jetzt wissen es drei: du, ich und ein Kind, das nichts fuer sich behalten kann. Was wird aus dem Licht?',
  wahl=[('Zumauern. Und jeden Abend die Glocke laeuten.', 'hell', 'moral +3', 'Eine Mauer. Gut. Und das Kind hat die Glocke gelaeutet. Man hat es in der ganzen Stadt gehoert. Ich glaube, man hat es auch im Weltraum gehoert.', 'Jeden Abend laeutet auf Jedha eine Glocke. Und unter ihr singt etwas leise mit.', 'Ich DARF die Glocke laeuten, wenn wir wiederkommen! Er hat gesagt, ich habe Talent! Fuer GLOCKE! Meisterin Dessa haette so gelacht. Ganz leise natuerlich.'),
        ('Jeder Pilger darf einen Splitter mitnehmen. Nur einen.', 'neutral', 'crew treueplus nima 1', 'Einen Splitter. Dann ist es irgendwann keine Ader mehr, sondern tausend Taschen. Das gefaellt mir. Taschen findet keiner.', 'Auf Jedha tragen jetzt viele Leute ein sehr kleines Licht. Keiner von ihnen spricht darueber.', 'Tausend Taschen! Stell dir vor, jeder von denen macht nachts einmal kurz die Hand auf! Und dann leuchtet es! Ueberall! Und keiner weiss vom anderen! AUSSER MIR!'),
        ('Ich nehme mir, was ich brauche.', 'dunkel', 'moral -4; credits +1000', 'Nimm. Ich kann dich nicht aufhalten, und ich kann dich nicht sehen. Hoeren kann ich dich.', 'In deinen Taschen klingt es bei jedem Schritt. Nima hat sich die Ohren zugehalten.', 'Es klingt in deiner Tasche. Die ganze Zeit. Du hoerst es nicht, oder? Ich sag nichts. Ich wollte nur, dass du weisst, warum ich nichts sage.')],
  chronik='Jedha. Nima fand jemanden unter Steinen, weil sie laut genug war.')
m(wer='nima', s='b', n='Mutter Hanne', t='ow_z_kauffrau_f1|Merchant', karte='duel_dantooine_enclave', titel='Vier Stufen', feinde='human_merc_key,human_merc,Trandoshan', seite='bande', wort='schirm', aera='eigene',
  start='Da ist ein Junge auf Dantooine. Er ist fuenf. Er laesst Steine schweben, und seine Mutter glaubt, es ist der Wind. Ich weiss es, weil er mich im Traum angeschrien hat. SO LAUT! Und wenn ICH ihn hoere, dann hoeren ihn die anderen auch.',
  intro=[('Nima', 'Er versteckt sich. Unter einer Treppe. Ich spuere es. Vier Stufen. Bei mir waren es sechs.'), ('Du', 'Dann weisst du, was er jetzt braucht.'), ('Nima', 'Ja. Jemanden, der stehen bleibt. Und etwas sagt.')],
  takte='''takt vor 6 alarm | Durch die Ruinen, bevor die Jaeger suchen
sag an | Jaegerin Voss Kehl | Fuenf Jahre alt, linkshaendig, laesst Steine schweben. Lebend. Fuer tot zahlen sie nur die Haelfte.
sag mitte | Nima | Die HAELFTE! Hast du das GEHOERT? Halt mich fest! Nein, lass mich los!
takt sturm 7 dunkel hinten | Zwischen den Saeulen
sag an | Nima | Kleiner? Ich bins. Die Laute. Bleib, wo du bist. Ich singe jetzt, und solange ich singe, ist alles gut.
sag mitte | Nima | Mir faellt die dritte Strophe nicht ein! Egal! NOCHMAL DIE ERSTE!
takt halten 45 beschuss beben | Vor der Treppe stehen bleiben
sag an | Nima | Hier. Genau hier. Bei mir ist auch einer stehen geblieben. Er hat nur nie was gesagt.
sag mitte | Nima | ICH SAG ABER WAS! ICH BIN NIMA SOOL! UND HIER KOMMT KEINER RUNTER!
takt boss 680 regel=jagd,doppel,wut | Die Jaegerin | human_merc_key,human_merc | Jaegerin Voss Kehl | human_merc:Ihr Spurenleser
sag an | Jaegerin Voss Kehl | Zwei Kinder. Eins unter der Treppe, eins davor. Heute ist mein Glueckstag.
sag ende | Nima | Ich bin kein Kind. Ich bin eine Jedi-Ritterin. Einer hat das gesagt, und ich glaub ihm.''',
  frage='Er ist unter der Treppe herausgekommen und zu ihr gelaufen, nicht zu mir. Ich bin seine Mutter und habe geglaubt, es ist der Wind. Das Maedchen sagt, er kann nicht bleiben. Sagst du das auch?',
  wahl=[('Er bleibt bei dir. Nima zeigt ihm, wie man still wird.', 'hell', 'moral +3', 'Sie hat ihm beigebracht, wie man still wird. Ausgerechnet sie. Er schlaeft jetzt. Es schwebt nichts.', 'Auf Dantooine lebt ein Junge, bei dem kein Stein mehr schwebt. Nur manchmal, wenn er lacht, ein Loeffel.', None),
        ('Es gibt Leute, die Kinder sicher weiterbringen. Ich kenne den Weg.', 'neutral', 'credits +300', 'Dann packe ich fuer zwei. Er geht nicht ohne mich, und ich hoere jetzt besser hin als frueher.', 'Mutter und Sohn sind fort. Nima hat ihm die erste Strophe mitgegeben. Und die Haelfte der zweiten.', None),
        ('Gib ihn mir. Er wird einmal sehr stark.', 'dunkel', 'moral -6', 'Nein. Seht ihr, wie das Maedchen euch gerade ansieht? So sehe ich euch auch an.', 'Du bist allein zum Schiff gegangen. Nima kam eine Stunde spaeter. Sie war leise.', None)],
  chronik='Dantooine. Vier Stufen, ein Junge, ein Lied mit eineinhalb Strophen.')

# ---------------------------------------------------------------- Ila, Ordan
m(wer='ila', s='a', n='Perrin Holt', t='Merchant|human_merc_key|ImpWorker', karte='duel_lars_homestead_day', titel='Frau Klopf', feinde='human_merc,Weequay,Rodian', seite='bande', wort='',
  start='Jemand hat auf dem alten Kanal geklopft. Dreimal, Pause, zweimal. So haben die Kinder geklopft, wenn das Essen vor der Tuer stand. In dem Haus, in dem ich der Geist war. Sie muessen heute erwachsen sein.',
  intro=[('Ila', 'Es ist kleiner. Das Haus war riesig. Ich habe drei Monate gebraucht, um alle Dielen zu kennen, die knarren.'), ('Du', 'Sie wissen nicht, wer du warst?'), ('Ila', 'Sie glauben, sie hatten einen Geist. Er war hoeflich. Mehr weiss keiner.')],
  takte='''takt sturm 6 alarm | Die Eintreiber vor dem Haus
sag an | Eintreiber Mokk | Das Haus gehoert ab heute Herrn Dravis! Mit allem, was drin spukt!
sag mitte | Ila | Mit allem, was drin spukt. Hast du das gehoert? Das bin ich.
takt halten 38 beschuss | Die Tuer halten
sag an | Ila | Drei, vier. Die vierte Diele knarrt. Wenn sie knarrt, ist einer drin. Dann drehst du dich um.
sag mitte | Perrin Holt | Wer seid ihr? Warum klopft da jemand? Drinnen klopft jemand!
sag ende | Ila | Das war ich. Alte Gewohnheit. Damit sie keine Angst haben.
takt sturm 7 dunkel hinten | Sie kommen durch den Keller
sag an | Ila | Durch den Keller. Da habe ich geschlafen. Da kommt mir keiner rein.
takt boss 640 regel=helfer,dunkel,wut | Der Mann, der Haeuser sammelt | human_merc_key,human_merc | Dravis
sag an | Dravis | Ein leeres Haus und eine Spukgeschichte. Dafuer sterbt ihr?
sag ende | Ila | Es war nie leer. Das war ja das Schoene.''',
  frage='Als wir klein waren, gab es hier einen Geist. Wir haben ihm Essen hingestellt. Eines Tages hat er sich bedankt, mit Klopfen, und dann war er weg. Ihr habt vorhin genauso geklopft. Woher kennt ihr das?',
  wahl=[('Frag sie. Sie steht neben mir und haelt die Luft an.', 'hell', 'moral +2; schueler treueplus 2', 'Frau Klopf. Ihr seid Frau Klopf. Meine Schwester hat gesagt, Geister werden nicht aelter. Sie hatte recht. Ihr seht genauso traurig aus wie damals. Kommt rein. Es gibt Suppe.', 'Ila hat zum ersten Mal am Tisch gesessen. Sie hat trotzdem zweimal geklopft, bevor sie den Loeffel nahm.', 'Vier Teller. Sie haben immer vier Teller hingestellt, und sie waren zu dritt. Nach all den Jahren. Ich muss jetzt kurz in den Gang. Es ist nur Staub.'),
        ('Manche Geister kommen eben wieder.', 'neutral', 'schueler treueplus 1', 'Dann stelle ich heute Abend einen Teller hin. Fuer alle Faelle.', 'Der Teller stand vor der Tuer. Am Morgen war er leer und abgewaschen.', 'Du haettest es ihm sagen koennen. Du hast mich gelassen. Weisst du, ich bin gern sein Geist. Es ist das Einzige, was ich je gut gemacht habe, ohne dass jemand Angst hatte.'),
        ('Kenne ich nicht. Das macht vierhundert Credits.', 'dunkel', 'moral -2; credits +400; schueler treueplus -1', 'Vierhundert. Natuerlich. Hier. Ich dachte nur, einen Moment lang.', 'Du hast kassiert. Ila hat auf dem Weg zum Schiff an keine Tuer geklopft.', 'Ich haette auch nichts gesagt. Darum bin ich nicht wuetend auf dich. Ich bin nur leiser heute.')],
  chronik='Tatooine. Ein Haus, vier Teller, ein Geist mit Lichtschwert.')
m(wer='meister', s='a', n='Archivarin Sone', t='ow_z_kauffrau_f1|monk|Merchant', karte='duel_dantooine_enclave', titel='Der Platz am Fenster', feinde='human_merc,human_merc_key,Rodian', seite='bande', wort='',
  start='Eine Freundin huetet auf Dantooine, was von einer alten Bibliothek uebrig ist. Heute wird sie ausgeraubt. Eines der Buecher habe ich vor fuenfzig Jahren ausgeliehen und falsch zurueckgestellt. Man soll seine Schulden kennen.',
  intro=[('Ordan Veyl', 'Hier stand das Fenster. Zwei Stuehle. Der zweite kam erst am vierten Tag.'), ('Du', 'Und jetzt stehen dort Diebe.'), ('Ordan Veyl', 'Diebe lesen wenigstens, was sie stehlen. Manchmal. Komm. Ohne Eile, aber schnell.')],
  takte='''takt vor 6 | Durch die Enklave zum Archiv
sag an | Ordan Veyl | Sie sind zu elft und haben Angst vor der Dunkelheit. Das ist kein Vorwurf. Das ist ein Hinweis.
sag mitte | Ordan Veyl | Hinter dir. Danke. Ich haette es auch gesagt, wenn du es nicht schon gewusst haettest.
takt halten 40 beschuss | Die Regale halten
sag an | Archivarin Sone | Nicht gegen die Regale! Kaempft, wo ihr wollt, aber NICHT gegen die Regale!
sag mitte | Ordan Veyl | Sie war schon immer so. Ich habe einmal hier gegessen. Ein Apfel. Sie hat es nicht vergessen.
takt boss 660 regel=schild,helfer,wut | Der Sammler | human_merc_key,human_merc | Sammler Corvane
sag an | Sammler Corvane | Ein Band mit Randnotizen, Meister Jedi. In der Handschrift eines gewissen Grafen. Wissen Sie, was man dafuer bezahlt?
sag mitte | Ordan Veyl | Ja. Ich habe dafuer bezahlt. Fuenfzig Jahre lang.
sag ende | Ordan Veyl | Er hat nie begriffen, was er da in der Hand hatte. Es war Seite vierzig. Es ging um Stuehle.''',
  frage='Hier ist der Band. Dooku hat ihn als Junge vollgeschrieben, und der alte Mann dort hat darunter geantwortet, Zeile fuer Zeile. Er sagt, ich soll dich fragen, was damit geschieht. Er selbst sieht nicht hin.',
  wahl=[('Er kommt zurueck ans Fenster. Neben einen zweiten Stuhl.', 'hell', 'moral +3; crew treueplus meister 1', 'Zwei Stuehle. Das macht hier zusaetzlich Staub. Ich erlaube es.', 'In einer Ruine auf Dantooine steht ein Regal mit einem Buch, ein Fenster ohne Glas und zwei Stuehle.', 'Ich habe die letzte Randnotiz gelesen. Sie war von ihm. Ich hatte sie nie bemerkt. Sie lautet: Du hattest recht, aber ich sitze gut. Ich habe lange gelacht. Danach nicht mehr.'),
        ('Ordan soll ihn behalten.', 'neutral', 'crew treueplus meister 2', 'Er hat ihn genommen und einen Leihschein ausgefuellt. Rueckgabe: offen. Zum ersten Mal in meinem Leben schreibe ich offen.', 'Ordan Veyl liest abends. Manchmal schreibt er etwas an den Rand.', 'Ich antworte ihm noch immer. Auf dem Papier streitet es sich leichter. Er unterbricht mich nicht mehr. Ich hatte vergessen, wie sehr mir das fehlt.'),
        ('Verbrennen. Seine Worte haben genug angerichtet.', 'dunkel', 'moral -2', 'In diesem Haus hat noch nie jemand ein Buch verbrannt. Ich drehe mich um. Aber ich zaehle die Seiten.', 'Es brennt nicht gut, altes Papier. Ordan Veyl ist geblieben, bis die letzte Seite fort war.', 'Du wolltest mich schuetzen, nehme ich an. Es waren nicht seine Worte, die etwas angerichtet haben, weisst du. Es war mein Nicken. Das stand in keinem Buch.')],
  chronik='Dantooine. Ein Buch, zwei Handschriften, ein alter Streit um einen Stuhl.')
