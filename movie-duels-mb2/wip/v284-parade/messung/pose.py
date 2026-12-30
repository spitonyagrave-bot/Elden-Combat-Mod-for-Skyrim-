# animation.cfg fuer das echte Skelett: erst nur zum Eichen (alle Anims = ein Bild), spaeter nach Klingenrichtung
import re,sys,shutil
B='/home/user/work/rmd/base/models/players/_humanoid/'
a=open('/home/user/work/ow/code/game/anims.h',encoding='latin-1').read(); an=list(dict.fromkeys(re.findall(r'^\s*((?:BOTH|TORSO|LEGS|FACE)_\w+)',a,re.M)))
shutil.copy('/tmp/gla/c/models/players/chag_male/_humanoid.gla',B+'_humanoid.gla')
n=int(sys.argv[1]);L=int(sys.argv[2])
open(B+'animation.cfg','w').write('\n'.join('%s %d %d 0 20'%(x,n,L) for x in an))
