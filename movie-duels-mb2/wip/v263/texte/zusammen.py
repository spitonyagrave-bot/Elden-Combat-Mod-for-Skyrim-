# v2.63: baut pk/ und zv/ aus den Fassungen v2.62b (pk0, zv0) und den Texten in diesem Ordner
import os,re,shutil,sys
W='/home/user/w/'; sys.path.insert(0,W+'neu')
import schiff,spuren,menue
for a in ('pk','zv'):
    shutil.rmtree(W+a); shutil.copytree(W+a+'0',W+a)
O=W+'pk/openworld/'; Z=W+'zv/openworld/'
rd=lambda p:open(p,encoding='latin-1',newline='').read().replace('\r\n','\n')
def wr(p,s): open(p,'w',encoding='latin-1',newline='\n').write(s)
N=lambda f:rd(W+'neu/'+f).rstrip('\n')+'\n'
def app(p,*t): wr(p,rd(p).rstrip('\n')+'\n'+''.join('\n'+x for x in t))
def rep(s,a,b,n=1):
    assert s.count(a)>=1,a
    return s.replace(a,b,n)
app(O+'ensembles_welt.txt',N('ens.txt'),N('ens_selbst.txt'))
app(O+'ensemble_plaetze.txt',N('plaetze.txt'))
for f in ('leben.txt','quests_meister.txt','gedanken.txt'): shutil.copy(W+'neu/'+f,O+f)
app(O+'szenen.txt',N('szenen_meister.txt')); app(O+'crew.txt',N('crew_meister.txt'))
qs,ds=spuren.bau()
wr(O+'quests_spuren.txt',qs+'\n\n'+N('quests_jabba.txt'))
s=rd(O+'duel_jabba.txt')
for l in ('npc md_bossk 1 wache einzig\n','npc boba_fett_rotj 1 wache einzig\n'): s=rep(s,l,'')
wr(O+'duel_jabba.txt',s)
# ---- dialoge
s=rd(O+'dialoge_dienste.txt')
P='einfuegen holo_droide start '
a=s.index(P+'knoten ens_menue'); b=s.index(P+'knoten ens_dienste')
s=s[:a]+''.join(P+x+'\n' for x in menue.menue()[0:] if not x.startswith('ersetzen'))+s[b:]
b=s.index(P+'knoten ens_dienste'); c=s.index(P+'antwort ens_menue | Zurueck.',b)
s=s[:c]+P+'antwort ens_dienste | [Vorherige Szene loeschen] | ensemble zurueck\n'+s[c:]
s=rep(s,'antwort ens_menue | Stille Szenen\n','antwort ens_menue | Szenen aufstellen (Cantina, Gasse, Laden, Taenzerinnen)\n'+P+'antwort ende | Cockpit ist genau hier (dort schaut die Crew in die Sterne) | braucht karte yt2000e; leben cockpit\n')
s=rep(s,'Hier ist die Band-Ecke, zwei Taenzerinnen.','Hier ist die Band-Ecke, drei Bith-Musiker.')
s=rep(s,'antwort jabbaplatz | Jabbas Palast: Wer steht wo?','antwort jabbaplatz | Jabbas Palast: Wer steht wo?')
s=rep(s,P+'antwort crewspur |',P+'antwort ende | Ordans letzte Nachricht | braucht leben meisterfrei; mission meister4\n'+P+'antwort crewspur |')
def dlg(s,name,start,knoten):
    i=s.index('dialog '+name+'\n'); j=s.find('\ndialog ',i+5); k=s.find('\n# ',i+5); 
    e=min(x for x in (j,k,len(s)) if x>0)
    blk=s[i:e].rstrip('\n').split('\n')
    n=next(x for x,l in enumerate(blk) if l.startswith('antwort '))
    blk[n:n]=start
    return s[:i]+'\n'.join(blk)+'\n'+knoten.strip('\n')+'\n'+s[e:]
MT=schiff.TAT
S='crew_meister_bord'; tat=schiff.tat
tat(S,"meditation",["(Ordan sitzt mit geschlossenen Augen da. Neben ihm liegt ein zweites Kissen.) Es liegt da schon seit heute Morgen. Es wartet geduldiger als ich."],
 ["tmm | (Dich dazusetzen.) | crew treue 1; einmal","start | Spaeter, Meister."],"""
knoten tmm
text (Nach einer Weile.) Du atmest, als haettest du es eilig, damit fertig zu werden. (Noch eine Weile.) Jetzt nicht mehr.
antwort start | (Weiteratmen.)""")
tat(S,"sterne",["(Ordan steht im Cockpit, die Haende in den Aermeln.) Serenno sieht man von hier nicht. Ich sehe trotzdem jedes Mal nach."],
 ["tms | Welche Richtung? | crew treue 1; einmal","start | Ich lasse Euch."],"""
knoten tms
text (Er zeigt hin, ohne nachzudenken.) Dort. Hinter dem Blauen. Er hat mir einmal den Garten beschrieben, eine ganze Nacht lang. Er hat gesagt: Komm im Fruehling. Er hat nicht gesagt, in welchem.
antwort start | (Mit hinsehen.)""")
tat(S,"tisch",["(Auf dem Tisch steht ein Dejarik-Brett. Ordan spielt beide Seiten und verliert auf beiden.) Einer von uns betruegt."],
 ["tmt | (Dich auf die andere Seite setzen.) | crew treue 1; einmal","start | Wer gewinnt?"],"""
knoten tmt
text (Du verlierst in neun Zuegen. Er ist sehr freundlich dabei.) Du hast deine Laeufer beschuetzt und dein Spiel verloren. Das ist kein Fehler. Es ist nur teuer. Noch eins?
antwort start | Noch eins.""")
tat(S,"uebung",["(Ordan geht eine Form durch, so langsam, dass man die Luft dabei hoert.) Schnell kann es jeder. Langsam sieht man die Fehler. Ich zaehle heute vier."],
 ["tmu | (Mitgehen.) | crew treue 1; einmal","start | Ich habe keinen gesehen."],"""
knoten tmu
text (Ihr geht sie zusammen. Beim letzten Schritt dreht er deinen Ellbogen um einen Finger breit.) So. Das war der Unterschied zwischen getroffen und fast getroffen. Er ist immer so klein.
antwort start | Danke, Meister.""")
tat(S,"r5",["(Ordan und die R5-Einheit schweigen sich an.) Wir verstehen uns. Er haelt mich fuer einen sehr alten Droiden, und ich habe nicht widersprochen."],
 ["start | Er hat ein gutes Auge.","ende | (Mitschweigen.)"])
dt=N('meister_dlg.txt')
for w in N('tisch.txt'),N('ilakampf.txt'),N('dlg_ort.txt'),dt,N('kontrolle.txt'),ds.strip('\n')+'\n': s=s.rstrip('\n')+'\n\n'+w
for name,bl in MT.items():
    st,kn=([],'')
    if name in('schueler_schiff','ila_schiff'): st,kn=schiff.ila(name=='schueler_schiff')
    if isinstance(kn,list): kn='\n'.join(kn)
    s=dlg(s,name,st,kn+'\n'+('\n'.join(bl) if isinstance(bl,list) else bl))
i=s.index('dialog figur ven_admiral')
s=s[:i]+rep(s[i:],'antwort lage | Wie ist die Lage?','antwort lage | Wie ist die Lage? | braucht leben bruecke\nantwort ohne | Wie ist die Lage? | braucht nicht leben bruecke').replace('knoten lage\n','knoten ohne\ntext Die Lage ist, dass Sie nicht auf meiner Liste stehen. Leutnant Hask, hinten am Eingang. Es dauert zwanzig Saetze oder einen Ausweis. Danach reden wir.\nantwort ende | (Zum Eingang gehen.)\nknoten lage\n',1)
wr(O+'dialoge_dienste.txt',s)
# ---- zivil
e=rd(Z+'ensembles_zivil.txt')
e=rep(e,'dialog=z_zuschauer heisst=Haushofmeister','dialog=bib_fortuna heisst=Bib Fortuna')
i=e.index('prefab jabba_eng'); j=e.index('\n\n',i)
e=e[:j]+'\nfigur bib|Twilek 24 -58 0 listen_idle dialog=bib_fortuna heisst=Bib Fortuna'+e[j:]
i=e.index('prefab band_ecke'); j=e.index('prefab z_adel_runde')
e=e[:i]+'''prefab band_ecke frei innen einmal
figur @z_bith1 -10 -58 0 musik dialog=z_band heisst=Musiker
figur @z_bith2 18 0 0 musik dialog=z_band heisst=Bandleader
figur @z_bith3 -10 58 0 musik dialog=z_band heisst=Musiker
ruf Dasselbe Lied, seit drei Tagen. Keiner traut sich, etwas zu sagen.
ruf Drei, vier. Und niemand sieht zum Thron.

prefab band_wand wand einmal
figur @z_bith1 40 -58 0 musik dialog=z_band heisst=Musiker
figur @z_bith2 62 0 0 musik dialog=z_band heisst=Bandleader
figur @z_bith3 40 58 0 musik dialog=z_band heisst=Musiker

'''+e[j:]
zn=N('zivil_neu.txt'); ty='\n'.join(l for l in zn.split('\n') if l.startswith('typen'))
e=e.replace('typen z_hutt','%s\ntypen z_hutt'%ty,1); zn='\n'.join(l for l in zn.split('\n') if not l.startswith('typen'))
e=rep(e,'plan z_cantina alle 1 z_tanz_cantina z_tanz_cantina_wand','')
wr(Z+'ensembles_zivil.txt',e.rstrip('\n')+'\n'+zn)
app(Z+'dialoge_zivil.txt',N('band_dlg.txt'))
print('ok')
