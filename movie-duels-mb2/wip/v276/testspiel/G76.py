# G75.py: schreibt je Mission von v2.74 einen Ablauf (cfg) nach /tmp/g fuer das Testspiel. Lauf: run.sh INST NAME SEK
import os
Z = '/tmp/g/'; os.makedirs(Z, exist_ok=True)
R = ['ow_front hin', 'wait 22', 'ow_front tot', 'wait 18']
SCHLACHT = ['ow_tende', 'wait 60', 'ow_front stand'] + (R * 5 + ['ow_front tor', 'wait 50']) * 7 + ['ow_front stand', 'wait 30', 'ow_tmenu liste x', 'ow_front urteil 2', 'wait 100', 'ow_front stand']
def lauf(n, karte, schritte, vorher='', ziel=0, zweig=0, aera=1):
    q = n[:5]
    o = ['con_notifytime 0', 'wait 500'] + [f'ow_tcmd "{x}"' for x in ('wert fuehrung_aus =1;' + vorher).split(';') if x] + ['wait 20', f'ow_mission {q}', 'wait 60', 'ow_tende', 'wait 200'] + ([f'ow_tcmd "quest rm_{q} {ziel}"', 'wait 160'] if ziel else [])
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
        elif a == 'sieg': o += ['ow_tkill', 'wait 12'] * 14 + ['wait 40'] # ein Treffer nimmt hoechstens acht Prozent
        elif a == 'schlacht': o += SCHLACHT
        else: o += [s]
    o += ['ow_tagebuch', 'wait 5', 'ow_tmenu liste x', 'ow_twert cl_tisch cl_barren cl_funk cl_brief cl_keld ga_da ga_zeichen ga_haat ga_beroya', 'ow_clan', 'wait 5', 'quit']
    open(Z + n + '.cfg', 'w').write('\n'.join(o) + '\n'); open(Z + n + '.karte', 'w').write(karte)
F = lambda k: ';'.join(f'quest rm_clan{i} ende hell' for i in range(1, k))
E = ['bild z', 'w 200', 'szene 3', 'w 300']
O, H = 'ow_1313', 'ow_hideout'
V, K, S = 'Vekka Torr', 'Keld Varro', 'Orsk Dral'
# je Mission in Stuecken, jedes unter zwei Minuten: a = Anfang, b, c = ab Ziel N
lauf('clan1a', O, ['bild a', f'rede {V}@gk_vekka / Wofuer / Ich rede / Bis g', f'rede {K}@gk_keld / Sie traegt / Sie selb / Dann lass / Kennst / Acht g', 'bild b'])
lauf('clan1b', O, ['ab 3', 'w 200', 'szene 3', f'rede {V}@gk_vekkab / Vertrag / Gehen', 'bild c'], ziel=3)
lauf('clan1c', H, ['szene 2', 'bild c', f'rede {S}@gk_orsk / Fuer wen / (Kurz / Zuerst essen / Zwei Kl'] + E, ziel=5)
lauf('clan2a', O, ['bild a', 'rede Nixa Brann@gk_nixa / Wer bez / Welchen / Dann soll', 'ab 3', 'w 100', 'rede Eine Mandalorianerin@gk_syla / Wem / (An einen / Komm mit'], F(2))
lauf('clan2c', H, ['szene 2', 'bild c', f'rede {S}@gk_orskb / [Esse / Jeder'] + E, F(2), ziel=4)
lauf('clan3a', H, ['bild a', f'rede {V}@gk_vekkae / Dann lebt / Warum / Ich bringe'], F(3))
lauf('clan3b', O, ['ab 4', 'w 100', 'szene 2', 'rede Ein Helm@gk_tavo / (Zweimal / Es gibt sie. W / Warum / Sie weiss', 'bild b'], F(3), ziel=3)
lauf('clan3c', H, ['szene 2', 'bild c', f'rede {V}@gk_vekkaf / (Einen Sch'] + E, F(3), ziel=5)
lauf('clan4a', H, ['bild a', 'rede Syla Haran@gk_sylac / Das gl / Zum G / Halt'], F(4))
lauf('clan4b', O, ['ab 3', 'w 100', 'szene 2', 'rede Informant Sesk@gk_makler / Er bez / Und wer / Warum / Es ist', 'bild b'], F(4), ziel=3)
lauf('clan4c', H, ['szene 2', 'bild c', f'rede {S}@gk_orskd / Weisst / (In den', 'w 100', 'bild d', 'sieg', 'bild e', 'w 200', 'bild f', f'rede {S}@gk_orskd / Warum / Der Vert'] + E, F(4), ziel=5)
