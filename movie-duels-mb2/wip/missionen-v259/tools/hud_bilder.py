from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
D='/mnt/project-files/referenzen/hud/'; O='/tmp/pk/gfx/ow/'
def save(rgb,a,n):
    im=Image.fromarray(np.dstack([rgb,a]).astype('uint8'),'RGBA'); im.save(O+n+'.tga'); im.save('/tmp/ic/'+n+'.png')
def lum(f,box,n,gain=1.0,lo=60,mask=False,size=64):
    a=np.asarray(Image.open(D+f).convert('RGBA').crop(box)).astype(float)
    m=a[...,:3].max(2)*a[...,3]/255
    al=np.clip((m-lo)/(235-lo)*gain,0,1)
    h,w=al.shape
    if mask:
        yy,xx=np.mgrid[0:h,0:w]; r=np.hypot(xx-w/2,yy-h/2); al=np.where(r<w*0.47,np.clip((m-45)/90,0,1),0)
        rgb=a[...,:3]
    else:
        c=np.median(a[...,:3][m>200] if (m>200).any() else a[...,:3][m>m.max()*.8],axis=0); rgb=np.broadcast_to(c,a[...,:3].shape)
    im=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8'),'RGBA')
    pre=np.asarray(im).astype(float); pre[...,:3]*=pre[...,3:]/255
    r=np.dstack([np.asarray(Image.fromarray(pre[...,k].astype('float32'),'F').resize((size,size),Image.LANCZOS)) for k in range(4)])
    A=np.clip(r[...,3],0,255); rgb=np.clip(r[...,:3]*255/np.maximum(A,1)[...,None],0,255); rgb[A<2]=np.median(rgb[A>200] if (A>200).any() else rgb[A>50],axis=0)
    save(rgb,A,n)
lum('Fahndung HUD.png',(490,236,622,368),'hud_imp_voll',mask=True)
lum('Fahndung HUD.png',(1051,236,1183,368),'hud_imp_leer',gain=1.6,lo=45)
lum('Kopfgeld HUD.png',(378,152,578,352),'hud_kopfgeld')
lum('Info Transmission Comms.png',(92,92,164,164),'hud_info',gain=1.2)
lum('Quest Objective.png',(50,54,108,112),'hud_ziel')
# Republic roundel (era clone wars): ring + eight spokes, own drawing
S=512
def cog(leer):
    m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m); c=S/2
    d.ellipse((12,12,S-12,S-12),fill=255); d.ellipse((58,58,S-58,S-58),fill=0)
    for k in range(8):
        t=k*math.pi/4
        def P(r,off): return (c+r*math.cos(t)-off*math.sin(t), c+r*math.sin(t)+off*math.cos(t))
        d.polygon([P(70,22),P(205,44),P(205,-44),P(70,-22)],fill=255)
    d.ellipse((c-92,c-92,c+92,c+92),fill=255); d.ellipse((c-52,c-52,c+52,c+52),fill=0)
    if leer:
        e=m.filter(ImageFilter.MaxFilter(9)); i=m.filter(ImageFilter.MinFilter(9)); m=Image.fromarray(np.asarray(e)-np.asarray(i))
    a=np.asarray(m.resize((64,64),Image.LANCZOS)).astype(float)
    y=np.linspace(1.08,0.82,64)[:,None,None]; rgb=np.clip(np.array([240,180,75])*y*np.ones((64,64,1)),0,255)
    return rgb,a
for n,l in(('hud_rep_voll',0),('hud_rep_leer',1)): save(*cog(l),n)
# corner: filled triangle and its slanted line (top left)
for n,line in(('hud_ecke',0),('hud_eckl',1)):
    m=Image.new('L',(256,256),0); d=ImageDraw.Draw(m)
    if line: d.line((-10,266,266,-10),fill=255,width=44)
    else: d.polygon([(256,0),(256,256),(0,256)],fill=255)
    a=np.asarray(m.resize((32,32),Image.LANCZOS)); save(np.full((32,32,3),255),a,n)
import glob,os
o=Image.new('RGB',(9*130,280),(16,24,32)); 
for k,f in enumerate(sorted(glob.glob('/tmp/ic/hud_*.png'))):
    i=Image.open(f); print(os.path.basename(f),i.size); b=i.resize((120,120)); o.paste(b,(k*130,0),b); b=i.resize((24,24),Image.LANCZOS); o.paste(b,(k*130+40,180),b)
o.save('/tmp/ic/sheet.png')
