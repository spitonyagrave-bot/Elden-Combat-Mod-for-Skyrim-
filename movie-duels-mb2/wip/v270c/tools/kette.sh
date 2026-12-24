#!/bin/bash
# kette.sh VORGAENGER.pk3: Daten des Gesamtpakets: Vorgaenger (v2.70b) + v270c + v272d -> /tmp/neu.pk3, alles geprueft
T=$(readlink -f $(dirname $0)); B=$(readlink -f $1); rm -rf /tmp/a70b
A=$B N=1 bash $T/mach.sh >/tmp/kette_c.txt || { tail /tmp/kette_c.txt; exit 1; }; grep "Ziele\|GESAMT" /tmp/kette_c.txt; cp /tmp/neu.pk3 /tmp/v270c.pk3
A=/tmp/v270c.pk3 N=${N:-60} bash $T/../../v272d/tools/mach.sh | tee /tmp/kette_d.txt | grep "GESAMT\|WEGE\|ohne Platz\|falsch"
