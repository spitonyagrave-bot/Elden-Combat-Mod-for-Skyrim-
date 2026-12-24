# Liest die gesprochenen Saetze der Runde 1 aus den Spieltexten (Ordner openworld einer Daten-pk3).
import re,sys,os,json
D=sys.argv[1]
def z(f): return [l.rstrip('\n').strip() for l in open(f'{D}/{f}',encoding='latin-1')]
out=[]                                      # (paket, sprecher, text, zusatz)
def add(p,s,t,k=''): out.append(dict(p=p,s=s,t=t.strip(),k=k))
# Reaktionen und Gespraeche
g=None
for l in z('gespraeche.txt'):
    if not l or l[0]=='#': continue
    w=l.split()
    if w[0]=='gespraech': g=w[1:4]; n=0; continue
    if w[0]=='reaktion': add('reaktion',w[1],l.split(None,4)[4],f'zu dir als {w[2]}'); continue
    if w[0] in 'abc' and g: add('gespraech',g[0] if w[0]!='b' else g[1],l[2:],w[0]); 
# Gedanken
for l in z('gedanken.txt'):
    if l.startswith('gedanke '):
        a,t=l.split('|',1); _,an,wer,aera=a.split(); add('gedanke',wer,t,an)
    elif l.startswith('nein '):
        a,t=l.split('|',1); add('nein',a.split()[2],t,a.split()[1])
for l in z('crew.txt'):
    if not l or l[0]=='#' or '|' not in l: continue
    a,t=l.split('|',1); wer,an=a.split()
    if '||' in t:
        x,y=t.split('||'); add('crew',wer,x,an); add('crew',an[3:],y,'antwort')
    else: add('crew',wer,t,an)
for l in z('leben.txt'):
    m=re.match(r'ort (\S+)',l)
    if m: ort=m[1]
    elif '|' in l and l[0]!='#': a,t=l.split('|',1); add('ort',a.strip(),t,ort)
for f in ('ensembles.txt','ensembles_theken.txt','ensembles_laden.txt','ensembles_welt.txt'):
    for l in z(f):
        if l.startswith('prefab '): pf=l.split()[1]
        elif l.startswith('ruf '): add('ruf',pf,l[4:],f[:-4])
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(out),Counter(o['p'] for o in out))
