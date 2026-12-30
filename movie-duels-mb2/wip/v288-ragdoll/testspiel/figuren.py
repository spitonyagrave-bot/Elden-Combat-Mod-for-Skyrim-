# figuren.py : echtes Skelett und echtes Modell (chagrians.pk3) ins Testspiel, dazu eine Ersatz-animation.cfg.
# Bildnummern mit Strichfiguren aus der GLA gesucht (Bild 0..21375). Danach r1..r4 loeschen.
import zipfile,re,os,glob
Z=zipfile.ZipFile('/mnt/project-files/spieldateien/figuren/chagrians.pk3')
B='/home/user/work/rmd/base/models/players/'
N='models/players/chag_male/'
for n in Z.namelist():
    if n.startswith(N) and not n.endswith('/'):
        os.makedirs(B+'chag_male',exist_ok=True); open(B+'chag_male/'+n[len(N):],'wb').write(Z.read(n))
open(B+'_humanoid/_humanoid.gla','wb').write(Z.read(N+'_humanoid.gla')); os.remove(B+'chag_male/_humanoid.gla')
for m in 'jedi_hf jedi_hm jedi_tf kyle stormtrooper'.split():
    open(B+m+'/model.glm','wb').write(Z.read(N+'model.glm'))
    s=Z.read(N+'model_default.skin').decode('latin-1')
    if m in('stormtrooper','kyle'): s=Z.read(N+'model_sith.skin').decode('latin-1')
    open(B+m+'/model_default.skin','w').write(s)
a=open('/home/user/work/ow/code/game/anims.h',encoding='latin-1').read()
an=list(dict.fromkeys(re.findall(r'^\s*((?:BOTH|TORSO|LEGS|FACE)_\w+)',a,re.M)))
S=15040
def wert(x):
    if x.startswith('BOTH_RIGHTHANDCHOPPEDOFF'): return 3990,70,-1,20
    if x=='BOTH_FALLDEATH1INAIR': return 3720,4,0,8
    if x.startswith('BOTH_DEATH'): return 3490,50,-1,20
    if x.startswith('BOTH_KNOCKDOWN'): return 3490,50,-1,20
    if x.startswith('BOTH_GETUP'): return 4130,10,-1,20
    if x.startswith('BOTH_WALK'): return 15880,60,0,20
    if x.startswith('BOTH_RUN'): return 1650,20,0,20
    if x.startswith('TORSO_WEAPONREADY') or x.startswith('BOTH_ATTACK'): return 15320,2,0,10
    if x.startswith('FACE_'): return 0,1,0,20
    if re.match(r'BOTH_[ASTRBPDVHK]\d_',x): return 15080,8,-1,20
    return S,1,0,20
open(B+'_humanoid/animation.cfg','w').write('\n'.join('%s %d %d %d %d'%((x,)+wert(x)) for x in an))
