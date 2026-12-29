# v2.75 Paket 1: daten.py QUELLE(openworld v2.74b) ZIEL(openworld). Aendert dialoge_dienste.txt, quests_meister.txt, quests_raven.txt, szenen.txt.
import os,sys
Q,Z=sys.argv[1:3]; os.makedirs(Z,exist_ok=True)
rd=lambda n: open(f'{Q}/{n}',encoding='latin-1',newline='').read().replace('\r\n','\n')
def wr(n,t): t.encode('ascii'); open(f'{Z}/{n}','w',encoding='latin-1',newline='\n').write(t)
def er(s,a,b,n=1): assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
d=rd('dialoge_dienste.txt')

# --- M59: Fenn und die anderen Verwalter antworten auf "Was liegt an?" mit allem, was ansteht, und jede Zeile fuehrt irgendwohin
d=er(d,'''antwort ende | [Dienst] Was liegt an? | dienst tat
antwort v1 | Wer sitzt hier sonst noch?''','''antwort liegtan | [Dienst] Was liegt an?
antwort v1 | Wer sitzt hier sonst noch?''')
i=d.index('dialog figur dn_verwalter'); j=d.index('\ndialog ',i)
d=d[:j].rstrip('\n')+'''
knoten liegtan
text $dn_lage
antwort ende | [Tagespunkt] $dn_tat | braucht dienst tat; dienst tat
antwort ende | $haken1 | braucht wert haken1 1; haken 1
antwort ende | $haken2 | braucht wert haken2 1; haken 2
antwort ende | $haken3 | braucht wert haken3 1; haken 3
antwort ende | [Dienst] $dn_gesch | braucht dienst gesch; dienst gesch
antwort ende | [Einsatz] $dn_eins | braucht dienst einsatz; dienst einsatz
antwort start | Etwas anderes.
antwort ende | Danke.
'''+d[j:]

# --- M63: die Crew bringt den Festgenommenen aufs Schiff, du bleibst
FRAGE='Nimm den Festgenommenen mit aufs Schiff. Ich warte noch hier.'
AB={'bx':('Gefangenentransport. Er geht vorn, ich zaehle seine Schritte. Bei ungeraden werde ich misstrauisch.','Beeil dich.'),
 'jarek':('Du, vor mir her. Haende dahin, wo ich sie sehe. Und fass unterwegs nichts an, das Schiff ist frisch gefegt.','Bis gleich.'),
 'schuss':('Verstanden. Ich bringe ihn rein, sichere die Tuer und bin in einer Minute wieder hinter dir.','Gut.'),
 'zamba':('Ein Gast! Komm, Kleiner, ich zeig dir, was du auf keinen Fall druecken darfst!','Und lass ihn ganz.'),
 'meister':('Kommt, mein Freund. An Bord gibt es Tee. Weglaufen koennt Ihr danach immer noch, wenn Ihr dann noch wollt.','Danke, Meister.'),
 'nima':('Ich? Allein mit ihm? Gut. Ich schaffe das. Er soll nur nicht so gucken.','Du schaffst das.')}
for c,(t,a) in AB.items():
    i=d.index(f'\ndialog crew_{c}\n'); j=d.index('\ndialog ',i+5); s=d[i:j]
    s=er(s,'\nantwort bordg |',f'\nantwort gefab | [Gefangener] {FRAGE} | braucht gefangener geht\nantwort bordg |')
    d=d[:i]+s.rstrip('\n')+f'\nknoten gefab\ntext {t}\nantwort ende | {a} | gefangener abfuehren\n'+d[j:]
d=d.rstrip('\n')+f'''

# ================= v2.75 (Joel, M63): Ila bringt den Festgenommenen aufs Schiff =================
einfuegen schueler start antwort gefab | [Gefangener] {FRAGE} | braucht gefangener geht
einfuegen schueler start knoten gefab
einfuegen schueler start text Er wird schweigen, bis Ihr kommt. Dafuer sorge ich.
einfuegen schueler start antwort ende | Geh. | gefangener abfuehren
'''
i=d.index('\ndialog ila\n'); j=d.index('\ndialog ',i+5); s=d[i:j]; k=s.rindex('\nantwort ',0,s.index('\nknoten ',s.index('knoten start')+5))
s=s[:k]+f'\nantwort gefab | [Gefangener] {FRAGE} | braucht gefangener geht'+s[k:]
d=d[:i]+s.rstrip('\n')+'\nknoten gefab\ntext Gut. Ich gebe ihm Wasser und setze mich so, dass er die Tuer nicht sieht. Dann komme ich zurueck.\nantwort ende | Danke, Ila. | gefangener abfuehren\n'+d[j:]
wr('dialoge_dienste.txt',d)

# --- M21, M91: zwei alte Maenner mit eigenem Gesicht (ext_data/npcs/ow_alte.npc)
m=rd('quests_meister.txt'); m=er(m,'figur m_ordan md_jedimaster3_jt|','figur m_ordan ow_ordan|md_jedimaster3_jt|'); wr('quests_meister.txt',m)
r=rd('quests_raven.txt')
r=er(r,'figur s_toren md_jedimaster3_jt|md_jedimaster5_jt|md_jediveteran3_jt|md_jed15|md_jed4|jeditrainer|Jedi','figur s_toren ow_toren|md_jedimaster3_jt|md_jedimaster5_jt|jeditrainer|Jedi')
# --- M90: keine eigenen Truppen mehr zwischen dir und Toren. Eine Rebellenzelle und zwei erwachsene Padawane schuetzen ihn
r=er(r,'ziel 1 rede s_toren | Jedha: Ilas alter Meister versteckt sich unter den Pilgern. Die Purge Trooper sind schon da.','ziel 1 rede s_toren | Jedha: Ilas alter Meister versteckt sich unter den Pilgern. Eine Rebellenzelle schuetzt ihn.')
r=er(r,'einsatz 1 s_toren purge_trooper|purge_trooper_hammer imperium','einsatz 1 s_toren rebel2|rcom_default_d|rebel rebellen')
r=er(r,'station 1 kampf | Purge Trooper durchkaemmen die Gassen. #purge_trooper|purge_trooper_hammer','station 1 kampf | Die Zelle hat euch erkannt. Sie halten die Gasse, damit er Zeit hat. #rebel2|rcom_default_d|rebel')
r=er(r,'station 1 hinterhalt | Ein Purge-Kommando hat den Platz abgeriegelt. #purge_trooper_comm|purge_trooper','station 1 hinterhalt | Zwei seiner frueheren Padawane, laengst erwachsen, und der Rest der Zelle. Hinter ihnen ist nur noch Toren. #md_jed9|rebel2|md_jed4|rcom_default_d')
wr('quests_raven.txt',r)
s=rd('szenen.txt')
s=er(s,'sag spieler als Du | Dann finden wir ihn. Vor den Purge Troopern.','sag spieler als Du | Dann finden wir ihn. Er ist nicht allein. Eine Rebellenzelle versteckt ihn.')
s=er(s,'sag s_toren als Meister Toren | Ila. Ich habe gespuert, dass du kommst. Und was aus dir geworden ist.','sag s_toren als Meister Toren | Genug. Es soll keiner mehr fuer mich fallen. Ila. Ich habe gespuert, dass du kommst. Und was aus dir geworden ist.')
wr('szenen.txt',s)
print('Daten v2.75: Verwalter, Gefangene an',len(AB)+1,'Leute, Ordan, Toren, Schutz fuer Toren')
