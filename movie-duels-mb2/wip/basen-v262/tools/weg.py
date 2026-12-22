import sys
k=sys.argv[1]; pts=[tuple(map(float,a.split(','))) for a in sys.argv[2:]]
sp=[l.split() for l in open(k+'.sp')]
R=[tuple(map(float,l.split()[:3])) for l in open('r_%s.txt'%k)]
D=[l.split()[5] for l in open('r_%s.txt'%k)]
for p in pts:
    s=min(sp,key=lambda q:sum((float(q[i])-p[i])**2*(4 if i==2 else 1) for i in range(3)))
    r=min(range(len(R)),key=lambda j:sum((R[j][i]-p[i])**2*(4 if i==2 else 1) for i in range(3)))
    f=lambda a:sum((float(a[i])-p[i])**2 for i in range(3))**.5
    print(p,'netz',s[:3],'comp',s[5],'%.0f'%f(s),'| lauf',R[r],'%.0f'%f(R[r]),'~%sk'%D[r])
