# vier.sh S1 S2 S3 : Szenen gleichzeitig
cd /tmp; i=1; for s in "$@"; do bash /tmp/lauf.sh $i s_$s ${SEK:-58} ow_test > /tmp/t/o_$s.txt 2>&1 & i=$((i+1)); done; wait
i=1; for s in "$@"; do cp /tmp/t/$i.jpg /tmp/t/b_$s.jpg; echo "== $s"; grep -v "ego visier" /tmp/t/o_$s.txt; i=$((i+1)); done
