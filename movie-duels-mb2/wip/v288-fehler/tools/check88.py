# check88.py OPENWORLD: Begegnungen und ihre Gespraeche
import sys,re
O=sys.argv[1]; L=lambda n:open(f'{O}/{n}',encoding='latin-1').read()
f=[]; B={}; F={}; c=None
for i,z in enumerate(L('begegnungen.txt').split('\n'),1):
    if not z.strip() or z[0]=='#': continue
    w,_,r=z.partition(' '); r=r.strip()
    if w=='begegnung': c=B[r]=dict(ruf=[],egal=[]); continue
    if w=='folge': F[r.split()[0]]=r; c=None; assert len(r.split('|'))==3,z; continue
    if w not in 'typ heisst gruppe aera nur nicht moral wert ohne rennt ruf egal egaltat dialog'.split(): f.append(f'Zeile {i}: {w}')
    if w in('ruf','egal'): c[w].append(r)
    else: c[w]=r
D=L('dialoge_dienste.txt'); G=dict((m[1],m[2]) for m in re.finditer(r'(?ms)^dialog (bg_\S+)\n(.*?)(?=^dialog |^einfuegen |^# =|\Z)',D))
ens=L('ensembles.txt'); 
for n,b in B.items():
    for k in('typ','heisst','gruppe','ruf','egal','dialog'):
        if not b.get(k): f.append(f'{n}: {k} fehlt')
    if b['dialog'] not in G: f.append(f"{n}: Gespraech {b['dialog']} fehlt")
    if any(len(x)>63 for x in b['ruf']): f.append(f'{n}: Ruf zu lang')
W=set()
for n,t in G.items():
    kn=set(re.findall(r'(?m)^knoten (\S+)',t)); zi=set()
    for z in t.split('\n'):
        if z.startswith('antwort'):
            p=[x.strip() for x in z[8:].split('|')]; zi.add(p[0]); W|=set(re.findall(r'welt bg_(\w+)',z)); zi|=set(re.findall(r'chance \d+ (\w+)',z))
        elif z.startswith('text') and len(z)>300: f.append(f'{n}: Text zu lang')
    f+=[f'{n}: Knoten {x} fehlt' for x in zi-kn-{'ende'}]+[f'{n}: Knoten {x} unerreichbar' for x in kn-zi-{'start'}]
    if n not in {b['dialog'] for b in B.values()}: f.append(f'{n}: niemand sagt das')
for t in (re.sub(r'(?m)^#.*','',L('begegnungen.txt')),): W|=set(re.findall(r'welt bg_(\w+)',t))
f+=[f'Folge {x} fehlt' for x in W-set(F)-{'jaeger','jetzt'}]+[f'Folge {x} unbenutzt' for x in set(F)-W]
print('\n'.join(f)); print(f'Begegnungen: {len(B)}, Gespraeche: {len(G)}, Folgen: {len(F)}, Fehler: {len(f)}')
