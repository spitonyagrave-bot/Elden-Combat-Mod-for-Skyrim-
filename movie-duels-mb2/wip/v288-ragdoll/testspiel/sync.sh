# Spielcode aus ow/ mit den Testbefehlen nach mdt/src, dann bauen (nur der Spielteil, die Aenderungen am Testspiel selbst bleiben)
cd /home/user/work; rm -rf mdneu; mkdir mdneu; cp -r ow/code mdneu/; cd mdneu; patch -p1 -s < /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v270/testspiel/testspiel.patch; [ -f /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v288-ragdoll/testspiel/extra.py ] && python3 /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v288-ragdoll/testspiel/extra.py; cd ..
for d in game cgame; do (cd mdneu/code/$d; for f in *; do cmp -s "$f" "/home/user/work/mdt/src/code/$d/$f" || cp "$f" "/home/user/work/mdt/src/code/$d/$f"; done); done; rm -rf mdneu
make -C mdt/b -k -j4 2>&1 | grep -E " error |error:|\*\*\*" | head -60
ldd -r /home/user/work/mdt/b/code/game/MovieDuels-gamex86_64.so 2>&1 | grep "undefined symbol" | c++filt
