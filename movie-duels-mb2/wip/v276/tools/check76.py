import re,sys,os
dl={};basisknoten={};cur=None;node=None;err=0
def E(*a):
    global err;err+=1;print('FEHLER',*a)
base=open(sys.argv[1],encoding='latin-1').read().replace('\r','')
known={'weg','rebell','kus','zw','clan'}|set(re.findall(r'(?:^|[|;])\s*([a-z]+)',"\n".join(l.split('|',2)[2] if l.count('|')>1 else '' for l in base.split('\n') if l.startswith(('antwort','stil'))),re.M))|{'gefolge','dejarik','ensemble','ws','warten','wuerfel','pose','hq','einfluss','klinik','mission','hud','festung','laufbahn','crew','grab','ort','schlacht','schiffe','leben','chance','welt','abgang','kampf','garderobe','tagwerk','laden','film','funk','flug','gefangener','raumhafen','ansicht','reisen','werkbank','uebung','ns','dienst','imperium','senat','front','erholung','trakt'}
stile=set(x for l in base.split('\n') if l.startswith(('stil ','anrede ')) for x in re.split('[, ]+',l.split('|')[0].split(' ',1)[1].strip()))
items=set(re.findall(r'(?:nimm|item) ([\w-]+)',base))
Z=os.path.dirname(os.path.abspath(__file__))+'/../../zivilisten-v1/openworld/'
txt=open('dialoge_dienste.txt').read()+'\n'+open(Z+'dialoge_zivil.txt').read();assert txt.isascii()
nn=0
for l in txt.split('\n'):
    if not l or l[0]=='#':continue
    if len(l)>500:E('zeile lang',l[:60])
    if l.startswith('ersetzen '):continue
    if l.startswith('einfuegen '):
        _,d,k,l=l.split(' ',3);
        
        if cur!=d:
            cur=d;dl.setdefault(d,{'start':[]});node='start'
            if ('dialog figur '+d+'\n' if 'dialog figur '+d+'\n' in base else 'dialog '+d+'\n') not in base:E('ziel-dialog fehlt',d);basisknoten[d]=set()
            else:b=base.split(('dialog figur '+d+'\n' if 'dialog figur '+d+'\n' in base else 'dialog '+d+'\n'),1)[1].split('\ndialog ',1)[0]
            if ('dialog figur '+d+'\n' if 'dialog figur '+d+'\n' in base else 'dialog '+d+'\n') in base:basisknoten[d]=set(re.findall(r'^knoten (\S+)',b,re.M))
    w,r=l.split(' ',1)
    if w=='dialog':
        cur=r
        if cur in dl:E('doppelt',cur)
        if re.search(r'^dialog '+re.escape(r)+'$',base,re.M):E('gibt es schon',r)
        dl[cur]={};node=None
    elif w=='knoten':
        if r in dl[cur]:E('knoten doppelt',cur,r)
        dl[cur][r]=[];node=r;nz=0
    elif w=='zufall':
        nz+=1
        if nz>6:E('zu viele zufall',cur,node)
        if len(r)>198:E('text',l)
    elif w=='text': pass
    elif w in('antwort','stil','anrede'):
        p=[x.strip() for x in r.split('|')]
        if w=='antwort':dl[cur][node].append(p[0])
        else:
            for s in p[0].split(','):
                if s not in stile:E('stil?',s)
        if w!='anrede' :
            if len(p[1])>155:E('antwort lang',l)
            for c in (p[2].split(';') if len(p)>2 else []):
                c=c.strip().split()
                if c[0] not in known:E('befehl?',c,l)
                if c[0] in('nimm','item') and c[1] not in items:print('neuer gegenstand',c[1])
    else:E('wort?',l[:80])
for d,k in dl.items():
    if 'start' not in k:E('kein start',d)
    for n,a in k.items():
        if not a and not (n=='start' and d in basisknoten):E('knoten ohne antwort',d,n)
        for z in a:
            if z!='ende' and z not in k and z not in basisknoten.get(d,()):E('ziel fehlt',d,n,z)
en=open('ensembles.txt').read()+open('ensembles_welt.txt').read()+open('ensembles_laden.txt').read()+'\n'+open('ensembles_theken.txt').read()+'\n'+open(Z+'ensembles_zivil.txt').read();assert en.isascii()
use=set(re.findall(r'(?:dialog|danach)=(\S+)',re.sub(r'^#.*$','',en,flags=re.M)))
for u in use:
    if u not in dl:E('dialog fehlt',u)
0 and print('unbenutzt',set(dl)-use);pre=set(re.findall(r'^prefab (\S+)',en,re.M));ty=set(re.findall(r'^typen (\S+)',en,re.M))
for t in re.findall(r'@(\w+)',en):
    if t not in ty and t!='NAME':E('typ',t)
for l in en.split('\n'):
    if l.startswith('plan '):
        for p in l.split()[4:]:
            if p not in pre:E('prefab',p)
    if l.startswith('ruf ') and len(l)>120:E('ruf lang',l)
for p in re.findall(r'ensemble hier (\S+)',txt)+[l.split()[3] for l in open('ensemble_plaetze.txt') if l.startswith('setze')]:
    if p not in pre:E('prefab',p)
import os
maps={f[:-4].lower() for f in os.listdir('.')}
for l in en.split('\n'):
    if l.startswith('karten '):
        for m in l.split()[2:]:
            if m.lower() not in maps:E('karte',m)
print(len(dl),'dialoge',sum(map(len,dl.values())),'knoten',len(pre),'prefabs',err,'Fehler')
sz=set(re.findall(r'^szene (\S+)',open('szenen.txt',encoding='latin-1').read(),re.M))
keys_set=set(re.findall(r'ws folge (\w+ \d)',txt))|set(re.findall(r'^(?:gehen|tod) (\w+ \d)',en,re.M))
for f in re.findall(r'^film (\S+)',en,re.M):
    if f not in sz:E('szene',f)
wk=set(re.findall(r'^wenn (\w+ \d)',en,re.M))
print('wenn ohne ausloeser',wk-keys_set);print('ausloeser ohne folge',sorted(keys_set-wk))
used=set()
for l in en.split('\n'):
    if l.startswith(('weltfolge','weltfilm')):used|=set(l.split()[3:])
    if l.startswith(('weltleise','plan ')):used|=set(l.split()[4:])
for p in used:
    if p not in pre:E('prefab',p)
print('prefab ungenutzt',pre-used-set(l.split()[3] for l in open('ensemble_plaetze.txt') if l.startswith('setze')))
print('laengste antwort',max(len(l) for l in txt.split('\n')))
for l in txt.split('\n'):
    if l.startswith('antwort') and l.count('|')>1 and len(l.split('|',2)[2])>395:E('cmds')
    if l.startswith('text ') and len(l)>420:E('text lang',len(l))

# ---- v2.59: missions, sections, sick bay ----
alt=set(re.findall(r'^quest (\S+)',open(sys.argv[2],encoding='latin-1').read().replace('\r',''),re.M))
fig=set(re.findall(r'^figur (\S+)',open(sys.argv[2],encoding='latin-1').read(),re.M))
W={"kampf","patrouille","hinterhalt","kontrolle","zeuge","terminal","spur","verbuendet","halten","sabotage","eskorte","kurier","ziel","finale","gefangener"}
for l in open('quests_abschnitte.txt'):
    w=l.split()
    if not w or l[0]=='#':continue
    if w[0]=='zuquest' and w[1] not in alt:E('quest',w[1])
    if w[0]=='einsatz' and w[2] not in fig:E('figur',w[2])
    if w[0]=='station' and w[2] not in W:E('station',w[2])
qr=open('quests_raven.txt',encoding='latin-1').read()
for z in re.findall(r'^szene \d (\S+)',qr,re.M)+re.findall(r'@(sz_\w+)',qr):
    if z not in sz:E('szene fehlt',z)
for l in open('krankenhaus.txt'):
    if l.startswith('klinik'):
        m=l.split()[3]
        if m.lower() not in maps:print('klinik-karte ohne liste',m)

# ---- v2.61: crew ----
qc=open('quests_crew.txt').read()+'\n'+open('quests_basen.txt').read()+'\n'+open('quests_meister.txt').read()+'\n'+open('quests_spuren.txt').read()+'\n'+open('quests_leben.txt').read()+'\n'+open('quests_fang.txt').read()+'\n'+open('quests_dienst.txt').read(); assert qc.isascii()
szt=open('szenen.txt',encoding='latin-1').read()
for z in re.findall(r'^szene \d (\S+)',qc,re.M)+re.findall(r'@(sz_\w+)',qc):
    if z not in sz:E('szene fehlt',z)
def kn(n):
    return dl.get('figur '+n) or dl.get(n) or {}
for qb in qc.split('\nquest ')[1:]:
    qn=qb.split('\n')[0]; figs=dict((l.split()[1],l) for l in qb.split('\n') if l.startswith('figur '))
    ziele={int(z) for z in re.findall(r'^ziel (\d+)',qb,re.M)}
    if qb.count('\nstation')and max(len(l.split('|',1)[1]) for l in qb.split('\n') if l.startswith('station'))>250:E('station lang',qn)
    for l in qb.split('\n'):
        w=l.split()
        if not w:continue
        if w[0]=='station' and w[2] not in W:E('station',l)
        if w[0]=='einsatz' and w[2] not in figs:E('einsatz figur',l)
        if w[0]=='ziel' and len(l.split('|',1)[1])>198:E('ziel lang',l)
        if w[0]=='ziel' and w[2] in('rede','kampf'):
            f=figs.get(w[3]); 
            if not f:E('ziel figur',l);continue
            if 'nurort' in f:
                if not re.search(r' name '+w[3]+r'\b',open(f.split()[3]+'.txt').read()):E('hub-figur steht nicht in der liste',l)
            else:
                ab,bis=map(int,re.search(r'ab (\d+) bis (\d+)',f).groups())
                if not ab<=int(w[1])<=bis:E('figur nicht da',l)
            if 'ziel'+w[1] not in kn(w[3]) and not(qn.startswith(('tatort','spur_','jg_')) and 'start' in kn(w[3])):E('dialog fehlt',qn,l)
        if w[0]=='ende' and len(l.split('|')[1])>198:E('ende lang',l)
        if w[0]=='mission' and w[2].split('/')[-1].lower() not in maps|{m[:-4].lower() for m in os.listdir('mp')}:E('karte',l)
    for z in re.findall(r'quest '+qn+r' (\d+)',txt):
        if int(z) not in ziele:E('ziel gibt es nicht',qn,z)
    if qn.startswith(('tatort','spur_','jg_')):
        if not re.search('quest '+qn+' ende',txt):E('kein ende',qn)
        continue # v2.62b: a hunt without a mission map, started in a dialogue
    if not re.search('quest '+qn+' ende',szt):E('kein ende',qn)
    m=re.search(r'^mission (\S+)',qb,re.M).group(1)
    if not re.search(r'(mission|story) '+m+r'\b',txt+open('dienst.txt').read().replace('geschichte ','mission ')):E('mission nicht erreichbar',m)
for l in szt.split('\n'):
    if len(l)>315:E('szene lang',l[:60])
# actors of the new scenes
for sb in re.split(r'\n(?=szene )',re.sub(r'(?m)^#.*\n','',szt.split('v2.61 Crew')[1].split('# ================= v2.67')[0])):
    n=sb.split()[1] if sb.startswith('szene') else ''
    qn='rm_'+n.split('_')[1] if n else ''
    if not n:continue
    q=[b for b in qc.split('\nquest ') if b.startswith(qn+'\n')][0]
    figs=re.findall(r'^figur (\S+)',q,re.M)
    for a in re.findall(r'(?:^|\| )(?:sag|kamera|blick) (\S+)',sb,re.M):
        if a not in figs+['spieler','fig','holo']:E('szene figur',n,a)
    if sb.split('\n')[1].startswith('wann')and n not in q:E(n)
    if sb.rstrip().split('\n')[-1]!='ende':E('kein ende',n)
for d_ in ('korriban','ilum','yavin','malachor','tempel'):
    for t in ('echo1','echo2','echo3','frage','holo'):
        if 'grab_%s_%s'%(d_,t) not in dl:E('grab',d_,t)
    if txt.count('grab reise '+d_)!=1:E('reise',d_)
for l in open('crew.txt'):
    if l[0]=='#' or not l.strip():continue
    a,t=l.rstrip().split(' | ',1);w=a.split()
    if w[0] not in('ila','ilad','bx','jarek','schuss','zamba','meister','nima'):E('crew',l)
    if w[1].startswith('zu_')!=('||' in t):E('crew paar',l)
    if any(len(x)>170 for x in t.split('||')):E('crew lang',l)
if sum(1 for _ in re.finditer(r'^szene ',szt,re.M))>1280:E('zu viele szenen')
if sum(1 for l in szt.split('\n') if l and l[0]!='#')>12288:E('zeilen')
# ---- v2.62: bases ----
orte={'venator','hangar','messe','klinik','deck','lage','carrack'}
rs=open('raumschlacht.txt').read(); assert rs.isascii()
sl=set(re.findall(r'^schlacht (\S+)',rs,re.M))
for o in re.findall(r'\bort (\w+)',' '.join(l.split('|',2)[-1] for l in txt.split('\n') if l.startswith(('antwort','einfuegen')) and 'ort ' in l and l.count('|')>=2)):
    if o not in orte:E('ort',o)
for o in re.findall(r'; schlacht (\w+)',txt):
    if o not in sl|{'ende'}:E('schlacht',o)
for q,a,z in re.findall(r'^quest (\S+) (\d+) (\d+)',rs,re.M):
    b=[x for x in qc.split('\nquest ') if x.startswith(q+'\n')][0]
    if not re.search(r'^ziel %s text'%a,b,re.M) or not re.search(r'^ziel %s '%z,b,re.M):E('schlacht quest',q)
for l in rs.split('\n'):
    if l.startswith('sag') and (l.count('|')!=2 or len(l.split('|')[2])>238 or len(l.split('|')[1])>38):E('sag',l)
    if l and l[0]!='#' and l.split()[0] not in('schlacht','titel','wellen','endlos','typ','fluegel','lohn','quest','sag'):E('raumschlacht',l)
for m in ('venator','acclamator_bridge','carrack'):
    for n in re.findall(r' name (\S+)',open(m+'.txt').read()):
        if n!='kommandant' and 'start' not in kn(n):E('hub ohne dialog',m,n)
for l in txt.split('\n'):
    if ' anrede ' in ' '+l and len(l.split('|',1)[1])>395:E('anrede lang',l[:60])
for l in open('quests_basen.txt'):
    if l.startswith('mission ') and re.search(r'\nstation',[x for x in qc.split('\nquest ') if l in x][0]):
        if not os.path.exists('rm_%s_stationen.txt'%l.split()[1]):E('keine stationen',l)
        else:
            ns=len(re.findall(r'^station ',open('rm_%s_stationen.txt'%l.split()[1]).read(),re.M)); nq=len(re.findall(r'^station \d (?!ziel)',[x for x in qc.split('\nquest ') if l in x][0],re.M))
            if ns!=nq:E('stationen zahl',l,ns,nq)
for l in open('gedanken.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    if '|' not in l:print('gedanken zeile',l);continue
    t=l.split('|',1)[1].strip()
    if len(t)>(169 if l.startswith('nein') else 109):E('gedanke lang',len(t),l)
for l in open('leben.txt'):
    if '|' in l and l[0]!='#' and (len(l.split('|',1)[1].strip())>109 or len(l.split('|')[0].strip())>23):E('leben lang',l)
import collections
c=collections.Counter(re.findall(r'^quest (\S+)',qc,re.M))
if max(c.values())>1:E('quest doppelt',c.most_common(2))
print('quests',len(c),'knoten gesamt',sum(map(len,dl.values())))
# ---- v2.64: rollen.txt ----
RO=('jedi','exil','klon','jaeger','sith','inq','imp','reb','kus')
ro=open('rollen.txt').read(); assert ro.isascii()
npcs=set(x.lower() for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'npcnamen.txt')).read().split()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'npcnamen.txt')) else None
LIM={'titel':71,'wer':47,'start':239,'gut':239,'schlecht':239,'punkt':199,'danach':159,'spur':239,'ende':239}
cnt={};akt=0;n_t=n_s=n_a=0;worte=set();cur=None;tats=[];dl_u=set()
for l in ro.split('\n'):
    if not l or l[0]=='#':continue
    w,r=l.split(' ',1)
    if w=='tat':
        p=r.split();n_t+=1;akt=0
        if p[0] not in RO or p[1] not in('morgen','mittag','abend','nacht') or p[2] not in('duell','gang','ruhe','wache','rede','schatten') or not 5<=len(p)+(0)<=7:E('tat',l)
        if len(p[3])>119 or (p[2]=='ruhe' and p[3]!='-') or (p[2] not in('gang','ruhe') and p[3]=='-'):E('tat figuren',l)
        cnt[p[0],p[1]]=cnt.get((p[0],p[1]),0)+1; cur={'z':l,'a':p[2],'r':p[0]};tats.append(cur)
        if p[2]=='rede':
            dl_u.add(p[6]); 
            if p[6] not in dl:E('rede dialog',l)
    elif w=='satz':
        n_s+=1;x,t=r.split(' ',1);worte.add(x)
        if len(x)>23 or len(t)>259:E('satz lang',len(t),l[:50])
    elif w=='akte':
        n_a+=1;akt=1;p=r.split(' ',3)
        if len(p[0])>95 or len(p[3])>47:E('akte',l)
        ak={'spur':0,'ende':0,'z':l};tats.append(ak)
    elif akt:
        ak[w]+=1
        if len(r)>LIM[w]:E('akte lang',len(r),l[:60])
    elif w in LIM:
        cur[w]=cur.get(w,0)+1
        if len(r)>LIM[w]:E('lang',w,len(r),l[:60])
        if w=='danach':
            for c in r.split(';'):
                if c.split()[0] not in known:E('danach',l)
    elif w not in('rang','aera','wert','ohnewert'):E('wort',l)
for t in tats:
    if 'spur' in t:
        if t['spur']!=3 or t['ende']!=1:E('akte unvollstaendig',t['z'])
        continue
    for m in('titel','start','gut'):
        if t.get(m)!=1:E('fehlt',m,t['z'])
    if t['a'] in('gang','wache','schatten','ruhe') and not t.get('punkt'):E('kein punkt',t['z'])
    if t['a'] in('duell','rede','schatten') and (t.get('schlecht')!=1 or not t.get('wer')):E('schlecht/wer',t['z'])
if n_t>288 or n_s>176 or n_a>12:E('zu viele',n_t,n_s,n_a)
for w in ['willkommen_'+r for r in RO]+['morgen_'+r for r in RO]+['tagende_'+r for r in RO]+'trupp_klon trupp_jedi trupp_sith verwundet verdacht30 verdacht60 verdacht100 sucher_keth sucher sucher_verloren eintreiber schuldenfrei'.split():
    if w not in worte:E('satz fehlt',w)
for d_ in dl_u|{'lb_fang','lb_keth','lb_sucher','lb_kelle','lb_muetze','lb_zahl','lb_flick','lbw_pell','lbw_orla','lbw_pip','lbw_fenna','lbw_ovek'}:
    if d_ not in dl and 'figur '+d_ not in dl:E('dialog',d_)
for d_ in dl_u:
    if 'tagwerk fertig' not in txt.split('dialog '+d_+'\n',1)[1].split('\ndialog ',1)[0]:E('rede ohne ende',d_)
TW='los fertig abbruch rang ruf heim punkte verdacht leute schuld spur zugriff fang sucher gunst geheim faden halten kappen satz'.split()
for x in re.findall(r'\btagwerk (\w+)',txt+ro+qc):
    if x not in TW:E('tagwerk',x)
for x in re.findall(r'braucht (?:nicht )?rolle (\w+)',txt):
    if not re.fullmatch(r'an|tag|laeuft|trupp|truppda|zugriff|schuld|zuhause|m[12]|tat[1-4]|rang[1-4]|zuckt[123]?|(bef_)?(jedi|exil|klon|jaeger|sith|inq|imp|reb|kus)[1-4]?',x):E('rolle?',x)
print('rollen',n_t,'taten',n_s,'saetze',n_a,'akten',sorted(cnt.items()))
for m in re.findall(r'(?:reise|mission \S+|karte|szene \d \S+) ((?:duel|ffa|mos)_\w+|chasm|carrack|venator|corheights2)',open('quests_leben.txt').read()):
    if m.lower() not in maps:E('karte',m)
for qb in (open('quests_leben.txt').read()+open('quests_dienst.txt').read()).split('\nquest ')[1:]:
    F={}
    for l in re.findall(r'^figur .*',qb,re.M):
        w=l.split();a,b=map(int,re.search(r'ab (\d+) bis (\d+)',l).groups());F[w[1]]=(a,b,w[3])
    for n_,z,k_ in re.findall(r'^szene (\d+) (\S+) (\S+)',qb,re.M)+[(a,z,'') for a,z in re.findall(r'^station (\d+).*@(\S+)',qb,re.M)]:
        sb=szt.split('\nszene '+z+'\n',1)[1].split('\nende',1)[0]
        for a in set(re.findall(r'(?:^|\| )(?:sag|kamera) (l_\w+)',sb,re.M)):
            f=F.get(a)
            if not f or not f[0]<=int(n_)<=f[1] or (k_ and f[2]!=k_):E('figur fehlt in der szene',z,a)
    for a in re.findall(r'duellmit (l_\w+)',txt):
        pass
# ---- v2.66b: Theken ----
tk=open('theken.txt').read(); assert tk.isascii()
te=open('ensembles_theken.txt').read(); assert te.isascii()
from collections import Counter
nt=0
for l in tk.split('\n'):
    if not l or l[0]=='#':continue
    w=l.split()
    if w[0]=='theke':
        nt+=1
        if w[1].lower() not in maps:E('theke karte',l)
        if not all(re.fullmatch(r'-?[\d.]+',x) for x in w[3:8]) and not all(re.fullmatch(r'-?[\d.]+',x) for x in w[2:7]):E('theke zahlen',l)
    elif w[0]!='markt':E('theken wort',l)
for b in te.split('\nprefab ')[1:]:
    n=b.split('\n')[0]; f=[x for x in b.split('\n') if x.startswith('figur ')]
    if not 1<=len(f)<=8:E('figuren zahl',n,len(f))
    P=[]
    for x in f:
        z=re.findall(r'(?<![\w@=])(-?\d+)(?![\w=])',x)
        P.append((int(z[0]),int(z[1])))
    for i in range(len(P)):
        for j in range(i):
            if (P[i][0]-P[j][0])**2+(P[i][1]-P[j][1])**2<34**2 and 'wirt' not in f[i]+f[j]:E('zu eng',n,P[i],P[j])
print('theken',nt,'szenen',te.count('\nprefab '))
print('GESAMT',err,'Fehler')

# ---- v2.69: Dienst, Imperium, Senat gegen den Code
G="/home/user/work/ow/code/game/"
def worte(f,fn):
    t=open(G+f,encoding='latin-1').read(); a=t.index(fn); t=t[a:]; t=t[:re.search(r'\n}',t).start()]
    return set(re.findall(r'!Q_stricmpn?\(w, "(\w+)"',t))
alle='\n'.join(open(f,encoding='latin-1').read() for f in ('dialoge_dienste.txt','funk.txt','dienst.txt','senat.txt','imperium.txt','rollen.txt','szenen.txt','quests_dienst.txt','separatisten.txt','zweige.txt','gang.txt'))
for wort,f,c,b in (('dienst','g_openworld_dienst.inc','int OWDN_Check(','void OWDN_Befehl('),('imperium','g_openworld_imperium.inc','int OWIM_Check(','void OWIM_Befehl('),('senat','g_openworld_senat.inc','int OWSN_Check(','void OWSN_Befehl('),('kus','g_openworld_separatisten.inc','int OWKU_Check(','void OWKU_Befehl('),('zw','g_openworld_zweige.inc','int OWZW_Check(','void OWZW_Befehl(')):
    ch,be=worte(f,c),worte(f,b)
    for x in set(re.findall(r'braucht (?:nicht )?'+wort+r' (\w+)',alle)):
        if not any(x==y or (x.startswith(y) and x[len(y):].isdigit()) or (x.startswith(y) and y in('geld','steuer','kst','k','name','karte_','rekrut','neu_','tru','a','schiff')) for y in ch) and not re.fullmatch(r'k\d+',x):E('check?',wort,x,sorted(ch))
    for x in set(re.findall(r'(?:[;|] ?)'+wort+r' (\w+)',alle)):
        if x not in be:E('befehl?',wort,x,sorted(be))
szn=set(re.findall(r'^szene (\S+)',open('szenen.txt',encoding='latin-1').read(),re.M))
for l in open('senat.txt'):
    if l.startswith('rede '):
        k=l.split('|')[0].split()[1]
        if 'sz_rede_'+k not in szn:E('rede ohne szene',k)
        if l.count('|')!=6:E('rede felder',l)
for x in re.findall(r'sz_(?:isb|impaus)\w+',open('quests_dienst.txt').read()):
    if x not in szn:E('szene fehlt',x)
rufe=set(re.findall(r'^ruf (\w+)',open('funk.txt').read(),re.M)); mld=set(re.findall(r'^meldung (\w+)',open('funk.txt').read(),re.M)); tts=set(re.findall(r'^tat (\w+)',open('funk.txt').read(),re.M))
for x in rufe:
    if 'funk_'+x not in dl:E('ruf ohne dialog',x)
for x in re.findall(r'funk (?:ruf|spaeter) (\w+)',alle):
    if x not in rufe:E('ruf?',x)
for x in re.findall(r'funk meldung (\w+)',alle):
    if x not in mld:E('meldung?',x)
for x in re.findall(r'funk tat (\w+)',alle):
    if x not in tts:E('tat?',x)
kon=set()
def karte(k):
    if k and not os.path.exists(k+'.txt') and k!='duel_tradefed':E('karte?',k)
for l in open('dienst.txt'):
    if l[0]=='#' or not l.strip():continue
    t=[x.strip() for x in l.split('|')]; w,k=t[0].split(None,1); k=k.split()
    if w=='kontakt':
        kon.add(k[0]);karte(t[3])
        if t[5] and t[5] not in rufe:E('kontakt ruf?',l)
    if w=='sitz':karte(t[3])
    if w=='spur':
        karte(t[1])
        if k[0] not in mld:E('spur?',l)
    if w=='geruecht' and k[0]!='-' and k[0] not in tts:E('geruecht?',l)
    if w=='geschichte':
        if not re.search(r'^mission '+k[0]+' ',''.join(open(f,encoding='latin-1').read() for f in os.listdir('.') if f.startswith('quests')),re.M):E('mission?',l)
        if len(t)<2:E('titel?',l)
    if w=='platz' and t[1] and 'figur '+t[1] not in dl:E('platz ohne dialog',t[1])
    if w=='kstand' and k[0] not in kon:E('kstand?',l)
for x in re.findall(r'dienst kontakt (\w+)',alle):
    if x not in kon:E('kontakt?',x)
seiten={'republik','separatisten','imperium','rebellen','jedi','sith','hutten','bande','keine'}
for x in set(re.findall(r'\bruf (\w+) [+-]\d',alle)):
    if x not in seiten:E('seite?',x)
for l in open('rollen.txt',encoding='latin-1'):
    m=re.match(r'(titel|start|gut|schlecht|punkt|danach) (.*)',l)
    if m and len(m[2])>{'titel':71,'punkt':199,'danach':159}.get(m[1],239):E('zu lang',m[1],len(m[2]),l[:70])
print('v2.69 geprueft: rufe',len(rufe),'kontakte',len(kon),'szenen',len(szn),'GESAMT',err)

# ---- v2.72: separatisten.txt
ks=collections.Counter(); kt=collections.defaultdict(list)
for l in open('separatisten.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    t=[x.strip() for x in l.split('|')]; a=t[0].split(' ',1); ks[a[0]]+=1; kt[a[0]].append((a+[''])[1])
    if len(t)>9:E('ku felder',len(t),l[:60])
    if a[0] in('ku_gericht','ku_befehl','ku_parade','ku_rat'):
        if len(t) not in(8,9):E('karte felder',len(t),l[:60])
        for i in(2,4,6):
            if len(t[i])>155:E('karte antwort',l[:60])
        for i in(3,5,7):
            for c in re.findall(r'\{(.*)\}',t[i]):
                for b in c.split(';'):
                    if b.split()[0] not in known:E('karte befehl',b)
        if len(t)==9 and t[8][:1]!='?':E('karte bedingung',l[:60])
for a in('ku_gericht','ku_befehl','ku_parade','ku_rat'):
    if len(set(kt[a]))!=len(kt[a]):E('karte doppelt',a)
al=[k for a in('ku_gericht','ku_befehl','ku_parade','ku_rat') for k in kt[a]]
if len(set(al))!=len(al):E('kartenschluessel in zwei stapeln')
print('separatisten',sum(ks.values()),'KU GESAMT',err)

# ---- v2.73: zweige.txt
ks=collections.Counter(); kt=collections.defaultdict(list)
for l in open('zweige.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    t=[x.strip() for x in l.split('|')]; a=t[0].split(' ',1); ks[a[0]]+=1; kt[a[0]].append((a+[''])[1])
    if len(t)>9:E('ku felder',len(t),l[:60])
    if a[0] in('ku_scout','ku_elite','ku_flotte','ku_audienz'):
        if len(t) not in(8,9):E('karte felder',len(t),l[:60])
        for i in(2,4,6):
            if len(t[i])>155:E('karte antwort',l[:60])
        for i in(3,5,7):
            for c in re.findall(r'\{(.*)\}',t[i]):
                for b in c.split(';'):
                    if b.split()[0] not in known:E('karte befehl',b)
        if len(t)==9 and t[8][:1]!='?':E('karte bedingung',l[:60])
for a in('ku_scout','ku_elite','ku_flotte','ku_audienz'):
    if len(set(kt[a]))!=len(kt[a]):E('karte doppelt',a)
al=[k for a in('ku_scout','ku_elite','ku_flotte','ku_audienz') for k in kt[a]]
if len(set(al))!=len(al):E('kartenschluessel in zwei stapeln')
print('zweige',sum(ks.values()),'ZW GESAMT',err)

# ---- v2.74: gang.txt, Ruestkammer, Clan-Befehle gegen den Code
ks=collections.Counter(); S=('ga_tisch','ga_kodex','ga_tuer','ga_lehre')
for l in open('gang.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    assert l.isascii()
    t=[x.strip() for x in l.split('|')]; a=t[0].split(' ',1); ks[a[0]]+=1
    if len(t)>9:E('ga felder',len(t),l[:60])
    if a[0] in S:
        if len(t) not in(8,9):E('fall felder',len(t),l[:60])
        for i in(2,4,6):
            if len(t[i])>155:E('fall antwort',l[:60])
        for i in(3,5,7):
            for c in re.findall(r'\{(.*)\}',t[i]):
                for b in c.split(';'):
                    if b.split()[0] not in known:E('fall befehl',b)
    if a[0]=='ga_grube' and len(t)!=6:E('grube felder',l[:60])
ch=worte('g_openworld_gang.inc','int OWGA_Check('); be=worte('g_openworld_gang.inc','void OWGA_Befehl(')|{'beute','kasse','ruf','beskar','cortosis','haat','beroya','lehre'}
ids={'vekka','orsk','keld','nixa','syla','tavo'}
for x in set(re.findall(r'braucht (?:nicht )?clan (\w+)',alle)):
    if x not in ch and not re.fullmatch(r'(m|mit|rede|fordert)_('+'|'.join(ids)+r')|a[123]|v[1-4]_[012]|(bau|hat|neu)_\w+',x):E('clan check?',x)
for x in set(re.findall(r'(?:[;|{] ?)clan (\w+)',alle)):
    if x not in be:E('clan befehl?',x)
wb=open('werkbank.txt',encoding='latin-1').read()
for x in set(re.findall(r'werkbank gib kostuem (\w+)',alle)):
    if f'teil kostuem {x} |' not in wb or not re.search(r'^figur '+x+' ',wb,re.M):E('kostuem?',x)
for k in set(re.findall(r'^karten (?:unten1313|clanhalle) (\S+)',open('ensembles_welt.txt').read(),re.M)):
    for n in re.findall(r' name (\S+)',open(k+'.txt').read()):
        if 'figur '+n not in dl:E('platz ohne dialog',n)
print('gang',sum(ks.values()),'GANG GESAMT',err)
