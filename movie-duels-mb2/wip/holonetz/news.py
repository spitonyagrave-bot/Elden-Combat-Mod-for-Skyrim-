# (node, headline, display text ascii, tts text)
K = [
 ("kk1","Meldung 1 von 3: Christophsis",
  "Die Separatisten haben die Blockade um Christophsis verstaerkt. Nach Angaben des Kanzleramts sind Einheiten der Grossen Armee der Republik unter den Generaelen Kenobi und Skywalker bereits auf dem Weg. Kanzler Palpatine nennt die Lage ernst, aber beherrschbar. Die Buerger werden gebeten, Ruhe zu bewahren.",
  "Holonetz-Nachrichten. Meldung eins von drei. Christophsis. Die Separatisten haben die Blockade um Christophsis verstärkt. Nach Angaben des Kanzleramts sind Einheiten der Großen Armee der Republik unter den Generälen Kenobi und Skywalker bereits auf dem Weg. Kanzler Palpatine nennt die Lage ernst, aber beherrschbar. Die Bürger werden gebeten, Ruhe zu bewahren."),
 ("kk2","Meldung 2 von 3: Galaktischer Senat",
  "Der Senat beraet heute ueber neue Mittel fuer weitere Klonsoldaten von Kamino. Senatorin Amidala warnt vor den Kosten des Krieges fuer die Welten des Mittleren Rands. Beobachter halten eine Mehrheit fuer die Vorlage dennoch fuer sicher. Die Abstimmung wird am Abend erwartet.",
  "Meldung zwei von drei. Galaktischer Senat. Der Senat berät heute über neue Mittel für weitere Klonsoldaten von Kamino. Senatorin Amidala warnt vor den Kosten des Krieges für die Welten des Mittleren Rands. Beobachter halten eine Mehrheit für die Vorlage dennoch für sicher. Die Abstimmung wird am Abend erwartet."),
 ("kk3","Meldung 3 von 3: Aus der Unterwelt",
  "Auf Nar Shaddaa kaempfen zwei Syndikate um die Strassen der unteren Ebenen. Der Hutten-Rat schweigt. Reisenden wird geraten, die Promenade nach Einbruch der Dunkelheit zu meiden. Ausserdem heisst es, ein Kopfgeldjaeger mit breitem Hut sei auf Tatooine gelandet. Hoechst beunruhigend. Das war das Holonetz.",
  "Meldung drei von drei. Aus der Unterwelt. Auf Nar Shaddaa kämpfen zwei Syndikate um die Straßen der unteren Ebenen. Der Hutten-Rat schweigt. Reisenden wird geraten, die Promenade nach Einbruch der Dunkelheit zu meiden. Außerdem heißt es, ein Kopfgeldjäger mit breitem Hut sei auf Tatooine gelandet. Höchst beunruhigend. Das war das Holonetz."),
]
I = [
 ("im1","Meldung 1 von 3: Imperiale Bekanntmachung",
  "Das Imperiale Sicherheitsbuero meldet die Zerschlagung einer Rebellenzelle auf Lothal. Gouverneur Pryce dankt den Buergern fuer ihre Wachsamkeit. Wer verdaechtige Aktivitaeten beobachtet, meldet sie der naechsten Garnison. Fuer Hinweise wird eine Belohnung gezahlt.",
  "Imperiales Holonetz. Meldung eins von drei. Imperiale Bekanntmachung. Das Imperiale Sicherheitsbüro meldet die Zerschlagung einer Rebellenzelle auf Lothal. Gouverneur Pryce dankt den Bürgern für ihre Wachsamkeit. Wer verdächtige Aktivitäten beobachtet, meldet sie der nächsten Garnison. Für Hinweise wird eine Belohnung gezahlt."),
 ("im2","Meldung 2 von 3: Aeusserer Rand",
  "Geruechte ueber ueberlebende Jedi sind nach offiziellen Angaben unbegruendet. Dennoch wollen Feuchtfarmer auf Tatooine dunkle Gestalten in schwarzen Ruestungen gesehen haben. Das Imperium bittet die Bevoelkerung, keine Fragen zu stellen und Fremde zu melden.",
  "Meldung zwei von drei. Äußerer Rand. Gerüchte über überlebende Jedi sind nach offiziellen Angaben unbegründet. Dennoch wollen Feuchtfarmer auf Tatooine dunkle Gestalten in schwarzen Rüstungen gesehen haben. Das Imperium bittet die Bevölkerung, keine Fragen zu stellen und Fremde zu melden."),
 ("im3","Meldung 3 von 3: Aus der Unterwelt",
  "Auf Kessel ist ein Coaxium-Transport verschwunden. Die Bergbaugilde vermutet Piraten, das Imperium setzt eine Belohnung aus. Und auf Nar Shaddaa zahlt ein Hutte den doppelten Preis fuer corellianischen Brandy. Niemand weiss, warum. Das war das Holonetz.",
  "Meldung drei von drei. Aus der Unterwelt. Auf Kessel ist ein Coaxium-Transport verschwunden. Die Bergbaugilde vermutet Piraten, das Imperium setzt eine Belohnung aus. Und auf Nar Shaddaa zahlt ein Hutte den doppelten Preis für corellianischen Brandy. Niemand weiß, warum. Das war das Holonetz."),
]
def block():
    out=["dialog holo_droide","knoten start",
     "text Holonetz-Verbindung steht. Ich habe die neuesten Meldungen aus der Galaxis und ein paar Auftraege. Womit darf ich dienen?",
     "antwort kk1 | Nachrichten abspielen. | braucht aera klonkriege",
     "antwort im1 | Nachrichten abspielen. | braucht nicht aera klonkriege",
     "antwort legenden | Legenden-Sichtungen.","antwort brett | Missionsbrett.","antwort ende | Verbindung beenden.",""]
    for lst,titel in ((K,"HOLONETZ-NACHRICHTEN"),(I,"IMPERIALES HOLONETZ")):
        for i,(n,h,t,_) in enumerate(lst):
            out.append(f"knoten {n}")
            out.append(f"text ^3{titel}  -  {h}^7\\n{t}")
            if i+1<len(lst): out.append(f"antwort {lst[i+1][0]} | Naechste Meldung.")
            out.append("antwort start | Zurueck.")
            out.append("antwort ende | Verbindung beenden.")
            out.append("")
    out += ["knoten legenden","text Legenden-Sichtungen kommen mit Build A. Dann sage ich Euch, wo eine Legende gesehen wurde, aber nur fuer kurze Zeit.","antwort start | Zurueck.","antwort ende | Verbindung beenden.","",
            "knoten brett","text Das Missionsbrett kommt mit Build A. Bis dahin findet Ihr Eure Auftraege im Holo-Questlog der Sternkarte.","antwort start | Zurueck.","antwort ende | Verbindung beenden.",""]
    return "\n".join(out)+"\n"
if __name__=="__main__":
    import sys
    src=open(sys.argv[1],encoding='latin-1').read()
    a=src.index("dialog holo_droide\n"); b=src.index("dialog holo_mentor\n")
    open(sys.argv[2],'w',encoding='latin-1',newline='').write(src[:a]+block()+"\n"+src[b:])
    for lst in (K,I):
        for n,h,t,_ in lst: print(n, len(f"^3XXXXXXXXXXXXXXXXXXXXX  -  {h}^7\\n{t}"))
