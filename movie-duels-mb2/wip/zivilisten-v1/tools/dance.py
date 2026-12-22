from mk import *
def a2a(p,y,r):
    p,y,r=np.radians([p,y,r]);sp,cp,sy,cy,sr,cr=np.sin(p),np.cos(p),np.sin(y),np.cos(y),np.sin(r),np.cos(r)
    f=[cp*cy,cp*sy,-sp]; ri=[-sr*sp*cy+cr*sy,-sr*sp*sy-cr*cy,-sr*cp]; u=[cr*sp*cy+sr*sy,cr*sp*sy-sr*cy,cr*cp]
    return np.array([f,[-v for v in ri],u]).T
def ov(bone,a):  # angles as given to SetBoneAngles with POSITIVE_X, NEGATIVE_Y, NEGATIVE_Z
    b=G.b[G.ix[bone]]; R=np.eye(4); R[:3,:3]=a2a(a[0],a[2],a[1])
    return h4(b['base'])@R@h4(b['inv'])
FACE=[]
_l=Gla.local
def loc(s,f):
    M=_l(s,f)
    for k in FACE: M[k]=np.eye(4)
    return M
Gla.local=loc
def pose(f,o): return G.pose(f,{k:ov(k,v) for k,v in o.items()})
if __name__=='__main__':
    for bn in ['pelvis','lower_lumbar','thoracic','cranium','rhumerus','rradius','rhand','lhumerus','lradius','lhand','lfemuryz','rfemuryz','ltibia','rtibia']:
        k=G.ix[bn]; base=G.pose(15460)[k]
        r=[]
        for e in ((20,0,0),(0,20,0),(0,0,20)):
            D=(pose(15460,{bn:e})[k]@np.linalg.inv(base))[:3,:3]; ax=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]]); r.append((ax/np.linalg.norm(ax)).round(2).tolist())
        print(bn,r)
    from show import body,tex,D,one
    g=Glm('/tmp/w/ow_z_merc.glm'); s=body('brown','brown',False,False); s['head_duros']=s['face_duros']=(tex(D+'durosb.png'),one)
    sh=Image.new('RGB',(260*8,420))
    for i,f in enumerate([7635,11879,13055,14794,15000,15460,15626,18343]): sh.paste(draw(g,s,f,box=(0,8,6)),(i*260,0))
    sh.save('s.png')
