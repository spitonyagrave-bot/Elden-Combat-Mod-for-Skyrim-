import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
Q='/tmp/m/cjp/x/models/players/CJP_Custom_01/'; random.seed(7)
def grau(im,hell,k,schwelle,frei=(),ton=(1,.99,.95)):
    a=np.asarray(im.convert('RGB')).astype(float); mx=a.max(2)
    m=np.clip((schwelle+18-mx)/18,0,1); 
    H,W=m.shape; yy,xx=np.mgrid[0:H,0:W]
    ms=np.clip((10-mx)/6,0,1)
    for k2,(x0,y0,x1,y1) in enumerate(frei):
        q=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1); m[q]=ms[q] if k2 else 0
    m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255
    rng=np.random.default_rng(3); n=np.asarray(Image.fromarray(rng.integers(0,255,(H,W)).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float); n=(n-n.mean())*.35
    g=np.clip(hell+a.mean(2)*k+n,0,232)[...,None]*np.array(ton)
    return Image.fromarray((a*(1-m[...,None])+g*m[...,None]).clip(0,255).astype('uint8'))
def striche(im,poly,loch,n,lang,farben,mitte,alpha):
    W,H=im.size; lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    M=Image.new('L',im.size,0); md=ImageDraw.Draw(M); md.polygon(poly,fill=255)
    for l in loch: md.ellipse(l,fill=0)
    m=np.asarray(M); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; z=0
    while z<n:
        x=random.uniform(min(xs),max(xs)); y=random.uniform(min(ys),max(ys))
        if not m[int(y)%H,int(x)%W]: continue
        z+=1; w=(x-mitte)/420*0.9+random.uniform(-.25,.25); l=random.uniform(.5,1)*lang; f=random.choice(farben); s=random.uniform(.8,1.05)
        d.line([(x,y),(x+l*math.sin(w)*.6,y+l*math.cos(w))],fill=tuple(int(min(255,c*s)) for c in f)+(alpha,),width=random.choice((1,2,2)))
    return Image.alpha_composite(im.convert('RGBA'),lay.filter(ImageFilter.GaussianBlur(.5))).convert('RGB')
f=Image.open(Q+'head_face4.jpg').convert('RGB')
# Brauen und Augen von der Maske ausnehmen, Brauen danach grau stricheln
o=grau(f,96,3.4,62,[(370,470,670,660),(150,490,258,650),(774,490,882,650),(0,700,1024,1024)])
WEISS=[(226,224,216),(206,203,196),(188,184,178),(168,164,160)]
bart=[(262,560),(300,640),(372,668),(438,664),(516,640),(594,664),(660,668),(732,640),(770,560),(782,640),(740,730),(660,790),(516,812),(372,790),(292,730),(250,640)]
o=striche(o,bart,[(446,672,586,722)],15000,24,WEISS,516,150)
o=striche(o,[(376,500),(440,482),(498,508),(498,524),(440,505),(380,520)],[],420,12,WEISS,300,170); o=striche(o,[(656,500),(592,482),(534,508),(534,524),(592,505),(652,520)],[],420,12,WEISS,740,170)
o.save('/tmp/alt/kopf_ordan.jpg',quality=92)
grau(Image.open(Q+'Head_Hair3.jpg'),96,3.6,60).save('/tmp/alt/haar_ordan.jpg',quality=92)
f=Image.open(Q+'head_face8.jpg').convert('RGB')
t=grau(f,78,4.2,44,[(360,470,670,680),(150,480,284,640),(748,480,882,640),(0,640,1024,1024)],(1,.98,.95))
GRAU=[(196,192,186),(170,166,160),(146,142,138),(120,116,112)]
t=striche(t,[(268,600),(330,690),(440,752),(516,760),(592,752),(702,690),(766,600),(770,680),(690,770),(516,812),(342,770),(264,680)],[],6500,20,GRAU,516,130)
t=striche(t,[(440,668),(516,650),(592,668),(600,740),(560,700),(516,676),(472,700),(432,740)],[(462,676,570,716)],1500,14,GRAU,516,130)
t=striche(t,[(386,506),(446,494),(500,514),(500,524),(446,510),(390,522)],[],300,10,GRAU,300,150); t=striche(t,[(646,506),(586,494),(532,514),(532,524),(586,510),(642,522)],[],300,10,GRAU,740,150)
t.save('/tmp/alt/kopf_toren.jpg',quality=92)
b=Image.new('RGB',(1620,540))
for i,n in enumerate(('kopf_ordan','kopf_toren','haar_ordan')): b.paste(Image.open(f'/tmp/alt/{n}.jpg').resize((540,540)),(540*i,0))
b.save('/tmp/alt/schau.jpg')
