# Schneidet Block-Aufnahmen (Name = Block, z.B. KLON_N01.wav) an den Pausen in Einzelclips fuer einpacken.py.
# python3 -I schneiden.py bloecke.csv Aufnahmen-Ordner Ziel-Ordner      Unsichere Bloecke werden gemeldet und NICHT geschnitten.
import csv,os,re,subprocess,sys
import numpy as np
SR=24000; F=240; RAND=.12   # 10-ms-Fenster; so viel Luft bleibt vor und nach jedem Satz
B={}
name=lambda t: re.sub(r'[^a-z0-9]','',t.lower())   # Purge1_s01 gilt wie PURGE-1_S01
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter=';'): B.setdefault(name(r['block']),[]).append(r)
def laden(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')
def pausen(x):
    """Alle Stellen, an denen es mindestens 0,3 s ruhig ist: (Anfang, Ende) in Sekunden, dazu Anfang und Ende des Sprechens."""
    n=len(x)//F; e=np.sqrt((x[:n*F].reshape(n,F).astype(np.float64)**2).mean(1))+1e-3
    grund=np.percentile(e,5); laut=np.percentile(e,95); an=e>max(min(grund*3,laut*.1),laut*.012); an[1:-1]|=an[:-2]&an[2:]
    # einzelne Knackser unter 40 ms zaehlen nicht als Sprechen
    k=np.flatnonzero(np.diff(np.r_[0,an.astype(int),0])); lauf=[(a,b) for a,b in zip(k[::2],k[1::2]) if b-a>=4]
    if not lauf: return [],0,0
    p=[(a[1],b[0]) for a,b in zip(lauf,lauf[1:]) if b[0]-a[1]>=30]
    return [(a*F/SR,b*F/SR) for a,b in p],lauf[0][0]*F/SR,lauf[-1][1]*F/SR
# Vorlaut-Fallen (Joel, 25.12.2026): manche geklonten Stimmen sprechen vor JEDEM Satz einen Laut mit. Kuerzeste und laengste Dauer in s.
VORLAUT={'REBELL-2':(.08,.30),'IMP-2':(.08,.30),'ARBEITER':(.08,.30),'GANOVE-3':(.20,.60),'ZAMBA':(.20,.60),'NEBENROLLE':(.08,.30),'DROIDE-P':(.08,.26),'DROIDE-B':(.08,.26)}   # Droiden (30.12.2026): "Oh" vor jedem Satz
OHNE_VORLAUT=['ZAMBA_K01','ZAMBA_D01']   # Aufnahmen vom 29.12. ohne den Laut, am Klangbild geprueft
FEN=np.hanning(480); HZ=np.fft.rfftfreq(1024,1/SR); BAND=(HZ>250)&(HZ<6000)
# Von Hand am Klangbild nachgeschaut: so viele s Rauschen haengen noch vor dem Satz.
HAND={'GANOVE-1_006':1.42,'GANOVE-1_007':.33,'INQUISITOR-1_006':.90,'JAEGER-2_3003':.42,'REBELL-2_3004':-.17}
# Saetze, die in der Aufnahme fehlen (Block: Nummern), am Klangbild geprueft
FEHLT={'SCHUSS_S01':range(2,15)}   # Datei vom 29.12. enthaelt nur Satz 1, die vom 25.12. alle ausser 1
# Aufnahmen mit durchgehendem Rauschen oder Brummen (gemessen 20 bis 27 dB unter der Stimme, sonst 40 bis 75)
LAUT_RAUSCHT='ARBEITER GANOVE-1 GANOVE-3 IMP-2 JAEGER-1 MANDO-2 PURGE-2 REBELL-2 ZAMBA NEBENROLLE JAEGER-2 INQUISITOR-2 SCHUSS'.split()
KNISTERT='MANDO-2 PURGE-2'.split()   # dazu Knistern und tiefes Rumpeln: Stimme nur zwischen 1,5 und 3,8 kHz suchen
def entrauscht(x,s):
    """Grundrauschen und Brummen einer Block-Aufnahme leiser stellen. Vorbild ist das Rauschen in den ruhigsten Stellen der Aufnahme selbst."""
    W=np.hanning(1025)[:-1]; H=256; n=(len(x)-1024)//H; X=np.empty((n,513),np.complex64)
    for a in range(0,n,4000): i=np.arange(1024)+H*np.arange(a,min(n,a+4000))[:,None]; X[a:a+4000]=np.fft.rfft(x[i]*W)
    P=abs(X)**2; f=np.fft.rfftfreq(1024,1/SR); b=10*np.log10(P[:,(f>1200)&(f<5000)].mean(1)+1); t=np.arange(n)*H/SR; drin=np.zeros(n,bool)
    for u,v in s: drin|=(t>u)&(t<v-.05)
    e=10*np.log10(P.mean(1)+1); lebt=drin&(e>np.percentile(e[drin],95)-60)
    ruhig=lebt&(b<=np.percentile(b[lebt],12)); N=P[ruhig].mean(0)
    G=np.clip(1-2.2*N/(P+1),0,1); k=np.ones(5)/5
    G=np.apply_along_axis(np.convolve,1,G,k,'same'); G=np.apply_along_axis(np.convolve,0,G,np.array([.2,.6,.2]),'same'); G=np.maximum(G,.09)   # hoechstens 21 dB leiser, sonst klingt es glasig
    y=np.zeros(len(x)); w=np.zeros(len(x)); R=np.fft.irfft(X*G,1024)*W
    for j in range(n): y[j*H:j*H+1024]+=R[j]; w[j*H:j*H+1024]+=W*W
    return np.clip(np.where(w>.1,y/np.maximum(w,.1),x*.09),-32767,32767)
def laute(y):
    """Laute in einem Satz trotz Grundrauschen: [(Anfang, Ende)] in 10-ms-Fenstern und Pegel in dB."""
    n=max(1,(len(y)-480)//F+1); y=np.pad(y.astype(float),(0,480)); i=np.arange(480)+F*np.arange(n)[:,None]
    d=10*np.log10((abs(np.fft.rfft(y[i]*FEN,1024)[:,BAND])**2).mean(1)+1); d=np.convolve(np.pad(d,1,'edge'),[.25,.5,.25],'valid')
    laut=np.percentile(d,92); grund=np.percentile(d,8); g=min(max(grund+8,laut-30),laut-14)
    k=np.flatnonzero(np.diff(np.r_[0,(d>g).astype(int),0])); l=[]
    for a,b in zip(k[::2],k[1::2]):
        if l and a-l[-1][1]<=5: l[-1][1]=b
        else: l.append([a,b])
    return [q for q in l if q[1]-q[0]>=5],d
STUFEN=np.geomspace(250,7000,17)
def ruhe(y,p,z):
    """Wie stark sich das Klangbild eines Lauts aendert, in dB."""
    if z-p<7: return 0.
    i=np.arange(480)+F*np.arange(p+2,z-2)[:,None]; i=i[i[:,-1]<len(y)]; P=abs(np.fft.rfft(y[i]*FEN,1024))**2
    L=10*np.log10(np.array([P[:,(HZ>=a)&(HZ<b)].mean(1) for a,b in zip(STUFEN,STUFEN[1:])])+1); L-=L.mean(0); return float(L.std(1).mean())
def grenzen(x,u,v,text,rolle):
    """Echter Anfang und echtes Ende des Satzes in s, dazu was weggefallen ist ('', 'fest' = Vorlaut-Falle, 'hauch' = Atem oder Vorlaut vor einer Luecke, '?' = bitte ansehen)."""
    if rolle in KNISTERT:
        y=x[int(u*SR):int(v*SR)].astype(float); n=(len(y)-480)//F+1; P=abs(np.fft.rfft(y[np.arange(480)+F*np.arange(n)[:,None]]*FEN,1024))**2
        d=np.convolve(10*np.log10(P[:,(HZ>1500)&(HZ<3800)].mean(1)+1),np.ones(7)/7,'same'); o=np.percentile(d,95); k=np.flatnonzero(np.diff(np.r_[0,(d>max(o-15,(o+np.percentile(d,10))/2)).astype(int),0])); l=[(a,b) for a,b in zip(k[::2],k[1::2]) if b-a>=9]
        return (u+max(0,l[0][0]/100-.03),u+l[-1][1]/100+.05,'knister') if l else (u,v,'?')
    u0=max(0,u-.03); l,d=laute(x[int(u0*SR):int(v*SR)]); art=''
    if not l: return u,v,'?'
    if rolle in VORLAUT:
        a,b=(int(q*100) for q in VORLAUT[rolle])
        if l[0][0]<=12:
            if l[0][1]-l[0][0]<=b and len(l)>1: l=l[1:]; art='fest'
            else:   # haengt am Satz: an der leisesten Stelle trennen
                s=l[0][0]; t=s+a+int(np.argmin(d[s+a:s+b])); l[0][0]=t; art='klebt'
    else:
        # Atem oder Rauschen vor und nach dem Satz: das Klangbild steht still, bei Sprache aendert es sich staendig. Kurze Ausrufe (Oh. Psst.) bleiben.
        satz=re.search(r'[.!?,:;]',text.lstrip('. ')+'.').start(); oben=np.percentile(d,92); y=x[int(u0*SR):int(v*SR)].astype(float)
        while len(l)>1:
            p,z=l[0]; lang,luecke,pegel=(z-p)/100,(l[1][0]-z)/100,d[p:z].max()-oben
            if luecke>=.09 and lang<=.75 and ruhe(y,p,z)<4.25 and (pegel<=-10 or lang>=.17 and pegel<=-5 or luecke>=.2) and (satz>4 or pegel<=-12): l=l[1:]; art='hauch'
            else: break
        while len(l)>1:
            p,z=l[-1]; lang,luecke,pegel=(z-p)/100,(p-l[-2][1])/100,d[p:z].max()-oben
            if ruhe(y,p,z)<3.3 and (luecke>=.25 or lang>=.3 and luecke>=.1 and pegel<=-5): l=l[:-1]; art=art or 'ende'
            else: break
    return u0+l[0][0]/100,u0+l[-1][1]/100+.02,art
def schnitt(x,texte):
    """Gibt (Stuecke, Warnung). Die laengsten Pausen sind die Trennstellen, wenn sie klar laenger sind als alle Atempausen."""
    p,a,b=pausen(x); n=len(texte)-1; l=sorted((q[1]-q[0] for q in p),reverse=True)
    if len(p)<n: return None,f'nur {len(p)+1} Stuecke gefunden, {n+1} erwartet'
    if n and l[n-1]<.9: return None,f'{n+1} Saetze erwartet, aber nur {sum(q>=.9 for q in l)+1} durch lange Pausen getrennt'
    if n and len(l)>n and l[n]>l[n-1]*.75: return None,f'mehr lange Pausen als Saetze: {sum(q>=l[n-1]*.75 for q in l)+1} Stuecke, {n+1} erwartet'
    g=sorted(sorted(p,key=lambda q:q[0]-q[1])[:n]); s=[(u,v) for u,v in zip([a]+[q[1] for q in g],[q[0] for q in g]+[b])]
    # Tempo je Satz gegen den Rest: verrutschte oder verschluckte Saetze fallen hier auf
    t=np.array([(v-u)/(len(w)+6) for (u,v),w in zip(s,texte)]); m=np.median(t); w=[i for i,q in enumerate(t) if q<m*.4 or q>m*2.5]
    return s,w
if __name__=='__main__':
    os.makedirs(sys.argv[3],exist_ok=True); gut=0; fremd=[]; weg=[]
    for o,_,fs in os.walk(sys.argv[2]):
        for f in sorted(fs):
            if not re.search(r'\.(wav|mp3|flac|ogg|m4a|opus)$',f,re.I): continue
            k=name(os.path.splitext(f)[0])
            if k not in B: fremd.append(f); continue
            r=[q for q in B[k] if int(q['nr']) not in FEHLT.get(q['block'],[])]; x=laden(os.path.join(o,f)); s,w=schnitt(x,[q['text'] for q in r])
            if s is None: print('NICHT GESCHNITTEN',f,w); continue
            rolle=r[0]['id'].rsplit('_',1)[0]; z=entrauscht(x,s) if rolle in LAUT_RAUSCHT else x; such=z if rolle in KNISTERT else x
            for (u,v),q in zip(s,r):
                u,v,art=grenzen(such,u,v,q['text'],rolle+'*' if q['block'] in OHNE_VORLAUT else rolle); u+=HAND.get(q['id'],0); vor=.03 if art=='klebt' else .06
                if art: weg.append((art,q['id'],q['text']))
                c=z[max(0,int((u-vor)*SR)):int((v+RAND)*SR)].astype(float); n=int(.02*SR); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); c=c.astype('<i2')
                subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-',f"{sys.argv[3]}/{q['id']}.wav"],input=c.tobytes(),check=True); gut+=1
            for i in w: print('ANHOEREN',f,'Satz',i+1,r[i]['id'],r[i]['text'])
    for a in sorted({w[0] for w in weg}): print(a,sum(w[0]==a for w in weg),*(w[1]+' '+w[2][:40] for w in weg if a=='?' and w[0]==a),sep='\n   ')
    print(gut,'Clips geschnitten, unbekannter Name:',fremd)
