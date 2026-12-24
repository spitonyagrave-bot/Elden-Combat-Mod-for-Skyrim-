# schreibt Testlaeufe je Mission: G.py AUS QUEST "ZUSTAND|BEFEHLE|NAME[@KNOTEN]|BILDER" ...   Bilder waehrend der Szene, danach Dialog
import sys
aus, quest, *z = sys.argv[1:]
o = ['con_notifytime 0', 'seta ow_aera 2', 'seta ow_fraktion 1', 'wait 100']
for i, x in enumerate(z):
    st, bef, dia, n = (x.split('|') + ['', '', ''])[:4]
    if bef: o.append(f'ow_tcmd "{bef}"')
    if st != '-': o.append(f'ow_tcmd "quest {quest} {st}"')
    for k in range(int(n or 4)): o += ['wait 90', f'screenshot s{i}{k}']
    if dia: o += [f'ow_tdia "{dia.split("@")[0]}" "figur {dia.split("@")[1]}"', 'wait 25', f'screenshot s{i}d', 'ow_tmenu ende 0', 'wait 10']
o += ['ow_twer', 'wait 20', 'quit']
open(aus, 'w').write('\n'.join(o) + '\n')
