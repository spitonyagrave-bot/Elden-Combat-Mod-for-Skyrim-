# G82.py: je druck ein Ablauf nach /tmp/g/NAME.cfg. G82.py KARTE [quest_ab ...]
import sys,re
K=sys.argv[1]; nur=sys.argv[2:]; namen=[]
for z in open('/tmp/pk/openworld/druck.txt',encoding='latin-1'):
    if not z.startswith('druck '): continue
    w=z.split('|')[0].split(); n=f'{w[1][3:]}_{w[2]}'
    if nur and n not in nur: continue
    o=['con_notifytime 0','wait 90','helpusobi 1','god','wait 30',f'ow_druck hier {w[1]} {w[2]}','wait 40','ow_tende','wait 40','ow_tende','wait 60','ow_tende','wait 60','ow_druck','wait 50',f'screenshot {n}_a']
    for i in range(44):
        o+=['ow_tende','ow_druck tot','wait 6','ow_druck hin','wait 3','+use','wait 96','-use','ow_druck boss 260','wait 14']
        if i%9==5: o+=[f'screenshot {n}_{i:02d}']
    o+=['ow_druck','wait 60','ow_tende','ow_druck',f'ow_twert dr_{w[1][3:]}_{w[2]} dr_wurf','quit']
    open(f'/tmp/g/{n}.cfg','w').write('\n'.join(o)+'\n'); open(f'/tmp/g/{n}.karte','w').write(K); namen.append(n)
print(' '.join(namen))
