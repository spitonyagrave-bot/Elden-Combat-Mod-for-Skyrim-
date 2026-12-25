import sys,subprocess,numpy as np
def lade(i,sr=44100): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'roh/{i}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def schlaege(x,sr=44100,ab=.18):
    h=np.append(0,np.diff(x)); n=220; e=np.sqrt(np.convolve(h*h,np.ones(n)/n,'same'))[::n]; o=[]; z=-9
    for k in range(4,len(e)-4):
        if e[k]>4*(e[max(0,k-12):k-3].mean()+1e-5) and e[k]>=e[k-3:k+4].max() and e[k]>.12*e.max() and (k-z)*n/sr>ab: o.append((k*n/sr,float(np.abs(x[k*n:k*n+sr//10]).max()))); z=k
    return o
if __name__=='__main__':
    for i in sys.argv[1:]:
        x=lade(i); o=schlaege(x); t=[a for a,_ in o]; print(i,round(len(x)/44100,1),'peak',round(float(np.abs(x).max()),2),' '.join(f'{a:.2f}({p:.2f},{(t[k+1]-a if k+1<len(t) else 9):.2f})' for k,(a,p) in enumerate(o)))
