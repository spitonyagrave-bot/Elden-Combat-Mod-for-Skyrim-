# Baut die fertige zzz_Sternkarte.pk3 ohne Installer (30.12.2026): das Spielmenue von Movie Duels aus Joels alter zzz_Sternkarte.pk3, ohne die alten
# Sternkarten-Menues, dazu sternkarte.menu und die Bilder.  python3 -I fertig.py spieldateien/zzz_Sternkarte.pk3 Paket-Ordner/Sternkarte-neu/dateien AUSGABE.pk3
import sys,zipfile,os,re
alt,q,aus=sys.argv[1:4]; t=zipfile.ZipFile(alt).read('ui/ingame.menu').decode('latin-1')
i=t.index('name "sternkarte"'); i=t.rindex('menuDef',0,i); kopf=t[:i]; kopf=kopf[:len(kopf.rstrip())]
k=kopf.split('\n')
while k and k[-1].strip().startswith('//'): k.pop()
kopf='\n'.join(k); m=open(q+'/sternkarte.menu',encoding='utf-8-sig').read()
neu=kopf+'\r\n'+m+'\r\n}\r\n'
o=re.sub(r'"[^"\n]*"|//[^\n]*','',neu); assert o.count('{')==o.count('}'),(o.count('{'),o.count('}')); assert 'ingameMainMenu' in kopf and 'sternkarte' not in kopf.lower().replace('uimenu sternkarte','')
z=zipfile.ZipFile(aus,'w',zipfile.ZIP_DEFLATED); z.writestr('ui/ingame.menu',neu.encode('latin-1','replace'))
for r,_,fs in os.walk(q+'/gfx'):
    for f in sorted(fs): p=os.path.join(r,f); z.write(p,os.path.relpath(p,q).replace(os.sep,'/'))
z.close(); print(len(kopf),len(neu),re.findall(r'name +"?(sternkarte\w*)',neu),len(z.namelist()))
