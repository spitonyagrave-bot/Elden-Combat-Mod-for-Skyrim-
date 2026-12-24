# Baut die Stimmen-Liste Runde 1.  python3 liste.py openworld-Ordner Ausgabe-Ordner
import sys,re,os,json,csv,subprocess
from collections import OrderedDict
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from besetzung import *; import umlaut
D,A=sys.argv[1:3]; os.makedirs(A+'/nur-text',exist_ok=True)
subprocess.run([sys.executable,H+'/lesen.py',D,'/tmp/roh.json'],check=True); roh=json.load(open('/tmp/roh.json'))
notiz=[l.rstrip('\n').split(' => ') for l in open(H+'/stimmung.txt') if ' => ' in l]; benutzt=set()
def fnv(t):                                  # derselbe Schluessel wie OWST_Schluessel im Code
    h=0x811c9dc5
    for b in t.encode('latin-1')[:90]: h=((h^b)*0x01000193)&0xffffffff
    return '%08x'%h
# wer in einer stillen Szene ruft: der erste, der redet, sonst der erste
figs={}
for f in ('ensembles','ensembles_theken','ensembles_laden','ensembles_welt'):
    for l in open(f'{D}/{f}.txt',encoding='latin-1'):
        w=l.split()
        if not w: continue
        if w[0]=='prefab': pf=w[1]; figs[pf]=[]
        elif w[0]=='figur': figs[pf].append((w[1].lstrip('@'),w[5]))
def rufer(pf):
    if pf in PF: return PF[pf]
    f=[x for x in figs[pf] if x[1] in('talk_gesture_loop','listen_idle','taumelt')] or figs[pf]
    return TYP.get(f[0][0])
GED=('bruecke_','br_','ven_admiral','bib_','jb_','welt_kontrolle','z_tanz','schueler','ila','crew_','meister_erst')
GV={'crew_jarek':'JAREK','crew_schuss':'SCHUSS','crew_zamba':'ZAMBA','crew_bx':'BX','crew_meister':'MEISTER','meister_erst':'MEISTER','schueler':'ILA','ila':'ILA','bib_':'BIB',
'jb_boba':'JAEGER-2','jb_bossk':'BOSSK','jb_jaeger':'JAEGER-1','jb_gilde':'QUILL','jb_':'GANOVE-2','ven_admiral':'OFFIZIER','bruecke_':'OFFIZIER','br_aufsicht':'OFFIZIER','br_':'TECHNIK-2','welt_kontrolle':'IMP-1','z_tanz':'BUERGER-F1'}
WELT=('leise_','fest_','pyke_','jb_','c_','g_','l_','n5')
PAK=OrderedDict([('A','NORMALE LEUTE: was Bürger und Unterwelt zu dir und zueinander sagen'),('B','FRAKTIONEN: Imperium, Klone, Jedi, Sith, Rebellen, Jäger, Syndikate, Mandalorianer'),
('C','CREW: was deine Leute unterwegs, an Bord und im Kampf sagen'),('D','GEDANKEN: was du mit der Macht hörst'),('E','STRASSE, BAR, LADEN: Rufe und Sprüche'),
('F','ORTE UND ÜBERREDEN: Brücke, Jabbas Palast, Antworten, wenn dein Trick nicht zieht')])
weg=[];z=[]
for o in roh:
    t,s,p,k=o['t'],o['s'],o['p'],o['k']; art=k; v=None
    if p=='gespraech':
        pk='A' if s in('buerger','alle','unterwelt') else 'B'; v='NEBENROLLE' if k=='c' else P[s][k=='b']; art='Gespräch unter sich'
    elif p=='reaktion':
        pk='A' if s in('buerger','alle','unterwelt') else 'B'; v=P[s][0]; art=k
    elif p=='gedanke':
        pk='D'; art='Gedanke'
        if s.startswith('dialog:'):
            d=s[7:]
            if not d.startswith(GED): weg.append((t,'Mission')); continue
            v=next(GV[x] for x in sorted(GV,key=len,reverse=True) if d.startswith(x))
        else: v=P[s][0]
    elif p=='nein': pk='F'; v='BUERGER-M1'; art='Antwort, wenn '+{'geld':'Geld','drohen':'Drohen','reden':'Reden','macht':'der Machttrick'}[k]+' nicht wirkt'
    elif p=='crew': pk='C'; v=CREW[s]; art={'unterwegs':'unterwegs','bord':'an Bord','flug':'im Hyperraum','kampf':'nach dem Kampf','wunde':'du bist verletzt','rettung':'hebt dich auf, du liegst am Boden','gut':'du warst gut zu jemandem','schlecht':'du warst grausam','station0':'gleich wird gekämpft','station1':'beim Schleichen','station2':'findet eine Spur','antwort':'Antwort an ein Crewmitglied'}.get(k,'zu '+k[3:].capitalize() if k.startswith('zu_') else 'unterwegs')
    elif p=='ort':
        pk='F'
        if s=='Jabba': weg.append((t,'Alien-Laute')); continue
        v=ORT[s]; art=('Brücke' if k=='bruecke' else 'Jabbas Palast')+', '+umlaut.satz(s)
    else:
        pk='E'; art='Ruf'
        if k=='ensembles_welt' and not s.startswith(WELT): weg.append((t,'Mission')); continue
        if s in('jawa_schrott',): weg.append((t,'Alien-Laute')); continue
        v=rufer(s)
        if ' - ' in t: weg.append((t,'zwei Stimmen in einem Satz')); continue
    if v is None: raise SystemExit(('keine Stimme',o))
    regie=[umlaut.satz(x).strip(' .') for x in re.findall(r'\(([^)]*)\)',t)]
    sp=re.sub(r'\s+',' ',re.sub(r'\([^)]*\)','',t)).strip()
    if not re.search('[A-Za-z]',sp): weg.append((t,'nur Regie, nichts zu sprechen')); continue
    roh_sp=sp
    gross=[g for g in re.findall(r'[A-Z]{2,}',sp) if g not in('BX','HA')]     # GROSS wuerde ein Sprachprogramm buchstabieren
    NOM=('KAFFEE','MINUTEN','GELD','MENSCHEN')
    sp=re.sub(r'[A-Z]{2,}',lambda m:m[0] if m[0]=='BX' else m[0].capitalize() if m[0] in NOM+('HA',) or m.start()==0 or sp[:m.start()].rstrip()[-1:] in '.!?' else m[0].lower(),sp)
    n=[]
    for a,b in notiz:
        if roh_sp.startswith(a) or t.startswith(a): n.append(b); benutzt.add(a); break
    if s=='ilad': n.insert(0,'dunkle Ila: kalt, stolz')
    n+=[('kurze Pause' if r.lower()=='pause' else 'Regie: '+r) for r in regie]
    if gross: n.append('laut oder stark betont: '+umlaut.satz(' '.join(gross)).lower())
    if p=='gedanke' and not n: n.append('nach innen gesprochen, leise')
    z.append(dict(pk=pk,v=v,t=t,sp=umlaut.satz(sp).replace('BX-41','BX einundvierzig').replace('212.','Zweihundertzwölfte').replace('1313','dreizehn-dreizehn'),art=art,n='; '.join(n)))
# doppelte Saetze einmal, dann die Frauenfassung
seen={};e=[]
for x in z:
    if x['t'] in seen: continue
    seen[x['t']]=1; e.append(x)
    if x['v'] in DOPPELT: e.append({**x,'v':DOPPELT[x['v']],'w':1})
ordn=list(ST); e.sort(key=lambda x:(x['pk'],ordn.index(x['v'])))       # stabil
nr={}
for x in e: nr[x['v']]=nr.get(x['v'],0)+1; x['id']=f"{x['v']}_{nr[x['v']]:03d}"; x['datei']=fnv(x['t'])+('_w' if x.get('w') else '_m' if x['v'] in DOPPELT else '')
assert len({x['datei'] for x in e})==len(e)
with open(A+'/zuordnung.csv','w',newline='',encoding='utf-8') as f:
    c=csv.writer(f,delimiter=';'); c.writerow(['id','spieldatei','spieltext','gesprochen','stimmung','art'])
    for x in e: c.writerow([x['id'],x['datei'],x['t'],x['sp'],x['n'],x['art']])
json.dump(e,open('/tmp/liste.json','w'),ensure_ascii=False)
for v in ST:
    l=[x for x in e if x['v']==v]
    if l: open(f'{A}/nur-text/{v}.txt','w',encoding='utf-8-sig',newline='\r\n').write('\n'.join(x['sp'] for x in l)+'\n')
B=[];w=B.append
vz=sum(1 for x in e if x['n'])
PROBE=['Früher durfte man hier stehen','Haltung! Nicht gaffen','Mann mit einer','Ich habe mir einen Namen','HA! Habt ihr das gesehen','Nicht der hier.','Ich habe durchgeschlafen','Neuer Befehlsgeber','Lichtschwert! Waffe weg','Jede Nacht','Hier hat jeder','Meine Tochter hat genau','Nein. Heute nicht.','Frische Ware!','Bitte nicht hier. Hier']
pr=[]
for a in PROBE:
    t=[x for x in e if x['sp'].startswith(a) and not x['v'] in [y['v'] for y in pr]]
    if t: pr.append(t[0])
pr=pr[:12]; prt='='*90+'\nPROBE: diese 12 zuerst (sie stehen weiter unten noch einmal, gleicher Name)\n'+'='*90+'\n'+'\n'.join(f"{x['id']} | {x['sp']}\n      >> STIMME: {ST[x['v']][1]}\n      >> STIMMUNG: {x['n'] or ST[x['v']][2]}" for x in pr)+'\n'
print('Probe',len(pr))
w(open(H+'/kopf.txt',encoding='utf-8').read().replace('$N',str(len(e))).replace('$V',str(len(nr))).replace('$PROBE',prt))
for p,ti in PAK.items(): w(f"   Teil {p}  {sum(x['pk']==p for x in e):4d} Sätze  {ti}")
w('\n\n'+'='*90+'\nDIE STIMMEN (Beschreibung zum Eintippen, in Klammern die Zahl der Sätze)\n'+'='*90+'\n')
for v,(a,b,c) in ST.items():
    if v in nr: w(f"{v}  ({nr[v]})  {a}\n   Stimme:  {b}\n   Grundstimmung:  {c}\n")
for p,ti in PAK.items():
    w('\n'+'='*90+f'\nTEIL {p}: {ti}\n'+'='*90)
    for v in ST:
        l=[x for x in e if x['pk']==p and x['v']==v]
        if not l: continue
        w(f"\n--- {v}: {ST[v][0]} | Grundstimmung: {ST[v][2]} ---\n")
        for x in l: w(f"{x['id']} | {x['sp']}" + (f"\n      >> STIMMUNG: {x['n']}" if x['n'] else ''))
open(A+'/Stimmen-Runde-1.txt','w',encoding='utf-8-sig',newline='\r\n').write('\n'.join(B)+'\n')
from collections import Counter
print(len(e),'Saetze',len(nr),'Stimmen, mit Notiz',vz,Counter(x['pk'] for x in e),'weg',Counter(b for a,b in weg))
print(nr); print('Notizen ohne Satz:',[a for a,b in notiz if a not in benutzt]); print('Zeichen',sum(len(x['sp']) for x in e))
