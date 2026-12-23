cd /home/user/w/md
for f in ${@:-code/game/g_openworld.cpp code/game/g_openworld_dialog.cpp code/game/g_openworld_quest.cpp code/cgame/cg_draw.cpp}; do g++ -std=c++20 -fsyntax-only -w -DSP_GAME -DARCH_STRING='"x86"' -Ishared -Ilib/gsl-lite/include -Icode/cgame -Icode/game -Icode $f 2>&1 | grep -E 'error|Error' | head -20 & done; wait; echo fertig
