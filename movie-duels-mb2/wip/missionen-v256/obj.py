import struct,sys,re
d=open(sys.argv[1],'rb').read();rx=re.compile(sys.argv[2])
L=struct.unpack('36i',d[8:152])
def lp(i):return L[2*i],L[2*i+1]
o,l=lp(1);sh=[d[o+i*72:o+i*72+64].split(b'\0')[0].decode() for i in range(l//72)]
o,l=lp(13);vo,_=lp(10);C=[]
for i in range(l//148):
    s=struct.unpack('7i',d[o+i*148:o+i*148+28])
    if rx.search(sh[s[0]]) and s[4]:
        P=[struct.unpack('3f',d[vo+(s[3]+k)*80:vo+(s[3]+k)*80+12]) for k in range(s[4])]
        mn=[min(p[a] for p in P) for a in range(3)];mx=[max(p[a] for p in P) for a in range(3)]
        c=[(mn[a]+mx[a])/2 for a in range(3)]
        for q in C:
            if sum((q[1][a]-c[a])**2 for a in range(3))<90**2: q[0].add(sh[s[0]].split('/')[-1]);break
        else:C.append([{sh[s[0]].split('/')[-1]},c,mn,mx])
for q in C:print([round(x) for x in q[1]],'floor',round(q[2][2]),'size',[round(q[3][a]-q[2][a]) for a in range(3)],sorted(q[0])[:4])
