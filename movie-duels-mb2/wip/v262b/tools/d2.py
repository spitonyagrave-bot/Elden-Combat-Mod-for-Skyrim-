import re
O='/tmp/w/pk3/zzz_OpenWorld-v2.62/openworld/'
def rd(f): return open(O+f,encoding='latin-1',newline='').read().replace('\r\n','\n')
def wr(f,s): assert s.isascii(),f; open(O+f,'w',newline='').write(s.replace('\n','\r\n') if CR[f] else s)
CR={}
def ed(f,pairs):
    raw=open(O+f,encoding='latin-1',newline='').read(); CR[f]='\r\n' in raw; s=raw.replace('\r\n','\n')
    for a,b in pairs:
        if a is None: s=s.rstrip('\n')+'\n'+b; continue
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    s=''.join(c if ord(c)<128 else '?' for c in s) if not s.isascii() and False else s
    open(O+f,'w',encoding='latin-1',newline='').write(s.replace('\n','\r\n') if CR[f] else s)
# Jabba: no longer a guard outside
ed('duel_jabba.txt',[('held Jabba|jabba wache hutten name jabba_thron heisst Jabba der Hutte\n','# v2.62b: Jabba sitzt jetzt drinnen (ensembles_zivil.txt, jabba_hof). Genauer Platz: Holonetz, [Einrichten], Jabbas Palast\n'),
 ('npc gotal|Gran 1 wache hutten\n','npc ow_z_keldor_s|Gran 1 wache hutten\n')])
ed('spice.txt',[('ow_z_gotal_2','ow_z_keldor_2')])
# Malachor mission on the measured gorge map
s=rd('quests_raven.txt'); i=s.index('quest rm_sith5\n'); j=s.index('\n# ----',i); b=s[i:j]
n=b.replace('duel_malachor_trayus_academy','chasm')
n=n.replace('Malachor: Folge dem Fluestern des Holocrons in den Sith-Tempel.','Malachor: Das Imperium hat eine Grabungsstation in die Schlucht unter dem Sith-Tempel gebaut. Folge dem Fluestern des Holocrons.')
assert n!=b and n.count('chasm')==4,n.count('chasm')
ed('quests_raven.txt',[(b,n)])
open(O+'rm_sith5_stationen.txt','w',newline='').write('''# Malachor, Schlucht unter dem Tempel (Karte chasm): Orte aus der Karte gemessen, gleiche Wege wie rm_golf1 (v2.62b)
start 448 608 1432 0
station 1072 544 1433
station 96 -864 1433
station -368 -608 1429
station -1184 -224 1417
ziel -1984 64 1433
'''.replace('\n','\r\n'))
ed('szenen.txt',[('^3DAS FLUESTERN VON MALACHOR:^7 Steig in den Tempel hinab.','^3DAS FLUESTERN VON MALACHOR:^7 Geh durch die Grabungsstation zum Rand der Schlucht.'),
 ('sag spieler als Du | Malachor. Ein Friedhof von Jedi und Sith.','sag spieler als Du | Malachor. Ein Friedhof von Jedi und Sith. Und das Imperium graebt hier.')])
# crime scene = hunt
TAT=[(1,'2010_16','Coruscant, Unterwelt','ffa_ns_streets','Nar Shaddaa, Strassen','human_merc_key|human_merc','Varek Sool','Rodian2|Rodian','Nisk',
  'Der Schuss kam aus einem Meter. Varek Sool schiesst immer aus einem Meter. Er sagt, alles andere sei unhoeflich. Er sitzt auf Nar Shaddaa, in den Strassen.',
  'Der Tote hat mir dreissig Jahre lang Ausweise abgenommen. Es war nur Arbeit. Seine und meine.'),
 (2,'ffa_ns_streets','Nar Shaddaa, Strassen','duel_mos_espa','Tatooine, Mos Espa','Trandoshan','Gorrak','human_merc_key|Merchant','Dessa Vol',
  'Eine Kralle hat ihm die Marke vom Hals geschnitten. Nicht gerissen, geschnitten. Das macht nur Gorrak. Er sammelt sie. Such ihn in Mos Espa.',
  'Dreiundzwanzig Marken. Die vierundzwanzigste ist deine, sobald du blinzelst.'),
 (3,'duel_mos_espa','Tatooine, Mos Espa','2010_16a','Coruscant, Unterwelt am Tag','human_merc|human_merc_key','Leutnant Orrin Pell','Weequay2|Weequay','Tuk',
  'Du suchst einen Moerder. Ich verkaufe dir etwas Schlimmeres: Er hat selbst eine Marke. Leutnant Pell. Er arbeitet am Tag in der Unterwelt von Coruscant.',
  'Er wollte mich anzeigen. Meinen eigenen Mann. Weisst du, wie viele Familien von dem leben, was ich wegsehe?')]
q='\n# ================= v2.62b Der Tatort: aus dem Fund wird eine Jagd (Start: Dialog ens_leiche oder ens_gasse) =================\n'
d='\n# ================= v2.62b Der Tatort: Informanten und Moerder (quests_crew.txt, tatort1 bis tatort3) =================\n'
for n,im,imn,km,kmn,kt,kn,it,inn,hin,rede in TAT:
    q+=f'''
quest tatort{n}
titel {['','Ein Schuss aus der Naehe','Die fehlende Marke','Einer von ihnen'][n]}
aera alle
figur tat_info{n} {it} {im} buerger keine ab 1 bis 1 einzig heisst Informant {inn}
figur tat_taeter{n} {kt} {km} wache keine ab 2 bis 2 einzig heisst {kn}
ziel 1 rede tat_info{n} | Dem Toten fehlt die Dienstmarke. Der Informant {inn} weiss, wer Marken sammelt. Er steht hier: {imn}.
ziel 2 toete tat_taeter{n} | {kn} ist dein Mann. Finde ihn: {kmn}. Lebend oder tot.
ziel 3 text | Die Marke des Toten.
ende hell | {kn} sitzt. Die Marke liegt wieder dort, wo sie hingehoert. | credits +450; moral +4
ende dunkel | {kn} ist tot. Niemand hat gefragt, wer es war. | credits +300; moral -2
'''
    d+=f'''
dialog figur tat_info{n}
knoten start
zufall (sieht an dir vorbei) Du riechst nach einem Tatort. Stell dich nicht so nah hin.
zufall Ich lehne hier nur. Lehnen ist erlaubt.
antwort name | Einem Toten fehlt die Marke. Wer sammelt so etwas? (40 Credits) | credits -40; quest tatort{n} 2
stil jedi,orden,exil | [Machttrick] Du willst mir den Namen sagen. | moral +1; quest tatort{n} 2
stil sith,inquisitor | [Drohen] Der Naechste ohne Marke koenntest du sein. | moral -2; quest tatort{n} 2
antwort bitte | Er hatte Familie. Ich will nur wissen, wer es war.
antwort ende | Ich komme wieder.
knoten bitte
text (Lange Pause.) Familie. Du bist der Erste, der das Wort benutzt. Die anderen haben gefragt, was es wert ist.
antwort name | Also? | moral +1; quest tatort{n} 2
antwort start | Dann eben anders.
knoten name
text {hin}
antwort ende | Du hast mich nie gesehen. | abgang
antwort ende | Danke. | abgang

dialog figur tat_taeter{n}
knoten start
text (sieht deine Haende an, nicht dein Gesicht) Du kommst wegen dem Toten.
antwort warum | Warum er?
antwort mit | Du kommst mit. Lebend.
antwort geld | Was ist mein Schweigen wert?
antwort kampf | Genug geredet.
knoten warum
text {rede}
antwort mit | Das erzaehlst du dem Richter.
antwort geld | Und was ist dir mein Schweigen wert?
antwort kampf | Falsche Antwort.
knoten mit
text (Die Hand geht langsam zur Waffe.) Und wenn der Richter mein Freund ist?
antwort gefasst | [Ueberzeugen] Dann nenn mir seinen Namen auch. | abgang; quest tatort{n} ende hell
stil jedi,orden,exil | [Machttrick] Du legst die Waffe weg und gehst zur Wache. | abgang; quest tatort{n} ende hell
stil sith,inquisitor | [Drohen] Ich bin nicht der Richter. | abgang; quest tatort{n} ende hell
antwort kampf | (Schneller ziehen.)
knoten gefasst
text (Er laesst die Waffe fallen. Sie klingt leichter, als sie aussieht.) Du hast keine Ahnung, wen du da weckst.
antwort ende | Doch. | abgang
knoten geld
text (Ein duennes Laecheln.) Sechshundert. Und wir haben uns nie getroffen.
antwort ende | (Nehmen.) | credits +600; moral -4; abgang; quest tatort{n} gescheitert
antwort kampf | Ich habe es mir anders ueberlegt.
knoten kampf
text Das hat er auch gesagt.
antwort ende | ... | kampf
'''
q=q.replace('ziel 3 text | Die Marke des Toten.\n','')
ed('quests_crew.txt',[(None,q)])
gas=''
for n in(1,2,3):
    b=("braucht quest tatort%d fertig; "%(n-1) if n>1 else "")+f'braucht quest tatort{n} offen; '
    gas+=f'antwort tat{n} | [Bestechen] Dem Toten fehlt die Marke. Wer nimmt Marken mit? (40 Credits) | {b}credits -40; quest tatort{n} 2\n'
    gas+=f'antwort tat{n} | [Beruhigen] Ich bin nicht von hier. Ich verrate niemanden. | {b}braucht moral 3; moral +1; quest tatort{n} 2\n'
gk=''
for n,im,imn,km,kmn,kt,kn,it,inn,hin,rede in TAT:
    gk+=f'''
knoten tat{n}
text (fluestert) {kn}. Mehr sage ich nicht. {kmn}. Und du hast das nicht von mir.
antwort ende | (Nicken.)
'''
lei=''.join(f'antwort marke{n} | (Seine Marke fehlt. Den Spuren nachgehen.) | {"braucht quest tatort%d fertig; "%(n-1) if n>1 else ""}braucht quest tatort{n} offen; quest tatort{n} 1\n' for n in(1,2,3))
lk=''.join(f'''
knoten marke{n}
text (In seiner Tasche steckt ein Zettel mit einem Namen: {inn}. Darunter: {imn}. Er wollte dort jemanden treffen.)
antwort ende | (Den Zettel einstecken.)
''' for n,im,imn,km,kmn,kt,kn,it,inn,hin,rede in TAT)
ed('dialoge_dienste.txt',[
 ('zufall (fluestert) Der Informant weiss mehr. Er lehnt immer an einer Wand.\n','zufall (fluestert) Sieh dir den Toten genau an. Etwas fehlt. Mehr sage ich nicht.\n'),
 ('antwort mehr | [Bestechen] Vielleicht hilft das deinem Gedaechtnis. (15 Credits)',gas+'antwort mehr | [Bestechen] Vielleicht hilft das deinem Gedaechtnis. (15 Credits)'),
 ('zufall (fluestert) Sieh dir','zufall (fluestert) Sieh dir'),
 ('text (Ein paar Credits und eine Energiezelle. Seine Dienstmarke fehlt.)\n','text (Ein paar Credits und eine Energiezelle. Seine Dienstmarke fehlt.)\n'+lei),
 ('text (Ein einzelner Schuss aus der Naehe. Er kannte den Schuetzen, oder er hat ihn nicht kommen sehen.)\n','text (Ein einzelner Schuss aus der Naehe. Er kannte den Schuetzen, oder er hat ihn nicht kommen sehen. Am Hals ein sauberer Schnitt: Jemand hat die Dienstmarke mitgenommen.)\n'+lei),
 ('knoten ruhe\ntext (Hinter dir hoert',lk.lstrip('\n')+'\nknoten ruhe\ntext (Hinter dir hoert'),
 ('\ndialog ens_leiche\n',gk+'\ndialog ens_leiche\n'),
 # Jabba menu
 ('einfuegen holo_droide start antwort ens_menue | Stille Szenen\n','einfuegen holo_droide start antwort ens_menue | Stille Szenen\neinfuegen holo_droide start antwort jabbaplatz | Jabbas Palast: Wer steht wo? | braucht karte duel_jabba\n'),
 ('einfuegen holo_droide start knoten ens_menue\n','''einfuegen holo_droide start knoten jabbaplatz
einfuegen holo_droide start text Stell dich genau auf den Platz und schau in den Raum hinein. Dann waehlen. Bleibt fuer immer so gespeichert.
einfuegen holo_droide start antwort ende | Hier sitzt Jabba, die zwei Taenzerinnen neben ihm. | ensemble platz jabba_hof
einfuegen holo_droide start antwort ende | Hier ist die Band-Ecke, zwei Taenzerinnen. | ensemble platz band_ecke
einfuegen holo_droide start antwort m_werk | Zurueck.
einfuegen holo_droide start knoten ens_menue
'''),
])
# holonet call: only where she is
s=rd('dialoge_dienste.txt')
# Ila: lessons, talk about them, clothes, blade
les='''antwort lektion1 | [Lektion 1: Zorn] Zeig mir deine Wut. | braucht nicht wert schueler_lektion 1
antwort nach1 | [Lektion 1 besprechen] Was hast du beim Kampf gespuert? | braucht wert schueler_lektion 1; braucht nicht wert ila_nach 1
antwort lektion2 | [Lektion 2: Wuergen] Heute lernst du, mit der Macht zuzupacken. | braucht wert schueler_lektion 1; braucht wert ila_nach 1; braucht nicht wert schueler_lektion 2
antwort nach2 | [Lektion 2 besprechen] Du hast gezoegert, als du zugedrueckt hast. | braucht wert schueler_lektion 2; braucht nicht wert ila_nach 2
antwort lektion3 | [Lektion 3: Klingenform] Deine Klinge ist zu brav. | braucht wert schueler_lektion 2; braucht wert ila_nach 2; braucht nicht wert schueler_lektion 3
antwort nach3 | [Lektion 3 besprechen] Du hast dein Schwert losgelassen. Freiwillig. | braucht wert schueler_lektion 3; braucht nicht wert ila_nach 3
'''
kn='''knoten lektion1
text Wut? Die Jedi haben sie mir ausgetrieben. Holt sie wieder heraus, Meister. Kaempft gegen mich.
antwort ende | (Klinge zuenden. Uebungskampf bis zur Haelfte ihrer Kraft.) | schueler uebung 1
antwort start | Spaeter.
knoten lektion2
text Ich habe Euch gesehen. Wie Ihr die Kehle eines Mannes zudrueckt, ohne ihn zu beruehren. Zeigt es mir.
antwort ende | (Uebungskampf. Halte stand, bis sie es begreift.) | schueler uebung 2
antwort start | Spaeter.
knoten lektion3
text Meister Toren sagte: die Klinge ist ein Teil von dir. Ich will, dass sie fliegt.
antwort ende | (Uebungskampf. Zeig ihr Juyo.) | schueler uebung 3
antwort start | Spaeter.
knoten nach1
text (Sie reibt sich das Handgelenk.) Ich dachte, Wut ist laut. Aber es war ganz still. Als haette jemand im Tempel endlich alle Tueren zugemacht.
antwort nach1a | Merk dir diese Stille. Sie gehoert dir. | wert ila_nach =1; schueler treueplus 1
antwort nach1b | An wen hast du gedacht?
antwort nach1c | Still ist zu wenig. Naechstes Mal will ich dich hassen sehen. | wert ila_nach =1; schueler treueplus -1; moral -2
knoten nach1a
text (Sie nickt, langsam.) Mir hat noch nie jemand etwas geschenkt, das ich schon hatte. Wann ist die naechste Lektion, Meister?
antwort start | Sobald du bereit bist.
knoten nach1b
text An Toren. Wie er mir die Schuhe zubindet. (Ihre Stimme wird hart.) Er wusste, dass er nicht nachkommt. Er haette es sagen koennen.
antwort start | Dann sag du es immer. Auch mir. | wert ila_nach =1; schueler lichtplus 1; schueler treueplus 1
antwort start | Er hat dich belogen. Ich tue das nicht. | wert ila_nach =1; schueler treueplus 1
knoten nach1c
text Ja, Meister. (Sie sieht auf Eure Kehle. Nur einen Moment.)
antwort start | (Es bemerken und schweigen.)
knoten nach2
text (Sie schaut auf ihre eigene Hand.) Man spuert den Puls. Das hat mir keiner gesagt. Er klopft einem in die Finger, als wollte er hinaus.
antwort nach2a | Das hoert auf. | wert ila_nach =2; schueler treueplus 1; moral -1
antwort nach2b | Es soll nicht aufhoeren. Wer es nicht mehr spuert, drueckt aus Gewohnheit. | wert ila_nach =2; schueler lichtplus 1; schueler treueplus 1
antwort nach2c | Hast du deshalb losgelassen?
knoten nach2a
text Hat es bei Euch aufgehoert? (Sie wartet die Antwort nicht ab.) Ich dachte es mir.
antwort start | (Schweigen.)
knoten nach2b
text (Leise.) Das haette Toren auch gesagt. Er haette nur nicht zugegeben, woher er es weiss.
antwort start | Uebe es. An Steinen.
knoten nach2c
text Nein. Ich habe losgelassen, weil ich nicht wollte, dass Ihr seht, wie leicht es ging.
antwort start | Ich habe es gesehen. | wert ila_nach =2; schueler treueplus 2
knoten nach3
text Einen Herzschlag lang war ich ohne Waffe. Zum ersten Mal seit zehn Jahren. (Sie lacht, kurz und erschrocken.) Und es war Euer Rucken, den ich dabei gesehen habe.
antwort nach3a | Und du hast nicht geworfen. | wert ila_nach =3; schueler treueplus 2
antwort nach3b | Beim naechsten Mal drehe ich mich um. | wert ila_nach =3; schueler treueplus -1
antwort nach3c | Warum nicht?
knoten nach3a
text Nein. (Sie haengt das Schwert an den Guertel.) Ich habe es mir gemerkt, Meister. Dass ich nicht wollte.
antwort start | Ich auch.
knoten nach3b
text Gut. (Ihr Blick bleibt auf Euch.) Dann seid Ihr kluger, als ich dachte.
antwort start | ...
knoten nach3c
text Weil dann niemand mehr da waere, der fragt, was ich gespuert habe.
antwort start | (Ihr die Hand auf die Schulter legen.) | wert ila_nach =3; schueler treueplus 1; schueler lichtplus 1
antwort start | Dann bin ich nuetzlich. Vorerst. | wert ila_nach =3; schueler treueplus 1
'''.replace('Rucken','Ruecken').replace('kluger','klueger')
aus='''knoten aussehen
text %s
antwort kleid | Deine Kleidung.
antwort klinge | Die Farbe deiner Klinge.
antwort start | Bleib, wie du bist.
knoten kleid
text %s
antwort ende | Die alte Ruestung. | schueler kleid 1
antwort ende | Das, was du bei unserer ersten Begegnung getragen hast. | schueler kleid 2
antwort aussehen | Zurueck.
knoten klinge
text %s
antwort klinge | Rot. | schueler klinge 1
antwort klinge | Orange. | schueler klinge 2
antwort klinge | Gelb. | schueler klinge 3
antwort klinge | Gruen. | schueler klinge 4
antwort klinge | Blau. | schueler klinge 5
antwort klinge | Violett. | schueler klinge 6
antwort klinge | Weiss. | schueler klinge 7
antwort start | So bleibt sie.
'''
dk=aus%('(Sie sieht an sich herunter.) Ihr habt etwas auszusetzen, Meister?','Es haengt beides noch in der Koje. Das eine fluestert. Das andere riecht nach Rauch.','(Sie zuendet die Klinge und haelt sie zwischen Euch.) Welche Farbe hat Gehorsam?')
hl=aus%('(Sie grinst.) Endlich. Ich trage das seit drei Planeten.','Such dir was aus. Aber wenn du lachst, schlaeft der Schraubenschluessel in deiner Koje.','(Sie dreht die Klinge im Licht.) Toren sagte, der Kristall sucht sich die Farbe aus. Meiner ist da nicht so streng.')
ed('dialoge_dienste.txt',[
 ('antwort schiff | Gewoehnst du dich an das Schiff?\n','antwort schiff | Gewoehnst du dich an das Schiff?\n'+les+'antwort aussehen | Aendern wir etwas an dir. (Kleidung, Klinge)\n'),
 ('antwort start | Aus dir ist etwas geworden. | wert ila_k =3; schueler treueplus 1\nknoten lob\n','antwort start | Aus dir ist etwas geworden. | wert ila_k =3; schueler treueplus 1\n'+kn+dk+'knoten lob\n'),
 ('antwort lektion | Ueben wir. | braucht nicht wert schueler_lektion 3\n','antwort lektion | Ueben wir. | braucht nicht wert schueler_lektion 3\nantwort aussehen | Neue Kleidung? Andere Klinge?\n'),
 ('knoten lektion\ntext Mit echten Klingen?',hl+'knoten lektion\ntext Mit echten Klingen?'),
])
ins='\n# ================= v2.62b Ila im Versteck und unterwegs: Lektionen besprechen, Lektion 2 ohne Mission davor =================\nersetzen schueler_versteck start\n'
alt='''text (Ila Shen wartet mitten im Raum, die Klinge aus.) Meister. Hier hoert uns niemand.
'''+les+'''antwort reden | Reden wir.
antwort aussehen | Aendern wir etwas an dir. (Kleidung, Klinge)
antwort ende | Folge mir. | schueler folgen
antwort ende | Warte hier. | schueler versteck
antwort ende | (Gehen.)
'''
nk=kn[kn.index('knoten nach1\n'):]
ins+=''.join('einfuegen schueler_versteck start '+l+'\n' for l in (alt+nk+dk).strip('\n').split('\n'))
nur=''.join(l+'\n' for l in les.split('\n') if l.startswith('antwort nach'))
ins+=''.join('einfuegen schueler start '+l+'\n' for l in (nur+nk).strip('\n').split('\n'))
ed('dialoge_dienste.txt',[(None,ins+d+'''
# ================= v2.62b Jabba auf seinem Sitz =================
dialog jabba_hof
knoten start
zufall (Tiefes Lachen. Der Droide uebersetzt.) Der maechtige Jabba sagt: Du stehst auf seinem Lieblingsteppich. Es gibt darunter eine Klappe.
zufall (Der Droide uebersetzt.) Der grosse Jabba fragt, ob du Geschenke bringst oder Ausreden.
zufall (Er schiebt sich etwas Lebendiges in den Mund.) Der Droide uebersetzt nicht.
anrede orden,jedi,exil | (Der Droide uebersetzt.) Der grosse Jabba sagt: Auf ihn wirken deine Tricks nicht. Er wuerde trotzdem gern zusehen.
anrede sith,inquisitor | (Der Droide uebersetzt.) Jabba sagt: Dein Herr schuldet ihm noch einen Mond. Er scherzt. Glaubt der Droide.
anrede jaeger,syndikat | (Der Droide uebersetzt.) Jabba sagt: Ah. Jemand, der weiss, was Dinge kosten. Mein Vermittler hat Arbeit.
antwort arbeit | Ich suche Arbeit.
antwort tribut | [Tribut] Ein Geschenk fuer den maechtigen Jabba. (200 Credits) | credits -200; ruf hutten +4; einmal
antwort klappe | Was ist unter der Klappe?
antwort ende | (Verbeugen und gehen.)
knoten arbeit
text (Der Droide uebersetzt.) Der Vermittler steht im Palast. Er bezahlt. Jabba erinnert sich nur an die, die nicht liefern.
antwort start | Verstanden.
knoten tribut
text (Ein zufriedenes Grollen.) Der Droide sagt: Das bedeutet, du darfst heute auch wieder hinausgehen.
antwort start | Wie grosszuegig.
knoten klappe
text (Das Lachen laesst den Becher auf dem Tisch tanzen.) Der Droide zoegert. Er sagt: Der grosse Jabba bietet an, es dir zu zeigen.
antwort start | Ein andermal.
''')])
