# Rohes Stueck mit Schnittmarken: gruen = Anfang und Ende des Clips
import os,sys; blk=sys.argv[2:]; aus=sys.argv[1]; sys.argv=['x','bloecke.csv']; sys.path.insert(0,os.environ['S']+'/tools')
import schneiden as s,numpy as np; from PIL import Image,ImageDraw
Z=[]
for b in blk:
    x=s.laden(f'auf/{b}.wav'); r=s.B[s.name(b)]; st,w=s.schnitt(x,[q['text'] for q in r]); 
    if not st: continue
    ro=r[0]['id'].rsplit('_',1)[0]; z=s.entrauscht(x,st) if ro in s.LAUT_RAUSCHT else x
    for (u,v),q in zip(st,r):
        if os.environ.get('NUR') and q['id'] not in os.environ['NUR'].split(): continue
        a,e,art=s.grenzen(z if ro in s.KNISTERT else x,u,v,q['text'],ro+'*' if q['block'] in s.OHNE_VORLAUT else ro); c=x[int(max(0,u-.1)*s.SR):int((min(v,u+2.4)+.1)*s.SR)].astype(float); n=max(1,(len(c)-480)//120)
        P=10*np.log10(np.abs(np.fft.rfft(c[np.arange(480)+120*np.arange(n)[:,None]]*np.hanning(480),1024))**2+1)[:,4:300:3].T[::-1]
        im=Image.fromarray(np.uint8(np.clip((P-P.max()+65)/65,0,1)*255)).convert('RGB').resize((n,110)); T=Image.new('RGB',(520,126)); T.paste(im,(0,16)); d=ImageDraw.Draw(T); o=max(0,u-.1)
        for k in (a,e): X=(k-o)*200; d.line((X,16,X,126),fill=(0,255,0),width=2)
        d.text((2,2),f"{q['id']} {art} {q['text'][:55]}".encode('latin1','replace').decode('latin1'),fill=(255,255,0)); Z.append(T)
W=4; I=Image.new('RGB',(W*525,(len(Z)+W-1)//W*130))
for i,t in enumerate(Z): I.paste(t,(i%W*525,i//W*130))
I.save(aus)
