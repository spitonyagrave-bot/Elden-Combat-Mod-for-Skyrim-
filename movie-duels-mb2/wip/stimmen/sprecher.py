# Bethesda-Methode (Joel, 25.12.2026): wenige Sprecher, viele Rollen. ROLLE: Tonhoehe (unter 1 = tiefer), macht einpacken.py nach der Aufnahme.
# Purge Trooper: Joel will sie nicht tiefer, er hat zwei verschiedene Stimmen geklont.
# Rollen, die miteinander reden (P in besetzung.py), liegen beim selben Sprecher mindestens 7 Prozent auseinander.
SPRECHER={
'1-HART':('Der Harte','Mann, 40 bis 50, tief, rau, streng, aus der Brust, wie ein Feldwebel',
  {'KLON':1.0,'SCHUSS':.95,'PURGE-1':1.0,'PURGE-2':1.0,'MANDO-1':.94,'MANDO-2':1.03,'JAEGER-1':.90,'JAEGER-2':1.0,'IMP-1':1.05,'IMP-2':.96,'SITH-1':.90,'INQUISITOR-1':.84,'INQUISITOR-2':.96,
   'REBELL-2':1.03,'GANOVE-1':.90,'WIRT':.95,'ARBEITER':1.03,'BOSSK':.74,'ZAMBA':.92}),
'2-NORMAL':('Der Normale','Mann, 30 bis 40, lebendig, locker, alltäglich',
  {'BUERGER-M1':1.0,'BUERGER-M2':.92,'JEDI-M1':.98,'REBELL-1':1.03,'TECHNIK-1':1.05,'TECHNIK-2':.96,'NEBENROLLE':1.09,'JAREK':1.0,'HAENDLER':1.06,'GANOVE-2':1.08,'SITH-2':.95}),
'3-FEIN':('Der Feine','Mann, 50 bis 60, gebildet, ruhig, scharf, langsam',
  {'OFFIZIER':1.0,'ADEL':1.05,'GANOVE-3':.96,'PYKE':1.08,'JEDI-M2':.93,'MEISTER':.90,'ALTER':1.04,'BIB':1.07}),
'4-FRAU':('Die Frau','Frau, 35 bis 45, fest, klar, dunkel',
  {'BUERGER-F1':1.05,'BUERGER-F2':.95,'JEDI-F':1.02,'MANDO-F':.94,'OFFIZIERIN':1.0,'ADMIRALIN':.92,'QUILL':.98}),
'5-JUNG':('Die Junge','Frau, etwa 20, leise, wach, leicht rau',
  {'ILA':1.0,'NIMA':1.12,'KIND':1.2}),
'6-DROIDE':('Der Droide','Mann, sachlich, ohne Gefühl, jedes Wort gleich',
  {'BX':.90,'DROIDE-B':1.12,'DROIDE-P':1.04}),
}
VON={r:s for s,(_,_,a) in SPRECHER.items() for r in a}; HOEHE={r:f for _,_,a in SPRECHER.values() for r,f in a.items()}
if __name__=='__main__':
    from besetzung import ST,P
    assert set(VON)==set(ST),set(VON)^set(ST)
    for g,(a,b) in P.items():
        if a!=b and g!='saeuberer' and VON[a]==VON[b] and max(HOEHE[a],HOEHE[b])/min(HOEHE[a],HOEHE[b])<1.069: print('zu aehnlich:',g,a,b,HOEHE[a],HOEHE[b])
