# Liest die Dialogdateien so wie das Spiel (OWD_Load, OWD_Einfuegen) und gibt je Seite alle Texte, die beim Oeffnen gesprochen werden koennen.
# seiten([Dateien, erste = dialoge.txt]) -> Liste (dialog, knoten, zufall[], text, anrede[(stil,text)])
import re
def zeilen(p): return [l.strip() for l in open(p,encoding='latin-1').read().replace('\r','').split('\n')]
def seiten(dateien):
    S=[]; zus={}; ers=set(); d=None
    for f in dateien[1:]:
        for l in zeilen(f):
            m=re.match(r'einfuegen (\S+) (\S+) (.*)',l)
            if m: zus.setdefault((m[1].lower(),m[2].lower()),[]).append(m[3])
            m=re.match(r'ersetzen (\S+) (\S+)',l)
            if m: ers.add((m[1].lower(),m[2].lower()))
    def neu(dl,kn): s=dict(d=dl,k=kn,z=[],t='',a=[],n=[]); S.append(s); return s
    def zeile(s,l):
        w,_,r=l.partition(' '); w=w.lower(); r=r.strip()
        if w=='text': s['t']=(s['t']+' '+r)[:599] if s['t'] else r[:599]
        elif w=='zufall': s['z'].append(r[:199])
        elif w=='anrede' and '|' in r: a,b=r.split('|',1); s['a'].append((a.strip(),b.strip()[:399]))
        elif w=='antwort' and '|' in r: s['n'].append(r)
        elif w=='knoten': s=neu(s['d'],r)
        return s
    def rollen(x): return [y.strip().lower() for y in x.split(',')]+[x.lower()]
    def fertig(s):
        if s is None: return
        for r in rollen(s['d']):
            c=s
            for l in zus.get((r,s['k'].lower()),[]): c=zeile(c,l)
            if (r,s['k'].lower()) in zus: break
    for f in dateien:
        s=None; stumm=False; d=None
        for l in zeilen(f):
            if not l or l[0]=='#' or l.startswith(('einfuegen ','ersetzen ')): continue
            if l.startswith('dialog '): fertig(s); s=None; d=l[7:].strip()
            elif l.startswith('knoten ') and d: fertig(s); s=neu(d,l[7:].strip()); stumm=any((r,s['k'].lower()) in ers for r in rollen(d))
            elif s is not None and not stumm: zeile(s,l)
        fertig(s)
    return S
def varianten(s):
    """Jede Fassung der Seite als Liste von Stuecken; der Schluessel ist der zusammengesetzte Text."""
    v=[[a[1]] for a in s['a'] if a[1]]
    if s['z']: v+=[[z]+([s['t']] if s['t'] else []) for z in s['z']]
    elif s['t']: v.append([s['t']])
    return v
