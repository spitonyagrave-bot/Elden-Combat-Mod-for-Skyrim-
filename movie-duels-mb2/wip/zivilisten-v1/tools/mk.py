import sys; sys.path.insert(0,'/tmp/w')
from ren import *; import copy
def save(g,path,name):
    out=bytearray(); ns=len(g.h); nl=len(g.lods)
    hb=[]
    for h in g.h:
        ch=h['ch']; hb.append(struct.pack('<64sI64s3i',h['name'].encode(),h['flags'],h['shader'].encode(),0,h['parent'],len(ch))+struct.pack('<%di'%len(ch),*ch))
    off=[];p=ns*4
    for b in hb: off.append(p); p+=len(b)
    hier=struct.pack('<%di'%ns,*off)+b''.join(hb)
    oS=164; oL=164+len(hier)   # ofsSurfHierarchy = first hierarchy record
    lods=b''
    lb=[]
    pos=oL
    for L in g.lods:
        sb=[]
        for i,s in enumerate(L):
            nv,nt,refs=s['nv'],s['nt'],s['refs']
            ot=40; ov=ot+12*nt; orr=ov+40*nv; oe=orr+4*len(refs)
            sb.append([nv,ov,nt,ot,len(refs),orr,oe,s])
        so=[];p=ns*4
        for x in sb: so.append(p); p+=x[6]
        tot=4+p; b=struct.pack('<i',tot)+struct.pack('<%di'%ns,*so)
        body=[]
        cur=pos+4+ns*4
        for i,x in enumerate(sb):
            nv,ov,nt,ot,nr,orr,oe,s=x
            body.append(struct.pack('<10i',0,i,-cur,nv,ov,nt,ot,nr,orr,oe)+s['tri'].astype('<i4').tobytes()+s['v'].tobytes()+s['uv'].astype('<f4').tobytes()+struct.pack('<%di'%nr,*s['refs']))
            cur+=oe
        b+=b''.join(body); lb.append(b); pos+=len(b)
    data=b''.join(lb); end=oL+len(data)
    hd=struct.pack('<4si64s64s7i',b'2LGM',6,name.encode(),g.anim.encode(),0,g.nb,nl,oL,ns,oS+ns*4,end)
    open(path,'wb').write(hd+hier+data)
def check_same(p):
    g=Glm(p); return g
if __name__=='__main__':
    M='/tmp/kub/x/models/players/alien_merc/model.glm'; A='/tmp/ah/x/models/players/alien_heads/model.glm'
    m=Glm(M);a=Glm(A)
    # header checks against original
    print('orig',struct.unpack_from('<7i',m.d,136), len(m.d)); q=m.oL; print(struct.unpack_from('<10i',m.d,q+4+struct.unpack_from('<i',m.d,q+4)[0]), q)
    save(m,'/tmp/w/t.glm',m.name); t=Glm('/tmp/w/t.glm'); print('same',struct.unpack_from('<7i',t.d,136), len(t.d), t.d==m.d)
    par=[i for i,h in enumerate(m.h) if h['name']=='head_off'][0]
    idx={}
    want=[i for i,h in enumerate(a.h) if h['name'].split('_')[-1] in('aqualish','bith','bossk','duros','gruumpy','snaggle','talz','trihead') or h['name'].startswith(('head_nabrun','face_nabrun','nabrun_pipe')) or h['name'] in('head_gotal','face_gotal','mouth_gotal')]
    ren={'head_gotal':'head_gotal2','face_gotal':'face_gotal2','mouth_gotal':'mouth_gotal2'}
    for i in want: idx[i]=len(m.h)+len(idx)
    for i in want:
        h=a.h[i]; p=h['parent']; 
        m.h.append(dict(name=ren.get(h['name'],h['name']),flags=h['flags'],shader='',parent=idx.get(p,par),ch=[idx[c] for c in h['ch'] if c in idx]))
        if p not in idx: m.h[par]['ch'].append(idx[i])
        for l in range(m.nl):
            s=copy.deepcopy(a.lods[l][i])
            if s['nv']==0: # engine is happier with a degenerate triangle than with an empty surface
                s0=a.lods[0][i]; s=copy.deepcopy(s0); s['nv']=3;s['nt']=1;s['tri']=np.array([[0,1,2]]);s['v']=np.repeat(s0['v'][:1],3,0);s['uv']=np.repeat(s0['uv'][:1],3,0)
            m.lods[l].append(s)
    m.ns=len(m.h); save(m,'/tmp/w/ow_z_merc.glm','models/players/ow_z_merc/model')
    t=Glm('/tmp/w/ow_z_merc.glm'); print(t.ns,[ (h['name'],h['parent']) for h in t.h[-24:]], [h for h in t.h if h['name']=='head_off'])
