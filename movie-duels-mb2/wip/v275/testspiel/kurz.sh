#!/bin/bash
# kurz.sh NAME...: das Wichtigste aus den Ablaeufen
for m in $*; do echo "=== $m"; grep "NICHT DA\|\] ab\|>>\|Szenen\] 'sz_r\|Einsatz-Level '\|unable\|wert\|Mission '\|loading\|Rebell\]\|\[Rebellen" /tmp/g/$m.txt | grep -v "= 0$\|kein Einsatz\|^.T.   [0-9]\|fertig$\|ab fertig" | cut -c1-${B:-140}; done
