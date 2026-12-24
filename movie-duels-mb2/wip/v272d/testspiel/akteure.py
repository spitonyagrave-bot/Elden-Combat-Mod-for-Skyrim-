import re,sys
D='/tmp/pk/openworld/'; q=open(D+'quests_dienst.txt').read(); s=open(D+'szenen.txt',encoding='latin-1').read(); d=open(D+'dialoge_dienste.txt').read()
for b in q.split('\nquest ')[1:]:
    n=b.split('\n')[0]
    if n!='rm_zeit' and not n.startswith('rm_pfad'): continue
    F={}
    for l in re.findall(r'^figur .*',b,re.M):
        w=l.split();a=re.search(r'ab (\d+) bis (\d+)',l);F[w[1]]=(int(a[1]),int(a[2]),w[3])
    zk={}; k=re.search(r'^mission \S+ (\S+)',b,re.M)[1]
    for l in re.findall(r'^ziel .*',b,re.M):
        w=l.split()
        if w[2]=='karte':k=w[3]
        zk[int(w[1])]=k
    print(n,zk)
    for z,sz in re.findall(r'^szene (\d+) (\S+)',b,re.M)+re.findall(r'^station (\d+).*@(\S+)',b,re.M):
        sb=s.split('\nszene '+sz+'\n',1)[1].split('\nende',1)[0]
        for a in set(re.findall(r'(?:^|\| )(?:sag|kamera) (\S+)',sb,re.M))-{'spieler','fig'}:
            f=F.get(a)
            if not f or not f[0]<=int(z)<=f[1] or f[2]!=zk[int(z)]: print('FEHLT',n,z,sz,a,f)
        for t in re.findall(r'\| ([^|\n]*)$',sb,re.M):
            if len(t)>250: print('lang',len(t),sz)
    for f in F:
        if 'dialog figur '+f+'\n' not in d: print('kein dialog',f)
