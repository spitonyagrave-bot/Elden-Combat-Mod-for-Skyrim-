import re
P='/tmp/neu/pk/openworld/'
def rd(f): b=open(P+f,'rb').read().decode('latin1'); return b.replace('\r\n','\n'), '\r\n' in b
def wr(f,s,c): open(P+f,'wb').write((s.replace('\n','\r\n') if c else s).encode('latin1'))
s,c=rd('quests_raven.txt')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
a=s.index('station 1 spur | Eine Lichtschwertnarbe'); b=s.index('station 1 ziel | @sz_exil2_ziel')
s=s[:a]+'''station 1 spur | Eine Lichtschwertnarbe im Stein. Frisch. @sz_exil2_narbe
station 1 kampf | Purge Trooper durchsuchen die grosse Halle.
station 1 patrouille | Eine Streife bewacht den Gang zu den Schlafkammern. Ausser Sicht bleiben.
station 1 spur | Die Kammern der Juenglinge. Jemand hat hier vor Kurzem geschlafen. @sz_exil2_kammer
station 1 sabotage | Beide Stoersender sind zerstoert. Das Signal ist wieder klar. @sz_exil2_stoerer
station 1 terminal | Das Leuchtfeuer. @sz_exil2_kenobi
station 1 halten | Sie kommen! Halte die grosse Halle.
station 1 spur | Das alte Archiv am Garten. Die Regale sind leer. @sz_exil2_archiv
'''+s[b:]
wr('quests_raven.txt',s,c)
s,c=rd('szenen.txt')
rep('szene sz_exil2_kenobi\n','''szene sz_exil2_kammer
wann sicht
kamera spieler schulter
sag spieler als Du | Kleine Betten. Hier haben Juenglinge geschlafen, lange vor dem Krieg.
kamera spieler nah
sag spieler als Du | Die Asche ist noch warm. Jemand hat hier uebernachtet. Er ist weitergezogen.
titel ^3EINSATZ:^7 Etwas stoert das Signal. Suche in der Kammer im Norden der Halle.
ende

szene sz_exil2_stoerer
wann fertig
kamera spieler nah
sag spieler als Du | Jetzt hoere ich es klar. Das Leuchtfeuer steht in der Werkstatt, gleich beim Eingang.
titel ^3EINSATZ:^7 Zum Leuchtfeuer in der Werkstatt.
ende

szene sz_exil2_archiv
wann sicht
kamera spieler schulter
sag spieler als Du | Das Archiv. Alles fort. Der Orden hat mitgenommen, was er konnte.
kamera spieler nah
sag spieler als Du | Schwere Stiefel, draussen im Garten. Er wartet auf mich.
titel ^3EINSATZ:^7 Der Purge-Kommandant steht am Ende des Gartens.
ende

szene sz_exil2_kenobi
''')
wr('szenen.txt',s,c)
def st(n,t): open(P+'rm_%s_stationen.txt'%n,'wb').write(t.replace('\n','\r\n').encode())
st('exil2','''# Dantooine, Jedi-Enklave: Orte aus der Karte gemessen (v2.56)
start 576 -2528 10 90
station 288 -1568 33
station 211 -688 49
station -1211 -880 190
zweit -1211 -1400 201
station -864 -1296 201
station 0 110 33
zweit 0 400 33
station -106 -1839 33
objekt -117 -1894 34
station 60 -388 49
station 2592 200 353
ziel 4568 -1104 353
''')
st('exil3','''# Bespin, Wolkenstadt: Orte aus der Karte gemessen (v2.56): Landeplattform, Bar, Strasse, Galerie, Westplattform
start 1123 -1275 -50 180
station -1281 -3781 153
station -717 -2533 153
station -901 -725 -39
zweit -1413 -725 -39
station -1541 -725 -39
ziel -3589 -725 -55
''')
st('exil4','''# Hondos Asteroid: Orte aus der Karte gemessen (v2.56): Hangar, Zellengang, Roehre, Versammlungshalle
start -2801 -9376 12 90
station -2801 -8281 25
station -1262 -6492 25
station -2801 -6105 25
zweit -2801 -7300 25
station -2020 -4615 25
zweit -2680 -3700 25
ziel -2720 -2656 12
''')
