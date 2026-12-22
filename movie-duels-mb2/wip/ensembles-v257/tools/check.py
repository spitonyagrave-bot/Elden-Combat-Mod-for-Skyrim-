import re,sys
dl={};cur=None;node=None;err=0
def E(*a):
    global err;err+=1;print('FEHLER',*a)
base=open('/tmp/neu/dlg.txt',encoding='latin-1').read()
known=set(re.findall(r'(?:^|[|;])\s*([a-z]+)',"\n".join(l.split('|',2)[2] if l.count('|')>1 else '' for l in base.split('\n') if l.startswith(('antwort','stil'))),re.M))|{'ensemble'}
stile=set(x for l in base.split('\n') if l.startswith(('stil ','anrede ')) for x in re.split('[, ]+',l.split('|')[0].split(' ',1)[1].strip()))
items=set(re.findall(r'(?:nimm|item) ([\w-]+)',base))
txt=open('dialoge_dienste.txt').read();assert txt.isascii()
nn=0
for l in txt.split('\n'):
    if not l or l[0]=='#':continue
    if len(l)>500:E('zeile lang',l[:60])
    if l.startswith('einfuegen '):
        _,d,k,l=l.split(' ',3);
        if cur!=d: cur=d;dl[d]={'start':[]};node='start'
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
        if not a:E('knoten ohne antwort',d,n)
        for z in a:
            if z!='ende' and z not in k:E('ziel fehlt',d,n,z)
en=open('ensembles.txt').read();assert en.isascii()
use=set(re.findall(r'dialog=(\S+)',en))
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
maps={f[:-4].lower() for f in os.listdir('/tmp/neu/pk/openworld')}
for l in en.split('\n'):
    if l.startswith('karten '):
        for m in l.split()[2:]:
            if m.lower() not in maps:E('karte',m)
print(len(dl),'dialoge',sum(map(len,dl.values())),'knoten',len(pre),'prefabs',err,'Fehler')
