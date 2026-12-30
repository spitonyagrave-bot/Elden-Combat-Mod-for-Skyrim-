# v2.82 Lebendige Galaxis: wiederkehrende Figuren, Teil 2. SPOILER
from personen1 import p, P

p(k='anakin', freund='sturm', n='Anakin Skywalker', promi=1, t='md_ani_tcw|md_ani_ep3|~anakin', g=['coruscant_unten', 'jedi', 'coruscant_oben'], a=['klon'], pose='crouch_wait', art='frei', x=0, extra='ding kejim/cargo_small 52 0 0',
  ruf=['Halt mal. Nein, das andere. Das, was raucht.'],
  start='Gut, du hast Haende. Druck hier drauf und lass nicht los. Wenn es warm wird, ist es normal. Wenn es singt, lauf.',
  anrede={'klon': 'Soldat! Perfekt. Rex waere mit der Zange schon fertig, aber Rex ist nicht hier. Halt das.', 'sith': 'Kennen wir uns? Ich habe das Gefuehl, wir kennen uns. Egal. Halt das.'},
  fragen=[('Was ist das ueberhaupt?', 'Der Peilsender einer Rettungskapsel. Neun Klone, seit zwei Tagen verschollen. Die Flotte hat die Suche eingestellt. Ich habe den Befehl nicht so richtig gehoert.'),
          ('Weiss der Rat davon?', 'Obi-Wan ahnt es. Das ist fast dasselbe, nur ohne Vortrag.')],
  auftrag='Das Signal kommt aus einer Schlucht im Aeusseren Rand. Allein bin ich schneller, aber neun Leute tragen kann ich nicht. Komm mit, dann streiten wir uns wenigstens nicht ueber den Rueckzug. Es gibt keinen.',
  warte='Das Signal ist noch da. Schwaecher. Ich fliege heute Nacht, mit dir oder ohne dich.',
  titel='Nicht so richtig gehoert', karte='rpg_rift', feinde='battledroid,bxdroid,md_sbd_am', seite='separatisten', lohn='kyber blau',
  intro=[('Anakin Skywalker', 'Kapsel ist unten, Droiden sind oben. Wir gehen durch die Mitte.'), ('Du', 'Durch die Mitte wovon?'), ('Anakin Skywalker', 'Durch die Droiden.')],
  takte='''takt sturm 7 beschuss | Mitten durch
sag an | Anakin Skywalker | Wer mehr schafft, fliegt zurueck!
sag mitte | Anakin Skywalker | Der zaehlt nicht, der ist umgefallen!
takt retten 60 key=gx_klone | Den verletzten Klon erreichen | md_clo1_jt,md_clo_212th | Klon Hopper
sag an | Klon Hopper | General? Die Flotte hat gesagt, es kommt niemand!
sag ende | Anakin Skywalker | Die Flotte hat mich nicht gefragt.
takt halten 42 alarm beben | Halten, bis die Kapsel leer ist
sag an | Anakin Skywalker | Hopper, wie viele sind noch drin? ALLE? Dann halten wir eben laenger.
takt boss 680 tot regel=schild,jagd,wut | Der Jaeger der Separatisten | md_magnaguard_tcw,md_sbd_am | Magnawache Sechs
sag an | Magnawache Sechs | Ziel. Skywalker. Prioritaet. Ueber allem.
sag ende | Anakin Skywalker | Das hoere ich oft.''',
  frage='Acht von neun. Der neunte heisst Dice. Er lebt, aber der Medidroide sagt, wir verlieren ihn auf dem Flug, wenn wir jetzt starten. Und wenn wir warten, sind sie in einer Stunde alle hier. Ich lasse niemanden zurueck. Ich habe mir das versprochen.',
  wahl=[('Dann warten wir. Eine Stunde halten wir durch.', 'hell', 2, 'moral +4', 'Genau. GENAU. Warum sieht das im Tempel nie jemand so?', 'Neun von neun. Es war sehr knapp und stand in keinem Bericht. Dice spielt wieder.'),
        ('Frag Dice. Es ist sein Leben.', 'neutral', 2, 'credits +300', 'Er sagt, wir sollen fliegen. Ich habe dreimal gefragt. Er hat dreimal dasselbe gesagt.', 'Acht Klone sind zu Hause. Dice auch, drei Tage lang. Anakin hat an jedem davon neben ihm gesessen.'),
        ('Einer gegen acht. Flieg endlich.', 'dunkel', 3, 'moral -4; credits +600', 'Sag das nie wieder. Nicht zu mir.', 'Acht von neun. Im Bericht steht: Einsatz erfolgreich. Anakin Skywalker hat ihn nicht unterschrieben.')],
  danach='Dice laesst dir ausrichten, du schuldest ihm eine Partie. Er schummelt. Ich habe es ihm beigebracht.',
  danach_f=('Hat der Rat etwas gesagt?', 'Viel. Lange. Dann hat Obi-Wan mir draussen auf die Schulter geklopft und so getan, als waere da Staub.'),
  verrat='Einer gegen acht. Ich rechne auch. Ich komme nur jedes Mal auf neun.')

p(k='palpatine', n='Kanzler Palpatine', promi=1, t='md_ch_palp|md_palpatine|~palpatine', g=['kanzler', 'coruscant_oben'], a=['klon'], pose='steht', art='frei', x=0,
  ruf=['Ah. Darf ich Sie um einen kleinen Gefallen bitten?'],
  start='Bitte, keine Verbeugung. Ich hoere den ganzen Tag Menschen zu, die etwas von mir wollen. Lassen Sie mich ausnahmsweise etwas von Ihnen wollen.',
  anrede={'jedi,orden': 'Ein Mitglied des Ordens. Wie schoen. Ich bewundere die Jedi. So viel Vertrauen in so wenige Haende.', 'sith': 'Wie interessant. Sie stehen im Licht und werfen keinen Schatten. Nur ein Scherz. Bitte, naeher.'},
  fragen=[('Worum geht es?', 'Um einen Senator, der krank ist und nicht darueber spricht. Er hat Briefe geschrieben. Traurige Briefe. Sie sollten nicht in die falschen Haende fallen.'),
          ('Und welche Haende sind die richtigen?', 'Eine kluge Frage. Die stelle ich mir jeden Morgen. Bisher war die Antwort immer dieselbe.')],
  auftrag='Man hat sie ihm gestohlen und in der Senatshalle versteckt, bis heute Abend jemand sie abholt. Bringen Sie sie mir ungelesen. Das ist alles. Es ist wirklich nur eine Kleinigkeit.',
  warte='Die kleine Angelegenheit mit den Briefen. Ich draenge nicht. Ich erinnere nur.',
  titel='Eine Kleinigkeit', karte='duel_senate', feinde='bxdroid,battledroid_comm,NRSD', seite='separatisten', lohn='relikt wuerfel',
  intro=[('Kanzler Palpatine', 'Sie sehen wunderbar unauffaellig aus. Das meine ich als Kompliment.'), ('Du', 'Wer hat die Briefe versteckt?'), ('Kanzler Palpatine', 'Jemand, der dachte, ich haette viel zu tun.')],
  takte='''takt vor 5 dunkel | Leise in die Halle
sag an | Kanzler Palpatine | Das Licht ist aus. Wie umsichtig von irgendjemandem.
takt sprengen 2 key=gx_briefe | Schliessfaecher oeffnen | Fach oeffnen...
sag an | Du | Zwei Faecher. In einem liegen Briefe. Im anderen liegen Briefe mit derselben Schrift und einem anderen Namen.
sag mitte | Droidenstimme | Bewegung im Westfluegel. Erlaubnis zum Feuern erteilt. Von. Name geschwaerzt.
takt sturm 7 alarm hinten | Jemand hat sie erwartet
sag an | Kanzler Palpatine | Droiden? Im Senat? Unerhoert. Bitte passen Sie auf sich auf.
takt boss 640 tot regel=dunkel,jagd,doppel | Der Abholer | assassin_droid,bxdroid | Abholer ohne Kennung | bxdroid,NRSD
sag an | Abholer ohne Kennung | Quittung. Fuer Briefe. Bereits unterschrieben. Von Ihrem. Auftraggeber.''',
  frage='Sie haben die Briefe. Und Sie haben sie nicht gelesen, das sehe ich. Oder Sie haben sie gelesen, und auch das sehe ich. Es ist beides in Ordnung. Nun?',
  wahl=[('Der Senator bekommt sie zurueck. Sie gehoeren ihm.', 'hell', 2, 'moral +3', 'Natuerlich. Wie richtig von Ihnen. Ich haette es genauso gemacht, wenn mir danach gewesen waere.', 'Der Senator hat seine Briefe verbrannt. Eine Woche spaeter trat er zurueck. Der Kanzler hielt eine sehr bewegende Rede.'),
        ('Hier. Ungelesen, wie gewuenscht.', 'neutral', 2, 'credits +800', 'Ungelesen. Ich glaube Ihnen. Sie glauben gar nicht, wie selten ich das sage und wie selten es stimmt.', 'Der Kanzler hat gelaechelt und die Schublade abgeschlossen. Sie war fast voll.'),
        ('Zwei Schriften, ein Unterschreiber. Was ist Ihnen das wert?', 'dunkel', 3, 'moral -3; credits +1500', 'Sie sind aufmerksam. Das ist eine Gabe. Sie sollten sehr gut auf sich aufpassen.', 'Der Kanzler hat bezahlt, ohne zu handeln. Seitdem weiss jemand sehr genau, wo du schlaefst.')],
  danach='Da sind Sie ja. Ich habe Ihren Namen neulich in einer Sitzung erwaehnt. Nur Gutes. Man sah Sie danach mit ganz anderen Augen.',
  danach_f=('In welcher Sitzung?', 'Ach. Es gibt so viele. Zu manchen komme ich allein.'),
  verrat='Es geht Ihnen gut? Das freut mich. Wirklich. Ich frage jeden Tag nach.')

p(k='sinube', n='Meister Tera Sinube', promi=1, t='~tera_sinube', g=['coruscant_unten', 'jedi', 'unten1313'], a=['klon'], pose='bar_lean_idle', art='wand', x=30,
  ruf=['Langsam. Wer rennt, sieht nur Ruecken.'],
  start='Guten Tag. Sie haben eine Tasche verloren. Nein, sehen Sie nicht hin. Der junge Mann, der sie hat, geht gerade sehr langsam, und das macht er gut.',
  anrede={'orden,jedi': 'Ah, der Orden schickt mir Beine. Meine eigenen sind heute nur Zuschauer.'},
  fragen=[('Wollen Sie ihm nicht nachlaufen?', 'Das habe ich vor vierzig Jahren aufgehoert. Seitdem fange ich mehr. Diebe laufen immer nach Hause. Man muss nur wissen, wo das ist.'),
          ('Kennen Sie ihn?', 'Seine Grossmutter hat mir ein Schiff, zwei Uhren und einmal mein Lichtschwert gestohlen. Eine reizende Frau.')],
  auftrag='In den unteren Strassen gibt es seit neun Tagen jemanden, der Kinder fuer sich stehlen laesst und nicht bezahlt. Er denkt, ein alter Jedi mit Gehstock merkt das nicht. Gehen Sie vor. Ich komme nach. Es dauert nur etwas laenger, bis ich da bin.',
  warte='Der Herr mit den Kindern ist noch da. Er hat sich einen zweiten Stuhl gekauft. Er glaubt an die Zukunft.',
  titel='Wer rennt, sieht nur Ruecken', karte='CoruscantStreets', feinde='Rodian,Weequay,human_merc', seite='bande', lohn='guertel garde',
  intro=[('Tera Sinube', 'Dort drueben, der Mann mit den zwei Stuehlen. Auf dem zweiten sitzt nie jemand.'), ('Du', 'Und die Kinder?'), ('Tera Sinube', 'Die stehen. Seit neun Tagen.')],
  takte='''takt vor 5 | Durch die Gassen
sag an | Tera Sinube | Nicht rennen. Er hat fuenf Leute, die auf Rennende achten.
takt sturm 6 alarm | Die fuenf Leute
sag an | Sammler Grix | Wer hat den Alten reingelassen? Und wer ist DAS da?
sag mitte | Tera Sinube | Entschuldigung. Darf ich mal vorbei? Danke. Sehr nett.
takt flucht 28 beschuss | Ihm nach, bevor er am Aufzug ist
sag an | Sammler Grix | Haltet sie auf! Ich hole den Speeder!
sag ende | Tera Sinube | Der Speeder steht nicht mehr dort. Fragen Sie seine Kinder.
takt boss 600 regel=helfer,schild,wut | Der Sammler | Trandoshan,Weequay | Sammler Grix
sag an | Sammler Grix | Es sind nur Strassenkinder! Wen kuemmert das?
sag ende | Tera Sinube | Es hat neun Tage gedauert, bis es jemanden gekuemmert hat. Das ist das Schlimme daran.''',
  frage='Sieben Kinder. Keines davon will in ein Heim, und sie sind alle schneller als wir beide. Der Kleine dort hat mir gerade zum dritten Mal den Stock gestohlen. Was wuerden Sie mit so einer Begabung machen?',
  wahl=[('Sie sollen Boten werden. Bezahlte.', 'hell', 2, 'moral +4', 'Boten! Sie rennen, und sie duerfen es. Warum bin ich darauf in vierzig Jahren nicht gekommen?', 'In den unteren Strassen gibt es jetzt sieben Boten. Sie sind immer puenktlich. Zaehl trotzdem deine Uhr nach.'),
        ('Die Polizei soll sich kuemmern.', 'neutral', 2, 'credits +300', 'Das wird sie. Es wird ein Formular geben. Der Kleine hat es vermutlich schon.', 'Zwei Kinder sind geblieben, fuenf waren am Abend weg. Tera Sinube weiss, wo sie wohnen. Er sagt es niemandem.'),
        ('Grix hatte recht. Sie arbeiten jetzt fuer mich.', 'dunkel', 3, 'moral -7; credits +700', 'Wissen Sie, ich habe viele Diebe gekannt. Die meisten haben sich geschaemt.', 'Ein Stuhl ist wieder besetzt. Ein alter Jedi sitzt jeden Tag gegenueber und sieht dir zu. Er hat Zeit.')],
  danach='Mein Stock ist wieder weg. Er bringt ihn abends zurueck, poliert. Ich habe es nicht uebers Herz gebracht, ihm zu sagen, dass ich es merke.',
  danach_f=('Und die Grossmutter?', 'Sie laesst gruessen. Und sie hat Ihre Tasche. Die von neulich.'),
  verrat='Setzen Sie sich ruhig. Ich renne Ihnen nicht nach. Ich weiss, wo Sie wohnen.')

p(k='finder', n='Klon Finder', t='md_clo2_jt|md_clo_212th|md_clo1_jt', g=['coruscant_unten', 'hafen', 'klone', 'bruecke'], a=['klon'], pose='bar_lean_idle', art='wand', x=30,
  ruf=['CT-5108? Nein. Verzeihung. Falsche Schultern.'],
  start='Entschuldigung. Ich sehe jedem ins Gesicht, und jedes Mal ist es meins. Man gewoehnt sich nicht daran, wenn man einen Bestimmten sucht.',
  anrede={'klon': 'Bruder. Setz dich zu mir. Du warst nicht auf Geonosis, sonst wuerdest du anders stehen.'},
  fragen=[('Wen suchst du?', 'Zehn-Drei. Selber Tank, selber Tag, selbe Koje. Er haette Kuechendienst gehabt. Er hat mit mir getauscht, weil ich Angst vor dem Koch hatte.'),
          ('Und er kam nicht zurueck?', 'Auf der Liste steht: geborgen. Im Grab steht: unbekannt. Beides kann nicht stimmen. Ich frage seit einem Jahr, und alle sagen Finder zu mir. Ich habe noch nie etwas gefunden.')],
  auftrag='Die Hangars auf Geonosis sind offiziell leer. Seit letzter Woche funkt dort jemand auf unserer alten Frequenz. Ich darf nicht hin. Wenn du gehst, nimm mein Funkgeraet mit. Er wuerde meine Stimme erkennen. Es ist ja auch seine.',
  warte='Die Frequenz ist noch offen. Nachts hoere ich sie. Da klopft jemand.',
  titel='Dieselbe Stimme', karte='duel_geonosis_hangar', feinde='battledroid,bxdroid,md_sbd_am', seite='separatisten', lohn='relikt funkgeraet',
  intro=[('Finder', 'Ich bin im Ohr. Geh links, da war der Tank mit dem Loch.'), ('Du', 'Da ist ein Tank mit einem Loch.'), ('Finder', 'Dann traeume ich es nicht nur.')],
  takte='''takt vor 5 dunkel | Der Frequenz nach
sag an | Finder | Dreimal lang, zweimal kurz. Das ist kein Notruf. Das ist das Zeichen fuer Kuechendienst.
takt sturm 7 beschuss | Die Droiden sind nie abgezogen
sag an | Finder | Die Liste sagt, dieser Hangar ist gesaeubert. Die Liste sagt vieles.
sag mitte | Unbekannte Stimme | Finger. Vom. Kanal.
takt halten 36 alarm | Den Funkraum halten
sag an | Finder | Es kommt aus der Wand. Hinter der Wand ist der Funkraum. Brich sie auf, ich zaehle.
takt boss 640 tot regel=schild,helfer,dunkel | Was auf der Frequenz sendet | battledroid_comm,md_sbd_am | Funkdroide OOM-9-Rest
sag an | Funkdroide OOM-9-Rest | Hallo Bruder. Hallo Bruder. Es hat gut funktioniert. Es kamen immer welche.
sag ende | Finder | Das war seine Stimme. Es hat seine Stimme benutzt.''',
  frage='Zwoelf Marken lagen in dem Raum. Zwoelf, die einem Funkruf gefolgt sind. Eine davon ist seine. Er hat also auch jemanden gesucht. Vielleicht mich. Was sage ich den anderen elf Trupps?',
  wahl=[('Die Wahrheit. Und die Marken gibst du selbst zurueck.', 'hell', 2, 'moral +4', 'Elf Trupps. Dann heisse ich ab heute zu Recht Finder.', 'Zwoelf Marken sind zu Hause. Auf einem Grab steht kein unbekannt mehr.'),
        ('Dass sie im Kampf gefallen sind.', 'neutral', 2, 'credits +300', 'Im Kampf. Ja. Das werden sie glauben. Sie haben mein Gesicht, sie sehen, wenn ich luege. Sie werden nichts sagen.', 'Elf Trupps haben genickt. Keiner hat gefragt.'),
        ('Nichts. Die Droidentechnik verkaufe ich.', 'dunkel', 3, 'moral -5; credits +900', 'Verkaufen. Seine Stimme. Du verkaufst seine Stimme.', 'Irgendwo ruft jetzt wieder jemand nach einem Bruder. Fuer Geld.')],
  danach='Ich sehe immer noch allen ins Gesicht. Aber ich suche keinen mehr. Ich sage jetzt einfach guten Tag.',
  danach_f=('Und der Kuechendienst?', 'Ich habe mich freiwillig gemeldet. Der Koch ist gar nicht so schlimm. Zehn-Drei haette das wissen muessen, der Feigling.'),
  verrat='Manchmal hoere ich die Frequenz noch. Ich weiss jetzt, dass es nicht er ist. Ich weiss auch, wer daran verdient.')

p(k='nela', n='Nela Sint', t='ow_z_schmugglerin_f2|ow_z_schmugglerin_f1|Merchant', g=['narshaddaa', 'unten1313', 'hafen', 'z_cantina'], a=['alle'], pose='bar_lean_idle', art='wand', x=30,
  ruf=['Neuigkeiten von heute! Die von morgen kosten mehr.'],
  start='Du bist mit zwei Kratzern gelandet und mit dem linken Fuss zuerst ausgestiegen. Ich verkaufe so etwas. Du waerst ueberrascht, wer es kauft.',
  fragen=[('Wer hat nach mir gefragt?', 'Drei Leute. Einer mochte dich. Der war am billigsten.'),
          ('Woher weisst du das alles?', 'Ich habe siebzehn Kellner, zwei Priester und einen Droiden, der glaubt, er sei mein Sohn. Keiner von ihnen weiss, dass er fuer mich arbeitet. Bis auf den Droiden.')],
  auftrag='Einer meiner Kellner ist seit gestern still. Auf Taris, Unterstadt. Er hat zuletzt gesagt: Ich weiss jetzt, wer die Neuigkeiten macht. Nicht, wer sie bringt. Wer sie MACHT. Den Satz haette ich gern zu Ende gehoert.',
  warte='Der Kellner ist noch still. Bei Kellnern ist das nie gut.',
  titel='Wer die Neuigkeiten macht', karte='Taris_RP', feinde='human_merc,Rodian,Weequay', seite='bande', lohn='visier holo',
  intro=[('Nela Sint', 'Er heisst Pim, traegt eine gruene Schuerze und stottert, wenn er recht hat.'), ('Du', 'Und wenn er unrecht hat?'), ('Nela Sint', 'Dann redet er fliessend. Wie alle.')],
  takte='''takt vor 5 | Pims letzte Schicht
sag an | Nela Sint | Seine Cantina ist zu. Seit zwanzig Jahren war sie nie zu. Nicht einmal, als sie brannte.
takt retten 60 key=gx_pim | Pim ist im Lager | Merchant,ImpWorker | Kellner Pim
sag an | Kellner Pim | D-d-du musst weg! S-sie schreiben es schon auf! Dass d-du tot bist!
sag ende | Nela Sint | Er stottert. Oh nein. Er hat recht.
takt sturm 7 beschuss alarm | Die Leute, die Nachrichten machen
sag an | Redakteur Voll | Schlagzeile: Schiesserei in der Unterstadt, keine Ueberlebenden. Wir sind heute etwas frueh dran.
takt boss 620 regel=helfer,schild,jagd | Der Redakteur | human_merc_key,human_merc | Redakteur Voll
sag mitte | Redakteur Voll | Ich ERFINDE die Aufstaende, und dann passieren sie! Weisst du, was das wert ist?''',
  frage='Er schreibt Nachrichten, bevor sie geschehen, und wer bezahlt, laesst sie dann geschehen. Er hat die Liste fuer naechste Woche dabei. Ich handle mit so etwas. Zum ersten Mal in meinem Leben weiss ich nicht, ob ich es anfassen will.',
  wahl=[('Haengt die Liste offen aus. In jeder Cantina.', 'hell', 2, 'moral +4', 'Umsonst? Du willst, dass ich Neuigkeiten VERSCHENKE? Pim, hol den Leim, bevor ich es mir ueberlege.', 'Eine Woche lang ist nichts von dem passiert, was auf der Liste stand. Nela Sint sagt, es war ihr teuerster Tag.'),
        ('Du kaufst, ich verkaufe. Die Haelfte fuer mich.', 'neutral', 2, 'credits +800', 'Ein Mensch mit Preisschild. Beruhigend. Man weiss immer, was drinsteht.', 'Vier von sieben Meldungen sind eingetroffen. Nela sagt, das sei Zufall. Sie hat dabei fliessend geredet.'),
        ('Voll arbeitet ab heute fuer mich. Schreib: Nela Sint, vermisst.', 'dunkel', 3, 'moral -6; credits +1000', 'Das ist eine gute Schlagzeile. Ich sehe zu, dass sie nicht stimmt.', 'In der Unterstadt liest man jetzt, was du willst. Eine Frau liest zwischen den Zeilen.')],
  danach='Fuer dich heute umsonst: Der Mann hinter dir ist harmlos. Der, der nicht hinter dir ist, der nicht.',
  danach_f=('Wie geht es Pim?', 'Er stottert kaum noch. Ich mache mir Sorgen.'),
  verrat='Neuigkeiten von heute: Jemand hat meinen Namen in eine Zeitung geschrieben. Neuigkeiten von morgen kosten dich mehr, als du hast.')

p(k='keval', n='Leutnant Dorn Keval', t='ImpOfficer|ImpCommander|stofficer', g=['imperial', 'hafen', 'stadt', 'coruscant_oben'], a=['imperium'], pose='listen_idle', art='frei', x=0,
  ruf=['Sie sind vier Minuten spaeter hier als sonst.'],
  start='Leutnant Keval, Sicherheitsbuero. Kein Verhoer. Ich schreibe nur auf, wer wann wo steht. Sie stehen oft dort, wo es kurz danach laut wird.',
  anrede={'imperium,inquisitor': 'Sie muessen mir nicht antworten. Sie haben den hoeheren Rang. Ich schreibe es trotzdem auf.', 'rebell': 'Ich weiss, fuer wen Sie arbeiten. Es steht seit drei Wochen in meinem Heft. Nur in meinem Heft.'},
  fragen=[('Bin ich verhaftet?', 'Dann wuerden wir uns nicht unterhalten. Im Keller redet nur einer.'),
          ('Was steht noch in dem Heft?', 'Elf Kollegen. Alle elf haben jemanden gemeldet. Alle elf waren danach reicher. Ich habe es nach oben gegeben. Jetzt steht mein Name auf einer Liste.')],
  auftrag='In der Basis liegt meine eigene Akte, seit gestern, von jemandem unterschrieben, den es nicht gibt. Holen Sie sie, bevor sie bearbeitet wird. Ich kann es nicht. Man wuerde aufschreiben, wann ich dort stehe.',
  warte='Die Akte wird am Ende der Woche bearbeitet. Bearbeitet heisst: ich.',
  titel='Der Mann mit dem Heft', karte='JKG_ImperialBase', feinde='NRSD,NRSD_RED,stormtrooper', seite='bande', lohn='visier isb',
  intro=[('Dorn Keval', 'Gang drei, 04:10 Uhr. Die Wache gaehnt dann. Seit sechs Monaten.'), ('Du', 'Sie haben das Gaehnen aufgeschrieben?'), ('Dorn Keval', 'Man weiss nie, was einmal ein Beweis wird.')],
  takte='''takt vor 5 dunkel | Vorbei an der gaehnenden Wache
sag an | Dorn Keval | Jetzt. Er gaehnt. Sieben Sekunden.
takt sprengen 2 key=gx_akte | Aktenschraenke oeffnen | Schloss oeffnen...
sag an | Dorn Keval | Unter K. Nein. Unter V, wie Verraeter. Man hat mich schon einsortiert.
sag mitte | Lautsprecher | Unbefugter Zugriff auf Akte Keval. Leutnant Keval, bleiben Sie bitte dort, wo Sie nicht sind.
takt sturm 7 alarm hinten | Das Archiv wehrt sich
sag an | Dorn Keval | 04:14 Uhr. Schuesse. Ich schreibe es nicht auf.
takt boss 640 regel=helfer,schild,dunkel | Der Mann, den es nicht gibt | ImpCommander,stofficer | Inspektor Niemand
sag an | Inspektor Niemand | Ich habe elf Namen und elf Gehaelter. Keval hatte nur ein Heft und eine Meinung.''',
  frage='Inspektor Niemand. Elf Gehaelter, ein Mann. Er hat sich die Kollegen AUSGEDACHT und von ihnen Leute melden lassen. Dreihundert Verhaftungen. Unterschrieben von niemandem. Ich habe das Heft. Wem gebe ich es?',
  wahl=[('Den dreihundert Familien.', 'hell', 2, 'moral +5; ruf rebellen +4', 'Dreihundert Briefe. Mit der Hand, die Maschine zaehlt mit. Ich fange heute an.', 'Zweihundertvier sind wieder zu Hause. Ueber die anderen schreibt Dorn Keval noch.'),
        ('Deinem Vorgesetzten. Mit einer Kopie bei mir.', 'neutral', 2, 'credits +500; ruf imperium +3', 'Dienstweg mit Lebensversicherung. Das ist das Vernuenftigste, was mir je jemand geraten hat.', 'Dorn Keval wurde befoerdert, damit er schweigt. Er schreibt jetzt in ein groesseres Heft.'),
        ('Niemand ist nuetzlich. Ich uebernehme seine elf Gehaelter.', 'dunkel', 3, 'moral -6; credits +1400', 'Ich haette es wissen muessen. Es stand im Heft. Seite eins.', 'Elf Kollegen, die es nicht gibt, arbeiten jetzt fuer dich. Der zwoelfte hat gekuendigt.')],
  danach='Sie sind puenktlich. Ich habe aufgehoert, es aufzuschreiben. Fast. Alte Gewohnheit, ein kleiner Strich.',
  danach_f=('Wofuer ist der Strich?', 'Freunde. Es ist eine kurze Seite.'),
  verrat='14:02 Uhr. Sie. Ich schreibe wieder alles auf.')

p(k='tamsin', freund='schutz', n='Tamsin Reo', t='rebel2|rebel|md_rebel', g=['stadt', 'hafen', 'narshaddaa', 'rebellen'], a=['imperium'], pose='patrol_stop_look', art='wand', x=34,
  ruf=['Hast du Feuer? Sag nein und geh neben mir.'],
  start='Danke. Zwei Strassen weit, dann darfst du mich vergessen. Ich trage etwas, das ich nicht lesen kann, zu jemandem, den ich nicht kenne. So geht das hier.',
  anrede={'imperium,inquisitor': 'Oh. Uniform. Gut, ich gestehe: Ich habe falsch geparkt. Seit neunzehn Jahren.', 'rebell': 'Du kennst das Zeichen nicht, aber du stehst richtig. Also bist du neu und gut. Das haelt nie lange. Meistens das Gut.'},
  fragen=[('Was traegst du?', 'Einen Knopf. In dem Knopf ist etwas. Seit ich ihn habe, sind zwei Leute gestorben, die mir den Weg erklaert haben.'),
          ('Warum machst du das?', 'Mein Bruder hat es gemacht. Ich habe nur seine Jacke geerbt. Der Knopf war schon dran.')],
  auftrag='Die Uebergabe ist in einer Stadt, die das Imperium schon fuer leer haelt. Mein Kontakt soll dort warten. Ich glaube, da wartet noch jemand. Geh mit mir hin. Du musst nichts glauben. Du musst nur schneller schiessen als ich, das ist nicht schwer.',
  warte='Ich habe den Knopf noch. Er tickt nicht. Ich habe extra gehorcht.',
  titel='Der Knopf', karte='cwtp', feinde='stormtrooper,ST_shock,scouttrooper', seite='bande', lohn='relikt phoenix',
  intro=[('Tamsin Reo', 'Drittes Haus. Rotes Tuch am Fenster heisst sicher.'), ('Du', 'Da haengen in jedem Fenster rote Tuecher.'), ('Tamsin Reo', 'Ja. Das ist der Teil, den ich dir noch sagen wollte.')],
  takte='''takt vor 5 | Zum richtigen roten Tuch
sag an | Tamsin Reo | Sie haben unser Zeichen genommen und die ganze Stadt damit behaengt. Fast bewundernswert.
takt sturm 8 alarm beschuss | Sturmtruppen in jedem falschen Haus
sag an | Truppfuehrer Senn | Hier spricht das Imperium! Danke, dass Sie das rote Tuch beachtet haben!
sag mitte | Tamsin Reo | Der Knopf wird warm! Er wird WARM!
takt halten 38 beben | Der Knopf sendet
sag an | Tamsin Reo | Er sendet! Mein Bruder hat ihn die ganze Zeit senden lassen! Vierzig Sekunden, dann ist es durch!
takt boss 660 regel=schild,helfer,jagd | Der Truppfuehrer | ST_shock,stofficer | Truppfuehrer Senn
sag an | Truppfuehrer Senn | Die Jacke kenne ich. Der letzte, der sie trug, hat auch nicht geredet.''',
  frage='Es waren Namen. Alle, die im Lager Senn sitzen, mit Zellennummer. Mein Bruder steht auch drauf. LEBEND. Und Senn liegt hier und sagt, er bringt uns hinein. Er luegt wahrscheinlich. Er hat ihn seit zwei Jahren jeden Tag gesehen.',
  wahl=[('Senn kommt mit. Lebend oeffnet er mehr Tueren.', 'hell', 2, 'moral +4; ruf rebellen +5', 'Lebend. Ja. Ich halte die Waffe, und du haeltst mich davon ab, sie zu benutzen.', 'Einundvierzig Leute sind durch eine Tuer gegangen, die Senn geoeffnet hat. Einer davon hat seine Jacke zurueckverlangt.'),
        ('Gib die Liste der Zelle. Die sollen planen.', 'neutral', 2, 'credits +400; ruf rebellen +3', 'Planen. Gut. Ich kann warten. Ich habe zwei Jahre geglaubt, er ist tot, da schaffe ich eine Woche Hoffnung.', 'Es hat neun Tage gedauert. Tamsins Bruder ist duenn und schimpft ueber ihre Fahrweise.'),
        ('Einundvierzig Namen. Das Imperium zahlt pro Stueck.', 'dunkel', 3, 'moral -9; credits +1600', 'Du hast neben mir gestanden. Die ganze Zeit hast du neben mir gestanden.', 'Das Lager wurde verlegt. In derselben Nacht. Du bist reicher, und eine Frau mit einer alten Jacke weiss, wie du aussiehst.')],
  danach='Das ist jetzt meine eigene Jacke. Seine war mir zu gross. Er sagt, ich haette sie eingewaschen.',
  danach_f=('Traegst du noch Knoepfe herum?', 'Nur noch Schuhe. Frag nicht, was in den Schuhen ist.'),
  verrat='Einundvierzig. Ich sage dir jeden Namen, wenn du stehen bleibst. Du bleibst nie stehen.')

p(k='weeko', n='Weeko', t='ow_z_snivvian_m1|~snivvian|ow_z_dock_m1|ImpWorker', g=['hafen', 'narshaddaa', 'tatooine', 'schiff'], a=['alle'], pose='kneel_work', art='wand', x=40, extra='ding kejim/cargo_small 40 -42 20',
  ruf=['Nicht treten! Da liegt meine Schraube! Meine gute!'],
  start='Hast du sie gesehen? So gross, achteckig, sehr traurig. Ich habe drei Schiffe gebaut, und in jedem fehlt genau diese Schraube. Deines hat uebrigens eine zu viel.',
  fragen=[('Mein Schiff hat eine Schraube zu viel?', 'Unter dem linken Triebwerk. Sie sendet. Hat mir gesagt, wohin du als Naechstes fliegst. Ich habe ihr geantwortet, aber sie ist sehr einseitig.'),
          ('Ein Peilsender?', 'So kann man eine Schraube auch nennen, wenn man ihr wehtun will.')],
  auftrag='So etwas baut nur einer: Tekk, frueher mein Lehrling, jetzt ein Verbrecher mit Werkbank. In seinem Versteck auf Nar Shaddaa. Er hat ausserdem mein ganzes Werkzeug. Den grossen Schluessel haette ich gern lebend zurueck.',
  warte='Die Schraube sendet noch. Ich habe ihr eine Decke gegeben, dann ist es leiser.',
  titel='Eine Schraube zu viel', karte='ffa_ns_hideout', feinde='human_merc,Rodian,NRSD', seite='bande', lohn='lauf kompensator',
  intro=[('Weeko', 'Tekks Tuer geht nach innen auf. Das habe ich ihm IMMER gesagt. Nach innen ist falsch.'), ('Du', 'Ist das wichtig?'), ('Weeko', 'Fuer den, der dahinter steht, gleich sehr.')],
  takte='''takt sturm 6 alarm | Die Tuer geht nach innen auf
sag an | Tekk | Wer ist da? Und warum liegt Morro unter der Tuer?
sag mitte | Weeko | Das Surren links! Das ist MEIN Schrauber!
takt sprengen 3 key=gx_sender | Empfaenger abschalten | Empfaenger abschalten...
sag an | Weeko | Drei Kaesten. Rot, blau und der, der brummt. Fang beim Brummer an, er ist der Netteste.
sag mitte | Du | Hier haengen achtzig Schiffe an der Wand. Meines ist eines davon.
takt flucht 28 beben | Tekk sprengt die Werkstatt
sag an | Tekk | Achtzig Kunden! Achtzig! Die bringen mich um, also bringe ich zuerst EUCH um!
takt boss 620 regel=doppel,wut,schild | Der Lehrling | human_merc_key,human_merc | Tekk | NRSD,NRSD_RED
sag an | Tekk | Er hat mir NIE gesagt, dass es gut war! Elf Jahre! Kein einziges Mal!
sag ende | Weeko | Es war gut. Die Sender sind sehr gut. Ach, Tekk.''',
  frage='Achtzig Schiffe, achtzig Schrauben. Jemand hat jedes davon bezahlt, um zu wissen, wo die Leute sind. Tekk weint. Ich kann ihn nicht ansehen. Er haelt den grossen Schluessel falsch herum, so wie am ersten Tag.',
  wahl=[('Er zieht sie wieder heraus. Alle achtzig. Mit dir zusammen.', 'hell', 2, 'moral +4', 'Achtzig Schiffe. Zusammen. Das sind ja Jahre! Tekk! Steh auf! Es gibt Arbeit!', 'Weeko hat wieder einen Lehrling. Sie streiten den ganzen Tag. Man hoert es bis zum Raumhafen.'),
        ('Nimm dein Werkzeug und lass ihn laufen.', 'neutral', 2, 'credits +500', 'Alles da. Bis auf die Schraube. Er hat sie auch nicht. Dann ist sie wohl wirklich weg.', 'Weeko hat sein Werkzeug zurueck. Er hat den grossen Schluessel zweimal gezaehlt.'),
        ('Achtzig Schiffe? Die Empfaenger behalte ich.', 'dunkel', 3, 'moral -6; credits +1100', 'Dann hattest du doch eine zu viel. Nicht am Schiff.', 'Du weisst jetzt, wo achtzig Leute schlafen. Weeko repariert dir nichts mehr. Er sagt nicht, warum.')],
  danach='Einundzwanzig von achtzig! Tekk ist langsam, aber er ist da. Ich habe ihm gesagt, dass es gut war. Er hat sich vor Schreck geschnitten.',
  danach_f=('Und deine Schraube?', 'Gefunden! In meinem Schuh. Seit neun Jahren. Ich dachte immer, das sei mein Knie.'),
  verrat='Kein Wort. Ich rede nur noch mit Schrauben.')
