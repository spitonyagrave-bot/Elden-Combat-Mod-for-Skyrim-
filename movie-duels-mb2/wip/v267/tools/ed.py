def ed(f,*rs):
    t=open(f,newline='').read();crlf='\r\n' in t
    for r in rs:
        a,b=r[0],r[1]; n=r[2] if len(r)>2 else 1
        if crlf:a=a.replace('\n','\r\n');b=b.replace('\n','\r\n')
        assert t.count(a)==n,(f,a,t.count(a))
        t=t.replace(a,b)
    open(f,'w',newline='').write(t)
