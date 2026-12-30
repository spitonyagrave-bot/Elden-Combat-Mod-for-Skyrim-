import sys,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def lade(f,wer='0'):
    ev=[];K=[];t=0
    for l in open(f,errors='ignore'):
        if l.startswith('[K]'):
            x=l.split()
            if x[2]==wer: K.append([float(v) for v in x[1:]]);t=K[-1][0]
        elif l.startswith('[T] kw 13') or l.startswith('[T] kw 14') or l.startswith('[T] treffer') or l.startswith('HIEB'): ev.append((t,l[:12]))
        elif 'blend' in l and '_B' in l and wer=='0':
            s=l.split(); ev.append((float(s[2]),s[4]))
    return np.array(K),ev
fig,ax=plt.subplots(2,1,figsize=(19,9))
for a,n in zip(ax,('0','1')):
    K,ev=lade(sys.argv[1],n); t=K[:,0]; d=K[:,12:15]; o=K[:,6:9]
    a.plot(t,-d[:,1],label='rechts');a.plot(t,d[:,2],label='oben');a.plot(t,d[:,0],label='vorn',alpha=.4)
    st=np.degrees(np.arccos(np.clip((d[1:]*d[:-1]).sum(1),-1,1)));a.plot(t[1:],st/45,'r.-',lw=.6,label='Sprung je Bild /45 Grad')
    a.plot(t,K[:,18]/10,'k:',label='Feder/10'); a.plot(t,K[:,17]/20-1,'g',alpha=.5,label='Hand hoch')
    for e in ev: a.axvline(e[0],color='grey',lw=.6);a.text(e[0],1.15,e[1],rotation=60,fontsize=6)
    a.set_title(n);a.legend(loc='lower left',fontsize=7);a.set_ylim(-1.2,1.6); a.set_xticks(np.arange(t[0]//200*200,t[-1],200)); a.tick_params(axis='x',labelsize=6,rotation=60)
    print(n,'groesster Sprung',sorted(st.round(0))[-12:],'dt',np.unique(np.diff(t))[:6])
plt.tight_layout();plt.savefig('/tmp/g/k.png',dpi=75)
