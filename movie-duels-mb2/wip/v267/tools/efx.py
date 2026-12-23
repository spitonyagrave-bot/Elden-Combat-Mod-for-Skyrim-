import re,os
src=open('/tmp/wp/effects/blaster/shot.efx').read()
F={'rot':(1,.12,.08),'orange':(1,.45,.08),'gelb':(1,.85,.15),'gruen':(.15,.95,.2),'blau':(.2,.5,1),'lila':(.7,.2,1),'weiss':(.9,.95,1)}
os.makedirs('/tmp/pk/effects/ow',exist_ok=True)
for n,(r,g,b) in F.items():
    f=lambda k,m:' '.join('%.3f'%min(1,k+(1-k)*0+c*m) for c in (r,g,b))
    hell=' '.join('%.3f'%(.55+.45*c) for c in (r,g,b)); mitt=' '.join('%.3f'%(c*.72) for c in (r,g,b)); dunk=' '.join('%.3f'%(c*.58) for c in (r,g,b))
    t=src
    for a,c in (('1 0.8157 0.3333',hell),('0.5843 0 0',dunk),('0.502 0 0 0.698 0 0',dunk+' '+mitt),('0.8 0 0 0.902 0.2 0.2',mitt+' '+hell),('0.7098 0.08627 0.01569',mitt),('0.9843 0.4863 0.2745',hell)):
        assert a in t; t=t.replace('\t'+a+'\n','\t'+c+'\n')
    open('/tmp/pk/effects/ow/schuss_%s.efx'%n,'w').write(t)
