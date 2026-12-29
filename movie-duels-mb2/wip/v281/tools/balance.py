# God-Prompt "balance" (N08): was bringt ein Satz, ein Kristall, eine Waffe im Kampf? Ein durchgerechneter Kampf, kein Spieltest.
# Zielgefuehl: voller Satz 1.15 bis 1.35 mal so stark wie ohne, drei Teile 1.04 bis 1.18, Kristall 1.08 bis 1.28, Waffe mit Namen 1.10 bis 1.30.
# Jeder Satz hat mindestens eine Schwaeche. Kein Satz ist in allem mindestens so gut wie ein anderer derselben Familie.
# Mischungen: der staerkste Mix aus zwei Saetzen zu je drei Teilen bleibt unter dem 1.12-fachen des besten vollen Satzes.
import sys,re,itertools
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/pk/openworld'
BON='schaden schuss schutz blocken macht heilung beute leben tempo abprall loeschen'.split()
JEDER={'welle','rettung','knall','wucht','kette'}
def paare(t): return [(a,int(b)) for a,b in re.findall(r'(\w+) (-?\d+)',t)]
def dazu(s,p,mal=1):
    for k,v in p:
        if k in JEDER: s[k]=min(s.get(k,999),v)
        else: s[k]=s.get(k,0)+v*mal
    return s
def kraft(s,klinge):
    """Angriff mal Abwehr gegen Wellen: Gegner 100 Leben, 25 je Treffer, vier Gegner je Gruppe, 25 Sekunden je Gruppe"""
    g=lambda k:s.get(k,0); c=lambda k,h=25:max(-25,min(h,g(k)))
    a=1+c('schaden' if klinge else 'schuss')/100
    a*=1+g('auftakt')/100*.25                # der erste von vier Treffern
    a*=1/(1-min(g('henker'),40)/100*.55)     # letztes Stueck Leben faellt weg, nicht jeder Treffer landet dort
    a*=1+g('wut')/100*.30                    # unter 40 % Leben ist man knapp ein Drittel der Zeit
    a*=1+c('tempo')/100*.4
    if not klinge:
        a*=1+min(g('schnell'),40)/100*.8
        a*=1+g('genau')/100*.16
        a*=1+g('magazin')*.006
        if g('knall'): a*=1+35*1.4/(g('knall')*25)*.8
        if g('kette'): a*=1+2*(.6*25+8)/(g('kette')*25)*.7
    d=1/(1-c('schutz',40)/100)
    d*=1+c('leben')/100
    d*=1+c('tempo')/100*.6
    d*=1+c('heilung')*.012
    if klinge:
        d*=1+c('blocken')/100*.8
        d*=1+g('funke')*.014+g('haltung')*.006
        d*=1+c('macht')/100*.55+g('fluss')*.007
        d*=1+min(g('dorn'),60)/100*.25
    else:
        d*=1+min(g('dorn'),60)/100*.10
        if g('wucht'): d*=1+.7/g('wucht')
        d*=1+g('leise')/100*.08
    d*=1+min(g('abprall'),70)/100*.55
    if g('welle'): d*=1+.8/g('welle')
    if g('rettung'): d*=1+22/g('rettung')
    return a*d,a,d
saetze=[]
for z in open(f'{O}/ruestungen.txt',encoding='latin-1'):
    if z.startswith('satz '):
        t=[x.strip() for x in z[5:].split('|')]
        saetze.append(dict(key=t[0],name=t[1],fam=t[2],n=len(t[4].split()),teil=paare(t[5]),drei=paare(t[6]),voll=paare(t[7]),ger=t[11] if len(t)>11 else ''))
schlecht=0
def pruef(ok,t):
    global schlecht
    if not ok: schlecht+=1; print('   !!',t)
best={}; erg={}
for s in saetze:
    klinge=s['fam']!='jagd'
    if s['key'] in('sithtruppler',): klinge=False
    eins=kraft(dazu({},s['teil']),klinge)[0]
    drei=kraft(dazu(dazu({},s['teil'],3),s['drei']),klinge)
    v=dazu(dazu(dazu({},s['teil'],s['n']),s['drei']),s['voll']); voll=kraft(v,klinge)
    s.update(v=v,klinge=klinge,d3=drei[0]); erg[s['key']]=voll
    print(f"{s['fam']:5}{s['key']:16}{s['n']} Teile  1:{eins:5.2f}  3:{drei[0]:5.2f}  voll:{voll[0]:5.2f}  (Angriff {voll[1]:.2f} Abwehr {voll[2]:.2f}) {s['ger']}")
    klein=s['key'] in('wanderer','schwertmeister','reisender','grenzer')
    pruef((1.05 if klein else 1.15-.05*bool(s['ger']))<=voll[0]<=1.35,'voll ausserhalb'); pruef(1.02<=drei[0]<=1.20,'drei ausserhalb')
    pruef(klein or any(x<0 for _,x in s['teil']),'keine Schwaeche')
    if not klein: best[klinge]=max(best.get(klinge,0),voll[0])
def alles(x):  # Vektor fuer Dominanz, "jeder N." umgekehrt
    return {k:(1/v if k in JEDER else v) for k,v in x.items()}
for a,b in itertools.permutations(saetze,2):
    if a['fam']==b['fam'] and b['key'] not in('wanderer','schwertmeister','reisender','grenzer'):
        A,B=alles(a['v']),alles(b['v']); pruef(not all(A.get(k,0)>=B.get(k,0) for k in set(A)|set(B)),f"{a['key']} schlaegt {b['key']} in allem")
for kl in(True,False):
    m=[]
    for a,b in itertools.combinations([s for s in saetze if s['klinge']==kl],2):
        x=dazu(dazu(dazu(dazu({},a['teil'],3),a['drei']),b['teil'],3),b['drei']); m.append((kraft(x,kl)[0],a['key'],b['key']))
    m.sort(reverse=True); print('Mischungen','Klinge' if kl else 'Blaster','bester voller Satz %.2f'%best[kl],[(round(q,2),a,b) for q,a,b in m[:4]])
    pruef(m[0][0]<=best[kl]*1.12,'Mischung zu stark')
werte={}
for z in open(f'{O}/werkbank.txt',encoding='latin-1'):
    m=re.match(r'(teil|benannt) (.*?)\|.*?\|(.*?)\|',z)
    if m:
        k=m[2].split(); werte[('waffe',k[0]) if m[1]=='benannt' else (k[0],k[1])]=paare(m[3])
wirk={}
for z in open(f'{O}/lohn.txt',encoding='latin-1'):
    if z.startswith('stueck '): t=z.split(); wirk[(t[1],t[2])]=paare(' '.join(t[3:]))
ALT={('kyber','orange'),('lauf','t21')}
grenze={'kyber':(1.04,1.28),'waffe':(1.10,1.30),'lauf':(1.02,1.28),'visier':(1.02,1.28)}
for art in grenze:
    r=[]
    for k,b in werte.items():
        if k[0]==art:
            x=dazu(dazu({},b),wirk.get(k,[])); q=kraft(x,art=='kyber')[0]; r.append((round(q,2),k[1]))
            if k in ALT: continue # schon in Joels Spiel, nicht Teil von v2.79
            pruef(grenze[art][0]<=q<=grenze[art][1],f'{k} {q:.2f}')
    r.sort(reverse=True); print(art,' '.join(f'{k} {q}' for q,k in r))
print('Balance:',schlecht,'Befunde')
