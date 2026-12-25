# Viele Saetze in einer Aufnahme: je Block eine Textdatei mit [pause 2s] dazwischen (Pausenzeichen von VoiceStudio).
# python3 bloecke.py zuordnung.csv Ausgabe-Ordner      Zurueckschneiden: tools/schneiden.py mit bloecke.csv
import csv,os,sys
from collections import OrderedDict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from besetzung import ST
from sprecher import SPRECHER,VON
GROSS=15; PAUSE='[pause 2s]'; INNEN='nach innen gesprochen, leise'
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter=';')); A=sys.argv[2]; [os.makedirs(f'{A}/Texte/{x}',exist_ok=True) for x in SPRECHER]
G=OrderedDict()
for r in R:
    v=r['id'].rsplit('_',1)[0]; s=r['stimmung']; G.setdefault(v,{'N':[],'G':[],'S':[]})['N' if not s else 'G' if s==INNEN else 'S'].append(r)
def schreib(n,t): open(f'{A}/{n}','w',encoding='utf-8-sig',newline='\r\n').write(t)
plan=[]; ueb=[]; stim=[]
for v,a in G.items():
    namen=[]
    for k in 'NGS':
        n=max(1,-(-len(a[k])//GROSS)); teile=[a[k][len(a[k])*i//n:len(a[k])*(i+1)//n] for i in range(n)] if a[k] else []
        for i,t in enumerate(teile,1):
            b=f'{v}_{k}{i:02d}'; namen.append(b); schreib(f'Texte/{VON[v]}/{b}.txt',f'\n{PAUSE}\n'.join(r['gesprochen'] for r in t)+'\n')
            plan+=[(b,j,r['id'],r['gesprochen']) for j,r in enumerate(t,1)]
            if k=='S': stim.append(b+'\n'+'\n'.join(f"   {j:2}. {r['gesprochen']}\n       >> {r['stimmung']}" for j,r in enumerate(t,1)))
    d=ST[v]; ueb.append((v,f"{v}   {d[0]}\n   Stimme: {d[1]}\n   Grundstimmung: {d[2]}\n   Dateien: {', '.join(namen)}"))
with open(A+'/bloecke.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(('block','nr','id','text')); w.writerows(plan)
schreib('UEBERSICHT.txt','SECHS SPRECHER, 51 ROLLEN\nJeder Sprecher ist EINE geklonte Stimme. Tiefer oder höher je Rolle macht Claude danach.\n\n'+'\n\n'.join(
    f"{'='*80}\nSPRECHER {x}: {n}, {len(a)} Rollen, {sum(p[0].rsplit('_',1)[0] in a for p in plan)} Sätze\n   So soll er klingen: {d}\n{'='*80}\n\n"+'\n\n'.join(t for v,t in ueb if v in a) for x,(n,d,a) in SPRECHER.items())+'\n')
schreib('STIMMUNGEN.txt','STIMMUNGEN DER S-DATEIEN\nNur zum Nachlesen, nicht mit hineinkopieren.\n\n'+'\n\n'.join(stim)+'\n')
print(len(plan),'Saetze,',len({p[0] for p in plan}),'Bloecke')
