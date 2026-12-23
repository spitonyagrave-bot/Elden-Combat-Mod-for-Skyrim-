import struct,zipfile,re,os
z=zipfile.ZipFile('/mnt/project-files/spieldateien/zzz_OpenWorld_Zivilisten.pk3'); g=z.read('models/players/ow_z_a/model.glm')
print(struct.unpack('<ii',g[:8]),g[8:72].split(b'\0')[0],g[72:136].split(b'\0')[0],struct.unpack('<iiiiiii',g[136:164]))
NB=struct.unpack('<i',g[140:144])[0]
names='''model_root pelvis Motion lfemurYZ lfemurX ltibia ltalus rfemurYZ rfemurX rtibia rtalus lower_lumbar upper_lumbar thoracic cervical cranium ceyebrow jaw lblip2 leye rblip2 ltlip2 rtlip2 reye rclavical rhumerus rhumerusX rradius rradiusX rhand r_d1_j1 r_d1_j2 r_d2_j1 r_d2_j2 r_d4_j1 r_d4_j2 rhang_tag_bone lclavical lhumerus lhumerusX lradius lradiusX lhand l_d4_j1 l_d4_j2 l_d2_j1 l_d2_j2 l_d1_j1 l_d1_j2 ltail rtail lhang_tag_bone face'''.split()
names+=['x%d'%i for i in range(NB-len(names))]; names=names[:NB]
F=12; idm=struct.pack('<12f',1,0,0,0,0,1,0,0,0,0,1,0)
sk=b'';off=[]
base=4*NB
for i,n in enumerate(names):
    ch=list(range(1,NB)) if i==0 else []
    off.append(base+len(sk)); sk+=n.encode().ljust(64,b'\0')+struct.pack('<Ii',0,-1 if i==0 else 0)+idm+idm+struct.pack('<i',len(ch))+struct.pack('<%di'%max(1,len(ch)),*(ch or [0]))
skel=struct.pack('<%di'%NB,*off)+sk
H=100; ofsSkel=H+4*NB
# engine: offsets directly behind the header, relative to the end of the header
ofsF=H+len(skel); fr=b'\0\0\0'*NB*F; fr+=b'\0'*((-len(fr))%4); ofsP=ofsF+len(fr)
pool=struct.pack('<7H',49149,32766,32766,32766,32768,32768,32768)+b'\0\0'
end=ofsP+len(pool)
h=b'2LGA'+struct.pack('<i',6)+b'models/players/_humanoid/_humanoid'.ljust(64,b'\0')+struct.pack('<fiiiiii',1.0,F,ofsF,NB,ofsP,ofsSkel,end)
print(len(h)); assert len(h)==H
B='../base/'
gla=h+skel+fr+pool
os.makedirs(B+'models/players/_humanoid',exist_ok=True); open(B+'models/players/_humanoid/_humanoid.gla','wb').write(gla)
a=open('/home/user/work/md/code/game/anims.h',encoding='latin-1').read(); an=re.findall(r'^\s*((?:BOTH|TORSO|LEGS|FACE)_\w+)',a,re.M); 
open(B+'models/players/_humanoid/animation.cfg','w').write('\n'.join('%s 0 10 -1 20'%n for n in dict.fromkeys(an))); print(len(an))
for m in open('modelle.txt').read().split():
    os.makedirs(B+'models/players/'+m,exist_ok=True); open(B+f'models/players/{m}/model.glm','wb').write(g); open(B+f'models/players/{m}/model_default.skin','w').write('hips,*white\ntorso,*white\nhead,*white\n')
