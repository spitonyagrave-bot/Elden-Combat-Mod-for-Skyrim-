import re,struct,sys
t=open(sys.argv[1],'rb').read(); pat=sys.argv[2] if len(sys.argv)>2 else '.'
l=[struct.unpack('ii',t[8+8*i:16+8*i]) for i in range(18)]
s=t[l[0][0]:l[0][0]+l[0][1]].decode('latin1')
mo=l[7]; n=0
for e in re.findall(r'\{(.*?)\n\}',s,re.S):
    d=dict(re.findall(r'"(.*?)" "(.*?)"',e)); c=d.get('classname','')
    m=d.get('model','')
    if m.startswith('*'):
        b=struct.unpack('6f',t[mo[0]+40*int(m[1:]):mo[0]+40*int(m[1:])+24]); d['BOX']='%.0f %.0f %.0f / %.0f %.0f %.0f'%b
    if re.search(pat,c): print({k:v for k,v in d.items()})
b=struct.unpack('6f',t[mo[0]:mo[0]+24]);print('WELT',b)
