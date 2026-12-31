# bau.py: baut zzz_OpenWorld_Schau.pk3 aus den Quellen. Loeschen der pk3 stellt den alten Stand her.
import os, re, shutil, subprocess, sys, zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.abspath(os.path.join(HIER, '..', '..'))
AUS = os.path.join(HIER, 'bau')
PK3 = os.path.join(HIER, 'zzz_OpenWorld_Schau.pk3')

if os.path.isdir(AUS):
    shutil.rmtree(AUS)
os.makedirs(AUS)

subprocess.check_call([sys.executable, os.path.join(HIER, 'planeten.py'), AUS])

basis = open(os.path.join(HIER, 'quelle', 'ensembles_zivil_basis.txt'), encoding='ascii').read().rstrip() + '\n\n'
dazu = open(os.path.join(HIER, 'quelle', 'ensembles_dazu.txt'), encoding='ascii').read()
ens = basis + dazu
assert ens.isascii()
ziel_ens = os.path.join(AUS, 'openworld')
os.makedirs(ziel_ens, exist_ok=True)
open(os.path.join(ziel_ens, 'ensembles_zivil.txt'), 'w', newline='\n').write(ens)

# Grenzen der Zivilisten-Uebergabe, nur diese Datei plus die bekannten anderen Listen im Repo als Untergrenze.
ty = len(re.findall(r'^typen ', ens, re.M))
pr = len(re.findall(r'^prefab ', ens, re.M))
print('ensembles_zivil typen', ty, 'prefabs', pr)
if ty > 128 or pr > 176:
    raise SystemExit('Grenze ensembles_zivil')

shader = open(os.path.join(AUS, 'shaders', 'ow_schau.shader'), 'rb').read()
schutz = b'//"\n//*/\n' + b'}\n' * 9 + shader

if os.path.exists(PK3):
    os.remove(PK3)
with zipfile.ZipFile(PK3, 'w', zipfile.ZIP_DEFLATED) as z:
    for wurzel, _, dateien in os.walk(AUS):
        for name in sorted(dateien):
            voll = os.path.join(wurzel, name)
            rel = os.path.relpath(voll, AUS).replace('\\', '/')
            if rel.startswith('vorschau/') or rel.endswith('ow_schau.shader'):
                continue
            z.write(voll, rel)
    z.writestr('shaders/ow_schau.shader', shader)
    z.writestr('shaders/zzz_ow_schau_schutz.shader', schutz)

print('pk3', PK3, os.path.getsize(PK3))
subprocess.check_call([sys.executable, os.path.join(WURZEL, 'tools', 'pow2check.py'), PK3])

# MD3 zuruecklesen: Kennung, Flaechen, Shader-Namen
import struct
with zipfile.ZipFile(PK3) as z:
    namen = z.namelist()
    assert namen[-1] == 'shaders/zzz_ow_schau_schutz.shader', namen[-1]
    for welt in ('coruscant', 'tatooine', 'kamino', 'mustafar', 'bespin'):
        roh = z.read(f'models/ow/weltall/ball_{welt}.md3')
        assert roh[:4] == b'IDP3', welt
        nsurf = struct.unpack_from('<i', roh, 84)[0]
        assert nsurf >= 3, (welt, nsurf)
        print(welt, 'flaechen', nsurf)
    text = z.read('openworld/ensembles_zivil.txt').decode('ascii')
    assert 'prefab m_astro_dock' in text and 'prefab jabba_hof' in text
print('paket geprueft')
