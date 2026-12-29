W=/home/user/work; R=/home/user/repo/movie-duels-mb2
cp -u /home/user/md/code/game/*.{cpp,h,inc} $W/ow/code/game/ 2>/dev/null
rm -rf $W/mdneu; cp -r $W/ow $W/mdneu; (cd $W/mdneu && patch -p1 -s < $R/wip/v270/testspiel/testspiel.patch)
for f in $(cd $W/mdneu; find code shared -type f); do case $f in code/cgame/cg_main.cpp) continue;; esac; cmp -s $W/mdneu/$f $W/mdt/src/$f || cp $W/mdneu/$f $W/mdt/src/$f; done
python3 - <<'P'
p='/home/user/work/mdt/src/code/game/g_openworld_tueren.inc'; s=open(p).read()
if 'tt_n' not in s:
    s=s.replace('''	const int seit = level.time - ow_level_start;
''','''	const int seit = level.time - ow_level_start;
	static int tt_map = -1;
	if (seit > 3500 && tt_map != ow_level_start && gi.cvar("tt_an", "0", 0)->integer)
	{
		tt_map = ow_level_start;
		const int tt_n = gi.cvar("tt_n", "0", 0)->integer;
		gi.cvar_set("tt_n", va("%d", tt_n + 1));
		gi.SendConsoleCommand(va("exec tt%d.cfg\\n", tt_n));
	}
''',1); open(p,'w').write(s)
P
make -C $W/mdt/b -k -j4 2>&1 | grep -E "error|warning: unused|Built" | tail -8
