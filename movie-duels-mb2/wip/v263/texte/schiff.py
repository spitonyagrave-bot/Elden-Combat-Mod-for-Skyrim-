# Knoten fuer die Dialoge an Bord: DIALOG -> Text, wird vor dem naechsten "dialog" eingefuegt
AUGEN_D = [ # zornig, still, neugierig, verletzt   (dunkle Ila)
"(Sie sieht dich an, ohne zu blinzeln. Der Kiefer mahlt. Der Daumen liegt auf dem Zuender und bewegt sich nicht.)",
"(Ihr Blick geht durch dich hindurch, an einen Ort, den es nicht mehr gibt. Die Haende liegen offen auf den Knien.)",
"(Ihre Augen folgen jeder deiner Bewegungen, schnell und hell. Sie hat eine Frage und tut so, als haette sie keine.)",
"(Sie sieht dich an und sofort wieder weg. Der Riemen am Handgelenk ist fest gezogen. Die Haut darunter ist weiss.)"]
AUGEN_H = [
"(Sie sieht dich an. Zu lange. Drei Schraubenschluessel haengen in der Luft, und keiner davon zittert.)",
"(Sie sieht aus dem Fenster, auch wenn da gerade keines ist. Sie atmet so leise, dass du es zaehlen kannst.)",
"(Ihre Augen sind ganz wach. Sie lehnt sich vor und merkt nicht, dass ihr Tee ueberlaeuft.)",
"(Sie laechelt. Nur mit dem Mund. Die Augen haben aufgehoert mitzumachen, irgendwann heute Morgen.)"]
# Antworten: (Text je Laune, richtig?)  Ton: herausfordern, schweigen, zuhoeren, fordern
TON_D = [
 [("Dann schlag zu. Ich weiche nicht aus.",1),("(Schweigen und warten.)",0),("Erzaehl. Ich habe Zeit.",0),("Sag es. Sofort. Das ist ein Befehl.",0)],
 [("Traeumst du? Zeig mir, dass du wach bist.",0),("(Dich neben sie setzen. Nichts sagen.)",1),("Woran denkst du?",0),("Reiss dich zusammen.",0)],
 [("Traust du dich nicht?",0),("(Schweigen und warten.)",0),("Frag. Ich antworte dir ehrlich.",1),("Zurueck an die Arbeit.",0)],
 [("Bist du schwach geworden?",0),("(Schweigen und weggehen.)",0),("Wenn du reden willst, bin ich vorn.",0),("Sieh mich an. Wer war das?",1)]]
TON_H = [
 [("Wirf sie. Alle drei. Ich halte das aus.",1),("(Schweigen und warten.)",0),("Willst du darueber reden?",0),("Beruhige dich.",0)],
 [("Wetten, ich bringe dich zum Lachen?",0),("(Dich daneben setzen. Nichts sagen.)",1),("Was ist los?",0),("Komm, es gibt zu tun.",0)],
 [("Na, traust du dich nicht?",0),("(Schweigen und warten.)",0),("Du hast eine Frage. Stell sie, ich hoere zu.",1),("Spaeter, Ila.",0)],
 [("Du siehst furchtbar aus.",0),("(Ihr Zeit lassen und gehen.)",0),("Ich bin da, falls du etwas brauchst.",0),("Nein. Nicht dieses Laecheln. Was ist passiert?",1)]]
FALSCH_D = ["(Etwas schliesst sich in ihrem Gesicht.) Wie Ihr meint, Meister.",
 "(Sie steht auf. Leise. Das ist schlimmer als laut.) Es war nichts.",
 "(Sie blinzelt, und die Frage ist fort.) Verzeiht. Ich habe Euch aufgehalten.",
 "(Sie zieht den Aermel ueber das Handgelenk.) Es ist verheilt."]
FALSCH_H = ["(Alle drei Schraubenschluessel fallen gleichzeitig.) Schon gut. Vergiss es.",
 "(Sie blinzelt, als haette jemand das Licht angemacht.) Hm? Nein. Alles gut.",
 "(Sie lehnt sich zurueck und entdeckt den Tee.) Ach, nicht so wichtig.",
 "(Das Laecheln wird breiter. Es wird nicht besser.) Mir geht es wunderbar. Frag morgen noch mal."]
BAND_D = [
"Auf Nur haben sie mir gesagt, ich solle an etwas denken, das ich hasse. Ich habe an Suppe gedacht. Sie waren sehr zufrieden mit mir. (Pause.) Es war gute Suppe. Darum ging es ja.",
"Ich zaehle Euch. Eure Schritte, wenn Ihr nachts geht. Elf bis zur Luke, elf zurueck. Einmal waren es nur neun. Ich stand schon mit dem Schwert im Gang.",
"Der Erste, den ich getoetet habe, hat sich bedankt. Er war so muede vom Laufen. Ich habe es nie gemeldet. In meinem Bericht steht: Er hat gekaempft wie ein Loewe. Das schuldete ich ihm.",
"Sie nennen einen auf Nur nicht mehr beim Namen. Nach einem Jahr habe ich ihn an die Wand geschrieben, hinter das Bett. Ila. Drei Buchstaben. Jemand hat darunter geschrieben: Ich auch.",
"Manchmal sehe ich Toren in der Menge. Ich folge ihm dann. Es ist immer ein Baecker oder ein Pilot. Beim letzten Mal habe ich ein Brot gekauft, damit er sich nicht wundert.",
"Ihr habt im Kampf einmal Euren Ruecken an meinen gelehnt. Eine Sekunde. Ihr habt es sicher vergessen. (Sie sieht auf ihre Haende.) Ich habe seitdem nicht mehr an die Tuer gedacht.",
"Wenn ich wuetend bin, hoere ich ihn nicht mehr. Toren. Das ist der Grund. Nicht die Kraft. Es ist nur dort still. Ihr duerft das niemandem sagen.",
"Ich habe nachgelesen, wie Meister ihre Schueler verlieren. Es gibt drei Arten. Tod, Verrat und Abschied. Ich habe nach einer vierten gesucht. Ich suche noch.",
"Als sie Euch getroffen haben, neulich, war ich nicht wuetend. Ich hatte Angst. Wie ein Kind. Ich dachte, das haetten sie mir herausgeschnitten. (Leise.) Es war so laut, Meister.",
"(Sie nimmt den alten Riemen vom Handgelenk. Zum ersten Mal.) Er hat mich weggeschickt, damit ich lebe. Ihr habt mich behalten, damit ich etwas bin. Ich brauche beides nicht mehr zu beweisen. Hier. Tragt Ihr ihn. Einer von uns muss sich erinnern."]
BAND_H = [
"Ich habe jeden Morgen Angst, dass ich aufwache und ihr seid weg. Also wache ich zuerst auf. Deshalb gibt es bei uns immer Tee. Jetzt weisst du es. Verrate es Jarek nicht, er denkt, ich bin fleissig.",
"In der Molkerei habe ich mit den Kannen geredet. Eine hat besser zugehoert als die anderen. Als ich weitermusste, habe ich mich von ihr verabschiedet. Ich glaube, das war der Tag, an dem ich fast verrueckt geworden bin.",
"Ich habe einmal ein Kind gesehen, das einen Stein schweben liess. Auf dem Markt. Ich haette hingehen muessen. Ich bin weitergegangen. (Sie reibt sich das Kinn.) Es hatte rote Schuhe. Ich sehe immer noch auf Schuhe.",
"Weisst du, was mir am Tempel fehlt? Nicht die Meister. Der Streit, wer den Besen nimmt. Ich haette nie gedacht, dass man einen Besen vermissen kann. (Pause.) Wir haben hier keinen Besen. Ich habe nachgesehen.",
"Toren hat geschnarcht. Ein Ratsmitglied hat sich einmal beschwert. In den ersten Naechten danach konnte ich nicht schlafen, weil es so still war. Du schnarchst uebrigens auch. Bitte hoer nie damit auf.",
"Ich habe dein Schwert repariert. Letzte Woche, als du geschlafen hast. Der Griff war locker. Ich habe es nicht gesagt, weil ich dann haette erklaeren muessen, warum ich es ueberhaupt in der Hand hatte. Es war so warm.",
"Wenn alle lachen, am Tisch, dann muss ich manchmal kurz raus. Nicht, weil es traurig ist. Ich muss nur nachsehen, ob es draussen noch genauso klingt. Ob es echt ist. (Sie nickt.) Es ist jedes Mal echt.",
"Ich bin gelaufen, weil er es gesagt hat. Zehn Jahre lang war das meine ganze Entschuldigung. Aber ich waere auch ohne ihn gelaufen. Ich hatte Angst. (Sie atmet aus.) Das habe ich noch nie laut gesagt. Das Schiff steht noch.",
"Ich habe von der Molkerei getraeumt, und du warst da. Du hast geklopft. Und ich habe aufgemacht. Einfach so. Ich bin aufgewacht und musste lachen, weil es gar kein besonderer Traum war. Ich hatte noch nie einen nicht besonderen.",
"(Sie haelt dir die Hand hin. Auf der Handflaeche liegt ein kleiner Schraubenschluessel, der, der immer faellt.) Der heisst Ila. Wenn ich einmal nicht da bin, lass ihn schweben. Er faellt. Das macht nichts. Dann hebst du ihn auf. Das ist schon alles. Das war immer schon alles."]
DANK_D = ["(Nicken.)","Elf hin, elf zurueck.","Er waere stolz auf den Bericht.","Ila. Ich vergesse ihn nicht.","War es gutes Brot?","Ich habe es nicht vergessen.","Von mir erfaehrt es keiner.","Dann suchen wir zusammen.","Laut ist gut.","(Den Riemen anlegen.)"]
DANK_H = ["Der Tee ist gut.","Was hat die Kanne gesagt?","Wir achten ab jetzt beide auf Schuhe.","Ich besorge uns einen Besen.","Ich schnarche nicht.","Es gehoert auch dir.","Sag mir das naechste Mal Bescheid. Ich komme mit.","Es steht noch. Ich auch.","Ich klopfe immer.","(Ihre Hand um den Schraubenschluessel schliessen.)"]

def ila(dunkel):
    A,T,F,B,D = (AUGEN_D,TON_D,FALSCH_D,BAND_D,DANK_D) if dunkel else (AUGEN_H,TON_H,FALSCH_H,BAND_H,DANK_H)
    start=[f"antwort laune{i} | (Sieh ihr in die Augen.) | braucht leben laune{i}" for i in range(1,5)]
    o=[]
    for i in range(4):
        o+= [f"knoten laune{i+1}", "text "+A[i]]
        for j in (2,0,3,1): # immer dieselbe Reihenfolge: zuhoeren, herausfordern, fordern, schweigen
            t,r=T[i][j]
            if r:
                for n in range(1,11):
                    c = [] if n==1 else [f"braucht wert ila_band {n-1}"]
                    o.append(f"antwort band{n} | {t} | "+"; ".join(c+[f"braucht nicht wert ila_band {n}"]))
            else:
                o.append(f"antwort falsch{i+1} | {t} | leben zu")
        o+= [f"knoten falsch{i+1}", "text "+F[i], "antwort ende | (Sie in Ruhe lassen.)", "antwort start | Reden wir ueber etwas anderes."]
    for n in range(10):
        o+= [f"knoten band{n+1}", "text "+B[n], f"antwort start | {D[n]} | leben band {n+1}"]
    return start,o

TAT = {}
def tat(d, wort, texte, antworten, extra=""):
    TAT.setdefault(d,[]).append("knoten tat_"+wort+"\n"+"\n".join(("zufall " if len(texte)>1 else "text ")+t for t in texte)+"\n"+"\n".join("antwort "+a for a in antworten)+("\n"+extra.strip() if extra else ""))

S="schueler_schiff"
tat(S,"r5",["(Ila kniet vor der R5-Einheit, eine Klappe ist offen.) Er hat einen Befehl in sich, den er nicht versteht. Ich kenne das. Haltet Ihr kurz die Lampe, Meister?","(Funken. Ila flucht in einer Sprache, die auf Nur niemand spricht.) Er beisst. Ich mag ihn."],
 ["tr5 | (Die Lampe halten.) | schueler treue 1; einmal","start | Lass das den Droiden machen."],"""
knoten tr5
text (Sie arbeitet lange, ohne zu reden. Einmal sieht sie auf eure Haende, die beide im selben Licht liegen.) So. Jetzt piept er wieder falsch. Das ist richtig so.
antwort start | Gute Arbeit.
antwort ende | (Gehen.)""")
tat(S,"sterne",["(Ila steht im Cockpit und dreht sich nicht um.) Einer davon ist schon tot. Das Licht weiss es nur noch nicht. Ich stelle mir vor, dass es ihm auch keiner sagt.","(Ihr Gesicht ist im Glas, ueber den Sternen.) Von hier sieht man nicht, wem was gehoert."],
 ["ts | (Dich neben sie stellen.) | schueler treue 1; einmal","start | Hast du Zeit?","ende | (Sie allein lassen.)"],"""
knoten ts
text (Lange nichts.) Toren kannte alle Namen. Ich habe sie vergessen. Also habe ich neue vergeben. Der da heisst Riemen. Der da heisst Suppe. Der grosse heisst nicht. Der wartet noch.
antwort start | Gib ihm irgendwann einen.""")
tat(S,"meditation",["(Ila kniet. Um sie herum liegt der Staub in einem perfekten Kreis.) Ihr koennt reden, Meister. Ich hoere auch so zu.","(Ihre Lippen bewegen sich. Es ist kein Jedi-Vers. Es ist auch keiner von den anderen.)"],
 ["tm | (Dich ihr gegenueber hinknien.) | schueler lichtplus 1; einmal","start | Steh auf. Ich muss mit dir sprechen.","ende | (Leise gehen.)"],"""
knoten tm
text (Euer Atem wird gleich. Etwas in ihr schlaegt gegen eine Tuer, einmal, zweimal. Dann hoert es auf.) Ihr wart gerade sehr laut, Meister. Innen. Ich habe nichts gehoert. Fast nichts.
antwort start | Behalt es fuer dich.""")
tat(S,"waffe",["(Ila hat ihr Schwert zerlegt. Der Kristall liegt auf einem Tuch, sie beruehrt ihn nicht.) Er hoert auf zu summen, wenn ich zu lange hinsehe. Als ob er sich schaemt."],
 ["tw | Er schaemt sich nicht. Er wartet. | schueler treue 1; einmal","start | Setz ihn wieder ein."],"""
knoten tw
text (Sie legt ihn zurueck. Er summt.) Hm. Vor Euch macht er es sofort.
antwort start | Er kennt mich.""")
tat(S,"uebung",["(Ila uebt. Der Schnitt endet jedes Mal an derselben Stelle, auf Halshoehe.) Ich brauche keinen Gegner. Ich habe mir einen gemerkt."],
 ["tu | Wen?","start | Genug fuer heute."],"""
knoten tu
text (Die Klinge steht still.) Er wechselt. Frueher war es der, der Toren geholt hat. Heute morgen war es kurz ich.
antwort start | Dann lass sie leben. | schueler lichtplus 1; einmal
antwort start | Dann triff. | schueler treue 1; moral -1; einmal""")
tat(S,"schlaf",["(Ila schlaeft im Sitzen, das Schwert im Schoss. Ein Auge geht auf.) Ich bin wach. (Sie war es nicht.)"],
 ["ende | Schlaf weiter. | schueler treue 1; einmal","start | Aufstehen."])
S="ila_schiff"
tat(S,"r5",["(Nur Ilas Fuesse sehen unter der R5-Einheit hervor.) Reich mir das Ding. Nein, das andere Ding. Das da. Er sagt, du sollst nicht so hinsehen, er sei nicht angezogen."],
 ["tr5 | (Ihr das andere Ding reichen.) | schueler treue 1; einmal","start | Lebt er noch?"],"""
knoten tr5
text (Ein Knall, ein Pfiff, viel Rauch. Ila rollt hervor, schwarz bis zu den Ohren, und strahlt.) Er kann jetzt ein Lied! Nur eins. Und er kann nicht mehr damit aufhoeren.
antwort start | Grossartig.
antwort ende | (Mitsummen und gehen.)""")
tat(S,"sterne",["(Ila hat die Stirn am Cockpitfenster.) Komm her. Nicht reden. Doch, reden. Welcher ist deiner?","(Sie hat zwei Becher dabei. Einer ist fuer dich. Er ist schon kalt.) Ich wusste nicht, wann du kommst."],
 ["ts | Der kleine da. Neben dem hellen. | schueler treue 1; einmal","start | Ich habe gerade andere Sorgen.","ende | (Den Becher nehmen und sie lassen.)"],"""
knoten ts
text (Sie sucht ihn, findet ihn und nickt ernst.) Guter Stern. Unauffaellig. Den findet keiner, der einen von uns sucht. (Sie stoesst mit dem Becher an deinen.) Meiner ist gleich daneben. Das war vorher schon so. Ich schwoere.
antwort start | Natuerlich.""")
tat(S,"meditation",["(Ila meditiert. Drei Schraubenschluessel, eine Tasse und ein Stiefel schweben mit. Es ist dein Stiefel.)"],
 ["tm | (Dich dazusetzen.) | schueler licht 1; einmal","start | Ila. Mein Stiefel."],"""
knoten tm
text (Es wird sehr ruhig. Irgendwann schweben zwei Tassen.) Das war nicht ich. (Sie macht ein Auge auf.) Das warst du. Weisst du, wie lange ich nicht mehr mit jemandem zusammen still war?
antwort start | Den Stiefel haette ich trotzdem gern.""")
tat(S,"waffe",["(Ila putzt ihren Kristall mit einem Aermel und haucht ihn an wie ein Fenster.) Toren hat immer gesagt, man soll ihn nicht verwoehnen. Toren ist gerade nicht hier."],
 ["tw | Zeig mal. | schueler treue 1; einmal","start | Bau ihn lieber wieder ein, bevor wir landen."],"""
knoten tw
text (Sie legt ihn dir in die Hand. Er ist warm. Er wird waermer.) Ha. Er mag dich. Er ist sonst sehr waehlerisch. Er mochte nicht einmal den Rat.
antwort start | (Ihn vorsichtig zurueckgeben.)""")
tat(S,"uebung",["(Ila uebt gegen einen Pfeiler. Auf dem Pfeiler ist ein Gesicht aufgemalt. Es hat deine Augenbrauen.) Das ist nicht, was du denkst."],
 ["tu | Meine Augenbrauen sind besser. | schueler treue 1; einmal","start | Vorsicht mit dem Schiff."],"""
knoten tu
text (Sie tritt zurueck und vergleicht ernsthaft.) Stimmt. (Sie malt nach.) Jetzt habe ich direkt mehr Respekt vor ihm.
antwort start | So soll es sein.""")
tat(S,"schlaf",["(Ila schlaeft quer in der Koje, ein Bein auf dem Boden, bereit zum Laufen. Sie murmelt etwas von einem Besen.)"],
 ["ende | (Die Decke hochziehen.) | schueler treue 1; einmal","start | (Leise raeuspern.)"])
S="crew_bx_bord"
tat(S,"r5",["(BX-41 haelt der R5-Einheit einen Schraubenschluessel hin. Sie nimmt ihn nicht.) Er behauptet, ich wuerde ihn falsch halten. Er hat keine Haende."],
 ["start | Er hat trotzdem recht.","start | Ihr versteht euch."])
tat(S,"sterne",["(BX-41 steht im Cockpit.) Ich zaehle die Sterne. Ich bin bei neuntausendeinhundertvier. Einer hat sich bewegt. Ich muss von vorn anfangen. (Pause.) Das stoert mich nicht."],
 ["tsb | Warum zaehlst du sie? | crew treue 1; einmal","start | Dann weiter so."],"""
knoten tsb
text Zehn Jahre lang gab es nur einen Hangar. Er hatte vierzig Lampen. Ich dachte, das waeren alle.
antwort start | (Mitzaehlen.)""")
tat(S,"tisch",["(BX-41 sitzt am Tisch vor einem Spielbrett. Auf der anderen Seite sitzt niemand.) Ich verliere gerade. Bitte stoeren Sie meinen Gegner nicht."],
 ["start | Er sieht siegessicher aus.","tt | (Dich auf die andere Seite setzen.) | crew treue 1; einmal"],"""
knoten tt
text (Er dreht das Brett um.) Neue Partie. Ich weise darauf hin, dass ich die letzten vier Millionen Zuege berechnet habe. (Er zieht.) Das war ein Fehler. Ich habe ihn absichtlich gemacht. Man sagt, das sei hoeflich.
antwort start | Sehr hoeflich.""")
tat(S,"waffe",["(BX-41 reinigt seine Waffe. Er hat ein Muster auf den Griff geritzt. Es sind Striche. Fuer jeden Tag an Bord einer.)"],
 ["start | Es sind schon einige.","start | Und wenn der Griff voll ist?"])
S="crew_jarek_bord"
tat(S,"sterne",["(Jarek sitzt im Cockpit im Dunkeln, die Haende am Steuer. Die Triebwerke sind aus.) Ich fliege nur ein bisschen. Im Kopf. Da ist weniger Verkehr."],
 ["tsj | Wohin? | crew treue 1; einmal","start | Dann stoer ich nicht."],"""
knoten tsj
text Nach Hause. (Er nimmt eine Hand vom Steuer.) Weisst du, das Komische ist: Ich kenne achthundert Routen auswendig. Diese eine muss ich jedes Mal erfinden.
antwort start | Dreh links. Da war es bei mir auch.""")
tat(S,"schlaf",["(Jarek schlaeft mit dem Hut auf dem Gesicht. Unter dem Hut kommt eine Hand hervor und haelt dir einen Credit hin.) Fuer spaeter. Weck mich spaeter."],
 ["start | Es ist spaeter.","ende | (Den Credit nehmen.) | credits +1; einmal"])
tat(S,"tisch",["(Jarek mischt am Tisch, die Karten fliegen von einer Hand in die andere.) Setz dich. Ein Spiel. Kein Betrug. Ich habe geschworen. Nicht dir, aber jemandem."],
 ["tj | (20 Credits setzen.) | credits -20; chance 40 tjg; crew treue 1; einmal","start | Ich kenne deine Aermel."],"""
knoten tj
text (Er dreht um. Er sieht selbst ueberrascht aus.) Ehrlich gewonnen. Ich weiss gar nicht, was ich jetzt mit den Haenden machen soll.
antwort start | Behalt sie auf dem Tisch.
knoten tjg
text (Er starrt auf deine Karten.) So hat mich seit Ord Mantell keiner mehr ausgezogen. Damals woertlich. Es war kalt.
antwort start | (Einstreichen.) | credits +55""")
tat(S,"r5",["(Jarek lehnt an der R5-Einheit und fluestert.) Und wenn er fragt, haben wir dort nie getankt. (Er bemerkt dich.) Oh. Wir reden ueber Blumen."],
 ["start | Welche Blumen?","start | Ich habe nichts gehoert."])
S="crew_schuss_bord"
tat(S,"waffe",["(Schuss legt sein Gewehr auseinander, mit geschlossenen Augen. Er ist fertig, bevor du drei Schritte gemacht hast.) Elf Sekunden. Frueher neun. Es macht nichts. Es wartet ja keiner."],
 ["tws | Zeig mir den Griff mit dem Bolzen. | crew treue 1; einmal","start | Elf ist schnell."],"""
knoten tws
text (Er fuehrt deine Hand, sehr vorsichtig.) So. Und jetzt loslassen. (Es klickt.) Das hat mir einer aus meinem Trupp gezeigt. Es ist gut, dass es jetzt wieder jemand kann.
antwort start | Ich merke es mir.""")
tat(S,"sterne",["(Schuss steht im Cockpit in Ruehrt-euch-Stellung.) Auf Kamino hat es immer geregnet. Ich habe mit neun das erste Mal Sterne gesehen. Ich habe es gemeldet. Sie haben gelacht."],
 ["tss | Melde es noch einmal. | crew treue 1; einmal","start | Schoen, oder?"],"""
knoten tss
text (Er nimmt Haltung an.) Sterne gesichtet. Anzahl: viele. Verhalten: friedlich. (Der Mundwinkel zuckt.) Danke.
antwort start | Zur Kenntnis genommen.""")
tat(S,"uebung",["(Schuss macht Liegestuetze. Auf einer Hand. Der anderen, der schlechten.) Sie soll wissen, dass sie dazugehoert. Neunundvierzig."],
 ["start | Fuenfzig.","start | Mach Pause."])
tat(S,"r5",["(Schuss sitzt neben der R5-Einheit auf dem Boden.) Er hat gefragt, ob es weh getan hat. Ich glaube, er hat das gefragt. Er hat zweimal kurz gepiept."],
 ["start | Und was hast du gesagt?","ende | (Euch in Ruhe lassen.)"])
tat(S,"schlaf",["(Schuss schlaeft im Stehen, den Ruecken an der Wand. Als du naeher kommst, sagt er, ohne die Augen zu oeffnen, deinen Namen.)"],
 ["ende | (Leise weitergehen.) | crew treue 1; einmal","start | Setz dich wenigstens."])
S="crew_zamba_bord"
tat(S,"tisch",["(Auf dem Tisch liegen vierzehn Teile. Zamba hebt eines hoch.) Das hier ist uebrig. Weisst du, was das heisst? Entweder ist es jetzt leichter oder es ist jetzt schneller!"],
 ["ttz | Bau es bitte wieder ein.","start | Ich gehe langsam rueckwaerts."],"""
knoten ttz
text Du bist wie meine Mutter. (Er baut es ein. Etwas hoert auf zu ticken, von dem du gar nicht wusstest, dass es tickt.) Siehst du? Und jetzt wird es langweilig.
antwort start | Ich mag langweilig. | crew treue 1; einmal""")
tat(S,"schlaf",["(Zamba schnarcht. Bei jedem Atemzug rollt eine Granate ein Stueck vor und wieder zurueck.)"],
 ["ende | (Die Granate vorsichtig wegnehmen.) | crew treue 1; einmal","start | (Sehr leise.) Zamba?"])
tat(S,"sterne",["(Zamba klebt am Cockpitfenster wie ein Kind.) Jeder davon ist eine Explosion! Seit Millionen Jahren! Und keiner beschwert sich!"],
 ["tsz | Welche ist die beste? | crew treue 1; einmal","start | So habe ich das nie gesehen."],"""
knoten tsz
text (Er wird ganz ruhig.) Die da. Die ist so gross, dass sie niemandem weh tut. Weil keiner nah genug dran ist. (Er grinst wieder.) So eine will ich mal bauen.
antwort start | Bitte weit weg.""")
tat(S,"waffe",["(Zamba poliert einen Werfer und singt ihm etwas vor.) Still. Sie schlaeft gleich ein."],
 ["start | (Leise mitsingen.)","start | Wie heisst sie?"])
tat(S,"r5",["(Zamba hat der R5-Einheit einen kleinen Hut gebastelt. Der Hut ist aus Sprengschnur.) Sieht er nicht wichtig aus?"],
 ["start | Nimm ihm den Hut ab. Langsam.","start | Sehr wichtig."])
