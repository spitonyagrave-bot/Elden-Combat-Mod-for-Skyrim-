# Ersatzfiguren fuer das Testspiel: jeder Typname aus den Daten bekommt ein vorhandenes Modell. npcs.py ORDNER ZIEL
import re, sys, glob
n = set()
for f in glob.glob(sys.argv[1] + '/ensembles*.txt') + [sys.argv[1] + '/quests_galaxis.txt', sys.argv[1] + '/quests_legenden.txt', sys.argv[1] + '/druck.txt']:
    for z in open(f, encoding='latin-1'):
        w = z.split()
        if len(w) > 2 and w[0] in ('typen', 'figur'):
            for x in w[1:4]: n |= {y for y in x.split('|') if re.match(r'^[A-Za-z][A-Za-z0-9_]{2,}$', y)} if '|' in x or w[0] == 'figur' else set()
        if z.startswith(('druck', 'takt', 'freund')): n |= {y for x in z.split('|') for y in x.strip().split(',') if re.match(r'^[A-Za-z][A-Za-z0-9_]{3,}$', y)}
n -= {'alle', 'klon', 'imperium', 'order66', 'steht'}
print(len(n))
n = {k for k in n if not k.startswith(('ow_z', 'ow_deng', 'ow_ig88', 'ow_zuck', 'ow_4lom', 'ow_jaeger'))}
open(sys.argv[2], 'w').write('\n'.join('%s\n{\nplayerModel %s\nweapon %s\nhealth 60\nplayerTeam %s\nenemyTeam TEAM_ENEMY\nclass CLASS_%s\nrank lt\nsnd stormtrooper\nwalkSpeed 55\nrunSpeed 200\naim 3\n}' %
    (k, 'stormtrooper' if re.search('troop|clo_|ST_|Imp', k) else 'jedi_hf' if re.search('padme|fennec|female', k) else 'jedi_hm', 'WP_NONE' if re.search('Merch|kid|young', k) else 'WP_BLASTER', 'TEAM_NEUTRAL', 'STORMTROOPER' if 'troop' in k else 'REBEL') for k in sorted(n)) + '\n')
