import sys,re; sys.argv,ids=sys.argv[:4],set(sys.argv[4].split(','))
src=open('droide_schnitt.py').read().replace("if __name__=='__main__':","def haupt(ids):").replace("J=[(p,j) for p in","J=[(p,j) for p in").replace("print(z)","print(z)")
src=src.replace("range(len(s.B[s.name(os.path.basename(p)[:-4])]))]","range(len(s.B[s.name(os.path.basename(p)[:-4])])) if s.B[s.name(os.path.basename(p)[:-4])][j]['id'] in ids]").replace("('ganz',u0+on/100-.03)","('ganz',u0+on/100-.03)").replace("-(.05 if art=='ganz' else 0)","-(.2 if art=='ganz' else 0)")
exec(src); 
if __name__=='__main__': haupt(ids)
