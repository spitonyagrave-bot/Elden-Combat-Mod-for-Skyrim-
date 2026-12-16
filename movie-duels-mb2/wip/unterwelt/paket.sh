#!/bin/bash
# v2.46 Paket zusammenstellen: Basis = v2.45-Paket, dazu Kartelle + Gefaengnis.
set -e
W=$(cd "$(dirname "$0")" && pwd)
BASIS=/tmp/v245/OpenWorld-v2.45-Szenenfix
B=/tmp/v246/OpenWorld-v2.46-Unterwelt
python3 "$W/kartelle.py" /tmp/kart "$BASIS/pk3/openworld" | tail -1
cp "$W/dialog_gefaengnis.txt" "$W/naev-security-storage.txt" /tmp/kart/
rm -rf /tmp/v246 && mkdir -p "$B/openworld"
cp -r "$BASIS/pk3" /tmp/v246/pk3
P=/tmp/v246/pk3/openworld
cp /tmp/kart/quests_kartelle.txt /tmp/kart/naev-security-storage.txt "$P/"
printf "\n# ================= v2.46 Kartelle (wip/unterwelt/kartelle.py) =================\n" >> "$P/szenen.txt"
cat /tmp/kart/szenen_kartelle.txt >> "$P/szenen.txt"
cp "$BASIS/openworld/dialoge.txt" "$B/openworld/"
printf "\n" >> "$B/openworld/dialoge.txt"
cat /tmp/kart/dialog_kartelle.txt /tmp/kart/dialog_gefaengnis.txt >> "$B/openworld/dialoge.txt"
(cd /tmp/v246/pk3 && rm -f "$B/zzz_OpenWorld.pk3" && zip -qr -X "$B/zzz_OpenWorld.pk3" .)
cp "$BASIS/zzz_MB2_Menue.pk3" "$B/"
echo "szenen $(grep -c '^szene ' $P/szenen.txt) dialoge $(grep -c '^dialog ' $B/openworld/dialoge.txt)"
