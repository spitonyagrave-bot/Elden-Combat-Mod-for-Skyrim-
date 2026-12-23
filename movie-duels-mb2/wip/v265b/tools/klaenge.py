import numpy as np, wave
R=44100
def bp(n,lo,hi,rng):
    x=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/R)
    x*=np.exp(-((np.log2(np.maximum(f,1))-np.log2((lo*hi)**.5))/(np.log2(hi/lo)/2))**4); y=np.fft.irfft(x,n); return y/np.abs(y).max()
def add(o,t,s,g):
    i=int(t*R); o[i:i+len(s)]+=g*s[:max(0,len(o)-i)]
def crack(rng,d,lo,hi):
    n=int(d*R); return bp(n,lo,hi,rng)*np.exp(-np.arange(n)/(n*.16))
def ring(fs,d,dec):
    t=np.arange(int(d*R))/R; return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/(dec*k)) for f,a,p,k in fs)
def save(o,name):
    o=np.tanh(o*2.2); o=o/np.abs(o).max()*.97; o[-400:]*=np.linspace(1,0,400)
    w=wave.open(name,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); print(name,round(len(o)/R,2),'s rms',round(float(np.sqrt((o**2).mean())),3))
for k in (1,2,3):
    rng=np.random.default_rng(40+k); o=np.zeros(int(.85*R))
    # Hauptbruch: harter Knack mit tiefem Schlag, davor und danach viele kleine Splitter
    add(o,.0,crack(rng,.05,900,3500),.55)
    m=[.035,.05,.03][k-1]
    add(o,m,crack(rng,.09,500,5200),1.3); add(o,m+.004,crack(rng,.16,180,900),1.2)
    t=np.arange(int(.22*R))/R; add(o,m,np.sin(2*np.pi*(95*t-120*t*t))*np.exp(-t/.05),1.2)
    # Knochen klingt hohl
    add(o,m,ring([(620+70*k,.5,0,1),(1180+90*k,.35,1,.7),(2150,.2,2,.5)],.12,.018),.8)
    for _ in range(9+3*k):
        tt=m+.02+rng.exponential(.06)
        if tt<.5: add(o,tt,crack(rng,rng.uniform(.008,.025),1200,6500),rng.uniform(.25,.75)*np.exp(-tt*2.5))
    n=int(.35*R); e=np.sin(np.pi*np.linspace(0,1,n))**2
    add(o,m+.07,bp(n,150,1100,rng)*e*(.6+.4*np.sin(2*np.pi*23*np.arange(n)/R)),.28)
    save(o,f'/tmp/snd/crush_knochen{k}.wav')
for k in (1,2):
    rng=np.random.default_rng(70+k); o=np.zeros(int(1.1*R))
    add(o,0,crack(rng,.12,300,5000),1.1)
    add(o,.0,ring([(310*k**.3,.6,0,1),(823,.5,1,.8),(1437,.4,2,.7),(2290,.3,1,.5),(3710,.2,0,.4)],.7,.12),.8)
    t=np.arange(int(.25*R))/R; add(o,0,np.sin(2*np.pi*(70*t-60*t*t))*np.exp(-t/.07),1.1)
    for i in range(4): add(o,.07+.06*i+rng.uniform(0,.03),crack(rng,.07,400,4200),.75*np.exp(-i*.35)); 
    n=int(.5*R); f0=np.cumsum(420+260*np.sin(2*np.pi*3.1*np.arange(n)/R)+rng.standard_normal(n).cumsum()*.25)/R
    add(o,.1,np.sign(np.sin(2*np.pi*f0))*np.sin(np.pi*np.linspace(0,1,n))*bp(n,300,3000,rng),.45)
    save(o,f'/tmp/snd/crush_metall{k}.wav')
