P='/tmp/pk/openworld/'
def app(f,x,rep=()):
    s=open(P+f,newline='').read(); c='\r\n' in s; s=s.replace('\r\n','\n')
    for a,b in rep:
        assert a in s,a; s=s.replace(a,b,1)
    s=s.rstrip('\n')+'\n'+x; open(P+f,'w',newline='').write(s.replace('\n','\r\n') if c else s)
app('ensembles_welt.txt',open('/tmp/ens.txt').read().replace('figur kind','figur @kind'),[('weltfolge coruscant_unten alle ','weltfolge coruscant_unten alle j4_dieb j5_bruder ')])
app('szenen.txt',open('/tmp/sz.txt').read()); app('dialoge_dienste.txt',open('/tmp/dlg.txt').read())
