# Baut zzz_OpenWorld_Stimmen.pk3 und die ZIP fuer Joel.  python3 -I paket.py bisher.pk3|- neuer-Ordner-mit-sound bat-Ordner Ausgabe.zip Stand-Text
# Bisheriger Stand immer aus dem pk3 (spieldateien/zzz_OpenWorld_Stimmen.pk3) nehmen, nie aus losen mp3 im Projektordner:
# dort bekommen mp3-Dateien einen Herkunftsnachweis (C2PA) vorn angehaengt, dann stimmt die Laenge im Spiel nicht mehr.
# Ausgabe-pk3 enthaelt immer ALLE bisherigen Stimmen, damit Joel nur eine Datei ersetzen muss.
import os,sys,zipfile
alt,q,bat,aus,stand=sys.argv[1:6]; N='zzz_OpenWorld_Stimmen.pk3'; pk=os.path.join(os.path.dirname(os.path.abspath(aus)),N); A={}
if alt!='-':
    with zipfile.ZipFile(alt) as z: A={x:z.read(x) for x in z.namelist()}
vorher=len(A)
for o,_,fs in os.walk(q):
    for f in fs: p=os.path.join(o,f); A[os.path.relpath(p,q).replace(os.sep,'/')]=open(p,'rb').read()
for r,d in A.items():
    assert r.startswith('sound/ow_stimme/') and r.endswith('.mp3'),r
    assert d[0]==0xff and d[1]&0xfe==0xfa and d[2]&0xfc==0x50 and d[3]>>6==3,('nicht 44100 Hz mono, 64 kbit/s, ohne Kopfdaten',r)   # alles andere als 44100 Hz bleibt im Spiel stumm
with zipfile.ZipFile(pk,'w',zipfile.ZIP_DEFLATED) as z:
    for r in sorted(A): z.writestr(r,A[r])
T=f'''OPEN WORLD: STIMMEN
{stand}
Voraussetzung: v2.74b oder neuer ist installiert, am besten v2.78.

SCHRITT 1: Spiel schliessen, "1 - ZUERST Sicherung machen.bat" doppelklicken, auf FERTIG warten.
SCHRITT 2: Nur diese eine Datei kopieren: {N} nach ...\\SW GAME\\...\\GameData\\MD kopieren. Gibt es sie schon, "Ersetzen" waehlen.
FERTIG. Saetze ohne Aufnahme zeigt das Spiel weiter als Text.

WIEDER ZURUECK: {N} aus deinem Paket v2.78 wieder hineinkopieren. Sonst aendert dieses Paket nichts.
"2 - NOTFALL Sicherung zurueckholen.bat" holt Einstellungen und Spielstand von der letzten Sicherung zurueck.
'''
O=os.path.basename(aus)[:-4]+'/'
with zipfile.ZipFile(aus,'w',zipfile.ZIP_DEFLATED) as z:
    z.write(pk,O+N); z.writestr(O+'LIESMICH.txt',T.replace('\n','\r\n'))
    for b in('1 - ZUERST Sicherung machen.bat','2 - NOTFALL Sicherung zurueckholen.bat'): z.write(os.path.join(bat,b),O+b)
print(vorher,'vorher,',len(A),'Stimmen jetzt,',os.path.getsize(pk),'Bytes')
