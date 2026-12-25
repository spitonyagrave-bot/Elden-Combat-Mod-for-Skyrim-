# Runde 2: Dialogbox-Texte von Ila und der Crew als Bloecke fuer VoiceStudio.
# python3 runde2.py Ausgabe-Ordner dialoge.txt dialoge_dienste.txt [weitere dialoge_*.txt]      dialoge.txt = Joels installierte lose Datei
# Ergebnis: zuordnung2.csv und bloecke2.csv (hier, fuer schneiden.py und einpacken.py) und die Textdateien im Ausgabe-Ordner.
# Bloecke heissen ROLLE_R01 (ohne Spoiler) und ROLLE_X01 (Spoiler), IDs ab 2001, damit nichts mit Runde 1 zusammenstoesst.
import csv,os,re,sys
from collections import OrderedDict
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from dialoge import seiten,varianten
import umlaut
from besetzung import ST
PAUSE='[pause 2s]'; SAETZE=10; ZEICHEN=1300
umlaut.AUS.update({'vael':'vael'})
ROLLE={'ILA':r'schueler(_(versteck|schiff|verrat|licht|kampf|kniet))?|ila(_(schiff|abschied|demut|(fordert|nach|verloren)[123]))?|figur (j_ila|i_ila2?)|ns_opfer_ila',
'BX':r'crew_bx(_\w+)?|figur c_bx|ns_opfer_bx','JAREK':r'crew_jarek(_\w+)?|figur c_jarek|ns_opfer_jarek','SCHUSS':r'crew_schuss(_\w+)?|figur c_schuss|ns_opfer_schuss','ZAMBA':r'crew_zamba(_\w+)?|figur c_zamba|ns_opfer_zamba',
'NIMA':r'crew_nima(_\w+)?|figur l_nima|ns_opfer_nima','MEISTER':r'crew_meister(_\w+)?|meister_erst|ns_opfer_meister'}   # figur el_schuss ist ein anderer Klon, lehrer_* und funk_crew_* sind andere Leute
SP_D=re.compile(r'figur .*|ns_opfer_.*|meister_erst|.*_(weg|aus|fort|verrat|licht|kniet|kampf|abschied|demut|(fordert|nach|verloren)\d)')
SP_K=re.compile(r'[kgrm]\d+[a-z]?|story|band\d+|nach\d[a-z]?|demut|(laune|falsch)\d')           # Vorgeschichten und Wendungen
def fnv(t):
    h=0x811c9dc5
    for b in t.encode('latin-1')[:90]: h=((h^b)*0x01000193)&0xffffffff
    return '%08x'%h
def sprich(t):
    t=re.sub(r'\([^()]*\)',' ',t); t=re.sub(r"\s+",' ',t).strip(); t=re.sub(r'^[. ]+','',t); return umlaut.satz(t) if re.search('[A-Za-z]',t) else ''
runde1={r['spieldatei'].split('_')[0] for r in csv.DictReader(open(H+'/zuordnung.csv',encoding='utf-8'),delimiter=';')}
wer=lambda d: next((r for r,m in ROLLE.items() if re.fullmatch(m,d)),None)
alle=[(s,wer(s['d']),' '.join(st)) for s in seiten(sys.argv[2:]) for st in varianten(s)]
# Ein Schluessel gehoert im Spiel zu genau EINER Aufnahme. Gleicher Text aus dem Mund verschiedener Leute (oder gleiche erste 90 Zeichen, anderer Schluss) bleibt darum stumm.
sager={}; ganz={}
for s,v,t in alle: sager.setdefault(fnv(t),set()).add(v); ganz.setdefault(fnv(t),set()).add(sprich(t) if v else t)
E=OrderedDict(); stumm=0; schon=0; geteilt=set()
for s,v,roh in alle:
    if not v: continue
    g=sprich(roh); k=fnv(roh)
    if not g: stumm+=1; continue
    if k in runde1: schon+=1; continue
    if len(sager[k])>1 or len(ganz[k])>1: geteilt.add(roh); continue
    spoiler=bool(SP_D.fullmatch(s['d']) or SP_K.fullmatch(s['k']))
    e=E.setdefault((v,g),dict(v=v,g=g,k=OrderedDict(),regie=re.findall(r'\(([^()]*)\)',roh),x=spoiler)); e['k'][k]=roh; e['x']&=spoiler
A=sys.argv[1]; ORD={False:'1 Ohne Spoiler',True:'2 SPOILER Geschichten und Missionen'}
def schreib(n,t):
    p=f'{A}/{n}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8-sig',newline='\r\n').write(t)
zu=[]; bl=[]; ueb=[]
for v in ROLLE:
    n=2000; zeile=[]
    for x in (False,True):
        L=[e for e in E.values() if e['v']==v and e['x']==x]; teile=[[]]
        for e in L:
            if teile[-1] and (len(teile[-1])>=SAETZE or sum(len(q['g']) for q in teile[-1])+len(e['g'])>ZEICHEN): teile.append([])
            teile[-1].append(e)
        notiz=[]
        for i,t in enumerate([t for t in teile if t],1):
            b=f"{v}_{'X' if x else 'R'}{i:02d}"; schreib(f'{ORD[x]}/{v}/{b}.txt',f'\n{PAUSE}\n'.join(e['g'] for e in t)+'\n'); notiz.append(b)
            for j,e in enumerate(t,1):
                n+=1; d=f'{v}_{n}'; bl.append((b,j,d,e['g'])); r=' / '.join(umlaut.satz(q) for q in e['regie'] if '$' not in q); notiz.append(f'   {j:2}. {e["g"]}'+(f'\n       >> {r}' if r else ''))
                zu.append((d,','.join(e['k']),' || '.join(e['k'].values()),e['g'],r,'Dialogbox'))
        if notiz: schreib(f'{ORD[x]}/{v}/Regie {v} (nur zum Nachlesen).txt','\n'.join(notiz)+'\n')
        zeile.append((len(L),sum(map(bool,teile))))
    a=ST[v]; ueb.append(f"{v}   {a[0]}\n   Stimme: {a[1]}\n   Grundstimmung: {a[2]}\n   Ohne Spoiler: {zeile[0][0]} Texte in {zeile[0][1]} Dateien.  Spoiler: {zeile[1][0]} Texte in {zeile[1][1]} Dateien.")
for f,k,r in (('zuordnung2.csv','id;spieldatei;spieltext;gesprochen;stimmung;art',zu),('bloecke2.csv','block;nr;id;text',bl)):
    with open(f'{H}/{f}','w',encoding='utf-8',newline='') as o: w=csv.writer(o,delimiter=';'); w.writerow(k.split(';')); w.writerows(r)
schreib('UEBERSICHT.txt','DIALOGBOX: ILA UND DIE CREW\n\n'+'\n\n'.join(ueb)+'\n')
print('\n'.join(ueb)); print(len(zu),'Texte,',len({b[0] for b in bl}),'Bloecke,',sum(len(b[3]) for b in bl),'Zeichen; ohne Sprache',stumm,'; schon in Runde 1',schon,'; mehrere Schluessel:',sum(len(e['k'])>1 for e in E.values()))
print('geteilt, bleibt stumm:',*sorted(geteilt),sep='\n   ')
print('unsichere Umlaute:',{k:v for k,v in sorted(umlaut.offen.items())})
