# G74.py: schreibt je Mission von "Die Rechnung" einen Ablauf (cfg) nach /tmp/g fuer das Testspiel. Lauf: run.sh INST NAME SEK
import os
Z = '/tmp/g/'; os.makedirs(Z, exist_ok=True)
TX, VZ = 'Taktikdroide TX-44', 'Einheit Vierzehn'
R = ['ow_front hin', 'wait 22', 'ow_front tot', 'wait 18']
SCHLACHT = ['ow_tende', 'wait 60', 'ow_front stand'] + (R * 5 + ['ow_front tor', 'wait 50']) * 9 + ['ow_front stand', 'wait 30', 'ow_tmenu liste x', 'ow_front urteil 2', 'wait 100', 'ow_front stand']
def lauf(n, karte, schritte, vorher='', ziel=0):
    o = ['con_notifytime 0', 'seta ow_aera 1', 'seta ow_fraktion 7', 'wait 250'] + [f'ow_tcmd "{x}"' for x in ('wert fuehrung_aus =1;' + vorher).split(';') if x] + ['wait 20', f'ow_mission {n.rstrip("abcx")}', 'wait 60', 'ow_tende', 'wait 200'] + ([f'ow_tcmd "quest rm_{n.rstrip("abcx")} {ziel}"', 'wait 160'] if ziel else [])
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
    o += ['ow_tagebuch', 'wait 5', 'ow_tmenu liste x', 'ow_twert re_vierzehn re_buch re_linse re_meldung re_deck re_null re_ende re_name ku_fehler ku_teile', 'ow_rolle', 'wait 5', 'quit']
    open(Z + n + '.cfg', 'w').write('\n'.join(o) + '\n'); open(Z + n + '.karte', 'w').write(karte)
F = lambda k: ';'.join(f'quest rm_rechnung{i} ende hell' for i in range(1, k))
lauf('rechnung1', 'duel_tradefed', ['bild a', f'rede {TX}@rk_tx1 / Wof / Dann w / Fang', 'karte duel_theed', 'bild b', 'schlacht', 'bild c', f'rede {VZ}@rk_vz1 / Wo / (Einen / Du passt', 'karte duel_tradefed', f'rede {TX}@rk_tx1b / Einer / Der B / Du hast', 'bild d', 'szene 2', 'w 60'])
lauf('rechnung2', 'duel_tradefed', ['bild a', f'rede {TX}@rk_tx2 / Die Bank / Dann / [Wrack / Vierzehn / Dort', 'karte duel_mygeeto', 'bild b', 'ow_rebell stand', 'ow_rebell hol', 'w 60', 'ow_rebell hol', 'w 120', 'bild c', 'ow_rebell hol', 'w 60', 'ow_rebell stand', 'ow_rebell raus', 'w 500', 'ow_rebell stand', 'rede Filialleiter 44-B@rk_44b / (Den / Ihr / Und die / Wer / Ich schicke', 'karte duel_tradefed', f'rede {VZ}@rk_vz2b / Weil sie / Wie / (Es', 'bild d', 'szene 2', 'w 60'], F(2))
lauf('rechnung3', 'duel_utapau', ['bild a', f'rede {TX}@rk_tx3 / Vielleicht / Dann / Gar', 'w 200', 'schlacht', 'bild b', 'ab 5', f'rede {VZ}@rk_vz3 / Stell', 'rede CT-3318 Linse@rk_linse / Wie / Wann / Und trotz / Geh', f'rede {TX}@rk_tx3b / General', 'bild c', 'szene 2', 'w 60'], F(3))
lauf('rechnung4', 'venator', ['bild a', 'rede TX-55@rk_tx55 / Wie alt / Ich such / (Seuf', 'ab 6', f'rede {VZ}@rk_vz4 / (Den', 'szene 1', 'w 30', f'rede {VZ}@rk_vz4 / Jemand / (Ihm / Gener', 'rede CT-7702 Brix@rk_brix / Ja / Nein / Auf. Lass', 'bild c', 'szene 2', 'w 60'], F(4))
lauf('rechnung5', 'duel_tradefed', ['bild a', f'rede {TX}@rk_tx5 / Dann h / Dann f / TX', 'ab 6', f'rede {VZ}@rk_vz5 / Ja', f'rede {TX}@rk_tx5b / Wer g / Wer h / Man f', 'bild c', 'szene 2', 'w 60'], F(5))
lauf('rechnung6', 'duel_tradefed', ['bild a', f'rede {TX}@rk_tx6 / Das / Wann / Vierz', 'w 200', 'schlacht', 'bild b', 'szene 1', f'rede {TX}@rk_tx6b / Wie / Welche / [Ver', 'bild c', 'szene 1', 'w 60', 'szene 2', 'w 60', 'ow_rolle'], F(6) + ';wert ku_fehler =1')
# zweite Haelften, mitten in der Mission angefangen
lauf('rechnung1b', 'duel_tradefed', [f'rede {TX}@rk_tx1b / Einer / Der B / Du hast', 'bild d', 'w 200', 'szene 2', 'w 300'], 'wert re_vierzehn =2', 6)
lauf('rechnung3b', 'duel_utapau', ['w 200', 'ab 5', f'rede {VZ}@rk_vz3 / Stell', 'rede CT-3318 Linse@rk_linse / Wie / Wann / Und trotz / Geh', f'rede {TX}@rk_tx3b / General', 'w 400', 'szene 2', 'w 400'], F(3), 3)
lauf('rechnung6b', 'duel_tradefed', ['bild b', 'szene 1', 'w 200', f'rede {TX}@rk_tx6b / Wie / Welche / [Ver', 'w 200', 'bild c', 'szene 1', 'w 300', 'szene 2', 'w 400', 'bild d', 'ow_rolle'], F(6) + ';wert ku_fehler =1;wert re_vierzehn =1', 3)
