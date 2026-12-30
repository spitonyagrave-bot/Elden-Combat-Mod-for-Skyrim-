# v2.82 Lebendige Galaxis: wiederkehrende Figuren. SPOILER: voller Wendungen. gebaut von ../tools/galaxis.py
# start: erste Begegnung. fragen: [(Frage, Antwort)]. auftrag: Bitte. warte: noch offen. wahl: [(Antwort, ende, zustand, befehle, letzter Satz, Endtext)]
P = []
def p(**k): P.append(k)

p(k='boba', freund='scharf', n='Boba Fett', promi=1, t='boba_fett_rotj|boba_fett_esb|boba_fett', g=['narshaddaa', 'unten1313', 'stadt'], a=['order66', 'imperium'], pose='guard_weapon_low', art='wand', x=34,
  ruf=['Du stehst in meinem Blickfeld.'],
  start='Du suchst jemanden. Ich auch. Wenn es derselbe ist, reden wir jetzt. Sonst reden wir gar nicht.',
  anrede={'jaeger': 'Gildenmarke am Guertel, Hand ruhig. Gut. Dann muss ich dir nicht erklaeren, warum wir reden.', 'jedi,exil': 'Ich weiss, was du bist. Heute zahlt mir dafuer niemand. Heute.'},
  fragen=[('Wen suchst du?', 'Tarn Voss. Buchhalter. Er hat drei Auftraggebern dieselbe Liste verkauft. Einer davon bin ich.'),
          ('Warum erzaehlst du mir das?', 'Weil er Leute hat, die nach hinten sehen. Wenn zwei von vorne kommen, sehen sie nach vorne.')],
  auftrag='Wolkenstadt, untere Ebene. Du gehst laut hinein, ich gehe leise hinein. Der Buchhalter bleibt am Leben, bis ich ihn etwas gefragt habe.',
  warte='Voss sitzt noch auf Bespin. Mit jedem Tag kauft er sich einen Mann mehr.',
  titel='Dieselbe Zielperson', karte='ffa_bespin_city', feinde='human_merc,Rodian,Trandoshan', seite='bande', lohn='lauf ee3',
  intro=[('Boba Fett', 'Er hat neun Mann und eine Tuer. Die Tuer nehme ich.'), ('Du', 'Und die neun Mann?'), ('Boba Fett', 'Du wolltest doch wissen, ob es dieselbe Zielperson ist.')],
  takte='''takt sturm 6 alarm | Voss' Leute aus der Deckung holen
sag an | Boba Fett | Laut sein. Mehr brauche ich nicht von dir.
sag mitte | Boba Fett | Zwei weniger auf deiner linken Seite. Nicht danken.
takt vor 5 beschuss | Zum Kontor durchbrechen
sag an | Tarn Voss | Fett ist hier? FETT ist hier? Schliesst die Tuer! Alle Tueren!
takt boss 620 regel=schild,helfer,wut | Der Leibwaechter | Trandoshan,human_merc | Skarr der Schlaefer
sag an | Skarr der Schlaefer | Voss hat fuer das ganze Jahr bezahlt. Es ist noch viel Jahr uebrig.
sag ende | Boba Fett | Hinter dir. Nicht umdrehen. Es ist erledigt.''',
  frage='Voss ist bei mir. Er hat die Liste noch. Darauf stehen siebzehn Namen, und einer davon lebt nur, weil niemand weiss, wo er wohnt. Mein Auftraggeber will ihn. Was sagst du?',
  wahl=[('Streich den Namen. Den Rest kannst du verkaufen.', 'hell', 2, 'moral +3', 'Ein Name weniger. Mein Auftraggeber zaehlt nicht nach. Du schon, das merke ich mir.', 'Auf der Liste fehlt ein Name. Boba Fett hat nicht gefragt, warum er dir wichtig war.'),
        ('Geschaeft ist Geschaeft. Wir teilen.', 'neutral', 2, 'credits +500', 'Halbe-halbe. Du redest wenig. Das ist selten geworden.', 'Zwei Kopfgeldjaeger, eine Liste, kein Streit. In der Gilde glaubt dir das niemand.'),
        ('Die Liste nehme ich. Allein.', 'dunkel', 3, 'moral -4; credits +1200', 'Nimm sie. Ich habe sie gelesen. Und jetzt weiss ich, auf welcher Seite du stehst.', 'Du hast die Liste. Boba Fett hat dein Gesicht.')],
  danach='Der Name, den wir nicht verkauft haben. Er hat inzwischen eine Tochter. Ich habe nachgesehen. Ich sehe immer nach.',
  danach_f=('Warum hast du nachgesehen?', 'Weil mein Vater auch auf einer Liste stand.'),
  verrat='Du hast mir einmal etwas weggenommen. Ich warte nicht auf eine Entschuldigung. Ich warte auf den Tag, an dem jemand fuer dich bezahlt.')

p(k='fennec', freund='scharf', n='Fennec Shand', promi=1, t='md_fennec|~fennec', g=['narshaddaa', 'coruscant_unten', 'hafen'], a=['order66', 'imperium'], pose='lookout_scan', art='frei', x=0,
  ruf=['Dritter Balkon, linkes Fenster. Nicht hinsehen.'],
  start='Bleib stehen. Noch einen halben Schritt nach links. So. Jetzt sieht er mich nicht, und dich haelt er fuer einen Kunden.',
  anrede={'imperium,inquisitor': 'Uniform. Perfekt. Hinter euch steht sowieso nie jemand freiwillig.'},
  fragen=[('Wer sieht dich nicht?', 'Der Mann, der den Auftrag gegeben hat. Er moechte wissen, ob ich zuverlaessig bin. Ich moechte wissen, warum er das wissen will.'),
          ('Und wenn ich ihn warne?', 'Dann schiesst er auf dich. Er haelt jeden fuer meinen Partner, der laenger als drei Saetze mit mir redet. Das war Satz vier.')],
  auftrag='Ich soll in Nar Shaddaas Unterstadt jemanden abholen, und ich glaube, man holt dort mich ab. Geh vor. Wenn es eine Falle ist, bezahle ich dich. Wenn es keine ist, auch.',
  warte='Der Treffpunkt steht noch. Wer eine Falle baut, hat Geduld.',
  titel='Satz vier', karte='rpg_yalara_2_5', feinde='human_merc,Weequay,Rodian', seite='bande', lohn='visier firepuncher',
  intro=[('Fennec Shand', 'Vier Daecher, drei Ausgaenge, kein einziger Bettler. Wer raeumt hier vorher auf?'), ('Du', 'Jemand, der freies Schussfeld will.'), ('Fennec Shand', 'Dann stehen wir auf der richtigen Seite davon. Los.')],
  takte='''takt vor 5 | Zum Treffpunkt
sag an | Fennec Shand | Geh in der Mitte. In der Mitte geht nur, wer nichts weiss.
takt sturm 7 beschuss hinten | Es ist eine Falle
sag an | Fennec Shand | Und da sind sie. Acht Sekunden zu frueh. Amateure.
sag mitte | Fennec Shand | Der mit dem langen Lauf gehoert mir. Der Rest darf dir gehoeren.
takt halten 34 alarm | Das Schussfeld halten
sag an | Fennec Shand | Ich brauche eine halbe Minute und niemanden, der mich anstoesst.
takt boss 640 regel=beschuss,jagd,helfer | Der Auftraggeber | human_merc_key,human_merc | Rhel Dancer
sag an | Rhel Dancer | Ich wollte nur wissen, ob du besser bist als ich.
sag ende | Fennec Shand | Jetzt weiss er es.''',
  frage='Er lebt. Er sagt, das Kopfgeld auf mich kommt von einem alten Kunden, und er nennt mir den Namen, wenn wir ihn laufen lassen. Was macht man auf deiner Seite mit so jemandem?',
  wahl=[('Den Namen nehmen und ihn laufen lassen.', 'hell', 2, 'moral +2', 'Gut. Ein Mann, der einmal verloren hat, erzaehlt es weiter. Das spart Munition.', 'Fennec Shand hat jetzt einen Namen. Und Rhel Dancer erzaehlt ueberall, dass man euch beide besser nicht anspricht.'),
        ('Er hat auf uns geschossen. Nimm sein Gewehr.', 'neutral', 2, 'credits +400', 'Das Gewehr. Ja. Davon wird er laenger etwas haben als von einer Narbe.', 'Er geht ohne Gewehr nach Hause. Fennec behaelt den Lauf, du das Geld.'),
        ('Ich habe mit ihm schon ueber deinen Preis gesprochen.', 'dunkel', 3, 'moral -5; credits +1000', 'Das war Satz eins von dir. Der einzige, den ich gebraucht haette.', 'Du hast kassiert. Fennec Shand war weg, bevor das Geld gezaehlt war.')],
  danach='Der alte Kunde hat sich entschuldigt. Schriftlich. Ich habe die Karte behalten, falls er es vergisst.',
  danach_f=('Und Rhel Dancer?', 'Verkauft Sonnenschirme auf Corellia. Ich habe einen gekauft. Er hat mich nicht erkannt oder sehr gut gelogen.'),
  verrat='Ich zaehle noch. Du hattest einen Satz. Er war teuer.')

p(k='bib', n='Bib Fortuna', promi=1, t='md_bibfortuna|~bibfortuna', g=['tatooine', 'narshaddaa'], a=['alle'], pose='steht', art='frei', x=0, extra='figur gamorrean|Gamorrean|human_merc 0 58 -20 guard_weapon_low rolle=wache dialog=gx_gamorr heisst=Leibwaechter',
  ruf=['Nicht so laut. Der Erhabene glaubt, ich sei beim Wein.'],
  start='Man hat mich nicht gesehen. Das ist keine Bitte, das ist eine Bezahlung. Sprich leise und stell dich vor meinen Begleiter.',
  anrede={'jaeger': 'Ah. Einer mit Lizenz. Dann weisst du, dass ich hier nicht stehe.'},
  fragen=[('Weiss Jabba, dass du hier bist?', 'Der Erhabene weiss alles. Bis auf das, was ich ihm noch nicht gesagt habe.'),
          ('Was tut ein Majordomus so weit weg vom Thron?', 'Er denkt an die Zeit danach. Jeder Thron hat eine Zeit danach.')],
  auftrag='In einer Halle auf Tatooine liegen zwoelf Kisten. Sie gehoeren dem Erhabenen. Ich zahle das Doppelte, wenn du sie holst, und das Dreifache, wenn du nicht fragst, wohin sie danach gehen.',
  warte='Die Kisten. Mit jeder Nacht zaehlt sie jemand mehr.',
  titel='Doppelt, ohne Fragen', karte='tatooine_nights_v2', feinde='Weequay,Rodian,human_merc', seite='bande', lohn='guertel schmuggler',
  intro=[('Bib Fortuna', 'Zwoelf Kisten. Drei Waechter schlafen, das habe ich bezahlt.'), ('Du', 'Und die anderen?'), ('Bib Fortuna', 'Die habe ich nicht bezahlt. Deshalb bezahle ich dich.')],
  takte='''takt vor 5 dunkel | Leise zur Halle
sag an | Bib Fortuna | Rechts halten. Wer links geht, geht zum Rancor. Nun, dem kleinen.
takt sprengen 3 key=gx_kisten | Kisten verladen | Kiste sichern...
sag an | Bib Fortuna | Nicht hineinsehen. Ich habe hineingesehen. Es hilft nicht.
sag mitte | Waechter | Moment. Heute ist keine Lieferung. WER SEID IHR?
takt sturm 7 alarm | Die unbezahlten Waechter
sag an | Bib Fortuna | Die sind neu. Ich hasse es, wenn sie Neue einstellen, ohne mich zu fragen.
takt boss 600 regel=helfer,wut,jagd | Der Hallenmeister | Weequay2,Weequay | Hallenmeister Tobb
sag an | Hallenmeister Tobb | Ich kenne die Stimme im Funk. Der Erhabene wird sich freuen, dass sein Diener so fleissig ist.''',
  frage='Tobb kennt meine Stimme. In den Kisten sind Papiere: Jabbas Schulden, von Hand, elf Jahre. Wer sie hat, kann ihn sehr freundlich um Dinge bitten. Sie gehoeren jetzt mir. Es sei denn, du bist dumm oder ehrlich.',
  wahl=[('Behalte sie. Und lass Tobb verschwinden, lebend.', 'hell', 2, 'moral +2; credits +600', 'Lebend. Das kostet mehr, aber ich verstehe es. Man weiss nie, wer einmal Zeuge sein soll.', 'Tobb sitzt auf einem Schiff nach irgendwo. Bib Fortuna zaehlt Papiere und die Jahre.'),
        ('Ich will ein Blatt davon. Als Sicherheit.', 'neutral', 2, 'credits +400', 'Ein Blatt. Ich wusste, dass du nicht dumm bist. Ehrlich auch nicht. Wir werden uns verstehen.', 'Du hast ein Blatt aus Jabbas Schuldbuch. Es ist nicht viel wert. Ausser an einem einzigen Tag.'),
        ('Jabba zahlt fuer Treue auch gut.', 'dunkel', 3, 'moral -2; credits +900', 'Natuerlich. Du wirst sehen, wie er Treue bezahlt. Ich habe zwanzig Jahre zugesehen.', 'Jabba hat gelacht und bezahlt. Bib Fortuna steht wieder hinter dem Thron. Er sieht dich an.')],
  danach='Ich stehe wieder nicht hier. Du wieder nicht vor mir. Wie angenehm, dass man sich auf manches verlassen kann.',
  danach_f=('Liest du noch in den Papieren?', 'Jeden Abend eine Seite. Es beruhigt. Andere zaehlen Schafe.'),
  verrat='Der Erhabene hat mir verziehen. Er sagte, ein Diener, der stiehlt, denkt wenigstens. Dir hat er nicht verziehen. Er weiss es nur noch nicht.')

p(k='hondo', n='Hondo Ohnaka', promi=1, t='md_hondo|~hondo', g=['hafen', 'narshaddaa', 'stadt', 'tatooine'], a=['alle'], pose='talk_gesture_loop', art='frei', x=0, extra='figur Weequay|Weequay2 58 0 180 listen_idle blick=sprecher dialog=gx_pirat heisst=Pirat',
  ruf=['Ein Schiff in diesem Zustand! Zu diesem Preis! Es bricht mir das Herz!'],
  start='Mein Freund! Du kommst genau richtig. Ich habe hier ein YT-Schiff, ein Prachtstueck, kaum gestohlen. Fuer dich achttausend. Der Schluessel liegt hier, und es steht gleich da drueben.',
  fragen=[('Das ist MEIN Schiff.', 'Siehst du? Du haengst schon daran! Siebentausend, und ich vergesse, dass du es gesagt hast.'),
          ('Woher hast du den Schluessel?', 'Von einem sehr netten jungen Mann. Er sagte, er habe ihn gefunden. An einem Guertel. An dem, den du traegst.')],
  auftrag='Gut, gut! Kein Verkauf. Aber dann hilf einem armen Mann. Drei meiner Leute haben beschlossen, ohne mich Piraten zu sein, mit meiner Kasse. Auf Telos. Bring mir die Kasse, und dein Schluessel ist wieder dein Schluessel.',
  warte='Meine Kasse, mein Freund! Sie ist so allein auf Telos. Und dein Schluessel ist so allein in meiner Tasche.',
  titel='Kaum gestohlen', karte='duel_telos_citadel_station', feinde='Weequay,Weequay2,human_merc', seite='bande', lohn='relikt sabacc',
  intro=[('Hondo Ohnaka', 'Drei Verraeter! Undankbare! Ich habe ihnen alles beigebracht.'), ('Du', 'Zum Beispiel, wie man eine Kasse stiehlt.'), ('Hondo Ohnaka', 'Genau das! Und jetzt sieh, wie sie es mir danken.')],
  takte='''takt sturm 6 alarm | Hondos Verraeter
sag an | Hondo Ohnaka | Hallo, Jungs! Ich habe jemanden mitgebracht! Nehmt es nicht persoenlich!
sag mitte | Pirat | Boss? Du hast gesagt, wir SOLLEN die Kasse nehmen!
takt vor 5 beschuss | Zur Kasse
sag an | Hondo Ohnaka | Hoer nicht auf ihn. Er hatte immer schon ein schlechtes Gedaechtnis.
takt boss 620 regel=doppel,helfer,wut | Der Kassenwart | Weequay2,Weequay | Kassenwart Drosk | Weequay,human_merc
sag an | Kassenwart Drosk | Er hat die Kasse bei den Hutten versetzt. Zweimal. Wir haben sie ZURUECKGEHOLT.
sag ende | Hondo Ohnaka | Ein tragisches Missverstaendnis! Sehr tragisch. Gib mir jetzt die Kasse.''',
  frage='Mein Freund! Du hast die Kasse! Es stimmt, es gibt da eine Kleinigkeit mit den Hutten, und die Jungs haben vielleicht ein bisschen recht. Aber wem gehoert eine Kasse? Dem, der sie am liebsten hat!',
  wahl=[('Du teilst mit ihnen. Vor meinen Augen.', 'hell', 2, 'moral +3', 'Vor allen Leuten? Gut! Ihr habt es gehoert, Jungs, Hondo ist grosszuegig! Merkt euch das Datum!', 'Die Piraten haben wieder einen Kapitaen und der Kapitaen eine leere Kasse. Er nennt es Familie.'),
        ('Mein Schluessel, tausend Credits, und wir sind fertig.', 'neutral', 2, 'credits +700', 'Siebenhundert, und ich sage niemandem, wie leicht der Schluessel abging.', 'Du hast deinen Schluessel zurueck. Beim Nachzaehlen fehlt ein Loeffel aus der Bordkueche.'),
        ('Ich behalte die Kasse UND das Schiff.', 'dunkel', 3, 'moral -3; credits +1300', 'Weisst du, was mich traurig macht? Dass ich dir das nicht beigebracht habe!', 'Du hast Hondo Ohnaka bestohlen. Es gibt Leute, die dafuer eine Medaille stiften wuerden. Hondo gehoert dazu.')],
  danach='Mein Freund! Ich habe allen erzaehlt, wie WIR die Kasse gerettet haben. In meiner Fassung faellst du einmal hin. Es macht dich menschlicher.',
  danach_f=('Verkaufst du heute wieder mein Schiff?', 'Nein! Niemals! Es war gestern schon verkauft. Der Mann kommt um vier. Sei einfach um halb vier weg.'),
  verrat='Ah, der Dieb! Komm her, lass dich umarmen! Ich habe deine Beschreibung an elf Leute verkauft, und an dich denke ich bei jedem einzelnen.')

p(k='maul', n='Maul', promi=1, t='md_maul_tcw|md_mando_maul|md_maul', g=['unten1313', 'mando', 'coruscant_unten'], a=['klon'], zeit='abend nacht', pose='guard_weapon_low', art='frei', x=0, extra='figur md_savage_opress|md_savage|~savage_opress -20 70 0 guard_weapon_low dialog=gx_savage heisst=Savage Opress',
  ruf=['Bruder. Er hoert zu. Lass ihn.'],
  start='Du bist nicht weggelaufen. Die meisten hier unten sehen zwei Klingen und haben ploetzlich woanders zu tun. Mein Bruder findet das unhoeflich. Ich finde es nuetzlich.',
  anrede={'jedi,orden': 'Ein Jedi, hier unten, allein. Kenobi haette dich gewarnt. Aber Kenobi redet ja nicht ueber mich.', 'sith': 'Ich rieche seinen Unterricht an dir. Er hat mich auch einmal unterrichtet. Frag ihn, wo er mich danach gelassen hat.'},
  fragen=[('Wen werbt ihr hier an?', 'Leute, die genug davon haben, dass andere entscheiden, wer Verbrecher ist. Davon gibt es viele. Sie brauchen nur jemanden, vor dem sie mehr Angst haben als vor den Hutten.'),
          ('Und was habe ich davon?', 'Nichts. Noch nicht. Aber du hast gerade erfahren, wer in einem Jahr diese Strasse besitzt. Andere bezahlen fuer so etwas.')],
  auftrag='Die Schwarze Sonne schickt einen Mann, der sagt, er wolle verhandeln. Ich glaube ihm nicht. Geh an unserer Stelle hin. Wenn er redet, hoer zu. Wenn er schiesst, weiss ich, was ich wissen wollte.',
  warte='Der Mann der Schwarzen Sonne wartet noch. Geduld ist die einzige Hoeflichkeit, die ich ihm schulde.',
  titel='An unserer Stelle', karte='spice', feinde='human_merc,Rodian,Trandoshan', seite='bande', lohn='relikt sith', wer='alle',
  intro=[('Savage Opress', 'Bruder, warum schicken wir den da?'), ('Maul', 'Weil niemand trauert, wenn er nicht wiederkommt.'), ('Du', 'Ich hoere euch.'), ('Maul', 'Das war der Sinn.')],
  takte='''takt vor 5 | Zum Treffen mit der Schwarzen Sonne
sag an | Maul | Sie werden freundlich sein. Zaehl, wie viele von ihnen dabei die Haende zeigen.
takt sturm 7 hinten beschuss | Kein einziger
sag an | Unterhaendler Vey | Wir haben zwei Zabrak bestellt. Wer ist DAS?
sag mitte | Savage Opress | Bruder. Ich gehe hinein.
sag ende | Maul | Noch nicht.
takt boss 700 regel=schild,doppel,wut | Der Unterhaendler | human_merc_key,human_merc | Unterhaendler Vey | Trandoshan,human_merc
sag an | Unterhaendler Vey | Sag deinem Herrn, die Schwarze Sonne verkauft sich nicht.
sag ende | Maul | Alles verkauft sich. Man muss nur den richtigen Menschen erschrecken.''',
  frage='Er lebt noch, und er hat Angst. Beides ist gut. Ich kann ihn zurueckschicken, damit er erzaehlt, was er gesehen hat. Oder mein Bruder beendet das hier. Du warst drin. Sag mir, was die Schwarze Sonne eher versteht.',
  wahl=[('Schick ihn zurueck. Angst reist schneller als eine Leiche.', 'neutral', 2, 'credits +600', 'Du denkst wie jemand, der einmal alles verloren hat. Geh jetzt. Bevor ich frage, was es war.', 'Der Unterhaendler lebt und schweigt. In der Schwarzen Sonne fragt man sich, warum er nicht mehr im Dunkeln sitzt.'),
        ('Lass ihn gehen. Ganz. Ohne Botschaft.', 'hell', 2, 'moral +4', 'Gnade. Du glaubst, das sei Staerke. Kenobi glaubt es auch. Er wird es noch lernen.', 'Maul hat einen Mann laufen lassen, weil du es gesagt hast. Er wird sich merken, dass du es konntest.'),
        ('Ihr beide seid hier fertig. Das Treffen gehoert jetzt mir.', 'dunkel', 3, 'moral -3; credits +1100', 'Lass, Savage. Lass ihn die Strasse haben. Wir nehmen sie ihm ab, wenn sie etwas wert ist.', 'Eine Strasse, ein Name, ein Geschaeft. Zwei Brueder wissen, bei wem sie es abholen.')],
  danach='Death Watch spricht jetzt mit uns. Die Pykes sprechen mit uns. Mein Bruder fragt jeden Morgen, wann wir aufhoeren zu sprechen.',
  danach_f=('Was antwortest du ihm?', 'Dass Kenobi zuhoeren soll, wenn wir aufhoeren.'),
  verrat='Die Strasse. Laeuft sie gut? Pass auf sie auf. Ich habe Leute schon fuer weniger in zwei Haelften gesehen. Ich weiss, wovon ich rede.')

p(k='padme', freund='scharf', n='Padme Amidala', promi=1, t='md_padme_senate|md_padme|~padme_senate|~padme_ep2', g=['coruscant_oben'], a=['klon'], pose='steht', art='frei', x=0,
  ruf=['Nicht stehen bleiben. Bitte. Gehen Sie ein Stueck mit mir.'],
  start='Bitte sehen Sie nicht nach hinten. Da steht ein Mann mit einer grauen Kapuze. Er stand gestern vor meiner Wohnung und heute frueh vor dem Senat. Koennen wir so tun, als wuerden wir uns kennen?',
  anrede={'jedi,orden': 'Ein Jedi. Gut. Bitte sagen Sie im Tempel nichts, bis wir mehr wissen. Dort gibt es jemanden, der sonst alles stehen laesst.', 'klon': 'Soldat, ich kann Ihnen nichts befehlen. Ich kann Sie nur bitten. Sehen Sie nicht nach hinten.'},
  fragen=[('Haben Sie keine Leibwache?', 'Doch. Sie begleitet gerade eine Frau, die mein Kleid traegt. Es sind genug Freunde an meiner Stelle gestorben. Heute wollte ich wissen, wer das bezahlt.'),
          ('Wer koennte das sein?', 'Morgen stimme ich gegen fuenf Millionen neue Klone. Suchen Sie sich jemanden aus.')],
  auftrag='Er verschwindet immer in dieselbe Richtung, zu den Tuermen am Nordrand. Allein komme ich nicht hinein. Mit Ihnen vielleicht. Ich will nicht, dass ihm etwas passiert. Ich will wissen, wem er schreibt.',
  warte='Er war heute wieder da. Mit einer anderen Kapuze. Er haelt mich wohl fuer sehr unaufmerksam.',
  titel='Die graue Kapuze', karte='duel_coruscantcity', feinde='human_merc,Rodian,bxdroid', seite='bande', lohn='relikt marke',
  intro=[('Padme Amidala', 'Dort oben. Drittes Fenster, kein Licht. Dreimal in dieser Woche.'), ('Du', 'Sie haben das alleine herausgefunden?'), ('Padme Amidala', 'Ich war Koenigin mit vierzehn. Man lernt, wer hinter einem steht.')],
  takte='''takt vor 5 | Zum dunklen Fenster
sag an | Padme Amidala | Kein Wachposten, der einen ansieht. Sie sehen alle weg. Das ist schlimmer.
takt retten 60 key=gx_kapuze | Die graue Kapuze lebt noch | Merchant,ImpWorker | Pell Oranto
sag an | Pell Oranto | Nicht schiessen! Ich sollte nur aufschreiben, wann sie geht! NUR AUFSCHREIBEN!
takt sturm 7 beschuss feinde=bxdroid,human_merc | Sie raeumen ihre Zeugen auf
sag an | Padme Amidala | Er war nie die Gefahr. Er war die Liste. Das da ist die Gefahr!
takt boss 660 tot regel=jagd,dunkel,schild | Der Schuetze | assassin_droid,bxdroid | Attentaeterdroide IG-31
sag ende | Attentaeterdroide IG-31 | Auftrag. Unvollstaendig. Rechnung bitte an den. Bankenclan.''',
  frage='Es war kein Geheimdienst und kein Dooku. Es war ein Konto beim Bankenclan. Jemand verdient an jedem Klon, den wir bestellen. Wenn ich das morgen im Senat sage, glaubt man mir. Aber dann ist Pell Oranto der Zeuge, und er hat zwei Kinder.',
  wahl=[('Dann nennen Sie das Konto, nicht den Mann.', 'hell', 2, 'moral +4', 'Ohne Zeugen werden sie lachen. Gut. Sollen sie lachen. Das Konto steht danach trotzdem im Protokoll.', 'Der Senat hat gelacht. Am Abend wurde ein Konto geschlossen. Pell Oranto bringt seine Kinder wieder selbst zur Schule.'),
        ('Lassen Sie es liegen. Bis Sie den Namen dahinter haben.', 'neutral', 2, 'credits +300', 'Warten. Das ist der Rat, den ich allen anderen gebe. Er schmeckt nicht, wenn man ihn bekommt.', 'Padme Amidala hat nichts gesagt. In ihrer Schublade liegt eine Kontonummer.'),
        ('Der Zeuge ist mir egal. Die Nummer verkaufe ich weiter.', 'dunkel', 3, 'moral -6; credits +1000', 'Ich habe Sie gebeten, so zu tun, als wuerden wir uns kennen. Ich sehe, Sie haben nur so getan.', 'Das Konto gibt es nicht mehr. Pell Oranto auch nicht mehr in der Stadt. Niemand weiss, ob er selbst gegangen ist.')],
  danach='Niemand hinter mir heute. Ich habe viermal nachgesehen. Das hoert wohl nie ganz auf. Danke, dass Sie nicht umgedreht haben.',
  danach_f=('Wie ging die Abstimmung aus?', 'Wir haben verloren. Mit elf Stimmen. Beim letzten Mal waren es sechzig.'),
  verrat='Ich habe Pell Orantos Kinder besucht. Sie haben mich gefragt, wer der Mensch neben mir war. Ich habe gesagt, ich kenne ihn nicht. Das stimmt inzwischen.')

p(k='bail', n='Bail Organa', promi=1, t='md_bail_organa_tfu|~bailorgana', g=['coruscant_oben', 'stadt', 'hafen'], a=['alle'], pose='listen_idle', art='frei', x=0, extra='figur ow_z_adel_f2|ow_z_adel_f1|Merchant 56 0 180 talk_gesture_loop blick=sprecher dialog=gx_hofdame heisst=Hofdame von Alderaan',
  ruf=['Decken, keine Dankesreden. Schreiben Sie das so auf.'],
  start='Verzeihen Sie, dass ich Sie anspreche. Man sagte mir, Sie seien jemand, der etwas erledigt und danach nicht darueber redet. Falls das nicht stimmt, haben wir ueber das Wetter gesprochen.',
  anrede={'jedi,exil': 'Sie sollten den Mantel hier nicht tragen. Nicht, weil er mich stoert. Er erinnert mich an Freunde.', 'imperium,inquisitor': 'Ein Vertreter der Ordnung. Dann bitte ich Sie nur um etwas, das voellig legal ist. Fast voellig.'},
  fragen=[('Was soll ich erledigen?', 'Ein Frachter mit Medizin fuer ein Fluechtlingslager. Er haette vorgestern landen sollen. Der Kapitaen antwortet noch, aber er benutzt die falschen Worte.'),
          ('Warum schickt Alderaan keine Soldaten?', 'Weil Alderaan dann Soldaten haette. Wir haben lange gebraucht, um keine zu haben.')],
  auftrag='Der Frachter liegt an der Brueckenstrasse. Holen Sie die Mannschaft heraus. Die Medizin ist ersetzbar, auch wenn ich heute noch nicht weiss, womit.',
  warte='Der Kapitaen hat wieder gefunkt. Er hat mir einen schoenen Abend gewuenscht. Er wuenscht mir sonst nie einen schoenen Abend.',
  titel='Ein stiller Gefallen', karte='bridgestreet_tcl', feinde='human_merc,Weequay,Rodian', seite='bande', lohn='guertel arzt',
  intro=[('Bail Organa', 'Vier Leute an Bord. Der Kapitaen heisst Oren Dell. Er singt, wenn er Angst hat.'), ('Du', 'Woran erkenne ich ihn?'), ('Bail Organa', 'Daran.')],
  takte='''takt vor 5 beschuss | Zum Frachter durchkommen
sag an | Kapitaen Oren Dell | Hier Frachter Morgenrot. Uns geht es ausgezeichnet. Wirklich. Bitte schicken Sie niemanden mit viel Munition.
takt retten 60 key=gx_dell | Kapitaen Dell herausholen | Merchant,ImpWorker | Kapitaen Oren Dell
sag an | Kapitaen Oren Dell | Hier! Hinter den Decken! Ich singe schon seit gestern!
takt halten 40 alarm | Die Rampe halten, bis alle draussen sind
sag an | Bail Organa | Noch drei an Bord. Einer traegt den anderen. Geben Sie ihnen vierzig Sekunden.
sag mitte | Kapitaen Oren Dell | Lasst die Kisten! LASST DIE KISTEN! Nein, die eine nehmen wir mit!
takt boss 620 regel=helfer,schild,wut | Der Mann, dem die Strasse gehoert | human_merc_key,human_merc | Bruecken-Jorr
sag an | Bruecken-Jorr | Medizin ist zurzeit mehr wert als Spice. Weisst du, wer mir das gesagt hat? Die Leute, die sie verschicken.''',
  frage='Alle vier leben. Eine Kiste auch. Jorr sagt, er habe den Flugplan gekauft, aus meinem eigenen Buero. Es gibt dort nur zwei Leute, die ihn kannten. Eine davon steht jeden Tag neben mir.',
  wahl=[('Fragen Sie sie. Heute. Unter vier Augen.', 'hell', 2, 'moral +3', 'Ja. Man schuldet jemandem nach elf Jahren wenigstens die Frage.', 'Sie hatte Schulden und hat sich geschaemt. Bail Organa hat beides bezahlt. Den Flugplan kennt jetzt nur noch er.'),
        ('Geben Sie beiden einen anderen falschen Flugplan.', 'neutral', 2, 'credits +500', 'Zwei Plaene, zwei Treffpunkte. Ich mag nicht, wie schnell mir das eingeleuchtet hat.', 'Drei Tage spaeter wartete jemand am falschen Treffpunkt. Bail Organa hat lange nicht geschlafen.'),
        ('Jorr sucht einen Partner. Ich habe zugesagt.', 'dunkel', 3, 'moral -6; credits +1200', 'Dann haben wir ueber das Wetter gesprochen. Es wird schlechter.', 'Medizin ist zurzeit mehr wert als Spice. Im Lager weiss niemand, warum die Lieferung nie kam.')],
  danach='Oren Dell fliegt wieder. Er singt jetzt auch, wenn er keine Angst hat. Die Mannschaft bittet mich, etwas dagegen zu tun.',
  danach_f=('Brauchen Sie noch jemanden, der schweigt?', 'Immer. Aber heute wollte ich Ihnen nur die Hand geben. Das kommt in diesem Beruf zu kurz.'),
  verrat='Guten Tag. Das Wetter, ja. Bitte entschuldigen Sie mich.')

p(k='obiwan', freund='schutz', n='Obi-Wan Kenobi', promi=1, t='md_obi_tcw|md_obi_ep3|md_obi_cw', g=['coruscant_unten', 'unten1313'], a=['klon'], pose='lean_wall_idle', art='wand', x=26,
  ruf=['Zwei Tueren weiter wird gerade sehr schlecht gelogen.'],
  start='Bitte lehnen Sie sich neben mich, als waere Ihnen langweilig. Ich beobachte seit einer Stunde eine Tuer, und allein faellt man dabei auf.',
  anrede={'orden,jedi': 'Ah. Gut, dass Sie da sind. Der Rat glaubt, ich sei beim Essen. Das stimmt sogar beinahe.', 'sith': 'Irgendetwas an Ihnen laesst mich frieren. Bleiben Sie trotzdem. Ich habe meine Feinde lieber neben mir.'},
  fragen=[('Was ist hinter der Tuer?', 'Ein Haendler, der Ersatzteile verkauft. Darunter das Innere eines Lichtschwerts. Es gehoerte einem Padawan, der seit neun Tagen vermisst wird.'),
          ('Warum gehen Sie nicht hinein?', 'Weil er dann eine Tuer weiter verkauft. Ich moechte nicht den Haendler. Ich moechte wissen, wer es ihm gebracht hat.')],
  auftrag='Sie kennt man hier nicht als Jedi. Gehen Sie zu seinem Lager und fragen Sie nach mehr von derselben Sorte. Ich bin hinter Ihnen. Nicht direkt hinter Ihnen. Das waere ja auffaellig.',
  warte='Die Tuer ist noch da. Ich leider auch.',
  titel='Mehr von derselben Sorte', karte='2010_16a', feinde='Rodian,human_merc,Weequay', seite='bande', lohn='relikt holocron',
  intro=[('Obi-Wan Kenobi', 'Denken Sie daran: Sie wollen kaufen, nicht kaempfen.'), ('Du', 'Und wenn sie kaempfen wollen?'), ('Obi-Wan Kenobi', 'Dann haben sie nichts zu verkaufen. Das waere auch eine Auskunft.')],
  takte='''takt sturm 6 alarm | Sie wollen nicht verkaufen
sag an | Hehler Quosh | Mehr davon? Niemand will MEHR davon! Wer hat dich geschickt?
sag mitte | Obi-Wan Kenobi | Nun, das ging schneller schief als erwartet.
takt vor 5 dunkel | Den Hintereingang nehmen
sag an | Obi-Wan Kenobi | Hinten ist noch Licht. Jemand packt.
takt flucht 30 beben | Raus, das Lager geht hoch
sag an | Hehler Quosh | Wenn ich es nicht habe, hat es KEINER!
takt boss 640 regel=jagd,dunkel,helfer | Der Lieferant | human_merc_key,Trandoshan | Greifer Moll
sag an | Greifer Moll | Der Junge lebt. Noch. Du lebst laenger, wenn du jetzt gehst.''',
  frage='Der Junge ist im Keller, hungrig und sehr verlegen. Er hat sein Schwert nicht verloren, er hat es verkauft. Er wollte aus dem Orden weg und wusste nicht, wie man das sagt. Der Rat wird fragen, was passiert ist.',
  wahl=[('Sagen Sie, er sei entfuehrt worden. Den Rest soll er selbst sagen.', 'hell', 2, 'moral +3', 'Eine halbe Wahrheit von einem gewissen Standpunkt aus. Ich fuerchte, ich bin darin geuebt.', 'Der Padawan hat es drei Tage spaeter selbst gesagt. Er baut jetzt Speeder. Obi-Wan hat einen davon kaputt gemacht.'),
        ('Die Wahrheit. Der Rat wird sie aushalten.', 'neutral', 2, 'credits +300', 'Das tut er meistens. Es sind die Padawane, die man hinterher fragen muss.', 'Der Rat hat genickt und den Jungen entlassen. Er hat sich von niemandem verabschiedet. Doch, von Obi-Wan.'),
        ('Moll zahlt fuer den Jungen. Ich lasse ihn hier.', 'dunkel', 3, 'moral -8; credits +900', 'Ich habe Sie gebeten, wie jemand auszusehen, der kaufen will. Mir war nicht klar, dass Sie es sind.', 'Obi-Wan hat den Jungen selbst geholt. Er hat danach lange an der Wand gelehnt, ohne eine Tuer zu beobachten.')],
  danach='Der Junge hat mir einen Speeder gebaut. Er faehrt sehr gut. Er haelt nur sehr schlecht an.',
  danach_f=('Beobachten Sie schon wieder eine Tuer?', 'Nein. Mir war wirklich langweilig. Es war herrlich.'),
  verrat='Bitte gehen Sie weiter. Ich habe heute keine Geduld fuer Menschen, die gut im Schauspielen sind.')
