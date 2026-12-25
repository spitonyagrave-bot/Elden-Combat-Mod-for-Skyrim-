h='einfuegen holo_droide start '
o=[]
def k(n,t,*a):
    o.append(h+'knoten '+n); o.append(h+'text '+t); o.extend(h+'antwort '+x for x in a)
k('clan','$ga_stand',
 'clteilen | [Beute teilen] $ga_beute Credits liegen auf dem Tisch. | braucht clan beute; braucht clan frei',
 'clrinne | [Die Rinne] Ware fahren. Einmal am Tag. | braucht clan rinne; braucht quest rm_clan2 fertig',
 'clviertel | [Die vier Viertel] Schuetzen, abkassieren oder in Ruhe lassen',
 'clleute | [Leute] Wer kommt mit, wer bleibt daheim?',
 'clbau | [Ausbau] Die Halle einrichten. Kasse: $ga_kasse | braucht clan halle',
 'ende | [Ruestkammer] Helm, Brust, Arme, Anzug | braucht clan halle; clan ruestung du',
 'clname | [Name und Zeichen] Wie man euch unten nennt',
 'clkreis | [Der Kreis] Heute hat jemand Lust auf blaue Flecken. | braucht clan kreis',
 'dienst | Zurueck.')
k('clteilen','(Der Clan steht um den Tisch. Niemand sieht das Geld an. Alle wissen genau, wie viel es ist.) $ga_beute Credits.',
 'cltext | [Alte Lehre] Alles in die Esse. Aus Geld wird Stahl. | clan teilen 1',
 'cltext | [Credits] Auszahlen, Kopf fuer Kopf. | clan teilen 2',
 'cltext | [Strasse] Es geht an die Leute hier unten. | clan teilen 3',
 'cltext | [Halb und halb] Stahl und Credits. | clan teilen 4',
 'cltext | [Behalten] Das ist meins. | clan teilen 5; moral -2',
 'clan | Spaeter.')
k('cltext','$ga_text','clan | (Weiter.)')
k('clrinne','(Nixa hat die Karte auf eine Serviette gemalt. Es ist die beste Karte von Level 1313.) Was faehrst du?',
 'clweg | Bacta, am Zoll vorbei. Wenig Geld, viel Dank. | clan ware 1',
 'clweg | Gewuerz. Gutes Geld, schlechtes Gewissen. | clan ware 2',
 'clweg | Waffen. Viel Geld. Der Scanner sieht sie schon von Weitem. | clan ware 3',
 'clan | Heute nicht.')
k('clweg','Und welchen Weg?',
 'ende | [Ufer] Zwei Streifen mit Scannern, dafuer Frachter, in deren Laerm man verschwindet. | clan rinne 1',
 'ende | [Neonstrasse] Eng und voll. Wer sich duckt, wird schlechter gesehen. | clan rinne 2',
 'ende | [Tunnel] Keine Polizei. Dafuer Leute, die Zoll nehmen und kein Amt haben. | clan rinne 3',
 'clrinne | Andere Ware.')
v=['Werkstattviertel','Neonstrasse','Hafen','Schwarzmarkt']
k('clviertel','$ga_stand',*[f'clv{i+1} | {n}' for i,n in enumerate(v)],'clan | Zurueck.')
vt=['Werkstaetten, Waescherei, Oelpfuetzen. Leute, die mit den Haenden arbeiten und mit den Haenden reden.','Neon, Suppe, Cantina. Das Viertel schlaeft nie, es blinzelt nur in drei Farben.','Kai Nord und die Landeplattform. Was hier ankommt, hat selten einen Absender.','Unter der Strasse, wo die Lampen Geld kosten. Hier wird alles verkauft, auch der Rueckweg.']
for i in range(4):
    n=i+1
    k(f'clv{n}',vt[i]+' Euer Banner haengt dort, wenn ihr es wollt. Die Frage ist, was es bedeutet.',
     f'cltext | [Schuetzen] Wer hier wohnt, wohnt unter unserem Zeichen. | braucht nicht clan v{n}_1; clan viertel {n}1; moral +2',
     f'cltext | [Abkassieren] Schutz kostet. | braucht nicht clan v{n}_2; clan viertel {n}2; moral -2',
     f'cltext | [In Ruhe lassen] Das Banner kommt herunter. | braucht nicht clan v{n}_0; clan viertel {n}0',
     'clviertel | Zurueck.')
L=[('vekka','Vekka'),('orsk','Orsk'),('keld','Keld'),('nixa','Nixa'),('syla','Syla'),('tavo','Tavo')]
k('clleute','(Hoechstens zwei gehen mit dir. Der Rest passt auf die Suppe auf.)',
 *[f'clan | {n} soll mitkommen. | braucht clan m_{i}; braucht nicht clan mit_{i}; braucht clan platz; clan mit {i}' for i,n in L],
 *[f'clan | {n} geht nach Hause. | braucht clan mit_{i}; clan heim {i}' for i,n in L],
 'clan | Zurueck.')
B=[('bar','Bar mit Hockern',900),('spiel','Sabacc-Tisch',700),('band','Buehne mit Band',1400),('felle','Felle und Banner',500),('helme1','Helmwand, die ersten',300),('helme2','Helmwand, mehr davon',600),('helme3','Helmwand, voll',900),('beute1','Lager, die ersten Kisten',400),('beute2','Lager, mehr Kisten',800),('beute3','Schatzkammer',1600),('schiff','Ein Schiff auf der Plattform',3500)]
k('clbau','Kasse: $ga_kasse Credits. Was fehlt, zahlst du. (Alle haben eine Meinung. Tavo hat eine Zeichnung.)',
 *[f'cltext | {t} ({p} Credits) | braucht clan bau_{w}; clan bau {w}' for w,t,p in B],
 'ende | (Musik an, jemand soll tanzen.) | braucht clan hat_band; ensemble hier x_tanz2','clan | Zurueck.')
k('clname','Ihr heisst zurzeit: $ga_clan. (Der Maler wartet. Er wird nach Buchstaben bezahlt.)',
 'clan | Clan Torr | clan name 1',"clan | Clan Kyr'bes | clan name 2",'clan | Die Dreizehnten | clan name 3','clan | Clan Rinnstein | clan name 4','clan | Aliit Beskar | clan name 5','clan | Friss oder Stirb | clan name 6',
 'clzeichen | Das Zeichen auf dem Banner aendern.','clan | Es bleibt dabei.')
k('clzeichen','Welches Zeichen haengt ueber der Tuer?',
 'clan | Der Schaedel des Mythosaurus | clan zeichen 1','clan | Der Helm | clan zeichen 2','clan | Zwei Klingen ueber dem Amboss | clan zeichen 3','clan | Die Flamme mit dem Riss | clan zeichen 4','clname | Zurueck.')
k('clkreis','(Orsk zieht die Kreide nach.) Mit wem?',
 *[f'ende | {n} | braucht clan m_{i}; braucht nicht clan mit_{i}; clan kreis {i}' for i,n in L],'clan | Mit niemandem.')
d='\n'.join(o)+'\n'
# ---- die Leute in der Halle
def figur(id,start,extra,knoten,fall=None):
    r=[f'\ndialog figur {id}','knoten start',f"anrede x | "] ; r=r[:-1]
    r+=['zufall '+s for s in start]
    if fall: w,t=fall; r+=[f'antwort fall | {t} | braucht clan neu_{w}; braucht clan frei; clan zieh {w}']
    r+=[f'antwort ende | (In den Kreis. Jetzt gleich.) | braucht clan fordert_{id}; braucht clan kreis; clan kreis {id}']
    r+=['antwort '+x for x in extra]
    r+=[f'antwort ende | [Ruestkammer] Zeig mir deine Ruestung. | clan ruestung {id}',
        f'antwort ende | [Der Kreis] Wir beide. Auf die Matte. | braucht clan kreis; braucht nicht clan fordert; clan kreis {id}',
        f'antwort ende | [Mitnehmen] Ich brauche dich draussen. | braucht clan platz; clan mit {id}','antwort ende | Bis spaeter.']
    if fall: r+=['','knoten fall','text $ga_text']+[f'antwort folge | $ga_a{n} | braucht clan a{n}; clan nimm {n}' for n in (1,2,3)]+['','knoten folge','text $ga_text','antwort start | (Weiter.)','antwort ende | (Gehen.)']
    for n,t,a in knoten: r+=['',f'knoten {n}','text '+t]+['antwort '+x for x in a]
    return '\n'.join(r)+'\n'
d+=figur('vekka',['(Sie haemmert weiter.) Rede. Der Stahl hoert auch zu.','Steh nicht im Licht. Es ist das einzige.','Du trittst links haerter auf als rechts. Deine Beinplatte sitzt falsch. Ich sage es nur.','Heiss, rot, gelb, Hammer. Alles andere im Leben ist komplizierter.'],
 ['helm | Dein Helm. Setzt du ihn nie ab?','neu | Was haeltst du von Keld und Nixa?','funk | Redest du noch in das Funkgeraet? | braucht quest rm_clan3 fertig','barren | Wie geht es den Barren? | braucht quest rm_clan2 fertig','beskar | Wo bekomme ich Beskar? Und dieses andere?','ende | [An die Esse] Ich will etwas schmieden. | clan ruestung du'],
 [('helm','Vor niemandem. Es ist kein Verbot, verstehst du? Verbote kann man brechen. (Ein Schlag.) Es ist eher wie die eigene Haustuer. Ich weiss, wie sie von innen aussieht. Das reicht.',['helm2 | Und wenn dich jemand fragt, wer darunter ist?','start | Verstanden.']),
  ('helm2','Dann sage ich: eine, die gerade zu tun hat.',['start | Das passt.']),
  ('neu','Sie sagen, der Kodex macht nicht satt. Das stimmt. Ich habe nachgesehen. (Sie dreht das Eisen.) Aber die alte Lehre ist kein Essen. Sie ist der Tisch. Man kann auch ohne Tisch essen. Im Stehen. Allein. Schnell.',['neu2 | Hast du Keld das gesagt?','start | Hm.']),
  ('neu2','Er hat gesagt, er isst gern im Stehen. Dann hat er sich hingesetzt.',['start | (Lachen.)']),
  ('funk','Ja. Aus Gewohnheit. (Sie sieht hinueber zu Tavo, dessen Helm sehr unauffaellig in ihre Richtung zeigt.) Seit neuestem klickt es schon, bevor ich etwas gesagt habe.',['start | Klick, klick.']),
  ('barren','Beskar vergisst nichts. Wenn du genau hinhoerst, klingt jeder anders. Orsks Schwester klingt hell. (Pause.) Ich habe es ihm gesagt. Seitdem holt er mir morgens die Kohle. Ich habe keine Kohle bestellt.',['start | Gut so.']),
  ('beskar','Beskar kommt, wenn du die Beute in die Esse gibst statt in die Taschen. Oder wenn jemand es auf der Strasse fallen laesst, oft mitsamt der Person. Cortosis ist anders: Es laesst Lichtschwerter einfach ausgehen. Es ist selten. Der Schwarzmarkt hat manchmal etwas, die Grube auch.',['start | Ich halte die Augen offen.'])],('kodex','[Kodex] Du hast heute eine Frage fuer mich?'))
d+=figur('orsk',['Setz dich. Hast du gegessen? Setz dich.','(Er rueckt einen Loeffel gerade.) So. Jetzt kann der Tag kommen.','Leise. Ich hoere auf die Tuer. Eine alte Gewohnheit. Sie quietscht jetzt oefter, das ist schoen.','Meine Knie sagen, es regnet. Hier unten regnet es immer irgendwo.'],
 ['tisch | Du deckst immer noch zu viele Teller.','neu | Was haeltst du von der neuen Zeit?','lied | Kannst du das Lied noch?','keld | Neuntausend Credits, Orsk. | braucht quest rm_clan4 fertig; braucht wert cl_keld 1','brief | Was macht dein Kopfgeld? | braucht quest rm_clan4 fertig; braucht wert cl_brief','suppe | [Suppe] Einen Teller, bitte. | einmal; heilen 60'],
 [('tisch','Einen mehr, als wir sind. Nur noch einen. (Er stellt ihn hin.) Frueher waren es elf zu viel. Ich mache Fortschritte.',['start | Der ist fuer den Naechsten.','start | (Den Teller geraderuecken.) | einmal; clan haat 1']),
  ('neu','Jango Fett war ein guter Kaempfer. Er hat fuer Credits gekaempft, und er hat alle bekommen. (Er ruehrt um.) Weisst du, was er sich zum Schluss gewuenscht hat? Einen Sohn. Das haette er bei uns umsonst haben koennen. Wir haben Tavo ja auch einfach bekommen.',['neu2 | Keld wuerde sagen, das ist sentimental.','start | Da ist was dran.']),
  ('neu2','Keld sagt viel. Er hat gestern zwei Teller Suppe gegessen und dreimal gesagt, sie sei zu teuer. Sie kostet nichts.',['start | Typisch Keld.']),
  ('lied','Vierzehn Strophen. Zwoelf davon sind traurig. Die dreizehnte ist ueber einen Bantha. (Pause.) Die vierzehnte habe ich neulich gemacht. Die handelt von euch. Sie ist noch nicht traurig. Ich lasse mir Zeit damit.',['start | Lass dir viel Zeit.']),
  ('keld','Ich habe ihm angeboten, es zurueckzuzahlen. Er hat eine Rechnung geschrieben. Darauf steht: Suppe, neun Jahre, verrechnet. Unterschrift. (Er hat sie eingerahmt. Sie haengt ueber dem Herd.) Er war erst seit kurzem hier. Er hat die Suppe vorausbezahlt.',['start | Ein ehrlicher Vertrag.']),
  ('brief','(Er denkt nach, ob das eine ernste Frage ist.) Bis jetzt hat sich nur einer gemeldet. Er hat gefragt, was es zu essen gibt.',['start | Und?','start | Stell ihn ein.']),
  ('suppe','(Es ist sehr heiss, sehr viel und schmeckt nach Montag. Danach tut weniger weh.) Na also.',['start | Danke, Orsk.'])],('tisch','[Am Tisch] Es gibt Streit. Alle sehen dich an.'))
d+=figur('keld',['Die erste Minute ist umsonst.','Du hast da etwas an der Schulter. Eine Zukunft. Eine sehr kurze, wenn du so weitergehst.','Wenn Orsk fragt: Ich habe nicht mitgesungen.','Ich zaehle nicht. Ich sehe Zahlen nur sehr schnell.'],
 ['lehre | Bedeutet dir der Kodex gar nichts?','drei | Welche drei Dinge haben bei dir keinen Preis?','jango | Kanntest du Jango Fett?','bleibt | Wolltest du nicht nur zum Essen bleiben?','miete | "Als Miete verbucht"? | braucht quest rm_clan4 fertig','brett | [Kopfgeld] Zeig mir, wer gerade etwas wert ist.'],
 [('lehre','Der Kodex sagt: Eine Mandalorianerin laesst niemanden zurueck. Dann haben die mit dem Kodex meinen Vater zurueckgelassen, weil er den Helm abgenommen hatte. Um zu atmen. (Er zuckt mit den Schultern.) Seitdem lese ich Vertraege. Die sind wenigstens auf beiden Seiten kurz.',['lehre2 | Orsk haette ihn nicht zurueckgelassen.','start | Das ist lange her.']),
  ('lehre2','(Eine Weile sagt er nichts.) Nein. Orsk haette ihm Suppe hingestellt. (Leiser.) Das ist ja das Aergerliche.',['start | (Nicken.) | einmal; clan beroya 2; moral +1']),
  ('drei','Das kostet extra.',['drei2 | Wie viel? (100 Credits) | credits -100; einmal','start | Vergiss es.']),
  ('drei2','(Er steckt das Geld ein.) Erstens: Kinder. Zweitens: Leute mit Loeffel in der Hand. Drittens... (Er gibt dir die hundert Credits zurueck.) Dafuer nehme ich kein Geld.',['start | (Das Geld annehmen.) | credits +100']),
  ('jango','Ich habe ihn einmal gesehen. Er hat bezahlt, Trinkgeld gegeben und niemanden umgebracht. Fuer ihn war das ein Feiertag. (Er wird sachlicher.) Er hat keinem etwas geschuldet. Weisst du, wie leicht man da laeuft?',['jango2 | Oder wie allein.','start | Klingt gut.']),
  ('brett','(Er blaettert. Er leckt sich dafuer nicht den Finger, er traegt einen Helm.) Drei Namen. Zwei davon laufen schnell.',['genommen | $brett1 | braucht brett 1; braucht nicht brett voll; brett nimm 1','genommen | $brett2 | braucht brett 2; braucht nicht brett voll; brett nimm 2','genommen | $brett3 | braucht brett 3; braucht nicht brett voll; brett nimm 3','start | (Du hast schon drei offene.) | braucht brett voll','start | Heute nicht.']),
  ('genommen','Lebend bringt mehr. Und Orsk schaut dann nicht so.',['ende | Bis nachher.']),
  ('jango2','... Die Minute ist um.',['start | Natuerlich.']),
  ('bleibt','Ich esse noch.',['start | Seit Wochen.','start | Nimm dir Zeit.']),
  ('miete','Es ist eine Halle mit Heizung, Koch und Aussicht auf eine Wand. Fuer die Lage war das guenstig. (Er sieht sehr genau auf seinen Blaster.) Reden wir nicht mehr davon. Er faengt sonst wieder an, mir Socken zu stopfen.',['start | Schoene Socken.'])],None)
d+=figur('nixa',['Nicht anfassen. Das ist Ordnung. Man sieht es nur nicht.','Ich habe geschlafen. Fast. Der Amboss war dagegen.','Hast du jemals eine Landung gemacht, nach der alle geklatscht haben? Ich auch nicht. Sie haben geweint.','Wenn jemand vom Zoll fragt: Du hast mich nie gesehen und ich sah grossartig aus.'],
 ['rinne | Erklaer mir die Rinne.','ende | [Die Rinne] Heute faehrt jemand. | braucht clan rinne; braucht nicht quest rm_clan2 fertig','kodex | Und der Kodex?','flug | Was war dein bester Flug?','schiff | Was sagst du zum Schiff? | braucht clan hat_schiff','syla | Seid ihr Freundinnen, du und Syla? | braucht clan m_syla'],
 [('rinne','Drei Wege vom Kai nach Hause. Am Ufer haben sie Scanner. Scanner sind schlau, aber schwerhoerig: Wenn ein Frachter durch den Schacht zieht, hoeren sie nichts mehr. In der Neonstrasse duckt man sich. Und im Tunnel gibt es keine Scanner, nur Gerd.',['gerd | Gerd?','start | Holonetz, [Clan], dann los.']),
  ('gerd','Er heisst nicht Gerd. Aber jedes Mal, wenn ich ihn Gerd nenne, vergisst er, dass er mich ausrauben wollte, weil er mich verbessern muss.',['start | Das merke ich mir.']),
  ('kodex','Ich habe ihn gelesen. Er hat keine Bilder. (Sie wird kurz ernst.) Meine Mutter konnte die sechs Zeilen auswendig. Sie hat sie aufgesagt, wenn nichts zu essen da war. Ich hatte danach immer noch Hunger, aber ich konnte sie auswendig.',['kodex2 | Kannst du sie noch?','start | Heute gibt es Suppe.']),
  ('kodex2','(Sie sagt sie auf. Schnell, fehlerlos, mit vollem Mund.) Sag es Orsk nicht. Er weint sonst in den Topf, und der ist schon salzig genug.',['start | Kein Wort. | einmal; clan haat 1; clan beroya 1']),
  ('flug','Kessel. Vierzig Tonnen Decken. Zwei Triebwerke, eines davon brannte. Ich habe alle vierzig Tonnen abgeliefert. (Stolz.) Warm.',['start | Beeindruckend.']),
  ('schiff','Es hat zwei Flecken am Rumpf, einen Schaden im linken Repulsor und einen schlechten Ruf. (Sie sieht weg.) Ich habe ihm gestern Gute Nacht gesagt. Wenn du das jemandem erzaehlst, stuerzen wir ab.',['start | Welches Schiff?']),
  ('syla','Sie sagt nichts, ich hoere nicht zu. Es ist die beste Freundschaft, die ich je hatte.',['start | Schoen.'])],None)
d+=figur('syla',['(Sie steht schon eine Weile neben dir.) Guten Tag.','Drei Leute sind dir hierher gefolgt. Zwei haben aufgegeben. Der dritte wohnt hier.','(Sie zeigt auf einen Stuhl. Sie bleibt selbst stehen.)','Ich habe gezaehlt. Alle da.'],
 ['seite | Alte Lehre oder neue Zeit?','vier | Vier Jahre hinter einer Kiste her. Warum?','sehen | Was siehst du, wenn du uns ansiehst?','stuhl | Setzt du dich jemals? | braucht quest rm_clan4 fertig'],
 [('seite','Die Alten sehen nach hinten. Die Neuen sehen nach vorn. (Sie ueberlegt.) Jemand sollte zur Seite sehen. Von dort kommt es meistens.',['start | Du also.']),
  ('vier','In der ersten Woche aus Wut. Im ersten Jahr aus Pflicht. Danach... Ich hatte niemandem gesagt, wo ich bin. Die Kiste war das Einzige, das mich erwartet hat.',['start | Jetzt gibt es hier einen Teller. | einmal; moral +1','start | Verstehe.']),
  ('sehen','Vekka redet, damit es warm bleibt. Orsk kocht, damit keiner geht. Keld rechnet, damit er nichts anderes tun muss. Nixa ist laut. Tavo ist kleiner, als er klingt. (Pause.) Du kommst immer zurueck. Darum fragen sie nicht mehr, wohin du gehst.',['start | Und du?','start | Danke, Syla.']),
  ('stuhl','(Sie sieht Orsks Stuhl lange an. Dann setzt sie sich auf die Kante, vier Sekunden lang.) So. Hat er es gesehen? (Er hat es gesehen. Er ruehrt sehr heftig in der Suppe.)',['start | Er hat es gesehen.'])],('tuer','[An der Schleuse] Wer steht da draussen?'))
d+=figur('tavo',['(Mit sehr tiefer Stimme) Wer da? Ach, du. (Normal.) Hallo!','Ich habe trainiert! Die Wand ist besiegt.','Darf ich mitkommen? Nein? Darf ich spaeter mitkommen? Wann ist spaeter?','Orsk sagt, der Helm passt mir in zwei Jahren. Vekka sagt, in einem, wenn ich esse.'],
 ['wahl | Wie gefaellt es dir hier?','ren | Denkst du oft an Ren?','held | Was willst du einmal werden?','klick | (Zweimal an deinen Helm klopfen. Klick, klick.)'],
 [('wahl','Es gibt jeden Tag etwas zu essen und jeden Tag Streit. Vorher war immer nur eins von beiden da, und nie das Essen.',['start | Und der Streit?','start | Iss auf.']),
  ('ren','Er konnte einen Trick. Er hat so getan, als wuerde er stolpern, und dann hatte er deine Muetze auf. (Er zeigt es. Er stolpert wirklich.) Ich uebe noch.',['start | (Ihm die eigene Muetze klauen.)','start | Er waere stolz.']),
  ('held','Alles! Zuerst Schmied, dann Pilot, dann ein Jaeger wie Keld, aber netter. Und Orsk sagt, einer muss auch kochen koennen. (Er denkt nach.) Das sind vier. Reicht dafuer ein Leben?',['start | Wenn du frueh anfaengst.']),
  ('klick','(Klick, klick. Er strahlt so laut, dass man es durch das Beskar hoert.)',['start | Ich hoere dich.'])],('lehre','[Lehrstunde] Komm. Heute bringe ich dir etwas bei.'))
# ---- unterwegs
d+='\ndialog clan_mit\nknoten start\n'
um={'vekka':'Ich habe die Esse nicht vergessen. Ich wollte es nur sagen.','orsk':'Wenn du muede wirst, sag Bescheid. Ich werde es nicht sagen.','keld':'Zwoelf Ausgaenge. Drei davon sind Fenster.','nixa':'Sind wir bald da? Ich frage als Pilotin.','syla':'Weiter. Ich sehe nach hinten.','tavo':'Das ist der beste Tag! Bis jetzt! Es ist noch frueh!'}
d+='text (Ein Helm dreht sich zu dir. Hier draussen redet man kurz.) Was gibt es?\n'
for i,n in L: d+=f'antwort r_{i} | Alles in Ordnung, {n}? | braucht clan rede_{i}\n'
for i,n in L: d+=f'antwort ende | Geh nach Hause, {n}. Wir sehen uns am Tisch. | braucht clan rede_{i}; clan heim {i}\n'
d+='antwort ende | Weiter.\n'
for i,n in L: d+=f'\nknoten r_{i}\ntext {um[i]}\nantwort ende | Weiter.\n'
d+=open('../tools/orte.dlg').read()
open('c_clan.dlg','w').write('# v2.74 Der Clan: Holonetz-Seite, die sechs in der Halle, unterwegs, und die Leute auf Level 1313\n'+d)
