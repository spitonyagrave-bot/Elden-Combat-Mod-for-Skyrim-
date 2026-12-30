# daten.py VORGAENGER ZIEL QUELLE: haengt die Texte von v2.81 an die Dateien des Vorgaengers
import sys,os
V,Z,Q=sys.argv[1:4]
def les(p): return open(p,encoding='latin-1',newline='').read()
def neu(datei, quelle=None, fn=None):
    s=les(f'{V}/{datei}'); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    if fn: s=fn(s)
    if quelle:
        t=les(f'{Q}/{quelle}').replace('\r\n','\n'); assert all(ord(c)<256 for c in t); s=s.rstrip('\n')+'\n'+t
    open(f'{Z}/{datei}','w',encoding='latin-1',newline='').write(s.replace('\n',nl))
def r(*paare):
    def f(s):
        for a,b in paare: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        return s
    return f
neu('ensembles_welt.txt','ensembles.txt')
def neuheit(s):
    a=s.index('einfuegen holo_droide start text Version 2.81, Lebendige Galaxis.'); b=s.index('\n',a)
    s=s[:a]+'einfuegen holo_droide start text Version 2.82, Unter dem Tempel. Der Jedi-Tempel hat ein Stockwerk, das auf keinem Plan steht, der Ratssaal hat einen freien Sessel, und ueber der Stadt darfst du fliegen, solange du willst.\neinfuegen holo_droide start antwort gx_neu5 | Jedi-Tempel'+s[b:]
    c='einfuegen holo_droide start knoten gx_neu1\n'; assert s.count(c)==1
    return s.replace(c,'einfuegen holo_droide start knoten gx_neu5\neinfuegen holo_droide start text In der Bibliothek gibt es eine Tuer nur fuer Ratsmitglieder. Was dahinter liegt, haben die Jedi zugebaut und nicht erklaert. Im Uebungsraum lehrt Cin Drallig die Kleinsten, und Jocasta Nu vermisst fuenf Stuecke, die nicht in fremde Haende gehoeren. Sessel: hinstellen, Benutzen. Aufstehen: Springen.\neinfuegen holo_droide start antwort gx_neu | Zurueck.\n'+c)
neu('dialoge_dienste.txt','dialoge.txt',neuheit);  neu('szenen.txt','szenen.txt'); neu('druck.txt','druck.txt'); neu('wege.txt','wege.txt'); neu('lohn.txt','lohn.txt'); neu('werkbank.txt','werkbank.txt'); neu('ensemble_plaetze.txt','plaetze.txt')
# die zwei Ankunftspunkte lagen 29 Einheiten im Boden (Joel, 30.12.: "beim reinkommen bin ich im boden stecken")
neu('tueren.txt','tueren.txt',r(('tuer duel_jeditemple tor | 2682 -2755 527 180','tuer duel_jeditemple tor | 2682 -2755 556 180'),('tuer duel_jeditemple garten | -2190 -2755 527 0','tuer duel_jeditemple garten | -2190 -2755 556 0')))
# weniger Zufallsleute, dafuer die Szenen; Cin Drallig steht in seinem Kreis
neu('duel_jeditemple.txt',None,r(('npc md_jed9|md_jed4|md_jed8|md_jed6 3 buerger jedi','npc md_jed9|md_jed4|md_jed8|md_jed6 2 buerger jedi'),('npc md_youngling|md_youngfem|md_youngling_afri|md_youngalien 2 buerger jedi\n',''),
  ('held md_drallig|md_jed11 wache jedi name drallig heisst Meister Cin Drallig','held md_drallig|md_jed11 wache jedi name drallig heisst Meister Cin Drallig\nfigurplatz drallig -360 -4715 415 270')))
neu('ensembles.txt',None,r(('plan jedi klon 3 jedi_padawane jedi_ruhe','plan jedi klon 1 jedi_padawane jedi_ruhe')))
neu('dienst.txt',None,lambda s: s.rstrip('\n')+'\n# v2.81\ngeschichte beq1 | Kelleran Beq: Der Kleine muss raus | braucht aera order66; braucht wert beq_freund 1; braucht nicht rolle klon; braucht nicht rolle inquisitor\n')
neu('netz.txt',None,lambda s: __import__('re').sub(r'(?m)^neu 2\.81 \|.*$','neu 2.82 | ^3NEU IN 2.82:^7 Unter dem Jedi-Tempel liegt etwas. Setz dich im Ratssaal in den freien Sessel, und geh in der Bibliothek an die Tuer fuer Ratsmitglieder. Mehr im Holonetz: [Neu in dieser Version].',s))
import shutil; shutil.copy(f'{Q}/quests_schrein.txt',f'{Z}/quests_schrein.txt')
