# Joels Clips (Name = ID aus der Liste) -> sound/ow_stimme/t/KEY.mp3.  python3 einpacken.py zuordnung.csv Clip-Ordner Ziel-Ordner
# 64 kbit/s fest und ohne Kopfdaten: der Code rechnet die Laenge aus der Dateigroesse aus (OWST_Laenge).
import sys,csv,os,re,subprocess
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from sprecher import HOEHE   # ein Sprecher, viele Rollen: Tonhoehe je Rolle
from concurrent.futures import ThreadPoolExecutor
HELM='highpass=f=350,lowpass=f=3600,acompressor=threshold=-20dB:ratio=4,'; MASKE='asetrate=22050*0.93,aresample=22050,atempo=1.075,aecho=0.8:0.5:18:0.25,'
# BLECH ist Joels Wahl (25.12.2026, Hoerprobe ab Sekunde 15): Protokolldroiden wie C-3PO und Holonetz. Werte nicht aendern.
BLECH='highpass=f=250,lowpass=f=5000,flanger=delay=2:depth=2:speed=0.5,aecho=0.8:0.6:12:0.25,'; GEIST='lowpass=f=5200,aecho=0.8:0.75:70|140:0.35|0.2,'
# Maennlicher und rauer (Hoerprobe-rau.mp3, Stufe 1 und 2). Joels Wahl steht noch aus: RAUH={'KLON':1,'PURGE-1':2} schaltet es je Stimme ein.
RAUH={}
def rau(st):
    f,g,t={1:(.90,.10,.3),2:(.82,.17,.45)}[st]
    return (f'aresample=44100,asetrate=44100*{f},aresample=44100,atempo={1/f:.4f},highpass=f=60,asplit=2[a][b];[b]highpass=f=150,volume=12dB,asoftclip=type=tanh,lowpass=f=3200,'
        f'tremolo=f=34:d={t},volume={g}[c];[a][c]amix=2:normalize=0,bass=g=4:f=140,treble=g=2:f=3500,acompressor=threshold=-20dB:ratio=4:attack=4:release=90,aresample=22050,')
# Purge-Helm nach Joels Vorbild (purge.wav, 25.12.2026): Klangkurve gemessen, dazu Verzerrung, Funkband bis 5 kHz und leises Rauschen.
# Kurve je Tonhoehe an seiner Aufnahme PURGE-1_N01 eingemessen (Abweichung rund 0,5 dB). Neue Sprecherstimme = neu einmessen.
PURGE_KURVE={'PURGE-1':'60:-1.1 76:-6.6 95:-11 120:-9.1 151:-4.6 190:-3.4 240:-3.6 302:-0.6 381:1.5 480:1 605:3.6 762:5.7 960:1.1 1210:-7.2 1524:-10 1920:-4.8 2419:-1 3048:-2.7 3840:-7.4 4838:-18.8 6096:0','PURGE-2':'60:1.2 76:-0.6 95:-4.7 120:-7.9 151:-5.9 190:-0.7 240:1.4 302:2.2 381:3.9 480:2.8 605:2.2 762:3.9 960:1.9 1210:-3.2 1524:-6.6 1920:-7.2 2419:-4.5 3048:-2.5 3840:-8.3 4838:-19.6 6096:0'}
def purge(v):
    eq=';'.join('entry({},{})'.format(*x.split(':')) for x in PURGE_KURVE[v].split())
    return ('aresample=44100,acompressor=threshold=-24dB:ratio=5:attack=3:release=80:makeup=2,volume=5dB,asoftclip=type=tanh,'
        f"firequalizer=gain='cubic_interpolate(f)':gain_entry='entry(20,-60);{eq}':delay=0.03,lowpass=f=5200:p=2,lowpass=f=5600:p=2,loudnorm=I=-18:TP=-3,aresample=44100[s];"
        'anoisesrc=color=pink:sample_rate=44100:amplitude=0.138:seed=7,highpass=f=180,lowpass=f=1100:p=2[n];[s][n]amix=2:duration=first:normalize=0,alimiter=limit=0.8,')
def ton(f): return f'asetrate=22050*{f},aresample=22050,atempo={min(2,max(.5,(1+1/f)/2)):.3f},'   # tiefer oder hoeher, dabei etwas langsamer oder schneller
F={'IMP-1':HELM,'IMP-2':HELM,'PURGE-1':purge('PURGE-1'),'PURGE-2':purge('PURGE-2'),'KLON':HELM,'MANDO-1':HELM,'MANDO-2':HELM,'MANDO-F':HELM,'PYKE':MASKE,'INQUISITOR-1':MASKE,'INQUISITOR-2':MASKE,
'HOLONETZ':BLECH,'DROIDE-B':BLECH,'DROIDE-P':BLECH,'BX':BLECH}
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
ziel=sys.argv[3]+'/sound/ow_stimme/t'; os.makedirs(ziel,exist_ok=True); os.makedirs(ziel[:-1]+'alien',exist_ok=True)
def bau(i):
    r=Z[i]; v=r['id'].rsplit('_',1)[0]; flt=(rau(RAUH[v]) if v in RAUH else '')+'aresample=22050,'+(ton(HOEHE[v]) if HOEHE.get(v,1)!=1 else '')+(GEIST if r.get('art')=='Gedanke' else AL.get(r.get('alien'),F.get(v,'')))
    st='silenceremove=start_periods=1:start_threshold=-45dB'
    a=f'{st},areverse,{st},areverse,{flt}loudnorm=I=-16:TP=-1.5'
    p=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',clips[i],'-af',a,'-ar','22050','-ac','1','-c:a','libmp3lame','-b:a','64k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',f"{ziel}/{r['spieldatei']}.mp3" if 'alien' not in r else f"{ziel[:-1]}alien/{i}.mp3"],capture_output=True,text=True)
    return i if p.returncode else None
with ThreadPoolExecutor(4) as ex: kaputt=[x for x in ex.map(bau,clips) if x]
print(len(clips)-len(kaputt),'eingebaut,',len(Z)-len(clips),'fehlen noch, kaputt:',kaputt,'unbekannter Name:',fremd[:20])
