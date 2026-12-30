R=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2
i=1; for c in $*; do (N=120 timeout 80 bash $R/wip/v276/tools/t.sh $i ffa_bespin_city /tmp/g/$c.cfg ${S:-45} +set ow_aktiv 1 +set g_SerenityJediEngineMode 2 > /tmp/g/$c.out 2>&1; cp /tmp/t/$i.jpg /tmp/g/$c.jpg 2>/dev/null) & i=$((i+1)); done; wait 2>/dev/null
