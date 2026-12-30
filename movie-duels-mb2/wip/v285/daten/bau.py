# bau.py ALT(openworld) NEU: haengt die 21 Lehrstunden (lehre.txt) an Quests, druck, Gespraeche und wege.txt
import sys,os,re
A,N=sys.argv[1:3]; W=os.path.dirname(os.path.abspath(__file__))
L=lambda f:open(f,encoding='latin-1').read()
def S(n,t): t.encode('ascii'); open(f'{N}/{n}','a',encoding='latin-1').write(t)
def neu(n):
    if not os.path.exists(f'{N}/{n}'): open(f'{N}/{n}','w',encoding='latin-1').write(L(f'{A}/{n}').rstrip('\n')+'\n\n')
BANDE=lambda f:'imperium' if re.search('stormtr|purge',f) else 'separatisten' if 'droid' in f else 'bande'
lehrer=[]; cur=None
for i,z in enumerate(open(W+'/lehre.txt').read().split('\n'),1):
    if not z or z[0]=='#': continue
    w=z.split()[0]; r=z[len(w):].strip()
    if w=='lehrer':
        p=[x.strip() for x in z[7:].split(' | ')]
        lehrer.append(dict(wort=p[0],kurz=p[1],typ=p[2],name=p[3],ende=p[4],von=p[5],st=[]))
    elif w=='stunde':
        p=[x.strip() for x in r.split('|')]; k=p[0].split()
        cur=dict(n=int(k[0]),karte=k[1],aera=k[2],leer='leer' in k,titel=p[1],feinde=p[2],ziel=p[3],druck=[],ja=[],typ=lehrer[-1]['typ'],name=lehrer[-1]['name']); lehrer[-1]['st'].append(cur)
    elif w in('takt','sag','freund'): cur['druck'].append(z)
    elif w=='wer': cur['typ'],cur['name']=[x.strip() for x in r.lstrip('| ').split(' | ')]
    elif w=='rede': cur['rede']=r.lstrip('| ')
    elif w=='ja': cur['ja'].append([x.strip() for x in r.lstrip('| ').split('|')])
    elif w=='schluss': cur['schluss']=r.lstrip('| ')
    else: raise SystemExit(f'lehre.txt {i}: {z}')
q=["# Neue Machtkraefte: 21 Lehrstunden, erzeugt aus wip/v285/daten/lehre.txt"]; d=[]; g=[]; m=["# ---- Machtlehre: sieben neue Machtkraefte, je drei Lehrstunden"]
STUFE=['Stufe 1','Stufe 2','Stufe 3']
KR=dict(schrei='Der Machtschrei',sturm='Der Machtsturm',mahl='Der Mahlstrom',feld='Das Todesfeld',qual='Die Qual der Erinnerung',seuche='Die Machtseuche',medit='Die Kampfmeditation')
KN={k:v.split(' ',1)[1] for k,v in KR.items()}
# beendet heisst: der Lehrer hat seinen Preis genannt. Der Satz im Auftragsbuch danach.
for l in lehrer:
    assert len(l['st'])==3,l['wort']
    for s in l['st']:
        n=s['n']; wort=f"mk{l['wort']}{n}"; Q='rm_'+wort; k=l['kurz']+str(n); K=s['karte']
        lohn=f"credits +{250+150*n}; item bacta 1"+('; moral +2' if l['ende']=='hell' else '; moral -1')
        q+=['',f'quest {Q}',f"titel {s['titel']}",f'mission {wort} {K}',f"missionsaera {s['aera']}",'heimkehr' if 0 else None,
            f"figur {k} {s['typ']} {K} wache keine ab 1 bis 1 einzig heisst {s['name']}",f"ziel 1 rede {k} | {s['ziel']}",
            f"ende {l['ende']} | {KR[l['wort']]}, {STUFE[n-1]}, gehoert jetzt dir. Gelernt bei: {s['name']}. | {lohn}"]
        d+=['',f"druck {Q} 1 0 {K}{' leer' if s['leer'] else ''} kraft={l['wort']}:{n} | {s['titel']} | {s['feinde']} | {BANDE(s['feinde'])}"]+s['druck']
        ab=f"quest {Q} ende {l['ende']}; macht {l['wort']} {n}"
        g+=['',f'dialog figur {k}','knoten start',f"text {s['rede']}",f"antwort ende | {s['schluss']}",'knoten ziel1',f"text {s['rede']}"]
        for j,x in enumerate(s['ja']): g.append(f'antwort a{j} | {x[0]}')
        for j,x in enumerate(s['ja']): g+=[f'knoten a{j}',f'text {x[1]}',f"antwort ende | {s['schluss']} | "+(x[2]+'; ' if len(x)>2 else '')+ab]
        m.append(f"mission {wort} | neben:Machtlehre | jedi,exil,jaeger,sith,inq,imp,reb,kus,rep | {'' if n==1 else 'mk'+l['wort']+str(n-1)} |")
        for t in [s['rede']]+[x[1] for x in s['ja']]+s['druck']: assert '(' not in t,t
    m.append(f"von {','.join('mk'+l['wort']+str(n) for n in (1,2,3))} | {l['von']}")
# Holonetz: [Neu] und [Machtlehre]
H='einfuegen holo_droide start '; h=['',H+'knoten m_neu',
 H+'text Version 2.82, sieben Machtkraefte, die es vorher nicht gab. Eins, die Stimme in der Sith-Akademie von Korriban lehrt dich den Machtschrei. Zwei, auf Geonosis ruft Darth Sidious mit dir ein Gewitter. Drei, in der Kampf-Werkstatt probierst du alle sieben sofort aus.',
 H+'antwort ende | [Hinfliegen] Korriban, Der erste Atem | braucht nicht wert mk_schrei 1; mission mkschrei1',
 H+'antwort ende | [Hinfliegen] Geonosis, Wetterleuchten | braucht nicht wert mk_sturm 1; mission mksturm1',
 H+'antwort ende | [Kampf-Werkstatt] Seite Machtkraft: alle sieben ausprobieren | kampfwerkstatt',
 H+'antwort m_lehre | [Machtlehre] Alle sieben Lehrer',H+'antwort gx_neu | [Lebendige Galaxis] Und aus Version 2.81: Gesichter, Auftragsbrett, Gitter',H+'antwort start | Zurueck.',
 H+'knoten m_lehre',H+'text Sieben Lehrer, sieben Kraefte, je drei Stufen. Jede Zeile bringt dich zur naechsten Lehrstunde. Gelernte Kraefte liegen im Rad deiner Machtkraefte.']
for l in lehrer:
    for s in l['st']:
        n=s['n']; h.append(H+f"antwort ende | [{KN[l['wort']]}, Stufe {n}] {l['name']}: {s['titel']} | "+(f"braucht wert mk_{l['wort']} {n-1}; " if n>1 else '')+f"braucht nicht wert mk_{l['wort']} {n}; mission mk{l['wort']}{n}")
h.append(H+'antwort start | Zurueck.')
open(f'{N}/quests_macht.txt','w').write('\n'.join(x for x in q if x is not None)+'\n')
for n,t in(('druck.txt',d),('dialoge_dienste.txt',g),('wege.txt',m)): neu(n); S(n,'\n'.join(t)+'\n')
S('dialoge_dienste.txt','\n'.join(h)+'\n')
t=L(f'{N}/dialoge_dienste.txt'); a='antwort gx_neu | [Neu in dieser Version] Was ist anders?'; assert t.count(a)==1
t=t.replace(a,'antwort m_neu | [Neu in dieser Version] Sieben neue Machtkraefte'); open(f'{N}/dialoge_dienste.txt','w',encoding='latin-1').write(t)
t=L(f'{A}/netz.txt'); assert len(re.findall(r'(?m)^neu ',t))==1
t=re.sub(r'(?m)^neu .*$','neu 2.82 | ^3NEU IN 2.82:^7 Sieben Machtkraefte, die es vorher nicht gab. Korriban ruft nach dir. Mehr im Holonetz: [Neu in dieser Version].',t); open(f'{N}/netz.txt','w',encoding='latin-1').write(t)
