# Runde 3 (v2.74b): EINE Liste mit allem, was noch einzusprechen ist, je Stimme ein Ordner.
# python3 liste3.py grussworte.txt gedanken_dazu.txt Ordner-mit-vorhandenen-mp3 Noch-aufnehmen-Ordner Ausgabe-Ordner
# Ergebnis: zuordnung3.csv und bloecke3.csv (hier, fuer schneiden.py und einpacken.py) und Textdateien ROLLE_K01 (kurze Saetze), ROLLE_D01 (Gedanken), ROLLE_A01 (was die Frau vom Mann uebernimmt).
import csv,glob,os,re,shutil,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from besetzung import ST
import umlaut
PAUSE='[pause 2s]'; umlaut.AUS.update({'vael':'vael','massen':'massen','schiess':'schieß','ueberleg':'überleg','waehl':'wähl'})
NEU={'INQUISITORIN':('Die Zweite Schwester (Trilla) und andere Inquisitorinnen','Frau um 30, tief, kühl, überlegen. NEUE STIMME: bitte ein eigenes Stimmpaket nehmen, nicht Ila und nicht die Bürgerin','ruhig, spöttisch, nie laut'),
'SITH-F':('Sith-Frauen und Kultistinnen','Frau um 35, rau, dunkel. NEUE STIMME: bitte ein eigenes Stimmpaket nehmen','lauernd, stolz'),
'PURGE-2':('Purge Trooper','WICHTIG: dieselbe Stimme wie PURGE-1 nehmen, es gibt nur eine Purge-Stimme','kalt, tödlich ruhig')}
def fnv(t):
    h=0x811c9dc5
    for b in t.encode('latin-1')[:90]: h=((h^b)*0x01000193)&0xffffffff
    return '%08x'%h
def sprich(t): return umlaut.satz(re.sub(r'^[. ]+','',re.sub(r'\s+',' ',re.sub(r'\([^()]*\)',' ',t)).strip()))
rolle={}
for v in list(ST)+list(NEU): rolle.setdefault(v.lower().replace('-',''),v)
rolle['purge']='PURGE-1'
vorhanden={f[:-4] for f in os.listdir(sys.argv[3])}
Z=[]; da=set()
def dazu(v,roh,stimmung,art,k):
    s=f"{fnv(roh)}_{'purge' if v.startswith('PURGE') else v.lower().replace('-','')}"; g=sprich(roh)
    if s in vorhanden or s in da or not re.search('[A-Za-z]',g): return
    da.add(s); Z.append((v,k,s,roh,g,stimmung,art))
WANN={'gruss':'Begrüßung','abschied':'Abschied','ware':'zeigt seine Ware','karte':'Sternkarte','navi':'Kurs gesetzt'}
ZU={'alle':'','jedi':'zu einem Jedi','sith':'zu einem Sith, mit Respekt','inquisitor':'zu einem Inquisitor','imperium':'zu einem Imperialen','klon':'zu einem Klon','rebell':'zu einem Rebellen','jaeger':'zu einem Kopfgeldjäger','syndikat':'zu einem vom Syndikat','exil':'zu einem Jedi im Exil','separatist':'zu einem Separatisten','dunkel':'zu jemand Dunklem','hell':'zu jemand Gutem','orden':'zu einem Jedi-General'}
for z in open(sys.argv[1],encoding='latin-1'):
    m=re.match(r'kurz (\S+) (\S+) (\S+) \S+ \| (.*)',z)
    if m: dazu(rolle[m[2]],m[4].strip(),', '.join(x for x in (WANN.get(m[1],'Holonetz'),ZU.get(m[3],m[3])) if x),'kurz','K')
WER={'buerger':['BUERGER-M1','BUERGER-F1'],'unterwelt':['GANOVE-1'],'hutten':['GANOVE-1'],'jaeger':['JAEGER-1'],'imperium':['IMP-1'],'truppe':['REBELL-2'],'rebell':['REBELL-2'],'klon':['KLON'],'klon66':['KLON'],'jedi':['JEDI-M1','JEDI-F'],
'sith':['SITH-1','SITH-F'],'inquisitor':['INQUISITOR-1','INQUISITORIN'],'saeuberer':['PURGE-1'],'crew:ilad':['ILA']}
for z in open(sys.argv[2],encoding='latin-1'):
    m=re.match(r'gedanke (\S+) (\S+) \S+ \| (.*)',z)
    if m:
        for v in WER.get(m[2]) or [m[2][5:].upper()]: dazu(v,m[3].strip(),{'auge':'erschrickt über deine Augen','fratze':'erschrickt über dein Gesicht','klinge':'sieht deine Klinge'}.get(m[1],''),'Gedanke','D')
for r in csv.DictReader(open(H+'/zuordnung.csv',encoding='utf-8'),delimiter=';'): # die Frauen sagen dasselbe wie die Maenner
    v={'INQUISITOR-1':'INQUISITORIN','SITH-1':'SITH-F'}.get(r['id'].rsplit('_',1)[0])
    if v and '_x-' not in r['spieldatei']: dazu(v,r['spieltext'],r['stimmung'],r['art'],'D' if r['art']=='Gedanke' else 'A')
A=sys.argv[5]; shutil.rmtree(A,ignore_errors=True); os.makedirs(A)
def schreib(n,t): os.makedirs(os.path.dirname(f'{A}/{n}'),exist_ok=True); open(f'{A}/{n}','w',encoding='utf-8-sig',newline='\r\n').write(t)
alt={}
for p in sorted(glob.glob(sys.argv[4]+'/**/*.txt',recursive=True)): alt.setdefault(os.path.basename(p).split('_')[0],[]).append(p)
zu=[]; bl=[]; ueb=[]; alles=[]; summe=0
NEUE=[v for v in rolle.values() if any(z[0]==v for z in Z) or v in alt]; NEUE=list(dict.fromkeys(NEUE+[v for v in alt if v not in NEUE]))
for v in NEUE:
    n=3000; d=NEU.get(v) or ST[v]; notiz=[]; namen=[]; zahl=0
    for k in 'KAD':
        L=[z for z in Z if z[0]==v and z[1]==k]; m=max(1,-(-len(L)//15))
        for i in range(m if L else 0):
            t=L[len(L)*i//m:len(L)*(i+1)//m]; b=f'{v}_{k}{i+1:02d}'; namen.append(b); zahl+=len(t)
            schreib(f'Texte/{v}/{b}.txt',f'\n{PAUSE}\n'.join(z[4] for z in t)+'\n'); notiz.append(f"{b}   {dict(K='kurze Sätze',A='Sätze im Gespräch',D='Gedanken, nach innen gesprochen, leise')[k]}")
            for j,z in enumerate(t,1):
                n+=1; bl.append((b,j,f'{v}_{n}',z[4])); zu.append((f'{v}_{n}',z[2],z[3],z[4],z[5],z[6])); notiz.append(f'   {j:2}. {z[4]}'+(f'   [{z[5]}]' if z[5] else ''))
    for p in alt.get(v,[]):
        b=os.path.basename(p)[:-4]; t=open(p,encoding='utf-8-sig').read(); saetze=[x.strip() for x in t.split(PAUSE)]; os.makedirs(f'{A}/Texte/{v}',exist_ok=True); shutil.copy(p,f'{A}/Texte/{v}/'); namen.append(b); zahl+=len(saetze)
        notiz.append(f'{b}   fehlt noch von der ersten Liste'); notiz+=[f'   {j:2}. {x}' for j,x in enumerate(saetze,1)]
    summe+=zahl; ueb.append((v,zahl,len(namen))); alles.append(f"{'='*80}\n{v}   {d[0]}\n   Stimme: {d[1]}\n   Grundstimmung: {d[2]}\n   {zahl} Sätze in {len(namen)} Dateien\n{'='*80}\n"+'\n'.join(notiz))
schreib('LISTE - alles was einzusprechen ist.txt',f'''ALLES, WAS NOCH EINZUSPRECHEN IST
{summe} Sätze, {sum(u[2] for u in ueb)} Dateien, {len(ueb)} Stimmen

SO GEHT ES
1. Im Ordner "Texte" hat jede Stimme ihren eigenen Ordner. Nimm für jede Stimme immer dasselbe Stimmpaket wie bisher.
2. Text einer Datei in VoiceStudio einfügen und erzeugen. [pause 2s] stehen lassen, daran schneide ich die Sätze.
3. Die Aufnahme so nennen wie die Textdatei, zum Beispiel ILA_K01.
4. Trocken aufnehmen, ohne Hall und ohne Helm. Die Klänge mache ich.
In eckigen Klammern hinter den Sätzen steht unten, wann er fällt. Das nicht mit vorlesen.

AM MEISTEN BRINGT ZUERST
ILA_K01, KLON_K01, IMP-1_K01, OFFIZIER_K01, DROIDE-P (Holonetz), BUERGER-F1_K01, dann BUERGER-M1 und HAENDLER.

ÜBERBLICK
'''+'\n'.join(f'   {v:14} {a:4} Sätze in {b} Dateien' for v,a,b in ueb)+'\n\n'+'\n\n'.join(alles)+'\n')
for f,k,r in (('zuordnung3.csv','id;spieldatei;spieltext;gesprochen;stimmung;art',zu),('bloecke3.csv','block;nr;id;text',bl)):
    with open(f'{H}/{f}','w',encoding='utf-8',newline='') as o: w=csv.writer(o,delimiter=';'); w.writerow(k.split(';')); w.writerows(r)
print(summe,'Saetze',len(bl),'neu',len(ueb),'Stimmen'); print('unsichere Umlaute:',{k:v[0] for k,v in sorted(umlaut.offen.items())})
