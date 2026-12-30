# bau86b.py ALT(openworld v2.87) NEU: v2.87b. Dengar lehnt richtig, Neu-Zeile, Verweis auf die Crew-Seite
import sys,re
A,N=sys.argv[1:3]
L=lambda n:open(f'{A}/{n}',encoding='latin-1').read()
def W(n,t): t.encode('latin-1'); open(f'{N}/{n}','w',encoding='latin-1',newline='\n').write(t)
t=L('ensembles_galaxis.txt'); assert t.count(' 0 lehnt blick=spieler')==2; W('ensembles_galaxis.txt',t.replace(' 0 lehnt blick=spieler',' 0 lean_wall_idle blick=spieler'))
t=L('netz.txt'); m=re.search(r'(?m)^neu 2\.87 \| (.*)$',t); assert m; W('netz.txt',t.replace(m[0],'neu 2.87b | '+m[1]+' ^7Dazu: Bossk, Dengar und Auftraege deiner Crew.'))
t=L('dialoge_dienste.txt'); a='einfuegen holo_droide start antwort rg_neu | [Version 2.85] Ragdolls, Koerper mit Gewicht'; assert t.count(a)==1
W('dialoge_dienste.txt',t.replace(a,a+'\neinfuegen holo_droide start antwort cr_neu | [Version 2.83] Crew und Kopfgeldjaeger'))
