import sys; sys.path.insert(0,'/tmp/z')
from ren import *
g=Glm('/tmp/z/ow_z_merc.glm'); ix={h['name']:i for i,h in enumerate(g.h)}
for l in range(g.nl):
  for n in('head_duros','face_duros','head_goggs','mouth_gotal2','head_gotal2','head_kubaz'):
    s=g.lods[l][ix[n]]; p,q,w,b=vert(s); print(l,n,len(p),q.min(0).round(1),q.max(0).round(1),[G.b[k]['name'] for k in s['refs']])
from bake import T
sk=lambda *n:{k:(tex(T+'duros1.jpg'),(1.1,)*3) for k in n}
im=Image.new('RGB',(1200,400))
for i,y in enumerate((0,40,90)): im.paste(draw(g,sk('head_duros','face_duros'),15460,yaw=y,W=400,H=400,box=(0,34,25)),(i*400,0))
im.save('kd0.png')
