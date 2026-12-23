import sys; sys.path.insert(0,'/tmp/z')
from dance import *
S=np.sin
def tanz(t,st):
    """t seconds, st 0..3 -> bone angles (a0,a1,a2), body yaw"""
    w=2*np.pi/(2.4,2.0,2.8,2.2)[st]; a=w*t+st*1.7; o={}
    s=S(a); s2=S(2*a); c=np.cos(a)
    hip=9*s; o['pelvis']=(4*np.cos(2*a),9*c,hip)
    # legs stay under the body, the free side bends its knee
    kr=max(0,s)*16; kl=max(0,-s)*16
    o['rfemuryz']=(-kr-4*np.cos(2*a),9*c,hip); o['lfemuryz']=(-kl-4*np.cos(2*a),9*c,hip)
    o['rtibia']=(kr*1.9,0,0); o['ltibia']=(kl*1.9,0,0)
    o['lower_lumbar']=(-3*np.cos(2*a),-6*c,-hip*1.1); o['upper_lumbar']=(0,-6*c,-hip*.5); o['thoracic']=(-3,-5*c,hip*.5)
    o['cervical']=(0,3*c,3*s); o['cranium']=(-3,6*S(a/2),4*s)
    # arms glide between "out to the side" and "over the head", never both the same way
    u=.5+.5*S(a/4+st); v=.5+.5*S(a/4+st+(np.pi if st%2 else .9))
    wr=18*s2; 
    o['rhumerus']=(0,-10*s,62+72*u+6*s); o['lhumerus']=(0,-10*s,-(62+72*v)+6*s)
    o['rradius']=(-12*(1-u),0,18+42*u+8*s2); o['lradius']=(-12*(1-v),0,-(18+42*v)+8*s2)
    o['rhand']=(0,wr,10*s); o['lhand']=(0,-wr,10*s)
    p=(t+st*3)%13; yaw=0
    if p<2.6: x=p/2.6; yaw=360*x*x*(3-2*x)
    return o,yaw
if __name__=='__main__':
    from prev import *
    rows=[]
    f=[x for x in FIG if x[0]=='ow_z_duros_1'][0]
    sh=Image.new('RGB',(170*12,400*3))
    sk={k.lower():res(v) for k,v in f[3].items()}
    for r,(st,fr) in enumerate(((0,15460),(1,15460),(2,14794))):
        for i in range(12):
            o,y=tanz(3+i*.4+(0 if r!=1 else 1.2),st); sh.paste(draw(GL[f[1]],sk,pose=pose(fr,o),yaw=y,box=(0,10,5.2),W=170,H=400),(i*170,r*400))
    sh.save('d.png')
