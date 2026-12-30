# v2.89: Holonetz-Seite rg_neu ersetzt, Neu-Zeile. bau89.py ALT NEU
import sys,re
A,N=sys.argv[1:3]; L=lambda f:open(f'{A}/{f}',encoding='latin-1',newline='').read()
def S(f,t): t.encode('latin-1'); open(f'{N}/{f}','w',encoding='latin-1',newline='').write(t)
def ers(t,a,b): assert t.count(a)==1,(a[:60],t.count(a)); return t.replace(a,b)
t=L('dialoge_dienste.txt'); H='einfuegen holo_droide start '
t=ers(t,'antwort sr_neu | [Neu in dieser Version] Unter dem Jedi-Tempel','antwort rg_neu | [Neu in dieser Version] Ragdolls, Runde 2')
m=re.search(re.escape(H)+r'text Version 2\.85, [^\r\n]*',t); assert m
t=ers(t,m[0],H+'text Version 2.89, Ragdolls, Runde 2. Eins, pack jemanden mit dem Machtgriff und schau auf den Boden: er wird flach gedrueckt, und du schleifst ihn hinter deinem Blick her. Zwei, ein toedlicher Hieb: er steht noch einen Moment, dann geben die Knie nach. Drei, schlag auf einen, der schon liegt: jetzt trifft die Klinge. Zum Probieren: Kampf-Werkstatt, Seite Koerper.')
a=H+'antwort pa_neu | [Version 2.84] Parade wie in Movie Battles'
i=t.index(a,t.index(H+'knoten rg_neu')); t=t[:i]+H+'antwort sr_neu | [Version 2.87] Unter dem Jedi-Tempel'+('\r\n' if '\r\n' in t else '\n')+t[i:]
t=t.replace('antwort rg_neu | [Version 2.85] Ragdolls, Koerper mit Gewicht','antwort rg_neu | [Version 2.89] Ragdolls, Runde 2')
S('dialoge_dienste.txt',t)
t,n=re.subn(r'(?m)^neu [^\r\n]*','neu 2.89 | ^3NEU IN 2.89:^7 Pack einen Gegner mit der Macht und druecke ihn auf den Boden. Mehr im Holonetz: [Neu in dieser Version].',L('netz.txt')); assert n==1; S('netz.txt',t)
