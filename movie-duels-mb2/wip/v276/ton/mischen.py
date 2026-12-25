# mischen.py: aus den echten Aufnahmen (roh/ID.mp3) die Klaenge des Spiels schneiden. Nichts ist erzeugt, nur geschnitten, gefiltert, angepasst
import sys,os,subprocess,wave,numpy as np
SR=22050; Z=sys.argv[1]; os.makedirs(Z+'/sound/ow_13',exist_ok=True); os.makedirs(Z+'/music/ow_13',exist_ok=True)
def lade(i,a=0,l=None,sr=SR,f='anull',ch=1): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(l)] if l else [])+['-i',f'roh/{i}.mp3','-af',f,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,ch).squeeze().copy()
def rms(x): return np.sqrt((x**2).mean())+1e-9
def pegel(x,db,spitze=.89):
    x=x*10**(db/20)/rms(x); t=.6
    return np.where(np.abs(x)>t,np.sign(x)*(t+(spitze-t)*np.tanh((np.abs(x)-t)/(spitze-t))),x) # weiche Grenze statt Uebersteuern
def spitze(x,p): return x*p/np.abs(x).max()
def rand(x,a=.005,e=.08):
    n,m=int(a*SR),int(e*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.5; return x
def kreis(x,u=1.5): # nahtlose Schleife: das Ende blendet in den Anfang
    n=int(u*SR); w=np.linspace(0,1,n); k=x[:-n].copy(); k[:n]=x[:n]*np.sqrt(w)+x[-n:]*np.sqrt(1-w); return k
def schreib(n,x):
    x=np.clip(x,-1,1); w=wave.open(f'{Z}/sound/ow_13/{n}.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print(f'{n:12} {len(x)/SR:6.1f}s rms {20*np.log10(rms(x)):.0f} spitze {np.abs(x).max():.2f}')
def leise(i,l,a=0,b=1e9,f='anull',ruhig=True): # gleichmaessigstes Stueck der Laenge l
    x=lade(i,f=f); n=SR; e=np.array([rms(x[k*n:(k+1)*n]) for k in range(len(x)//n)]); b=min(b,len(e)); m=int(np.ceil(l)); s=[(np.log(e[k:k+m]).std() if ruhig else -e[k:k+m].mean(),k) for k in range(int(a),int(b)-m+1)]; k=min(s)[1]; return x[k*n:k*n+int(l*SR)],k
# --- Schmiede: Blacksmith.wav, echte Esse mit Blasebalg, echte Schlaege auf gluehendes Eisen
H='highpass=f=180:p=2'; g=lade(609757,f=H)
def ab(t): k=int((t-.02)*SR); s=np.abs(g[k:k+int(.06*SR)]); return k+int(np.argmax(s>.3*s.max()))-20
schluss=g[ab(21.82):][:int(1.0*SR)]
for n,t in enumerate((5.67,8.10,10.94,14.20,17.01,19.27),1):
    p,u=int(.40*SR),int(.08*SR); x=g[ab(t):][:p].copy(); r=schluss[p-u:].copy(); r*=rms(x[-u:])/rms(r[:u]); w=np.linspace(0,1,u); x[-u:]=x[-u:]*(1-w)+r[:u]*w; schreib(f'hammer{n}',spitze(rand(np.append(x,r[u:]),.001,.45),.8))
schreib('amboss_fertig',spitze(rand(g[ab(20.84):ab(20.84)+int(1.98*SR)].copy(),.001,.5),.8))
c=lade(729395,20,17.5,f='highpass=f=80')
e=np.tile(kreis(lade(609757,23.6,3.6,f='highpass=f=60'),.6),7)[:len(c)]; schreib('esse',pegel(kreis(e/rms(e)*.8+c/rms(c)),-24))
schreib('feuer',pegel(kreis(lade(729395,50,13.5,f='highpass=f=70')),-27))
for n,i,l,db,f in (('kneipe',675179,21,-21,'highpass=f=110'),('markt',692932,19,-22,'highpass=f=140'),('menge',438389,17,-21,'highpass=f=120'),('gasse',741283,19,-26,'highpass=f=160'),('waesche',595837,14,-25,'highpass=f=50'),('luefter',524286,12,-29,'highpass=f=45'),('schacht',104350,8.5,-29,'lowpass=f=2500'),('hafen',831634,19,-25,'highpass=f=60')):
    x,k=leise(i,l,f=f); print(' ab',k,end=' '); schreib(n,pegel(kreis(x),db))
# --- Bands: echte Aufnahmen vom Zusammenspiel
x=lade(416063,6,56,f='highpass=f=50'); schreib('band',pegel(kreis(x,.25),-19))
x=lade(264207,190,50,f='highpass=f=70'); schreib('trommeln',pegel(kreis(x,.5),-20))
# --- einzelne Rufe, Lachen, Dinge
def stueck(n,i,a,l,p,f='highpass=f=100',e=.35): x=lade(i,a,l,f=f); schreib(n,spitze(rand(x,.02,e),p))
for z in (('lachen1',675095,0,8.2,.6),('lachen2',480806,.4,5.9,.55),('lachen3',480768,0,6.9,.5),('lachen4',481735,.4,7.3,.45),
 ('rufen1',486191,.8,8,.45),('rufen2',480794,.6,8.2,.45),('rufen3',834338,.6,7,.4),('jubel1',675101,18,8,.55),('jubel2',482798,8,6.5,.5),
 ('glaeser1',349691,3,2,.35),('glaeser2',325195,1.95,2.6,.35),('dampf1',269668,3.4,2.6,.35),('dampf2',460791,30.2,2.4,.35),
 ('tropfen1',476318,31.8,3.5,.35),('tropfen2',162116,19.95,2,.3),('blech1',832101,1.9,3,.45),('blech2',845666,8.8,5,.45)): stueck(*z)
# --- Raumton statt Weltmusik (die Musik kommt von den Bands): Tunnel mit Tropfen, darunter tiefe Lueftung; in der Halle nur Lueftung
def raum(n,teile,db):
    L=int(100*44100); y=np.zeros((L,2))
    for i,a,f,g in teile:
        x=lade(i,a,None,44100,f,2); u=44100*2; w=np.linspace(0,1,u)[:,None]; k=x[:-u].copy(); k[:u]=x[:u]*np.sqrt(w)+x[-u:]*np.sqrt(1-w); k=np.concatenate([k]*(L//len(k)+1))[:L]; y+=g*k/rms(k)
    v=44100*2; w=np.linspace(0,1,v)[:,None]; y[:v]*=w; y[-v:]*=1-w; y=np.clip(y*10**(db/20)/rms(y),-.9,.9)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','2','-i','-','-b:a','128k','-map_metadata','-1','-write_xing','0','-id3v2_version','0',f'{Z}/music/ow_13/{n}.mp3'],input=y.astype('<f4').tobytes()); print(n)
raum('unten',((476318,38,'highpass=f=60',1),(524286,0,'lowpass=f=300',.8)),-31)
raum('schmiede',((524286,0,'lowpass=f=260',1),(349688,3,'lowpass=f=900',.3)),-35)
