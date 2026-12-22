import re,sys
dl={};basisknoten={};cur=None;node=None;err=0
def E(*a):
    global err;err+=1;print('FEHLER',*a)
base=open(sys.argv[1],encoding='latin-1').read().replace('\r','')
known=set(re.findall(r'(?:^|[|;])\s*([a-z]+)',"\n".join(l.split('|',2)[2] if l.count('|')>1 else '' for l in base.split('\n') if l.startswith(('antwort','stil'))),re.M))|{'ensemble','ws','warten','wuerfel','pose','hq','einfluss','klinik','mission','hud','festung','laufbahn'}
stile=set(x for l in base.split('\n') if l.startswith(('stil ','anrede ')) for x in re.split('[, ]+',l.split('|')[0].split(' ',1)[1].strip()))
items=set(re.findall(r'(?:nimm|item) ([\w-]+)',base))
txt=open('dialoge_dienste.txt').read();assert txt.isascii()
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
en=open('ensembles.txt').read()+open('ensembles_welt.txt').read();assert en.isascii()
use=set(re.findall(r'(?:dialog|danach)=(\S+)',re.sub(r'^#.*$','',en,flags=re.M)))
for u in use:
    if u not in dl:E('dialog fehlt',u)
print('unbenutzt',set(dl)-use);pre=set(re.findall(r'^prefab (\S+)',en,re.M));ty=set(re.findall(r'^typen (\S+)',en,re.M))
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
print('GESAMT',err,'Fehler'); sys.exit(err>0)
