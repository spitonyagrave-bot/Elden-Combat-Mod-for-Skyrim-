# je Satz mehrere Schnittstellen nach dem "Oh", die Texterkennung waehlt. wahl.py TOOLS AUFNAHMEN ZIEL
import sys,os,glob,difflib,re; T,A,Z=sys.argv[1:4]; sys.path.insert(0,T); os.environ.update(M='small',TH='1'); sys.argv=['x','bloecke.csv']
import schneiden as s,hoeren as h,numpy as np,subprocess; from concurrent.futures import ProcessPoolExecutor
os.makedirs(Z,exist_ok=True)
W={'einhundertzwoelf':'112'}
n=lambda t: re.sub('[^a-zäöüß0-9]','',t.lower().replace('sechs millionen','6 millionen').replace('sechzehn','16'))
def eins(a):
    p,j=a; b=os.path.basename(p)[:-4]; x=s.laden(p); r=s.B[s.name(b)]; st,w=s.schnitt(x,[q['text'] for q in r]); (u,v),q=st[j],r[j]
    u0=max(0,u-.03); l,d=s.laute(x[int(u0*s.SR):int(v*s.SR)]); on=l[0][0]; K=[]
    if l[0][1]-on<=17 and len(l)>1: K.append(('fest',u0+l[1][0]/100-.03))
    t=on+9+int(np.argmin(d[on+9:on+18])); K+=[('klebt',u0+t/100)]
    K+=[(f'{k}',u0+(on+k)/100) for k in (13,16,10,19,8,7,6,5)]+[('ganz',u0+on/100-.03)]
    e=min(v,u0+l[-1][1]/100+.02) if s.ruhe(x[int(u0*s.SR):int(v*s.SR)].astype(float),*l[-1])<3.3 and l[-1][0]-(l[-2][1] if len(l)>1 else 0)<25 else u0+l[-1][1]/100+.02
    R=[]
    for i,(art,c) in enumerate(K):
        y=x[int(max(0,c)*s.SR):int((e+s.RAND)*s.SR)].astype(float); m=int(.012*s.SR); y[:m]*=np.linspace(0,1,m); y[-480:]*=np.linspace(1,0,480)
        f=f"/tmp/w/st/{Z}_{q['id']}_{i}.wav"; subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(s.SR),'-ac','1','-i','-',f],input=y.astype('<i2').tobytes(),check=True)
        o=h.text(np.pad(h.laden(f),(1600,8000))); a_,b_=n(q['text']),n(o); g=difflib.SequenceMatcher(None,a_,b_,False).ratio()+(.08 if a_[:3]==b_[:3] else 0)-(.05 if art=='ganz' else 0)
        R.append((g,-i,art,f,o))
        if g>=1.06: break
    g=max(R); z=max((k for k in R if k[0]>=g[0]-.015),key=lambda k:k[1]); os.replace(z[3],f"{Z}/{q['id']}.wav")
    for k in R:
        if os.path.exists(k[3]): os.remove(k[3])
    return f"{z[0]:.2f} {q['id']} {z[2]:6} {q['text']} || {z[4]}"
if __name__=='__main__':
    J=[(p,j) for p in sorted(glob.glob(A+'/DROIDE*.wav')) for j in range(len(s.B[s.name(os.path.basename(p)[:-4])]))]
    with ProcessPoolExecutor(4) as ex:
        for z in sorted(ex.map(eins,J)): print(z)
