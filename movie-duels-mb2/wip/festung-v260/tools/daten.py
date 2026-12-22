import re
def rd(f): return open(f,encoding='latin-1').read()
def wr(f,s): open(f,'w',encoding='latin-1',newline='').write(s)
# --- quests
s=rd('quests_raven.txt')
def q(name,fn):
    global s
    i=s.index('quest '+name+'\n'); j=s.find('\nquest ',i); j=len(s) if j<0 else j
    b=s[i:j]; n=fn(b); assert n!=b,name; s=s[:i]+n+s[j:]
heim=['rm_sith%d'%i for i in range(1,6)]+['rm_schueler%d'%i for i in range(1,9)]+['rm_schuelere1','rm_schuelere2']
for n in heim: q(n,lambda b:re.sub(r'(missionsaera .*\n)',r'\1heimkehr\n',b,1))
q('rm_exil5',lambda b:b.replace(' ISF',' wbsc').replace('Imperiale Festung: Befreie','Mond Nur, Festung der Inquisitoren: Befreie').replace('Klon-Streifen in den Gaengen. Leise.','Klon-Streifen auf dem Steg. Hinter dem Glas nur Wasser. Leise.'))
q('rm_schueler8',lambda b:b.replace(' mp_Imp_Exec',' wbsc').replace('Nur (Schauplatz: ein Hangar der Flotte)','Festung der Inquisitoren auf Nur'))
def stopp(karte,text):
    def f(b):
        b=re.sub(r'szene 4 (\S+) \S+\nziel 4 text \| Ila spricht\.',lambda m:'ziel 4 karte wbsc reise | '+text+'\nszene 5 '+m[1]+' wbsc\nziel 5 text | Ila spricht.',b); return b
    return f
q('rm_schueler6',stopp('',"Zwischenstopp Nur: Bring Solus' Lichtschwert in die Festung."))
q('rm_schuelere2',stopp('','Zwischenstopp Nur: Zeig dich mit Ila in der Festung, bevor der Fuenfte Bruder seine Version erzaehlt.'))
s=s.rstrip('\n')+'''

# ------------------------------------------------------------------
# v2.60 Inquisitorius: Die leere Zelle. Beginnt in der Festung auf Nur, Jagd auf Corellia, Rueckkehr nach Nur.
quest rm_inq1
titel Die leere Zelle
mission inq1 wbsc
missionsaera order66
heimkehr
figur geber_gi md_inquisitor_rebels|inquisitor wbsc wache sith nurort heisst Grossinquisitor
figur i_havik ImpOfficer|stofficer wbsc wache imperium ab 1 bis 9 bei -150 -1040 25 0 heisst Leutnant Havik
figur i_sera md_jed9|md_jed4|Jedi corheights2 wache keine ab 4 bis 6 einzig heisst Sera Talin
szene 1 sz_inq1_intro wbsc
ziel 1 rede geber_gi | Festung auf Nur: Der Grossinquisitor erwartet dich oben in der Halle.
ziel 2 rede i_havik | Eine Zelle ist leer, und keine Tuer ist beschaedigt. Befrag Leutnant Havik im Zellengang.
ziel 3 karte corheights2 reise | Die Spur fuehrt nach Corellia, in die Hoehenstadt.
szene 4 sz_inq1_corellia corheights2
ziel 4 rede i_sera | Corellia (Schauplatz: die Hoehenstadt): Finde Sera Talin, bevor ihr Schiff geht.
einsatz 4 i_sera human_merc|human_merc_key|Rodian bande
station 4 spur | Ein Haeftlingskittel in einem Muellschacht. Die Nummer ist von Nur. @sz_inq1_kittel
station 4 zeuge | Ein Dockarbeiter. Er hat ihr seine Jacke gegeben. #ImpWorker|Merchant @sz_inq1_jacke
station 4 patrouille | Bezahlte Leute halten Ausschau. Nach dir. Bleib ausser Sicht.
station 4 kampf | Schmuggler sperren den Weg zum Landeplatz. Sie wissen nicht, wen sie schuetzen.
station 4 ziel | @sz_inq1_ziel
ziel 5 kampf i_sera | Besiege Sera Talin.
ziel 6 rede i_sera | Sera Talin ist besiegt. Entscheide.
ziel 7 karte wbsc reise | Zurueck nach Nur.
ziel 8 rede geber_gi | Erstatte dem Grossinquisitor Bericht, oben in der Halle.
szene 9 sz_inq1_epilog wbsc
ziel 9 text | Die Zellentuer.
ende hell | Sera Talin lebt, und auf Nur weiss niemand davon. Oder fast niemand. | credits +300; ruf imperium +2
ende dunkel | Die Zelle ist wieder besetzt. Oder sie bleibt fuer immer leer. Der Grossinquisitor ist zufrieden. | credits +700; ruf imperium +5
ende neutral | Sera Talin ist entkommen. Versuch es noch einmal: Holonetz, [Auftraege], letzte Mission neu starten.
'''
wr('quests_raven.txt',s)
# --- hand places
wr('rm_exil5_stationen.txt','''# Mission Die Festung (wbsc, Mond Nur): Orte aus der Karte gemessen (v2.60). Plattform, Steg, Zellengang, Halle
start 0 -2488 24 90
station 0 -2180 24
station 0 -1660 24
station 0 -1200 24
station -100 -700 24
ziel 0 306 64
''')
wr('rm_schueler8_stationen.txt','''# Mission Inspektion auf Nur (wbsc): Plattform, Zellengang, Halle (v2.60)
start 0 -2488 24 90
station 0 -1100 24
ziel 0 -240 24
''')
# --- scenes
z=rd('szenen.txt')
def r(a,b):
    global z
    assert z.count(a)==1,(z.count(a),a); z=z.replace(a,b)
r('Die Kandidatin Shen. Ich habe viel ueber sie gehoert. Heute will ich sie sehen. Bei der Arbeit.','Willkommen auf Nur. Die Kandidatin Shen. Ich habe viel ueber sie gehoert. Heute will ich sie sehen. Bei der Arbeit.')
r('Drei Jedi in den unteren Zellen. Und ein Archiv','Nur. Ein Mond aus Wasser, und mittendrin dieses Ding. Drei Jedi in den Zellen. Und ein Archiv')
r('^3INSPEKTION IM ZENTRALHANGAR:^7','^3INSPEKTION AUF NUR:^7')
r("nur wert schueler6_wahl 1 | sag spieler als Ila Shen | Er sagte","sag spieler als Ila Shen | Sie haben sein Lichtschwert auf einen Tisch gelegt. Zu den anderen. Es sind so viele.\nnur wert schueler6_wahl 1 | sag spieler als Ila Shen | Er sagte")
r("sag spieler als Ila Shen | Ihr seid gekommen. Fuer mich. Gegen einen von ihnen.","sag spieler als Ila Shen | Sie sehen uns alle an. Sie wissen es schon. Ihr seid gekommen. Fuer mich. Gegen einen von ihnen.")
z=z.rstrip('\n')+'''

# ================= v2.60 Inquisitorius: Die leere Zelle (rm_inq1) =================
szene sz_inq1_intro
blende schwarz 0.5
kamera spieler hoch
blende auf 1.5
kamera spieler nah
sag spieler als Du | Nur. Ueber mir der Himmel, unter mir ein ganzer Ozean, der hereinwill.
kamera spieler fahrt 4
titel ^3DIE LEERE ZELLE:^7 Geh hinauf in die Halle.
ende

szene sz_inq1_corellia
blende schwarz 0.5
kamera spieler hoch
blende auf 1.5
holo md_inquisitor_rebels|inquisitor
kamera holo nah
sag holo als Grossinquisitor | Corellia baut Schiffe. Wer hier verschwinden will, braucht nur eines davon.
holoweg
kamera spieler fahrt 4
titel ^3DIE LEERE ZELLE:^7 Finde Sera Talin.
ende

szene sz_inq1_kittel
wann start
kamera spieler nah
sag spieler als Du | Zelle vierzehn. Sie hat ihn ausgezogen, als waere er aus Feuer.
nur wert inq1_havik 1 | sag spieler als Du | Und in der Tasche ein Zugangszylinder. Haviks Nummer. Er hat also nicht gelogen, als er geredet hat.
nur wert inq1_havik 2 | sag spieler als Du | Und in der Tasche ein Zugangszylinder. Haviks Nummer. "Technischer Fehler", ja?
ende

szene sz_inq1_jacke
wann sicht
kamera fig nah
sag fig als Dockarbeiter | Sie hat gefroren. Ich habe nicht gefragt, warum. Fragt Ihr immer, warum jemand friert?
sag fig als Dockarbeiter | (leise) Zum Landeplatz. Ganz hinten. Bitte. Sie ist noch fast ein Kind.
ende

szene sz_inq1_ziel
blende schwarz 0.4
kamera i_sera totale
blende auf 0.8
sag i_sera als Sera Talin | Ich habe gezaehlt. Einundvierzig Tage. Jeden Morgen hat jemand am Ende des Ganges aufgehoert zu schreien.
kamera i_sera nah
sag i_sera als Sera Talin | Ich gehe nicht zurueck. Eher sterbe ich hier, wo es Wind gibt.
titel ^3EINSATZ:^7 Sprich mit Sera Talin.
ende

szene sz_inq1_epilog
blende schwarz 0.6
kamera spieler hoch
blende auf 1
nur wert inq1_wahl 1 | sag spieler als Du | Zelle vierzehn ist wieder zu. Sie zaehlt von vorn. Eins.
nur wert inq1_wahl 2 | sag spieler als Du | Zelle vierzehn bleibt leer. Morgen wischt jemand den Boden, und dann war sie nie hier.
nur wert inq1_wahl 3 | sag spieler als Du | Zelle vierzehn bleibt leer. Ich bin der Einzige hier, der weiss, warum das eine gute Nachricht ist.
nur wert inq1_verrat 1 | sag spieler als Du | Havik haben sie heute frueh geholt. Er hat nicht geschrien. Er hat mich nur angesehen.
nur wert inq1_verrat 2 | sag spieler als Du | Havik gruesst mich jetzt im Gang. Zu freundlich. Ich habe einen Mann auf Nur, der mir etwas schuldet.
kamera spieler fahrt 4
blende schwarz 2
nur wert inq1_wahl 1 | befehl quest rm_inq1 ende dunkel
nur wert inq1_wahl 2 | befehl quest rm_inq1 ende dunkel
nur wert inq1_wahl 3 | befehl quest rm_inq1 ende hell
blende auf 1
ende
'''
wr('szenen.txt',z)
# --- fortress people: the giver stands in the hall now
p=rd('ensemble_plaetze.txt')
n=re.sub(r'setze wbsc \w+ fest_(gross|verwalter) .*\n','',p); assert p.count('\n')-n.count('\n')==2; wr('ensemble_plaetze.txt',n)
v=rd('duel_vad_castle.txt'); a='held md_inquisitor_rebels|inquisitor wache sith name geber_gi heisst Grossinquisitor\n'
assert a in v; wr('duel_vad_castle.txt',v.replace(a,'# v2.60: der Grossinquisitor sitzt jetzt in der Festung auf Nur (wbsc)\n'))
w=rd('wbsc.txt'); wr('wbsc.txt',w.replace('Hier nur wenige Streifen.','Hier nur wenige Streifen.\n# Grossinquisitor / Verwalter (geber_gi, geber_verwalter) und Vader setzt das Spiel selbst (v2.60, g_openworld_festung.inc).'))
# --- dialogs
d=rd('dialoge_dienste.txt')
def rr(a,b):
    global d
    assert d.count(a)==1,(d.count(a),a); d=d.replace(a,b)
rr('einfuegen holo_droide start antwort m_mission | [Mission] | braucht mission laeuft\n','einfuegen holo_droide start antwort ende | [Shuttle nach Nur: sofort abfliegen] | braucht festung wartet; festung jetzt\neinfuegen holo_droide start antwort ende | [Shuttle warten lassen] | braucht festung wartet; festung bleiben\neinfuegen holo_droide start antwort m_mission | [Mission] | braucht mission laeuft\n')
rr('einfuegen holo_droide start antwort ende | Hauptquartier der Pykes. (Hinfliegen) | hq pyke reise\n','einfuegen holo_droide start antwort hq | Nach Einsaetzen holt mich das Shuttle nach Nur: AN (ausschalten) | braucht festung an; festung aus\neinfuegen holo_droide start antwort hq | Nach Einsaetzen holt mich das Shuttle nach Nur: AUS (einschalten) | braucht festung aus; festung an\neinfuegen holo_droide start antwort ende | Hauptquartier der Pykes. (Hinfliegen) | hq pyke reise\n')
rr('einfuegen holo_droide start antwort bonus |','einfuegen holo_droide start antwort ende | Inquisitorius: Die leere Zelle (beginnt auf Nur) | braucht fraktion inquisitor; braucht aera order66; braucht quest rm_inq1 offen; mission inq1\neinfuegen holo_droide start antwort ende | Inquisitorius: Die leere Zelle (beginnt auf Nur) | braucht fraktion sith; braucht aera order66; braucht quest rm_inq1 offen; mission inq1\neinfuegen holo_droide start antwort bonus |')
d=d.rstrip('\n')+'''

# ================= v2.60 Festung der Inquisitoren: wer Befehle gibt =================
einfuegen geber_gi start antwort inq_a | [Mission] Eine Zelle soll leer sein. | braucht quest rm_inq1 offen; braucht fraktion inquisitor
einfuegen geber_gi start antwort inq_a | [Mission] Ihr habt mich gerufen. | braucht quest rm_inq1 1
einfuegen geber_gi start antwort inq_h | [Mission] Wo finde ich Leutnant Havik? | braucht quest rm_inq1 2
einfuegen geber_gi start antwort inq_b | [Mission] Ich bin zurueck von Corellia. | braucht quest rm_inq1 8
einfuegen geber_gi start antwort lehre | Was lernt man hier?
einfuegen geber_gi start knoten lehre
einfuegen geber_gi start text Dass der Schmerz ein Lehrer ist. Ich war Waechter im Jedi-Tempel. Ich habe alles gelesen, was sie verschwiegen haben. Es war viel.
einfuegen geber_gi start antwort start | Verstehe.
einfuegen geber_gi start knoten inq_a
einfuegen geber_gi start text Zelle vierzehn. Eine Padawan namens Sera Talin. Gestern sass sie noch darin. Heute ist die Zelle leer, und keine Tuer ist beschaedigt.
einfuegen geber_gi start antwort inq_a2 | Jemand hat ihr geoeffnet.
einfuegen geber_gi start antwort inq_a2 | Seit Kestis hier war, wird doch jede Tuer bewacht.
einfuegen geber_gi start antwort start | Noch nicht. | braucht quest rm_inq1 offen
einfuegen geber_gi start knoten inq_a2
einfuegen geber_gi start text Man bricht nicht aus Nur aus. Man wird herausgelassen. Leutnant Havik hatte die Nachtwache. Frag ihn, bevor Lord Vader fragt. Wie, ist mir gleich.
einfuegen geber_gi start antwort ende | Er wird reden. | braucht quest rm_inq1 offen; mission inq1; quest rm_inq1 2
einfuegen geber_gi start antwort ende | Er wird reden. | braucht quest rm_inq1 1; quest rm_inq1 2
einfuegen geber_gi start knoten inq_h
einfuegen geber_gi start text Im Zellengang. Du stehst im falschen Raum.
einfuegen geber_gi start antwort ende | (Gehen.)
einfuegen geber_gi start knoten inq_b
einfuegen geber_gi start text Du bist zurueck. Ich hoere.
einfuegen geber_gi start antwort inq_b2 | Sie sitzt wieder in Zelle vierzehn. | braucht wert inq1_wahl 1; braucht nicht wert inq1_wahl 2
einfuegen geber_gi start antwort inq_b2 | Sera Talin ist tot. | braucht wert inq1_wahl 2; braucht nicht wert inq1_wahl 3
einfuegen geber_gi start antwort inq_b3 | (Luegen) Sie ist tot. Das Meer hat sie. | braucht wert inq1_wahl 3; moral +1
einfuegen geber_gi start knoten inq_b2
einfuegen geber_gi start text Gut. Bleibt die Frage, wer die Tuer geoeffnet hat.
einfuegen geber_gi start antwort ende | Havik. Sein Zugangszylinder war in ihrer Tasche. | wert inq1_verrat =1; moral -3; quest rm_inq1 9
einfuegen geber_gi start antwort ende | (Havik decken) Ein Fehler im Schloss. Ich habe es geprueft. | wert inq1_verrat =2; moral +1; quest rm_inq1 9
einfuegen geber_gi start knoten inq_b3
einfuegen geber_gi start text (Er schweigt lange.) Das Meer. Auf Corellia. (Noch laenger.) Ich war einmal Waechter. Ich weiss, wie Leute klingen, die eine Tuer offen gelassen haben. Und wer oeffnete die erste?
einfuegen geber_gi start antwort ende | Havik. Sein Zugangszylinder war in ihrer Tasche. | wert inq1_verrat =1; moral -3; quest rm_inq1 9
einfuegen geber_gi start antwort ende | (Havik decken) Ein Fehler im Schloss. Ich habe es geprueft. | wert inq1_verrat =2; moral +1; quest rm_inq1 9

dialog figur geber_verwalter
knoten start
text Die grosse Zeit der Festung ist vorbei. Aber Vorschrift ist Vorschrift: Die Zellen bleiben besetzt.
anrede inquisitor | Inquisitor. Ich fuehre Buch ueber jeden von Euch. Die meisten Eintraege enden mitten im Satz.
antwort bericht | Mein Bericht. | braucht einsatz bericht; einsatz bericht
antwort auftrag | [Story] Was liegt an? | braucht fraktion inquisitor; braucht einsatz frei; einsatz neu
antwort auftrag | [Freier Auftrag] Gibt es sonst etwas zu erledigen? | braucht fraktion inquisitor; braucht einsatz auftragfrei; einsatz auftrag
antwort gi | Was wurde aus dem Grossinquisitor?
antwort ende | Weitermachen.
knoten bericht
text $ebericht
antwort auftrag | [Story] Was liegt als Naechstes an? | braucht fraktion inquisitor; braucht einsatz frei; einsatz neu
antwort auftrag | [Freier Auftrag] Gibt es sonst etwas zu erledigen? | braucht fraktion inquisitor; braucht einsatz auftragfrei; einsatz auftrag
antwort ende | Fuer das Imperium.
knoten auftrag
text Der Befehl kommt von ganz oben, ich reiche ihn nur weiter. Unterschreiben muesst Ihr trotzdem.
antwort ende | Verstanden.
knoten gi
text Lothal. Ein Jedi, ein Reaktor, ein langer Fall. Im Bericht steht: freiwillig. Den Rest habe ich geschwaerzt.
antwort start | ...

dialog figur geber_vader_nur
knoten start
zufall (Vor der Grube steht er. Niemand im Gang spricht. Nur sein Atem ist zu hoeren.)
anrede sith,inquisitor | (Das Atemgeraeusch fuellt die Halle.) Sprich.
antwort bericht | Lord Vader. Der Auftrag ist erledigt. | braucht einsatz bericht; einsatz bericht
antwort ende | (Du ziehst dich zurueck.)
knoten bericht
text $ebericht
antwort ende | Mein Lord.

# ---- Mission: Die leere Zelle (rm_inq1) ----
dialog figur i_havik
knoten start
text Leutnant Havik, Nachtwache. Zu Euren Diensten.
antwort ende | (Gehen.)
knoten ziel1
text Bitte nicht hier, Inquisitor. Der Grossinquisitor wartet oben auf Euch.
antwort ende | (Weitergehen.)
knoten ziel2
text (Er steht zu gerade.) Zelle vierzehn? Ein technischer Fehler. Das Protokoll liegt bei. Alles liegt bei.
antwort druck | [Macht] (Du hebst die Hand. Er hoert auf zu atmen.) | moral -2
antwort ruhig | Du schwitzt, Leutnant. Es ist kalt hier.
antwort luege | Ein technischer Fehler also. Wohin fliegen die Versorgungsschiffe?
knoten druck
text (keucht) Corellia! Das Versorgungsschiff nach Corellia. Sie ist sechzehn. Meine Tochter ist sechzehn.
antwort ende | (Loslassen.) Das war der leichte Teil. | wert inq1_havik =1; quest rm_inq1 3
knoten ruhig
text (Lange nichts.) Sie hat jede Nacht gezaehlt. Laut. Irgendwann habe ich mitgezaehlt. Das Versorgungsschiff, Inquisitor. Nach Corellia.
antwort ende | Bleib auf deinem Posten. Ich komme wieder. | wert inq1_havik =1; quest rm_inq1 3
knoten luege
text Nach... Corellia. Eins am Tag. Aber da kommt niemand ungesehen an Bord. Unmoeglich. (Er wischt sich die Stirn.)
antwort ende | Danke. Das genuegt. | wert inq1_havik =2; quest rm_inq1 3
knoten ziel8
text (Er liest in deinem Gesicht.) Lebt sie?
antwort ende | (Schweigen.)
antwort ende | Das willst du nicht wissen. Und frag nie wieder jemanden danach.

dialog figur i_sera
knoten start
text (Sera Talin beachtet dich nicht.)
antwort ende | (Gehen.)
knoten ziel4
text Havik hat gesagt, sie schicken jemanden. Er hat nicht gesagt, dass es jemand ist, der selbst so muede aussieht.
antwort ende | (Klinge zuenden.) | quest rm_inq1 5; duellmit i_sera 1500 30 6 102
antwort ende | Zurueck in die Zelle, Padawan. | quest rm_inq1 5; duellmit i_sera 1500 30 6 102
knoten ziel5
text (Greift an!)
antwort ende | (Kaempfen.) | duellmit i_sera 1500 30 6 102
knoten ziel6
text (Sie kniet, die Klinge erloschen.) Macht es schnell. Oder macht die Augen zu. Nur nicht wieder das Zaehlen.
antwort ende | (Gefangen nehmen.) Du kommst mit zurueck. | wert inq1_wahl =1; moral -2; abgang; quest rm_inq1 7
antwort ende | (Toeten.) | wert inq1_wahl =2; moral -4; stirbt i_sera; quest rm_inq1 7
antwort ende | (Laufen lassen.) Dein Schiff geht. Ich habe hier niemanden gefunden. | wert inq1_wahl =3; moral +5; abgang; quest rm_inq1 7
'''
wr('dialoge_dienste.txt',d)
# --- the sentences on arrival
wr('festung.txt','''# v2.60 Was man dir in der Festung auf Nur sagt, wenn du von einem Einsatz kommst. Einfach hier aendern oder ergaenzen.
# bericht AERA QUEST ENDE | Sprecher | Text      AERA: order66 imperium alle.  ENDE: hell dunkel neutral bericht stopp.  * = immer
# Zeilen fuer genau eine Quest gehen vor. Gibt es mehrere passende, entscheidet der Zufall.
# neutral = gescheitert, bericht = der Auftraggeber wartet auf deinen Bericht, stopp = Zwischenstopp mitten in einer Mission

bericht order66 * hell | Grossinquisitor | Erledigt. Etwas an deinem Ton gefaellt mir nicht. Ich finde noch heraus, was.
bericht order66 * hell | Funkraum | Einsatz verbucht. Der Grossinquisitor hat Euren Namen zweimal gelesen.
bericht order66 * dunkel | Grossinquisitor | Sauber. Lord Vader fragt selten nach Namen. Heute hat er nach deinem gefragt.
bericht order66 * dunkel | Grossinquisitor | Gut. Ruh dich aus. Oder tu das, was hier alle tun: so, als koenntest du es.
bericht order66 * dunkel | Funkraum | Willkommen auf Nur. Der Einsatz ist verbucht, die Zelle ist vorbereitet.
bericht order66 * neutral | Grossinquisitor | Du kommst mit leeren Haenden. Die Grube ist tief, und ich bin geduldig. Noch.
bericht order66 * neutral | Funkraum | Einsatz offen. Man raet Euch, heute nicht in die Halle zu gehen.
bericht imperium * hell | Verwalter | Abgeheftet. Ich habe eine Zeile geschwaerzt. Ihr wisst, welche.
bericht imperium * dunkel | Verwalter | Abgeheftet. Frueher standen hier zwoelf von Euch Schlange. Heute brauche ich nur eine Mappe.
bericht imperium * dunkel | Funkraum | Willkommen auf Nur. Einsatz verbucht. Es ist still geworden hier.
bericht imperium * neutral | Verwalter | Nicht erledigt. Ich schreibe: laeuft noch. Lord Vader mag das Wort gescheitert nicht.
bericht order66 * bericht | Funkraum | Ihr werdet in der Halle erwartet. Er wartet nicht gern.
bericht order66 * bericht | Wache | Geradeaus, Inquisitor. Er weiss schon, dass Ihr da seid.
bericht imperium * bericht | Funkraum | Euer Bericht ist faellig. In der Halle, geradeaus.
bericht alle * stopp | Funkraum | Euer Shuttle bleibt startklar.

bericht alle rm_sith4 dunkel | Wache | Ihr habt vor Lord Vader gestanden und geht noch aufrecht. Die Wachen haben gewettet. Ich habe verloren.
bericht alle rm_sith5 dunkel | Funkraum | Malachor. Die Techniker weigern sich, Euer Schiff zu betreten. Sie sagen, es fluestert.
bericht alle rm_schueler3 dunkel | Wache | Ihr wart beim Imperator? Verzeiht. Ich habe nicht gefragt.
bericht alle rm_schueler8 dunkel | Wache | Den Techniker haben wir auf die Krankenstation gebracht. Die Kandidatin hat nach ihm gefragt. Seltsam, nicht?
bericht alle rm_inq1 hell | Wache | Eine Zelle weniger zu fegen. (Er sieht dich an und dann schnell weg.)
bericht alle rm_inq1 dunkel | Funkraum | Vermerk: Die Nachtwache im Zellengang ist ab heute doppelt besetzt.
''')

# ================= v2.60 Leben als Inquisitor =================
import shutil; shutil.copy('/tmp/w/laufbahn.txt','laufbahn.txt')
d=open('dialoge_dienste.txt').read()
def halle(f,rang,jagd):
    o=['antwort rang1 | [Rang] Man hat meinen Namen genannt. | braucht laufbahn bef1','antwort rang2 | [Rang] Man hat meinen Namen genannt. | braucht laufbahn bef2',
       'antwort rang3 | [Rang] Man hat meinen Namen genannt. | braucht laufbahn bef3','antwort rang4 | [Rang] Daro Keth ist kein Hindernis mehr. | braucht laufbahn bef4',
       'antwort jagd | [Jagd] Zeig mir, was die Macht zeigt. | braucht laufbahn jagdfrei']
    k=[]
    for i,(t,a) in enumerate(rang,1):
        k+=['knoten rang%d'%i,'text '+t]+['antwort ende | %s | laufbahn %s'%(x,c) for x,c in a]
        if i==2:k.append('antwort start | Lass mich darueber nachdenken.')
    k+=['knoten jagd','text '+jagd[0]]+['antwort ende | $jspur%d | braucht laufbahn spur%d; laufbahn jagd%d'%(i,i,i) for i in (1,2,3)]
    k+=['antwort jagd_leer | Hier leuchtet nichts. | braucht nicht laufbahn spur1','antwort start | Spaeter.','knoten jagd_leer','text '+jagd[1],'antwort start | Verstanden.']
    return o,k
gi=halle('geber_gi',[
 ("Kandidaten tun, was man ihnen sagt. Du hast angefangen, vorher nachzudenken. Das ist lastig und nuetzlich. Du bist jetzt Akolyth. Such dir deine Beute selbst. Beschwer dich nicht, wenn sie beisst.".replace('lastig','laestig'),[("Danke, Grossinquisitor.",'rang')]),
 ("Zwoelf. Die Zahl war lange frei, und zwei haben darauf gewartet. Du hast einen Jedi gebracht. Er hat Ausreden gebracht. Leg deinen Namen hier ab, du bekommst ihn nicht zurueck. Wie soll man dich rufen?",[("Zwoelfter Bruder.",'bruder'),("Zwoelfte Schwester.",'schwester')]),
 ("Bisher haben wir dir die verlorenen Kinder ueberlassen. Es gibt noch ihre Lehrer. Ich kannte einige davon. (Pause.) Sie werden dir leidtun. Das ist ihre beste Waffe.",[("Nicht die beste, die sie haben.",'rang'),("Dann bin ich gewarnt.",'rang')]),
 ("Ich habe dem Laerm unten zugehoert, und dann der Stille. Gut. Keine Zahl steht jetzt mehr vor dir, nur noch ich. Denk nicht einmal daran. (Beinahe ein Laecheln.) Oder denk daran und lern etwas.",[("Ich diene der Festung.",'rang')])],
 ("(Er schliesst die Augen.) Angst hinterlaesst Spuren wie nasse Schuhe. Wo willst du suchen? Unter hundert Prozent musst du erst jemanden finden, der redet.",
  "Nichts, was hell genug waere. Erledige Auftraege, verhoer Leute, bring Gefangene zum Reden. Jeder von ihnen kennt noch einen."))
ve=halle('geber_verwalter',[
 ("Ein Umschlag von Lord Vader. Keine Anrede, das macht er nie. Ihr seid ab heute Akolyth und duerft Eure Ziele selbst waehlen. Bitte hier unterschreiben. Und hier.",[("(Unterschreiben.)",'rang')]),
 ("Die Zwoelf. Sie ist als einzige Spalte im Buch noch leer, und ich hasse leere Spalten. Euren alten Namen streiche ich. Lest ihn ruhig noch einmal. Was soll ich eintragen?",[("Zwoelfter Bruder.",'bruder'),("Zwoelfte Schwester.",'schwester')]),
 ("Neue Freigabe: Meister. Es gibt nicht mehr viele. Die Akten sind duenn, weil niemand zurueckkam, um sie zu fuellen. Bringt mir etwas Ausfuehrliches mit.",[("Ihr bekommt Eure Seiten.",'rang')]),
 ("Ich habe Kethkes Akte geschlossen. Verzeihung. Keths. (Er rueckt das Buch gerade.) Ueber Euch steht jetzt niemand mehr auf dieser Seite. Nur auf der naechsten steht Lord Vader.".replace('Kethkes','Daro Kets').replace('Verzeihung. Keths.','Verzeihung. Keths, mit h.'),[("Schliesst sie gut weg.",'rang')])],
 ("(Er dreht Euch das Buch hin.) Meldungen, Geruechte, eine zitternde Hand im Hafen. Unter hundert Prozent muesst Ihr erst jemanden zum Reden bringen. Wohin darf ich das Shuttle schicken?",
  "Keine Meldung, die den Treibstoff wert ist. Erledigt Auftraege, verhoert Leute, bringt Gefangene zum Reden. Jeder kennt noch einen."))
o,k=gi
# before the ordinary answers of the Grand Inquisitor's screens; screens at the end
d=d.rstrip('\n')+'\n\n# ================= v2.60 Leben als Inquisitor: Rang und Jagd (Halle), Zelle neun, Daro Keth =================\n'
d+=''.join('einfuegen geber_gi start %s\n'%x for x in o) if False else ''
a='einfuegen geber_gi start antwort inq_a | [Mission] Eine Zelle'; assert d.count(a)==1
d=d.replace(a,''.join('einfuegen geber_gi start %s\n'%x for x in o)+a)
d+=''.join('einfuegen geber_gi start %s\n'%x for x in k)
o,k=ve
i=d.index('dialog figur geber_verwalter'); a='antwort gi | Was wurde aus dem Grossinquisitor?\n'; j=d.index(a,i); d=d[:j]+'\n'.join(o)+'\n'+d[j:]
e=d.index('\n\ndialog figur geber_vader_nur',i); d=d[:e]+'\n'+'\n'.join(k)+d[e:]
d+='''
einfuegen befehl* start knoten besiegt
einfuegen befehl* start zufall (Auf den Knien, die Klinge ausser Reichweite.) Sie haben uns beigebracht, keine Angst zu haben. Ich glaube, sie hatten selbst welche.
einfuegen befehl* start zufall (Ringt nach Luft.) Du kaempfst wie einer von uns. Weisst du das eigentlich?
einfuegen befehl* start zufall Mach es kurz. Oder sag mir vorher, wie viele es noch sind. Ich habe so lange keinen mehr getroffen.
einfuegen befehl* start antwort ende | [Gefangen nehmen] Auf Nur wartet eine Zelle. | laufbahn fangen
einfuegen befehl* start antwort ende | [Toeten] (Du laesst die Klinge fallen.) | moral -4; laufbahn toeten
einfuegen befehl* start antwort ende | [Laufen lassen] Du warst nie hier. | moral +4; laufbahn laufen
einfuegen befehl* start antwort bes_wer | Wer warst du, bevor du gerannt bist?
einfuegen befehl* start knoten bes_wer
einfuegen befehl* start zufall Niemand Wichtiges. Ich habe im Tempel die Lampen gewartet. An dem Abend brannten alle.
einfuegen befehl* start zufall Padawan. Mein Meister hat mich in einen Schacht geschoben und den Deckel zugemacht. Ich habe gehoert, wie er sich umgedreht hat.
einfuegen befehl* start zufall Heilerin, Heiler, such dir etwas aus. Hier haben sie mich Mechaniker genannt. Es war ein gutes Leben.
einfuegen befehl* start antwort ende | [Gefangen nehmen] Auf Nur wartet eine Zelle. | laufbahn fangen
einfuegen befehl* start antwort ende | [Toeten] Jetzt bist du niemand mehr. | moral -4; laufbahn toeten
einfuegen befehl* start antwort ende | [Laufen lassen] Dann sei wieder niemand. Geh. | moral +4; laufbahn laufen

dialog figur haft_*
knoten start
text $jtext
antwort start2 | [Folterdroide] (Du nickst der schwarzen Kugel zu.) | moral -2; laufbahn schmerz
antwort start2 | [Macht] (Du legst zwei Finger an seine Schlaefe.) | moral -1; laufbahn macht
antwort start2 | [Reden] Keine Droiden heute. Nur wir zwei. | laufbahn reden
antwort start2 | [Luegen] Die anderen sind tot. Du bist der Letzte. | moral -1; laufbahn luege
antwort ende | (Die Zelle verlassen.)
knoten start2
text $jtext
antwort start2 | [Folterdroide] Noch einmal. | braucht laufbahn zug; moral -2; laufbahn schmerz
antwort start2 | [Macht] Halt still. Es geht schneller, wenn du nachgibst. | braucht laufbahn zug; moral -1; laufbahn macht
antwort start2 | [Reden] Erzaehl weiter. | braucht laufbahn zug; laufbahn reden
antwort start2 | [Luegen] Niemand wartet mehr auf dich. | braucht laufbahn zug; moral -1; laufbahn luege
antwort wahl | (Du hast, was es zu holen gab. Entscheiden.) | braucht nicht laufbahn ergebnis0
antwort ende | (Die Zelle verlassen.)
knoten fertig
text $jtext
antwort wahl | (Entscheiden.)
antwort ende | Nicht heute.
knoten muede
text $jtext
antwort ende | (Die Tuer schliessen.)
knoten wahl
text (Der Waerter wartet vor der Tuer mit einer Liste. Vier Spalten. Eine davon steht nicht darauf.)
antwort ende | [Inquisitorius] Zieht ihm Schwarz an. Er gehoert jetzt uns. | braucht laufbahn ergebnis2; moral -3; laufbahn rekrut
antwort ende | [Hinrichten] Bringt es zu Ende. | moral -4; laufbahn hinrichten
antwort ende | [Verlegen] Nach unten. Ich brauche die Zelle. | laufbahn verlegen
antwort ende | [Heimlich freilassen] (Du laesst die Tuer einen Spalt offen und nimmst die Wache mit.) | moral +6; laufbahn freilassen
antwort ende | Noch nicht.

dialog figur lauf_rivale
knoten neu
text (Er lehnt neben dem Tor, als gehoere es ihm.) Du bist also der andere Name auf der Liste. Daro Keth. Merk ihn dir, du wirst ihn oft hinter deinem lesen. Nein. Davor.
antwort neu2 | Welche Liste?
antwort ende | Wir werden sehen. | laufbahn rivgetroffen
knoten neu2
text Zwei Kandidaten, eine freie Zahl. Zwoelf. Wer zuerst genug Jedi bringt, bekommt sie. Der andere bekommt die Grube, sagt man. Ich habe noch nie hineingesehen. Du?
antwort ende | Einmal. Sie ist tief genug fuer dich. | laufbahn rivgetroffen
antwort ende | Moege der Bessere sie bekommen. | laufbahn rivgetroffen
knoten start
zufall Unentschieden. Ich schlafe schlecht bei Unentschieden.
zufall Ich war der Schnellste in meinem Clan im Tempel. Frag nicht, wie viele davon noch laufen.
zufall Hast du die Zelle neun gesehen? Sie putzen sie jeden Abend. Auch wenn keiner drin war.
antwort ende | Bis zur naechsten Jagd.
knoten vorn
zufall Geniess es. Wer vorn laeuft, hoert als Letzter, was hinter ihm passiert.
zufall Alle reden von dir. Beim Essen ist es jetzt richtig unterhaltsam. Ich esse allein.
antwort ende | Du bist langsam geworden, Keth.
antwort ende | (Weitergehen.)
knoten hinten
zufall Der Letzte hat noch deinen Namen gerufen. Nein, stimmt nicht. Er hat nach seiner Mutter gerufen. Aber ich war vor dir da.
zufall Du siehst muede aus. Kommt das vom Laufen oder vom Zuspaetkommen?
antwort ende | Der naechste gehoert mir.
antwort ende | (Weitergehen.)
knoten zwoelf
text (Er klatscht. Dreimal, langsam.) $jtitel. Klingt gut. Weisst du, was sie mir gegeben haben? Einen neuen Termin. (Leiser.) Sie haben mir einen Termin gegeben.
antwort ende | Nimm eine andere Zahl. | laufbahn rivgetroffen
antwort ende | Es war knapp, Keth. Das weiss jeder hier. | moral +1; laufbahn rivgetroffen
knoten fordert
text Bleib stehen. Ich habe nachgerechnet. Es gibt nur einen Weg, wie eine vergebene Zahl wieder frei wird. Er schaut weg, wenn wir es hier tun. Er schaut immer weg.
antwort ende | (Klinge zuenden.) Dann hoer auf zu rechnen. | laufbahn rivduell
antwort ende | Heute nicht.
knoten kniet
text (Er lacht, und es tut ihm weh.) Na los. Du bist die Zwoelf. Was bin ich dann? Los, sag es. Was bin ich dann?
antwort ende | [Toeten] Eine Zeile, die jemand durchstreicht. | moral -5; laufbahn rivtot
antwort ende | [Leben lassen] Einer, der mir etwas schuldet. Steh auf. | moral +4; laufbahn rivgnade
knoten schuld
zufall (Er macht dir Platz.) Meine Leute hoeren etwas, dann hoerst du es auch. Das war die Abmachung. Ich habe sie nicht vergessen. Ich vergesse gar nichts.
zufall Ich habe letzte Nacht in die Grube gesehen. Man sieht nichts. Das ist das Schlimme.
antwort ende | Halt die Ohren offen, Keth.
antwort ende | (Weitergehen.)

einfuegen holo_droide start knoten laufbahn
einfuegen holo_droide start text $jstand
einfuegen holo_droide start antwort laufbahn | Purge Trooper begleiten mich auf der Jagd: AN (ausschalten) | braucht laufbahn eskorte; laufbahn allein
einfuegen holo_droide start antwort laufbahn | Purge Trooper begleiten mich auf der Jagd: AUS (einschalten) | braucht laufbahn allein; laufbahn eskorte
einfuegen holo_droide start antwort start | Zurueck.
'''
a='einfuegen holo_droide start antwort m_reise | [Reisen]\n'; assert d.count(a)==1
d=d.replace(a,'einfuegen holo_droide start antwort laufbahn | [Leben als Inquisitor] | braucht laufbahn an\n'+a)
open('dialoge_dienste.txt','w').write(d)
