import re,os,sys
O=sys.argv[1]; V=sys.argv[2]  # pk3-Ordner, Ordner v2.61
err=0
def E(*a):
    global err; err+=1; print('FEHLER',*a)
n=open(O+'ext_data/npcs/ow_zivil.npc').read(); bl=re.findall(r'^(\w+)\s*\{(.*?)^\}',n,re.M|re.S); N={}
for k,b in bl:
    if k in N:E('doppelt',k)
    N[k]=b; m=re.search(r'playerModel\s+(\S+)',b)[1]; s=re.search(r'customSkin\s+"?([^"\s]+)',b)[1]
    if m.startswith('ow_z'):
        if not os.path.exists(f'{O}models/players/{m}/model_{s}.skin'):E('skin',k)
        for l in open(f'{O}models/players/{m}/model_{s}.skin'):
            t=l.strip().split(',')[1]
            if t.startswith('models/players/ow_z/') and not os.path.exists(O+t+'.jpg') and t not in open(O+'shaders/ow_zivil.shader').read():E('textur',k,t)
    elif not re.fullmatch(r'head_\w\d\|torso_\w\d\|lower_\w\d',s):E('teile',k,s)
print(len(N),'NPCs')
en=''.join(open(f'{p}openworld/{f}').read() for p,f in((V,'ensembles.txt'),(V,'ensembles_welt.txt'),(O,'ensembles_zivil.txt')))
z=open(O+'openworld/ensembles_zivil.txt').read(); ty=re.findall(r'^typen (\S+) (\S+) (\S+)',en,re.M)
pr=re.findall(r'^prefab (\S+)',en,re.M)
if len(set(pr))!=len(pr):E('prefab doppelt')
print(len(ty),'typen',len(pr),'prefabs',len(re.findall('^karten',en,re.M)))
if len(ty)>128 or len(pr)>176:E('grenze')
for a,_,l in ty:
    if len(l)>159 or l.count('|')>7 or len(a)>23:E('typen',a,len(l))
    for x in l.split('|'):
        if x.startswith('ow_z_') and x not in N:E('figur',x)
        if len(x)>47:E('name',x)
from collections import Counter
print(max(Counter(a for a,_,_ in ty).values()),'Zeilen je Gruppe hoechstens')
g=set(re.findall(r'^karten (\S+)',en,re.M))
dl=set(re.findall(r'^dialog (\S+)',open(V+'openworld/dialoge_dienste.txt').read()+open(O+'openworld/dialoge_zivil.txt').read(),re.M))
for b in re.split(r'^prefab ',z,flags=re.M)[1:]:
    f=[l for l in b.split('\n') if l.startswith('figur ')]
    if not 0<len(f)<=4:E('figuren',b[:20])
    for l in f:
        w=l.split()
        if w[1][0]=='@' and w[1][1:] not in {a for a,_,_ in ty}:E('gruppe',l)
        d=re.search(r'dialog=(\S+)',l)[1]
        if d not in dl:E('dialog',d)
    if len([l for l in b.split('\n') if l.startswith('ruf ')])>5:E('rufe')
for l in z.split('\n'):
    if l.startswith('ruf ') and len(l)>120:E('ruf lang',l)
    if len(l)>500:E('zeile')
    if l.startswith('plan '):
        w=l.split()
        if w[1] not in g:E('plan',w[1])
        for p in w[4:]:
            if p not in pr:E('plan prefab',p)
maps={f[:-4].lower() for f in os.listdir(V+'openworld')}
for l in re.findall(r'^karten (z_.*)',z,re.M):
    for m in l.split()[1:]:
        if m.lower() not in maps:E('karte',m)
for f in os.listdir(O+'openworld/zivil'):
    if f[:-4].lower() not in maps:E('liste ohne karte',f)
    t=len(re.findall(r'^npc',open(V+'openworld/'+f).read(),re.M)); t2=0; add=0
    for l in open(O+'openworld/zivil/'+f):
        if l.startswith('npc '):
            x=l.split()[1]
            if len(x)>63 or x.split('|')[0] not in N:E('npc',l)
        if l.startswith('zufall'): add+=int(l.split()[1])
    print(f'{f[:-4]}: {t}+{add}',end='  ')
    if t+add>110:E('zu viele typen',f)
print('\n',err,'Fehler'); sys.exit(err>0)
