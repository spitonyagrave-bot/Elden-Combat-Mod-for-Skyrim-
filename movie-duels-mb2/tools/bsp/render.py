import struct,sys,re,math
sys.path.insert(0,'/tmp/kt')
from bsp import load,ents
from PIL import Image,ImageDraw,ImageFont
import colorsys
def geo(d,l):
    o,n=l[1]; sh=[(d[o+i*72:o+i*72+64].split(b'\0')[0].decode('latin1'),)+struct.unpack('<ii',d[o+i*72+64:o+i*72+72]) for i in range(n//72)]
    o,n=l[10]; V=[struct.unpack('<3f',d[o+i*80:o+i*80+12])+(struct.unpack('<f',d[o+i*80+60:o+i*80+64])[0],) for i in range(n//80)]
    o,n=l[11]; I=struct.unpack('<%di'%(n//4),d[o:o+n])
    o,n=l[13]; assert n%148==0,n
    tris=[]
    for k in range(n//148):
        s=struct.unpack('<7i',d[o+k*148:o+k*148+28]); pw,ph=struct.unpack('<2i',d[o+k*148+140:o+k*148+148])
        shn,_,ty,fv,nv,fi,ni=s
        name,sf,cf=sh[shn]
        if not (cf&1): continue
        ln=name.lower()
        if any(x in ln for x in ('sky','nodraw','caulk','clip','trigger','hint')): continue
        if ty in (1,3):
            for j in range(0,ni,3):
                tris.append((V[fv+I[fi+j]],V[fv+I[fi+j+1]],V[fv+I[fi+j+2]]))
        elif ty==2:
            for y in range(ph-1):
                for x in range(pw-1):
                    a=V[fv+y*pw+x];b=V[fv+y*pw+x+1];c=V[fv+(y+1)*pw+x];e=V[fv+(y+1)*pw+x+1]
                    tris+= [(a,b,c),(b,e,c)]
    return tris
def norm(t):
    a,b,c=t; u=[b[i]-a[i] for i in range(3)]; v=[c[i]-a[i] for i in range(3)]
    n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]); L=math.sqrt(sum(x*x for x in n)) or 1
    return [x/L for x in n]
def render(p,out,zmin=None,zmax=None,scale=None):
    d,_,_,l=load(p); E=ents(d,l); T=geo(d,l)
    fl=[t for t in T if sum(v[3] for v in t)/3>0.7]
    if zmin is not None: fl=[t for t in fl if zmin<=sum(v[2] for v in t)/3<=zmax]
    xs=[v[0] for t in fl for v in t]; ys=[v[1] for t in fl for v in t]; zs=[v[2] for t in fl for v in t]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); z0,z1=min(zs),max(zs)
    W=max(x1-x0,y1-y0); s=scale or 2000/W
    im=Image.new('RGB',(int((x1-x0)*s)+40,int((y1-y0)*s)+40),(15,15,20)); dr=ImageDraw.Draw(im)
    P=lambda v:(20+(v[0]-x0)*s,20+(y1-v[1])*s)
    fl.sort(key=lambda t:max(v[2] for v in t))
    for t in fl:
        z=sum(v[2] for v in t)/3; h=(z-z0)/((z1-z0) or 1)
        r,g,b=colorsys.hsv_to_rgb(0.7-0.7*h,0.6,0.35+0.6*h)
        dr.polygon([P(v) for v in t],fill=(int(r*255),int(g*255),int(b*255)))
    # grid every 512
    for gx in range(int(x0//512)*512,int(x1)+1,512):
        dr.line([P((gx,y0)),P((gx,y1))],fill=(60,60,60)); dr.text(P((gx,y1)),str(gx),fill=(160,160,160))
    for gy in range(int(y0//512)*512,int(y1)+1,512):
        dr.line([P((x0,gy)),P((x1,gy))],fill=(60,60,60)); dr.text(P((x0,gy)),str(gy),fill=(160,160,160))
    k=0
    for e in E:
        cn=e.get('classname','');o=e.get('origin')
        if not o: continue
        v=[float(x) for x in o.split()]
        if zmin is not None and not (zmin-100<=v[2]<=zmax+100): continue
        x,y=P(v)
        if 'player' in cn or 'spawn' in cn:
            dr.ellipse([x-4,y-4,x+4,y+4],fill=(255,255,255)); dr.text((x+5,y-5),str(int(v[2])),fill=(255,255,255))
        elif cn.startswith('NPC') or cn in('waypoint','point_combat'):
            dr.rectangle([x-2,y-2,x+2,y+2],fill=(255,80,80))
        elif cn=='func_door': pass
    dr.text((5,5),'%s z %d..%d'%(p.split('/')[-1],z0,z1),fill=(255,255,0))
    im.save(out); print(out,im.size,len(fl),'floor tris',z0,z1)
if __name__=='__main__':
    a=sys.argv
    render(a[1],a[2],*(float(x) for x in a[3:5])) if len(a)>3 else render(a[1],a[2])
