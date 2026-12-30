# daten.py VORGAENGER/openworld ZIEL/openworld: Seite "Neu in dieser Version" und die Zeile neu 2.84
import re,sys,os
A,Z=sys.argv[1:3]; os.makedirs(Z,exist_ok=True); L=lambda n:open(f'{A}/{n}',encoding='latin-1',newline='').read()
E='einfuegen holo_droide start '
t=L('dialoge_dienste.txt'); a='antwort cr_neu | [Neu in dieser Version] Crew und Kopfgeldjaeger'; assert t.count(a)==1 and 'knoten pa_neu' not in t
# seit v2.81 stand diese Zeile hinter "knoten m_zweit" und war nur unter Optionen, Zweites Lichtschwert zu finden: jetzt auf der ersten Seite
t=t.replace(E+a+'\n',''); o='antwort m_optionen | [Optionen] Charakter, Laeden hier, Warten, Einrichten\n'; assert t.count(E+o)==1
t=t.replace(E+o,E+o+E+'antwort pa_neu | [Neu in dieser Version] Parade wie in Movie Battles\n').rstrip('\n')+'\n\n# ==================== v2.84 Parade (wip/v284-parade) ====================\n'+'\n'.join([E+'knoten pa_neu',
 E+'text Version 2.84, die Parade wie in Movie Battles. Eins, du blockst und stehst ruhig, nichts zuckt mehr. Zwei, die Klinge des Gegners schwingt sauber zurueck. Drei, treffen sich zwei Hiebe, prallen beide Klingen ab. Die Parade in Zeitlupe bleibt.',
 E+'antwort ende | [Kampf-Werkstatt] Block und Abprall anschauen, auch in Zeitlupe | kampfwerkstatt',
 E+'antwort cr_neu | [Version 2.83] Crew und Kopfgeldjaeger', E+'antwort start | Zurueck.'])+'\n'
for z in t.split('\n')[-6:]: assert len(z)<510; z.encode('ascii')
n=L('netz.txt'); assert len(re.findall(r'(?m)^neu ',n))==1
n=re.sub(r'(?m)^neu .*$','neu 2.84 | ^3NEU IN 2.84:^7 Die Parade wie in Movie Battles. Du stehst ruhig, die Klinge des Gegners schwingt zurueck. Mehr im Holonetz: [Neu in dieser Version].',n)
for f,x in(('dialoge_dienste.txt',t),('netz.txt',n)): open(f'{Z}/{f}','w',encoding='latin-1',newline='').write(x)
