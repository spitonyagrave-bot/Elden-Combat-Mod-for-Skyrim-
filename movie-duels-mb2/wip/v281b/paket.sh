#!/bin/bash
# paket.sh: Gesamtpaket v2.79b. Braucht /tmp/neu.pk3 (v281/tools/mach.sh), /tmp/w/zzz_OpenWorld_Stimmen.pk3, /tmp/w/zzz_Sternkarte.pk3 (sternkarte-neu/fertig.py)
set -e
D=$(dirname $(readlink -f $0)); B=$D/../..; P=/mnt/project-files; Q=$P/spieldateien; N=OpenWorld-v2.79b-Gesamtpaket; S=/tmp/gp; rm -rf $S; mkdir -p "$S/$N/IN DEN MD-ORDNER KOPIEREN" $S/x $S/$N/Schriften-Lizenz; M="$S/$N/IN DEN MD-ORDNER KOPIEREN"
DLL=$B/build-u8/MovieDuels-gamex86_64.dll; for w in ow_holo_stimme "Taste auf die neue Karte" openworld/ruestungen.txt flaeche ow_einschlag g_MB2Schwung ow_zweitschwert openworld/tueren.txt openworld/grussworte.txt; do grep -aqF "$w" $DLL || { echo "DLL alt: $w"; exit 1; }; done
cp $DLL "$M/"; cp /tmp/neu.pk3 "$M/zzz_OpenWorld.pk3"; cp /tmp/w/zzz_OpenWorld_Stimmen.pk3 /tmp/w/zzz_Sternkarte.pk3 "$M/"; cp $Q/zzz_MB2_Menue-v2.75.pk3 "$M/zzz_MB2_Menue.pk3"
for f in Einschlaege Gesichter Level1313 NarShaddaa Ossus SchwarzerStern TraktSieben Zivilisten; do cp $Q/zzz_OpenWorld_$f.pk3 "$M/"; done; cp $Q/karten/venator.pk3 $Q/karten/wbsc.pk3 "$M/"
sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
for v in 9-Ruestung 8-Kampfgefuehl 7-Auftragsbuch 6-Jedi-Tempel 5-Klare-Fehler 4b-Stimmen; do unzip -p $P/pakete/OpenWorld-v2.7$v.zip "*LIESMICH.txt" | tr -d '\r' | awk '/^SCHRITT 1/{w=1} w&&/^[A-Z]/&&!/^SCHRITT/{w=0} !w' ; printf '\n\n'; done | awk '/^Voraussetzung/{v=1} /^$/{v=0} v||/^- Zurueck zu v|NOTFALL|^WENN ETWAS SCHIEF|^- Immer alle/{next} {print}' | sed '1i Nur zum Nachlesen. Installiert wird allein nach LIESMICH.txt.\n' | sed 's/$/\r/' > "$S/$N/Was ist neu seit v2.74.txt"
unzip -qj $P/pakete/OpenWorld-v2.74-Unterwelt.zip "*Klang-Quellen.txt" -d $S/$N; unzip -qj $P/pakete/OpenWorld-v2.74-Unterwelt.zip "*OFL-*" -d $S/$N/Schriften-Lizenz; unzip -qj $P/pakete/OpenWorld-v2.79-Ruestung.zip "*Sicherung*" -d $S/$N
python3 $B/tools/pow2check.py $S/$N | tail -5
for f in "$M"/*.pk3; do unzip -Z1 "$f" > $S/z; echo "$(basename "$f") $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l)"; grep -iq "^sound/sound.txt" $S/z && { echo SOUND.TXT; exit 1; }; done || true
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; ls -la "$M"; (cd $S; zip -q -1 -r p.zip $N; ls -la p.zip)
cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $Q/zzz_OpenWorld-v2.79b.pk3; cp /tmp/w/zzz_OpenWorld_Stimmen.pk3 $Q/zzz_OpenWorld_Stimmen.pk3; cp /tmp/w/zzz_Sternkarte.pk3 $Q/zzz_Sternkarte-neu.pk3
