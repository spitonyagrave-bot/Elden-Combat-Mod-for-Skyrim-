# Kurzschreibweise fuer Kartell-Daten (v2.46).
def W(antwort, reaktion, tag="gnade"):
    return (antwort, None, reaktion, tag)

def R(karte, name, typen, titel, ziel, st, i1, i2, t1, t2, k, wahl, e, d=None, p1=None, p2=None, feind=None, kampf=None):
    r = dict(karte=karte, name=name, typen=typen, titel=titel, ziel=ziel, st=st, i1=i1, i2=i2, t1=t1, t2=t2, k=k, wahl=wahl, e=e)
    for n, v in (("d", d), ("p1", p1), ("p2", p2), ("feind", feind), ("kampf", kampf)):
        if v is not None:
            r[n] = v
    return r

def BW(antwort, cmds, reaktion):
    return (antwort, cmds, reaktion)
