# check86.py ORDNER: Gespraeche der Crew: Ziele, tote Enden, Werte, Missionen, Figuren
import sys,re,glob
O=sys.argv[1]; F=[]; L=lambda n:open(O+'/'+n,encoding='latin-1').read().replace('\r','')
D={}; cur=k=None
for z in L('dialoge_dienste.txt').split('\n'):
    e=re.match(r'einfuegen (\S+) start (.*)',z)
    if e:
        d=D.setdefault(e[1],{}); k2=getattr(sys,'_k',{}); z=e[2]; w=z.split()
        if w[0]=='knoten': k2[e[1]]=w[1]; d.setdefault(w[1],[])
        elif w[0]=='antwort': d.setdefault(k2.get(e[1],'start'),[]).append(z)
        sys._k=k2; continue
    w=z.split()
    if not w: continue
    if w[0]=='dialog': cur=w[2] if w[1]=='figur' else w[1]; D.setdefault(cur,{}); k=None
    elif w[0]=='knoten' and cur: k=w[1]; (F.append(f'{cur}: Knoten doppelt {k}') if k in D[cur] and re.match('crew_|lg_|ws_du|streit_|lqf',cur) else 0); D[cur][k]=[]
    elif w[0]=='antwort' and cur and k: D[cur][k].append(z)
mis=set(re.findall(r'(?m)^mission (\S+)',''.join(open(f,encoding='latin-1').read() for f in glob.glob(O+'/quests*.txt'))))
ALLE=''.join(open(f,encoding='latin-1').read() for f in glob.glob(O+'/*.txt'))
for d,kn in D.items():
    if not re.match(r'crew_|lg_|ws_du|streit_|lqf_|holo_droide|ila_schiff',d): continue
    ziele=set()
    for k,a in kn.items():
        if not a: F.append(f'{d}.{k}: keine Antwort')
        if a and all('braucht' in x for x in a): F.append(f'{d}.{k}: nur bedingte Antworten')
        for x in a:
            t=x.split()[1]; ziele.add(t)
            if t not in kn and t not in('ende','raus') and d!='holo_droide': F.append(f'{d}.{k}: Ziel fehlt {t}')
            if d=='holo_droide' and t not in kn and t[:3]in('cr_','m_n','m_l'): F.append(f'{d}.{k}: Ziel fehlt {t}')
            for m in re.findall(r'(?:; |\| )mission (\S+)',x)+re.findall(r'crew story (\S+)',x):
                if m not in mis and not m[0]=='$': F.append(f'{d}: Mission fehlt {m}')
    for k in kn:
        if k not in ziele and k!='start' and not re.match(r'tat_|ziel|laune|t_',k) and d!='holo_droide': F.append(f'{d}: Knoten unerreichbar {k}')
ids='bx jarek schuss zamba nima meister bossk dengar ig88 zuckuss lom'.split()
for i in ids:
    for s in('','_bord','_weg')+(('_aus','_fort') if i!='meister' else ())+(('_holt','_wund') if i!='meister' else()):
        if f'crew_{i}{s}' not in D: F.append(f'Dialog fehlt crew_{i}{s}')
for i in range(1,13):
    if f'streit_{i}' not in D: F.append(f'streit_{i} fehlt')
for d in('crew_chronik','crew_bucht'): 
    if d not in D: F.append(d)
for v in set(re.findall(r'braucht (?:nicht )?wert ((?:lq|lg|mentor|crew)_\w+)',ALLE)):
    if not re.search(rf'wert {v} [=+]',ALLE) and not re.search(r'_k$|_treue$|_story$|^crew_\w+$',v): F.append(f'Wert wird nie gesetzt: {v}')
print('Crew-Gespraeche: %d Dialoge, %d Fehler'%(len(D),len(F)))
for f in F: print('  !!',f)
