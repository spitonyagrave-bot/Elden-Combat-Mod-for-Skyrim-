# karten.py WA_BASIS CO_BASIS ZIEL: zzz_OpenWorld_Weltall.pk3 und zzz_OpenWorld_Coruscant.pk3 (nur Dateien, die die Shader und Karten wirklich brauchen; Schutz-Shader als letzte Datei)
import sys,os,re,zipfile
WA,CO,Z=sys.argv[1:4]
def lies(p): return open(p,'rb').read()
def pk(ziel,karte,basis,tex,shader,schutz,extra):
    sh=b''.join(lies(f'{basis}/shaders/{s}')+b'\n' for s in shader); genutzt=set()
    for m in re.finditer(rb'(?im)^\s*(?:map|clampmap|animmap)\s+(.+)$',sh):
        for w in m[1].split(): genutzt.add(re.sub(r'\.(tga|jpg|png)$','',w.decode().lower()))
    for m in re.finditer(rb'(?im)^\s*skyparms\s+(\S+)',sh): genutzt|={m[1].decode().lower()+'_'+x for x in('rt','lf','bk','ft','up','dn')} if m[1]!=b'-' else set()
    bsp=lies(f'{basis}/maps/{karte}.bsp'); eigene={m[1].decode().lower() for m in re.finditer(rb'(?im)^(textures/\S+|models/\S+|gfx/\S+)()',sh)} and {m[1].decode().lower() for m in re.finditer(rb'(?im)^((?:textures|models|gfx)/\S+)\s*$',sh)}
    im_bsp={w.decode().lower() for w in re.findall(rb'textures/[A-Za-z0-9_/]+',bsp)}
    n=0; weg=0
    with zipfile.ZipFile(ziel,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr(f'maps/{karte}.bsp',bsp)
        for f in sorted(os.listdir(f'{basis}/textures/{tex}')):
            s=f'textures/{tex}/{f}'; k=re.sub(r'\.(tga|jpg|png)$','',s.lower())
            if k in genutzt or (k in im_bsp and k not in eigene): z.write(f'{basis}/{s}',s); n+=1
            else: weg+=1
        for a,b in extra: z.write(a,b)
        for s in shader: z.write(f'{basis}/shaders/{s}',f'shaders/{s}')
        kopf=b'//"\n//*/\n'+b'}\n'*9
        z.writestr(f'shaders/{schutz}',kopf+sh)
        fehlt=[g for g in genutzt if g.startswith('textures/'+tex) and not any(os.path.exists(f'{basis}/{g}{e}') for e in('.tga','.jpg','.png'))]
    print(os.path.basename(ziel),os.path.getsize(ziel),'Texturen',n,'ungenutzt',weg,'fehlt',fehlt)
M=f'{WA}/models/ow/weltall'
pk(f'{Z}/zzz_OpenWorld_Weltall.pk3','ow_weltall',WA,'ow_wa',['ow_wa.shader','ow_weltall.shader'],'ow_wa_schutz.shader',[(f'{M}/{f}',f'models/ow/weltall/{f}') for f in sorted(os.listdir(M))])
J=f'{CO}/models/ow/jaeger'
pk(f'{Z}/zzz_OpenWorld_Coruscant.pk3','ow_coruscant',CO,'ow_co',['ow_co.shader','ow_jaeger.shader'],'ow_co_schutz.shader',[(f'{J}/{f}',f'models/ow/jaeger/{f}') for f in sorted(os.listdir(J))]+[(f'{CO}/coruscant.txt','openworld/coruscant.txt')])
