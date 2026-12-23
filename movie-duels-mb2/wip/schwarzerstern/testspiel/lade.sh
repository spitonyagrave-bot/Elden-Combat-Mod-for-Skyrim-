#!/bin/bash
# lade.sh SECONDS SCRIPT SAVE: like lauf.sh, from a savegame
cd /home/user/work/rmd; sed "s/+devmap [^ ]* /+load $3 /; s/go.sh/gog.sh/" lauf.sh > /tmp/l.sh; sed -i 's/+devmap.*ow_schwarzerstern}/+load '$3'/' /tmp/l.sh; bash /tmp/l.sh $1 $2
