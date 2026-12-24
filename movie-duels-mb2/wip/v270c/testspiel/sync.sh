# ow -> mdt mit Testbefehlen, bauen, verteilen
cd /home/user/work; rm -rf mdneu; mkdir mdneu; cp -r ow/code mdneu/; cd mdneu; patch -p1 -s < /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v270/testspiel/testspiel.patch; [ -f /tmp/c/extra.py ] && python3 /tmp/c/extra.py; cd ..
(cd mdneu; find code -type f | while read f; do cmp -s "$f" "../mdt/$f" || cp "$f" "../mdt/$f"; done); rm -rf mdneu; make -C mdt/b -j4 2>&1 | grep -E " error |\*\*\*" | head
