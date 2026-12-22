import sys; sys.path.insert(0,'/tmp/w')
from ren import *; from bake import OUT,T; import pickle
FIG,SH=pickle.load(open('/tmp/w/fig.pkl','rb')); GL={d:Glm(OUT+f'models/players/{d}/model.glm') for d in('ow_z_a','ow_z_b')}
STO={'torso':(122,104,84),'l_leg':(96,86,74),'chest_armor':(110,100,88),'accessories':(105,92,75),'basic_hand':(190,150,120)}
def res(p):
    n=p.split('/')[-1]
    if n in SH: b,c=SH[n]; return flat(STO[b.split('/')[-1]]),tuple(c*2)
    return tex(T+n+'.jpg',512),(1.1,1.1,1.1)
def fig(f,W=200,H=420,box=(0,8,6),yaw=0,frame=15460): return draw(GL[f[1]],{k.lower():res(v) for k,v in f[3].items()},frame,box=box,W=W,H=H,yaw=yaw)
if __name__=='__main__':
    for part,sps in(('1',FIG[:30]),('2',FIG[30:])):
        c=12; r=-(-len(sps)//c); sh=Image.new('RGB',(170*c,390*r))
        for i,f in enumerate(sps): sh.paste(fig(f,170,390,(0,8,5.6),yaw=18),(i%c*170,i//c*390))
        sh.save(f'/tmp/w/p{part}.png')
