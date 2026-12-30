import numpy as np,sys
from PIL import Image,ImageDraw
P=np.load('/tmp/gla/PP.npy',mmap_mode='r')
a,b,s,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
L=[(1,11),(11,12),(12,13),(13,14),(14,15)]
R=[(1,8),(8,9),(9,10),(13,25),(25,27),(27,29)];Li=[(1,4),(4,5),(5,6),(13,38),(38,40),(40,42)]
F=list(range(a,b,s));C=26;W=70;H=78
I=Image.new('RGB',(C*W,(len(F)+C-1)//C*H),'white');D=ImageDraw.Draw(I)
for i,f in enumerate(F):
    ox,oy=i%C*W+35,i//C*H+50;p=P[f]
    D.text((ox-34,oy-50),str(f),fill='black')
    D.line((ox-30,oy+24,ox+30,oy+24),fill='#ccc')
    for S,c in((L,'black'),(R,'red'),(Li,'blue')):
        for u,v in S: D.line((ox-p[u][1]*.9,oy-p[u][2]*1,ox-p[v][1]*.9,oy-p[v][2]*1),fill=c,width=2)
I.save(out)
