# NPC-Datei, Kartenlisten, Tanzszenen, Gespraeche -> /tmp/z/pk3
import os,pickle
OUT='/tmp/z/pk3/'; FIG,_=pickle.load(open('/tmp/z/fig.pkl','rb'))
for d in('ext_data/npcs','openworld/zivil'): os.makedirs(OUT+d,exist_ok=True)
def put(p,s): assert s.isascii(),p; open(OUT+p,'w',newline='\r\n').write(s)
NAMEN={'aqualish':'Aqualish','bith':'Bith','trandoshan':'Trandoshaner','duros':'Duros','keldor':'Kel Dor','advozse':'Advozse','morseerian':'Morseerianer','snivvian':'Snivvianer','talz':'Talz','arcona':'Arcona','kubaz':'Kubaz'}
def npc(name,modell,skin,anzeige,klasse,snd,hp=40,rgba='',sex='',scale='',hart=0):
    z=[('playerModel',modell),('customSkin',f'"{skin}"' if '|' in skin else skin),('fullName',f'"{anzeige}"'),('weapon','WP_BLASTER'),('health',hp)]
    if rgba: z.append(('customRGBA',f'"{rgba} 255"'))
    if sex: z.append(('sex',sex))
    if scale: z.append(('scale',scale))
    r=3+hart; z+=[('reactions',r),('aim',r),('move',3),('aggression',r),('evasion',2+hart),('intelligence',4),('rank','crewman'),('playerTeam','TEAM_NEUTRAL'),('enemyTeam','TEAM_ENEMY'),('class',klasse),('yawspeed',90),('walkSpeed',55),('runSpeed',200),('visrange',8192),('snd',snd)]
    return name+'\n{\n'+''.join(f'\t{a}\t{b}\n' for a,b in z)+'}\n\n'
s='// Zivilisten-Pack v1: neue Bewohner fuer Movie Duels Open World\n\n'; ALLE=[]
for n,d,k,m,sp,suf in FIG:
    kl,snd='CLASS_GRAN','trandoshan1' if sp=='trandoshan' else 'gran1'
    an=NAMEN[sp]+{'s':' (Soeldner)','h':' (Hutten-Schurke)'}.get(suf,'')
    s+=npc(n,d,k,an,kl,snd,70 if suf in'sh' else 40,hart=1 if suf in'sh' else 0); ALLE.append(n)
def mensch(name,g,h,t,l,rgb,an,hp=40,scale='',hart=0):
    global s
    s+=npc(name,'jedi_h'+g,f'head_{h}|torso_{t}|lower_{l}',an,'CLASS_GRAN','female_jedi1' if g=='f' else 'humanmerc1' if hart else 'jedi1',hp,rgb,'female' if g=='f' else 'male',scale,hart); ALLE.append(name)
A=[('ow_z_adel_m1','m','a1','a1','d1','120 70 170','Adliger'),('ow_z_adel_m2','m','b2','d2','c1','200 165 80','Adliger'),('ow_z_adel_m3','m','c1','e1','b1','60 90 190','Adliger','105'),
('ow_z_adel_f1','f','a1','a1','c1','92 48 150','Adlige'),('ow_z_adel_f2','f','b1','e1','a1','225 215 195','Adlige'),('ow_z_adel_f3','f','c1','c1','a1','70 130 165','Adlige','103'),
('ow_z_beamter_m1','m','a2','b1','a1','95 105 125','Beamter'),('ow_z_beamter_m2','m','b1','c1','b1','70 75 85','Beamter'),
('ow_z_kauffrau_f1','f','a1','d1','b1','165 110 55','Kauffrau'),('ow_z_kauffrau_f2','f','b1','b1','d1','60 125 105','Kauffrau')]
for a in A: mensch(*a[:7],scale=a[7] if len(a)>7 else '')
B=[('ow_z_schlaeger_m1','m','b1','f1','a1','85 60 45','Schlaeger',70,'106',1),('ow_z_schlaeger_m2','m','c1','e1','c1','55 55 50','Schlaeger',70,'108',1),('ow_z_schlaeger_m3','m','b2','c1','a1','95 45 35','Schlaeger',70,'',1),
('ow_z_schmugglerin_f1','f','c1','f1','b1','100 75 50','Schmugglerin',55,'',1),('ow_z_schmugglerin_f2','f','b1','d1','a1','60 70 60','Schmugglerin',55,'',1),('ow_z_schmugglerin_f3','f','a1','b1','d1','75 55 65','Schmugglerin',55,'98',1),
('ow_z_dock_m1','m','a1','c1','a1','120 95 60','Dockarbeiter',45,'102',0),('ow_z_dock_m2','m','a2','f1','c1','75 85 80','Dockarbeiter',45,'',0),
('ow_z_unterwelt_f1','f','a1','f1','a1','90 80 70','Bewohnerin der unteren Ebenen',35,'97',0),('ow_z_unterwelt_f2','f','c1','e1','b1','70 65 75','Bewohnerin der unteren Ebenen',35,'',0)]
for a in B: mensch(*a)
# v2.62b: sechs Kleidungen (Kleid 1 = Joels Bild 10: dunkles Oberteil mit Goldrand). Kleid 2..6 haben b..f am Namen, Auswahl im Gespraech.
KLEID=[('b1','a1'),('b1','d1'),('b1','c1'),('a1','b1'),('c1','c1'),('d1','a1')]
for i,(h,c) in enumerate((('a1','62 155 255'),('a2','235 100 110'),('a3','150 220 110'),('a4','190 150 245')),1):
    for k,(t,l) in enumerate(KLEID):
        n=f'ow_z_tanz_{i}'+('' if k==0 else 'abcdef'[k])
        s+=npc(n,'jedi_tf',f'head_{h}|torso_{t}|lower_{l}',"Twi'lek-Taenzerin",'CLASS_GRAN','female_jedi2',40,c,'female'); ALLE.append(n)
put('ext_data/npcs/ow_zivil.npc',s)
# ---- Karten ----
SP=list(NAMEN)
def z(n,namen,gew,rest,ers):
    return f'zufall {n}\n'+''.join(f'npc {x}|{ers} {gew} {rest}\n' for x in namen)
al=lambda *su:[f'ow_z_{sp}_{x}' for sp in SP for x in su]
P=lambda *p:[a for a in ALLE if any(a.startswith('ow_z_'+x) for x in p)]
HW='npc Weequay|Weequay2 1 wache hutten\nnpc Weequay2|Weequay 1 wache hutten\n'
HT='npc Weequay|Weequay2 1 trupp 2 hutten\n'
def oben(): return '# Oben: Adel, Beamte, wohlhabende Fremde\n'+z(6,P('adel'),3,'buerger','Merchant')+z(3,P('beamter','kauffrau'),2,'buerger','Merchant')+z(4,al('4'),2,'buerger','Gran')
def unten(k): 
    r='# Unten: Arbeiter, Reisende, Schmuggler, Schlaeger\n'+z(9,al('1','2','3'),2,'buerger','Rodian')+z(5,P('schlaeger','schmugglerin','dock','unterwelt'),2,'buerger','human_merc')
    return r+(z(2,al('s'),1,'wache bande','Rodian') if k=='cor' else z(2,al('s'),1,'trupp 2 hutten','Weequay')+HW)
def tat(): return '# Tatooine: Reisende, Arbeiter, Leute der Hutten\n'+z(8,al('1','2','3'),2,'buerger','Rodian')+z(3,P('schmugglerin','dock','schlaeger'),2,'buerger','human_merc')+HT+z(1,al('s'),1,'wache hutten','Weequay')
def jab(): return '# Jabbas Palast: Gaeste, Soeldner und Schurken der Hutten\n'+z(5,al('1','2','4'),2,'buerger','Rodian')+z(2,P('schlaeger','schmugglerin'),1,'buerger','human_merc')+HW+z(2,al('s'),1,'trupp 2 hutten','Weequay')
def mitte(n=7,leute=('dock','kauffrau','unterwelt')): return '# Gemischte Stadt\n'+z(n,al('1','2','3'),2,'buerger','Rodian')+z(3,P(*leute),2,'buerger','Merchant')
K={'duel_coruscantcity':oben(),'corheights2':oben(),'CoruscantStreets':unten('cor'),'2010_16':unten('cor'),'2010_16a':unten('cor'),'dex_club':mitte(4),
 'ffa_ns_streets':unten('ns'),'ffa_ns_hideout':unten('ns'),'Taris_RP':unten('cor'),'rpg_yalara_2_5':unten('ns'),'duel_jabba':jab(),
 'FFA_New_bespin':mitte(5,('adel','kauffrau','beamter','dock')),'ffa_bespin_city':mitte(5,('adel','kauffrau','beamter','dock')),
 'bridgestreet_tcl':mitte(6),'jedhacity':mitte(6,('dock','unterwelt')),'duel_jedhacity':mitte(5,('dock','unterwelt')),'cwtp':mitte(4,('dock','schmugglerin'))}
for t in('tatooine_rpg','duel_mos_espa','tatooine_nights_v2','mos_eisley_trap_v1','ff_tatooine_v1','SJC_JKG_PREVIEW','JKG_Mos_Eisley_Arena'): K[t]=tat()
KOPF='''# Zivilisten-Pack: zusaetzliche Bewohner fuer diese Karte. Mit Notepad aenderbar.
# "zufall N" = bei jedem Besuch sind N zufaellige der folgenden Figuren dabei, also immer andere Gesichter.
# Die Gesamtzahl der NPCs auf der Karte bleibt gleich (Zeile "max" in der normalen Kartenliste).
aera alle
'''
for k,v in K.items(): put(f'openworld/zivil/{k}.txt',KOPF+v+'zufall 0\n')
# ---- Szenen ----
def ty(name,*g): return ''.join(f'typen {name} alle '+'|'.join('ow_z_'+x for x in a)+'\n' for a in g)
e='''# ZIVILISTEN-PACK: Tanzszenen und kleine Szenen der neuen Bewohner. Aufbau wie ensembles.txt.
# Pose "tanz": die Figur tanzt. Spricht man sie an, haelt sie an.
# Mehrere "typen"-Zeilen mit gleichem Namen: eine davon wird ausgelost (auch zusammen mit ensembles.txt).

'''
e+=ty('gast',['duros_1','bith_1','aqualish_2','snivvian_1','arcona_1','keldor_2'],['advozse_1','kubaz_1','trandoshan_1','morseerian_1','talz_1','dock_m1'],['schmugglerin_f1','dock_m2','duros_4','bith_4'])
e+=ty('zwielicht',['aqualish_s','duros_s','advozse_s','keldor_s','schlaeger_m1'],['trandoshan_s','snivvian_s','arcona_s','kubaz_s','schmugglerin_f2'],['schlaeger_m2','schlaeger_m3','bith_s','morseerian_s'])
e+=ty('arm',['unterwelt_f1','unterwelt_f2','snivvian_3','bith_3'],['duros_3','arcona_3','keldor_3','advozse_3'])
e+=ty('alien',['bith_1','duros_2','arcona_2','talz_2','keldor_1'],['kubaz_2','snivvian_2','morseerian_2','aqualish_1'])
e+=ty('arbeiter',['dock_m1','dock_m2','duros_3','aqualish_3'],['trandoshan_3','keldor_3','snivvian_3','talz_3'])
e+=ty('reich',['adel_m1','adel_f1','adel_m2','kauffrau_f1'],['adel_f2','adel_f3','adel_m3','kauffrau_f2'],['duros_4','bith_4','arcona_4','morseerian_4'])
e+=ty('reisend',['duros_2','bith_2','kubaz_2','arcona_2'],['aqualish_2','advozse_2','schmugglerin_f3','talz_2'])
e+=ty('frau',['kauffrau_f1','unterwelt_f1','unterwelt_f2'])
e+=ty('z_tanz_a',['tanz_1','tanz_3'])+ty('z_tanz_b',['tanz_2','tanz_4'])+''.join(ty(f'z_t{i}',[f'tanz_{i}']) for i in range(1,5))
e+=ty('z_adel_m',['adel_m1','adel_m2','adel_m3'])+ty('z_adel_f',['adel_f1','adel_f2','adel_f3'])+ty('z_beamter',['beamter_m1','beamter_m2'])
e+=ty('z_schlaeger',['schlaeger_m1','schlaeger_m2','schlaeger_m3'])+ty('z_schmuggel',['schmugglerin_f1','schmugglerin_f2','schmugglerin_f3'])+ty('z_dock',['dock_m1','dock_m2'])
e+='typen z_hutt alle Weequay|Weequay2|Weequay3|Weequay4\n'
ZU='heisst=Zuschauer'
def tanz(name,art,a,b,x,dlg,rufe,w1='@gast',w2='@zwielicht'):
    return f'''
prefab {name} {art}
figur {a} {x} -44 0 tanz dialog={dlg} heisst=Taenzerin
figur {b} {x} 44 0 tanz dialog={dlg} heisst=Taenzerin
figur {w1} {x+100} -40 180 listen_idle blick=sprecher dialog=z_zuschauer {ZU}
figur {w2} {x+100} 44 180 bar_lean_idle dialog=z_zuschauer {ZU}
'''+''.join('ruf '+r+'\n' for r in rufe)
rc=['Noch ein Lied! Und noch einen Becher!','Setz dich. Die beiden sind besser als jedes Holovid.','Haende weg, Augen auf. So sind die Regeln hier.']
rh=['Der maechtige Jabba mag es, wenn alle zusehen.','Klatsch gefaelligst. Er merkt sich, wer nicht klatscht.','Die beiden tanzen, seit die Band spielt. Ohne Pause.']
e+=tanz('z_tanz_cantina','frei innen','@z_tanz_a','@z_tanz_b',0,'z_tanz',rc)
e+=tanz('z_tanz_cantina_wand','wand innen','@z_tanz_a','@z_tanz_b',40,'z_tanz',rc)
# v2.62b: Jabba auf seinem Platz, zwei Taenzerinnen neben ihm, zwei in der Band-Ecke. "einmal" = nur einmal, und dort, wo der Spieler es hinstellt.
e+='''
prefab jabba_hof frei innen einmal
figur Jabba|jabba 0 0 0 steht rolle=wache seite=hutten dialog=jabba_hof heisst=Jabba der Hutte
figur @z_t1 70 -100 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur @z_t2 70 100 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur bib|Twilek 30 -64 0 listen_idle dialog=z_zuschauer heisst=Haushofmeister
'''+''.join('ruf '+x+'\n' for x in rh)+'''
prefab jabba_eng frei innen einmal
figur Jabba|jabba 0 0 0 steht rolle=wache seite=hutten dialog=jabba_hof heisst=Jabba der Hutte
figur @z_t1 66 -60 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur @z_t2 66 60 0 tanz dialog=z_tanz_hutt heisst=Taenzerin

prefab jabba_allein frei innen einmal
figur Jabba|jabba 0 0 0 steht rolle=wache seite=hutten dialog=jabba_hof heisst=Jabba der Hutte

prefab band_ecke frei innen einmal
figur @z_t3 0 -44 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur @z_t4 0 44 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur @gast 110 -40 180 listen_idle blick=sprecher dialog=z_zuschauer heisst=Zuschauer
ruf Die Band spielt seit drei Tagen dasselbe Lied. Keiner traut sich, etwas zu sagen.

prefab band_wand wand einmal
figur @z_t3 40 -44 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
figur @z_t4 40 44 0 tanz dialog=z_tanz_hutt heisst=Taenzerin
'''
e+='''
prefab z_adel_runde frei
figur @z_adel_m 38 0 180 talk_gesture_loop blick=sprecher dialog=z_adel heisst=Adliger
figur @z_adel_f -30 34 315 talk_gesture_loop blick=sprecher dialog=z_adel heisst=Adlige
figur @reich -30 -34 45 listen_idle blick=sprecher dialog=z_adel heisst=Gast
ruf Man traegt dieses Jahr wieder Umhang. Schwer genug, um wichtig zu wirken.
ruf Mein Fahrer war gestern auf Ebene 1313. Er hat gekuendigt.
ruf Ein Abendessen ohne Senator ist nur eine Mahlzeit.

prefab z_kauffrau wand
figur @frau 46 0 0 comm_talk blick=spieler dialog=z_kauffrau heisst=Kauffrau
figur @z_beamter 96 50 215 listen_idle blick=sprecher dialog=ens_oben heisst=Beamter
ruf Die Lieferung war fuer gestern versprochen. Gestern!

prefab z_schlaeger_ecke wand
figur @z_schlaeger 24 -38 0 lean_wall_idle dialog=z_schlaeger heisst=Schlaeger
figur @z_schlaeger 70 34 200 talk_gesture_loop blick=sprecher dialog=z_schlaeger heisst=Schlaeger
ruf Schau nicht so. Wir stehen hier nur.
ruf Der Letzte, der gefragt hat, fragt jetzt nichts mehr.

prefab z_schmugglerin wand
figur @z_schmuggel 30 0 0 lean_wall_idle dialog=z_schmugglerin heisst=Schmugglerin
figur @alien 84 40 205 listen_idle blick=sprecher dialog=ens_gast heisst=Kunde
ding kejim/cargo_small|imp_mine/crate_open 30 -52 0
ruf Zwei Kisten, keine Fragen. Drei Kisten, auch keine Fragen.

prefab z_dock_pause wand
figur @z_dock 26 -34 0 lean_wall_idle dialog=ens_arbeiter heisst=Dockarbeiter
figur @arbeiter 78 26 200 talk_gesture_loop blick=sprecher dialog=ens_arbeiter heisst=Dockarbeiter
ruf Oben zahlen sie fuer Aussicht. Wir zahlen fuer Luft.

karten z_oben duel_coruscantcity duel_coruscantlp corheights2 ffa_bespin_city FFA_New_bespin
karten z_cantina ffa_ns_streets ffa_ns_hideout rpg_yalara_2_5 Taris_RP CoruscantStreets 2010_16 2010_16a tatooine_rpg duel_mos_espa tatooine_nights_v2 mos_eisley_trap_v1 ff_tatooine_v1 SJC_JKG_PREVIEW
karten z_unten ffa_ns_streets ffa_ns_hideout rpg_yalara_2_5 Taris_RP CoruscantStreets 2010_16 2010_16a
karten z_tatooine tatooine_rpg duel_mos_espa tatooine_nights_v2 mos_eisley_trap_v1 SJC_JKG_PREVIEW
karten z_jabba duel_jabba

plan z_cantina alle 1 z_tanz_cantina z_tanz_cantina_wand
plan z_jabba alle 1 jabba_hof jabba_eng jabba_allein
plan z_jabba alle 1 band_ecke band_wand
plan z_oben alle 2 z_adel_runde z_kauffrau
plan z_unten alle 2 z_schlaeger_ecke z_schmugglerin z_dock_pause
plan z_tatooine alle 1 z_schmugglerin z_dock_pause
'''
put('openworld/ensembles_zivil.txt',e)
GER='antwort geruecht | Was erzaehlt man sich so? | braucht nicht wert ger 1; wuerfel ger_art 3; wuerfel ger_w 2; wert ger =1\n'
GK='\nknoten geruecht\ntext (sieht sich um) Nicht von mir. Aber alle reden darueber. Frag einen Schmuggler. Die wissen so etwas zuerst.\nantwort ende | Danke fuer den Hinweis.\n'
d='''# ZIVILISTEN-PACK: Gespraeche der neuen Bewohner. Aufbau wie dialoge.txt.

dialog z_tanz
knoten start
zufall (haelt kurz an) Zuschauen kostet nichts. Reden kostet einen Takt.
zufall (ausser Atem) Wenn die Band schneller wird, war das nicht meine Idee.
zufall Du stehst mitten auf meiner Tanzflaeche. Aber gut, sprich.
anrede orden,jedi,exil | Ein Jedi in einer Cantina. Die Band spielt gleich etwas Braveres.
anrede sith,inquisitor | (verbeugt sich hastig) Mylord. Gefaellt Euch die Musik?
anrede jaeger,syndikat | Falls du jemanden suchst: Hier drin wird getanzt, nicht geschossen.
antwort ende | [Zuschauen] Tanz weiter. Ich sehe zu.
antwort trinkgeld | [Trinkgeld] Fuer den Tanz. (10 Credits) | credits -10; moral +1; einmal
antwort leben | Wie bist du hier gelandet?
antwort ende | Koenntest du etwas anderes tragen? (naechste Kleidung) | ensemble kleid
antwort geruecht | Was erzaehlt man sich so? | braucht nicht wert ger 1; wuerfel ger_art 3; wuerfel ger_w 2; wert ger =1
antwort ende | Ich wollte nicht stoeren.

knoten trinkgeld
zufall Danke. Der Wirt behaelt die Haelfte, aber die andere gehoert mir.
zufall (laechelt) Du hast Manieren. Das faellt hier auf.
antwort ende | Weiter so.

knoten leben
zufall Ryloth, dann ein Frachter, dann diese Buehne. Ich spare auf ein eigenes Lokal. Mit besserer Band.
zufall Meine Mutter hat auf Ryloth getanzt, bei den grossen Festen. Das hier ist ein Lied davon, nur schneller.
zufall Ich habe Frachtlisten sortiert. Tanzen ist schwerer, aber die Kisten applaudieren nie.
antwort ende | Viel Glueck damit.
'''+GK+'''
dialog z_tanz_hutt
knoten start
zufall (leise) Nicht zu lange. Er sieht es, wenn wir stehen bleiben.
zufall (leise) Laecheln, drehen, laecheln. Und nie auf das Gitter im Boden treten.
anrede orden,jedi,exil | (fluestert) Ein Jedi, hier? Seid vorsichtig. Er sammelt Seltenes.
anrede sith,inquisitor | (senkt den Blick) Mylord.
antwort ende | [Zuschauen] Tanz weiter. Ich sehe zu.
antwort trinkgeld | [Zustecken] Das gehoert dir, nicht dem Hutten. (10 Credits) | credits -10; moral +1; einmal
antwort vertrag | Bist du freiwillig hier?
antwort ende | Koenntest du etwas anderes tragen? (naechste Kleidung) | ensemble kleid
antwort ende | Ich habe nichts gesehen.

knoten trinkgeld
text (laesst die Credits verschwinden, ohne aus dem Takt zu kommen) Danke. Das hat keiner gesehen.
antwort ende | Gut so.

knoten vertrag
zufall Ein Vertrag. Unterschrieben hat ihn mein Onkel, tanzen muss ich ihn. Noch ein Jahr.
zufall Schulden. Nicht meine. Aber der Hutte zaehlt trotzdem bei mir.
antwort frei | [Schulden bezahlen] Dann ist es heute vorbei. (300 Credits) | credits -300; moral +6; einmal
antwort ende | Halt durch.

knoten frei
text (starrt auf die Credits) Das ist alles, was fehlt. Ich tanze diesen Abend zu Ende. Und dann nur noch, wenn ich will.
antwort ende | Leb wohl.

dialog z_zuschauer
knoten start
zufall Psst. Der beste Teil kommt gleich.
zufall Ich komme nur wegen der Band. Ehrlich.
zufall Einmal habe ich versucht mitzutanzen. Ich darf erst seit gestern wieder rein.
anrede klon,imperium | Alles ruhig hier, Soldat. Alles sauber.
antwort runde | Ich gebe dir einen aus. (5 Credits) | credits -5; einmal
'''+GER+'''antwort ende | Viel Spass noch.

knoten runde
zufall Auf dich! Und auf die Band. Aber mehr auf dich.
antwort ende | Prost.
'''+GK+'''
dialog z_adel
knoten start
zufall Sie muessen neu hier sein. Man sieht es an den Schuhen.
zufall Bitte nicht so nah. Der Stoff ist von Naboo.
zufall Wir sprachen gerade ueber das Wetter. Die Wetterkontrolle hat meinen Onkel um Erlaubnis gefragt.
anrede orden | Meister Jedi. Wie beruhigend, dass jemand fuer uns nachdenkt.
anrede imperium | Offizier. Mein Haus steht selbstverstaendlich hinter dem Imperium. Es steht immer hinter jemandem.
anrede sith,inquisitor | (tritt einen Schritt zurueck) Welch unerwartete Ehre.
antwort haus | Aus welchem Haus kommen Sie?
antwort unten | Waren Sie schon einmal unten?
antwort spende | [Um eine Spende bitten] Unten hungern Leute. | moral +2; credits +25; einmal
antwort ende | Einen schoenen Tag noch.

knoten haus
zufall Aus einem alten. Wir haben mehr Ahnenbilder als Waende.
zufall Handel, in vierter Generation. In der fuenften nennt man es dann Adel.
antwort ende | Beeindruckend.

knoten unten
zufall Einmal. Der Aufzug hatte eine Stoerung. Ich habe eine Stunde lang niemanden gegruesst.
zufall Mein Personal kommt von dort. Reizende Leute. Sehr puenktlich.
antwort ende | Schon gut.

knoten spende
text (seufzt) Hier. Und erwaehnen Sie meinen Namen, falls jemand mit Kamera dabei ist.
antwort ende | Natuerlich.

dialog z_kauffrau
knoten start
zufall Wenn du verkaufst: spaeter. Wenn du kaufst: sofort.
zufall Stoffe, Gewuerze, Ersatzteile. Alles legal, was hier oben steht.
antwort geschaeft | Wie laufen die Geschaefte?
'''+GER+'''antwort ende | Gute Geschaefte.

knoten geschaeft
zufall Oben zahlt man fuer den Namen, unten fuer das Gewicht. Ich verkaufe dieselbe Kiste zweimal.
zufall Drei Zoelle, zwei Gebuehren, ein Laecheln. Das Laecheln ist am teuersten.
antwort ende | Klingt anstrengend.
'''+GK+'''
dialog z_schlaeger
knoten start
zufall Falsche Ecke.
zufall Was guckst du? Suchst du Arbeit oder Aerger?
anrede sith,inquisitor | (macht Platz) Die Ecke ist frei. Ganz frei.
anrede jaeger,syndikat | Kollege. Wir haben keinen Kopf mit Preis dabei. Heute nicht.
anrede orden,jedi,exil | Lass die Lampe am Guertel. Wir stehen hier nur.
antwort arbeit | Fuer wen arbeitet ihr?
antwort ende | Ich gehe ja schon.
antwort ende | [Drohen] Verschwindet. Sofort. | kampf

knoten arbeit
zufall Fuer den, der am Ende der Woche zahlt.
zufall Fuer Leute, die keine Fragen moegen. Du faengst gerade an, welche zu stellen.
antwort ende | Verstanden.

dialog z_schmugglerin
knoten start
zufall Ich habe nichts dabei. Und das ist auch nicht billig.
zufall Mein Schiff ist schneller, als es aussieht. Muss es auch sein.
anrede klon,imperium | Papiere? Klar. Welche haettest du denn gern?
anrede jaeger | Falls du wegen mir hier bist: Das war meine Schwester.
antwort route | Welche Route ist gerade offen?
'''+GER+'''antwort ende | Sauberen Himmel.

knoten route
zufall Keine. Darum sind sie so gut bezahlt.
zufall Ueber den Hutt-Raum, wenn du zahlst. Aussen herum, wenn du Zeit hast. Beides, wenn du mich fragst.
antwort ende | Gut zu wissen.
'''+GK
put('openworld/dialoge_zivil.txt',d)
print(len(ALLE),'NPCs',len(K),'Karten')
