# plan.py KARTE.bsp OUT.png [zmin zmax [x0 y0 x1 y1]]: floor plan from above, colour = height, white numbers = grid
import struct,sys,re
import numpy as np
from PIL import Image,ImageDraw
d=open(sys.argv[1],'rb').read(); L=[struct.unpack('<ii',d[8+8*i:16+8*i]) for i in range(18)]
zr=[float(x) for x in sys.argv[3:5]] or [-1e5,1e5]
V=np.frombuffer(d,dtype=np.uint8,count=L[10][1],offset=L[10][0]).reshape(-1,80); P=V[:,:12].copy().view('<f4').reshape(-1,3); N=V[:,52:64].copy().view('<f4').reshape(-1,3)
I=np.frombuffer(d,'<i4',L[11][1]//4,L[11][0]); S=[d[L[1][0]+72*i:L[1][0]+72*i+64].split(b'\0')[0].decode('latin-1') for i in range(L[1][1]//72)]
T=[]
for i in range(L[13][1]//148):
    f=struct.unpack_from('<7i',d,L[13][0]+148*i)
    if f[2] in(1,3) and 'sky' not in S[f[0]]:
        a=I[f[5]:f[5]+f[6]].reshape(-1,3)+f[3]; T.append(a)
T=np.concatenate(T); A=P[T]; n=N[T[:,0]][:,2]; z=A[:,:,2].mean(1)
m=(n>0.6)&(z>=zr[0])&(z<=zr[1]); A=A[m]; z=z[m]; o=np.argsort(z); A=A[o]; z=z[o]
if len(sys.argv)>8: b=[float(x) for x in sys.argv[5:9]]
else: b=[*np.percentile(A[:,:,:2].reshape(-1,2),1,0),*np.percentile(A[:,:,:2].reshape(-1,2),99,0)]; b=[b[0]-100,b[1]-100,b[2]+100,b[3]+100]
s=1500/max(b[2]-b[0],b[3]-b[1]); W,H=int((b[2]-b[0])*s),int((b[3]-b[1])*s); im=Image.new('RGB',(W,H),(0,0,0)); D=ImageDraw.Draw(im)
import colorsys; lo,hi=np.percentile(z,[2,98]) if len(z) else (0,1)
for t,h in zip(A,z):
    c=tuple(int(255*x) for x in colorsys.hsv_to_rgb(0.7*(1-min(1,max(0,(h-lo)/(hi-lo+1)))),0.65,0.75))
    D.polygon([((x-b[0])*s,(b[3]-y)*s) for x,y,_ in t],fill=c)
st=[50,100,200,250,500,1000,2000,10000][[x*s>=70 for x in(50,100,200,250,500,1000,2000,10000)].index(True)]
for g in range(int(b[0]//st+1)*st,int(b[2]),st): D.line([((g-b[0])*s,0),((g-b[0])*s,H)],fill=(90,90,90)); D.text(((g-b[0])*s+2,2),str(g),fill=(255,255,255))
for g in range(int(b[1]//st+1)*st,int(b[3]),st): D.line([(0,(b[3]-g)*s),(W,(b[3]-g)*s)],fill=(90,90,90)); D.text((2,(b[3]-g)*s+2),str(g),fill=(255,255,255))
e=d[L[0][0]:L[0][0]+L[0][1]].decode('latin-1'); M=[struct.unpack('<6f',d[L[7][0]+40*i:L[7][0]+40*i+24]) for i in range(L[7][1]//40)]
for q in re.findall(r'\{([^{}]*)\}',e):
    k=dict(re.findall(r'"([^"]*)"\s+"([^"]*)"',q)); c=k.get('classname','')
    if c=='func_door' and k.get('model','')[1:].isdigit():
        r=M[int(k['model'][1:])]
        if zr[0]-60<=r[2]<=zr[1]+60: x,y=((r[0]+r[3])/2-b[0])*s,(b[3]-(r[1]+r[4])/2)*s; D.ellipse([x-5,y-5,x+5,y+5],fill=(255,255,255),outline=(0,0,0)); D.text((x+7,y-5),'%d'%r[2],fill=(255,255,0))
    if c.startswith('info_player') and 'origin' in k: v=[float(x) for x in k['origin'].split()]; x,y=(v[0]-b[0])*s,(b[3]-v[1])*s; D.ellipse([x-7,y-7,x+7,y+7],fill=(255,0,0))
im.save(sys.argv[2]); print(sys.argv[2],'z',lo,hi)
