# from the kit of the station (wip/schwarzerstern/shader.py), with blades and leaves. Writes shaders/ow_os.shader. The light map comes first, then the picture, then the mirror (dst * env + dst), then the glow.
import os, glob
P = 'textures/ow_os/'

# The game puts all shader files of all mods into one text. One file somewhere before ours with a missing } or " or */ swallows everything
# after it (Joel, 23.12.: grid pattern on every glass and lamp). These lines close whatever is still open; if nothing is, they do nothing.
# The second renderer (rend2) checks every file by itself and refuses this one, there the plain ow_os.shader counts.
SCHUTZ = '//"\n//*/\n' + '}\n' * 8

KLINGE = dict(blau='.12 .32 1', gruen='.14 1 .22', gelb='1 .82 .16', lila='.62 .16 1', weiss='.75 .85 1', orange='1 .42 .06')

def ersatz(base):   # pictures under the names that only exist as shaders: should the rules be missing all the same, nothing shows the grid
    from PIL import Image
    d = f'{base}/textures/ow_os/'
    farbe = dict(weiss=(235, 242, 255), kalt=(150, 200, 255), bern=(255, 170, 70), rot=(255, 50, 35), gruen=(80, 235, 130), alarm=(120, 20, 15), energie=(255, 190, 90), blau=(70, 130, 255), gelb=(255, 220, 80), lila=(190, 80, 255), orange=(255, 120, 30))
    for n, c in farbe.items():
        Image.new('RGB', (16, 16), c).save(d + f'l_{n}.tga'); Image.new('RGB', (16, 16), tuple(x // 14 for x in c)).save(d + f'h_{n}.tga')
    feld = Image.open(d + 'x_feld.tga').convert('L')
    for n, c in (('x_feld_rot', (190, 30, 20)), ('x_feld_blau', (30, 80, 190)), ('x_feld_gold', (190, 120, 40)), ('x_holo', (40, 110, 160))):
        feld.point(lambda v: v).convert('RGB').point([min(255, int(18 * k / 255 + v * k / 255)) for k in c for v in range(256)]).save(d + n + '.tga')
    for n, c in (('x_glas', (14, 18, 26)), ('x_holo_linie', (90, 190, 255)), ('x_strahl_rot', (60, 10, 8)), ('himmel', (6, 8, 18)), ('x_nebel_staub', (20, 15, 10))): Image.new('RGB', (16, 16), c).save(d + n + '.tga')
    for n, c in KLINGE.items(): Image.open(d + 'x_klinge.tga').convert('L').convert('RGB').point([int(v * float(k)) for k in c.split() for v in range(256)]).save(d + 'k_' + n + '.tga')
    Image.open(d + 'x_energie.tga').convert('RGB').save(d + 'x_energie_boden.tga'); Image.open(d + 'x_energie.tga').convert('RGB').save(d + 'x_stern.tga')

def bauen(base):
    T = {os.path.basename(f)[:-4] for f in glob.glob(f'{base}/{P}*.tga')} | {os.path.basename(f)[:-4] for f in glob.glob(f'{base}/{P}*.jpg')}
    G = {t[:-2] for t in T if t.endswith('_g')}; o = []
    def sh(n, *z, bild=None): o.append(f'{P}{n}\n{{\n\tqer_editorimage {P}{bild or n}\n' + ''.join('\t' + x + '\n' for x in z) + '}\n')
    def st(*z): return '{\n' + ''.join('\t\t' + x + '\n' for x in z) + '\t}'
    LM = st('map $lightmap', 'rgbGen identity'); hart = {'f_fliesen': .3, 'f_sonne': .34, 'w_schmiede': .3, 'w_grab': .14, 'm_bronze': .8, 'm_stahl': .5, 'm_kyber': .8, 'm_schwarz': .5}
    warm = {'f_fliesen', 'f_sonne', 'w_schmiede', 'w_grab', 'm_bronze'}
    LICHT = {'c_gang': 900}
    for n in sorted(T):
        if n.endswith('_g') or n[:2] in ('x_', 's_', 'z_', 'k_', 'l_', 'h_') or n == 'himmel': continue
        z = []; S = []
        if n[0] in 'fgt' or n.startswith('m_'): pass
        if n in ('f_loch', 'g_gitter'):
            z += ['cull none', 'surfaceparm trans', 'surfaceparm nonopaque', 'q3map_alphashadow']; a = 'alphaFunc GE128'
            S = [st(f'map {P}{n}', a, 'depthWrite', 'rgbGen identity'), st('map $lightmap', 'blendFunc GL_ONE GL_ZERO', 'depthFunc equal', 'rgbGen identity'), st(f'map {P}{n}', 'blendFunc GL_DST_COLOR GL_ZERO', 'depthFunc equal', 'rgbGen identity')]  # light first, so that more light styles can be added
        else:
            S = [LM, st(f'map {P}{n}', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen identity')]
            if n in hart: h = hart[n]; S.append(st(f"map {P}{'x_spiegel_warm' if n in warm else 'x_spiegel'}", 'tcGen environment', 'blendFunc GL_DST_COLOR GL_ONE', f'rgbGen const ( {h} {h} {h} )'))
        if n == 'm_kyber': S.append(st(f'map {P}x_energie', 'tcMod scale .4 .4', 'tcMod scroll .05 .11', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .5 .22 0 .35', 'glow') if False else st('map $whiteimage', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .10 .34 .42 )', 'glow'))
        if n in G: S.append(st(f'map {P}{n}_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen identity', 'glow'))
        if n in LICHT: z += [f'q3map_lightimage {P}{n}_g.jpg', f'q3map_surfacelight {LICHT[n]}']
        z.append('q3map_nonplanar') if n.startswith('fels') else None
        sh(n, *[x for x in z if x], *S)
    # screens: own light, a slow line runs down
    for n in sorted(T):
        if n[:2] == 's_' and not n.endswith('_g'):
            sh(n, 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}{n}_g', 'rgbGen wave noise 0.93 0.09 0 6', 'glow'), st(f'map {P}x_dunst', 'blendFunc GL_DST_COLOR GL_ONE', 'rgbGen const ( .8 .8 .8 )', 'tcMod scale 1 .4', 'tcMod scroll 0 -.35'))
    durch = ['surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'cull none']
    for f, c in (('rot', '.36 .035 .02'), ('blau', '.06 .15 .33'), ('gold', '.42 .22 .06')):
        sh('x_feld_' + f, *durch, 'surfaceparm forcefield', st(f'map {P}x_feld', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'tcMod scroll 0 .07'), st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'tcMod scroll .11 -.17', 'tcMod turb 0 .1 0 .3'), bild='x_feld')
    for n, c in (('x_strahl', '.55 .55 .6'), ('x_strahl_warm', '1 1 1')):
        sh(n, *durch, 'q3map_notjunc', st(f'clampmap {P}{n}', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )'))
    sh('x_lichtstrahl', *durch, st(f'map {P}x_klinge', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .45 .75 1 )', 'glow'), bild='x_klinge')
    sh('x_strahl_rot', *durch, st(f'clampmap {P}x_strahl', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .9 .12 .06 )'), bild='x_strahl')
    sh('x_dunst', *durch, st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .5 .4 .3 )', 'tcMod scroll .013 .008'), st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .3 .3 .4 )', 'tcMod scale .7 .7', 'tcMod scroll -.009 .017'))
    # lamps: one shader per colour, bright in themselves
    for f, c, k in (('weiss', '1 1 1', ''), ('kalt', '.72 .88 1', ''), ('bern', '1 .66 .27', ''), ('rot', '1 .16 .09', ''), ('gruen', '.4 1 .5', ''), ('alarm', '1 .1 .05', 'w'), ('energie', '1 .75 .4', 'w'), ('blau', '.3 .5 1', ''), ('gelb', '1 .86 .35', ''), ('lila', '.75 .35 1', ''), ('orange', '1 .5 .15', '')):
        sh('l_' + f, 'cull none', 'surfaceparm nomarks', 'surfaceparm nolightmap', st('map $whiteimage', f'rgbGen const ( {c} )' if not k else 'rgbGen wave sin .72 .28 0 .9', 'glow'), *([st('map $whiteimage', 'blendFunc GL_DST_COLOR GL_ZERO', f'rgbGen const ( {c} )')] if k else []), bild='x_schein')
        sh('h_' + f, *durch, st(f'clampmap {P}x_schein', 'blendFunc GL_ONE GL_ONE', f"rgbGen const ( {' '.join('%g' % (float(x or 0) * .42) for x in c.split())} )"), bild='x_schein')
    # a burning blade: soft colour around a white core, humming a little
    for n, c in KLINGE.items():
        sh('k_' + n, *durch, st(f'clampmap {P}x_klinge', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'glow'), st(f'clampmap {P}x_klinge', 'blendFunc GL_ONE GL_ONE', 'tcMod stretch sin .42 .012 0 9', 'rgbGen const ( .9 .9 .9 )', 'glow'), bild='x_klinge')
    sh('x_laub', 'surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'cull none', 'q3map_alphashadow', 'deformVertexes wave 160 sin 0 1.6 0 .13', st(f'map {P}x_laub', 'alphaFunc GE128', 'depthWrite', 'rgbGen exactVertex'))
    sh('x_asche', *durch, st(f'map {P}x_asche', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .55 .5 .45 )', 'tcMod scroll .017 -.06'), st(f'map {P}x_asche', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .4 .36 .32 )', 'tcMod scale 1.6 1.6', 'tcMod scroll -.025 -.09'))
    sh('x_glas', 'surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nolightmap', 'cull none', st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .035 .04 .05 )'), bild='x_spiegel')
    sh('x_stern', 'surfaceparm nolightmap', st('map $whiteimage', 'rgbGen const ( .05 .03 .02 )'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scroll .05 .02', 'tcMod turb 0 .06 0 .2', 'glow'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale 1.7 1.7', 'tcMod scroll -.07 .04', 'rgbGen const ( .8 .5 .3 )', 'glow'), st(f'map {P}x_spiegel_warm', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .3 .3 .3 )'), bild='x_energie')
    sh('x_energie', *durch, st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale 1 2', 'tcMod scroll .1 -1.1', 'glow'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale 2 1', 'tcMod scroll -.2 -.7', 'rgbGen const ( .6 .4 .3 )'))
    sh('x_energie_boden', 'surfaceparm nolightmap', st(f'map {P}x_energie', 'tcMod scale .5 .5', 'tcMod scroll .02 .05', 'tcMod turb 0 .05 0 .15'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale .23 .23', 'tcMod scroll -.03 .02', 'rgbGen const ( .8 .4 .2 )'), bild='x_energie')
    sh('x_holo', *durch, st(f'map {P}x_feld', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave noise .5 .12 0 8', 'tcMod scale 1 4', 'tcMod scroll 0 .3', 'glow'), st('map $whiteimage', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen const ( .35 .75 1 )'), bild='x_feld')
    sh('x_holo_linie', *durch, st('map $whiteimage', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .16 .42 .62 )', 'glow'), bild='x_schein')
    sh('himmel', 'surfaceparm sky', 'surfaceparm noimpact', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'q3map_noFog', 'q3map_globaltexture', *(('q3map_sunExt 1 .62 .36 150 238 34 3 12', 'q3map_skylight 110 3') if os.environ.get('FEIN') else ('q3map_sunExt 1 .62 .36 150 238 34 0 1', 'q3map_skylight 110 2')), 'skyParms textures/ow_os_himmel/ossus 1024 -', bild='x_energie')
    for n, z in (('x_caulk', ['nodraw', 'nomarks']), ('x_clip', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'playerclip', 'monsterclip', 'nomarks', 'noimpact']), ('x_trigger', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'trigger', 'nomarks', 'noimpact']), ('x_origin', ['nodraw', 'nonsolid', 'trans', 'origin']), ('x_nichts', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'nomarks', 'noimpact']), ('x_portal', ['nodraw', 'nonsolid', 'trans', 'areaportal', 'structural']), ('x_hint', ['nodraw', 'nonsolid', 'trans', 'structural', 'hint', 'noimpact']), ('x_skip', ['nodraw', 'nonsolid', 'trans', 'structural', 'skip', 'noimpact'])):
        sh(n, *['surfaceparm ' + x for x in z], bild='x_schein')
    for n, c, d in (('x_nebel_staub', '.16 .12 .085', 2600),):
        sh(n, 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nonopaque', 'surfaceparm fog', 'surfaceparm nolightmap', f'fogParms ( {c} ) {d}', bild='x_dunst')
    os.makedirs(f'{base}/shaders', exist_ok=True); open(f'{base}/shaders/ow_os.shader', 'w').write('// Die Kammer unter Ossus\n' + '\n'.join(o))
    os.makedirs(f'{base}/schutz', exist_ok=True); open(f'{base}/schutz/ow_os_schutz.shader', 'w').write(SCHUTZ + '\n'.join(o))
    ersatz(base)
    return len(o)
if __name__ == '__main__':
    import sys; print(bauen(sys.argv[1]))
