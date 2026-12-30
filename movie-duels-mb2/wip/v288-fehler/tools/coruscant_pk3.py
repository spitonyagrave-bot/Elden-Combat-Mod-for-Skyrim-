# coruscant_pk3.py: neue Karte und Daten in das Paket aus v2.87, Texturen und Shader bleiben
import zipfile,re,os; B0='/home/user/work/co/base'
A='/mnt/project-files/spieldateien/zzz_OpenWorld_Coruscant.pk3'; Z='/tmp/kneu/zzz_OpenWorld_Coruscant.pk3'; B='/home/user/work/co/base'
TXT=open(B0+'/coruscant.txt','rb').read(); bsp=open(B+'/maps/ow_coruscant.bsp','rb').read(); a=zipfile.ZipFile(A); n=[i.filename for i in a.infolist()]
tex=lambda b:{w.decode() for w in re.findall(rb'(?:textures|models)/[A-Za-z0-9_/]+',b)}
print('neu in Karte',tex(bsp)-tex(a.read('maps/ow_coruscant.bsp')),'letzte',n[-1],len(bsp),len(a.read('maps/ow_coruscant.bsp')))
for p in('shaders/ow_co.shader','coruscant.txt'):
    if os.path.exists(f'{B}/{p}'): print(p,open(f'{B}/{p}','rb').read()==a.read('openworld/'+p if p=='coruscant.txt' else p))
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    for i in n: z.writestr(i,bsp if i=='maps/ow_coruscant.bsp' else TXT if i=='openworld/coruscant.txt' else a.read(i))
