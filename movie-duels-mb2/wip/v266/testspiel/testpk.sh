#!/bin/bash
# Test-pk3 aus /tmp/pk ins Testspiel
cd /tmp/pk && rm -f /tmp/t.pk3 && zip -q0r /tmp/t.pk3 . && cp /tmp/t.pk3 /home/user/work/rmd/MD/zzz_OpenWorld.pk3
