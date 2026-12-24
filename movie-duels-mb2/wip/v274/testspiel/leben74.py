# leben74.py: Abläufe fuer Sitz, Holonetz-Seiten, Lagetisch, Schiffe, Karten, Kommandodroide, Uebernahme (nach /tmp/g)
K=['con_notifytime 0','seta ow_aera 1','seta ow_fraktion 7','wait 200']
def seite(n,karte,s,vor='wert fuehrung_aus =1'):
    open(f'/tmp/g/{n}.cfg','w').write('\n'.join(K+[f'ow_tcmd "{x}"' for x in vor.split(';')]+['wait 20',f'map {karte}','wait 400']+s+['ow_kus','quit'])+'\n'); open(f'/tmp/g/{n}.karte','w').write(karte)
def w(*a):
    o=[]
    for x in a: o+=['ow_tmenu liste x','wait 3',f'ow_tmenu wahl "{x}"','wait 8']
    return o
def b(x): return [f'screenshot {x}','wait 3']
def z(*a): return ['ow_tmenu wahl "Schliessen."','wait 5','ow_tmenu wahl "Zurueck"','ow_sternkarte kus','wait 25']+w(*a)
q=lambda k:';'.join(f'quest rm_rechnung{i} ende hell' for i in range(1,k))
VOR='wert fuehrung_aus =1;'+q(4)+';credits +3000;kus teile 5'
seite('ku_seite','duel_tradefed',b('a')+['ow_twer','ow_rolle']+z('[An Bord','[Droiden')+['ow_tmenu liste x']+b('b')+w('Urteil ist')+['ow_kus nimm 1']+z('[Kommando','[Bauen')+b('c')+w('Zuerst','Leutnant','Hoef')+z('[Kommando','[Chip','Lyrik')+['ow_tmenu liste x']+b('d')+z('[An Bord','[Befehl')+['ow_tmenu liste x']+w('"')+['ow_tmenu liste x']+z('[An Bord','[Parade')+['ow_tmenu liste x']+b('e')+['ow_kus nimm 3','ow_tcmd "warten abend"','wait 260']+z('[An Bord','[Rat')+['ow_tmenu liste x']+b('f'),VOR)
seite('ku_tisch','duel_tradefed',z('[Lagetisch','Corellia')+['ow_tmenu liste x']+b('a')+w('[Schlacht','[B2')+['ow_tmenu liste x']+b('b')+w('[Wetten')+['wait 150','maptransition cwtp','wait 400','ow_kus stand','ow_front stand']+b('c')+(['ow_front hin','wait 22','ow_front tot','wait 18']*5+['ow_front tor','wait 50'])*9+['ow_front stand','ow_front urteil 1','wait 100','ow_kus stand','map duel_tradefed','wait 900','ow_tcmd "rolle x"'],VOR)
seite('ku_haus','duel_tradefed',z('[Lagetisch','Corellia','[Infil')+['ow_tmenu liste x']+b('a')+w('[Wrack','Vierz','[Transp')+['ow_tmenu liste x']+b('b')+w('[Los]')+['wait 150','maptransition cwtp','wait 400','ow_rebell stand']+b('c')+['ow_rebell hol','wait 80','ow_rebell hol','wait 120','ow_rebell stand']+b('d')+['ow_rebell hol','wait 60','ow_rebell raus','wait 300','ow_rebell stand','ow_twert ku_vor_naboo ku_vor_onderon ku_vor_mygeeto ku_vor_utapau ku_teile'],VOR)
seite('ku_schiff','duel_tradefed',z('[Schiffe','Ein Venator')+['ow_tmenu liste x']+b('a')+w('[Enter','Mechanik','[Muell','[Los]')+['wait 150','maptransition venator','wait 400','ow_rebell stand']+b('c')+['ow_rebell hol','wait 80','ow_rebell hol','wait 120','ow_rebell stand','ow_rebell hol','wait 60','ow_rebell raus','wait 300','ow_rebell stand'],VOR)
seite('ku_droide','duel_tradefed',['ow_kus ist droide','ow_kus stand']+z('[Durch')+['wait 100']+b('a')+['+forward','wait 80','-forward','wait 10']+b('b')+['ow_kus stand','ow_tcmd "warten abend"','wait 30','ow_twer','+use','wait 5','-use','wait 60','ow_kus stand']+b('c'),VOR)
d=['ow_tmenu wahl "Schliessen."','wait 5','ow_tmenu wahl "Zurueck"','ow_sternkarte dienst','wait 25','ow_tmenu liste x']
ALLE='wert fuehrung_aus =1;'+q(7)+';wert re_ende =2;wert re_vierzehn =2;credits +3000;wert rl_punkte =400'
seite('ku_rang','duel_tradefed',d+b('a')+w('[Mein','[Neuer')+(['ow_tmenu liste x','ow_tmenu wahl "("','wait 8']*3+d+w('[Mein','[Neuer'))*3+b('b')+['ow_rolle','ow_twer']+z('[Lagetisch')+['ow_tmenu liste x'],ALLE)
T=d+w('[Mein','[Mein Tag')+['ow_tmenu liste x']
ZU=['ow_tmenu wahl "Zurueck"','wait 5']*4+['ow_tmenu wahl "Schliessen."','wait 300']
seite('ku_tag','duel_tradefed',ZU+T+ZU+b('a')+sum([[f'ow_tcmd "warten {t}"','wait 260']+T+ZU+(['wait 100','ow_tmenu liste x','ow_twer'] if t=='abend' else []) for t in ('mittag','abend','nacht','morgen')],[])+b('b')+['ow_rolle'],ALLE)
seite('ku_general','duel_tradefed',ZU+(d+w('[Mein','[Neuer')+['ow_tmenu liste x','ow_tmenu wahl "("','wait 10','ow_tmenu liste x','ow_tmenu wahl "("','wait 10']+['wait 60'])*4+['ow_rolle']+z('[Lagetisch')+['ow_tmenu liste x']+b('a'),ALLE)
