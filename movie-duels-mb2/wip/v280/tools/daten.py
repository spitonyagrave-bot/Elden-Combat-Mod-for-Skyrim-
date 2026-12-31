# v2.78: zwei Seiten im Holonetz (Kampfgefuehl, Zweites Lichtschwert). daten.py ALT(openworld) NEU
import sys
A,N=sys.argv[1:3]; P='einfuegen holo_droide start '
s=open(f'{A}/dialoge_dienste.txt',encoding='latin-1').read()
k=P+'antwort m_ansicht | [Ansicht] Ego, Schulter, Iron Sight\n'; assert s.count(k)==1
s=s.replace(k,k+P+'antwort m_kampf | [Kampfgefuehl] Rueckprall, Schwung, Entwaffnen\n'+P+'antwort m_zweit | [Zweites Lichtschwert] Eine andere Klingenart mitnehmen\n')
neu='''knoten m_kampf
text $kampfgefuehl
antwort m_kampf | Rueckprall: stark | kampfart schwung 2
antwort m_kampf | Rueckprall: normal | kampfart schwung 1
antwort m_kampf | Rueckprall: aus | kampfart schwung 0
antwort m_kampf | Frueher Klick in der Kombo: merken | kampfart puffer 250
antwort m_kampf | Frueher Klick in der Kombo: nicht merken | kampfart puffer 0
antwort m_kampf | Entwaffnen: perfekter Block und Angriff antippen | kampfart entwaffnen 1
antwort m_kampf | Entwaffnen: zusaetzlich Richtungstasten wie in Movie Battles | kampfart entwaffnen 0
antwort m_optionen | Zurueck.
knoten m_zweit
text $zweitschwert
antwort ende | [Merken] Das Schwert in meiner Hand kommt als zweites mit | zweitschwert merken
antwort ende | [Wechseln] Das andere in die Hand nehmen | zweitschwert wechseln
antwort ende | [Ablegen] Das zweite zurücklegen, ich führe nur eins | zweitschwert ablegen
antwort m_optionen | Zurueck.
'''
s=s.rstrip('\n')+'\n'+''.join(P+x+'\n' for x in neu.strip().split('\n'))
open(f'{N}/dialoge_dienste.txt','w',encoding='latin-1',newline='\n').write(s)
