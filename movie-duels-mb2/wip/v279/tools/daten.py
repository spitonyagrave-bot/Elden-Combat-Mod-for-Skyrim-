# v2.77: Holonetz in vier Bereiche, neue Teile, Lohn. daten.py ALT(openworld) NEU
import sys,os,re,shutil
A,N=sys.argv[1:3]; W=os.path.dirname(os.path.abspath(__file__))+'/..'
def lies(f): return open(f'{A}/{f}',encoding='latin-1').read()
def schreib(f,s): open(f'{N}/{f}','w',encoding='latin-1',newline='\n').write(s)
P='einfuegen holo_droide start '
def knoten(s,k,zeilen): # ersetzt die Seite k im Holonetz
    z=s.split('\n'); i=[n for n,x in enumerate(z) if x.strip()==f'{P}knoten {k}']; assert len(i)==1,(k,len(i)); i=i[0]; j=i+1
    while j<len(z) and z[j].startswith(P) and not z[j].startswith(P+'knoten'): j+=1
    return '\n'.join(z[:i]+[f'{P}knoten {k}']+[P+x for x in zeilen]+z[j:])
def seite(s,k):
    z=s.split('\n'); i=z.index(f'{P}knoten {k}'); j=i+1
    while j<len(z) and z[j].startswith(P) and not z[j].startswith(P+'knoten'): j+=1
    return [x[len(P):] for x in z[i+1:j]]
s=lies('dialoge_dienste.txt')
# ---- Startseite: oben, was gerade ansteht, darunter immer dieselben fuenf Bereiche
i=s.index('ersetzen holo_droide start\n'); j=s.index(P+'knoten uegabe',i)
alt=s[i:j]
start='''ersetzen holo_droide start
text $holostand
antwort ende | [Landen: $rb_ziel] | braucht reise landen; flug landen
antwort ende | [Zur Faehre, noch $rb_rest Sekunden] | braucht reise faehre; flug faehre
antwort ende | [Shuttle nach Nur] Einsteigen und abfliegen | braucht festung wartet; festung jetzt
antwort ende | [Shuttle wegschicken] | braucht festung wartet; festung bleiben
antwort m_mission | [Laufende Mission] Abschnitt neu, von vorn | braucht mission laeuft
antwort ende | [Duell aufgeben] | braucht dienst duell; dienst aufgeben
antwort m_gefangener | [Gefangener: $gef_name] | braucht gefangener da
antwort uegabe | [Etwas in dir] | braucht uebung gabe
antwort schuelerruf | [Ila rufen] | braucht wert schueler 1; braucht nicht aera klonkriege; schueler rufen
antwort m_raus | [Aussteigen] Wohin geht es? | braucht karte yt2000e
antwort auftraege | [Auftraege] $weg_haupt
antwort m_funk | [Funk] Anrufe und Nachrichten
antwort m_reise | [Reisen] Schiff, Staedte, Hauptquartiere
antwort dienst | [Mein Leben] Rang, Dienst, Sitz, Crew
antwort m_optionen | [Optionen] Charakter, Laeden hier, Warten, Einrichten
antwort ende | Schliessen.'''.split('\n')
s=s[:i]+start[0]+'\n'+'\n'.join(P+x for x in start[1:])+'\n'+s[j:]
# ---- Auftraege: das Buch zuerst, dann was heute im Dienst ansteht
a=[x for x in seite(s,'auftraege')]
behalten=[x for x in a if any(w in x for w in ('[Einsatz]','[Tagespunkt]','[Zu Protokoll]','[Senat]','[Razzia]','[Krieg]'))]; assert len(behalten)==6
s=knoten(s,'auftraege',['text $leitfaden',
 'antwort ende | [Hauptauftrag] $weg_haupt | braucht weg haupt; weg haupt',
 'antwort ende | [Auftragsbuch] Alles auf einen Blick: Ort, Bild, Bedingung, Lohn (Taste J) | weg buch']+behalten+[
 'antwort m_auftrag | [Unterwegs] Syndikate, Schmuggel, Spuren, Graeber, Basen',
 'antwort wegfraktionen | [Fraktionen] Wer nimmt mich auf, und wie komme ich hin?',
 'antwort start | Zurueck.'])
# ---- Reisen
r=seite(s,'m_reise'); s=knoten(s,'m_reise',['text Wohin?',
 'antwort ende | [Sternkarte] Alle Welten (Taste M) | weg karte',
 'antwort ende | [Hauptauftrag] $weg_haupt | braucht weg haupt; weg haupt',
 'antwort ende | Zurueck nach $weg_zuletzt | braucht karte yt2000e; braucht weg zuletzt; weg zuletzt']+[x for x in r if x.startswith('antwort')])
s+='''
# v2.77 (Joel 29.12.): vom Schiff aus in die Welt, und alles unter Optionen, was keine Mission und keine Reise ist
'''+'\n'.join(P+x for x in '''knoten m_raus
text Die Rampe geht auf. Wohin?
antwort ende | [Hauptauftrag] $weg_haupt | braucht weg haupt; weg haupt
antwort ende | [Sternkarte] Selbst waehlen | weg karte
antwort ende | [Zurueck] $weg_zuletzt | braucht weg zuletzt; weg zuletzt
antwort sitz | [Mein Sitz] $dn_sitz | braucht dienst sitzweg
antwort ende | [Stadt] Coruscant Heights | weg stadt spice
antwort ende | [Stadt] Nar Shaddaa | weg stadt ow_narshaddaa
antwort ende | [Unterwelt] Level 1313 | weg stadt ow_1313
antwort ende | [Treiben lassen] Irgendwohin, wo Leute sind | weg treiben
antwort m_reise | Andere Ziele
antwort ende | Noch nicht.
knoten m_optionen
text Was darf es sein?
antwort ende | [Charakter] Kleidung, Ausruestung, Werte | werkbank charakter
antwort charaktere | [Charaktere] Wechseln, sichern, neu anfangen
antwort lahier | [Laeden und Dienste hier]
antwort warten | [Warten]
antwort m_werk | [Einrichten] Szenen, Posen, Garderobe
antwort m_hud | [Anzeige] Wie gross das HUD ist
antwort m_ansicht | [Ansicht] Ego, Schulter, Iron Sight
antwort m_flug | [Flug] Ereignisse unterwegs, ja oder nein
antwort m_klinik | [Krankenstation] Wo du aufwachst
antwort ende | [Meldungen] Alles, was am Rand stand, dazu Ruf und Gegenstaende | questlog 4
antwort farben | [Farben] Was sie bei den Auftraegen heissen
antwort start | Zurueck.'''.split('\n'))+'\n'
# was umgezogen ist, geht auch dorthin zurueck
def zurueck(k,von,nach):
    global s
    z=seite(s,k); n=[re.sub(r'^antwort '+von+r' \| Zurueck\.',f'antwort {nach} | Zurueck.',x) for x in z]; assert n!=z,k; s=knoten(s,k,n)
for k in ('lahier','warten','charaktere'): zurueck(k,'start','m_optionen')
for k in ('m_hud','m_ansicht','m_flug','m_klinik'): zurueck(k,'m_werk','m_optionen')
zurueck('farben','auftraege','m_optionen')
m=[x for x in seite(s,'m_werk') if not re.match(r'antwort (m_ansicht|m_hud|m_flug|m_klinik) ',x)]; s=knoten(s,'m_werk',[x.replace('antwort start | Zurueck.','antwort m_optionen | Zurueck.') for x in m])
d=seite(s,'dienst'); s=knoten(s,'dienst',d[:-1]+['antwort crewspur | [Crew] Wer koennte noch mitfliegen?','antwort start | Zurueck.'] if d[-1].startswith('antwort start') else [x for x in d if x][:-1]+['antwort crewspur | [Crew] Wer koennte noch mitfliegen?','antwort start | Zurueck.'])
# Shuttle: nichts fliegt mehr von selbst
s=s.replace('Nach Einsaetzen holt mich das Shuttle nach Nur: AN','Nach Einsaetzen wartet ein Shuttle nach Nur: AN').replace('Nach Einsaetzen holt mich das Shuttle nach Nur: AUS','Nach Einsaetzen wartet ein Shuttle nach Nur: AUS')
schreib('dialoge_dienste.txt',s)
# ---- Teile und Lohn
w=lies('werkbank.txt'); schreib('werkbank.txt',w.rstrip('\n')+'\n'+open(W+'/neu/openworld/werkbank.plus').read())
teile=set(re.findall(r'^teil (\S+) (\S+)',w+'\n'+open(W+'/neu/openworld/werkbank.plus').read(),re.M))
l=open(W+'/neu/openworld/lohn.txt').read(); shutil.copy(W+'/neu/openworld/lohn.txt',N)
missionen={x for f in os.listdir(A) if f.startswith('quests') for x in re.findall(r'^quest (\S+)',lies(f),re.M)}
for a,k in re.findall(r'^(?:stueck|lohn \S+) (\S+) (\S+)',l,re.M): assert (a,k) in teile,(a,k)
for t in re.findall(r'^topf \S+ (.*)',l,re.M):
    t=t.split(); assert all((t[i],t[i+1]) in teile for i in range(0,len(t),2)),[x for x in zip(t[::2],t[1::2]) if x not in teile]
for q in re.findall(r'^lohn (\S+)',l,re.M): assert q in missionen,q
kampagne=['rm_'+x for x in re.findall(r'^mission (\S+) \| kampagne',lies('wege.txt'),re.M)]
print('Kampagne ohne eigenes Teil:',[q for q in kampagne if not re.search(rf'^lohn {q} ',l,re.M)])
print('Teile',len(teile),'davon mit Eigenheit',len(re.findall(r'^stueck',l,re.M)))
# ---- der Droide sagt auch auf den neuen Seiten etwas (Saetze, die es schon als Aufnahme gibt)
g=lies('grussworte.txt'); neu=''
for ziel,quelle in (('holo_m_optionen','holo_m_werk'),('holo_m_raus','holo_m_reise'),('holo_m_raus','holo_m_flug'),('buch','holo_auftraege'),('buch','holo_wegliste')):
    for x in re.findall(rf'^kurz {quelle} (.*)$',g,re.M): neu+=f'kurz {ziel} {x}\n'
schreib('grussworte.txt',g.rstrip('\n')+'\n# v2.77\n'+neu)
