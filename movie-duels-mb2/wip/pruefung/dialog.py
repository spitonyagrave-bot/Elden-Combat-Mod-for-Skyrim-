# v2.51 Macht-Pruefungen: Dialoge (dialoge.txt-Format). Erzeugt dialog_pruefung.txt
L=[]
def d(name): L.append(f"\ndialog {name}")
def k(name,text): L.append(f"knoten {name}\ntext {text}")
def a(ziel,text,cmd=""): L.append(f"antwort {ziel} | {text}" + (f" | {cmd}" if cmd else ""))

# ---------- Holonetz: Eintrag + Knoten (wird in holo_droide eingesetzt) ----------
HOLO_ANTWORT="antwort mp | Machtpruefungen (Sith-Akademie / Jedi-Tempel)."
HOLO_KNOTEN="""knoten mp
text Die Macht ruft dich an alte Orte, sagen die Mystiker. Auf Korriban steht die Sith-Akademie, auf Coruscant der Tempel der Jedi. Wer dort allein besteht, dessen Kraft waechst. Drei Stufen je Kraft, und nach jeder Stufe braucht die Macht Zeit.
antwort ende | Reise zur Sith-Akademie (Wuergen, Machtblitz). | braucht nicht wert mp_jedi 1; pruefung reise sith
antwort ende | Reise zum Jedi-Tempel (Elektrisches Urteil, Abstossen). | braucht nicht wert mp_sith 1; pruefung reise jedi
antwort ende | Wie weit bin ich? | pruefung status
antwort start | Zurueck.
"""

# ---------- Waechter / Hueter ----------
def tor(name, sith):
    d(name)
    if sith:
        k("start","(Ein roter Schemen in Robe. Die Stimme kommt von ueberall.) Noch ein Lebender in meinen Hallen. Die Akademie prueft nur, wer Leidenschaft hat. Welche Kraft willst du schaerfen?")
        kr=[("wuergen","Wuergen"),("blitz","Machtblitz")]
    else:
        k("start","(Ein blauer Schemen in Jedi-Robe. Seine Stimme ist ruhig.) Willkommen im Tempel. Hier gibt es keine Gegner ausser dir selbst. Welche Kraft willst du in der Stille staerken?")
        kr=[("urteil","Elektrisches Urteil"),("repuls","Abstossen")]
    for w,n in kr:
        for s in (1,2,3):
            cond = f"braucht wert mp_bereit 1; braucht wert mp_{w} {s-1}; braucht nicht wert mp_{w} {s}"
            a("ende",f"Pruefung: {n}, Stufe {s}.",f"{cond}; pruefung start {w}")
        a("gemeistert",f"{n} (gemeistert).",f"braucht wert mp_{w} 3")
    a("warten","Ich will eine Pruefung ablegen.","braucht nicht wert mp_bereit 1")
    a("lehre","Was erwartet mich?")
    a("ende","Wie weit bin ich?","pruefung status")
    a("ende","Zurueck in die Galaxis.","pruefung heim")
    a("ende","(Gehen.)")
    k("warten","Du bist nicht bereit. Die Kraft der letzten Pruefung muss sich erst setzen. Geh, lebe, kaempfe. Dann komm wieder." if sith else "Geduld. Was du gelernt hast, muss erst in dir wurzeln. Geh hinaus in die Galaxis und komm wieder, wenn die Zeit gekommen ist.")
    a("ende","Wie lange noch?","pruefung status")
    a("start","Zurueck.")
    if sith:
        k("lehre","Drei Akte. Zuerst das Ritual: drei Altaere, und jeder fragt nach dem Wissen der Sith. Wer falsch antwortet, weckt die Toten. Dann die Probe: Schemen, die nur deine Kraft bricht. Zuletzt ein Schatten, alt wie dieses Grab. Seine Deckung bricht nur deine Kraft. Und wenn er kniet, brich ihn ganz.")
    else:
        k("lehre","Drei Akte. Zuerst die Meditation an drei Steinen: knie still und hoere. Dann die Probe: Schatten, die nur deine Kraft vertreibt. Zuletzt begegnest du dir selbst. Dein Daemon faellt nicht durch die Klinge allein. Und wenn er kniet, wirst du waehlen muessen.")
    a("start","Verstanden.")
    k("gemeistert","Diese Kraft hast du gemeistert. Hier gibt es nichts mehr fuer sie zu lernen.")
    a("start","Zurueck.")

tor("mp_tor_sith",True)
tor("mp_tor_jedi",False)

d("mp_tor_laeuft")
k("start","Die Pruefung laeuft. Geh zurueck, oder gib auf.")
a("ende","Weiter.")
a("ende","Ich breche ab (kostet keine Wartezeit).","pruefung abbrechen")
a("ende","Ich breche ab und verlasse diesen Ort.","pruefung heim")

# ---------- Fragen ----------
def frage(name, text, richtig, falsch, sith=True):
    d(name)
    k("start",text)
    opts=[(richtig,"richtig")]+[(f,"falsch") for f in falsch]
    # fixed shuffle per question so the right answer is not always first
    import hashlib
    h=int(hashlib.md5(name.encode()).hexdigest(),16)
    r=h%len(opts)
    opts=opts[1:r+1]+[opts[0]]+opts[r+1:]
    for t,w in opts:
        a(w,t,f"pruefung {w}")
    k("richtig","(Der Altar erlischt mit einem Zischen.) So steht es geschrieben." if sith else "(Der Stein wird kuehl und still.) Ja. So ist es.")
    a("ende","...")
    k("falsch","(Die Flammen schlagen hoch. Etwas kriecht aus den Schatten.) Falsch!" if sith else "(Die Stille zerbricht. Aus deiner Angst steigen Schatten.)")
    a("ende","...")

S=[
 # Stufe 1: der Kodex der Sith
 ("mp_ritual_s1_1","(Der erste Altar fluestert den Kodex der Sith.) Frieden ist eine Luege. Es gibt nur ...","... Leidenschaft.",["... Gehorsam.","... die Macht."]),
 ("mp_ritual_s1_2","(Der zweite Altar.) Durch Leidenschaft erlange ich Staerke. Durch Staerke erlange ich ...","... Macht.",["... Frieden.","... Weisheit."]),
 ("mp_ritual_s1_3","(Der dritte Altar.) Durch den Sieg ...","... zerbrechen meine Ketten. Die Macht wird mich befreien.",["... endet der Krieg.","... diene ich meinem Meister fuer immer."]),
 # Stufe 2: Sith-Alchemie
 ("mp_ritual_s2_1","(Auf dem Altar liegt eine Klinge aus dunklem Metall.) Wie banden die alten Sith ihren Hass an Stahl?","Durch Sith-Alchemie: Das Metall wird im Ritual mit der dunklen Seite getraenkt.",["Mit einem Kyberkristall aus Ilum im Heft.","Mit Beskar von Mandalore."]),
 ("mp_ritual_s2_2","(Ein weisser Kristall liegt in einer Schale.) Wie wird ein Kristall rot?","Man zwingt ihn mit Zorn und Schmerz, bis er blutet.",["Man legt ihn in die Sonne von Tatooine.","Er ist von Natur aus rot, man muss ihn nur finden."]),
 ("mp_ritual_s2_3","(Knochen und Krallen auf dem Altar.) Was schufen Sith-Alchemisten aus lebenden Wesen?","Ungeheuer wie die Terentateks, verformt durch die dunkle Seite.",["Klonsoldaten.","Kampfdroiden."]),
 # Stufe 3: die Grabwelt
 ("mp_ritual_s3_1","(Der Altar zeigt eine Maske.) Wer war der erste Dunkle Lord der Sith?","Ajunta Pall.",["Darth Bane.","Darth Sidious."]),
 ("mp_ritual_s3_2","(Der Altar zeigt rote Felsen.) Unter welchem Namen fuehren die Archive des Imperiums diese Welt?","Moraband.",["Malachor.","Ziost."]),
 ("mp_ritual_s3_3","(Der Altar zeigt zwei Schatten.) Was lehrte Darth Bane?","Die Regel der Zwei: ein Meister, um die Macht zu verkoerpern, ein Schueler, um sie zu begehren.",["Die Sith sollen viele sein, damit sie nie aussterben.","Ein Sith dient dem Orden, nicht sich selbst."]),
]
for n,t,r,f in S: frage(n,t,r,f,True)

J=[
 ("mp_medi_s1_1","(In der Stille hoerst du den Kodex der Jedi.) Es gibt keine Emotion, es gibt ...","... Frieden.",["... Pflicht.","... Staerke."]),
 ("mp_medi_s1_2","Es gibt keine Unwissenheit, es gibt ...","... Wissen.",["... Gehorsam.","... den Rat."]),
 ("mp_medi_s1_3","Es gibt keinen Tod, es gibt ...","... die Macht.",["... die Ewigkeit.","... den Sieg."]),
 ("mp_medi_s2_1","(Eine alte Stimme.) Furcht ist der Pfad zur dunklen Seite. Wohin fuehrt die Furcht?","Zu Wut. Wut fuehrt zu Hass. Hass fuehrt zu unsaeglichem Leid.",["Zu Vorsicht. Vorsicht haelt am Leben.","Zu Mut, denn nur wer Angst hat, kann mutig sein."]),
 ("mp_medi_s2_2","Wohin gehen die Juenglinge, um ihren Kristall zu finden?","In die Kristallhoehlen von Ilum.",["Nach Korriban, in die Graeber.","Zu den Haendlern von Coruscant."]),
 ("mp_medi_s2_3","Was tut ein Jedi mit allem, was er zu verlieren fuerchtet?","Er lernt, es loszulassen.",["Er haelt es fester.","Er versteckt es vor dem Rat."]),
 ("mp_medi_s3_1","(Die Stimme deines alten Meisters.) Was ist in der Hoehle, wenn du hineingehst?","Nur das, was ich mitbringe.",["Ein Sith, der auf mich wartet.","Nichts. Hoehlen sind leer."]),
 ("mp_medi_s3_2","Warum fuerchtet der Orden die Bindung?","Weil Bindung zu Besitz fuehrt, und Besitz zur Angst vor Verlust.",["Weil Jedi keine Freunde haben duerfen.","Weil der Rat es so befohlen hat."]),
 ("mp_medi_s3_3","Ein Jedi nutzt die Macht fuer Wissen und Verteidigung. Wofuer niemals?","Fuer den Angriff aus Zorn.",["Fuer das Heilen.","Fuer das Schweben von Steinen."]),
]
for n,t,r,f in J: frage(n,t,r,f,False)

# temptations (Jedi, stage 2 and 3)
for s,txt in ((2,"(Eine Stimme an deinem Ohr, warm und vertraut.) Oeffne die Augen. Sieh, was du verlieren wirst, wenn du hier sitzt und atmest."),
              (3,"(Hinter dir brennt etwas. Du hoerst Kinder schreien. Die Stimme ist deine eigene.) Oeffne die Augen. Du kannst sie noch retten. Du musst nur hassen.")):
    d(f"mp_versuchung_{s}")
    k("start",txt)
    a("ende","(Die Augen oeffnen.)","pruefung augen")
    a("ende","(Weiter atmen. Loslassen.)","pruefung weiter")

# demon (Jedi): on its knees
for s,txt in ((1,"(Der Daemon kniet. Er hat dein Gesicht.) Na los. Schlag zu. Du willst es doch."),
              (2,"(Der Daemon kniet und lacht leise.) Ein Hieb, und du bist mich los. Fuer immer. Ist das nicht, was ein Jedi tut?"),
              (3,"(Der Daemon kniet. Seine Klinge liegt vor dir.) Nimm sie. Mit meiner Wut koenntest du alle retten. Alle.")):
    d(f"mp_daemon_{s}")
    k("start",txt)
    a("ende","(Zuschlagen.)","pruefung vernichten")
    a("los","Ich lasse dich gehen. Du bist ein Teil von mir, aber du fuehrst mich nicht.","pruefung loslassen")
    k("los","(Der Daemon sieht dich lange an. Dann zerfaellt er zu Licht.)")
    a("ende","...")

# rewards
F={
 "wuergen":[("Eiserner Griff","Dein Griff wuergt um die Haelfte staerker, schon ab Stufe 1.","Atemraub","Wen du wuergst, verliert seine Machtenergie."),
            ("Wuergewurf","Laesst du los, schleuderst du den Gewuergten fort (wie Vader).","Genickbruch","Wer im Griff nur noch ein Viertel Leben hat, stirbt sofort."),
            ("Vaders Zorn","Der Griff wuergt auch den Feind neben deinem Ziel mit.","Dunkler Atem","Jeder Wuergetick gibt dir Machtenergie und etwas Leben.")],
 "blitz":[("Kettenblitz","Dein Blitz springt auf einen zweiten Feind ueber.","Laehmung","Wen dein Blitz trifft, kann kurz nicht angreifen."),
          ("Ueberladung","Haeltst du den Blitz laenger als 2 Sekunden, trifft er deutlich haerter.","Dunkle Ernte","Ein Fuenftel des Blitzschadens heilt dich."),
          ("Zorn des Imperators","Der Blitz trifft um die Haelfte haerter und wirft manchmal um.","Sturmkrone","Wer am Blitz stirbt, entlaedt sich in alle Feinde um ihn.")],
 "urteil":[("Laeuterung","Wen das Urteil trifft, ist laenger gelaehmt.","Gerechter Zorn","Gegen Diener der dunklen Seite trifft das Urteil fast doppelt."),
           ("Schonung","Das Urteil toetet nicht: Der Feind bricht zusammen und flieht. Helle Seite +1.","Kette des Urteils","Das Urteil springt auf einen zweiten Feind ueber."),
           ("Sonnensturm","Wie Nomi Sunrider: Das Urteil trifft um die Haelfte haerter und wirft manchmal um.","Schild des Urteils","Waehrend du das Urteil wirkst, halbiert sich Blasterschaden.")],
 "repuls":[("Wucht","Jeder Getroffene nimmt zusaetzlich Schaden.","Ruhiger Atem","Jeder Getroffene gibt dir Machtenergie zurueck."),
           ("Entwaffnen","Getroffene Schuetzen verlieren ihre Waffe.","Spiegelschild","3 Sekunden nach dem Abstossen prallen Blasterschuesse an dir ab."),
           ("Machtwelle","Getroffene werden umgeworfen und nehmen Schaden.","Heilende Stille","Jeder Getroffene heilt dich ein wenig.")],
}
NAME={"wuergen":"Wuergen","blitz":"Machtblitz","urteil":"Elektrisches Urteil","repuls":"Abstossen"}
SITH={"wuergen":True,"blitz":True,"urteil":False,"repuls":False}
for w,stufen in F.items():
    for s,(n1,t1,n2,t2) in enumerate(stufen,1):
        d(f"mp_lohn_{w}_{s}")
        if SITH[w]:
            k("start",f"(Der Waechter neigt den Kopf.) Du hast die Toten gebrochen. {NAME[w]} waechst in dir, Stufe {s}. Waehle, wie deine Kraft sich formt. Nur eines.")
        else:
            k("start",f"(Der Hueter laechelt.) Du hast dich selbst bestanden. {NAME[w]} waechst in dir, Stufe {s}. Waehle, wohin du die Kraft lenkst. Nur eines.")
        a("fertig",f"{n1}: {t1}",f"pruefung faehigkeit 1")
        a("fertig",f"{n2}: {t2}",f"pruefung faehigkeit 2")
        k("fertig","So sei es. Geh jetzt. Die naechste Pruefung wartet, bis die Kraft sich gesetzt hat." if SITH[w] else "Moege die Macht mit dir sein. Komm wieder, wenn die Zeit reif ist.")
        a("ende","Zurueck in die Galaxis.","pruefung heim")
        a("ende","Ich bleibe noch.")

open('/home/user/wip/pruefung/dialog_pruefung.txt','w').write("\n# ===== v2.51 Macht-Pruefungen (Sith-Akademie / Jedi-Tempel) =====\n"+"\n".join(L)+"\n")
open('/home/user/wip/pruefung/holo_antwort.txt','w').write(HOLO_ANTWORT)
open('/home/user/wip/pruefung/holo_knoten.txt','w').write(HOLO_KNOTEN)
print(len(L))
