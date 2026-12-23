#!/bin/bash
cd /home/user/md && git add -A && git commit -qm "${1:-w}"; cd /home/user/work/mdt/src && git merge -q --no-edit work 2>&1 | tail -5; cd ../b && ninja 2>&1 | grep -E "error|undefined|FAILED|ninja:|warning: .*(werkbank|triumph|musik)" | head -${N:-30}; ls -la --time-sync $(find . -name "MovieDuels-game*.so") 2>/dev/null; date
nm -DuC $(find /home/user/work/mdt/b -name "MovieDuels-game*.so") | grep -vE "@|_ITM|__gmon|__cxa_fin| w " | head
