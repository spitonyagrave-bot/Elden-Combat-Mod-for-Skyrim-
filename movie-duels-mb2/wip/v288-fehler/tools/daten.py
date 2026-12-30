# daten.py ALT(openworld v2.87b) NEU(openworld): Begegnungen, Tutaminis-Lehrstunden, Neu-Seite v2.88
import sys,os,re
A,N=sys.argv[1:3]; W=os.path.dirname(os.path.abspath(__file__))+'/../daten/'
L=lambda f:open(f,encoding='latin-1').read()
def E(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a); return t.replace(a,b)
def S(n,t): t.encode('ascii'); open(f'{N}/{n}','w',encoding='latin-1',newline='\n').write(t)
D=L(f'{A}/dialoge_dienste.txt').rstrip('\n')+'\n'
S('begegnungen.txt',L(W+'begegnungen.txt'))
D+=L(W+'begegnungen_dialoge.txt')
if os.path.exists(W+'lehre.txt'):
    lehrer=[]; cur=None
    for i,z in enumerate(L(W+'lehre.txt').split('\n'),1):
        if not z or z[0]=='#': continue
        w=z.split()[0]; r=z[len(w):].strip()
        if w=='lehrer':
            p=[x.strip() for x in z[7:].split(' | ')]; lehrer.append(dict(wort=p[0],kurz=p[1],typ=p[2],name=p[3],ende=p[4],von=p[5],kr=p[6],st=[]))
        elif w=='stunde':
            p=[x.strip() for x in r.split('|')]; k=p[0].split()
            cur=dict(n=int(k[0]),karte=k[1],aera=k[2],leer='leer' in k,titel=p[1],feinde=p[2],ziel=p[3],druck=[],ja=[]); lehrer[-1]['st'].append(cur)
        elif w in('takt','sag','freund'): cur['druck'].append(z)
        elif w=='rede': cur['rede']=r.lstrip('| ')
        elif w=='ja': cur['ja'].append([x.strip() for x in r.lstrip('| ').split('|')])
        elif w=='schluss': cur['schluss']=r.lstrip('| ')
        else: raise SystemExit(f'lehre.txt {i}: {z}')
    BANDE=lambda f:'imperium' if re.search('stormtr|purge',f) else 'separatisten' if 'droid' in f else 'bande'
    q=['','# v2.88 Tutaminis, erzeugt aus wip/v288-fehler/daten/lehre.txt']; d=['# v2.88 Tutaminis']; g=['','# ================= v2.88 TUTAMINIS =================']; m=['# ---- v2.88 Tutaminis']; h=[]
    H='einfuegen holo_droide start '
    for l in lehrer:
        for s in l['st']:
            n=s['n']; wort=f"mk{l['wort']}{n}"; Q='rm_'+wort; k=l['kurz']+str(n); K=s['karte']
            lohn=f"credits +{250+150*n}; item bacta 1"+('; moral +2' if l['ende']=='hell' else '; moral -1')
            q+=['',f'quest {Q}',f"titel {s['titel']}",f'mission {wort} {K}',f"missionsaera {s['aera']}",
                f"figur {k} {l['typ']} {K} wache keine ab 1 bis 1 einzig heisst {l['name']}",f"ziel 1 rede {k} | {s['ziel']}",
                f"ende {l['ende']} | {l['kr']}, Stufe {n}, gehoert jetzt dir. Gelernt bei: {l['name']}. | {lohn}"]
            d+=['',f"druck {Q} 1 0 {K}{' leer' if s['leer'] else ''} kraft={l['wort']}:{n} | {s['titel']} | {s['feinde']} | {BANDE(s['feinde'])}"]+s['druck']
            ab=f"quest {Q} ende {l['ende']}; macht {l['wort']} {n}"
            g+=['',f'dialog figur {k}','knoten start',f"text {s['rede']}",f"antwort ende | {s['schluss']}",'knoten ziel1',f"text {s['rede']}"]
            for j,x in enumerate(s['ja']): g.append(f'antwort a{j} | {x[0]}')
            for j,x in enumerate(s['ja']): g+=[f'knoten a{j}',f'text {x[1]}',f"antwort ende | {s['schluss']} | {ab}"]
            m.append(f"mission {wort} | neben:Machtlehre | jedi,exil,jaeger,sith,inq,imp,reb,kus,rep | {'' if n==1 else 'mk'+l['wort']+str(n-1)} |")
            h.append(H+f"antwort ende | [{l['kr']}, Stufe {n}] {l['name']}: {s['titel']} | "+(f"braucht wert mk_{l['wort']} {n-1}; " if n>1 else '')+f"braucht nicht wert mk_{l['wort']} {n}; mission {wort}")
        m.append(f"von {','.join('mk'+l['wort']+str(n) for n in (1,2,3))} | {l['von']}")
    for n,t in(('quests_macht.txt',q),('druck.txt',d),('wege.txt',m)): S(n,L(f'{A}/{n}').rstrip('\n')+'\n'+'\n'.join(t)+'\n')
    D+='\n'.join(g)+'\n'
    a='Jede Zeile bringt dich zur naechsten Lehrstunde. Gelernte Kraefte liegen im Rad deiner Machtkraefte.'
    D=E(D,'text Sieben Lehrer, sieben Kraefte, je drei Stufen. '+a,'text Acht Lehrer, acht Kraefte, je drei Stufen. '+a+'\n'+'\n'.join(h))
    D=E(D,'[Machtlehre] Alle sieben Lehrer','[Machtlehre] Alle acht Lehrer',2)
D=E(D,'antwort wa_neu | [Neu in dieser Version] Selbst fliegen','antwort bg_neu | [Neu in dieser Version] Leute, die auf dich zukommen')
D=E(D,'antwort rg_neu | [Version 2.87] Ragdolls, Runde 2','antwort rg_neu | [Version 2.89] Ragdolls, Runde 2')   # falsche Nummer aus bau90
D+=L(W+'neu.txt')
S('dialoge_dienste.txt',D)
t=L(f'{A}/netz.txt'); assert len(re.findall(r'(?m)^neu ',t))==1
S('netz.txt',re.sub(r'(?m)^neu .*$','neu 2.91 | ^3NEU IN 2.91:^7 Es gibt Leute, die nicht warten, bis du sie ansprichst. Und Yoda hat ein Holocron hinterlassen. Mehr im Holonetz: [Neu in dieser Version].',t))
