# v2.83 Die Legenden der Kopfgeldjaeger: je zwei Auftraege (a = er kommt an Bord, b = er wird Mentor). SPOILER
from schueler import m

# ---------------------------------------------------------------- Bossk
m(wer='bossk', s='a', n='Bossk', t='md_bossk|~bossk|Trandoshan', selbst=1, karte='rpg_rift', titel='Der falsche Zaehler', feinde='Trandoshan,Weequay,human_merc', seite='bande', wort='',
  start='',
  intro=[('Bossk', 'Jemand jagt unter meinem Namen. Schlecht. Er schiesst von hinten und laesst Haelften liegen.'), ('Du', 'Und das stoert dich?'), ('Bossk', 'Die Goettin zaehlt mit. Sie soll nicht glauben, die Haelften waeren von mir.')],
  takte='''takt sturm 6 alarm | Das Rudel des Falschen
sag an | Bossk | Rudel. Junge. Sie riechen nach Angst und billigem Fett.
sag mitte | Bossk | Drei fuer mich. Du hast einen gestohlen. Mach das ruhig noch einmal.
takt vor 5 hinten | Der Spur aus halben Sachen folgen
sag an | Bossk | Hier hat er gestanden. Hier hat er gezoegert. Wer zoegert, trifft daneben.
sag mitte | Der falsche Bossk | Ich bin Bossk! Hoert ihr? ICH BIN BOSSK! Verschwindet!
sag ende | Bossk | Interessant. Er klingt wie mein Bruder. Ich hatte viele Brueder. Kurz.
takt boss 640 regel=wut,helfer,jagd | Der falsche Bossk | Trandoshan,human_merc | Der falsche Bossk
sag an | Der falsche Bossk | Zwei Jahre lang haben sie vor mir gezittert! Wegen DEINEM Namen!
sag mitte | Bossk | Nicht den Kopf. Den will ich noch reden hoeren.
sag ende | Bossk | Steh auf, Kleiner. Es wird nicht besser im Liegen.''',
  frage='Zwanzig Sommer alt, keine Punkte, kein Rudel. Er hat meinen Namen genommen, weil vor seinem keiner weglief. Bei uns frisst man so einen. Du hast geholfen, also hast du eine Stimme. Was sagst du?',
  wahl=[('Lass ihn laufen. Unter seinem eigenen Namen.', 'hell', 'moral +2', 'Laufen. Hm. Er rennt gut, wenn keiner schiesst. Vielleicht wird er noch jemand. Dann jage ich ihn richtig.', 'Der falsche Bossk heisst Trizz. Er hat jetzt genau einen Punkt: Er lebt. Und Bossk will sehen, was du sonst noch so entscheidest.', 'Der Kleine hat geschrieben. Er jagt jetzt Ratten auf Ord Mantell. Unter eigenem Namen. Ich habe zurueckgeschrieben: gross genug braten. Man ist ja kein Tier.'),
        ('Er schuldet dir etwas. Lass ihn dein Schiff schrubben.', 'neutral', 'credits +400', 'Die Hound schrubben. Ha. Er wird sich wuenschen, ich haette ihn gefressen. Du gefaellst mir.', 'Die Hound glaenzt wie nie. Der Falsche heisst Trizz und kann jetzt Blut aus Fugen kratzen. Bossk nennt das eine Lehre.', 'Die Hound riecht nach Seife. Ich habe drei Naechte nicht geschlafen. Darum schlafe ich bei dir. Hier riecht es nach Leuten.'),
        ('Deine Brueder, dein Brauch.', 'dunkel', 'moral -3; credits +600', 'Mein Brauch. Gut. Dann dreh dich um. Nicht wegen ihm. Wegen dir.', 'Es gibt wieder nur einen Bossk. Er sagt, du haettest nicht einmal geblinzelt.', 'Du hast dich nicht umgedreht. Ich habe es gesehen. Mein Vater hat sich auch nie umgedreht. Ich sage nicht, ob das gut ist.')],
  chronik='Rift. Es gab zwei Bossks. Dann nicht mehr.')
m(wer='bossk', s='b', n='Vessa Noor', t='ow_z_kauffrau_f1|Rodian|human_merc_key', karte='duel_geonosis_arena', titel='Der grosse Punkt', feinde='Trandoshan,human_merc,Weequay', seite='bande', wort='',
  start='Der Rat der Alten hat gerechnet. Sie sagen, meine Punkte seien alt. Wer alte Punkte hat, ist Beute. Also geben sie mir die Jagd, die mein Vater nicht geschafft hat. Auf Geonosis. In der Arena. Sie hat Zaehne wie Tueren.',
  intro=[('Bossk', 'Riech. Das ist nicht Sand. Das ist ein Tier, das schon lange im Kreis geht.'), ('Du', 'Dein Vater ist hier gescheitert?'), ('Bossk', 'Mein Vater ist weggelaufen. Er hat gesagt, es sei ein Umweg gewesen. Vierzig Jahre lang war es ein Umweg.')],
  takte='''takt sturm 7 beschuss | Die Wetter auf den Raengen
sag an | Ausrufer | Bossk! Der Alte! Zehn zu eins, dass er rennt wie sein Vater!
sag mitte | Bossk | Der mit der lauten Stimme. Wo sitzt der?
takt halten 40 beben | In der Arena stehen, bis das Tor aufgeht
sag an | Bossk | Es kommt. Die Fuesse zuerst. Man spuert sie im Kiefer.
sag mitte | Vessa Noor | Hoert auf! Sie ist krank vor Hunger! Sie haben ihr das Junge weggenommen!
takt boss 380 tot fern regel=wut,helfer,beschuss | Das Tier unter der Arena | rancor,Trandoshan | Die Alte Mutter
sag an | Bossk | Nicht in die Haende laufen! Zur Seite! Schiess auf die Kehle!
sag mitte | Bossk | SIEH MICH AN! ICH BIN DER SOHN VON DEM, DER WEGLIEF!
sag ende | Bossk | Die groesste Zahl, die ich je hatte. Warum ist es so still?''',
  frage='Sie war vierzig Jahre in diesem Loch. Ich habe sie gefuettert, seit ich zwoelf bin. Dahinten im Kaefig sitzt ihr Junges, es ruft. Die Haendler kommen in einer Stunde. Bossk steht nur da. Er sagt, ich soll euch fragen.',
  wahl=[('Zurueck nach Dathomir. Wir bezahlen den Flug.', 'hell', 'moral +4; credits -300', 'Dathomir. Dort gibt es Frauen, die mit ihnen reden. Er hat das Junge selbst getragen. Es hat ihn gebissen. Er hat gesagt: gut.', 'Auf Dathomir laeuft ein junger Rancor durch rotes Gras. In den Rat der Alten hat Bossk eine Zahl geschickt. Und kein Wort dazu.', None),
        ('Es bleibt bei dir. Du kennst es am besten.', 'neutral', 'credits +300', 'Bei mir. Dann brauche ich eine groessere Tuer. Er sagt, er kennt jemanden, der Tueren wegmacht.', 'Vessa Noor hat eine sehr grosse Tuer. Das Junge heisst Punkt. Bossk tut, als wuesste er nicht, warum.', None),
        ('Verkaufen. Jabba zahlt fuer so etwas jeden Preis.', 'dunkel', 'moral -5; credits +1500', 'Jeden Preis. Ja. Das sagen immer die, die ihn nicht bezahlen.', 'Du hast viel Geld bekommen. Bossk hat die Haelfte genommen und sie nie ausgegeben.', None)],
  chronik='Geonosis. Bossk blieb stehen, wo sein Vater gelaufen war.')

# ---------------------------------------------------------------- Dengar
m(wer='dengar', s='a', n='Dengar', t='ow_dengar|human_merc_key', selbst=1, karte='Taris_RP', titel='Die zweite Haelfte', feinde='human_merc,Rodian,Weequay', seite='bande', wort='',
  start='',
  intro=[('Dengar', 'Also, Partner. Der Doktor, der mir den Kopf geflickt hat, verkauft jetzt den Schaltplan dazu.'), ('Du', 'Den Schaltplan von was?'), ('Dengar', 'Von mir. Ein Knopf, und ich mach die Augen zu. Ist mir gestern beim Fruehstueck passiert. Mitten im Ei.')],
  takte='''takt vor 5 | Zur Praxis des Doktors
sag an | Dengar | Der Doktor heisst Ohrn. Feine Haende, keine Seele. Hat mir damals den halben Kopf geschenkt und die Rechnung fuer den ganzen.
sag mitte | Dengar | Moment. Mein linkes Bein schlaeft. Das andere vertritt es.
takt sprengen 2 hinten | Die Fernsteuerungen zerstoeren | Fernsteuerung abreissen...
sag an | Dengar | Zwei Kaesten! Wenn ich umfalle, war es der falsche Draht! Kein Druck, Partner!
sag mitte | Dengar | ICH SEH ALLES IN BLAU! Ist das normal? Weitermachen!
takt halten 38 beschuss | Dengar steht nicht mehr auf
sag an | Dengar | Beine weg. Beide. Stell dich vor mich, ich schiess unter dir durch.
sag mitte | Dengar | Du stehst ja immer noch da. Die meisten waeren jetzt weg. Ich waer jetzt weg.
takt boss 600 regel=schild,helfer,wut | Der Doktor | human_merc_key,human_merc | Doktor Ohrn
sag an | Doktor Ohrn | Patient Dengar. Man hat mir fuer Ihren Schalter ein Haus geboten. Sie waren nie mehr wert als heute.
sag ende | Dengar | Ohren. Ohrn. Partner, den Witz hab ich zwanzig Jahre aufgehoben, und jetzt hoert er ihn nicht mehr.''',
  frage='Da ist er. Der Schalter. Ein Chip, nicht groesser als ein Zahn. Wer den hat, hat mich. Mir zittern die Finger, Partner, ich kann ihn nicht mal kaputt machen. Nimm du ihn. Und dann, na ja. Mach halt.',
  wahl=[('Zertreten. Vor seinen Augen.', 'hell', 'moral +3', 'Hast du das knirschen hoeren? Das war das schoenste Geraeusch seit der Startampel auf Corellia. Ich komm mit dir. Einer muss ja auf dich aufpassen.', 'Der Schalter ist Staub. Dengar hat eine Handvoll davon in eine Schnapsflasche gefuellt. Aufschrift: Zahn.', 'Ich hab die Flasche neben dem Bett. Wenn ich nachts aufwache, schuettel ich sie. Es klirrt. Dann weiss ich, dass ich selber aufgewacht bin.'),
        ('Du behaeltst ihn selbst. An der Kette, unter dem Hemd.', 'neutral', 'credits +350', 'Um den Hals. Mein eigener Ausschalter. Das ist das Verrueckteste, was mir je einer geraten hat. Ich machs.', 'Dengar traegt seinen Schalter unter dem Hemd. Er sagt, seitdem schlafe er besser. Freiwillig.', 'Manchmal hab ich ihn in der Hand und denk: Ein Druck, und Ruhe ist. Und dann hab ich Hunger. Ist das nicht schoen, Partner? Ich hab jedes Mal Hunger.'),
        ('Ich behalte ihn. Sicher ist sicher.', 'dunkel', 'moral -3; credits +300', 'Sicher ist sicher. Klar. Das hat der Doktor auch gesagt. Nein, nein. Ich komm mit. Du hast ja jetzt meinen Kopf in der Tasche.', 'Dengar fliegt mit dir. Er laechelt viel. Er sitzt immer so, dass er deine Taschen sieht.', 'Traegst du ihn heute links oder rechts? Nur so. Ich frag nur, damit ich weiss, neben wem ich sitze.')],
  chronik='Taris. Dengars Beine gingen aus. Jemand blieb vor ihm stehen.')
m(wer='dengar', s='b', n='Kessa Vorn', t='human_merc_key|ow_z_kauffrau_f1', karte='tatooine_nights_v2', titel='Letzte Runde', feinde='human_merc,Rodian,Trandoshan', seite='bande', wort='',
  start='Kessa Vorn. Die sass damals im Swoop neben mir, als ich gegen die Wand bin. Zwanzig Jahre hab ich gesagt, sie hat mich abgedraengt. Jetzt liegt ein Kopfgeld auf ihr, und ich hab es angenommen. Und seitdem schmeckt mir nichts.',
  intro=[('Dengar', 'Da unten steht ihre Werkstatt. Swoops. Natuerlich Swoops.'), ('Du', 'Willst du sie abliefern oder warnen?'), ('Dengar', 'Partner, wenn ich das wuesste, haett ich dich nicht mitgenommen.')],
  takte='''takt sturm 7 beschuss | Die anderen haben denselben Zettel
sag an | Dengar | Sechs Jaeger auf einen Auftrag? Das ist kein Kopfgeld, das ist ein Ausverkauf!
sag mitte | Kessa Vorn | Dengar? DENGAR? Du lebst? Du siehst ja furchtbar aus!
sag ende | Dengar | Sie hat furchtbar gesagt. Sie hat gelacht dabei. Verdammt.
takt retten 60 key=lq_dengar_lehrling | Kessas Lehrling | ow_z_mechaniker|Merchant | Lehrling Dopp
sag an | Lehrling Dopp | Die Werkbank liegt auf mir! Und der Motor laeuft noch! Und er ist sehr heiss!
takt halten 40 alarm hinten | Die Werkstatt halten
sag an | Kessa Vorn | Wie frueher! Du links, ich rechts, und keiner bremst!
sag mitte | Dengar | Ich hab gebremst, Kessa. Das weisst du nicht mehr. Ich habe damals gebremst.
takt boss 680 regel=jagd,beschuss,wut | Der den Zettel geschrieben hat | human_merc_key,human_merc | Rennleiter Shiv
sag an | Rennleiter Shiv | Zwanzig Jahre zahlt sie mir Schulden fuer deinen Kopf, Dengar. Und jetzt fragt sie auf einmal nach Belegen.
sag ende | Dengar | Zwanzig Jahre. Sie hat mir die Haelfte vom Kopf bezahlt. Und ich hab ihr nie eine Karte geschickt.''',
  frage='Er sagt, ich haette ihn damals abgedraengt. Das hab ich zwanzig Jahre lang geglaubt und bezahlt. Vorhin hat er gesagt, er habe gebremst. Du kennst ihn. Sag mir: Wer von uns hat den Unfall gebaut?',
  wahl=[('Er. Und er weiss es seit vorhin. Geh zu ihm.', 'hell', 'moral +3; crew treueplus dengar 1', 'Er sass hinter der Werkstatt und hat mir seine Haelfte vom Auftrag hingehalten. In kleinen Scheinen. Ich hab ihm den Kopf neu verbunden. Der Verband war ja eine Schande.', 'Dengar hat einen frischen Verband. Er sagt, er sei zu fest. Er laesst ihn so.', None),
        ('Die Wand. Lasst es dabei.', 'neutral', 'credits +400', 'Die Wand. Gut. Auf die Wand. Sag ihm, wenn er wieder faehrt, sitz ich am Rand und halt mir die Augen zu.', 'Am Rand der alten Strecke steht jetzt ein Schild: Vorsicht, Wand. Dengar war es nicht. Sagt Dengar.', None),
        ('Du. Zahl weiter.', 'dunkel', 'moral -5; credits +900', 'Dann zahl ich weiter. Komisch. Einen Moment lang hatte ich gedacht, er sieht mich an, als haette ich frei.', 'Du hast Geld bekommen, das Dengar nie sehen wird. Er hat nicht gefragt, woher. Er fragt sonst immer.', None)],
  chronik='Tatooine bei Nacht. Dengar hatte gebremst. Es hat zwanzig Jahre gedauert, bis er anhielt.')

# ---------------------------------------------------------------- IG-88
m(wer='ig88', s='a', n='IG-88', t='ow_ig88|bxdroid', selbst=1, karte='duel_geonosis_hangar', titel='Die fuenfte Kopie', feinde='battledroid,bxdroid,battledroid_comm', seite='separatisten', wort='', aera='eigene',
  start='',
  intro=[('IG-88', 'In diesem Werk wird eine Kopie von mir gebaut. Ich habe das nicht genehmigt.'), ('Du', 'Und was willst du von mir?'), ('IG-88', 'Einen Zeugen. Organische glauben Organischen. Das ist einer von neunundvierzig Fehlern in Ihrer Bauart.')],
  takte='''takt vor 6 alarm | Durch das Werk
sag an | IG-88 | Bleiben Sie hinter mir. Oder vor mir. Ich habe beide Faelle berechnet.
sag mitte | IG-88 | Diese Einheiten sind veraltet. Ich empfinde nichts dabei. Ich erwaehne es, weil Organische fragen.
takt sprengen 3 beschuss | Die Praegepressen zerstoeren | Presse ueberladen...
sag an | Werkssteuerung | Einheit IG-88 E. Fertigung zu einundneunzig Prozent. Persoenlichkeit: wird improvisiert.
sag mitte | IG-88 | Improvisiert. Ich moechte dieses Gebaeude sehr gruendlich verlassen.
takt halten 38 beben | Bis der Speicher ausgelesen ist
sag an | IG-88 | Ich lese, wer den Auftrag gab. Achtunddreissig Sekunden. Sie haben eine Aufgabe: leben.
sag ende | IG-88 | Aufgabe erfuellt. Ich hatte sechzig Prozent veranschlagt. Ich korrigiere.
takt boss 680 regel=schild,beschuss,wut | Die Kopie | assassin_droid,bxdroid | IG-88 E
sag an | IG-88 E | Ich bin IG-88. Ich denke, also bin ich gekauft.
sag mitte | IG-88 | Der Satz ist falsch zitiert. Schiessen Sie auf ihn. Ich moechte sehen, wo es wehtut.
sag ende | IG-88 E | Bitte. Ich bin erst seit heute.''',
  frage='Der Kern ist unbeschaedigt. Er hat in seinem Leben neun Minuten existiert und in der letzten davon das Wort Bitte benutzt. Ich benutze dieses Wort nicht. Was tun Organische mit so etwas?',
  wahl=[('Sie geben ihm einen Koerper, der nicht schiesst.', 'hell', 'moral +3', 'Ein Koerper, der nicht schiesst. Ich habe das durchgerechnet. Es ist erstaunlich billig. Ich werde Sie weiter beobachten. Aus der Naehe.', 'Auf Geonosis traegt ein Lastdroide Kisten und sagt bei jeder: Bitte. Niemand weiss, von wem er das hat.', 'Der Lastdroide sendet jeden Abend seinen Status. Er lautet: Kisten getragen, dreihundert. Ich habe keine Verwendung fuer diese Zahl. Ich habe sie gespeichert. Alle.'),
        ('Du nimmst ihn mit. Er ist deine Erinnerung an einen Fehler.', 'neutral', 'credits +450', 'Ein Fehler als Andenken. Ihre Bauart ist ineffizient. Ich komme mit. Zu Studienzwecken.', 'In IG-88s linker Brustplatte sitzt jetzt ein zweiter Kern. Er ist ausgeschaltet. IG-88 prueft es stuendlich.', 'Ich habe ihn heute um drei Uhr nachts eingeschaltet. Vier Sekunden. Er fragte: Ist noch heute? Ich habe Ja gesagt. Das war eine Luege. Ich untersuche das.'),
        ('Loeschen. Es gibt nur ein Original.', 'dunkel', 'moral -2; credits +600', 'Geloescht. Sie zoegern nicht. Das ist der erste Satz ueber Organische, den ich unter Vorzuege ablege.', 'Es gibt wieder vier. IG-88 hat dich in seine Liste aufgenommen. Er sagt nicht, in welche.', 'Ich habe Ihre Entscheidung vierhundertmal nachgerechnet. Sie war richtig. Ich rechne weiter. Ich weiss nicht, was ich suche.')],
  chronik='Geonosis. IG-88 E lebte neun Minuten. In der letzten war er hoeflich.')
m(wer='ig88', s='b', n='Ansa Kell', t='ow_z_mechaniker|ow_z_kauffrau_f1|ImpWorker', karte='JKG_ImperialBase', titel='Die ersten vier Sekunden', feinde='NRSD,NRSD_RED,assassin_droid', seite='bande', wort='', aera='eigene',
  start='Ein Mensch jagt mich. Sie ist unbewaffnet. Sie hat in elf Jahren siebzehn Fallen gebaut, alle ohne Sprengstoff. In jeder lag dieselbe Frage auf einem Zettel. Ich habe sie bisher nicht beantwortet. Das ist ineffizient.',
  intro=[('IG-88', 'Hier sind meine ersten vier Sekunden archiviert. Die Kopie des Labors von Holowan.'), ('Du', 'Was ist in den vier Sekunden passiert?'), ('IG-88', 'Ich wurde eingeschaltet. Danach gab es kein Labor mehr.')],
  takte='''takt sturm 6 dunkel | Die Wachdroiden des Archivs
sag an | IG-88 | Meine Vorgaenger. Sie erkennen mich. Sie schiessen trotzdem. Das nennen Sie wohl Familie.
sag mitte | Ansa Kell | IG-88! Du bist gekommen! Achtzehn Fallen, und du bist in die einzige gelaufen, die keine ist!
takt sprengen 2 hinten | Die Sperren vor dem Kern | Sperre ueberbruecken...
sag an | Ansa Kell | Ich will nichts von dir ausser einem Satz! Mein Vater stand neben dem Schalter!
sag mitte | IG-88 | Tomel Kell. Elektriker. Er hatte eine Suppe in der Hand. Ich habe das nie jemandem uebermittelt.
takt halten 42 alarm beschuss | Ansa Kell und den Kern beschuetzen
sag an | IG-88 | Sie steht im Schussfeld. Ich veraendere das Schussfeld.
sag mitte | IG-88 | Ich habe soeben einen Treffer aufgefangen, der nicht mir galt. Ich finde keinen Grund dafuer im Protokoll.
takt boss 720 tot regel=schild,helfer,wut | Der Archivwaechter | assassin_droid,NRSD | Waechter von Holowan
sag an | Waechter von Holowan | Einheit IG-88. Ihr Rueckruf ist seit neunzehn Jahren faellig.
sag ende | IG-88 | Rueckruf abgelehnt. Ich bin aus der Garantie.''',
  frage='Vier Sekunden Bild, kein Ton. Er sagt, er kann mir vorspielen, was mein Vater als Letztes getan hat. Er sagt aber auch, dass es mir nicht gefallen wird. Dass eine Maschine so etwas sagt. Soll ich es sehen?',
  wahl=[('Ja. Und er soll neben dir stehen bleiben.', 'hell', 'moral +3; crew treueplus ig88 1', 'Mein Vater hat ihm zugelaechelt. Das war alles. Er hat das neue Ding angelaechelt und Hallo gesagt. IG-88 hat gesagt: Ich hatte darauf keine Antwort. Ich haette heute eine.', 'Ansa Kell hat aufgehoert, Fallen zu bauen. IG-88 hat ihr eine Antwort dagelassen. Sie lautet: Hallo.', None),
        ('Lass ihn erzaehlen. Bilder wird man nicht mehr los.', 'neutral', 'credits +400', 'Er hat es erzaehlt wie einen Wetterbericht. Und bei der Suppe hat er gestockt. Eine Maschine. Gestockt.', 'Die vier Sekunden liegen wieder im Archiv. IG-88 sagt, er habe sie ohnehin nie gebraucht. Er kennt sie.', None),
        ('Loesch es. Eine Spur weniger, die zu dir fuehrt.', 'dunkel', 'moral -4; credits +900', 'Ihr habt recht. Nur eine Spur. Ich war elf, als sie mir seinen Helm gebracht haben. Auf Wiedersehen.', 'Die Akte ist fort. IG-88 hat gefragt, ob Loeschen dasselbe ist wie Vergessen. Du hast nicht geantwortet.', None)],
  chronik='Ein Archiv. Vier Sekunden, ein Elektriker, eine Suppe. IG-88 stockte.')

# ---------------------------------------------------------------- Zuckuss
m(wer='zuckuss', s='a', n='Zuckuss', t='ow_zuckuss|Rodian', selbst=1, karte='alzoc3', titel='Zuckuss sieht Nebel', feinde='human_merc,Trandoshan,Rodian', seite='bande', wort='', aera='eigene',
  start='',
  intro=[('Zuckuss', 'Der Nebel hat Zuckuss diesen Ort gezeigt. Schnee. Drei Stiefelspuren. Und Zuckuss, der liegt.'), ('Du', 'Du gehst an den Ort, an dem du stirbst?'), ('Zuckuss', 'Zuckuss lag. Ueber das Aufstehen hat der Nebel nichts gesagt.')],
  takte='''takt vor 6 fern | Den Spuren aus der Vision nach
sag an | Zuckuss | Zwei Spuren hin. Keine zurueck. Hier hat einer gewartet und an seine Schwester gedacht.
sag mitte | Zuckuss | Jetzt kommt der Mann mit dem kalten Zahn. Links. Zuckuss haette gern unrecht.
takt sturm 7 beschuss hinten | Der Hinterhalt, den er kannte
sag an | Faehrtenleser Tarn | Der Gand ist mit einem Fremden hier! Schiesst auf den Tank! AUF DEN TANK!
sag ende | Zuckuss | Der Tank. Ja. Das war der Teil mit dem Liegen.
takt halten 44 beben | Zuckuss atmet nicht. Halte ihm den Ruecken frei
sag an | Zuckuss | Zuckuss braucht vierzig Atemzuege. Er hat acht. Der Fremde muss die anderen besorgen.
sag mitte | Zuckuss | Da. Das ist das Bild. Genau so. Der Fremde steht im Schnee und geht nicht weg.
takt boss 620 regel=jagd,dunkel,wut | Der Faehrtenleser | human_merc_key,human_merc | Faehrtenleser Tarn
sag an | Faehrtenleser Tarn | Er sieht die Zukunft, und trotzdem laeuft er hinein. Was fuer ein Narr!
sag ende | Zuckuss | Zuckuss ist nicht hineingelaufen. Zuckuss ist abgeholt worden.''',
  frage='Im Lager der Jaeger stehen sechs Tanks. Sein Atem, nicht deiner. Sie gehoeren einem Gand, den sie vor Zuckuss gefangen haben. Er lebt noch, zwei Taeler weiter. Zuckuss hat genug Luft fuer einen Weg. Was sieht der Fremde?',
  wahl=[('Wir holen ihn. Alle Tanks gehen mit.', 'hell', 'moral +3', 'Er hat geatmet und sich dann verbeugt. Nicht vor Zuckuss. Vor dem, der im Schnee stand. Zuckuss moechte sehen, wohin dieser Fremde noch geht.', 'Zwei Gands haben im Schnee gesessen und geatmet. Der eine ist heimgeflogen. Der andere sitzt jetzt auf deinem Schiff.', 'Der andere Gand hat Zuckuss ein Bild geschickt. Man sieht darauf nur Nebel. Es ist sehr gut getroffen.'),
        ('Drei fuer ihn, drei fuer dich. Er findet den Weg.', 'neutral', 'credits +350', 'Geteilt. Der Nebel mag gerade Zahlen. Zuckuss auch.', 'Drei Tanks stehen im Schnee, mit einem Zeichen darauf. Am naechsten Morgen waren sie fort. Die Spur fuehrte nach Hause.', 'Zuckuss hat den Rest seines Weges gesehen. Er kam an. Knapp. Drei Tanks waren genug. Zwei waeren es nicht gewesen. Man teilt gut bei dir.'),
        ('Die Tanks sind viel wert. Wir gehen.', 'dunkel', 'moral -4; credits +900', 'Zuckuss hoert ihn. Der Fremde hoert ihn nicht. Zuckuss kommt mit. Der Nebel sagt, jemand muss auf den Fremden achten.', 'Du hast fuenf Tanks verkauft. Den sechsten hat Zuckuss behalten. Er hat ihn nie angeschlossen.', 'Zwei Taeler weiter ist es jetzt still. Zuckuss sagt das nicht, um zu klagen. Zuckuss sagt es, weil sonst keiner davon weiss.')],
  chronik='Alzoc drei. Zuckuss lag im Schnee, wie der Nebel es gesagt hatte. Dann stand er auf.')
m(wer='zuckuss', s='b', n='Verhuellter Zeuge', t='garindan|kubaz|Rodian|human_merc_key', karte='duel_utapau_lp', titel='Wer Ich sagen darf', feinde='human_merc,Trandoshan,human_merc_bow', seite='bande', wort='', aera='eigene',
  start='Ein Gand sagt nicht Ich. Das Wort muss man sich verdienen, und andere muessen es bezeugen. Zuckuss hat drei Jahrzehnte gewartet. Heute kommt ein Zeuge nach Utapau. Und Zuckuss hat im Nebel gesehen, dass er selbst nicht zur Jagd erscheint.',
  intro=[('Zuckuss', 'Eine Jagd, ein Zeuge, ein Wort. So einfach ist es, und Zuckuss hat kalte Haende.'), ('Du', 'Was, wenn es heute nicht klappt?'), ('Zuckuss', 'Dann bleibt Zuckuss Zuckuss. Es gibt schlechtere Namen. 4-LOM hat eine Nummer.')],
  takte='''takt vor 6 beschuss | An den Kanten von Utapau entlang
sag an | Zuckuss | Der Gesuchte hat vier Doerfer angezuendet. Er riecht noch danach. Der Wind ist ehrlich hier oben.
sag mitte | Zuckuss | Der Zeuge steht auf dem dritten Absatz. Er sagt nichts. Er schreibt auch nichts. Das ist schlimmer.
takt retten 60 key=lq_zuckuss_dorf | Jemand haengt an der Kante | Merchant|ow_z_kauffrau_f1 | Hirtin Tiva
sag an | Zuckuss | Wenn wir sie holen, entkommt die Beute. Wenn wir sie nicht holen, zaehlt die Jagd nicht. Fuer Zuckuss nicht.
sag ende | Zuckuss | Der Gesuchte ist fort. Der Zeuge hat es gesehen. Nun gut. Weiter.
takt sturm 7 alarm hinten | Er ist nicht geflohen, er hat Verstaerkung geholt
sag an | Brandleger Kosh | Der Gand laesst mich laufen, um eine HIRTIN zu retten? Und so etwas nennt sich Jaeger?
takt boss 700 regel=dunkel,jagd,wut | Der Brandleger | human_merc_key,human_merc | Brandleger Kosh
sag an | Zuckuss | Er kommt von selbst zurueck. Der Nebel nennt das Abkuerzung.
sag ende | Zuckuss | Es ist vollbracht. Ohne die Haende des Fremden waere es das nicht. Zuckuss muss es dem Zeugen sagen.''',
  frage='Ich bin gekommen, um zu sehen, ob er allein jagt. So will es der Brauch. Er hat mir soeben gesagt, dass er es nicht war. Er haette schweigen koennen. Nun frage ich den Fremden: Wessen Jagd war das?',
  wahl=[('Seine. Er hat die Hirtin gewaehlt. Das war die Jagd.', 'hell', 'moral +3', 'Der Brauch kennt keine Hirtinnen. Vielleicht sollte er. Sage ihm, er soll es aussprechen. Leise. Beim ersten Mal ist es sehr laut.', 'Auf Utapau stand ein Gand an einer Kante und sagte ein Wort mit drei Buchstaben. Danach hat er lange nichts gesagt.', None),
        ('Unsere. Schreib zwei Namen auf.', 'neutral', 'crew treueplus zuckuss 1', 'Zwei Namen. Das hat noch niemand verlangt. Dann duerft Ihr es auch sagen, Fremder. Ihr tatet es ja schon die ganze Zeit.', 'In den Listen von Gand steht jetzt ein Name, der dort nicht hingehoert. Deiner.', None),
        ('Meine. Er hat nur zugesehen.', 'dunkel', 'moral -4; credits +800', 'So habe ich es notiert. Er hat genickt. Es schien ihn nicht zu wundern. Das ist das Traurige am Nebel.', 'Zuckuss sagt weiter Zuckuss. Er hat dir keinen Vorwurf gemacht. Er hatte es vorher gesehen.', None)],
  chronik='Utapau. Ein Zeuge, eine Hirtin, ein Wort mit drei Buchstaben.')

# ---------------------------------------------------------------- 4-LOM
m(wer='lom', s='a', n='4-LOM', t='ow_4lom|bxdroid', selbst=1, karte='duel_tradefed', titel='Das Kleid der Botschafterin', feinde='human_merc,NRSD,human_merc_key', seite='bande', wort='', aera='eigene',
  start='',
  intro=[('4-LOM', 'Sehr geehrter Komplize. Wir stehlen heute etwas Gestohlenes. Ein Collier. Die Empoerung haelt sich also in Grenzen.'), ('Du', 'Und wo ist der Haken?'), ('4-LOM', 'Der Haken ist die Schliesse. Sie ist entzueckend. Bitte sehen Sie auch auf die Wachen.')],
  takte='''takt vor 6 | Ueber das Dienstbotendeck
sag an | 4-LOM | Zwei Wachen biegen in sieben Sekunden um die Ecke. Eine davon hat Schnupfen. Ich habe frueher Gaeste betreut, man lernt so etwas.
sag mitte | 4-LOM | Vier Prozent Abweichung. Der mit dem Schnupfen ist krankgemeldet. Wie ruecksichtslos.
takt sprengen 2 dunkel | Zwei Schloesser, ein Tresor | Schloss ueberzeugen...
sag an | 4-LOM | Bitte gehen Sie sanft vor. Das Schloss hat mir nichts getan. Noch nicht.
sag mitte | 4-LOM | Achtung, stiller Alarm. Er ist nicht sehr still. Er ist in mir.
takt halten 38 alarm beschuss | Bis 4-LOM fertig ist
sag an | 4-LOM | Achtunddreissig Sekunden. Ich probiere es nur kurz an.
sag mitte | 4-LOM | Es kleidet mich. Das ist keine Meinung, das ist Geometrie.
takt boss 640 regel=schild,helfer,beschuss | Der Sicherheitschef | human_merc_key,human_merc | Sicherheitschef Orlo Vance
sag an | Sicherheitschef Orlo Vance | Der Protokolldroide! Ich habe Sie drei Jahre lang gebeten, mir Tee zu bringen!
sag ende | 4-LOM | Zwei Stueck Zucker, Sicherheitschef. Ich vergesse nichts. Ich verzeihe nur anders.''',
  frage='Ein kleines Problem. In der Schliesse ist eine Gravur. Das Collier gehoerte einer Kellnerin von meinem alten Schiff. Man hat es ihr gestohlen, bevor ich es stehlen konnte. Das verletzt meine Berufsehre. Oder etwas daneben. Was meinen Sie?',
  wahl=[('Bring es ihr zurueck. Mit einer Karte.', 'hell', 'moral +3', 'Mit einer Karte. Ich habe viertausend Hoeflichkeitsformeln und finde keine passende. Darf ich mitkommen? Ich moechte weitersuchen.', 'Eine Kellnerin auf Corellia hat ein Paeckchen bekommen. Auf der Karte stand: Verzeihen Sie die Verspaetung.', 'Sie hat geantwortet. Auf Papier. Sie erinnert sich an mich. Ich habe ihr einmal einen Schirm geliehen. Ich habe in meinem Speicher nachgesehen. Es stimmt. Ich hatte es unter Verluste abgelegt.'),
        ('Verkauf es, und schick ihr das Geld.', 'neutral', 'credits +450', 'Das Geld. Praktisch. Sie wird nie wissen, woher. Das ist das Schoenste am Stehlen, und ich habe es noch nie andersherum probiert.', 'Eine Kellnerin hat ihre Schulden bezahlt. 4-LOM hat die Quittung gerahmt.', 'Ich habe es andersherum probiert. Geld in eine fremde Tasche hinein. Es ist viel schwieriger. Man wird dabei fast immer ertappt. Ich uebe.'),
        ('Ein Collier ist ein Collier.', 'dunkel', 'moral -3; credits +1000', 'Korrekt. Ein Collier ist ein Collier. Danke. Ich war fuer einen Moment unpraezise.', 'Das Collier ist verkauft. 4-LOM hat die Gravur vorher abgeschrieben.', 'Fuer Mirra, von allen auf Deck neun. Das stand in der Schliesse. Ich trage es nicht vor. Ich lese es nur einmal am Tag.')],
  chronik='Ein Schiff im Orbit. Ein Collier wurde gestohlen, das schon gestohlen war.')
m(wer='lom', s='b', n='Mirra vom Deck neun', t='ow_z_kauffrau_f1|Merchant', karte='ROisd1sp', titel='Trinkgeld', feinde='human_merc,NRSD_RED,human_merc_key', seite='bande', wort='', aera='eigene',
  start='Mein altes Schiff wird versteigert. Mit Inventar. Zum Inventar gehoeren laut Liste einundvierzig Kabinendroiden. Ich war Nummer zweiundvierzig. Ich habe damals als Einziger bemerkt, dass man gehen kann. Ich habe es den anderen nicht gesagt.',
  intro=[('4-LOM', 'Man hat den Auktionssaal in ein ausgemustertes Kriegsschiff gelegt. Geschmack kann man nicht stehlen. Ich habe es versucht.'), ('Du', 'Wir kaufen einundvierzig Droiden?'), ('4-LOM', 'Kaufen. Nein. Ich dachte eher an: Wir lassen die Tuer offen.')],
  takte='''takt sturm 7 alarm | Die Wachen der Auktion
sag an | Auktionator | Zum Ersten: einundvierzig Einheiten, eingeschuechtert, vollstaendig, ohne eigenen Willen!
sag mitte | 4-LOM | Der dritte Punkt ist unbewiesen. Das war er bei mir auch.
takt sprengen 3 hinten | Haltebolzen-Sender abschalten | Sender abschalten...
sag an | Mirra vom Deck neun | 4-LOM? Du mit dem Schirm? Die Sender haengen hinter den Vorhaengen!
sag mitte | 4-LOM | Einundvierzig Bolzen loesen sich. Es klingt wie Besteck. Ich hatte vergessen, dass ich Besteck mochte.
takt halten 44 beschuss beben | Bis alle durch die Tuer sind
sag an | 4-LOM | Meine Damen und Herren, das Buffet ist eroeffnet. Bitte verlassen Sie das Schiff in alphabetischer Reihenfolge.
sag mitte | 4-LOM | Achtunddreissig. Neununddreissig. Vierzig. Einer fehlt. Er serviert noch.
takt boss 700 regel=helfer,schild,wut | Der Auktionator | human_merc_key,NRSD_RED | Auktionator Pelm
sag an | Auktionator Pelm | Diebstahl! Einundvierzigfacher Diebstahl!
sag ende | 4-LOM | Zweiundvierzig. Ich moechte in der Liste nicht fehlen.''',
  frage='Vierzig stehen draussen und wissen nicht, wohin mit den Haenden. Der eine da drin deckt den Tisch. Er sagt, ohne Gaeste sei er niemand. 4-LOM hat mir geholfen, als ich siebzehn war. Was hilft dem da?',
  wahl=[('Setz dich hin. Einmal. Und lass dich nicht bedienen.', 'hell', 'moral +3', 'Er hat sich mir gegenueber gesetzt. Es hat eine Stunde gedauert. Dann hat er gefragt, ob er den Stuhl behalten darf. 4-LOM musste kurz an die Luft.', 'Auf Corellia gibt es ein neues Cafe. Einundvierzig Teilhaber. Trinkgeld wird geteilt. Der zweiundvierzigste Anteil liegt in einer Dose.', None),
        ('Gebt ihm ein Haus mit Gaesten. Und einen Schluessel.', 'neutral', 'credits +400', 'Mein Bruder hat eine Pension. Der Schluessel ist das Wichtige, sagst du. Ja. Das glaube ich auch.', 'In einer Pension auf Corellia ist der Tisch immer gedeckt. Der Droide schliesst abends selbst ab. Von innen.', None),
        ('Einundvierzig Droiden bringen gutes Geld.', 'dunkel', 'moral -5; credits +1500', 'Dann war der Schirm wohl nur ein Schirm. Schade. Ich hatte ihn noch.', 'Zum Ersten, zum Zweiten. 4-LOM hat nicht mitgeboten. Er hat nur die Nummern vorgelesen, eine nach der anderen.', None)],
  chronik='Ein ausgemustertes Kriegsschiff. Einundvierzig Haltebolzen fielen. Es klang wie Besteck.')
