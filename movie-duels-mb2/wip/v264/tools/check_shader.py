#!/usr/bin/env python3
"""Prueft alle Shader in pk3-Dateien auf Werte, bei denen das Spiel mit "TableForFunc called with invalid function" abbricht.
Aufruf: check_shader.py DATEI.pk3 ...
Grund: RB_CalcDeformVertexes (rd-vanilla/tr_shade_calc.cpp) kennt bei "deformVertexes wave" mit Frequenz ungleich 0 kein noise und kein random.
"""
import re, sys, zipfile
GUT = {'sin', 'square', 'triangle', 'sawtooth', 'inversesawtooth'}
schlecht = 0
for pk in sys.argv[1:]:
    with zipfile.ZipFile(pk) as z:
        namen = [i.filename for i in z.infolist() if not i.is_dir()]
        for n in namen:
            if not n.lower().endswith('.shader'):
                continue
            for nr, zeile in enumerate(z.read(n).decode('latin-1').splitlines(), 1):
                w = zeile.split('//')[0].split()
                k = [x.lower() for x in w]
                func = None
                if k[:2] == ['deformvertexes', 'wave'] and len(k) > 3:
                    func = k[3]
                elif k[:2] == ['deformvertexes', 'move'] and len(k) > 5:
                    func = k[5] if k[5] not in ('noise', 'random') else 'sin'
                elif len(k) > 2 and k[0] in ('rgbgen', 'alphagen') and k[1] == 'wave':
                    func = 'sin' if k[2] in ('noise', 'random') else k[2]
                elif len(k) > 2 and k[:2] == ['tcmod', 'stretch']:
                    func = 'sin' if k[2] in ('noise', 'random') else k[2]
                if func is not None and func not in GUT:
                    schlecht += 1
                    print(f'FEHLER {pk}: {n}:{nr}: {zeile.strip()}')
        if 'shaders/ow_schutz.shader' in namen and namen[-1] != 'shaders/ow_schutz.shader':
            schlecht += 1
            print(f'FEHLER {pk}: ow_schutz.shader ist nicht die letzte Datei')
print('Shader: %d Fehler' % schlecht)
sys.exit(schlecht > 0)
