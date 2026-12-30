# bau86b.py ALT(openworld v2.86) NEU: v2.86b. Dengar lehnt richtig, Neu-Zeile, Verweis auf die Crew-Seite
import sys,re
A,N=sys.argv[1:3]
L=lambda n:open(f'{A}/{n}',encoding='latin-1').read()
def W(n,t): t.encode('latin-1'); open(f'{N}/{n}','w',encoding='latin-1',newline='\n').write(t)
t=L('ensembles_galaxis.txt'); assert t.count(' 0 lehnt blick=spieler')==2; W('ensembles_galaxis.txt',t.replace(' 0 lehnt blick=spieler',' 0 lean_wall_idle blick=spieler'))
t=L('netz.txt'); t,n=re.subn(r'(?m)^neu .*$','neu 2.86b | ^3NEU IN 2.86:^7 Bossk und Dengar sind unterwegs, und deine Crew hat eigene Auftraege. Jede Reise beginnt auf deinem Schiff. Mehr im Holonetz: [Neu in dieser Version].',t); assert n==1; W('netz.txt',t)
t=L('dialoge_dienste.txt'); a='einfuegen holo_droide start antwort rg_neu | [Version 2.85] Ragdolls, Koerper mit Gewicht'; assert t.count(a)==1
W('dialoge_dienste.txt',t.replace(a,a+'\neinfuegen holo_droide start antwort cr_neu | [Version 2.83] Crew und Kopfgeldjaeger'))
