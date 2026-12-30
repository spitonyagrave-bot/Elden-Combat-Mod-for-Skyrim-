# bau90.py ALT(openworld v2.87b) NEU QUELLE: v2.90. Tueren, Stationen, Neu-Seite
import sys,re
A,N,Q=sys.argv[1:4]
L=lambda n,b=A:open(f'{b}/{n}',encoding='latin-1').read()
def W(n,t): t.encode('latin-1'); open(f'{N}/{n}','w',encoding='latin-1',newline='\n').write(t)
W('tueren.txt',L('tueren.txt').rstrip('\n')+'\n'+L('tueren.txt',Q)); W('weltall.txt',L('weltall.txt',Q))
t=L('netz.txt'); m=re.search(r'(?m)^neu 2\.87b \| (.*)$',t); assert m; W('netz.txt',t.replace(m[0],'neu 2.90 | ^7Setz dich im Schiff ans Steuer. Zwischen den Welten fliegst du jetzt selbst. Ueber Coruscant wartet dein Jaeger, wo du gelandet bist.'))
t=L('dialoge_dienste.txt'); m=re.findall(r'(?m)^einfuegen holo_droide start antwort (\w+) \| \[Neu in dieser Version\] ([^\n]*)$',t); assert len(m)==1,m
k,x=m[0]; t=t.replace(f'antwort {k} | [Neu in dieser Version] {x}','antwort wa_neu | [Neu in dieser Version] Selbst fliegen'); W('dialoge_dienste.txt',t.rstrip('\n')+'\n\n# ==================== v2.90 Fliegen ====================\n'+L('neu.txt',Q).replace('@ALT@',f'{k} | [Version 2.87] {x}'))
