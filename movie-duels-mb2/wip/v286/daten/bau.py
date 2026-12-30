# v2.83b: Holonetz-Seiten und Menuezeile. bau.py ALT(openworld-Ordner) NEU(openworld-Ordner) MENUE_ALT.pk3 MENUE_NEU.pk3
import sys,re,zipfile
A,N,MA,MN=sys.argv[1:5]; L=lambda f:open(f,encoding='latin-1',newline='').read()
def S(f,t): t.encode('ascii','strict') if 0 else None; open(f,'w',encoding='latin-1',newline='').write(t)
def ers(t,a,b): assert t.count(a)==1,(a[:60],t.count(a)); return t.replace(a,b)
t=L(f'{A}/dialoge_dienste.txt'); nl='\r\n' if '\r\n' in t else '\n'; H='einfuegen holo_droide start '
t=ers(t,'antwort m_neu | [Neu in dieser Version] Sieben neue Machtkraefte','antwort m_neu83 | [Neu in dieser Version] Ragdolls: Koerper mit Gewicht')
z=H+'antwort m_kampf | Einschlaege und Explosionen: wie im Original | kampfart einschlag 0'
t=ers(t,z,nl.join([z,H+'antwort m_kampf | Ragdolls: an, Koerper mit Gewicht | kampfart ragdoll 1',H+'antwort m_kampf | Ragdolls: aus, wie im Original | kampfart ragdoll 0']))
t=ers(t,'[Kampfgefuehl] Rueckprall, Entwaffnen, Einschlaege','[Kampfgefuehl] Rueckprall, Entwaffnen, Einschlaege, Ragdolls')
t+=nl.join(['','# ================= v2.83b Ragdolls =================',H+'knoten m_neu83',
 H+'text Version 2.83b, Koerper mit Gewicht. Eins, stoss einen Gegner mit der Macht: er rudert in der Luft, faellt und steht wieder auf. Zwei, stoss ihn ueber eine Kante: er greift danach, oder nach dem Naechsten. Drei, triff jemanden mit dem Blaster: die Hand geht an die Wunde. Zum Probieren: Kampf-Werkstatt, Seite Koerper.',
 H+'antwort ende | [Kampf-Werkstatt] Seite Koerper: hinstellen, umstossen, hochheben | kampfwerkstatt',
 H+'antwort m_kampf | [Kampfgefuehl] Ragdolls an oder aus',H+'antwort m_neu | [Machtkraefte] Und aus Version 2.82: sieben Kraefte und ihre Lehrer',H+'antwort start | Zurueck.',''])
S(f'{N}/dialoge_dienste.txt',t)
t=L(f'{A}/netz.txt'); t,n=re.subn(r'(?m)^neu [^\r\n]*','neu 2.83b | ^3NEU IN 2.83b:^7 Koerper mit Gewicht. Stoss einen Gegner mit der Macht und sieh hin. Mehr im Holonetz: [Neu in dieser Version].',t); assert n==1; S(f'{N}/netz.txt',t)
# Menue: freie Zeile 5 auf Seite 2 (Advanced), direkt ueber dem MB2-Block
zi=zipfile.ZipFile(MA); zo=zipfile.ZipFile(MN,'w',zipfile.ZIP_DEFLATED)
for i in zi.infolist():
    d=zi.read(i)
    if i.filename in('ui/ingamesetup.menu','ui/setup.menu'):
        t=d.decode('latin-1'); m=re.search(r'\t\titemDef[ \t]*\r\n\t\t\{[ \t]*\r\n\t\t\tname\t+owspur\b.*?\r\n\t\t\}\r\n',t,re.S); assert m
        b=m[0]
        for a,c in(('owspur','owragdoll'),('"Realistic Saber Trails:"','"Living Ragdolls:"'),('"ow_schwertspur"','"ow_ragdoll_an"'),('315 396 305 14','315 200 305 14')): b=ers(b,a,c)
        b=re.sub(r'descText(\s+)"[^"]*"',r'descText\1"Bodies with weight: flail, grab edges and others, hold the wound, get up again. Off = bodies of the game"',b); assert b.count('highlight19')==2
        b=b.replace('highlight19','highlight5'); t=t[:m.start()]+b+'\r\n'+t[m.start():]; assert t.count('{')-t.count('}')==d.decode('latin-1').count('{')-d.decode('latin-1').count('}'); d=t.encode('latin-1')
    zo.writestr(i.filename,d)
zo.close(); print('Menue',zipfile.ZipFile(MN).namelist())
