# v2.74b: daten.py QUELLE(openworld v2.74) ZIEL(openworld).  gedanken.txt + texte/gedanken_dazu.txt, neu grussworte.txt aus texte/kurz.txt und texte/holo.txt
import os,re,sys
Q,Z=sys.argv[1:3]; os.makedirs(Z,exist_ok=True); T=os.path.dirname(os.path.abspath(__file__))+'/../texte/'
rd=lambda p: open(p,encoding='latin-1',newline='').read().replace('\r\n','\n')
def wr(n,t): t.encode('ascii'); open(f'{Z}/{n}','w',encoding='latin-1',newline='\n').write(t)
dazu=rd(T+'gedanken_dazu.txt'); alt=rd(Q+'/gedanken.txt'); wr('gedanken.txt',alt.rstrip('\n')+'\n'+dazu)
da={z.split('|',1)[1].strip() for z in alt.split('\n') if z.startswith('gedanke ')}; neu=[z.split('|',1)[1].strip() for z in dazu.split('\n') if z.startswith('gedanke ')]
assert len(set(neu))==len(neu); assert all(len(t)<=105 for t in neu),[t for t in neu if len(t)>105]
ROLLEN='alle klinge jedi exil sith inquisitor imperium klon rebell separatist syndikat jaeger hell dunkel neutral orden'.split()
K={'g':'gruss','a':'abschied','w':'ware'}; w=''; E=[]
for z in rd(T+'kurz.txt').split('\n'):
    if z.startswith('@'): w=z[1:]; continue
    if z: a,r,t=z.split(' ',2); assert r in ROLLEN,r; E.append((K[a],w,r,t))
knoten=set(re.findall(r'^(?:einfuegen holo_droide \S+ antwort|seite|knoten) (\S+)',rd(Q+'/dialoge_dienste.txt'),re.M))
for z in rd(T+'holo.txt').split('\n'):
    if z: a,t=z.split(' ',1); k='' if a in('karte','navi') else 'holo_'; E.append((k+a,'droidep','alle',t)); (print('Holonetz-Seite unbekannt?',a) if k and a not in knoten|{'auf','zu'} else 0)
assert len({(e[1],e[3]) for e in E})==len(E); assert all(len(e[3])<=95 and '|' not in e[3] for e in E)
wer={e[1] for e in E}; assert all(any(e[1]==x and e[0]==a and e[2]=='alle' for e in E) for x in wer for a in('gruss','abschied'))
wr('grussworte.txt','''# v2.74b Kurze Saetze: Begruessung, Abschied, Ware, Holonetz, Sternkarte (Joel 29.12.2026). Keine Umlaute.
#   kurz ANLASS SPRECHER ROLLE AERA | Text
#   ANLASS gruss abschied ware holo_auf holo_zu holo_SEITE karte navi    SPRECHER wie in den Namen der Aufnahmen (sound/ow_stimme/t/KEY_SPRECHER.mp3)
#   ROLLE was der Spieler ist: alle oder ein Wort von "anrede". Vertonte Saetze nicht umschreiben, sonst passt die Aufnahme nicht mehr.
'''+''.join(f'kurz {a} {x} {r} alle | {t}\n' for a,x,r,t in E))
print(len(neu),'Gedanken dazu,',len(E),'kurze Saetze,',len(wer),'Sprecher')
