import sys
f=sys.argv[1];
L=[list(map(float,l.split())) for l in open(f)]
for a in sys.argv[2:]:
    x,y,z=map(float,a.split(','))
    r=sorted(L,key=lambda p:((p[0]-x)**2+(p[1]-y)**2+(2*(p[2]-z))**2)**.5)[:4]
    print(a,'->',' | '.join('%d %d %d o%d in%d c%d g%d'%tuple(p) for p in r))
