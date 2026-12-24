# G75.py: schreibt je Mission von v2.73 einen Ablauf (cfg) nach /tmp/g fuer das Testspiel. Lauf: run.sh INST NAME SEK
import os
Z = '/tmp/g/'; os.makedirs(Z, exist_ok=True)
R = ['ow_front hin', 'wait 22', 'ow_front tot', 'wait 18']
SCHLACHT = ['ow_tende', 'wait 60', 'ow_front stand'] + (R * 5 + ['ow_front tor', 'wait 50']) * 7 + ['ow_front stand', 'wait 30', 'ow_tmenu liste x', 'ow_front urteil 2', 'wait 100', 'ow_front stand']
def lauf(n, karte, schritte, vorher='', ziel=0, zweig=3, aera=3):
    q = n.rstrip('abcxyz')
    o = ['con_notifytime 0', f'seta ow_aera {aera}', 'seta ow_fraktion 1', f'map {karte}', 'wait 600'] + [f'ow_tcmd "{x}"' for x in (f'wert fuehrung_aus =1;wert imp_dabei =1;wert imp_zweig ={zweig};' + vorher).split(';') if x] + ['wait 20', f'ow_mission {q}', 'wait 60', 'ow_tende', 'wait 200'] + ([f'ow_tcmd "quest rm_{q} {ziel}"', 'wait 160'] if ziel else [])
    for s in schritte:
        a, _, r = s.partition(' ')
        if a == 'rede':
            w, *wahl = [x.strip() for x in r.split('/')]; f, d = w.split('@')
            o += ['ow_tkill', 'ow_tende', 'wait 25', 'ow_tende', 'wait 25', f'ow_tdia "{f}" "figur {d}"', f'ow_twer "{f}"', 'wait 4', f'ow_twer "{f}"', f'ow_tdia "{f}" "figur {d}"', 'wait 8']
            for x in wahl: o += ['ow_tmenu liste x', f'ow_tmenu wahl "{x}"', 'wait 6']
            o += ['wait 60']
        elif a == 'ab':
            for k in range(int(r)): o += ['ow_tab', 'wait 90', f'screenshot {n}_s{k}', 'ow_tkill', 'wait 5', 'ow_tab x', 'wait 40', 'ow_tende', 'wait 40']
            o += ['ow_tende', 'wait 60', 'ow_tab', 'wait 60', 'ow_tab', 'wait 60', 'ow_tende']
        elif a == 'w': o += [f'wait {r}']
        elif a == 'szene': o += ['ow_tende', 'wait 30'] * int(r)
        elif a == 'bild': o += [f'screenshot {n}_{r}']
        elif a == 'cmd': o += [f'ow_tcmd "{r}"', 'wait 4']
        elif a == 'karte': o += ['wait 20', f'map {r}', 'wait 600']
        elif a == 'schlacht': o += SCHLACHT
        else: o += [s]
    o += ['ow_tagebuch', 'wait 5', 'ow_tmenu liste x', 'ow_twert sc_suppe sc_schweigen sc_bericht sc_warn sc_dorf el_schuss el_haus el_halt fl_wahl fl_buch fl_kurs fl_ende fl_moff mo_kast mo_stuhl', 'ow_rolle', 'wait 5', 'quit']
    open(Z + n + '.cfg', 'w').write('\n'.join(o) + '\n'); open(Z + n + '.karte', 'w').write(karte)
F = lambda w, k: ';'.join(f'quest rm_{w}{i} ende hell' for i in range(1, k))
RI, T, B = 'TS-331, Rinde', 'ff_tatooine_v1', 'byss_outpost'
E = ['bild z', 'w 200', 'szene 3', 'w 400']
lauf('scout1', B, ['bild a', 'rede Sergeant Farn@sc_farn / Was hat / Warum / Und wer / Ich sehe', 'karte ' + T, 'bild b', 'ab 5', f'rede {RI}@sc_rinde / Sie st / Und da / Viell / Essen'] + E)
lauf('scout2', T, ['bild a', f'rede {RI}@sc_rinde2 / Und der / Ich gehe / Meinen', 'ab 5', 'rede Oda Tann@sc_tann / Seit / Und der / Nein / (Nicken'] + E, F('scout', 2))
lauf('scout3', T, ['bild a', f'rede {RI}@sc_rinde3 / Besuch / Ich gehe / Einver', 'ab 5', 'rede Ein Mann mit neuen Schuhen@sc_gast / Ich will / Wie sch / (Ihm / Ich war', 'szene 1', f'rede {RI}@sc_rinde3 / Was w / Es gibt / Schreib'] + E, F('scout', 3))
lauf('scout4', B, ['bild a', 'rede Captain Sade Holm@sc_holm / Dann war / Da wohnen / (Zu Serg / (Das Geraet nehmen', 'karte ' + T, 'bild b', 'szene 1', 'schlacht', 'w 900', 'bild c', f'rede {RI}@sc_rinde4 / Heute / Da l / (Dich'] + E, F('scout', 4) + ';wert sc_bericht =1')
lauf('scout4b', B, ['rede Captain Sade Holm@sc_holm / Und wohin / Selbst', 'karte ' + T, 'szene 1', 'w 300', 'szene 1', 'w 900', f'rede {RI}@sc_rinde4 / Sie hat / Da l / (Dich'] + E, F('scout', 4) + ';wert sc_bericht =3')
H = 'Sergeant Halt'
lauf('elite1', 'ISF', ['bild a', f'rede {H}@el_halt / Halt. Ist / Womit / Verst', 'ab 5', 'rede ES-02, Zwo@el_zwo / (Weiter', f'rede {H}@el_halt1b / Sergeant?'] + E, zweig=4, aera=2)
lauf('elite2', 'ISF', ['bild a', 'rede Leutnant Vey@el_vey / Was f / Wie k / [Kontr / Zwo. / Dort', 'karte Taris_RP', 'bild b', 'ow_rebell stand', 'ow_rebell hol', 'w 60', 'ow_rebell hol', 'w 120', 'bild c', 'ow_rebell hol', 'w 60', 'ow_rebell stand', 'ow_rebell raus', 'w 500', 'ow_rebell stand', f'rede {H}@el_halt2b / Das sind / Und der / Der Funk', 'karte ISF', 'rede ES-07, Sieben@el_sieben / Was hat / Gib / Schreib'] + E, F('elite', 2), zweig=4, aera=2)
lauf('elite3', 'JKG_ImperialBase', ['bild a', f'rede {H}@el_halt3 / Wann / Was s / Ich l', 'ab 5', 'rede Zeugwart Ovik@el_ovik / Und wer / Wer f / Danke', 'rede CT-1180 Schuss@el_schuss / Woher k / Woher h / Und Halt / Und Sie / Warum / Ich habe', f'rede {H}@el_halt3b / (Dich / Ich weiss / Was m / Man kann'] + E, F('elite', 3), zweig=4, aera=2)
lauf('elite4', 'ISF', ['bild a', 'rede Leutnant Vey@el_vey4 / Endg / Wollen / Sehen', 'ab 5', 'rede Halt@el_halt4 / Halt. / Warum / (Zwo / (Sieben / (Wieder / Nein'] + E, F('elite', 4) + ';wert el_schuss =2', zweig=4, aera=2)
V, P, X = 'Commander Isha Vorn', 'Steuermann Pell', 'ROisd1sp'
lauf('flotte1', X, ['bild a', f'rede {V}@fl_vorn / Einer / Von wem / Ich rede', f'rede {P}@fl_pell / Was sagt A / Und K / Ruf / Es ist'] + E, zweig=5)
lauf('flotte2', 'venator', ['bild a', 'rede Transportmeisterin Lenz@fl_lenz / Was g / Dann f / Alle', 'w 200', 'ow_schlacht', 'bild b', 'cmd quest rm_flotte2 3', 'w 60', 'rede Transportmeisterin Lenz@fl_lenz / Auf b / Ich finde'] + E, F('flotte', 2), zweig=5)
lauf('flotte3', 'carrack', ['bild a', f'rede {V}@fl_vorn3 / Sie gl / Ich sehe / Was ist', 'ab 5', 'rede Admiral Relk@fl_relk / Ich habe / An Bord / (Das Glas u', 'rede Kommodore Tolm@fl_tolm / Sie haben um / Und die / (An / (Das Buch'] + E, F('flotte', 3), zweig=5)
lauf('flotte4', X, ['bild a', f'rede {P}@fl_pell4 / Funk / Wie sch / Dann sch', 'szene 1', f'rede {V}@fl_vorn4 / Pell s / Es gibt / Dann muss / (Dich', 'bild b', 'szene 1', 'w 900', 'rede Grossmoff Tarkin@fl_tarkin / Meiner'] + E, F('flotte', 4) + ';wert fl_buch =1', zweig=5)
lauf('moff1', 'carrack', ['bild a', 'ow_twer', 'rede Adjutantin Tamsin Orle@mo_orle / Was ist / Sonst / Ich suche', 'ab 5', 'rede Brunnenmeister Kast@mo_kast / Sie warten / Dreib / Sie salzt / (Unter', 'szene 1', 'rede Faehnrich Iven@mo_iven / Zeig / Was g / (Auf / Das war', 'cmd zw stand'] + E, 'quest rm_impaus ende hell;wert moff =1;wert sc_dorf =1', zweig=3)
