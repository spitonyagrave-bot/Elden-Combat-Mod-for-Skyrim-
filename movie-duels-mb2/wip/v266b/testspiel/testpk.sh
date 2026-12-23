#!/bin/bash
# Testpaket: v2.66 + neue Daten in alle vier Testspiele
mkdir -p /tmp/w/pkneu; cp -a /tmp/w/pk66/. /tmp/w/pkneu/; cp /tmp/w/neu/openworld/*.txt /tmp/w/pkneu/openworld/
cd /tmp/w/pkneu; T=/tmp/w/t_$$.pk3; zip -q0r $T . -x shaders/ow_schutz.shader; zip -q0 $T shaders/ow_schutz.shader
for d in rmd r1 r2 r3; do cp --remove-destination $T /home/user/work/$d/MD/zzz_OpenWorld.pk3; done
