# Doppelt gesprochene Woerter und Fremdlaute der KI aus fertigen Clips nehmen (29.12.2026): ID -> behaltene Abschnitte in s
import sys,wave,numpy as np
B={'INQUISITOR-1_3010':[(4.62,99)],'INQUISITOR-1_3012':[(0,3.5),(7.45,99)],'INQUISITOR-1_3007':[(0,7.05),(10.4,99)],'INQUISITOR-1_3016':[(0,9.8)],'INQUISITOR-1_3013':[(0,5.6),(8.55,99)],'INQUISITOR-1_3011':[(0,.64),(3.77,99)]}
for i,l in B.items():
    p=f'{sys.argv[1]}/{i}.wav'; w=wave.open(p); x=np.frombuffer(w.readframes(1<<30),'<i2').astype(float); o=np.zeros(0); n=480
    for a,b in l:
        c=x[int(a*24000):int(min(b*24000,len(x)))].copy(); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n)
        o=np.r_[o[:-n],o[-n:]+c[:n],c[n:]] if len(o) else c
    v=wave.open(p,'wb'); v.setparams((1,2,24000,0,'NONE','')); v.writeframes(o.astype('<i2').tobytes()); v.close()
