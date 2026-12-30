# v2.79: besondere Kristalle, Waffen mit Namen, Laeufe und Visiere, ihre Wirkungen, Seite im Holonetz. daten.py ALT(openworld) NEU
import sys
A,N=sys.argv[1:3]
w=open(f'{A}/werkbank.txt',encoding='latin-1').read().rstrip('\n')
w+='''

# ================= v2.79 Kyberkristalle, die es nur einmal gibt. Dahinter steht eine Tat (g_openworld_waffen.inc) =================
teil kyber gereinigt | Gereinigter Kristall | macht 4 heilung 2 | Er war rot. Jemand hat ihm zugehoert, bis der Schmerz aufgebraucht war. Er gehoert keiner Seite.
teil kyber geblutet | Geblutet durch dich | schaden 6 blocken -3 | Niemand anders hat das getan. Er kennt deine Stimme, und er hat Angst vor ihr.
teil kyber gerissen | Gerissener Kristall | schaden 8 schutz -6 | Ein Sprung laeuft mitten hindurch. Die Klinge flackert und beisst in beide Richtungen.
teil kyber tempelwache | Kristall der Tempelwache | blocken 8 | Gelb wie Laternenlicht. Er hat noch nie zuerst zugeschlagen.
teil kyber dunkelschwert | Kern des Dunkelschwerts | schaden 5 blocken 4 | Tarre Vizsla war Mandalorianer und Jedi. Seitdem streiten beide, wem sie gehoert.

# ================= v2.79 Waffen mit Namen: benannt KEY ART TRAEGER | Name | Werte | Satz. Ohne Traeger = ein Fund =================
benannt ee3_boba WP_BOBA boba | EE-3 des Besten | schuss 3 | Der Schaft ist nachgeschnitzt, das Visier fremd. Er hat nie erklaert, warum er so selten danebenschiesst.
benannt westar_jango WP_JANGO jango | WESTAR-34 der Fetts | schuss 2 | Dallorianische Legierung, im Paar gebaut. Eine davon hat ein Kind geputzt.
benannt ll30_bane WP_DUAL_PISTOL cadbane cad_bane | Cad Banes LL-30 | schuss 2 | Zieh nicht zuerst. Das haben schon andere versucht.
benannt relby_bossk WP_FLECHETTE bossk | Bossks Relby-V10 | schuss 2 | Riecht nach Schuppen und kaltem Rauch. Gebaut, damit niemand stehen bleibt.
benannt mk_fennec WP_DISRUPTOR fennec | Fennecs Gewehr | schuss 3 | Sie zaehlt bis drei. Bei zwei ist es schon vorbei.
benannt bow_santo WP_BOWCASTER krrsantan | Krrsantans Bowcaster | schuss 3 tempo -2 | Man braucht zwei Haende, um sie zu spannen. Er brauchte eine.
benannt e11_desert WP_BLASTER | E-11 des Fahnenfluechtigen | schuss 2 | Die Dienstnummer ist abgefeilt, der Daempfer selbst gebaut. Er wollte nur noch leise gehen.
benannt bryar_ruusan WP_BRYAR_PISTOL | Bryar von Ruusan | schuss 4 | Aus einem abgesaegten Gewehr. Ein Farmersohn hat damit ein Imperium geaergert.
benannt z6_regen WP_Z6_ROTARY_CANNON | Z-6 aus Umbara | schuss 2 tempo -3 | In den Lauf ist ein Lachen geritzt. Der Klon, dem sie gehoerte, war laut, bis zuletzt.
benannt dc17m_kerben WP_CLONECOMMANDO | DC-17m mit vier Kerben | schuss 2 | Vier Kerben fuer vier Brueder. Die vierte ist frischer als die anderen.
benannt a280_scarif WP_REBELRIFLE | A280 aus Scarif | schuss 3 | Der Sand sitzt noch im Verschluss. Mehr ist von dem Trupp nicht zurueckgekommen.

# ================= v2.79 Laeufe und Visiere, die man sieht =================
teil lauf daempfer | Schalldaempfer | schuss 1 | Aus dem Auspuff eines Speeders gedreht. Der Nachbar hat nichts gehoert.
teil lauf kompensator | Muendungsbremse | schuss 3 | Schlitze links und rechts. Der Rueckstoss geht jetzt den anderen etwas an.
teil lauf praezision | Praezisionslauf | schuss 4 tempo -1 | Zu lang fuer jede Tuer. Genau richtig fuer das andere Ende der Strasse.
teil visier fernrohr | Zielfernrohr | schuss 3 | Drei Linsen, eine davon aus Dantooine-Glas. Durchsehen, ausatmen.
teil visier reflex | Reflexvisier | schuss 2 tempo 1 | Beide Augen offen lassen. Der Punkt findet dich schon.

# sicht ART KEY MODELL: was davon auf der Waffe sitzt (models/ow/aufsatz)
'''
sicht={'lauf':{'daempfer':'daempfer','kurz':'bremse','kompensator':'bremse','dl44':'bremse','westar':'bremse','ll30':'bremse','dh17':'bremse','lang':'langlauf','ee3':'langlauf','t21':'langlauf',
 'praezision':'langlauf','alt':'langlauf','gekuehlt':'rippen','mando':'rippen','dc15':'rippen','e11d':'rippen'},
 'visier':{'holo':'reflex','reflex':'reflex','isb':'reflex','bes':'reflex','fernrohr':'fernrohr','firepuncher':'fernrohr','jaeger':'fernrohr','phase2':'fernrohr','makro':'kasten','waerme':'kasten'}}
import re
for a in sicht:
    da=set(re.findall(rf'^teil {a} (\S+)',w,re.M))
    assert da==set(sicht[a]),(a,da^set(sicht[a]))
    w+=''.join(f'sicht {a} {k} {m}\n' for k,m in sicht[a].items())
open(f'{N}/werkbank.txt','w',encoding='latin-1',newline='\n').write(w)
l=open(f'{A}/lohn.txt',encoding='latin-1').read().rstrip('\n')
l+='''

# ================= v2.79 =================
#   leise N   Schuesse hoert man N % weniger weit   genau N  Schuesse streuen N % weniger
stueck kyber gereinigt fluss 10 funke 5
stueck kyber geblutet wut 35
stueck kyber gerissen auftakt 45
stueck kyber tempelwache haltung 15 dorn 20
stueck kyber dunkelschwert henker 14 welle 10
stueck waffe ee3_boba kette 6
stueck waffe westar_jango schnell 22
stueck waffe ll30_bane auftakt 60
stueck waffe relby_bossk wucht 4
stueck waffe mk_fennec henker 22 leise 40
stueck waffe bow_santo knall 6
stueck waffe e11_desert schnell 12 leise 50
stueck waffe bryar_ruusan genau 60 auftakt 40
stueck waffe z6_regen magazin 20
stueck waffe dc17m_kerben kette 7
stueck waffe a280_scarif wucht 8 genau 40
stueck lauf daempfer leise 60 schnell 8
stueck lauf kompensator genau 45
stueck lauf praezision genau 70
stueck lauf lang genau 30
stueck lauf kurz schnell 6
stueck visier fernrohr genau 60
stueck visier reflex genau 25 auftakt 15
stueck visier holo genau 25
stueck visier makro genau 35
topf blaster lauf daempfer visier fernrohr lauf kompensator visier reflex lauf praezision
'''
open(f'{N}/lohn.txt','w',encoding='latin-1',newline='\n').write(l)
# M58: Einschlaege und Explosionen im Holonetz unter Optionen, Kampfgefuehl
d=open(f'{A}/dialoge_dienste.txt',encoding='latin-1').read()
def eins(a,b):
    global d; assert d.count(a)==1,a; d=d.replace(a,b)
E_='einfuegen holo_droide start antwort '
eins(E_+'m_kampf | [Kampfgefuehl] Rueckprall, Schwung, Entwaffnen\n',E_+'m_kampf | [Kampfgefuehl] Rueckprall, Entwaffnen, Einschlaege\n')
z=E_+'m_kampf | Entwaffnen: zusaetzlich Richtungstasten wie in Movie Battles | kampfart entwaffnen 0\n'
eins(z,z+E_+'m_kampf | Einschlaege und Explosionen: wuchtig (UltimateWeapons) | kampfart einschlag 1\n'+E_+'m_kampf | Einschlaege und Explosionen: wie im Original | kampfart einschlag 0\n')
# v2.79b: Joel hat das Holonetz zweimal eingesprochen (Droide P und Droide F), Auswahl unter Optionen
z=E_+'m_flug | [Flug] Ereignisse unterwegs, ja oder nein\n'
eins(z,E_+'m_stimme | [Stimme] Welche Droiden-Stimme im Holonetz spricht\n'+z)
z='einfuegen holo_droide start knoten m_flug\n'
eins(z,'einfuegen holo_droide start knoten m_stimme\neinfuegen holo_droide start text Welche Stimme soll ich benutzen?\n'+E_+'ende | Stimme eins (Droide P) | kampfart holostimme 0\n'+E_+'ende | Stimme zwei (Droide F) | kampfart holostimme 1\n'+E_+'m_optionen | Zurueck.\n'+z)
open(f'{N}/dialoge_dienste.txt','w',encoding='latin-1',newline='\n').write(d)
