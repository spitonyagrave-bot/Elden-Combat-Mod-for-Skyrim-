# bau86.py ALT(openworld v2.85) NEU: v2.86. Machtsturm bei Sidious im Buero (SPOILER), Seite Neu, Meldung
import sys,re
A,N=sys.argv[1:3]
L=lambda n:open(f'{A}/{n}',encoding='latin-1').read()
def W(n,t): t.encode('latin-1'); open(f'{N}/{n}','w',encoding='latin-1').write(t)
def block(t,von,bis,neu):
    i=t.index(von); assert t.count(von)==1,von; j=t.index(bis,i+1); return t[:i]+neu+t[j:]
PAL='md_emperor|md_sidious_ep3_robed|md_sidious|md_palpatine'
# ---- Auftraege
q=L('quests_macht.txt'); qa=q
q=block(q,'quest rm_mksturm1','quest rm_mksturm2',f'''quest rm_mksturm1
titel Wetterleuchten
mission mksturm1 duel_office
missionsaera eigene
figur mkb_buero1 {PAL} duel_office wache keine ab 1 bis 1 einzig heisst Darth Sidious
ziel 1 rede mkb_buero1 | Coruscant, Kanzlerbuero: Jemand hat Soeldner bis vor seinen Schreibtisch bezahlt. Darth Sidious will ein Gewitter sehen.
ende dunkel | Der Machtsturm, Stufe 1, gehoert jetzt dir. Gelernt bei: Darth Sidious. | credits +400; item bacta 1; moral -1

''')
q=block(q,'quest rm_mksturm2','quest rm_mksturm3',f'''quest rm_mksturm2
titel Schlechtes Wetter im Senat
mission mksturm2 duel_office
missionsaera eigene
figur mkb_buero2 {PAL} duel_office wache keine ab 1 bis 1 einzig heisst Darth Sidious
ziel 1 rede mkb_buero2 | Coruscant, Kanzlerbuero: Kommandodroiden wollen eine Liste, die Darth Sidious nicht teilen will.
ende dunkel | Der Machtsturm, Stufe 2, gehoert jetzt dir. Gelernt bei: Darth Sidious. | credits +550; item bacta 1; moral -1

''')
i=q.index('quest rm_mksturm3'); j=q.index('quest ',i+6); b=q[i:j]
for a,c in (('missionsaera imperium','missionsaera eigene'),('mkb_sidious3','mkb_byss3'),('Der Imperator kuemmert sich nicht selbst darum','Darth Sidious kuemmert sich nicht selbst darum'),('heisst Der Imperator','heisst Darth Sidious'),('Gelernt bei: Der Imperator','Gelernt bei: Darth Sidious')):
    assert a in b,a; b=b.replace(a,c)
q=q[:i]+b+q[j:]; W('quests_macht.txt',q)
# ---- Kaempfe
d=L('druck.txt')
d=block(d,'druck rm_mksturm1 ','druck rm_mksturm2 ','''druck rm_mksturm1 1 0 duel_office leer kraft=sturm:1 | Wetterleuchten | human_merc,Weequay,Rodian | bande
takt sturm 6 | Ein klarer Himmel. Noch
sag an | Darth Sidious | Kein Wind, keine Wolke. Nur eine hohe Decke, mein Freund. Fuell sie.
sag mitte | Soeldner | Seit wann regnet es in einem Buero?
takt halten 32 alarm | Den Platz unter der Wolke halten
sag an | Darth Sidious | Ein Blitz aus der Hand ist Zorn. Ein Blitz aus der Wolke ist Geduld. Warte, bis sie darunter stehen.
takt boss 460 tot regel=wut,helfer,beschuss | Der Makler | human_merc_key,Trandoshan,human_merc | Makler Dorbo
sag an | Makler Dorbo | Dieser Schreibtisch ist schon verkauft! Dein Kopf auch, gleich!
sag ende | Darth Sidious | Er hat nach oben gesehen. Das tun sie alle. Es nuetzt nur nichts.

''')
d=block(d,'druck rm_mksturm2 ','druck rm_mksturm3 ','''druck rm_mksturm2 1 0 duel_office leer kraft=sturm:2 | Schlechtes Wetter im Senat | bxdroid,battledroid,md_sbd_am | separatisten
takt sturm 6 dunkel | Sie haben den Strom gekappt
sag an | Darth Sidious | Im Senat wird immer gedonnert. Niemandem wird auffallen, dass es heute mein Donner ist.
takt sprengen 2 alarm | Die Sender der Droiden zerstoeren | Sender ueberlasten...
sag an | Kommandodroide BX-9 | Meldung: Blitzschlag. Meldung: noch einer. Meldung: Es ist kein Zufall.
takt sturm 7 hinten | Lass ihn springen
sag an | Darth Sidious | Metall steht gern nebeneinander. Sei hoeflich. Verbinde sie.

''')
i=d.index('druck rm_mksturm3 '); j=d.index('druck ',i+6); b=d[i:j]
b=b.replace('| rebel2,rebel,human_merc |','| human_merc,Trandoshan,Rodian |',1).replace('sag an | Der Imperator |','sag an | Darth Sidious |').replace('| rebel2,rebel,human_merc | Captain','| human_merc_key,human_merc | Captain')
assert 'rebel' not in b and 'Imperator' not in b; d=d[:i]+b+d[j:]; W('druck.txt',d)
# ---- Gespraeche: neue Figurennamen, geaenderte Saetze
t=L('dialoge_dienste.txt')
for a,b in (('dialog figur mkb_sidious1','dialog figur mkb_buero1'),('dialog figur mkb_sidious2','dialog figur mkb_buero2'),('dialog figur mkb_sidious3','dialog figur mkb_byss3')):
    assert t.count(a)==1; t=t.replace(a,b)
a='text Die Liste ist im Meer. Fragt nicht'; assert t.count(a)==2; t=t.replace(a,'text Die Liste ist Asche. Fragt nicht')
a='antwort ende | Ja, mein Imperator.'; assert a in t; t=t.replace(a,'antwort ende | Ja, mein Lord.')
H='einfuegen holo_droide start '
i=t.index(H+'knoten m_neu'); j=t.index(H+'knoten m_lehre'); 
b=t[i:j] # Seite aus v2.82 bleibt, nur der Ort stimmt nicht mehr
for x,y in (('auf Geonosis ruft Darth Sidious mit dir ein Gewitter','im Kanzlerbuero ruft Darth Sidious mit dir ein Gewitter'),('[Hinfliegen] Geonosis, Wetterleuchten','[Hinfliegen] Kanzlerbuero, Wetterleuchten')): assert b.count(x)==1; b=b.replace(x,y)
t=t[:i]+b+t[j:]
a='antwort rg_neu | [Neu in dieser Version] Ragdolls: Koerper mit Gewicht'; assert t.count(a)==1; t=t.replace(a,'antwort tf_neu | [Neu in dieser Version] Reisen, Uebungen, Sidious')
t=t.rstrip('\n')+'\n\n# ================= v2.86 Testfehler =================\n'+'\n'.join(H+x for x in ['knoten tf_neu',
 'text Version 2.86 raeumt auf. Eins, jede Reise beginnt auf deinem Schiff. Du waehlst ein Ziel, stehst an Bord, und dann kommt der Sprung. Zwei, Darth Sidious lehrt den Machtsturm in seinem Buero. Drei, wer eine Uebung verliert, steht einfach wieder auf.',
 'antwort ende | [Hinfliegen] Kanzlerbuero, Wetterleuchten | braucht nicht wert mk_sturm 1; mission mksturm1',
 'antwort m_lehre | [Machtlehre] Alle sieben Lehrer','antwort rg_neu | [Version 2.85] Ragdolls, Koerper mit Gewicht','antwort start | Zurueck.'])+'\n'
t=t.replace('Version 2.83b, Koerper mit Gewicht','Version 2.85, Koerper mit Gewicht').replace('Schlechtes Wetter ueber Tipoca | braucht','Schlechtes Wetter im Senat | braucht').replace('[Machtsturm, Stufe 3] Der Imperator','[Machtsturm, Stufe 3] Darth Sidious')
z=['','# v2.86: der Machtsturm beginnt bei ihm selbst']
for wer in ('kaiser','kanzler'):
    for n,s in ((1,'Lehrt mich das Gewitter.'),(2,'Ich bin bereit fuer die zweite Lehre.'),(3,'Ich bin bereit fuer die letzte Lehre.')):
        z.append(f"einfuegen {wer} start antwort ende | [Machtsturm, Stufe {n}] {s} | "+(f"braucht wert mk_sturm {n-1}; " if n>1 else '')+f"braucht nicht wert mk_sturm {n}; mission mksturm{n}")
W('dialoge_dienste.txt',t.rstrip('\n')+'\n'+'\n'.join(z)+'\n')
t=L('netz.txt'); assert len(re.findall(r'(?m)^neu ',t))==1
W('netz.txt',re.sub(r'(?m)^neu .*$','neu 2.86 | ^3NEU IN 2.86:^7 Jede Reise beginnt auf deinem Schiff. Darth Sidious lehrt den Machtsturm in seinem Buero. Mehr im Holonetz: [Neu in dieser Version].',t))
