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
def vorlaut(x,u,v):
    """Geklonte Stimmen geben vor dem Satz manchmal einen kurzen leisen Laut von sich. Kurz, leise und danach eine Luecke: weg damit."""
    y=x[int(u*SR):int(v*SR)]; n=len(y)//F; e=np.sqrt((y[:n*F].reshape(n,F).astype(np.float64)**2).mean(1)); an=e>30; an[:2]=True
    k=np.flatnonzero(np.diff(np.r_[0,an.astype(int),0])); l=list(zip(k[::2],k[1::2])); m=e.max(); i=0
    while i+1<len(l) and l[i][1]<=60 and l[i][1]-l[i][0]<=24 and e[l[i][0]:l[i][1]].max()<m*.42: i+=1
    return u+l[i][0]*F/SR if i and l[i][0]-l[0][1]>=8 else u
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
    os.makedirs(sys.argv[3],exist_ok=True); gut=0; fremd=[]
    for o,_,fs in os.walk(sys.argv[2]):
        for f in sorted(fs):
            if not re.search(r'\.(wav|mp3|flac|ogg|m4a|opus)$',f,re.I): continue
            k=name(os.path.splitext(f)[0])
            if k not in B: fremd.append(f); continue
            r=B[k]; x=laden(os.path.join(o,f)); s,w=schnitt(x,[q['text'] for q in r])
            if s is None: print('NICHT GESCHNITTEN',f,w); continue
            for (u,v),q in zip(s,r):
                u=vorlaut(x,u,v)
                c=x[max(0,int((u-RAND)*SR)):int((v+RAND)*SR)]
                subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-',f"{sys.argv[3]}/{q['id']}.wav"],input=c.tobytes(),check=True); gut+=1
            for i in w: print('ANHOEREN',f,'Satz',i+1,r[i]['id'],r[i]['text'])
    print(gut,'Clips geschnitten, unbekannter Name:',fremd)
