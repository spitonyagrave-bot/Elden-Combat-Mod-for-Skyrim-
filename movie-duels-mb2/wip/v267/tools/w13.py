import re
P='/tmp/pk/openworld/dialoge_dienste.txt'
s=open(P,newline='').read(); assert '\r' not in s
def dlg(name):
    a=s.index('\ndialog '+name+'\n')+1; b=s.find('\ndialog ',a+5); return a,(b if b>0 else len(s))
def ein(name,start_antwort,knoten='',node='start'):
    global s
    a,b=dlg(name); t=s[a:b]
    k=t.index('knoten '+node+'\n'); m=re.search(r'(?m)^(antwort|stil) ',t[k:]); p=k+m.start()
    t=t[:p]+start_antwort+'\n'+t[p:]
    if knoten:
        t=t.rstrip('\n'); c=t.rfind('\n#'); 
        if c>0 and t[c:].count('\n')<3: t,rest=t[:c].rstrip('\n'),t[c:]
        else: rest=''
        t=t+'\n\n'+knoten+rest+'\n'
    s=s[:a]+t+s[b:]
ein('dienst_waffen','antwort teile | Verkaufst du auch einzelne Teile? | braucht nicht laden verboten',
'''knoten teile
text (Er zieht eine Schublade auf. Sie klemmt. Er tritt dagegen, mit Gefuehl.) Ich weiss nicht, was drin ist. Du auch nicht. Darum ist es billig.
antwort teile | Einen Lauf (280 Credits) | credits -280; werkbank fund lauf
antwort teile | Ein Visier (260 Credits) | credits -260; werkbank fund visier
antwort teile | Eine Gaspatrone (200 Credits) | credits -200; werkbank fund gas
antwort start | Zurueck.''')
ein('dienst_schwarzmarkt','antwort teile | Etwas fuer ein Lichtschwert? | braucht nicht laden verboten',
'''knoten teile
text (leise) Sag das Wort nicht. Sag: Lampe. Ich habe Teile fuer eine Lampe.
antwort teile | Eine Linse fuer die Lampe (350 Credits) | credits -350; werkbank fund linse
antwort teile | Etwas Altes, frag nicht (400 Credits) | credits -400; werkbank fund relikt
antwort start | Zurueck.''')
ein('la_daten','antwort plan | Und die Rolle unter deinem Arm? | braucht nicht laden verboten; braucht werkbank bauplan; einmal',
'''knoten plan
text (leise) Eine Zeichnung. Ein Griff, sehr alt. Drei Leute haben danach gefragt. Zwei davon hoeflich. Neunhundert, und ich vergesse dein Gesicht.
antwort ende | Gekauft. (900 Credits) | credits -900; werkbank bauplan zufall
antwort start | Zu teuer.''')
ein('la_gemischt','antwort kleidung | Hast du etwas zum Anziehen? | braucht nicht laden verboten',
'''knoten kleidung
text (Ein Berg Stoff. Irgendwo darunter bewegt sich etwas.) Alles gewaschen! Fast alles! Was dich findet, gehoert dir.
antwort kleidung | Ein Oberteil (180 Credits) | credits -180; werkbank fund oben
antwort kleidung | Eine Hose (160 Credits) | credits -160; werkbank fund beine
antwort kleidung | Einen Guertel (240 Credits) | credits -240; werkbank fund guertel
antwort start | Zurueck.''')
for o,k,t in (('korriban','malgus','(In den Sockel ist ein Griff geritzt.) Abzeichnen.'),('malachor','nihilus','(Im Staub liegt der Abdruck eines Griffs.) Abzeichnen.'),
  ('yavin','desolous','(Eine Wandtafel zeigt eine Waffe, Teil fuer Teil.) Abzeichnen.'),('ilum','jolee','(Jemand hat in die Eiswand gezeichnet. Einen Griff.) Abzeichnen.'),
  ('tempel','revan_jedi','(Hinter dem Regal steckt eine Zeichnung. Der Name ist durchgestrichen.) Einstecken.')):
    ein('grab_%s_holo'%o,'antwort start | %s | braucht nicht item Zeichnung_%s; item Zeichnung_%s 1; werkbank bauplan %s'%(t,o.capitalize(),o.capitalize(),k))
open(P,'w',newline='').write(s)
