# v2.66: schreibt funk.txt, die Dialoge funk_/rb_/hs_/gef_/leg_ und die Mission "Der grosse Fang" in den Datenordner (argv[1])
import sys,os,re
D=sys.argv[1]; P=lambda n:os.path.join(D,n)
MARKE='# ===== v2.66 REISEN, KOPFGELD, FUNK ====='

funk='''# v2.66 FUNK UND NACHRICHTEN (g_openworld_funk.inc). Mit Notepad aenderbar.
# ruf KEY | Wer | Figuren (die erste, die es gibt) | Thema | Bedingungen      Dialog dazu: funk_KEY in dialoge_dienste.txt
#   Bedingungen: einmal, nur (kommt nur, wenn etwas anderes ihn ausloest), pause N (Tage), gewicht N, sonst wie "braucht ..." der Antworten
# meldung KEY | Titel | Text | WIRKUNG N | Bedingungen      Wirkung: preis, kopfgeld, kontrolle, piraten, gefangene (N Prozent, fuer einen Tag)
# tat KEY | Titel | Text      was du getan hast, steht am naechsten Tag in den Nachrichten
# legende KEY | Name | Figuren | Karte | Leben | Geruecht | Bedingungen      Dialog dazu: leg_KEY

# ---- alle ----
ruf werbung | Vibro-Fix GmbH | protocol_gold,protocol | Ein Angebot nur fuer Sie | pause 9
ruf falsch | Unbekannt | civilian_m,ow_z_kauffrau_f1,Merchant | Hallo? Mutter? | einmal
ruf falsch2 | Unbekannt | civilian_m,ow_z_kauffrau_f1,Merchant | Ich bin es noch mal | einmal; braucht wert fu_falsch
ruf umfrage | HoloNetz-Umfrage | protocol,protocol_gold | Nur zwei Minuten | pause 14
ruf spieler | Tolo Vint | Rodian,Rodian2 | Todsicherer Tipp | pause 10; braucht nicht fraktion inquisitor
ruf haendler | Mekka Dral | Merchant,Rodian | Zu viel Ware an Bord | pause 8
ruf wetter | Raumhafenamt | protocol_imp,protocol | Gebuehren und Wetter | pause 12
# ---- je Fraktion ----
ruf jaeger1 | Vossa, Gilde | human_merc_key,human_merc | Arbeit, die sich lohnt | pause 5; gewicht 3; braucht fraktion jaeger
ruf jaeger2 | Vossa, Gilde | human_merc_key,human_merc | Persoenlich, nicht dienstlich | einmal; braucht fraktion jaeger; braucht wert fu_jaeger1
ruf imp1 | Leutnant Orrik | ImpOfficer,stofficer | Eine Unregelmaessigkeit | pause 6; gewicht 3; braucht fraktion imperium
ruf imp2 | Leutnant Orrik | ImpOfficer,stofficer | Nicht fuer das Protokoll | einmal; braucht fraktion imperium; braucht wert fu_imp1
ruf reb1 | Zelle Nachtwind | rebel2,rebel | Kurz und leise | pause 6; gewicht 3; braucht fraktion rebellen
ruf reb2 | Zelle Nachtwind | rebel2,rebel | Wir haben jemanden verloren | einmal; braucht fraktion rebellen; braucht wert fu_reb1
ruf exil1 | Eine alte Frequenz | Prisoner,civilian_m | Lebt da noch jemand? | pause 7; gewicht 3; braucht fraktion exil
ruf orden1 | Tempelarchiv | JediF,md_jed3,Jedi | Eine Leihfrist | pause 7; gewicht 3; braucht fraktion orden
ruf orden2 | Tempelarchiv | JediF,md_jed3,Jedi | Noch einmal wegen des Buches | einmal; braucht fraktion orden; braucht wert fu_orden1
ruf sith1 | Ein Diener | Prisoner,protocol_imp | Es gibt Geruechte, Herr | pause 6; gewicht 3; braucht fraktion sith
ruf inq1 | Kommandantur Nur | ImpOfficer,stofficer | Eine Spur, vielleicht | pause 6; gewicht 3; braucht fraktion inquisitor
ruf kus1 | Taktikdroide TX-44 | battledroid_comm,battledroid | Statistische Anfrage | pause 6; gewicht 3; braucht fraktion separatisten
# ---- Folgen (kommen nur, wenn du etwas getan hast) ----
ruf geretteter | Pilot Hanno Brill | civilian_m,human_merc | Du hast mich rausgeholt | nur
ruf gef_rache | Unbekannt | human_merc,Rodian | Du hast meinen Bruder verkauft | nur
ruf gef_dank | Unbekannt | human_merc,Rodian | Du hast mich laufen lassen | nur
ruf spitzel | Dein Spitzel | human_merc,Rodian | Ich habe etwas gehoert | pause 6; gewicht 2; braucht wert gef_spitzel 1
ruf unschuldig | Jemand, dem du geglaubt hast | civilian_m,Merchant | Sie haben den Richtigen | nur
ruf kg_jaeger | Kopfgeldjaeger | human_merc_bow,human_merc,Trandoshan | Es geht um deinen Kopf | nur
# ---- im Flug ----
ruf rb_kontrolle | Sternzerstoerer Eiserne Ordnung | ImpOfficer,stofficer | Maschinen aus, sofort | nur
ruf rb_kontrolle_rep | Fregatte Klare Sicht | KAMCommander,md_clo_212th | Routinekontrolle | nur
ruf rb_notruf | Frachter Kleine Hoffnung | civilian_m,Merchant | Wir verlieren Luft | nur
ruf rb_schmuggler | Frachter ohne Namen | Rodian2,Rodian,human_merc | Tauschen wir? | nur
ruf rb_leg_hondo | Hondo Ohnaka | md_hondo,~hondo,Weequay2 | Mein Freund! Mein bester Freund! | nur; pause 0
ruf rb_leg_lando | Der Spieler | ~lando,human_merc_key | Ein sehr gutes Blatt | nur; braucht aera imperium
ruf rb_leg_geist | Kein Absender | ~chopper,protocol | Wup. Wup wup. | nur; braucht nicht aera klonkriege

# ---- Meldungen mit Wirkung ----
meldung streik | DOCKARBEITER STREIKEN | Auf vier Welten bleiben die Kisten zu. Haendler verlangen mehr. Der Sprecher der Arbeiter sagt, er habe seit Tagen nicht so gut geschlafen. | preis 15
meldung ueberfluss | ZU VIEL VON ALLEM | Ein Konvoi hat dieselbe Bestellung dreimal geliefert. Die Haendler werden ihre Ware kaum los. | preis -15
meldung zoll | NEUE HAFENGEBUEHR | Eine Gebuehr auf Gebuehren ist ab heute Pflicht. Das Amt dankt fuer das Verstaendnis. | preis 10
meldung jagdzeit | JAGDZEIT | Die Gilde meldet volle Auftragsbuecher. Wer gesucht wird, sollte heute nicht ans Fenster gehen. | kopfgeld 40
meldung lizenzpruefung | GILDE PRUEFT LIZENZEN | Viele Jaeger stehen heute Schlange statt auf der Lauer. | kopfgeld -40
meldung sperre | SPERRZONE ERWEITERT | Die Flotte kontrolliert die Handelswege. Reisende sollen Papiere, Geduld und einen Grund bereithalten. | kontrolle 40
meldung manoever | FLOTTE IM MANOEVER | Die Patrouillen sind woanders. Wo genau, ist geheim. Dass es so ist, steht hier. | kontrolle -40
meldung piraten | PIRATEN AM HYDIANISCHEN WEG | Drei Frachter in einer Woche. Die Piraten liessen jedes Mal einen Dankesbrief da. | piraten 40
meldung piratenweg | PIRATENNEST AUSGEHOBEN | Es war leer. Bis auf eine Nachricht: "Sind umgezogen." Die Wege gelten vorerst als sicher. | piraten -40
meldung minen | MINEN SUCHEN ARBEITER | Die Nachfrage nach Haeftlingen steigt. Niemand schreibt, wofuer. | gefangene 30
meldung amnestie | KLEINE AMNESTIE | Fuer leichte Vergehen gibt es drei Tage lang kaum Geld. Die Gilde ist nicht begeistert. | gefangene -25
# ---- Meldungen, die nur etwas erzaehlen ----
meldung f_bantha | BANTHA LEGT VERKEHR LAHM | Auf Tatooine stand ein Bantha sechs Stunden auf einer Landeplattform. Es wurde freundlich gebeten. Es ist dann von selbst gegangen. | keine 0
meldung f_droide | DROIDE GEWINNT SCHOENHEITSPREIS | Er war als Saeule angemeldet. Die Jury bleibt bei ihrer Entscheidung. | keine 0
meldung f_sabacc | SABACC-MEISTER VERLIERT SCHIFF | Es gehoerte ihm nicht. Der Besitzer spielte am Nebentisch. | keine 0
meldung f_suppe | SUPPENKUECHE SCHLIESST NICHT | Seit elf Jahren heisst es, die Kueche an der unteren Rampe schliesst. Heute gab es wieder Suppe. | keine 0
meldung f_wetter | WETTER AUF KAMINO: REGEN | Morgen: Regen. Uebermorgen: starker Regen. Am Wochenende etwas Regen. | keine 0
meldung f_statue | STATUE ENTHUELLT | Der Senator auf dem Sockel sieht niemandem aehnlich. Der Kuenstler sagt, das sei Absicht. | keine 0
meldung f_kind | KIND FINDET BLASTER, GIBT IHN AB | Es bekam einen Keks. Es fragte, wie viele Kekse es fuer einen Panzer gibt. | keine 0
meldung f_senat1 | SENAT VERTAGT SICH | Nach vierzehn Stunden wurde beschlossen, wann beschlossen wird. | keine 0 | braucht aera klonkriege
meldung f_klone1 | KLONE HELFEN BEI FLUT | Trupp 41 trug zwei Tage Saecke. Einer bekam von einem Kind einen Namen. Er hat ihn behalten. | keine 0 | braucht aera klonkriege
meldung f_imp1 | WORTLISTE AKTUALISIERT | Das Wort "Republik" ist aus Schulbuechern zu entfernen. Es kommt 41 000 Mal vor. Freiwillige melden sich in Raum 9. | keine 0 | braucht nicht aera klonkriege
meldung f_imp2 | ZUFRIEDENHEIT BEI 104 PROZENT | Das Amt fuer Zufriedenheit dankt allen, die zweimal geantwortet haben. | keine 0 | braucht nicht aera klonkriege
meldung f_imp3 | SENDER GEFUNDEN, SPRECHER NICHT | Im Raum stand noch eine warme Tasse. Die Behoerden suchen jetzt nach jemandem mit kalten Haenden. | keine 0 | braucht nicht aera klonkriege

# ---- was du getan hast ----
tat piraten | PIRATEN FINDEN IHREN MEISTER | Ein Enterkommando kam von einem kleinen Frachter nicht zurueck. Ihr Schiff treibt noch dort, mit laufendem Radio.
tat kreuzer | FRACHTER ENTKOMMT KONTROLLE | Ein YT-Frachter riss sich los, waehrend die Mannschaft noch an Bord war. Die Fahndung laeuft. Der Kapitaen des Kreuzers ist versetzt.
tat rettung | GERETTET IN LETZTER MINUTE | Ein Pilot trieb neun Stunden ohne Heizung. Er sagt, er habe gesungen, um wach zu bleiben. Die Retter bestaetigen das ungern.
tat legende | BESIEGT, ABER NICHT TOT | Eine bekannte Groesse des Gewerbes ging gestern in die Knie. Zeugen wollen unbedingt nicht genannt werden.
tat gnade | GESUCHTER LAEUFT FREI HERUM | Jemand hatte ihn schon. Und liess ihn gehen. In der Gilde spricht man ueber nichts anderes.
tat sklaven | WIEDER SCHIFFE AUS ZYGERRIA | Sie kamen leer und flogen voll. Angehoerige stehen seit dem Morgen am Zaun. Niemand hat ihnen gesagt, auf wen sie warten.
tat uebergabe | EIN GESUCHTER WENIGER | Er wurde lebend uebergeben. Das ist seltener, als man denkt.
tat fang | WER HAT DAS KOPFGELD BEZAHLT? | Die Gilde prueft den Auftrag Kesk. Auftraggeber, Zeuge und Gesuchter haben dieselbe Unterschrift.

# ---- Legenden: eine nach der anderen, drei Tage lang ----
legende cadbane | Cad Bane | md_cadbane,~cadbane | ffa_ns_streets | 900 | Auf Nar Shaddaa sitzt jemand mit breitem Hut immer mit dem Ruecken zur Wand. Der Wirt sagt, er bezahlt im Voraus. | braucht nicht aera imperium
legende bossk | Bossk | md_bossk,~bossk | tatooine_rpg | 1000 | Auf Tatooine fragt ein Trandoshaner nach einem Wookiee. Er bringt eine eigene Leine mit. |
legende embo | Embo | md_embo,~embo | duel_tatooine_outpost | 850 | An einem Aussenposten auf Tatooine laeuft ein Anooba frei herum. Sein Herr sitzt im Schatten seines Hutes. | braucht nicht aera imperium
legende durge | Durge | md_durge,~durge | duel_geonosis_battle | 1200 | Auf Geonosis hat jemand einen Panzer angehalten. Zu Fuss. | braucht aera klonkriege
legende greedo | Greedo | md_greedo,~greedo | JKG_Mos_Eisley_Arena | 500 | In Mos Eisley uebt ein Rodianer vor dem Spiegel, wie man zuerst schiesst. | braucht aera imperium
legende fennec | Fennec Shand | md_fennec,~fennec | ffa_bespin_city | 850 | In der Wolkenstadt fehlt ein Scharfschuetzengewehr. Und der Mann, der darauf aufgepasst hat, will nicht darueber reden. | braucht nicht aera klonkriege
legende krrsantan | Black Krrsantan | md_krrsantan,~krrsantan | duel_mos_espa | 1100 | In Mos Espa ist eine Tuer kaputt. Sie war aus Durastahl. Der Wookiee hat sich entschuldigt. Auf seine Art. | braucht aera imperium
'''
open(P('funk.txt'),'w').write(funk)

# ---------------------------------------------------------------- Dialoge
def ruf(key,start,*k):
    return 'dialog funk_%s\nknoten start\ntext %s\n%s\n'%(key,start,'\n'.join(k))
d=[MARKE]
e=lambda dlg,kn,z:d.append('einfuegen %s %s %s'%(dlg,kn,z))
# Holonetz
H='holo_droide'
e(H,'start','knoten m_funk'); e(H,'start','text $funkstand\\n\\n$news1\\n\\n$news2\\n\\n$news3')
for n in range(1,9): e(H,'start','antwort ende | $funk%d | braucht funk %d; funk nimm %d'%(n,n,n))
e(H,'start','antwort m_legende | Geruecht: Jemand wurde gesehen. | braucht funk legende')
e(H,'start','antwort kk1 | Aeltere Meldungen | braucht aera klonkriege'); e(H,'start','antwort im1 | Aeltere Meldungen | braucht nicht aera klonkriege')
e(H,'start','antwort start | Zurueck.')
e(H,'start','knoten m_legende'); e(H,'start','text $legende'); e(H,'start','antwort m_funk | Zurueck.')
e(H,'start','knoten m_gefangener'); e(H,'start','text An Bord: $gef_name ($gef_tat). Sprich ihn vor dem Cockpit an, um ihn zu uebergeben, zu verhoeren oder gehen zu lassen.')
e(H,'start','antwort ende | Den Gefangenenplatz genau hierher legen (deine Blickrichtung). | braucht karte yt2000e; gefangener hier'); e(H,'start','antwort start | Zurueck.')
# Jabbas Vermittler
e('vermittler','start','antwort gef_ab | Ich bringe $gef_name. Lebend. ($gef_jabba Credits) | braucht gefangener ware; gefangener verkauf jabba')
e('vermittler','start','antwort gef_ab | $gef_name sitzt in meinem Schiff. Der Auftrag ist erledigt. | braucht gefangener auftrag; gefangener verkauf jabba')
e('vermittler','start','knoten gef_ab'); e('vermittler','start','text (Zwei Gamorreaner gehen los, ohne dass jemand etwas gesagt hat.) Lebend. Jabba mag lebend. Man kann sich laenger daran freuen.'); e('vermittler','start','antwort ende | (Geld nehmen und nicht nachfragen.)')
# Raumhafen
e('rh_checkin','ok','antwort ende | Ich sehe mich noch kurz um. (Faehre in 75 Sekunden) | raumhafen warten')
e('rh_checkin','bestochen','antwort ende | Ich sehe mich noch kurz um. (Faehre in 75 Sekunden) | raumhafen warten')
# Auftragsziele mit Akte
A='auftrag*'
e(A,'start','antwort z_feige | (Nichts sagen und langsam naeher kommen.) | braucht gefangener zug1')
e(A,'start','antwort z_unsch | In deiner Akte passt nichts zusammen. Erzaehl. | braucht gefangener zug2')
e(A,'start','antwort z_geld | Du sollst Geld versteckt haben. | braucht gefangener zug3')
for z in ['knoten z_feige','text (Er redet gegen die Stille an.) Ich habe Freunde. Viele. Sie sind nur gerade nicht da. (Pause.) Sie sind eigentlich nie da. (Er haelt dir die Handgelenke hin.) Bitte nicht ins Gesicht.','antwort ende | (Handschellen anlegen.) | abgang; quest $figur 3',
 'knoten z_unsch','text Ich war Buchhalter. Mein Chef hat gestohlen, ich habe es gemeldet, und am naechsten Morgen hing mein Bild da draussen. Es ist nicht mal ein gutes Bild.','antwort z_glaub | Verschwinde. Und lass dir einen Bart wachsen. | moral +5; gefangener ziel frei; abgang','antwort ende | Erzaehl das Jabba. | moral -3; abgang; quest $figur 3','antwort kampf | Das sagen alle.',
 'knoten z_glaub','text (Er steht einen Moment lang nur da.) Sie sind der Vierte. Die ersten drei haben gar nicht gefragt.','antwort ende | Lauf.',
 'knoten z_geld','text Sieh an, einer, der liest. Ja. Es reicht fuer uns beide. Du hast mich nie gefunden, ich habe nie existiert, und dein Vermittler bekommt eine sehr traurige Nachricht.','antwort z_deal | [Annehmen] Ich habe dich nie gefunden. (etwa 70 Prozent des Lohns) | moral -2; gefangener ziel geld; abgang','antwort ende | Jabba zaehlt gern selbst nach. Mitkommen. | abgang; quest $figur 3',
 'knoten z_deal','text Ein Vergnuegen. (Er zaehlt schnell und richtig.) Falls Jabba fragt: Ich war groesser.','antwort ende | (Einstecken.)']: e(A,'start',z)

d.append('''
dialog gef_kapitul
knoten start
zufall (Er laesst die Waffe fallen, als waere sie heiss.) Das war nicht mal mein Auftrag. Ich bin fuer jemanden eingesprungen!
zufall Schon gut, schon gut! Ich knie ja! Der Boden ist uebrigens kalt.
zufall (Er haelt die Haende hoch. Eine blutet.) Ich habe heute frueh gewusst, dass ich haette liegen bleiben sollen.
antwort fest | [Festnehmen] Aufstehen. Du kommst mit auf mein Schiff. | braucht gefangener platz; gefangener fest
antwort voll | [Festnehmen] Du kommst mit. | braucht gefangener da
antwort frage | [Ausfragen] Wer schickt euch?
antwort lauf | [Laufen lassen] Verschwinde. | moral +2; gefangener laufen
antwort ende | [Beenden] | moral -4; gefangener ende
knoten fest
text (Er steht auf und haelt dir die Handgelenke hin, bevor du etwas sagst.) Gibt es an Bord etwas zu essen? Nur damit ich weiss, worauf ich mich einstelle.
antwort ende | Laufen. Nicht reden.
knoten voll
text (Er sieht dich an.) Ist da noch Platz? (Dein Schiff hat nur einen Gefangenenplatz, und der ist belegt.)
antwort lauf | Glueck gehabt. Verschwinde. | moral +2; gefangener laufen
antwort ende | Pech gehabt. | moral -4; gefangener ende
knoten frage
zufall Weiss ich nicht. Wirklich. Uns sagt man nur die Ecke und die Uhrzeit. (Er schiebt dir einen Creditchip hin.) Das hier war fuer danach.
zufall Jemand, der selbst nicht kommt. Es ist immer jemand, der selbst nicht kommt. (Er leert seine Taschen, ohne dass du gefragt hast.)
antwort frage2 | (Den Chip nehmen.) | credits +60
knoten frage2
text Und jetzt?
antwort fest | [Festnehmen] Jetzt kommst du mit. | braucht gefangener platz; gefangener fest
antwort lauf | [Laufen lassen] Jetzt gehst du. | moral +2; gefangener laufen
antwort ende | [Beenden] Jetzt nichts mehr. | moral -6; gefangener ende
knoten lauf
zufall (Er geht erst rueckwaerts. Dann rennt er. Dann winkt er.)
zufall Das vergesse ich Ihnen nicht. (Er meint es. Man sieht, wie es ihn selbst ueberrascht.)
antwort ende | (Weitergehen.)

dialog gef_weg
knoten start
zufall Ist es noch weit? Ich frage fuer meine Fuesse.
zufall (Er laeuft genau in deine Fussstapfen.) So sieht es aus, als waere hier nur einer gewesen. Alte Gewohnheit.
zufall Ein schoenes Schiff ist es doch, oder? Sagen Sie mir, dass es ein schoenes Schiff ist.
antwort ende | Weiter.
antwort lauf | [Freilassen] Ich habe es mir anders ueberlegt. | moral +4; gefangener frei
knoten lauf
text (Er wartet auf den Haken. Es kommt keiner.) Einfach so? (Er geht. Nach zehn Schritten dreht er sich um und verbeugt sich, sehr schlecht.)
antwort ende | (Weitergehen.)

dialog gef_bord
knoten start
zufall ($gef_name sitzt am Boden, die Haende hinter sich aufgestuetzt.) Ich habe die Nieten gezaehlt. Zweihundertvier. Eine fehlt. Wissen Sie das?
zufall (Er sieht nicht hoch.) Ihr Waechter summt. Immer dasselbe Lied. Machen Sie, dass er ein anderes lernt.
zufall Gehen wir? Nein? Dann sitze ich noch ein bisschen.
antwort reden | [Reden] Wie bist du da hineingeraten? | braucht nicht gefangener gesprochen
antwort essen | [Essen bringen] | braucht nicht gefangener gesprochen; gefangener gute
antwort druck | [Unter Druck setzen] Wer weiss, dass du hier bist? | braucht nicht gefangener gesprochen; moral -1; gefangener boese; credits +80
antwort spitzel | [Spitzel] Du gehst zurueck und erzaehlst mir, was du hoerst. | braucht gefangener offen
antwort abnehmer | [Uebergeben] Ich rufe jemanden, der dich abholt.
antwort frei | [Freilassen] Beim naechsten Halt steigst du aus.
antwort ende | (Gehen.)
knoten reden
zufall Mein Bruder hat gesagt, es sei ein Abend Arbeit. Das war vor sechs Jahren. (Pause.) Der Abend dauert noch.
zufall Ich wollte Koch werden. Lachen Sie ruhig. Ich kann eine Suppe, da weint man. Aus den richtigen Gruenden.
zufall Haben Sie mal jemandem Geld geschuldet, der laechelt? Sehen Sie. So.
antwort reden2 | (Zuhoeren.) | gefangener gute
antwort start | Spar dir das. | gefangener boese
knoten reden2
text (Er redet weiter, laenger, als er wollte. Dann merkt er es.) Das haben Sie gut gemacht. Mit dem Schweigen. Das macht sonst nur meine Mutter.
antwort start | (Nicken.)
knoten essen
text (Er riecht daran, erst misstrauisch, dann nicht mehr.) Es ist versalzen. (Er isst alles.) Danke.
antwort start | (Den Teller mitnehmen.)
knoten druck
text (Er lehnt sich zurueck, so weit die Wand es zulaesst.) Niemand. Ein Versteck hatte ich noch, unter einer Treppe. Achtzig Credits. Nehmen Sie sie, und hoeren Sie auf, so zu schauen.
antwort start | (Notieren.)
knoten spitzel
text (Er denkt lange nach.) Und wenn die merken, wer mir das Schiff gezeigt hat? (Er sieht seine Haende an.) Gut. Aber ich suche mir den Namen selbst aus. Ich wollte immer Rodrigo heissen.
antwort ende | Abgemacht, Rodrigo. (Ein Auftrag dazu waere verloren.) | gefangener spitzel
antwort start | Vergiss es.
knoten abnehmer
text Wer ist es denn? Sagen Sie nicht die Zygerrianer. (Er sagt es leise.) Wer an Bord uebergibt, bekommt das Geld sofort. In Jabbas Palast zahlen sie etwas mehr.
antwort weg | Die Gilde: Auftrag erfuellt, volle Belohnung. | braucht gefangener auftrag; gefangener verkauf gilde
antwort weg | Die Gilde. ($gef_gilde Credits) | braucht gefangener ware; gefangener verkauf gilde
antwort weg | Das Imperium zahlt am besten von den Sauberen. ($gef_imp Credits) | braucht nicht aera klonkriege; braucht nicht gefangener imperialer; braucht nicht fraktion rebellen; ruf imperium +4; gefangener verkauf imperium
antwort weg | Die Republik nimmt ihn. ($gef_imp Credits) | braucht aera klonkriege; braucht nicht gefangener imperialer; braucht nicht fraktion separatisten; ruf republik +4; gefangener verkauf imperium
antwort zyg | Ein Haendler aus Zygerria. ($gef_zyg Credits)
antwort start | Noch nicht.
knoten zyg
text (Er sagt lange nichts.) Meine Schwester war dort. Drei Monate. Sie hat danach nie wieder mit dem Ruecken zu einer Tuer gesessen. (Er sieht dich an.) Bitte.
antwort weg | Es ist nur Geld. ($gef_zyg Credits) | moral -15; gefangener verkauf zygerria
antwort start | (Den Kanal schliessen.) | moral +1
knoten weg
text (Ein Shuttle dockt an. Zwei Gestalten, wenig Worte. Der Platz an der Wand ist leer. Nur der Teller steht noch da.)
antwort ende | (Den Teller wegraeumen.)
knoten frei
text Freilassen. (Er schmeckt das Wort.) Und was wollen Sie dafuer? (Pause.) Nichts? Das ist verdaechtiger als alles andere. (Ein Auftrag dazu waere verloren.)
antwort frei2 | Geh, bevor ich es mir ueberlege. | moral +6; gefangener frei
antwort start | Bleib sitzen.
knoten frei2
text (An der Schleuse dreht er sich um.) Es fehlt eine Niete. Zweite Reihe, links. Nicht dass es Ihnen mal um die Ohren fliegt.
antwort ende | (Die Schleuse schliessen.)
''')

d.append('''
dialog rb_offizier
knoten start
zufall (Er sieht sich um, als wuerde er etwas vermissen.) Schiff, Kapitaen, Ziel. In dieser Reihenfolge.
zufall Nette Lounge. (Er wischt mit dem Handschuh ueber die Lehne und betrachtet den Finger.) Papiere.
antwort sauber | [Papiere] Alles in Ordnung. Sehen Sie nach. | braucht reise sauber
antwort fund | [Papiere] Hier, bitte. | braucht nicht reise sauber
antwort versteck | [Versteck] (Nur nicht zur Bodenplatte sehen.) | braucht nicht reise sauber
antwort geld | [Bestechen] Die Kontrollgebuehr, nehme ich an. (150 Credits) | credits -150
antwort dienst | [Rang] Sie stehen auf meinem Schiff. Und Sie haben nicht salutiert. | braucht fraktion inquisitor
antwort trick | [Machttrick] Sie haben hier nichts gefunden. | braucht reise trick
antwort ende | [Angreifen] Kommen Sie naeher. | flug kampf
knoten sauber
text (Er liest alles. Wirklich alles.) Die Zulassung laeuft in vier Tagen ab. (Er gibt sie zurueck.) Die meisten Leute luegen mich an, wissen Sie. Weiterfliegen.
antwort ende | Guten Dienst noch. | flug frei
knoten fund
text (Er sieht vom Schirm auf. Der Mann hinter ihm entsichert, sehr leise.) Das hier ist also Ihr wirklicher Name. Oder Ihre wirkliche Fracht. Erklaeren Sie mir das.
antwort geld | [Bestechen] Das erklaert es, denke ich. (300 Credits) | credits -300
antwort gefangen | [Gefangener] Mein Gefangener. Ich bin im Auftrag unterwegs. | braucht reise gefangener
antwort trick | [Machttrick] Das ist ein Fehler im Register. | braucht reise trick
antwort ende | [Angreifen] | flug kampf
knoten versteck
zufall (Er steht genau auf der Platte. Er wippt einmal mit dem Fuss.) Knarrt. Sollten Sie richten lassen. (Er geht.)
zufall (Er kniet sich hin, schnuert den Stiefel, steht wieder auf.) Nichts Auffaelliges. (Du atmest erst wieder, als die Schleuse zischt.)
antwort ende | Danke fuer den Hinweis. | flug frei
knoten geld
text (Der Chip verschwindet so schnell, dass du nicht sicher bist, ob er je da war.) Ein vorbildliches Schiff. Ich werde das so vermerken.
antwort ende | Tun Sie das. | flug frei
knoten gefangen
text (Er geht nach vorne und sieht ihn sich an.) Lebend. Ordentlich angelehnt. (Er klingt fast beeindruckt.) Lizenz? (Er wartet die Antwort nicht ab.) Schon gut. Weiter so.
antwort ende | Schoenen Dienst. | flug frei
knoten dienst
text (Er salutiert so schnell, dass er sich die Muetze verschiebt.) Verzeihung! Uns wurde nicht gemeldet, dass... Es wird nicht wieder vorkommen. (Leise, zu den anderen.) Raus. Raus!
antwort ende | (Schweigen, bis er weg ist.) | flug frei
knoten trick
text Ich habe hier nichts gefunden. (Er schreibt es auf. Er liest es noch einmal, als haette es jemand anderes geschrieben.) Gute Reise.
antwort ende | Gute Reise. | flug frei

dialog rb_gast
knoten start
zufall (Er haelt eine Tasse mit beiden Haenden, obwohl sie leer ist.) Neun Stunden. Ich habe jedes Lied gesungen, das ich kenne. Es sind vier.
antwort g1 | Wer warst du, bevor das passiert ist?
antwort g2 | Schon gut. Ruh dich aus. | moral +2; flug gast
antwort ende | [Geld] Rettung kostet. (Er hat 120 Credits) | moral -2; credits +120; flug gast
knoten g1
text Frachtpilot. Gemuese. (Er lacht kurz.) Man denkt immer, man stirbt mal fuer etwas Wichtiges. Bei mir waeren es Rueben gewesen.
antwort g2 | Rueben sind wichtig. | moral +2; flug gast
knoten g2
text (Er nickt lange.) Ich melde mich. Das sagen alle, oder? (Pause.) Ich melde mich wirklich.
antwort ende | (Ihm eine Decke geben.)
''')
d.append('''
dialog hs_streit
knoten start
zufall "Das ist mein Koffer!" "Es ist ein KOFFER. Es gibt MILLIONEN Koffer!" (Beide halten denselben Griff fest. Beide sehen dich an.)
antwort s1 | [Schlichten] Was ist drin?
antwort s2 | [Kaufen] 50 Credits, und der Koffer gehoert keinem von euch. | credits -50
antwort s3 | [Drohen] Loslassen. Beide.
antwort ende | (Weitergehen.)
knoten s1
text "Hemden!" sagen beide. (Stille.) "Blaue", sagt der eine. "...auch blaue", sagt der andere. (Neben der Saeule steht ein zweiter, gleicher Koffer. Niemand hat ihn bemerkt.)
antwort s4 | (Auf den zweiten Koffer zeigen.) | moral +2; credits +40; flug szene gut
knoten s4
text (Lange sagt keiner etwas.) "Wollen Sie etwas trinken?", fragt der eine. "Ja", sagt der andere. "Aber jeder traegt seinen selbst." (Sie druecken dir 40 Credits in die Hand.)
antwort ende | (Weitergehen.)
knoten s2
text (Du oeffnest ihn. Hemden. Blau. In deiner Groesse. Die beiden sehen einander an, zum ersten Mal ohne zu schreien.)
antwort ende | (Den Koffer dalassen.) | flug szene gut
knoten s3
text (Beide lassen los. Der Koffer faellt dir auf den Fuss.) "Der ist gemein", sagt der eine. "Sehr", sagt der andere. (Sie gehen zusammen weg.)
antwort ende | (Den Fuss nicht reiben.) | moral -1; flug szene schlecht

dialog hs_festnahme
knoten start
zufall "Ich bin Jon Harl! Sie suchen JOHN Harl! Mit H!" "Das H ist stumm", sagt die Streife. "Es ist eben NICHT stumm!"
antwort f1 | [Pruefen] Zeigen Sie mir den Haftbefehl.
antwort f2 | [Buergen] Ich kenne den Mann. Er ist es nicht. (Kaution 80 Credits) | credits -80
antwort f3 | [Machttrick] Das ist nicht der Harl, den Sie suchen. | braucht reise trick
antwort f4 | [Bestaetigen] Doch, das ist er. Ich habe ihn erkannt. | moral -4; credits +100
antwort ende | (Weitergehen.)
knoten f1
text (Auf dem Bild ist ein Mann mit Bart, Narbe und einem Arm. Der Verhaftete hebt langsam beide Arme.) "Das Bild ist alt", sagt die Streife, etwas leiser.
antwort f5 | Zaehlen Sie noch mal nach. | moral +3; flug szene gut
knoten f2
text (Die Streife steckt das Geld ein.) "Dann ist das geklaert." (Der Mann schuettelt dir die Hand, viel zu lange.) "Mit H", sagt er. "Es ist wirklich mit H."
antwort ende | Gute Reise, Harl. | moral +2; flug szene gut
knoten f3
text "Das ist nicht der Harl, den wir suchen." (Er nimmt ihm die Handschellen ab und haelt sie danach eine Weile fest, als wuesste er nicht, wohin damit.)
antwort ende | (Weitergehen.) | moral +2; flug szene gut
knoten f4
text (Der Mann hoert auf zu reden. Das ist schlimmer als vorher.) "Danke fuer Ihre Mitarbeit", sagt die Streife und zahlt dir die Praemie bar aus.
antwort ende | (Das Geld zaehlen.) | flug szene schlecht
knoten f5
text (Er zaehlt. Man sieht, wie er zaehlt.) "Sie koennen gehen", sagt er zu niemand Bestimmtem.
antwort ende | (Weitergehen.)

dialog hs_raufbold
knoten start
zufall (Er stellt sich dir in den Weg. Hinter ihm sammelt ein Hafenarbeiter Schrauben vom Boden auf.) Schau an, noch einer. Du stehst auf meinem Hafen.
antwort r1 | [Zweikampf] Dann nimm ihn mir weg.
antwort r2 | [Ruhig] Er sammelt gerade deine Schrauben auf. Hilf ihm.
antwort r3 | [Zahlen] Was kostet es, auf deinem Hafen zu stehen? (60 Credits) | credits -60
antwort ende | (Um ihn herumgehen.)
knoten r1
text (Er grinst und zieht die Jacke aus. Jemand am Kiosk stellt die Musik leiser.) Endlich. Ich dachte schon, das wird ein langweiliger Abend.
antwort ende | (Haltung annehmen.) | flug szene duell
knoten r2
text (Er sieht den Mann an. Er sieht die Schrauben an.) ...Mein Vater hat auch hier gearbeitet. (Er geht in die Hocke. Er ist sehr ungeschickt mit kleinen Dingen.)
antwort ende | (Weitergehen.) | moral +4; flug szene gut
knoten r3
text (Er zaehlt nach und wirkt enttaeuscht.) Du hast es verstanden. (Der Hafenarbeiter sieht dich an und dann schnell weg.)
antwort ende | (Weitergehen.) | moral -2; flug szene schlecht
''')
# ---- Anrufe ----
A=d.append
A(ruf('werbung','Hatten SIE schon einmal ein stumpfes Vibromesser? (Er wartet. Das Laecheln ist aufgemalt.) Bitte sagen Sie jetzt: Ja, das kenne ich.','antwort w1 | Ja, das kenne ich.','antwort w2 | Woher hast du diese Frequenz?','antwort ende | (Auflegen.)','knoten w1','text (Eine sehr lange Pause.) Das hat noch nie jemand gesagt. Ich habe keinen Text fuer danach. Einen Moment. (Er blaettert.) Danke! Hier ist Ihr Gutschein.','antwort ende | Wofuer? | credits +25','knoten w2','text Sie haben sie auf einem Formular angegeben. Feld neun. (Er beugt sich vor.) Niemand liest Feld neun.','antwort ende | (Auflegen.)'))
A(ruf('falsch','Mutter? Bist du das? Das Bild ist so dunkel. (Die Gestalt kneift die Augen zusammen.) Mutter, hast du dir einen Waffenguertel gekauft?','antwort f1 | Falsch verbunden.','antwort f2 | Ja, mein Kind. Iss etwas Warmes. | moral +2','antwort ende | (Auflegen.)','knoten f1','text Oh. (Pause.) Wissen Sie, wie spaet es auf Alderaan ist? Nein? Ich auch nicht. Entschuldigung.','antwort ende | Schon gut.','knoten f2','text Mach ich. (Sehr lange nichts.) Du hast noch nie gesagt, dass du stolz auf mich bist.','antwort f3 | Ich bin stolz auf dich.','antwort ende | (Auflegen.)','knoten f3','text (Die Gestalt wischt sich ueber das Gesicht.) Sie sind gar nicht meine Mutter, oder. (Pause.) Danke trotzdem.','antwort ende | Gute Nacht. | moral +2; funk spaeter falsch2 4'))
A(ruf('falsch2','Ich bin es noch mal. Der mit der falschen Nummer. Ich habe sie erreicht. (Er laechelt schief.) Sie hat gesagt, ich soll etwas Warmes essen.','antwort ende | Siehst du. | moral +1; credits +50','antwort ende | Kennen wir uns?'))
A(ruf('umfrage','Auf einer Skala von eins bis sehr zufrieden: Wie zufrieden sind Sie mit der Galaxis?','antwort u1 | Eins.','antwort u1 | Sehr zufrieden.','antwort u2 | Wer will das wissen?','knoten u1','text Vielen Dank. (Er traegt etwas ein. Es ist laenger als Ihre Antwort.) Letzte Frage: Haben Sie die vorige Frage ehrlich beantwortet?','antwort ende | Ja. | credits +15','antwort ende | Nein. | credits +15','knoten u2','text Das steht in Frage zwoelf. (Er senkt die Stimme.) Niemand kommt bis Frage zwoelf.','antwort ende | (Auflegen.)'))
A(ruf('spieler','Hoer zu, hoer zu, hoer zu. Podrennen, dritte Startreihe, der Kleine mit den grossen Ohren. Leg 100 Credits, und morgen lachen wir beide.','antwort t1 | Gut. (100 Credits) | credits -100','antwort t2 | Und wenn er verliert?','antwort ende | Nein.','knoten t1','text Du wirst es nicht bereuen! (Das Bild wackelt.) Also, vielleicht. Es ist ja ein Rennen.','antwort ende | Tolo. | chance 45 credits +260','knoten t2','text (Er denkt zum ersten Mal darueber nach.) Dann lachen wir auch. Nur anders.','antwort t1 | Na gut. (100 Credits) | credits -100','antwort ende | Nein, Tolo.'))
A(ruf('haendler','Ich habe zu viel geladen und muss leichter werden, sonst komme ich nicht vom Boden weg. Medizin, Halbpreis. Ich brauche nur jemanden, der nicht fragt, wieso ich so schnell weg muss.','antwort h1 | Zwei Bacta, bitte. (120 Credits) | credits -120; item bacta 2','antwort h2 | Wieso musst du so schnell weg?','antwort ende | Kein Bedarf.','knoten h1','text Du bist ein Schatz. Die Kiste steht schon vor deiner Schleuse. (Hinter ihr klopft jemand.) Ich war nie hier!','antwort ende | Guten Flug.','knoten h2','text Hochzeit. (Pause.) Meine. (Es klopft wieder, sehr hoeflich.)','antwort h1 | Zwei Bacta. Und alles Gute. (120 Credits) | credits -120; item bacta 2','antwort ende | Alles Gute.'))
A(ruf('wetter','Dies ist eine Durchsage an alle Schiffe. Die Landegebuehr bleibt gleich. Das Wetter auch. Wir wollten uns nur einmal melden.','antwort ende | Danke, denke ich.','antwort w1 | Geht es Ihnen gut?','knoten w1','text (Das Bild flackert.) Es ist eine sehr ruhige Station. (Pause.) Ihre naechste Landung wird nicht berechnet. Bitte sagen Sie das niemandem.','antwort ende | Kein Wort. | credits +40; moral +1'))
A(ruf('jaeger1','Vossa hier. Kurz, ich zahle fuer jede Minute. Ein Kunde sucht jemanden, der lebend liefert. Ich habe gesagt, ich kenne einen. Ich habe gelogen, aber jetzt stimmt es hoffentlich.','antwort j1 | Wer ist das Ziel?','antwort j2 | Was zahlt er?','antwort fang | Hast du etwas Groesseres? | braucht quest rm_fang1 offen','antwort ende | Spaeter, Vossa.','knoten j1','text Steht am Brett in Jabbas Palast, wie immer. Nimm einen von den Lebendigen. Und lies die Akte, bevor du losgehst. Die Haelfte meiner Leute liest die Akte danach.','antwort ende | Ich lese sie. | credits +50','knoten j2','text Genug, dass ich selbst kurz ueberlegt habe. (Sie zeigt auf ihr Bein. Es ist aus Metall.) Nur kurz.','antwort j1 | Wer ist es?','antwort ende | Ich melde mich.','knoten fang','text (Sie sieht sich um, obwohl sie allein ist.) Sorrin Kesk. Neuntausend Credits, lebend. Fuer einen Buchhalter. Wer zahlt so viel fuer einen Buchhalter? Er soll auf Bespin sein. Sechs Leute sind schon unterwegs.','antwort ende | Dann bin ich der siebte. (Mission: Der grosse Fang) | mission fang1','antwort ende | Noch nicht.'))
A(ruf('jaeger2','Hier ist Vossa. Nicht dienstlich. (Sie dreht ein Glas.) Heute vor neun Jahren hat mich mein Partner sitzen lassen. Mit dem Bein in einer Falle. Ich trinke jedes Jahr auf ihn. Allein trinken ist traurig.','antwort v1 | (Dein Glas heben.) | moral +2','antwort v2 | Wo ist er jetzt?','antwort ende | Ich muss los.','knoten v1','text (Ihr trinkt. Es dauert eine Weile, bis jemand etwas sagt.) Er hat uebrigens die Falle selbst gebaut. Es war eine gute Falle. (Sie schickt dir etwas.) Fuer das naechste Glas.','antwort ende | Auf gute Fallen. | credits +150','knoten v2','text Er verkauft Suppe auf Corellia. Ich habe ihn gefunden, natuerlich. Ich habe eine Suppe gegessen und bin gegangen. (Pause.) Sie war gut.','antwort v1 | Dann auf die Suppe. | moral +2'))
A(ruf('imp1','Leutnant Orrik, Rechnungspruefung. Mir fehlt ein Panzer. Auf dem Papier. In der Halle fehlt keiner. Koennten Sie bestaetigen, dass Sie einen gesehen haben?','antwort i1 | Ich habe einen gesehen.','antwort i2 | Wie fehlt ein Panzer nur auf dem Papier?','antwort ende | Fragen Sie jemand anderen.','knoten i1','text (Er schliesst kurz die Augen.) Danke. Sie wissen nicht, was mit dem letzten Leutnant passiert ist, dem etwas gefehlt hat. (Pause.) Ich auch nicht. Das ist es ja.','antwort ende | Gern geschehen. | credits +120; ruf imperium +2','knoten i2','text Jemand hat eine Sieben geschrieben, die wie eine Eins aussieht. Jetzt haben wir sechs Panzer zu viel oder einen zu wenig. Beides ist strafbar.','antwort i1 | Ich habe einen gesehen.','antwort ende | Viel Glueck, Leutnant.'))
A(ruf('imp2','Hier ist Orrik. Nicht fuer das Protokoll. (Er hat keine Muetze auf.) Man hat mir eine Liste gegeben. Namen aus meinem Heimatdorf. Ich soll sie nur abzeichnen.','antwort o1 | Zeichnen Sie ab. Es ist Ihre Pflicht. | moral -4; ruf imperium +4','antwort o2 | Verlegen Sie die Liste. Papier geht verloren. | moral +5','antwort ende | Das will ich nicht hoeren.','knoten o1','text (Er nickt. Er setzt die Muetze wieder auf, sehr gerade.) Natuerlich. Ich wollte nur, dass es jemand sagt.','antwort ende | (Auflegen.)','knoten o2','text (Er sieht auf seinen Schreibtisch.) Es ist ein sehr unordentlicher Schreibtisch. (Man hoert Papier.) War schon immer so.','antwort ende | Schlimm, so was. | credits +100'))
A(ruf('reb1','Nachtwind. Wir haben zwanzig Sekunden, dann zieht die Peilung. Ein Konvoi faehrt heute ohne Eskorte. Wir haben niemanden. Du musst nichts tun. Wir wollten nur, dass es jemand weiss.','antwort r1 | Welche Route?','antwort ende | Verstanden. Raus aus der Leitung.','knoten r1','text Hydianischer Weg, dritter Punkt. (Etwas piept.) Wenn du etwas siehst: Wir haben Leute, die seit Tagen nichts gegessen haben. (Das Bild ist weg. Auf dem Konto liegt ein kleiner Betrag fuer Treibstoff.)','antwort ende | (Den Standort merken.) | credits +80; ruf rebellen +2'))
A(ruf('reb2','Nachtwind. Es geht um Teela. Sie kommt nicht zurueck. (Die Stimme bleibt ruhig. Das ist das Schlimmste daran.) Sie hat eine Pflanze hier. Weisst du zufaellig, wie oft man die giesst?','antwort p1 | Einmal die Woche. Nicht zu viel.','antwort p2 | Was ist passiert?','knoten p1','text Einmal die Woche. (Jemand schreibt es auf.) Gut. Dann machen wir das so. (Pause.) Wir machen das so.','antwort ende | Passt auf euch auf. | moral +2; ruf rebellen +3','knoten p2','text Sie hat die Tuer zugehalten. Vier sind durch. Es war eine sehr schwere Tuer.','antwort p1 | Die Pflanze: Einmal die Woche.'))
A(ruf('exil1','(Rauschen. Dann eine alte Stimme.) Wenn das hier jemand hoert: Ich sage nicht, wer ich bin, und du sagst nicht, wer du bist. Ich wollte nur kurz mit jemandem still sein.','antwort e1 | (Schweigen. Nicht auflegen.) | moral +4','antwort e2 | Wo bist du?','antwort ende | (Auflegen.)','knoten e1','text (Eine ganze Weile hoert ihr einander atmen. Irgendwo bei ihr tropft Wasser.) Danke. Das reicht wieder fuer ein paar Wochen.','antwort ende | Moege die Macht mit dir sein.','knoten e2','text Das fragt man nicht. Das solltest du wissen. (Pause, weicher.) Aber ich weiss, warum du fragst. Hier regnet es. Mehr sage ich nicht.','antwort e1 | (Schweigen. Nicht auflegen.) | moral +4','antwort ende | Pass auf dich auf.'))
A(ruf('orden1','Hier spricht das Tempelarchiv. Sie haben im dritten Umlauf ein Buch ausgeliehen: "Die Geduld". Es ist seit zwei Jahren ueberfaellig.','antwort a1 | Ich lese langsam.','antwort a2 | Ich habe es nie ausgeliehen.','antwort ende | Ich bringe es zurueck.','knoten a1','text (Ein langes Schweigen.) Das ist entweder sehr weise oder sehr frech. Ich vermerke: weise.','antwort ende | Danke, Meisterin. | moral +1; credits +30','knoten a2','text Dann hat es jemand auf Ihren Namen ausgeliehen. (Papier.) Die Handschrift ist gross und rund. Hatten Sie einmal einen sehr kleinen Mitbewohner?','antwort ende | ...Ja. | moral +2; funk spaeter orden2 5'))
A(ruf('orden2','Noch einmal das Archiv. Das Buch ist zurueck. Es lag auf der Treppe. Darin steckt ein getrocknetes Blatt und ein Zettel: "Hat mir geholfen. Tut mir leid." Soll ich den Zettel aufheben?','antwort ende | Lassen Sie ihn im Buch. Fuer den Naechsten. | moral +3','antwort ende | Schicken Sie ihn mir.'))
A(ruf('sith1','Herr. Verzeiht. In den unteren Raengen erzaehlt man sich, Ihr waert weich geworden. Ich habe selbstverstaendlich widersprochen. Zweimal.','antwort s1 | Wer sagt das?','antwort s2 | Gut. Sollen sie es glauben.','antwort ende | Stoer mich nicht noch einmal damit.','knoten s1','text (Er nennt drei Namen. Beim dritten zoegert er. Es ist sein eigener.) Ich dachte, Ihr solltet es von mir hoeren.','antwort ende | Ehrlichkeit. Wie ungewoehnlich. | moral -2; credits +150','antwort ende | (Schweigen, bis er verschwindet.) | moral -4; credits +200','knoten s2','text (Er braucht einen Moment.) Damit sie unvorsichtig werden. (Man hoert, wie er laechelt.) Ich werde sehr besorgt aussehen, Herr.','antwort ende | Tu das. | credits +120'))
A(ruf('inq1','Kommandantur Nur, Herr. Ein Haendler hat eine alte Frau gemeldet, die eine Kiste schweben liess. Oder eine Kiste mit Repulsor. Der Haendler ist sich nicht mehr sicher.','antwort n1 | Schickt niemanden. Ich pruefe es selbst.','antwort n2 | Schickt einen Trupp.','antwort n3 | Es war ein Repulsor.','knoten n1','text Sehr wohl. Der Haendler wollte eine Belohnung. Ich habe sie Ihnen gutgeschrieben. Er hat nicht widersprochen.','antwort ende | Natuerlich nicht. | credits +120','knoten n2','text Der Trupp ist unterwegs. (Pause.) Die Frau hat uebrigens gewunken, sagt der Haendler. Als wuerde sie jemanden kennen.','antwort ende | Weitermachen. | moral -4; ruf imperium +3','knoten n3','text Ein Repulsor. (Er schreibt es auf. Er klingt erleichtert und versucht, nicht so zu klingen.) Vermerkt, Herr.','antwort ende | Kein weiterer Vermerk. | moral +5'))
A(ruf('kus1','Hier TX-44. Statistische Anfrage: 61 Prozent unserer Einheiten rufen im Gefecht "Roger, Roger". Das kostet pro Monat vier Stunden. Soll ich es abschaffen?','antwort k1 | Abschaffen.','antwort k2 | Lass es ihnen.','antwort k3 | Nur noch ein "Roger".','knoten k1','text Bestaetigt. (Im Hintergrund wird es sehr still.) Hinweis: Die Einheiten marschieren jetzt nicht mehr im Takt. Ursache unbekannt.','antwort ende | Dann mach es rueckgaengig. | credits +80','antwort ende | Weitermachen.','knoten k2','text Begruendung? (Pause.) Eingabe leer. Ich trage ein: Moral. (Im Hintergrund, vielstimmig: "Roger, Roger!")','antwort ende | Genau das. | credits +100; moral +1','knoten k3','text Halbierung. Effizient. (Im Hintergrund: "Roger... ...") Sie warten auf das zweite.','antwort k2 | Na schoen. Lass es ihnen.','antwort ende | Sie gewoehnen sich.'))
A(ruf('geretteter','Hanno Brill! Der mit den Rueben! Ich habe doch gesagt, ich melde mich. (Hinter ihm steht eine Frau und winkt.) Wir haben geheiratet. Und die Ladung verkauft. Wir finden, ein Teil gehoert dir.','antwort g1 | Behaltet es. Fuer den Anfang. | moral +5','antwort ende | Das nehme ich gern. | credits +300','knoten g1','text (Die beiden sehen einander an.) Dann heisst das Schiff jetzt nach dir. Keine Widerrede. (Es ist ein sehr haessliches Schiff.)','antwort ende | Es ist wunderschoen.'))
A(ruf('gef_rache','Du erinnerst dich nicht an mich. Aber an ihn. Er sass in deinem Schiff, an der Wand. Du hast ihn verkauft. (Eine Pause.) Ich habe lange ueberlegt, was ich sage. Jetzt weiss ich nichts mehr.','antwort r1 | Es war mein Beruf.','antwort r2 | Es tut mir leid. | moral +2','antwort r3 | Was willst du? (Entschaedigung, 250 Credits) | credits -250','knoten r1','text Ja. (Er nickt.) Und das hier ist meiner. Dreh dich um.','antwort ende | (Umdrehen.) | gefangener rache','knoten r2','text (Lange nichts.) Er hat mir Kochen beigebracht. (Das Bild geht aus. Niemand kommt.)','antwort ende | (Stehen bleiben.)','knoten r3','text Geld. (Er nimmt es. Man sieht, dass er es braucht und dass er sich dafuer hasst.) Ruf mich nie an.','antwort ende | (Auflegen.)'))
A(ruf('gef_dank','Sie haben mich laufen lassen. Ich habe seitdem dreimal versucht, wieder jemanden zu ueberfallen. Es geht nicht mehr. Ich sehe immer Ihr Gesicht. Das ist geschaeftsschaedigend.','antwort d1 | Und was machst du jetzt?','antwort ende | Du schuldest mir etwas. | credits +120','knoten d1','text Ich trage Kisten. Ehrlich. Es ist furchtbar. (Pause.) Ich schlafe durch. Hier, das ist mein erster Lohn. Die Haelfte.','antwort ende | Behalt ihn. | moral +3','antwort ende | Danke. | credits +90'))
A(ruf('spitzel','Hier ist... Rodrigo. (Er fluestert, obwohl es nicht noetig waere.) Ich sitze unter einem Tisch. Ueber mir reden zwei von einer Lieferung, die niemand abholt. Ich habe den Schluessel zum Fach.','antwort s1 | Hol sie.','antwort s2 | Zu riskant. Bleib unten.','antwort s3 | Du bist fertig, Rodrigo. Geh nach Hause. | moral +5; wert gef_spitzel =0','knoten s1','text (Rascheln. Etwas faellt um. Sehr schnelle Schritte.) Hab sie! Hab sie! Ich schicke dir deinen Teil! (Mehr Schritte.) Die sind schnell!','antwort ende | Lauf. | chance 80 credits +260','knoten s2','text (Er atmet aus.) Hier unten klebt ein Kaugummi. Der ist aelter als ich. (Pause.) Danke. Ich hoere weiter zu.','antwort ende | Gute Arbeit. | moral +1; credits +60','knoten s3','text Nach Hause. (Er sagt es, als muesste er nachsehen, was das Wort heisst.) Darf ich den Namen behalten?','antwort ende | Er steht dir.'))
A(ruf('unschuldig','Sie haben ihn! Meinen Chef! Er hatte die Buecher sogar noch dabei. Der Steckbrief ist weg. (Er haelt sein eigenes Bild hoch.) Ich habe mir eins davon aufgehoben. Ich sehe darauf so gefaehrlich aus.','antwort ende | Du bist es nur auf Papier. | moral +2; credits +250','antwort ende | Freut mich. | credits +250'))
A(ruf('kg_jaeger','Guten Tag. Es geht um ein Kopfgeld von $kopfgeld Credits. Auf Sie. Ich stehe schon in der Naehe, aber ich rufe immer erst an. Meine Mutter hat mich gut erzogen.','antwort k1 | [Zahlen] Was kostet es, dass Sie wieder gehen? ($kg_preis Credits)  | braucht gefangener jaegergeld; gefangener jaeger zahlen','antwort k2 | [Drohen] Fragen Sie nach, wer es zuletzt versucht hat. | gefangener jaeger drohen','antwort k3 | [Luegen] Sie suchen den Mann auf der Etage darunter. | gefangener jaeger luegen','antwort ende | [Kaempfen] Dann kommen Sie rauf.','knoten k1','text Angenehm. Fuer heute. Das Kopfgeld bleibt natuerlich bestehen, ich bin nur einer von vielen. Loeschen kann es Jabbas Vermittler.','antwort ende | Gruessen Sie Ihre Mutter.','knoten k2','text (Man hoert ihn blaettern. Er sucht wirklich nach.) Hm. (Mehr Blaettern.)','antwort ende | (Warten.)','knoten k3','text Etage darunter. (Er schreibt es auf.) Danke. Es gibt noch hoefliche Leute.','antwort ende | (Sehr leise auflegen.)'))
# ---- Flug ----
A(ruf('rb_kontrolle','Hier ist die Eiserne Ordnung. Sie wurden aus dem Hyperraum geholt. Maschinen aus, Schleuse frei. Haben Sie etwas zu verbergen, sagen Sie es jetzt, dann geht es schneller.','antwort k1 | Kommen Sie an Bord. | flug anbord','antwort k2 | [Rang] Hier fliegt das Inquisitorium. | braucht fraktion inquisitor; flug frei','antwort k2 | [Kennung] Dienstkennung Aurek-Neun. | braucht fraktion imperium; flug frei','antwort k3 | [Luegen] Wir haben Dunkelfieber an Bord. Zwei Tote.','antwort ende | [Durchbrechen] Alle Mann festhalten! | flug entern gesetz','knoten k1','text Wir docken an. Bleiben Sie, wo man Sie sehen kann.','antwort ende | (Warten.)','knoten k2','text Verstanden. (Die Stimme ist sofort zwei Schritte weiter weg.) Traktorstrahl aus. Verzeihen Sie die Stoerung.','antwort ende | (Auflegen.)','knoten k3','text Dunkelfieber. (Pause. Man hoert, wie jemand auf der Bruecke fragt, ob das durch Funk geht.) Haben Sie die Meldung ausgefuellt?','antwort k4 | In dreifacher Ausfuehrung. Ich bringe sie Ihnen rueber.','antwort k1 | Nein. | flug anbord','knoten k4','text NEIN. Nein. Bleiben Sie, wo Sie sind. Weiterfliegen. Schnell. (Der Strahl laesst los, als haette er sich verbrannt.)','antwort ende | (Husten.) | flug frei'))
A(ruf('rb_kontrolle_rep','Fregatte Klare Sicht an Frachter. Hier spricht Commander Rune. Routine, Kapitaen. Meine Maenner sind seit neunzehn Tagen hier draussen. Sie freuen sich ueber jeden, der nicht schiesst.','antwort k1 | Kommt an Bord. Es gibt Kaf. | flug anbord','antwort k2 | [Orden] Ein Jedi ist an Bord, Commander. | braucht fraktion orden; flug frei','antwort k3 | [Tauschen] Wir haben frisches Obst. Und es eilig. (40 Credits) | credits -40; flug frei','antwort ende | [Durchbrechen] | flug entern gesetz','knoten k1','text Echter Kaf? (Er dreht sich um.) Drei Freiwillige! (Man hoert sehr viele Stiefel.) ...DREI, habe ich gesagt.','antwort ende | (Kaf aufsetzen.)','knoten k2','text Verstanden, General. (Man hoert, wie er lauter wird, fuer die anderen.) Weiterfliegen! Und die Macht mit Ihnen, Sir.','antwort ende | Und mit euch.','knoten k3','text Obst. (Sehr lange nichts.) Kapitaen, wir haben Sie nie gesehen. Aber wir werden von Ihnen erzaehlen.','antwort ende | Guten Appetit.'))
A(ruf('rb_notruf','Hier Kleine Hoffnung! Wir verlieren Luft! (Rauschen.) Zwei Schiffe sind schon vorbei. Die haben gewunken. Bitte, wir koennen nicht zurueckwinken, wir haben das Licht ausgemacht!','antwort n1 | Haltet durch. Wir docken an. | flug helfen','antwort n2 | Woher weiss ich, dass das keine Falle ist?','antwort ende | (Weiterfliegen.) | moral -3; flug weiter','knoten n1','text Danke. Danke! (Die Verbindung bricht ab.)','antwort ende | (Zur Schleuse.)','knoten n2','text (Pause.) Das wissen Sie nicht. (Noch eine Pause.) Ich wuerde es mich auch fragen.','antwort n1 | Haltet durch. Wir docken an. | flug helfen','antwort ende | (Weiterfliegen.) | moral -3; flug weiter'))
A(ruf('rb_schmuggler','Kein Name, keine Fragen. Ich habe Medizin, die niemand vermisst, und einen Bauch, der etwas vermisst. Tauschen wir? Oder zahlst du?','antwort s1 | Zwei Bacta. (90 Credits) | credits -90; item bacta 2','antwort s2 | Ich habe Spice. | braucht reise spice','antwort s3 | [Essen] Komm laengsseits. Hier wird gerade gekocht. | moral +2','antwort ende | Kein Interesse. | flug weiter','knoten s1','text Schoen, mit Leuten zu handeln, die nicht handeln. (Etwas Schweres rollt durch die Schleuse.) Und, falls dich jemand fragt: Ich war rot. Mein Schiff ist blau.','antwort ende | Rot. Verstanden. | flug weiter','knoten s2','text (Er pfeift.) Dann bist du schlimmer als ich. 180 fuer eine Einheit, und ich vergesse sogar mein eigenes Gesicht.','antwort s4 | Abgemacht. | nimm Spice 1; credits +180; moral -2','antwort ende | Doch nicht. | flug weiter','knoten s4','text Eine Freude. (Er zaehlt laut und verzaehlt sich zu deinen Gunsten.)','antwort ende | (Nichts sagen.) | flug weiter','knoten s3','text (Zum ersten Mal hoert man, dass er jung ist.) Echt gekocht? (Zehn Minuten spaeter sitzt er in deiner Lounge und sagt kein Wort, bis der Teller leer ist. Er laesst eine Kiste da.)','antwort ende | Flieg vorsichtig. | item bacta 2; flug weiter'))
A(ruf('rb_leg_hondo','Mein Freund! Du erinnerst dich nicht an mich, aber ICH erinnere mich an dein SCHIFF! Hondo Ohnaka! Ich war mal drin. Als du nicht drin warst. Schoene Polster!','antwort h1 | Was hast du mitgenommen?','antwort h2 | Was willst du, Hondo?','antwort ende | (Auflegen. Tuer pruefen.) | flug weiter','knoten h1','text Mitgenommen! (Er haelt sich das Herz.) GELIEHEN! Und weil ich ein Ehrenmann bin, gebe ich heute die Haelfte zurueck. Die andere Haelfte ist eine lange Geschichte und hat Beine.','antwort ende | Danke, Hondo. | credits +200; flug weiter','knoten h2','text Gesellschaft! Alle fliegen immer weg, wenn ich komme. (Einen Moment lang ist er fast ernst.) Sogar meine Mutter. Sie ist sehr schnell. Ich bewundere sie.','antwort h1 | Was hast du damals mitgenommen?','antwort ende | Flieg vorsichtig. | moral +1; flug weiter'))
A(ruf('rb_leg_lando','(Ein Umhang, ein Laecheln, sehr gute Beleuchtung.) Verzeihung, ich spiele seit zwei Tagen gegen einen Droiden, und er beschuldigt mich zu betruegen. Ich brauche einen neutralen Dritten. Mitspielen kostet hundert.','antwort l1 | Eine Runde. (100 Credits) | credits -100','antwort l2 | Hast du betrogen?','antwort ende | Ich spiele nicht mit Leuten, die so gut angezogen sind. | flug weiter','knoten l1','text (Er sieht auf seine Karten und verliert keine Miene.) Interessant.','antwort l3 | (Aufdecken.) | chance 50 credits +250','knoten l2','text (Er legt eine Hand auf die Brust.) Mein Freund. (Pause.) Nur in den ersten beiden Tagen.','antwort l1 | Eine Runde. (100 Credits) | credits -100','antwort ende | Der Droide hat recht. | flug weiter','knoten l3','text Man gewinnt, man verliert, und man sieht dabei gut aus. (Hinter ihm sagt eine Blechstimme sehr deutlich ein Wort, das nicht in Woerterbuechern steht.)','antwort ende | Gute Reise, Calrissian. | flug weiter'))
A(ruf('rb_leg_geist','(Ein Astromech, orange und schlecht gelaunt. Er macht ein langes, beleidigendes Geraeusch. Dann noch eins.) Wup. WUP wup.','antwort c1 | R5, was sagt er?','antwort ende | (Auflegen.) | flug weiter','knoten c1','text (R5 uebersetzt nicht. R5 dreht sich weg. Dann piepst R5 etwas zurueck, das eindeutig schlimmer war. Am anderen Ende: Stille. Dann etwas, das ein Lachen sein koennte.)','antwort ende | (R5 mit neuem Respekt ansehen.) | credits +60; flug weiter'))

# ---- Legenden ----
leg={
'cadbane':('Du stehst in meinem Licht, Kleiner. (Der Hut hebt sich einen Finger breit.) Ich nehme fuer gewoehnlich Geld, bevor ich jemanden erschiesse.','Heute ohne Vertrag? Dann ist es ein Hobby. (Er stellt das Glas weg, ohne hinzusehen.) Hobbys sind teuer.','(Der Hut liegt drei Schritte weiter.) Heb ihn auf. (Pause.) Bitte. (Er setzt ihn auf und ist sofort wieder er selbst.) Nimm das hier. Und erzaehl es falsch.'),
'bossk':('(Er riecht an dir. Lange.) Kein Wookiee. Schade. Du riechst nach jemandem, der gleich etwas Dummes sagt.','Hssss. Endlich. Ich verliere sonst den Appetit, wenn sie rennen.','(Er spuckt einen Zahn aus und betrachtet ihn.) Waechst nach. Dein Ruf nicht. Behalt den Zahn.'),
'embo':('(Er sagt drei Woerter in seiner Sprache. Der Anooba neben ihm gaehnt.) R5 uebersetzt: "Er fragt, ob du den Hund streicheln willst, bevor es ernst wird."','(Er nimmt den Hut ab. Das ist keine Hoeflichkeit.) "Dann los", heisst das wohl.','(Er kniet, und der Anooba legt ihm den Kopf aufs Knie. Embo gibt dir eine Schnalle vom Hut. Ein Wort dazu.) R5 uebersetzt: "Sauber."'),
'durge':('Zweitausend Jahre, und immer noch stellt sich einer hin und fragt, ob ich Zeit habe. Ich habe nur Zeit.','Triff das Herz. Es ist links. Oder rechts. Es wandert.','(Er setzt sich den Arm wieder an und dreht ihn, bis es klickt.) Das hat gekitzelt. In dreihundert Jahren erinnere ich mich an dich. Hier, damit du dich auch erinnerst.'),
'greedo':('Oona goota... (Er hat die Hand schon unter dem Tisch. Man hoert sie zittern.) R5 uebersetzt: "Er sagt, er ist beruehmt."','(Er zaehlt leise bis drei. Bei zwei ist er schon nervoes.)','(Er sieht seine Waffe an, als haette sie ihn verraten.) R5 uebersetzt: "Er fragt, ob du sagen kannst, dass er zuerst gezogen hat."'),
'fennec':('Du kommst von vorne. Entweder bist du mutig oder du hast mich nicht gesehen, als ich dich vor zehn Minuten im Visier hatte.','Auf kurze Entfernung also. (Sie legt das Gewehr hin, fast zaertlich.) Ist lange her.','Gut. (Sie reibt sich die Schulter.) Kein Triumph, keine Rede. Du faengst an, mir zu gefallen. Das hier hat mir Glueck gebracht. Bis eben.'),
'krrsantan':('(Ein tiefes Grollen. Die Glaeser im Regal antworten.) R5 uebersetzt: "Er fragt, ob du die Tuer ersetzen willst oder ihn."','(Er zieht die Schlagringe an, einen nach dem anderen, mit grosser Sorgfalt.)','(Er liegt, lacht, und dein ganzer Brustkorb vibriert mit.) R5 uebersetzt: "Er sagt, du darfst die Tuer bezahlen." Er drueckt dir etwas in die Hand. Sehr fest.'),
}
for k,(a,b,c) in leg.items():
    d.append(f'''dialog figur leg_{k}
knoten start
text {a}
antwort kampf | [Herausfordern] Ich will sehen, ob die Geschichten stimmen. | braucht nicht funk kniet
antwort ende | (Hoeflich weitergehen.) | braucht nicht funk kniet
antwort kniet | (Ihm in die Augen sehen.) | braucht funk kniet
knoten kampf
text {b}
antwort ende | (Haltung annehmen.) | funk duell
knoten kniet
text {c}
antwort ende | (Verbeugen.) | credits +500; moral +2; ruf hutten +5
antwort ende | (Die Trophaee einstecken und gehen.) | credits +500
''')

# ---- Mission: Der grosse Fang ----
d.append('''dialog figur f_kesk
knoten start
text (Sorrin Kesk rueckt seine Brille gerade.) Einen Moment, ich zaehle.
antwort ende | (Warten.)
knoten ziel1
text Sie sind der Siebte. Setzen Sie sich, der Stuhl ist sauber. (Vor ihm liegt eine Akte. Seine eigene.) Neuntausend Credits, lebend. Finden Sie den Preis angemessen? Ich habe lange darueber nachgedacht.
antwort k1 | DU hast darueber nachgedacht?
antwort k2 | Haende auf den Tisch.
antwort k3 | (Auf die Unterschrift des Auftraggebers sehen.) | braucht wert fang_wissen 1
knoten k1
text Natuerlich. Bei siebentausend kommen Anfaenger. Bei zwoelftausend kommt Boba Fett, und der redet nicht. Bei neun kommen Leute, die ein gutes Schiff haben und eine Akte lesen koennen. (Er sieht dich an.) Haben Sie sie gelesen?
antwort k4 | Du hast das Kopfgeld auf dich selbst ausgesetzt.
antwort k2 | Es reicht. Haende auf den Tisch.
knoten k2
text (Er legt sie hin. Tinte an drei Fingern.) Gern. Aber dann hoeren Sie die da draussen zuerst. (Schritte. Jemand laedt durch.) Das ist die Sechste. Sie liest nie die Akte.
antwort ende | (Zur Tuer drehen.) | quest rm_fang1 2
knoten k3
text (Zum ersten Mal wirkt er verlegen.) Ich hatte gehofft, es merkt niemand. Und ich hatte gehofft, dass es jemand merkt. Beides. Schreiben Sie das ruhig auf.
antwort k4 | Du hast das Kopfgeld auf dich selbst ausgesetzt. | wert fang_klug =1
knoten k4
text Ich fuehre seit elf Jahren die Buecher der Hutten. Ich weiss, wo jedes Schiff ist. Und jedes Grab. Man kuendigt dort nicht. Also dachte ich: Wer bringt einen Mann sicher durch drei Sektoren? Jemand, der fuer ihn bezahlt wird. (Schritte draussen.) Oh. Das ist zu frueh.
antwort ende | (Zur Tuer drehen.) | quest rm_fang1 2
knoten ziel5
text (Er kommt hinter dem Tisch hervor. Die Akte haelt er vor sich wie einen Schild.) Zwei Loecher in meinem Stuhl. (Er zaehlt trotzdem noch mal nach.) Sie haben jetzt drei Moeglichkeiten. Ich habe sie auf Seite vier aufgelistet.
antwort e1 | [Seite vier] Lies vor.
antwort e2 | [Mitnehmen] Du sitzt vorne, an der Wand. Der Rest findet sich.
knoten e1
text Eins: Sie liefern mich an die Hutten. Zwoelftausend, und sie fragen nicht. Zwei: Sie bringen mich weg, und ich zahle Ihnen meine neun. Drei: Sie behalten mich eine Weile, und ich mache Ihre Buecher. (Er sieht auf.) Bei drei ist mir der Bleistift abgebrochen.
antwort e2 | Erst aufs Schiff. Entscheiden kann ich dort.
antwort e3 | [Geschaeft] Zwei. Neuntausend waren ausgemacht. | wert fang_preis =1
knoten e3
text Es sind, streng genommen, noch zwoelfhundert. Ich hatte Unkosten. (Er zeigt auf den Stuhl.) Sechs Jaeger mit Fruehstueck.
antwort ende | (Seufzen.) Mitkommen. | gefangener figur 600; wert fang_ende =2; quest rm_fang1 6
knoten e2
text Vorne an der Wand. (Er nickt, als waere das ein Hotelzimmer.) Mit dem Ruecken zur Wand schlafe ich ohnehin am besten.
antwort ende | Laufen. | gefangener figur 600; wert fang_ende =1; quest rm_fang1 6

dialog figur f_dura
knoten start
text (Dura Vesk wischt sich Blut von der Lippe.) Wenn du etwas sagen willst, sag es schnell.
antwort ende | (Gehen.)
knoten ziel2
text (Sie steht in der Tuer, Blaster tief, voellig entspannt.) Hallo, Siebter. Ich bin Dura. Neuntausend geteilt durch zwei ist mir zu viel Rechnen. Geh zur Seite, und du darfst erzaehlen, du haettest dich gewehrt.
antwort d1 | [Akte] Lies Seite eins. Unten. Die Unterschrift.
antwort d2 | [Geld] 300 fuer den Weg hierher. | credits -300; wert fang_dura =2
antwort d3 | [Kaempfen] Ich erzaehle lieber, wie es wirklich war.
knoten d1
text (Sie liest. Ihre Lippen bewegen sich dabei.) ...Er hat SICH SELBST... (Sie laesst die Akte sinken.) Ich habe zwei Wochen in einem Lueftungsschacht gelegen. (Pause.) Nein. Weisst du was, nein. Irgendjemand bekommt jetzt eine Ohrfeige.
antwort d3 | Dann fang mit mir an. | wert fang_dura =1
antwort d2 | [Geld] 300 fuer die zwei Wochen. | credits -300; wert fang_dura =2
knoten d2
text (Sie zaehlt.) Hundertfuenfzig pro Woche. Ich habe schon fuer weniger gelegen. (Sie steckt den Blaster ein.) Sag ihm, das naechste Mal soll er einfach jemanden FRAGEN.
antwort ende | Ich richte es aus. | quest rm_fang1 5
knoten d3
text (Sie legt die Jacke ueber einen Stuhl, sehr sorgfaeltig.) Die war teuer.
antwort ende | (Kaempfen.) | quest rm_fang1 3; duellmit f_dura 900 24 4 102
knoten ziel3
text (Greift an!)
antwort ende | (Kaempfen.) | duellmit f_dura 900 24 4 102
knoten ziel4
text (Sie sitzt am Boden und lacht, vorsichtig, weil es wehtut.) Gut. Der Siebte. Ich merke mir Sieben. Und jetzt? Es gibt auch auf mich eine Akte. Eine kleine.
antwort d4 | [Hand reichen] Steh auf. Ich gebe einen aus. | moral +4; wert fang_dura =3
antwort d5 | [Gehen lassen] Verschwinde, bevor der Achte kommt. | moral +1
knoten d4
text (Sie nimmt die Hand, erst nach einem Moment.) Auf wessen Rechnung? (Aus dem Nebenraum, sehr leise: "Auf meine.") ...Der hoert ja alles mit.
antwort ende | (Zurueck zu Kesk.) | quest rm_fang1 5
knoten d5
text Der Achte. (Sie schuettelt den Kopf.) Der Achte sitzt unten an der Bar. Er hat die Akte gelesen und beschlossen, dass ihm das zu bloed ist. Kluger Mann.
antwort ende | (Zurueck zu Kesk.) | quest rm_fang1 5
''')
quest='''# v2.66 Der grosse Fang (Kopfgeldjaeger). Satz: Der teuerste Kopf des Sektors hat das Kopfgeld selbst bezahlt, weil man in diesem Geschaeft nicht kuendigt.
# Dialoge: dialoge_dienste.txt (f_kesk, f_dura), Szenen: szenen.txt (sz_fang1...). Am Ende sitzt Kesk als Gefangener im Schiff (g_openworld_beute.inc).

quest rm_fang1
titel Der grosse Fang
mission fang1 ffa_bespin_city
missionsaera eigene
figur f_kesk ow_z_beamter_m2|Merchant|civilian_m|human_merc ffa_bespin_city wache keine ab 1 bis 5 einzig heisst Sorrin Kesk
figur f_dura ow_z_schmugglerin_f1|human_merc_key|human_merc ffa_bespin_city wache keine ab 2 bis 4 einzig nahe f_kesk heisst Kopfgeldjaegerin Dura Vesk
szene 1 sz_fang1_intro ffa_bespin_city
ziel 1 rede f_kesk | Bespin: Finde Sorrin Kesk, bevor es die anderen sechs tun. Lies unterwegs, was herumliegt.
einsatz 1 f_kesk human_merc|Rodian|Trandoshan bande
station 1 zeuge | Der Wirt hat sechs Jaegern dieselbe Frage beantwortet. Alle sechs bekamen ein Fruehstueck. Kesk hat vorab bezahlt. #Merchant|Rodian
station 1 spur | Ein Pfeil aus Kreide. Klein, ordentlich, mit Lineal gezogen. Er zeigt weiter nach hinten.
station 1 terminal | Der Steckbrief von Kesk. Auftraggeber, Zeuge und Gesuchter haben dieselbe runde Handschrift. @sz_fang1_akte
station 1 kampf | Nummer vier und fuenf haben sich gegenseitig gefunden. Jetzt finden sie dich.
station 1 patrouille | Noch zwei, die suchen. Der eine liest dem anderen die Akte vor, sehr langsam.
station 1 ziel | @sz_fang1_ziel
ziel 2 rede f_dura | Die Sechste steht in der Tuer. Sprich mit Dura Vesk.
ziel 3 kampf f_dura | Besiege Dura Vesk.
ziel 4 rede f_dura | Dura Vesk hat genug. Sprich mit ihr.
ziel 5 rede f_kesk | Kesk hat mitgezaehlt. Sprich mit ihm.
szene 6 sz_fang1_epilog ffa_bespin_city
ziel 6 text | Bring ihn zum Schiff.
ende hell | Kesk ist gefasst, sozusagen. Er kommt freiwillig mit und hat an Bord schon einen Lieblingsplatz. Was aus ihm wird, entscheidest du dort. | credits +900; moral +2; item bacta 1; funk tat fang
ende neutral | Kesk hat bezahlt, was er noch hatte, mit Quittung. Er sitzt in deinem Schiff und fragt, ob die Reise steuerlich absetzbar ist. | credits +1200; funk tat fang
'''
open(P('quests_fang.txt'),'w').write(quest)
szenen='''
# ===== v2.66 Der grosse Fang =====
szene sz_fang1_intro
blende schwarz 0.5
kamera spieler hoch
blende auf 1.5
sag spieler als Vossa (Komm) | Sorrin Kesk. Buchhalter. Neuntausend Credits, lebend. Sechs sind vor dir da. Zwei davon kenne ich, die sind gut. Vier kenne ich auch.
kamera spieler nah
sag spieler als Du | Ein Buchhalter, der neuntausend wert ist, hat sich entweder schlimm verrechnet. Oder genau richtig.
kamera spieler fahrt 4
titel ^3DER GROSSE FANG:^7 Finde Sorrin Kesk in der Wolkenstadt.
ende

szene sz_fang1_akte
wann start
kamera spieler nah
sag spieler als Du | Auftraggeber: S. Kesk. Zeuge: S. Kesk. Gesucht: S. Kesk. (Pause.) Die Bankverbindung stimmt sogar.
befehl wert fang_wissen =1
ende

szene sz_fang1_ziel
blende schwarz 0.4
kamera f_kesk totale
blende auf 0.8
sag f_kesk als Sorrin Kesk | Sieben. (Er macht einen Strich in ein kleines Heft.) Drei Minuten frueher als geschaetzt. Das ist gut. Das ist sogar sehr gut.
ende

szene sz_fang1_epilog
blende schwarz 0.6
kamera f_kesk nah
blende auf 1
nur wert fang_dura 3 | sag spieler als Dura Vesk | Und wer zahlt jetzt die Getraenke? (Pause.) Er hat schon gezahlt. Natuerlich hat er schon gezahlt.
sag f_kesk als Sorrin Kesk | Elf Jahre, und ich habe nie aus einem Fenster gesehen, das nicht vergittert war. (Er sieht hinaus.) Schreiben Sie bitte auf: Wolken. Viele.
kamera spieler hoch
sag spieler als Vossa (Komm) | Und? Hast du ihn?
nur wert fang_ende 1 | sag spieler als Du | Er hat mich, Vossa. Ich erklaere es dir bei einem Glas.
nur wert fang_ende 2 | sag spieler als Du | Ich habe eine Quittung.
kamera spieler fahrt 4
blende schwarz 2
nur wert fang_ende 1 | befehl quest rm_fang1 ende hell
nur wert fang_ende 2 | befehl quest rm_fang1 ende neutral
blende auf 1
ende
'''
def anhang(datei,marke,text):
    s=open(P(datei),encoding='latin-1').read(); i=s.find(marke)
    if i>=0: s=s[:i].rstrip()+'\n'
    open(P(datei),'w',encoding='latin-1').write(s.rstrip()+'\n\n'+marke+'\n'+text.strip()+'\n')
anhang('szenen.txt','# ===== v2.66 Der grosse Fang =====',szenen.split('=====\n',1)[1])
crew='''bx flug | Hyperraum. Eintrag: Keine Aussicht. Zusatz: trotzdem hingesehen.
bx flug | Ich habe die Reisezeit geschaetzt. Ich habe mich um eine Sekunde geirrt. Bitte sagen Sie es niemandem.
jarek flug | Ruhig hier. (Pause.) Ich hasse ruhig.
jarek flug | Mein alter Herr sagte immer: Wer im Hyperraum pfeift, bekommt Besuch. Also hoert auf zu pfeifen.
schuss flug | Frueher waren wir zu vierzigst in so einem Raum. Man gewoehnt sich nie an die Stille.
schuss flug | Ich habe die Koje neu bezogen. Alle Kojen. Mir war langweilig.
zamba flug | Wer spielt? Niemand? Ich spiele gegen mich. Ich betruege, passt auf mich auf!
zamba flug | Einmal bin ich im Hyperraum ausgestiegen. Nein. Aber es ist eine gute Geschichte, oder?'''
anhang('crew.txt','# v2.66: im Hyperraum, wenn nichts passiert',crew)
x='\n'.join(d)+'\n'
assert x.isascii(), [c for c in x if ord(c)>127][:5]
s=open(P('dialoge_dienste.txt')).read(); i=s.find(MARKE); s=s[:i].rstrip()+'\n' if i>=0 else s.rstrip()+'\n'
a='einfuegen holo_droide start antwort kk1 | [Nachrichten] | braucht aera klonkriege\neinfuegen holo_droide start antwort im1 | [Nachrichten] | braucht nicht aera klonkriege\n'
if a in s:
    s=s.replace(a,'einfuegen holo_droide start antwort m_funk | [Funk und Nachrichten]\neinfuegen holo_droide start antwort m_gefangener | [Gefangener: $gef_name] | braucht gefangener da\n')
    b='einfuegen holo_droide start text $holostand\n'
    s=s.replace(b,b+'einfuegen holo_droide start antwort ende | [Landen: $rb_ziel] | braucht reise landen; flug landen\neinfuegen holo_droide start antwort ende | [Zur Faehre, noch $rb_rest Sekunden] | braucht reise faehre; flug faehre\n',1)
    b='einfuegen holo_droide start antwort m_klinik | Krankenstation\n'
    s=s.replace(b,'einfuegen holo_droide start antwort m_flug | Reisen: Flug mit Ereignissen\n'+b,1)
    b='einfuegen holo_droide start knoten m_klinik\n'
    s=s.replace(b,'einfuegen holo_droide start knoten m_flug\neinfuegen holo_droide start text Soll dein Schiff unterwegs manchmal aufgehalten werden?\neinfuegen holo_droide start antwort ende | Ja, mit Flug und Ereignissen | reisen an\neinfuegen holo_droide start antwort ende | Nein, reisen wie frueher | reisen aus\neinfuegen holo_droide start antwort m_werk | Zurueck.\n'+b,1)
    b='einfuegen holo_droide start antwort crewspur | [Crew] Wer koennte mitfliegen?\n'
    s=s.replace(b,'einfuegen holo_droide start antwort ende | Der grosse Fang (Mission, Bespin) | braucht fraktion jaeger; braucht quest rm_fang1 offen; mission fang1\n'+b,1)
assert 'm_funk | [Funk' in s
open(P('dialoge_dienste.txt'),'w').write(s.rstrip()+'\n\n'+x)
print(len(d),'Bloecke',len(x),'Zeichen')
