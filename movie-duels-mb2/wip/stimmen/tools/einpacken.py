# Joels Clips (Name = ID aus der Liste) -> sound/ow_stimme/t/KEY.mp3.  python3 einpacken.py zuordnung.csv Clip-Ordner Ziel-Ordner
# spieldatei = KEY_SPRECHER (v2.74b), mehrere mit Komma. IMP-1/2 gibt es zusaetzlich als amt1/amt2: derselbe Mann ohne Helm, fuer Offiziere und Beamte.
# 44100 Hz ist PFLICHT: die Engine lehnt jede andere mp3 ab (C_MP3_IsValid, "not sampled @ 44100"), der Satz bleibt dann stumm. Pruefen: tools/mp3pruefer.c
# 64 kbit/s fest und ohne Kopfdaten: der Code rechnet die Laenge aus der Dateigroesse aus (OWST_Laenge).
import sys,csv,os,re,subprocess,shutil
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from sprecher import HOEHE   # ein Sprecher, viele Rollen: Tonhoehe je Rolle
from concurrent.futures import ThreadPoolExecutor
HELM='highpass=f=350,lowpass=f=3600,acompressor=threshold=-20dB:ratio=4,'; MASKE='asetrate=22050*0.93,aresample=22050,atempo=1.075,aecho=0.8:0.5:18:0.25,'
# BLECH ist Joels Wahl (25.12.2026, Hoerprobe ab Sekunde 15): Protokolldroiden wie C-3PO und Holonetz. Werte nicht aendern.
BLECH='highpass=f=250,lowpass=f=5000,flanger=delay=2:depth=2:speed=0.5,aecho=0.8:0.6:12:0.25,'
# DROIDE (Joel, 30.12.2026: "droiden stimme mit noch mehr droiden stimme effekt"): BLECH verstaerkt. Gleichbleibende Maschinen-Tonhoehe (Phase auf 0) ueber einer
# leisen echten Stimme, dazu Schnarren (70 Hz, grobe Abtastung) und Blechgehaeuse. Verstaendlich geprueft mit der Texterkennung. Gilt fuer alle Droiden und das Holonetz.
DROIDE=("aresample=44100,highpass=f=280:p=2,lowpass=f=5200,acompressor=threshold=-22dB:ratio=4:attack=4:release=80:makeup=2,asplit=3[d][r][k];[d]volume=0.9[dl];"
    "[r]afftfilt=real='hypot(re,im)*cos(0)':imag='hypot(re,im)*sin(0)':win_size=512:overlap=0.75,volume=1.0[ro];"
    "[k]tremolo=f=70:d=.6,acrusher=bits=9:mix=0.45:mode=lin:aa=1:samples=3,highpass=f=900,volume=0.45[kr];"
    "[dl][ro][kr]amix=3:normalize=0,aecho=0.85:0.75:7|13|19:0.4|0.3|0.2,flanger=delay=2:depth=2:speed=0.5,"
    "equalizer=f=1500:t=q:w=1.2:g=4,equalizer=f=3000:t=q:w=1.4:g=4,lowpass=f=5500:p=2,aresample=22050,")
# Maennlicher und rauer (Hoerprobe-rau.mp3, Stufe 1 und 2). Joels Wahl steht noch aus: RAUH={'KLON':1,'PURGE-1':2} schaltet es je Stimme ein.
RAUH={}
def rau(st):
    f,g,t={1:(.90,.10,.3),2:(.82,.17,.45)}[st]
    return (f'aresample=44100,asetrate=44100*{f},aresample=44100,atempo={1/f:.4f},highpass=f=60,asplit=2[a][b];[b]highpass=f=150,volume=12dB,asoftclip=type=tanh,lowpass=f=3200,'
        f'tremolo=f=34:d={t},volume={g}[c];[a][c]amix=2:normalize=0,bass=g=4:f=140,treble=g=2:f=3500,acompressor=threshold=-20dB:ratio=4:attack=4:release=90,aresample=22050,')
# Purge-Helm nach Joels Vorbild (purge.wav, 25.12.2026): Klangkurve gemessen, dazu Verzerrung, Funkband bis 5 kHz und leises Rauschen.
# JOELS WAHL (25.12.2026): Fassung A, nicht tiefer, etwas mehr Verzerrung (14 statt 5 dB). Kurve je Stimme an seinen Aufnahmen eingemessen. Neue Sprecherstimme = neu einmessen.
PURGE_KURVE={'PURGE-1':'60:0.0 76:0.0 95:0.0 120:-2.8 151:-3.8 190:-0.9 240:1.2 302:2.2 381:3.8 480:2.8 605:2.3 762:4.3 960:2.4 1210:-2.9 1524:-6.4 1920:-7.2 2419:-4.7 3048:-2.7 3840:-8.4 4838:-20.2 6096:0.0','PURGE-2':'60:0.0 76:0.0 95:-5.4 120:-8.5 151:-9.8 190:-9.8 240:-6.7 302:-2.5 381:0.6 480:1.4 605:1.0 762:1.0 960:0.1 1210:-0.7 1524:-1.1 1920:-1.4 2419:-1.7 3048:-2.8 3840:-4.5 4838:-5.6 6096:0.0'}
def purge(v):
    eq=';'.join('entry({},{})'.format(*x.split(':')) for x in PURGE_KURVE[v].split())
    return ('aresample=44100,acompressor=threshold=-24dB:ratio=5:attack=3:release=80:makeup=2,highpass=f=150,volume=14dB,asoftclip=type=tanh,'
        f"firequalizer=gain='cubic_interpolate(f)':gain_entry='entry(20,-60);{eq}':delay=0.03,lowpass=f=5200:p=2,lowpass=f=5600:p=2,loudnorm=I=-18:TP=-3,aresample=44100[s];"
        'anoisesrc=color=pink:sample_rate=44100:amplitude=0.138:seed=7,highpass=f=180,lowpass=f=1100:p=2[n];[s][n]amix=2:duration=first:normalize=0,alimiter=limit=0.8,')
# Mandalorianer (Joel, 25.12.2026: "bei mando frau und mann einen helm sound effekt"): enger Helm mit Lautsprecher. Mitten vorn, leicht angezerrt, kurze Rueckwuerfe
# der Helmschale (5 bis 11 ms), Funkband 220 bis 4600 Hz. Die Stimme selbst bleibt unveraendert, Verstaendlichkeit geht vor.
def mando(mitte): return ('aresample=44100,highpass=f=220:p=2,acompressor=threshold=-24dB:ratio=4:attack=4:release=90:makeup=2,volume=7dB,asoftclip=type=tanh,'
    f'equalizer=f={mitte}:t=q:w=1.1:g=5,equalizer=f=2600:t=q:w=1.4:g=3.5,equalizer=f=420:t=q:w=1.2:g=-3,aecho=0.85:0.8:5|8|11:0.32|0.24|0.16,lowpass=f=4600:p=2,lowpass=f=5200:p=2,aresample=22050,')
# Diese Rollen hat Joel mit je eigener Stimme aufgenommen (25.12.2026): keine Tonhoehe mehr dazu. Ausnahme PURGE-2: auf die Stimme von PURGE-1 gezogen
# (gemessen 173 gegen 158 Hz), Joel will nur EINE Purge-Stimme.
EIGEN='DROIDE-P DROIDE-B ADEL ADMIRALIN ALTER ARBEITER BIB BOSSK BUERGER-F1 BUERGER-F2 BUERGER-M1 BUERGER-M2 BX GANOVE-1 GANOVE-2 GANOVE-3 HAENDLER ILA IMP-1 IMP-2 INQUISITOR-1 INQUISITOR-2 INQUISITORIN JAEGER-1 JAEGER-2 JAREK JEDI-F JEDI-M1 JEDI-M2 KLON MANDO-1 MANDO-2 MANDO-F MEISTER NEBENROLLE NIMA OFFIZIER OFFIZIERIN PURGE-1 PYKE QUILL REBELL-1 REBELL-2 SCHUSS SITH-1 SITH-2 SITH-F TECHNIK-1 TECHNIK-2 WIRT ZAMBA'.split()
HOEHE={**{r:f for r,f in HOEHE.items() if r not in EIGEN},'PURGE-2':.913}
def ton(f): return f'asetrate=22050*{f},aresample=22050,atempo={min(2,max(.5,(1+1/f)/2)):.3f},'   # tiefer oder hoeher, dabei etwas langsamer oder schneller
F={'IMP-1':HELM,'IMP-2':HELM,'PURGE-1':purge('PURGE-1'),'PURGE-2':purge('PURGE-2'),'KLON':HELM,'MANDO-1':mando(900),'MANDO-2':mando(1000),'MANDO-F':mando(1250),'PYKE':MASKE,'INQUISITOR-1':MASKE,'INQUISITOR-2':MASKE,
'HOLONETZ':DROIDE,'DROIDE-B':DROIDE,'DROIDE-P':DROIDE,'BX':DROIDE}   # Runde 3: zuordnung3.csv und bloecke3.csv (liste3.py). INQUISITORIN und SITH-F ohne Klang, bis Joel anders waehlt
AL={'huttisch':ton(.84),'rodian':ton(1.16)+'chorus=0.7:0.8:22:0.35:0.6:1.6,','trando':ton(.74)+'asoftclip=type=tanh:threshold=0.6,','jawa':ton(1.5),'tief':ton(.68)+'aecho=0.8:0.6:26:0.4,'}
Z={r['id'].lower():r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter=';')}
for a in AL:
    for l in('kurz','mittel','lang'):
        for n in '1234': i=f'{a}_{l}_{n}'; Z[i]={'id':i,'alien':a}
clips={}; fremd=[]
for o,_,fs in os.walk(sys.argv[2]):
    for f in fs:
        if not re.search(r'\.(wav|mp3|flac|ogg|m4a|opus)$',f,re.I): continue
        i=os.path.splitext(f)[0].strip().lower()
        if i in Z: clips[i]=os.path.join(o,f)
        else: fremd.append(f)
# JOELS REGEL (25.12.2026): alle Gedanken mit Hall wie ein innerer Monolog. Der erste (-4 dB, 1,9 s) war ihm VIEL zu stark, man verstand kaum etwas:
# Verstaendlichkeit geht vor. Der Hall setzt spaeter ein, ist duenn und wird leiser, solange gesprochen wird; er blueht nur in den Luecken auf.
# JOELS WAHL (25.12.2026): Stufe 2, "das zweite gedanken beispiel ist gut so".
# Stufe: (Hall gegen Stimme in dB, Ausklang in s, Zugabe am Ende in s). Andere Stufe zum Probieren: Umgebungsvariable HALL=1 oder 2.
HALL={'1':(-15,.8,.7),'2':(-10,1.2,1.0)}[os.environ.get('HALL','2')]
def raum():
    import tempfile,wave,numpy as np
    sr=44100; g=np.random.default_rng(4); t=np.arange(int(sr*HALL[1]*1.1))/sr; h=g.normal(size=len(t))*10**(-3*t/HALL[1])*(1-np.exp(-t/.015))
    f=np.fft.rfftfreq(len(h),1/sr); h=np.fft.irfft(np.fft.rfft(h)/np.sqrt(1+(f/3500)**4)/np.sqrt(1+(450/np.maximum(f,1))**4),len(h)); h=np.r_[np.zeros(int(.045*sr)),h]
    h/=np.sqrt((h**2).sum()); p=os.path.join(tempfile.mkdtemp(),'raum.wav'); k=.9/abs(h).max()
    with wave.open(p,'wb') as w: w.setparams((1,2,sr,0,'NONE','')); w.writeframes((h*k*32767).astype('<i2').tobytes())
    return p,1/k
RAUM,RAUM_K=raum()
def gedanke(): return (f',aresample=44100,apad=pad_dur={HALL[2]},asplit=3[t][n][s];amovie={RAUM},aformat=channel_layouts=mono[r];'
    f'[n][r]afir=dry=1:wet=1:gtype=none,volume={RAUM_K*10**(HALL[0]/20):.5f}[h];[h][s]sidechaincompress=threshold=0.05:ratio=2:attack=10:release=250[g];'
    '[t][g]amix=2:duration=first:normalize=0,alimiter=limit=0.84:level=0,afade=t=in:d=0.03,areverse,afade=t=in:d=0.25,areverse')
ziel=sys.argv[3]+'/sound/ow_stimme/t'; os.makedirs(ziel,exist_ok=True); os.makedirs(ziel[:-1]+'alien',exist_ok=True)
def bau(i,ohne_helm=False):
    r=Z[i]; v=r['id'].rsplit('_',1)[0]; ks=r.get('spieldatei','').split(',')
    if ohne_helm: ks=[k.replace('_imp','_amt') for k in ks]
    ausgabe=f"{ziel}/{ks[0]}.mp3" if 'alien' not in r else f"{ziel[:-1]}alien/{i}.mp3"
    flt=(rau(RAUH[v]) if v in RAUH else '')+'aresample=22050,'+(ton(HOEHE[v]) if HOEHE.get(v,1)!=1 else '')+AL.get(r.get('alien'),'' if ohne_helm else F.get(v,''))
    st='silenceremove=start_periods=1:start_threshold=-45dB'
    a=f'{st},areverse,{st},areverse,{flt}loudnorm=I=-16:TP=-1.5'+(gedanke() if r.get('art')=='Gedanke' else '')
    p=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',clips[i],'-af',a,'-ar','44100','-ac','1','-c:a','libmp3lame','-b:a','64k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',ausgabe],capture_output=True,text=True)
    if not p.returncode:
        for k in ks[1:]: shutil.copy(ausgabe,f"{ziel}/{k}.mp3")
        if not ohne_helm and '_imp' in ks[0]: return bau(i,True)
    return i if p.returncode else None
with ThreadPoolExecutor(4) as ex: kaputt=[x for x in ex.map(bau,clips) if x]
print(len(clips)-len(kaputt),'eingebaut,',len(Z)-len(clips),'fehlen noch, kaputt:',kaputt,'unbekannter Name:',fremd[:20])
