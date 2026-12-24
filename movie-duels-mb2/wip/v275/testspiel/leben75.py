# leben75.py: Ablaeufe fuer Sitze, Holonetz-Seiten, Spaehposten, Zugriff, Bruecke, Sektor, Raenge (nach /tmp/g)
def seite(n,karte,zweig,s,vor=''):
    k=['con_notifytime 0','seta ow_aera 2','seta ow_fraktion 1','wait 200']
    v=f'wert fuehrung_aus =1;wert imp_dabei =1;wert imp_zweig ={zweig};quest rm_impaus ende hell;credits +3000'+(';'+vor if vor else '')
    open(f'/tmp/g/{n}.cfg','w').write('\n'.join(k+[f'ow_tcmd "{x}"' for x in v.split(';')]+['wait 20',f'map {karte}','wait 500']+s+['ow_zw stand','ow_rolle','quit'])+'\n'); open(f'/tmp/g/{n}.karte','w').write(karte)
def w(*a):
    o=[]
    for x in a: o+=['ow_tmenu liste x','wait 3',f'ow_tmenu wahl "{x}"','wait 8']
    return o
def b(x): return [f'screenshot {x}','wait 3']
def z(*a): return ['ow_tmenu wahl "Schliessen."','wait 5','ow_tmenu wahl "Zurueck"','ow_sternkarte dienst','wait 25']+w('[Leben','[Mein Sektor',*a)
L=['ow_tmenu liste x']
Q=lambda w_:';'.join(f'quest rm_{w_}{i} ende hell' for i in range(1,5))
seite('z_scout','byss_outpost',3,b('a')+['ow_twer']+z()+L+b('b')+z('[Auf Posten')+L+w('(')+['ow_zw nimm 1','ow_zw stand']+z('[Welten','Jedha')+L+b('c')+w('[Spaeh')+['wait 150','maptransition jedhacity','wait 500','ow_zw stand','ow_twer']+b('d')+['god','ow_tzw','wait 400','ow_zw stand']*4+b('e')+['wait 300','ow_zw stand']+z('[Bericht')+L+b('f')+w('[Groesser')+L+['ow_twert zw_vor_jedha sp_ber2 sp_zahl'],Q('scout'))
seite('z_elite','ISF',4,b('a')+['ow_twer']+z()+L+z('[Welten','Bespin')+L+b('b')+w('[Zugriff')+L+w('[Kontrolle','Zwo','[Transporter')+L+b('c')+w('[Los]')+['wait 150','maptransition ffa_bespin_city','wait 500','ow_rebell stand']+b('d')+['ow_rebell hol','wait 80','ow_rebell hol','wait 120','ow_rebell stand']+b('e')+['ow_rebell raus','wait 300','ow_rebell stand','ow_twert zw_vor_bespin zg_zahl zg_sauber'],Q('elite'))
seite('z_flotte','ROisd1sp',5,b('a')+['ow_twer']+z()+L+z('[Auf der')+L+z('[Welten','Bespin','[Angriff')+L+b('b')+w('[Blockade')+['wait 150','maptransition ffa_bespin_city','wait 500','ow_front stand','ow_twer']+b('c')+(['ow_front hin','wait 22','ow_front tot','wait 18']*5+['ow_front tor','wait 50'])*7+['ow_front stand','ow_front urteil 1','wait 100','ow_front stand','ow_twert zw_befehl zw_siege'],Q('flotte'))
seite('z_moff','carrack',5,b('a')+['ow_twer','ow_zw stand']+z()+L+b('b')+z('[Audienz')+L+w('(')+['ow_zw nimm 2','ow_zw stand']+z('[Steuern','Hoch')+L+b('c')+z('[Welten','Jedha','[Angriff')+L+['ow_tcmd "warten morgen"','wait 400','ow_zw stand','ow_tcmd "warten morgen"','wait 400','ow_zw stand']+b('d'),Q('flotte')+';wert moff =1;quest rm_moff1 ende hell;wert lb_imp_umr =1;wert lb_imp_pkt =400')
D=['ow_tmenu wahl "Schliessen."','wait 5','ow_tmenu wahl "Zurueck"','ow_sternkarte dienst','wait 25']
for n,k,zw in (('z_rang3','byss_outpost',3),('z_rang4','ISF',4),('z_rang5','ROisd1sp',5)):
    w_={3:'scout',4:'elite',5:'flotte'}[zw]
    seite(n,k,zw,(D+w('[Mein','[Neuer')+['ow_tmenu liste x','ow_tmenu wahl "("','wait 10','ow_tmenu wahl "J"','wait 10']+['wait 60'])*4+['ow_rolle']+D+w('[Mein','[Begl','Kommt zu')+['wait 100','ow_twer']+b('a')+['ow_zw stand']+z()+L,Q(w_)+';wert lb_imp_umr =1;wert lb_imp_pkt =400')
# reif zum Moff: hoechster Rang und sechs Welten; danach Steuern hoch und zwei Tage
seite('z_reif','ROisd1sp',5,['ow_zw stand']+z()+L+['wait 300','ow_twer']+z('Zurueck','[Auftraege')+L+['ow_tmenu wahl "Schliessen."','ow_tende','wait 200','map ROisd1sp','wait 1100','ow_zw stand']+z()+L+b('a'),Q('flotte')+';wert fl_moff =1;wert lb_imp_umr =1;wert lb_imp_pkt =400;wert lb_imp_rang =4;wert front_bespin_i =1;wert front_jedha_i =1')
seite('z_tag','carrack',5,['ow_tende','ow_tcmd "wert zw_steuer =3"','wait 200']+['ow_tcmd "warten morgen"','wait 500','ow_zw stand']*5,Q('flotte')+';wert moff =1;quest rm_moff1 ende hell;wert front_bespin_i =1')
