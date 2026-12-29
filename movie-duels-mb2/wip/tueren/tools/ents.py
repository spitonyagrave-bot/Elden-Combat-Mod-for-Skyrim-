# ents.py KARTE.bsp: entities of a map, doors with their boxes
import struct,sys,re
d=open(sys.argv[1],'rb').read(); L=[struct.unpack('<ii',d[8+8*i:16+8*i]) for i in range(18)]
e=d[L[0][0]:L[0][0]+L[0][1]].decode('latin-1')
M=[struct.unpack('<6f4i',d[L[7][0]+40*i:L[7][0]+40*i+40]) for i in range(L[7][1]//40)]
from collections import Counter
c=Counter(); print('Welt',[round(x) for x in M[0][:6]])
for b in re.findall(r'\{([^{}]*)\}',e):
    k=dict((a.lower(),v) for a,v in re.findall(r'"([^"]*)"\s+"([^"]*)"',b)); n=k.get('classname','?'); c[n]+=1
    if 'model' in k and k['model'].startswith('*'):
        m=M[int(k['model'][1:])]; 
        if n in('func_door','func_usable','func_static','trigger_teleport','func_wall','func_breakable','func_door_rotating','func_plat','func_glass') or len(sys.argv)>2: print(n,[round(x) for x in m[:6]],{a:v for a,v in k.items() if a in('targetname','target','angle','spawnflags','origin')})
    elif n.startswith('info_player') : print(n,k.get('origin'),k.get('angle'))
print(dict(c))
