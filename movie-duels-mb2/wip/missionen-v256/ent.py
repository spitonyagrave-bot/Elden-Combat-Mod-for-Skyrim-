import re,struct,sys,collections
t=open(sys.argv[1],'rb').read()
o,l=struct.unpack('ii',t[8:16]);s=t[o:o+l].decode('latin1')
c=collections.Counter()
for e in re.findall(r'\{(.*?)\}',s,re.S):
    d=dict(re.findall(r'"(.*?)" "(.*?)"',e))
    if re.match(sys.argv[2],d.get('classname','')):
        k=tuple(sorted((a,'' if a in('model','origin','targetname','target','script_targetname','soundset','model2') else b) for a,b in d.items()));c[k]+=1
for k,n in c.most_common(int(sys.argv[3])): print(n,dict(k))
