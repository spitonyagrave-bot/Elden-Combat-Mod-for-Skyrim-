# v2.46: erzeugt alle 10 Kartelle. Aufruf: python3 kartelle.py AUSGABEORDNER KARTENORDNER
import sys, os, unicodedata, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kartelle_motor as M
from daten_kk import HUTTEN
from daten_kk2 import PYKES, WATCH, HONDO, GILDE, ZYG
from daten_imp import SONNE, DAWN, ZANN, KARRDE

ALLE = [HUTTEN, PYKES, WATCH, HONDO, GILDE, ZYG, SONNE, DAWN, ZANN, KARRDE]

def ascii_(s):
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue").replace("ß", "ss")
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()

out, karten = sys.argv[1], sys.argv[2]
fehler = 0
pro_karte = collections.Counter()
for K in ALLE:
    assert len(K["raenge"]) == 10, K["key"]
    for n, r in enumerate(K["raenge"], 1):
        M.rang(K, n, r)
        pro_karte[(K["aera"], r["karte"])] += 1
        if not os.path.exists(f"{karten}/{r['karte']}.txt"):
            print("KARTE FEHLT", K["key"], n, r["karte"]); fehler += 1
    M.boss(K, K["boss"])
    pro_karte[(K["aera"], K["boss"]["karte"])] += 1
    if not os.path.exists(f"{karten}/{K['boss']['karte']}.txt"):
        print("KARTE FEHLT", K["key"], "boss", K["boss"]["karte"]); fehler += 1
M.Q[:] = [ascii_(l) for l in M.Q]
M.S[:] = [ascii_(l) for l in M.S]
M.D[:] = [ascii_(l) for l in M.D]
M.schreiben(out)
for (a, k), c in sorted(pro_karte.items(), key=lambda x: -x[1]):
    if c > 2:
        print("viele auf", a, k, c)
print("fehler", fehler)
