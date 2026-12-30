import csv,glob,re,difflib,sys
T={r['id']:r['text'] for r in csv.DictReader(open('bloecke.csv',encoding='utf-8'),delimiter=';')}
Z={'zwei':'2','drei':'3','vier':'4','fünf':'5','sechs':'6','sieben':'7','acht':'8','neun':'9','zehn':'10','elf':'11','zwölf':'12'}
def n(t): return re.sub('[^a-z0-9äöüß]','',' '.join(Z.get(w,w) for w in re.findall(r'\w+',t.lower())))
R=[]
for f in (sys.argv[1:] or glob.glob('t_[0-3].txt')):
    for l in open(f):
        if '.wav |' not in l: continue
        i,h,*_=l.split(' | '); i=i[:-4]; a,b=n(T[i]),n(h); q=max(difflib.SequenceMatcher(None,a,b,False).ratio(),difflib.SequenceMatcher(None,a,b[:len(a)],False).ratio())
        k=a[:3]==b[:3]; R.append((q,i,T[i],h,k))
R.sort(); print(len(R),'davon schwach',sum(r[0]<.8 for r in R))
for r in R:
    if r[0]<.72 or (not r[4] and r[0]<.93): print(f'{r[0]:.2f} {r[1]}: {r[2]} || {r[3]}')
