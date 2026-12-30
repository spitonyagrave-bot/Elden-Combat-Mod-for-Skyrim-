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
    a='einfuegen holo_droide start antwort m_neu | [Neu in dieser Version] Sieben neue Machtkraefte'
    b='einfuegen holo_droide start knoten m_neu\n'
    assert s.count(a)==1 and s.count(b)==1
    s=s.replace(a,'einfuegen holo_droide start antwort sr_neu | [Neu in dieser Version] Unter dem Jedi-Tempel')
    return s.replace(b,"""einfuegen holo_droide start knoten sr_neu
einfuegen holo_droide start text Version 2.83, Unter dem Tempel. Eins, in der Tempelbibliothek gibt es eine Tuer nur fuer Ratsmitglieder. Zwei, im Ratssaal ist ein Sessel frei, und die Meister reden mit dem, der darin sitzt. Drei, vom Vorplatz des Tempels hebst du ab und fliegst ueber die Stadt, ohne dass jemand schiesst.
einfuegen holo_droide start antwort sr_neu2 | Wie setze ich mich?
einfuegen holo_droide start antwort sr_neu3 | Was gibt es im Tempel sonst?
einfuegen holo_droide start antwort m_neu | [Neue Machtkraefte] Und aus Version 2.82
einfuegen holo_droide start antwort start | Zurueck.
einfuegen holo_droide start knoten sr_neu2
einfuegen holo_droide start text Hinstellen, Benutzen. Noch einmal Benutzen: Schneidersitz. Springen: aufstehen. Das geht im Ratssaal und in Cin Dralligs Kreis.
einfuegen holo_droide start antwort sr_neu | Zurueck.
einfuegen holo_droide start knoten sr_neu3
einfuegen holo_droide start text Cin Drallig lehrt die Kleinsten, und sie singen dabei einen Reim, den man sich merken sollte. Jocasta Nu vermisst fuenf Stuecke, die nicht in fremde Haende gehoeren. Und in der Bibliothek uebt ein Meister mit jemandem, der sehr klein ist und sehr viel isst.
einfuegen holo_droide start antwort sr_neu | Zurueck.
"""+b)
neu('dialoge_dienste.txt','dialoge.txt',neuheit);  neu('szenen.txt','szenen.txt'); neu('druck.txt','druck.txt'); neu('wege.txt','wege.txt'); neu('lohn.txt','lohn.txt'); neu('werkbank.txt','werkbank.txt'); neu('ensemble_plaetze.txt','plaetze.txt')
# die zwei Ankunftspunkte lagen 29 Einheiten im Boden (Joel, 30.12.: "beim reinkommen bin ich im boden stecken")
neu('tueren.txt','tueren.txt',r(('tuer duel_jeditemple tor | 2682 -2755 527 180','tuer duel_jeditemple tor | 2682 -2755 556 180'),('tuer duel_jeditemple garten | -2190 -2755 527 0','tuer duel_jeditemple garten | -2190 -2755 556 0')))
# weniger Zufallsleute, dafuer die Szenen; Cin Drallig steht in seinem Kreis
neu('duel_jeditemple.txt',None,r(('npc md_jed9|md_jed4|md_jed8|md_jed6 3 buerger jedi','npc md_jed9|md_jed4|md_jed8|md_jed6 2 buerger jedi'),('npc md_youngling|md_youngfem|md_youngling_afri|md_youngalien 2 buerger jedi\n',''),
  ('held md_drallig|md_jed11 wache jedi name drallig heisst Meister Cin Drallig','held md_drallig|md_jed11 wache jedi name drallig heisst Meister Cin Drallig\nfigurplatz drallig -360 -4715 415 270')))
neu('ensembles.txt',None,r(('plan jedi klon 3 jedi_padawane jedi_ruhe','plan jedi klon 1 jedi_padawane jedi_ruhe')))
neu('dienst.txt',None,lambda s: s.rstrip('\n')+'\n# v2.81\ngeschichte beq1 | Kelleran Beq: Der Kleine muss raus | braucht aera order66; braucht wert beq_freund 1; braucht nicht rolle klon; braucht nicht rolle inquisitor\n')
neu('netz.txt',None,lambda s: __import__('re').sub(r'(?m)^neu 2\.82 \|[^\n]*','neu 2.83 | ^3NEU IN 2.83:^7 Hinter einer Tuer in der Tempelbibliothek liegt etwas, das auf keinem Plan steht. Mehr im Holonetz: [Neu in dieser Version].',s))
import shutil; shutil.copy(f'{Q}/quests_schrein.txt',f'{Z}/quests_schrein.txt')
