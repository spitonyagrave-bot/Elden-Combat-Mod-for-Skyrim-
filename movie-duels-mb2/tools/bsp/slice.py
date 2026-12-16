import sys;sys.path.insert(0,'/tmp/kt')
from render import *
def slice_(p,out,z0,z1,bx=None,s=None):
    d,_,_,l=load(p);E=ents(d,l);T=geo(d,l)
    fl=[t for t in T if sum(v[3] for v in t)/3>0.7 and z0<=sum(v[2] for v in t)/3<=z1]
    wl=[t for t in T if abs(sum(v[3] for v in t)/3)<0.3 and min(v[2] for v in t)<z1+40 and max(v[2] for v in t)>z0+40]
    if bx: x0,x1,y0,y1=bx
    else:
        xs=[v[0] for t in fl for v in t]; ys=[v[1] for t in fl for v in t]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    s=s or 1800/max(x1-x0,y1-y0)
    im=Image.new('RGB',(int((x1-x0)*s)+40,int((y1-y0)*s)+40),(15,15,20));dr=ImageDraw.Draw(im)
    P=lambda v:(20+(v[0]-x0)*s,20+(y1-v[1])*s)
    fl.sort(key=lambda t:max(v[2] for v in t))
    for t in fl:
        z=sum(v[2] for v in t)/3;h=(z-z0)/((z1-z0) or 1)
        r,g,b=colorsys.hsv_to_rgb(0.7-0.7*h,0.6,0.4+0.5*h)
        dr.polygon([P(v) for v in t],fill=(int(r*255),int(g*255),int(b*255)))
    for t in wl:
        dr.line([P(t[0]),P(t[1]),P(t[2]),P(t[0])],fill=(235,235,235),width=1)
    st=256 if (x1-x0)<5000 else 512
    for gx in range(int(x0//st)*st,int(x1)+1,st):
        dr.line([P((gx,y0)),P((gx,y1))],fill=(70,70,70));dr.text(P((gx,y1)),str(gx),fill=(255,255,0))
    for gy in range(int(y0//st)*st,int(y1)+1,st):
        dr.line([P((x0,gy)),P((x1,gy))],fill=(70,70,70));dr.text(P((x0,gy)),str(gy),fill=(255,255,0))
    for e in E:
        o=e.get('origin');cn=e.get('classname','')
        if not o: continue
        v=[float(x) for x in o.split()]
        if not(z0-100<v[2]<z1+100): continue
        x,y=P(v)
        if 'player' in cn or 'spawn' in cn or 'start' in cn: dr.ellipse([x-4,y-4,x+4,y+4],outline=(255,0,255),width=2)
        elif cn.startswith('NPC'): dr.rectangle([x-3,y-3,x+3,y+3],fill=(255,0,0));dr.text((x+4,y),cn[4:],fill=(255,0,0))
        elif cn in('func_door','trigger_teleport','misc_teleporter_dest'): dr.text((x,y),cn[:9],fill=(0,255,255))
    dr.text((5,5),'%s  floors z %d..%d (blue low -> yellow/red high), white = walls'%(p.split('/')[-1],z0,z1),fill=(255,255,255))
    im.save(out);print(out,im.size)
if __name__=='__main__':
    a=sys.argv; bx=[float(x) for x in a[5].split(',')] if len(a)>5 else None
    slice_(a[1],a[2],float(a[3]),float(a[4]),bx)
