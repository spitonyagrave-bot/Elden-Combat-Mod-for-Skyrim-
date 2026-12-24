# G72.py AUS "Kopfbefehle;..." SCHRITT...   Schritt: rede NAME@DLG wahl1/wahl2 | cmd BEFEHL | w N | bild NAME | mission WORT | kon ZEILE
import sys
o=['con_notifytime 0']+[x for x in sys.argv[2].split(';') if x]+['wait 100']
for s in sys.argv[3:]:
    a,_,r=s.partition(' ')
    if a=='rede':
        n,_,w=r.partition(' | '); n,d=n.split('@')
        o+=[f'ow_tdia "{n}" "figur {d}"','wait 8','ow_tmenu liste x']
        for x in w.split(' / '): o+=[f'ow_tmenu wahl "{x}"','wait 6']
    elif a=='ab':
        for k in range(int(r)): o+=['ow_tab','wait 130','ow_tkill','wait 5','ow_tab x','wait 90']
        o+=['wait 60','ow_tab','wait 160']
    elif a=='cmd': o.append(f'ow_tcmd "{r}"')
    elif a=='w': o.append(f'wait {r}')
    elif a=='bild': o.append(f'screenshot {r}')
    elif a=='mission': o.append(f'ow_mission {r}')
    else: o.append(r)
open(sys.argv[1],'w').write('\n'.join(o+['wait 10','quit'])+'\n')
