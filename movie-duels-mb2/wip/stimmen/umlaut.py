# ae oe ue ss -> Umlaute, damit ein Sprachprogramm richtig vorliest. Woerterbuch: pyspellchecker (de), dazu AUSNAHMEN von Hand.
import re,itertools
from spellchecker import SpellChecker
W=SpellChecker(language='de').word_frequency
AUS={'zurueckgegruesst':'zurückgegrüßt','geniess':'genieß','grossinquisitor':'großinquisitor'}
offen={}
def wort(w):
    k=w.lower()
    if k in AUS: r=AUS[k]
    else:
        st=[m.span() for m in re.finditer('ae|oe|ue|ss',k)]
        if not st: return w
        kand=[]
        for wahl in itertools.product((0,1),repeat=len(st)):
            r='';p=0
            for (a,b),x in zip(st,wahl):
                r+=k[p:a]+({'ae':'ä','oe':'ö','ue':'ü','ss':'ß'}[k[a:b]] if x else k[a:b]); p=b
            r+=k[p:]; kand.append((W[r] if r in W else 0,r))
        kand.sort(reverse=True)
        r=kand[0][1]
        if kand[0][0]==0 or (len(kand)>1 and kand[1][0]*5>kand[0][0]):
            if kand[0][0]==0: r=re.sub('ae','ä',re.sub('oe','ö',re.sub('(?<![aeq])ue','ü',k)))
            offen[k]=(r,kand[:2])
    if w.isupper() and len(w)>1: return r.upper()
    return r[0].upper()+r[1:] if w[0].isupper() else r
def satz(t): return re.sub(r'[A-Za-z]+',lambda m:wort(m[0]),t)
