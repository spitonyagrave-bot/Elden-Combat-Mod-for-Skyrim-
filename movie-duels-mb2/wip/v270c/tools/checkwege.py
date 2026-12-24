# checkwege.py: prueft wege.txt gegen alle Quests, Dialoge und den Code. Aufruf nach mach.sh (/tmp/pk).
import re,glob,os,sys
D='/tmp/pk/openworld/';J='/mnt/project-files/spieldateien/openworld/';C=os.environ.get('CODE','/home/user/work/ow/code/game/')
rd=lambda p:open(p,encoding='latin-1').read(); F=0
def E(*a):
    global F;F+=1;print('FEHLER',*a)
qt=''.join(rd(p)+'\n' for p in glob.glob(D+'quests*.txt'))+rd(J+'quests.txt')
quests={};cur=None
for l in qt.split('\n'):
    l=l.strip()
    if l.startswith('quest '):cur=quests[l.split()[1]]={'ziele':{},'mission':None,'fig':{}}
    elif cur is not None and l.startswith('mission '):cur['mission']=l.split()[1:3]
    elif cur is not None and l.startswith('ziel '):cur['ziele'][int(l.split()[1])]=l
    elif cur is not None and l.startswith('figur '):cur['fig'][l.split()[1]]=l
wort={q['mission'][0]:n for n,q in quests.items() if q['mission']}
wort['sith1']='rm_sith1'
z=[l for l in rd(D+'wege.txt').split('\n') if l and l[0]!='#']
mis={};weg={}
for l in z:
    a,r=l.split(' ',1);t=[x.strip() for x in r.split('|')]
    if a=='mission':
        if t[0] in mis:E('doppelt',t[0])
        mis[t[0]]=t
        if len(t)<4:E('Felder',l)
    if a=='weg':weg[t[0]]=t
for w,t in mis.items():
    if 'rm_'+w not in quests:print('nicht installiert (wird uebergangen):',w)
    elif wort.get(w)!='rm_'+w:E('Wort',w)
    for n in t[3].split(','):
        if n and n not in('weg','-','exil5/imperium') and n not in mis:E('nach?',w,n)
    for r in t[2].split(','):
        if r!='alle' and r not in weg:E('Rolle?',w,r)
    for n in t[3].split(','): # jede Rolle muss auch den Vorgaenger spielen koennen
        if n in mis:
            for r in t[2].split(','):
                if r not in mis[n][2].split(',') and mis[n][2]!='alle':E('Rolle',r,'kann',n,'nicht, braucht es fuer',w)
def kreis(w,s=()):
    if w in s:E('Kreis',s);return
    for n in mis[w][3].split(','):
        if n in mis:kreis(n,s+(w,))
for w in mis:kreis(w)
for w in sorted(wort):
    if w not in mis and not re.search(r'(\d+|boss)$',w):print('ohne Platz in wege.txt (bleibt offen):',w)
for r,t in weg.items():
    if t[3]!='-':
        if t[3] not in quests:E('Einstieg',r,t[3])
        for s in t[4].split(','):
            if int(s) and int(s) not in quests[t[3]]['ziele']:E('Startziel',r,s)
karten=set(re.findall(r'"([A-Za-z0-9_/()\-]+)"',rd(C+'g_openworld_galaxis_daten.inc')))|set(x[:-4] for x in os.listdir(D))
for n,q in quests.items():
    if n.startswith('weg_'):
        for f,l in q['fig'].items():
            if l.split()[3] not in karten:E('Karte',n,l)
        for l in q['ziele'].values():
            t=l.split('|')[0].split()
            if t[2] in('rede','kampf') and t[3] not in q['fig']:E('Figur',n,l)
# jedes Missionswort in Daten und Code
dt=''.join(rd(p)+'\n' for p in glob.glob(D+'*.txt'))+rd(J+'dialoge.txt')
for w in set(re.findall(r'[;|]\s*(?:schueler )?mission ([a-z0-9]+)',dt)):
    if w not in wort and w not in mis and w not in('abschnitt','neu','weiter','abbruch'):E('Missionswort',w)
ct=''.join(rd(p) for p in glob.glob(C+'g_openworld*'))
for w in set(re.findall(r'ow_mission ([a-z0-9]+)',ct)):
    if w not in wort:print('Code nennt:',w)
print('Missionen gesamt',len(wort),'(Grenze 512), in wege.txt',len(mis),'Quests',len(quests),'(Grenze 384)')
print('WEGE',F,'Fehler');sys.exit(F>0)
