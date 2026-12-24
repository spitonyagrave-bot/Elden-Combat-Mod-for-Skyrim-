# schreibt shaders/ow_13.shader und die Ersatzbilder. Reihenfolge je Flaeche: Licht, Bild, Spiegel, Leuchten
import os, glob
P = 'textures/ow_13/'
SCHUTZ = '//"\n//*/\n' + '}\n' * 8     # schliesst, was eine fremde Shaderdatei davor offen laesst
NEON = dict(cyan=(60, 225, 255), magenta=(255, 50, 190), orange=(255, 130, 30), gruen=(120, 255, 70), gelb=(255, 205, 50), lila=(165, 80, 255), rot=(255, 48, 30), blau=(50, 110, 255), warm=(255, 176, 96), weiss=(235, 240, 255), kalt=(150, 200, 255), bern=(255, 170, 70))
DURCH = ['surfaceparm trans', 'surfaceparm nonopaque', 'surfaceparm nonsolid', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'cull none']
HOLO = {'x_holo': (.22, .62, .95), 'x_holo_pink': (.95, .25, .70), 'x_holo_gold': (.95, .60, .16)}

def ersatz(base):   # fehlen die Regeln doch einmal, zeigt nichts das Gittermuster
    from PIL import Image
    d = f'{base}/{P}'
    for n, c in NEON.items():
        Image.new('RGB', (16, 16), c).save(d + f'l_{n}.tga')
        for k in 'hp': Image.new('RGB', (16, 16), tuple(x // 14 for x in c)).save(d + f'{k}_{n}.tga')
    for n, c in list(HOLO.items()) + [('x_glas', (.05, .06, .09)), ('x_holo_linie', (.3, .7, 1)), ('himmel', (.03, .1, .09)), ('x_nebel_tief', (.03, .08, .08)), ('x_nebel', (.03, .08, .08)), ('x_nebel_warm', (.07, .06, .04)), ('x_verkehr2', (.1, .05, .03)), ('x_wolke', (.1, .05, .06))]: Image.new('RGB', (16, 16), tuple(int(x * 90) for x in c)).save(d + n + '.tga')
    for f, c in (('blau', (30, 80, 190)), ('gold', (190, 120, 40)), ('rot', (190, 30, 20))): Image.new('RGB', (16, 16), tuple(x // 3 for x in c)).save(d + f'x_feld_{f}.tga')

def bauen(base):
    T = {os.path.basename(f)[:-4] for e in ('tga', 'jpg') for f in glob.glob(f'{base}/{P}*.{e}')}; G = {t[:-2] for t in T if t.endswith('_g')}; o = []
    def sh(n, *z, bild=None): o.append(f'{P}{n}\n{{\n\tqer_editorimage {P}{bild or n}\n' + ''.join('\t' + x + '\n' for x in z if x) + '}\n')
    def st(*z): return '{\n' + ''.join('\t\t' + x + '\n' for x in z) + '\t}'
    rgb = lambda c, k=1: 'rgbGen const ( %.3f %.3f %.3f )' % tuple(min(1, x / 255 * k) for x in c)
    LM = st('map $lightmap', 'rgbGen identity')
    MAL = lambda n: st(f'map {P}{n}', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen identity')
    LEUCHT = lambda n, w='rgbGen identity': st(f'map {P}{n}_g', 'blendFunc GL_ONE GL_ONE', w, 'glow')
    hart = {'m_gold': .55, 'm_bronze': .5, 'm_stahl': .45, 'm_schwarz': .35, 'm_rohr': .25, 'w_trommel': .16, 'm_beskar': .55, 'f_hq': .16, 'w_fliesen': .14, 'm_holz': .25, 'm_leder_rot': .14, 'm_dunkel': .14, 'm_kyber': .7}
    for n in sorted(T):
        if n.endswith('_g') or n[:2] in ('x_', 's_', 'z_', 'l_', 'h_', 'p_') and n not in ('p_kiste', 'p_kiste_rot', 'p_konsole') or n == 'himmel': continue
        z = ['surfaceparm metalsteps'] if n[0] == 'f' and n not in ('f_teppich', 'f_cantina', 'f_tunnel', 'f_hq') or n in ('m_dunkel', 'm_stahl', 'm_schwarz') else []
        if n.startswith('w_turm') or n == 'w_ferne':   # ferne Haeuser: eigenes Licht, keine Lichtkarte
            sh(n, 'surfaceparm nolightmap', st(f'map {P}{n}', 'rgbGen const ( .30 .46 .44 )'), LEUCHT(n)); continue
        if n in ('f_loch', 'g_gitter'):
            sh(n, *z, 'cull none', 'surfaceparm trans', 'surfaceparm nonopaque', 'q3map_alphashadow', st(f'map {P}{n}', 'alphaFunc GE128', 'depthWrite', 'rgbGen identity'), st('map $lightmap', 'blendFunc GL_DST_COLOR GL_ZERO', 'depthFunc equal', 'rgbGen identity')); continue
        if n in ('f_strasse', 'f_dach', 'f_platte', 'f_tunnel'):   # nass: wo das Bild durchsichtig ist, spiegelt sich die Stadt
            sh(n, *z, st(f'map {P}x_neonspiegel', 'tcGen environment', 'tcMod scale 1.6 1', 'rgbGen const ( .95 .95 .95 )'), st(f'map {P}{n}', 'blendFunc GL_ONE_MINUS_SRC_ALPHA GL_SRC_ALPHA', 'rgbGen identity'), st('map $lightmap', 'blendFunc GL_DST_COLOR GL_ZERO', 'rgbGen identity')); continue
        warm = n in ('m_gold', 'm_bronze', 'f_hq', 'm_holz')
        sh(n, *z, 'cull none' if n.startswith('m_plane') else '', LM, MAL(n), st(f"map {P}{'x_spiegel_warm' if warm else 'x_neonspiegel'}", 'tcGen environment', 'blendFunc GL_DST_COLOR GL_ONE', 'rgbGen const ( %g %g %g )' % ((hart[n],) * 3)) if n in hart else '', LEUCHT(n) if n in G else '')
    # Schilder: eigenes Licht. Manche zucken, manche atmen, eine Roehre ist kaputt
    ART = {'s_cantina': 'wave noise .82 .30 0 9', 's_hoch_rot': 'wave noise .9 .16 0 5', 's_taverne': 'wave noise .86 .2 0 7', 's_pfeil': 'wave square .62 .38 0 1.3', 's_slot1': 'wave sin .8 .2 0 1.7', 's_slot2': 'wave sin .8 .2 .3 1.3', 's_slot3': 'wave sin .8 .2 .6 1.5', 's_lila': 'wave sin .88 .12 0 .3', 's_klein2': 'wave noise .7 .4 .3 11', 's_bogen': 'wave sin .8 .2 0 2.1', 's_auge': 'wave sin .8 .2 0 .25', 's_grube': 'wave square .8 .2 0 .8', 's_kredit': 'wave square .75 .25 0 .5'}
    for n in sorted(T):
        if n[:2] == 's_' and not n.endswith('_g'):
            sh(n, 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}{n}_g', 'rgbGen ' + ART.get(n, 'wave noise .95 .06 0 6'), 'glow'), st(f'map {P}x_dunst', 'blendFunc GL_DST_COLOR GL_ONE', 'rgbGen const ( .5 .5 .5 )', 'tcMod scale 1 .4', 'tcMod scroll 0 -.35') if n in ('s_kurse', 's_teal', 's_wasch') else '')
        if n[:2] == 'z_' and not n.endswith('_g'): sh(n, 'polygonOffset', 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nomarks', st(f'map {P}{n}', 'blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA', 'rgbGen exactVertex'))
    for n, c in NEON.items():   # l_ Roehre, h_ Schein darum, p_ Spiegelbild auf nassem Boden
        hell = tuple(min(255, int(x * .82 + 46)) for x in c)
        sh('l_' + n, 'cull none', 'surfaceparm nomarks', 'surfaceparm nolightmap', st('map $whiteimage', rgb(hell), 'glow'), bild='x_schein')
        sh('h_' + n, *DURCH, st(f'clampmap {P}x_schein', 'blendFunc GL_ONE GL_ONE', rgb(c, .40)), bild='x_schein')
        sh('p_' + n, *DURCH, 'polygonOffset', st(f'clampmap {P}x_streif', 'blendFunc GL_ONE GL_ONE', rgb(c, .50), 'tcMod turb 0 .012 0 .35'), bild='x_streif')
    for f, c in (('rot', '.36 .035 .02'), ('blau', '.06 .15 .33'), ('gold', '.42 .22 .06')): sh('x_feld_' + f, *DURCH, 'surfaceparm forcefield', st(f'map {P}x_feld', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )', 'tcMod scroll 0 .07'), bild='x_feld')
    for n, c in (('x_strahl', '.5 .5 .55'), ('x_strahl_warm', '.9 .9 .9')): sh(n, *DURCH, 'q3map_notjunc', st(f'clampmap {P}{n}', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {c} )'))
    sh('x_kegel', *DURCH, 'q3map_notjunc', st(f'clampmap {P}x_kegel', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .13 .24 .22 )'))
    sh('x_dampf', *DURCH, st(f'clampmap {P}x_dampf', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave sin .20 .07 0 .13'), st(f'map {P}x_dunst', 'blendFunc GL_DST_COLOR GL_ONE', 'tcMod scroll .02 .22', 'rgbGen const ( .4 .4 .4 )'))
    sh('x_dunst', *DURCH, st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .13 .24 .22 )', 'tcMod scroll .013 .008'), st(f'map {P}x_dunst', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .14 .20 .14 )', 'tcMod scale .7 .7', 'tcMod scroll -.009 .017'))
    sh('x_verkehr', *DURCH, st(f'map {P}x_verkehr', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .9 .9 .9 )', 'tcMod scroll -.045 0', 'glow'))
    sh('x_verkehr2', *DURCH, st(f'map {P}x_verkehr', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .8 .8 .8 )', 'tcMod scroll .07 0', 'glow'), bild='x_verkehr')
    for n, c in HOLO.items():
        k = '%g %g %g' % c; h = '%g %g %g' % tuple(x * .55 for x in c)
        sh(n, *DURCH[:5], st(f'map {P}x_holofigur', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {h} )', 'tcMod scroll 0 .22', 'glow'), st(f'map {P}x_feld', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {h} )', 'tcMod scale 1 3', 'tcMod scroll 0 -.4'), st(f'map {P}x_spiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', f'rgbGen const ( {h} )'), bild='x_holofigur')
    sh('x_holo_linie', *DURCH, st('map $whiteimage', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .16 .42 .62 )', 'glow'), bild='x_schein')
    sh('x_glas', *DURCH[:2], 'surfaceparm nolightmap', 'cull none', st(f'map {P}x_neonspiegel', 'tcGen environment', 'blendFunc GL_ONE GL_ONE', 'rgbGen const ( .10 .10 .12 )'), bild='x_spiegel')
    sh('himmel', 'surfaceparm sky', 'surfaceparm noimpact', 'surfaceparm nomarks', 'surfaceparm nolightmap', 'q3map_globaltexture', 'q3map_lightRGB .42 .80 .74', 'q3map_skylight 60 2', 'skyParms textures/ow_13_himmel/nacht 1024 -', bild='x_energie')
    for n, z in (('x_caulk', 'nodraw nomarks'), ('x_clip', 'nodraw nonsolid trans nonopaque playerclip monsterclip nomarks noimpact'), ('x_leiter', 'nodraw nonsolid trans nonopaque ladder nomarks noimpact'), ('x_trigger', 'nodraw nonsolid trans nonopaque trigger nomarks noimpact'), ('x_origin', 'nodraw nonsolid trans origin'), ('x_nichts', 'nodraw nonsolid trans nonopaque nomarks noimpact'), ('x_hint', 'nodraw nonsolid trans structural hint noimpact'), ('x_skip', 'nodraw nonsolid trans structural skip noimpact')):
        sh(n, *['surfaceparm ' + x for x in z.split()], bild='x_schein')
    sh('m_kohle_an', 'surfaceparm nomarks', 'surfaceparm nolightmap', st(f'map {P}m_kohle', 'rgbGen wave sin .9 .1 0 .4'), st(f'map {P}m_kohle_g', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave noise .7 .4 0 3', 'glow'), bild='m_kohle')
    sh('x_feuer', *DURCH, 'deformVertexes autosprite2', st(f'clampmap {P}x_streif', 'blendFunc GL_ONE GL_ONE', 'rgbGen wave noise .8 .35 0 9', 'tcMod turb 0 .09 0 1.7'), bild='x_streif')
    sh('x_nebel_tief', 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nonopaque', 'surfaceparm fog', 'surfaceparm nolightmap', 'fogParms ( .030 .085 .080 ) 1700', bild='x_dunst')
    sh('x_nebel', 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nonopaque', 'surfaceparm fog', 'surfaceparm nolightmap', 'fogParms ( .040 .115 .105 ) 5600', bild='x_dunst')
    sh('x_nebel_warm', 'surfaceparm trans', 'surfaceparm nonsolid', 'surfaceparm nonopaque', 'surfaceparm fog', 'surfaceparm nolightmap', 'fogParms ( .075 .060 .045 ) 4200', bild='x_dunst')
    os.makedirs(f'{base}/shaders', exist_ok=True); open(f'{base}/shaders/ow_13.shader', 'w').write('// Level 1313\n' + '\n'.join(o)); os.makedirs(f'{base}/schutz', exist_ok=True); open(f'{base}/schutz/ow_13_schutz.shader', 'w').write(SCHUTZ + '\n'.join(o)); ersatz(base); return len(o)
if __name__ == '__main__':
    import sys; print(bauen(sys.argv[1]))
