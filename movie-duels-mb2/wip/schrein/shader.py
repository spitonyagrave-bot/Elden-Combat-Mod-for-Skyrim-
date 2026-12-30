# from the kit of the station (wip/schwarzerstern/shader.py), with blades and leaves. Writes shaders/ow_sr.shader. The light map comes first, then the picture, then the mirror (dst * env + dst), then the glow.
import os, glob
P = 'textures/ow_sr/'

# The game puts all shader files of all mods into one text. One file somewhere before ours with a missing } or " or */ swallows everything
# after it (Joel, 23.12.: grid pattern on every glass and lamp). These lines close whatever is still open; if nothing is, they do nothing.
# The second renderer (rend2) checks every file by itself and refuses this one, there the plain ow_sr.shader counts.
SCHUTZ = '//"\n//*/\n' + '}\n' * 8

KLINGE = dict(rot='1 .10 .05', gelb='1 .82 .16', weiss='.75 .85 1', blau='.12 .32 1')

def ersatz(base):   # pictures under the names that only exist as shaders: should the rules be missing all the same, nothing shows the grid
    from PIL import Image
    d = f'{base}/textures/ow_sr/'
    farbe = dict(weiss=(235, 242, 255), kalt=(150, 200, 255), bern=(255, 170, 70), rot=(255, 50, 35), gruen=(80, 235, 130), alarm=(120, 20, 15), energie=(255, 190, 90), blau=(70, 130, 255), gelb=(255, 220, 80), lila=(190, 80, 255), orange=(255, 120, 30))
    for n, c in farbe.items():
        Image.new('RGB', (16, 16), c).save(d + f'l_{n}.tga'); Image.new('RGB', (16, 16), tuple(x // 14 for x in c)).save(d + f'h_{n}.tga')
    feld = Image.open(d + 'x_feld.tga').convert('L')
    for n, c in (('x_feld_rot', (190, 30, 20)), ('x_feld_blau', (30, 80, 190)), ('x_feld_gold', (190, 120, 40)), ('x_holo', (40, 110, 160))):
        feld.point(lambda v: v).convert('RGB').point([min(255, int(18 * k / 255 + v * k / 255)) for k in c for v in range(256)]).save(d + n + '.tga')
    for n, c in (('x_glas', (14, 18, 26)), ('x_holo_linie', (90, 190, 255)), ('x_strahl_rot', (60, 10, 8)), ('himmel', (6, 8, 18)), ('x_nebel_staub', (20, 15, 10)), ('x_nebel_rot', (14, 4, 4)), ('x_faden_rot', (190, 30, 16)), ('x_faden_blau', (60, 110, 190)), ('x_dreieck_rot', (200, 40, 20)), ('x_motes', (6, 6, 8))): Image.new('RGB', (16, 16), c).save(d + n + '.tga')
    for n, c in KLINGE.items(): Image.open(d + 'x_klinge.tga').convert('L').convert('RGB').point([int(v * float(k)) for k in c.split() for v in range(256)]).save(d + 'k_' + n + '.tga')

def bauen(base):
    T = {os.path.basename(f)[:-4] for f in glob.glob(f'{base}/{P}*.tga')} | {os.path.basename(f)[:-4] for f in glob.glob(f'{base}/{P}*.jpg')}
    G = {t[:-2] for t in T if t.endswith('_g')}; o = []
    def sh(n, *z, bild=None): o.append(f'{P}{n}\n{{\n\tqer_editorimage {P}{bild or n}\n' + ''.join('\t' + x + '\n' for x in z) + '}\n')
    def st(*z): return '{\n' + ''.join('\t\t' + x + '\n' for x in z) + '\t}'
    LM = st('map $lightmap', 'rgbGen identity'); hart = {'f_tempel': .34, 'w_tempel': .10, 'f_sith': .42, 'f_kreis': .42, 'w_sith': .22, 'w_stufe': .25, 'w_grab': .12, 'm_nacht': .5, 'm_marmor': .12, 'm_bronze': .8, 'm_gold': .95, 'm_stahl': .5, 'm_kyber': .8, 'm_schwarz': .5, 'm_jade': .4, 'fels_rot': .1}
    warm = {'f_tempel', 'w_tempel', 'm_bronze', 'm_gold', 'm_marmor'}
    LICHT = {'c_tempel': 500}
    for n in sorted(T):
        if n.endswith('_g') or n[:2] in ('x_', 's_', 'z_', 'k_', 'l_', 'h_') or False: continue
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
    # the same walls with the writing asleep, and the writing alone (switched on when the thing above wakes)
    for n in ('w_sith', 'w_stufe'):
        sh(n + '_tot', LM, st(f'map {P}{n}', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen identity'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_DST_COLOR GL_ONE', 'rgbGen const ( .24 .24 .24 )'), bild=n)
        sh(n + '_wach', 'surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'polygonOffset', st(f'map {P}{n}_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .82 .18 0 .21', 'glow'), bild=n)
    # screens: own light, a slow line runs down
    for n in sorted(T):
        if n[:2] == 's_' and not n.endswith('_g') and n not in ('s_glas', 's_kern'):
            sh(n, 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}{n}_g', 'rgbGen wave noise 0.93 0.09 0 6', 'glow'), st(f'map {P}x_dunst', 'blendFunc GL_DST_COLOR GL_ONE', 'rgbGen const ( .8 .8 .8 )', 'tcMod scale 1 .4', 'tcMod scroll 0 -.35'))
    durch = ['surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'cull none']
    for f, c in (('rot', '.36 .035 .02'), ('blau', '.028 .075 .17'), ('gold', '.42 .22 .06')):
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
    ROT = '1 .16 .06'
    sh('x_motes', *durch, st(f'map {P}x_mote', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .30 .20 .20 )', 'tcMod scroll .012 .035'), st(f'map {P}x_mote', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .34 .08 .05 )', 'tcMod scale 1.6 1.6', 'tcMod scroll -.018 .06'), bild='x_mote')
    for n, c in (('rot', '1 .14 .07'), ('blau', '.35 .62 1')):   # the thread between a ghost and its relic
        sh('x_faden_' + n, *durch, st(f'map {P}x_faden', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'tcMod scroll 0 -1.3', 'glow'), st(f'map {P}x_faden', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'tcMod scale 1 2', 'tcMod scroll 0 -2.1'), bild='x_faden')
    # panes of the great holocron, asleep: a glimmer; awake: two layers of circuits that slide over each other, and the breathing behind it
    sh('s_glas', 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}s_glas_g', 'rgbGen const ( .12 .09 .09 )'), st(f'map {P}s_glas_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .06 .05 0 .13', 'tcMod scale 1.7 1.7', 'tcMod scroll .004 .009'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .09 .07 .08 )'))
    sh('s_glas_wach', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'surfaceparm nonsolid', 'surfaceparm trans', st(f'map {P}s_glas_g', 'rgbGen wave sin .84 .16 0 .21', 'glow'), st(f'map {P}s_glas_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .42 .34 .3 )', 'tcMod scale 1.7 1.7', 'tcMod scroll .012 -.03', 'glow'), st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .34 .07 .02 )', 'tcMod scroll .03 -.07'), bild='s_glas')
    sh('s_kern', *durch, st(f'clampmap {P}s_kern_g', 'blendFunc GL_ONE GL_ONE', 'tcMod rotate 21', 'rgbGen wave sin .8 .2 0 .43', 'glow'), st(f'clampmap {P}s_kern_g', 'blendFunc GL_ONE GL_ONE', 'tcMod rotate -13', 'tcMod stretch sin 1.1 .08 0 .43', 'rgbGen const ( .5 .4 .4 )'))
    for n, c in (('x_dreieck_rot', '1 .22 .09'),): sh(n, *durch, st(f'clampmap {P}x_dreieck', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'glow'), bild='x_dreieck')
    sh('m_blut', 'surfaceparm nolightmap', st('map $whiteimage', 'rgbGen const ( .30 .02 .015 )'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale .4 .4', 'tcMod scroll .05 .11', 'rgbGen const ( .7 .06 .03 )', 'glow'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .55 .2 .18 )'), bild='x_energie')
    sh('m_kyberblau', 'surfaceparm nolightmap', st('map $whiteimage', 'rgbGen const ( .16 .30 .46 )'), st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale .4 .4', 'tcMod scroll .05 .11', 'rgbGen const ( .2 .42 .7 )', 'glow'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .55 .7 .8 )'), bild='x_energie')
    sh('x_spiegelglas', 'surfaceparm nolightmap', st('map $whiteimage', 'rgbGen const ( .012 .010 .014 )'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .22 .19 .24 )'), st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .07 .02 .02 )', 'tcMod scroll .006 -.015'), bild='x_spiegel')
    sh('x_glas', 'surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nolightmap', 'cull none', st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .035 .04 .05 )'), bild='x_spiegel')
    sh('x_energie', *durch, st(f'map {P}x_energie', 'blendFunc GL_ONE GL_ONE', 'tcMod scale 1 2', 'tcMod scroll .1 -1.1', 'glow'))
    sh('x_holo', *durch, st(f'map {P}x_feld', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave noise .5 .12 0 8', 'tcMod scale 1 4', 'tcMod scroll 0 .3', 'glow'), st('map $whiteimage', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen const ( .35 .75 1 )'), bild='x_feld')
    sh('x_holo_linie', *durch, st('map $whiteimage', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .16 .42 .62 )', 'glow'), bild='x_schein')
    for n, z in (('x_caulk', ['nodraw', 'nomarks']), ('x_clip', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'playerclip', 'monsterclip', 'nomarks', 'noimpact']), ('x_trigger', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'trigger', 'nomarks', 'noimpact']), ('x_origin', ['nodraw', 'nonsolid', 'trans', 'origin']), ('x_nichts', ['nodraw', 'nonsolid', 'trans', 'nonopaque', 'nomarks', 'noimpact']), ('x_portal', ['nodraw', 'nonsolid', 'trans', 'areaportal', 'structural']), ('x_hint', ['nodraw', 'nonsolid', 'trans', 'structural', 'hint', 'noimpact']), ('x_skip', ['nodraw', 'nonsolid', 'trans', 'structural', 'skip', 'noimpact'])):
        sh(n, *['surfaceparm ' + x for x in z], bild='x_schein')
    for n, c, d in (('x_nebel_staub', '.16 .12 .085', 2600), ('x_nebel_rot', '.075 .018 .016', 3600)):
        sh(n, 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nonopaque', 'surfaceparm fog', 'surfaceparm nolightmap', f'fogParms ( {c} ) {d}', bild='x_dunst')
    os.makedirs(f'{base}/shaders', exist_ok=True); open(f'{base}/shaders/ow_sr.shader', 'w').write('// Unter dem Tempel\n' + '\n'.join(o))
    os.makedirs(f'{base}/schutz', exist_ok=True); open(f'{base}/schutz/ow_sr_schutz.shader', 'w').write(SCHUTZ + '\n'.join(o))
    ersatz(base)
    return len(o)
if __name__ == '__main__':
    import sys; print(bauen(sys.argv[1]))
