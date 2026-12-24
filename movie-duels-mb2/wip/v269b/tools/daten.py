# v2.69b: haengt die Kostueme an die Daten von v2.69. daten.py QUELLE(openworld v2.69) ZIEL(openworld)
import os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True)
rd = lambda p: open(p, encoding='latin-1', newline='').read().replace('\r\n', '\n')
def wr(n, t): open(f'{Z}/{n}', 'w', encoding='latin-1', newline='\n').write(t)
w = rd(f'{Q}/werkbank.txt'); assert 'kostuem' not in w
wr('werkbank.txt', w.rstrip('\n') + '\n' + rd(f'{D}/daten/werkbank_dazu.txt'))
t = rd(f'{Q}/dialoge_dienste.txt')
for alt, neu in (
    ('antwort kleidung | Einen Guertel (240 Credits) | credits -240; werkbank fund guertel\n',
     'antwort kleidung | Eine ganze Uniform, ungestellte Fragen inklusive (450 Credits) | credits -450; werkbank fund kostuem\n'),
    ('antwort teile | Etwas Altes, frag nicht (400 Credits) | credits -400; werkbank fund relikt\n',
     'antwort teile | Etwas zum Anziehen, mit Rangabzeichen (500 Credits) | credits -500; werkbank fund kostuem\n')):
    assert t.count(alt) == 1; t = t.replace(alt, alt + neu)
wr('dialoge_dienste.txt', t)
wr('senat.txt', rd(f'{Q}/senat.txt').rstrip('\n') + '\n' + rd(f'{D}/daten/senat_dazu.txt'))
# Gemessene Plaetze (Hauptquartier, Gang ueber der Cantina)
def ersetze(datei, paare):
    t = rd(f'{Q}/{datei}')
    for a, b in paare: assert t.count(a) == 1, (datei, a); t = t.replace(a, b)
    wr(datei, t)
ersetze('quests_dienst.txt', (
    ('JKG_ImperialBase wache keine ab 1 bis 5 einzig heisst Ausbilder Brokk', 'JKG_ImperialBase wache keine ab 1 bis 5 einzig bei -300 330 -134 10 heisst Ausbilder Brokk'),
    ('JKG_ImperialBase wache keine ab 1 bis 5 einzig nahe ia_brokk heisst TK-0007', 'JKG_ImperialBase wache keine ab 1 bis 5 einzig bei -300 240 -134 45 heisst TK-0007'),
    ('2010_16a wache keine ab 3 bis 5 einzig heisst Vermietungsdroide', '2010_16a wache keine ab 3 bis 5 einzig bei -3420 -1240 274 180 heisst Vermietungsdroide'),
    ('2010_16a wache keine ab 4 bis 5 einzig nahe is_wirt heisst Der Mann', '2010_16a wache keine ab 4 bis 5 einzig bei -4050 -1592 236 0 heisst Der Mann')))
ersetze('JKG_ImperialBase.txt', (
    ('held ImpCommander|ImpOfficer wache imperium name kommandant heisst', '# v2.69b: im Rundbunker am Pult gegenueber der Tuer, gemessen\nplatz ImpCommander|ImpOfficer 100 60 -158 135 wache imperium name kommandant heisst'),))
ersetze('dienst.txt', (
    ('platz hq | im_brokk | stofficer,ImpOfficer | Ausbilder Brokk | | |', 'platz hq | im_brokk | stofficer,ImpOfficer | Ausbilder Brokk | | -300 330 -134 10 | braucht nicht quest rm_impaus aktiv'),
    ('platz hq | im_fund | ImpWorker,ow_z_beamter_m2 | Fundbuero, Obergefreiter Till | | |', 'platz hq | im_fund | ImpWorker,ow_z_beamter_m2 | Fundbuero, Obergefreiter Till | | -480 20 -166 45 |'),
    ('Protokolldroide 4-TR | im_fund | |', 'Protokolldroide 4-TR | | -400 10 -166 70 |'),
    ('platz hq | im_bursche | stormtrooper | Dein Bursche, TK-2205 | | |', 'platz hq | im_bursche | stormtrooper | Dein Bursche, TK-2205 | | -60 -80 -158 45 |'),
    ('platz hq | dn_verwalter | ImpOfficer,stofficer | Stabsschreiber Fenn | | |', 'platz hq | dn_verwalter | ImpOfficer,stofficer | Stabsschreiber Fenn | | -40 60 -158 45 |')))
import shutil; shutil.copy(f'{D}/daten/razzia_orte.txt', f'{Z}/razzia_orte.txt')
# Pruefung: jedes Kostuem hat eine Figur, alles passt in die Felder des Spiels
teile, figur = {}, {}
for z in rd(f'{D}/daten/werkbank_dazu.txt').split('\n'):
    if z.startswith('teil '):
        f = [x.strip() for x in z.split('|')]; k = f[0].split()[2]
        assert len(f) == 4 and k not in teile and len(k) < 28 and len(f[1]) < 48 and len(f[3]) < 180 and z.isascii(), z
        teile[k] = f
    elif z.startswith('figur '):
        f = z.split(); assert f[1] not in figur and len(f[2]) < 96 and set(f[4]) <= set('123'), z
        assert f[3] in ('republik', 'separatisten', 'imperium', 'rebellen', 'jedi', 'sith', 'hutten', 'bande'), z
        figur[f[1]] = f
assert set(teile) == set(figur), set(teile) ^ set(figur)
print('Kostueme:', len(teile), ' Teile gesamt:', sum(z.startswith('teil ') for z in open(f'{Z}/werkbank.txt', encoding='latin-1')))
