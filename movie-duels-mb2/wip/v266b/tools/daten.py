import re,shutil,sys
Q='/tmp/w/pk66/openworld/dialoge_dienste.txt'; Z='/tmp/w/neu/openworld/dialoge_dienste.txt'
b=open(Q,newline='').read(); nl='\r\n' if '\r\n' in b else '\n'; s=b.replace('\r','')
s,n=re.subn(r'^(einfuegen \S+ \S+ antwort )\S+( \| .* \| ensemble (?:hier|platz|nochmal))',r'\1ende\2',s,flags=re.M); print('Vorschau-Zeilen',n)
a='einfuegen holo_droide start text Stell dich hin, wo die Szene stehen soll. Mit (Wand): schau aus der Naehe gerade auf die Wand. Jede Szene geht beliebig oft und steht danach immer dort.'
assert a in s
s=s.replace(a,'einfuegen holo_droide start text Waehl eine Szene. Sie erscheint als blaues Hologramm, wo du hinschaust. Mausrad dreht, Linksklick setzt sie fuer immer, Rechtsklick bricht ab. Rot heisst: Hier passt sie nicht.')
s=s.replace('einfuegen holo_droide start text Sie tanzen dort, wo du hinschaust.','einfuegen holo_droide start text Wer soll es sein? Danach siehst du sie als Hologramm.')
a='einfuegen holo_droide start text Stell dich genau auf den Platz und schau in den Raum hinein. Dann waehlen. Bleibt fuer immer so gespeichert.'
assert a in s
s=s.replace(a,'einfuegen holo_droide start text Waehlen, dann auf den Platz schauen. Mausrad dreht, Linksklick setzt. Bleibt fuer immer so gespeichert.')
k='einfuegen holo_droide start antwort ens_gasse | Gasse.\n'; assert k in s
s=s.replace(k,'einfuegen holo_droide start antwort ens_theke | An einer Theke (mit Schlange und viel Leben).\n'+k,1)
k='einfuegen holo_droide start knoten ens_gasse\n'; assert k in s
P='einfuegen holo_droide start '
m=[('knoten ens_theke',),('text Schau aus der Naehe auf eine Theke. Die Leute stellen sich davor auf, der Wirt dahinter.',)]
for t,p in [('Lange Schlange in der Bar','th_b_schlange'),('Schichtende der Dockarbeiter','th_b_feierabend'),('Der Gewinner gibt einen aus','th_b_gewinner'),('Streit um den Platz','th_b_streit'),('Soldaten mit dienstfrei','th_b_dienstfrei'),('Streife kontrolliert Papiere','th_b_kontrolle'),('Band vor der Theke','th_b_band'),('Wetttrinken','th_b_wetttrinken'),('Feine Leute zu Besuch','th_b_adel'),('Zechpreller','th_b_zeche')]:
    m.append((f'antwort ende | {t} | ensemble hier {p}',))
m+= [('antwort ens_theke2 | Mehr: Laden und Marktstand.',),('antwort ens_menue | Zurueck.',),('knoten ens_theke2',),('text Laden: Schau auf die Theke. Marktstand: Schau auf eine Wand.',)]
for t,p in [('Schlange vor dem Laden','th_l_schlange'),('Zwei Posten und eine Schlange','th_l_posten'),('Bewaffnete Kundschaft','th_l_bewaffnet'),('Reklamation','th_l_reklamation'),('Kind sucht aus','th_l_familie'),('Draengler','th_l_draengler'),('Restposten','th_l_restposten'),('Taschendieb in der Schlange','th_l_taschendieb'),('Suppenstand (Wand)','mk_suppe'),('Obststand mit Kundschaft (Wand)','mk_obst'),('Teilehaendler (Wand)','mk_teile'),('Streife am Stand (Wand)','mk_streife')]:
    m.append((f'antwort ende | {t} | ensemble hier {p}',))
m+= [('antwort ens_theke | Zurueck.',)]
s=s.replace(k,''.join(P+x[0]+'\n' for x in m)+k,1)
s=s.rstrip('\n')+'\n'+open('/tmp/w/dialog_neu.txt').read()
assert s.isascii()
open(Z,'w',newline='').write(s.replace('\n',nl))
