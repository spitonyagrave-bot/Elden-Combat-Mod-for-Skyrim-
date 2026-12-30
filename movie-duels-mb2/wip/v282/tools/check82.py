# check82.py [openworld]: druck.txt gegen Quests, Szenen, Figurentypen
import re,sys,glob,os
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/pk/openworld'; L=lambda f:open(f,encoding='latin-1').read(); err=0
def E(*a):
    global err; err+=1; print('!!',*a)
q={}
for f in glob.glob(O+'/quests_*.txt'):
    for b in re.split(r'(?m)^quest ',L(f))[1:]: q[b.split()[0]]=b
sz=dict((m[0],m[1]) for m in re.findall(r'(?ms)^szene (\w+)\n(.*?)^ende$',''.join(L(f) for f in glob.glob(O+'/szenen*.txt'))))
typ=set(x.lower() for x in L('/tmp/npctypen.txt').split()) if os.path.exists('/tmp/npctypen.txt') else None
fehlt={}
arten='sturm vor halten sprengen flucht boss retten wahl'.split(); cur=None; n=t=0
def types(s,wo):
    if typ is None or not s: return
    l=re.split('[,|]',s)
    if not any(x.lower() in typ for x in l): E('kein Typ vorhanden',wo,s)
    for x in l:
        if x.lower() not in typ: fehlt.setdefault(x,0); fehlt[x]+=1
for i,z in enumerate(L(O+'/druck.txt').split('\n'),1):
    if not z or z[0]=='#': continue
    p=[x.strip() for x in z.split('|')]; w=p[0].split()
    if len(z)>900: E(i,'Zeile zu lang')
    if w[0]=='druck':
        n+=1; Q,ab,zu,k=w[1],int(w[2]),int(w[3]),w[4]; cur=z; b=q.get(Q); types(p[2],i)
        if not b: E(i,'Quest',Q); continue
        g=dict((int(a),c.split()) for a,c in re.findall(r'(?m)^ziel (\d+) ([^|]*)',b))
        if ab not in g: E(i,'Ziel fehlt',Q,ab); continue
        if re.search(rf'(?m)^(einsatz|station) {ab} ',b): E(i,'Einsatz noch da',Q)
        if zu:
            if zu not in g: E(i,'ZU fehlt',Q,zu)
            if g[ab][0]!='text': E(i,'Ziel nicht text',Q,g[ab])
        else:
            if g[ab][0] not in('rede','kampf'): E(i,'Ziel ohne Figur',Q,g[ab]); continue
            m=re.search(rf'(?m)^figur {g[ab][1]} .*? {re.escape(k)} .*?ab (\d+) bis (\d+)',b)
            if not m or not int(m[1])<=ab<=int(m[2]): E(i,'Figur nicht da',Q,g[ab][1],k)
            if re.search(rf'(?m)^dialog figur {g[ab][1]}$[\s\S]*?^knoten ziel{ab}\b',''.join(L(f) for f in glob.glob(O+'/dialoge*.txt')+['/mnt/project-files/spieldateien/openworld/dialoge.txt'])) is None and g[ab][0]=='rede' and Q not in('rm_flotte1x',): E(i,'Dialog fehlt',Q,g[ab][1],ab)
        s=p[4] if len(p)>4 else ''
        if s:
            if s not in sz: E(i,'Szene',s)
            else:
                for f in set(re.findall(r'(?m)^(?:.*\| )?(?:kamera|sag) (\w+)',sz[s]))-{'spieler','holo'}:
                    m=re.search(rf'(?m)^figur {f} .*?ab (\d+) bis (\d+)',b)
                    if not m or not int(m[1])<=ab<=int(m[2]): E(i,'Szenenfigur',s,f)
        continue
    if w[0]=='freund':
        types(p[1],i)
        if p[3] not in('sturm','scharf','schutz'): E(i,p[3])
    elif w[0]=='takt':
        t+=1; a=w[1]
        if a not in arten: E(i,a); continue
        if a!='vor' and not w[2].isdigit(): E(i,'Zahl',z)
        for x in w[2:]:
            if x.startswith('szene='):
                s=x[6:]
                if s not in sz: E(i,'Szene',s)
                elif set(re.findall(r'(?m)^(?:kamera|sag) (\w+)',sz[s]))-{'spieler'}: E(i,'Szene braucht Figur',s)
            if x.startswith('feinde='): types(x[7:],i)
            if x.startswith('regel='):
                r=x[6:].split(',')
                if len(r)!=3 and a=='boss' and len(r)>3 or set(r)-set('schild helfer dunkel jagd beschuss doppel wut'.split()): E(i,x)
                if 'doppel' in r and (len(p)<5 or not p[4]): E(i,'doppel ohne Typ')
        if a in('boss','retten','wahl'): types(p[2],i); p[3] or E(i,'Name')
        if a=='wahl' and len(p)<7: E(i,'Folgen')
    elif w[0]=='sag':
        if w[1] not in('an','mitte','ende') or len(p)!=3: E(i,z)
        if len(p[2])>230: E(i,'Satz lang',len(p[2]))
        if '(' in p[2]: E(i,'Regieanweisung')
    else: E(i,z)
print('Typen, die hier fehlen (Ersatz greift):',sorted(fehlt)); print(f'DRUCK {n} Einsaetze {t} Takte, {err} Fehler')
