# v2.80 "Missionen": daten.py ALT(openworld) NEU. Haengt die Druck-Einsaetze an die Quests, Rishi-Station, neue Szenen und Gespraeche
import sys,re,os,glob
A,N=sys.argv[1:3]; W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/quelle'
L=lambda f:open(f,encoding='latin-1').read()
def S(name,t):
    t.encode('ascii' if name in('druck.txt',) else 'latin-1'); open(f'{N}/{name}','w',encoding='latin-1').write(t)
Q={os.path.basename(f):L(f).split('\n') for f in glob.glob(f'{A}/quests_*.txt')}
def block(q):
    for f,z in Q.items():
        if f'quest rm_{q}' in z:
            a=z.index(f'quest rm_{q}'); b=a+1
            while b<len(z) and not z[b].startswith('quest '): b+=1
            return f,a,b
    raise SystemExit('Quest fehlt: '+q)
def aendern(q,fn):
    f,a,b=block(q); neu=[fn(x) for x in Q[f][a:b]]; Q[f][a:b]=[y for x in neu if x is not None for y in (x if isinstance(x,list) else [x])]
def ersetze(q,alt,neu,muss=True):
    f,a,b=block(q); t='\n'.join(Q[f][a:b])
    if muss and alt not in t: raise SystemExit(f'{q}: nicht gefunden: {alt}')
    Q[f][a:b]=t.replace(alt,neu).split('\n')
def zieltext(q,n,text):
    ok=[]
    def g(x):
        if re.match(rf'ziel {n} ',x): ok.append(1); return x.split('|')[0]+'| '+text
        return x
    aendern(q,g)
    if not ok: raise SystemExit(f'{q}: ziel {n} fehlt')
def einsatzweg(q,n):  # nimmt einsatz/station N weg, gibt (Typen, Seite, Schlussszene)
    r=['','','']
    def g(x):
        if x.startswith(f'einsatz {n} '): p=x.split(); r[0]=p[3].replace('|',','); r[1]=p[4]; return None
        if x.startswith(f'station {n} '):
            if x.startswith(f'station {n} ziel') and '@' in x: r[2]=x.split('@')[1].strip()
            return None
        return x
    aendern(q,g); return r

# ------------------------------------------------------------------ Elite Squad
ersetze('elite1','ISF','duel_rishi2')
def e1(x):
    if x.startswith('szene 1 '): return 'szene 1 sz_elite1_start duel_rishi2'
    if x.startswith('szene 4 '): return 'szene 4 sz_elite1_nacht duel_rishi2'
    if x.startswith('figur el_halt '): return None
    if x.startswith('figur el_zwo '): return 'figur el_zwo5 bb_shadowclone|stormtrooper duel_rishi2 wache keine ab 4 bis 4 einzig heisst ES-02, Zwo'
    if x.startswith('figur el_halt1b '): return 'figur el_halt1c md_clo2_jt|md_clo1_jt|md_clo4_rt duel_rishi2 wache keine ab 2 bis 2 einzig heisst Sergeant Halt'
    if x.startswith('ziel 1 '): return 'ziel 1 text | Rishi-Mond: Droiden halten die alte Station. Nehmt sie ihnen ab.'
    if x.startswith('ziel 2 '): return 'ziel 2 rede el_halt1c | Die Station ist still. Halt will dich sprechen.'
    if x.startswith('ziel 3 '): return 'ziel 3 text | Die Droiden docken an. Haltet die Station bis zum Entsatz.'
    if x.startswith('ziel 4 '): return 'ziel 4 text | Eure Station.'
    return x
einsatzweg('elite1',2); aendern('elite1',e1)
ersetze('elite1','Du hast geschossen. Die Waffe war leer. Halt hat dein Ergebnis eingetragen: null Sekunden. Er hat dabei nicht gelaechelt.','Du hast durch Zwo hindurch geschossen. Rishi gehoert euch, und Zwo hebt seitdem den linken Arm nicht mehr ganz.')
ersetze('elite1','Du hast die Waffe gesenkt. Halt hat nichts gesagt. Beim Abendessen stand ein zweiter Nachtisch neben deinem Teller.','Du hast die Waffe gesenkt und bist trotzdem hingegangen. Rishi gehoert euch. Beim Abendessen stand ein zweiter Nachtisch neben deinem Teller.')
ersetze('elite1','Du hast gefragt. Halt hat die Frage aufgeschrieben und dir den Zettel gegeben. "Heb ihn auf", hat er gesagt.','Du hast gewartet, und Zwo hat gezaehlt. Rishi gehoert euch. Halt hat "drei" auf einen Zettel geschrieben. "Heb ihn auf", hat er gesagt.')
ersetze('elite2','ISF','duel_rishi2'); ersetze('elite2','szene 4 sz_elite2_keller Taris_RP\n','')
ersetze('elite2','Lager: Der erste echte Einsatz.','Rishi-Station: Der erste Einsatz ausserhalb.'); ersetze('elite2','Lager: Sieben','Rishi-Station: Sieben'); ersetze('elite2','Zurueck ins Lager.','Zurueck zur Rishi-Station.')
zieltext('elite2',4,'Eine zweite Einheit ist im Viertel, und sie raeumt hinter euch auf. Schlagt euch zum Keller durch, dann sprich mit Halt.')
einsatzweg('elite3',2)
def e3(x):
    if x.startswith('szene 1 '): return 'szene 1 sz_elite3_start JKG_ImperialBase'
    if x.startswith('szene 5 '): return 'szene 5 sz_elite3_nacht JKG_ImperialBase'
    if x.startswith('figur el_halt3 '): return None
    if x.startswith('ziel 1 '): return 'ziel 1 text | Hauptquartier: Sicherheitsdroiden schiessen auf vierhundert Klone ohne Ruestung. Brich zur Kleiderkammer durch.'
    if x.startswith('ziel 3 '): return 'ziel 3 rede el_schuss | Jemand hat dich im Visier und schiesst nicht. Folge dem Laserpunkt.'
    return x
aendern('elite3',e3)
ersetze('elite4','ISF','duel_rishi2'); einsatzweg('elite4',2)
def e4(x):
    if x.startswith('figur el_halt4 '): return None
    if x.startswith('figur el_zwo4 '): return 'figur el_zwo4 bb_shadowclone|stormtrooper duel_rishi2 wache keine ab 5 bis 5 einzig heisst ES-02, Zwo'
    if x.startswith('szene 4 '): return None
    if x.startswith('szene 5 '): return 'szene 5 sz_elite4_nacht duel_rishi2'
    if x.startswith('ziel 1 '): return x.replace('Lager: ','Rishi-Station: ')
    if x.startswith('ziel 2 '): return 'ziel 2 text | Halt hat sich in der Station verschanzt, und er kennt jeden von euch. Kommt an seinen Fallen vorbei.'
    if x.startswith('ziel 3 '): return 'ziel 3 text | Die Saeuberer stehen an der Schleuse. Haltet eure Station.'
    if x.startswith('ziel 4 '): return 'ziel 4 text | Es ist still geworden.'
    if x.startswith('figur el_sieben4 '): return x.replace('ab 3 bis 5','ab 5 bis 5').replace('nahe el_halt4','nahe el_zwo4')
    return x
aendern('elite4',e4); ersetze('elite4','ruf imperium +12','ruf imperium +12; item bacta 1',False)
# ------------------------------------------------------------------ Golf, Flotte 2, Rechnung 2
SZ={}
SZ['golf1',1]='sz_golf1_kaan'; einsatzweg('golf1',1); ersetze('golf1','g_kaan','g_ilva')
f,a,b=block('flotte2')
ersetze('flotte2','venator wache keine ab 1 bis 3 einzig heisst Transportmeisterin Lenz','venator wache keine ab 1 bis 2 einzig heisst Transportmeisterin Lenz\nfigur fl_lenzb stofficer|ImpOfficer|md_clo1_jt venator wache keine ab 3 bis 3 einzig heisst Transportmeisterin Lenz')
ersetze('flotte2','ziel 3 rede fl_lenz','ziel 3 rede fl_lenzb'); SZ['flotte2',3]='sz_flotte2_nachher'
ersetze('rechnung2','szene 4 sz_rechnung2_schalter duel_mygeeto\n',''); SZ['rechnung2',4]='sz_rechnung2_schalter'; SZ['elite2',4]='sz_elite2_keller'
T={('impaus',2):'Schiessstand, Schleuse, zurueck. Brokk stoppt die Zeit. Dann sprich mit ihm.',
('sturm1',2):'Rebellen sind im Haus. Schlag dich zu Trupp Kamm durch und haltet Stube neun.',
('sturm3',2):'Hol den Helm aus dem Lager, der vor deinem kam. Die Waechter nehmen es sehr genau.',
('isb1',2):'Jemand loescht drei Faelle, waehrend du liest. Halt ihn auf. Am Ende wartet Archivdroide Neun.',
('isb5',2):'Dein erster Bericht liegt in diesem Haus. Brich zum Tresor durch und komm wieder heraus.',
('flotte1',2):'Der zweite Befehl ist an Bord gekommen, mit Gewehren. Halt die Bruecke, dann sprich mit Pell.',
('flotte2',3):'Haupthangar: Piraten sind an Bord. Wirf sie hinaus, dann sprich mit Transportmeisterin Lenz.',
('flotte3',2):'Komm in den Kartenraum des Admirals. Danach will er mit dir anstossen.',
('flotte4',2):'Es wird auf die Geduld gefeuert. Hol dir die Feuerleitstelle zurueck.',
('moff1',2):'Jemand will deinen Stuhl. Bleib sitzen, notfalls im Stehen. Danach wartet noch ein Bittsteller.',
('scout1',3):'Dreibrunnen wird ueberfallen, und der Funk schweigt. Halt mit Rinde den Brunnen.',
('scout2',2):'Nachts kommt das Schutzgeld. Folge dem Sender, entschaerfe die Brandsaetze, stell den Eintreiber.',
('scout3',2):'Die Hutten schicken alle. Halt die Schule, dann sieh nach, wer da mitgeschossen hat.',
('golf1',1):'Velan Core: Die Station antwortet seit neun Tagen, aber nie auf das, was man sie fragt. Finde Doktor Kaan.',
('golf1',3):'Entscheide, was mit dem Echo geschieht.',
('rechnung2',4):'Mygeeto: Ein Trupp ohne Abzeichen raeumt die Bank. Halt den Tresor, dann geh zum letzten offenen Schalter.',
('rechnung5',2):'Das Archiv loescht sich. Kopier es, bevor der Loeschtrupp fertig ist.',
('meister1',1):'Jedha: Droiden in Pilgerkutten sperren die Gasse. Bring Ordan zur alten Huette.',
('meister2',1):'Telos: Vierzig Verwundete ohne Strom. Finde das Lazarettschiff und Sera Dohl.',
('meister3',1):'Geonosis: Ordan hat eine Einladung. Der alte Hangar ist voller Gastgeber.',
('lebklon2',1):'Kamino: Ein Kommando ohne Nummern sucht Zahl. Finde ihn vor den anderen.',
('lebjedi2',1):'Onderon: Droiden im Palastgarten. Jemand will den Frieden sprengen. Danach hoer Minister Harrad an.',
('lebsith2',1):'Velan Core: Drei Siegel schuetzen das Holocron. Brich sie, bevor die Waechter dich brechen.',
('funke3',4):'Die Treppen sind gesperrt. Halt Ino den Ruecken frei, bis die drei Woerter draussen sind.',
('zeit',1):'Dantooine, das erste Jahr. Kopfgeldjaeger sind auf den Feldern. Hol Lyra heraus.',
('zeit',3):'Tatooine, das vierte Jahr. Volkszaehlung. Jemand hat deine Klingennarbe gesehen.',
('zeit',5):'Dantooine, das zehnte Jahr. Jemand hat vor dir gegraben.',
('dark2',1):'Deine Akte wird umgeschrieben, waehrend du liest. Hol sie dir.',
('jedi2',1):'Kamino: Jemand in Tipoca City verkauft Codes, und die Abholer sind schon da.',
('schuelere1',1):'Ein Horchposten hat Ilas Signal. Vernichte die Baender, bevor die Stimme einen Namen hat.'}
for (q,n),t in T.items(): zieltext(q,n,t)

# ------------------------------------------------------------------ druck.txt
D=L(f'{W}/druck.txt').rstrip('\n').split('\n')
out=[]
for z in D:
    if z.startswith('druck '):
        k=z.split('|')[0].split(); q=k[1][3:]; n=int(k[2])
        if q not in('elite1','elite3','elite4','golf1'):
            r=einsatzweg(q,n)
            if r[2] and (q,n) not in SZ: SZ[q,n]=r[2]
        elif q=='elite3' and n==1: pass
        if (q,n) in SZ: z+=' | '+SZ[q,n]
    out.append(z)

# ------------------------------------------------------------------ Kartelle, Rang 1 bis 5 und 7: sechs Ablaeufe, je Haus eigene Worte
H={ # Leutnant-Name, Typen, drei Saetze (Drohung, Spott, Rueckzug), was gesprengt wird
'hutten':('Grobb','gamorrean,Weequay2,Trandoshan','Jabba zahlt nach Gewicht! Bringt mir den ganzen!','Ho ho ho! So lacht er, wenn wir verlieren! Also schiesst!','Geldtruhe'),
'pykes':('Tol Marek','Trandoshan,human_merc_key,human_merc','Kein Gewuerz, keine Gnade. Steht so auf der Kiste.','Wer hier faellt, geht als Fracht raus. Versichert.','Gewuerzkiste'),
'watch':('Ruk Saxan','md_mando_dw,slk_dw_mando,war_mando','Kein Fremder geht ueber diesen Boden, der ihn nicht bezahlt hat!','Ein Krieger faellt nach vorn! Merkt euch das!','Waffenlager'),
'hondo':('Einauge Pirro','Weequay2,Weequay,human_merc','Nichts Persoenliches! Also, ein bisschen!','Der Kapitaen sagt: Wer den kriegt, bekommt meinen Anteil! Meinen? WER hat das erlaubt?','Beutekiste'),
'gilde':('Sarn Dekko','human_merc_bow,Trandoshan,human_merc','Lebend oder tot. Lebend gibt es mehr. Tot ist es leiser.','Der Naechste, der danebenschiesst, zahlt die Patrone!','Zielcomputer'),
'zyg':('Aufseher Vekk','human_merc_key,Trandoshan,human_merc','Unbeschaedigt! Der bringt auf dem Markt ein Vermoegen!','Wer ihn laufen laesst, traegt morgen selbst die Kette!','Kettenschloss'),
'sonne':('Vigo-Bote Ilan','human_merc_key,assassin_droid,human_merc','Die Sonne sieht alles. Heute sieht sie dich.','Wir verlieren keine Leute. Wir schreiben sie ab.','Datentresor'),
'dawn':('Kess Orla','human_merc_key,human_merc,Trandoshan','Schulden sind wie Schatten. Du stehst in meinem.','Sauber arbeiten! Der Boden war teuer!','Schuldbuch-Tresor'),
'zann':('Brakk der Hammer','Trandoshan,human_merc_key,human_merc','Zann kauft alles. Dich kauft er im Stueck!','Mehr Feuer! Munition ist billiger als Zeit!','Munitionslager'),
'karrde':('Dorn Falk','human_merc_key,human_merc,Trandoshan','Wissen kostet. Zu viel Wissen kostet dich.','Er kennt unsere Wege! Dann nehmt eben neue!','Funkmast')}
def kart(r,x):
    ld,lt,s1,s2,ding=x['h']; Z=x['z']; K=x['k']
    boss=lambda hp,regel,extra='':f'takt boss {hp} tot regel={regel} | Die rechte Hand | {lt} | {ld}{extra}'
    if r==1: return [f'takt sturm 5 alarm | Man hat dich erwartet',f'sag an | {K} | Sie wissen, dass du kommst. {Z} hat alle zusammengerufen.',f'sag mitte | {ld} | {s1}',
      f'takt sprengen 2 | {ding} sprengen | Ladung setzen...',f'sag an | {K} | {ding}, zweimal. Ohne die hat {Z} morgen keine Leute mehr.',
      boss(480,'helfer,wut'),f'sag an | {ld} | {s2}',f'sag ende | {K} | Das war die rechte Hand. Jetzt fehlt noch der Rest von {Z}.']
    if r==2: return ['takt vor 6 hinten | Der Spur nach, bevor sie kalt ist',f'sag an | {K} | {Z} hat Augen in jeder Gasse. Geh schnell, dann sehen sie dich nur einmal.',
      f'takt retten 55 key=kt_bote | Den Boten herausholen | Merchant,human_merc_key,ImpWorker | Bote von {K}',f'sag an | {K} | Mein Bote liegt da vorn. Er weiss, wo {Z} schlaeft. Lass ihn mir nicht sterben.',
      'takt sturm 5 alarm hinten | Sie wollen ihn zurueck',f'sag mitte | {ld} | {s1}']
    if r==3: return ['takt sturm 4 alarm | Der Zoll schiesst zuerst',f'sag an | {ld} | {s1}',
      'takt sprengen 3 beben | Den Frachter lahmlegen | Triebwerk sprengen...',f'sag an | {K} | Drei Ladungen am Antrieb. Wenn der Frachter abhebt, siehst du {Z} nie wieder.',f'sag mitte | {ld} | {s2}',
      'takt flucht 26 beben | Weg vom Treibstoff',f'sag an | {K} | Das Zeug brennt! Lauf, lauf, LAUF!']
    if r==4: return ['takt vor 5 dunkel | Ins Buero, das es nicht gibt',f'sag an | {K} | {Z} hat das Licht abgestellt. Buchhalter kennen ihr Buero im Dunkeln.',
      'takt halten 36 alarm | Die Buecher werden kopiert',f'sag an | {K} | Ich ziehe die Daten. Sechsunddreissig Sekunden. Bleib am Geraet!',f'sag mitte | {ld} | {s1}',
      boss(540,'schild,helfer'),f'sag an | {ld} | {s2}']
    if r==5: return ['takt retten 55 key=kt_laden | Den Haendler herausholen | Merchant,ow_z_kauffrau_f1 | Haendler Bram',f'sag an | {K} | Sie nehmen gerade den Laden auseinander, und {Z} sieht aus dem Fenster zu.',
      'takt sturm 6 alarm | Ordnungshueter ohne Ordnung',f'sag mitte | {ld} | {s1}',
      'takt vor 5 beschuss | Zum Amt',f'sag an | {K} | Sie schiessen vom Dach. {Z} hat Angst vor dir. Gut so. Rote Stellen, weg da!']
    return ['takt vor 6 dunkel hinten | Du bist die Beute',f'sag an | {Z} | Ich habe dich seit gestern im Visier. Lauf ein bisschen. Es soll ja nach etwas aussehen.',
      'takt sturm 5 beschuss | Die Falle schnappt zu',f'sag an | {ld} | {s1}',
      boss(620,'jagd,doppel,dunkel',f' | {lt}'),f'sag an | {ld} | {s2}',f'sag ende | {Z} | Netter Versuch, mich vorzuwarnen. Komm jetzt. Nur wir zwei.']
out+=['','# ============================================================================ Kartelle (erzeugt von daten.py, H und kart)']
nk=0
for h in H:
    for r in(1,2,3,4,5,7):
        q=f'{h}{r}'; f,a,b=block(q); z=Q[f][a:b]
        fig=next(x for x in z if x.startswith(f'figur k_{q} ')); karte=fig.split()[3]; name=fig.split('heisst ')[1]
        kon=next(x for x in z if 'meldet sich' in x).split('|')[1].replace(' meldet sich.','').strip().split(' ',1)
        k=' '.join(kon) if kon[0] not in('Inspektorin','Kapitaenin') else ' '.join(kon)
        ty,seite,sz=einsatzweg(q,1); assert ty,q
        titel=next(x for x in z if x.startswith('titel '))[6:].split(': ',1)[-1]
        kurz=name.replace(' der Weequay','')
        out+=['',f'druck rm_{q} 1 0 {karte} | {titel} | {ty} | {seite} | {sz}']+kart(r,{'h':H[h],'z':kurz,'k':k}); nk+=1
S('druck.txt','\n'.join(out)+'\n')
for f,z in Q.items():
    if '\n'.join(z)!=L(f'{A}/{f}'): S(f,'\n'.join(z))

# ------------------------------------------------------------------ Szenen, Gespraeche
t=L(f'{W}/texte_v280.txt'); sz,di=t.split('#SZENEN\n')[1].split('#DIALOGE\n')
alte=L(f'{A}/szenen.txt').rstrip('\n')
vor='\n'.join(L(f) for f in glob.glob(f'{A}/*.txt') if not f.endswith('szenen.txt')); nach='\n'.join('\n'.join(z) for z in Q.values())+'\n'.join(out)+di+'\n'.join(L(f) for f in glob.glob(f'{A}/*.txt') if not re.search(r'szenen|quests_|dialoge_dienste',f))+L(f'{A}/dialoge_dienste.txt')
weg=[n for n in re.findall(r'^szene (sz_\w+)$',alte,re.M) if re.search(n+r'\b',vor) and not re.search(n+r'\b',nach) and not re.search(n+r'\b',re.sub(r'(?m)^szene '+n+'$','',alte))]
for n in weg: alte,k=re.subn(rf'(?ms)^szene {n}\n.*?^ende\n','',alte+'\n',count=1); alte=alte.rstrip('\n'); assert k==1,n
print('Szenen, die niemand mehr ruft, entfernt:',len(weg))
S('szenen.txt',alte+'\n\n# ================= v2.80 Missionen unter Druck =================\n'+sz)
d=L(f'{A}/dialoge_dienste.txt').rstrip('\n')+'\n\n# ================= v2.80 Missionen unter Druck =================\n'+di
S('dialoge_dienste.txt',d)
# ------------------------------------------------------------------ Rishi-Station
x=L(f'{A}/dienst.txt'); alt='sitz elite | 1 | nachklon | ISF | Lager der Elite Squad | braucht imperium zweig4'; assert alt in x
S('dienst.txt',x.replace(alt,'sitz elite | 1 | nachklon | duel_rishi2 | Rishi-Station der Elite Squad | braucht imperium zweig4\nsitz elite2 | 1 | nachklon | ISF | Lager der Elite Squad | braucht imperium zweig4'))
x=L(f'{A}/ensembles.txt'); assert 'karten imperial ISF ' in x; S('ensembles.txt',x.replace('karten imperial ISF ','karten imperial ISF duel_rishi2 '))
S('duel_rishi2.txt',L(f'{W}/duel_rishi2.txt'))
print('Druck:',sum(z.startswith('druck ') for z in out),'davon Kartelle',nk,'| Takte',sum(z.startswith('takt ') for z in out),'| Saetze',sum(z.startswith('sag ') for z in out))
