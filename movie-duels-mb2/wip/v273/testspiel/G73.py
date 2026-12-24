# G73.py VERZ: schreibt je Mission von "Der Funke" einen Ablauf (cfg) fuer das Testspiel
import sys, os
Z = sys.argv[1] + '/'; os.makedirs(Z, exist_ok=True)
SEFA, INO, KESH, AMAR, PEG, MOT = 'Fahrerin Sefa Orlun', 'Ino Vale', 'Kesh Dorrel', 'Dr. Osa Amar', 'Pumpendroide Pegel', 'Mon Mothma'
SMOT = 'Senatorin Mon Mothma'
def lauf(n, karte, schritte, vorher='', aera=2, frak=2):
    o = ['con_notifytime 0', f'seta ow_aera {aera}', f'seta ow_fraktion {frak}', 'wait 250'] + [f'ow_tcmd "{x}"' for x in ('wert fuehrung_aus =1;' + vorher).split(';') if x] + ['wait 20', f'ow_mission {n.rstrip("abc")}', 'wait 400']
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
        else: o += [s]
    o += ['ow_tagebuch', 'wait 5', 'ow_tmenu liste x', 'ow_twert funke_name funke_rohr funke_ueber funke_satz funke_tor funke_platz funke_amar funke_rede funke_unter funke_liste funke_ende rb_weg_kesh rb_weg_teela rb_weg_amar rb_weg_ino mothma_weg rb_losung rb_topf rb_beute', 'wait 5', 'quit']
    open(Z + n + '.cfg', 'w').write('\n'.join(o) + '\n'); open(Z + n + '.karte', 'w').write(karte)
lauf('funke1', 'cwtp', ['bild a', f'rede {SEFA}@fk_sefa1 / Mir hat / Und wer / Dann traue', f'rede {INO}@fk_ino1 / Wof / (Mit deinem / Das war', 'ab 4', f'rede {PEG}@fk_pegel1 / (Beide / (Die', f'rede {AMAR}@fk_amar1 / Das ist gef / Versprochen / Es ist', f'rede {SEFA}@fk_sefa1 / Suppe', 'bild b', 'szene 1', 'bild c', 'szene 1',
     f'rede {KESH}@kl_kesh / Zeig', 'rede Sefa Orlun@kl_sefa / Leihst / Den Muell', 'ow_rebell stand', 'ow_rolle'])
lauf('funke2', 'cwtp', ['bild a', f'rede {KESH}@fk_kesh2 / Warum / Und wenn / Beschwerde', 'karte mp_ImpClass1_SD', 'bild b', f'rede {KESH}@fk_kesh2b / Willst / (Hinter', 'ab 4', 'rede Zahlmeisterin Odra Esk@fk_odra / Ich frage / [Bleiben / Einen am', 'karte cwtp', f'rede {KESH}@fk_kesh2c / Warum / Hier / (Ziehen', 'szene 1', 'bild c', 'szene 1'])
lauf('funke3', 'duel_senate', ['bild a', f'rede {INO}@fk_ino3 / Jeder', 'w 60', 'bild b0', 'w 280', 'bild b0b', 'w 130', 'bild b1', 'szene 2', 'w 560', 'ow_senat', f'rede {INO}@fk_ino3 / Zeilen / Warte / (Kauen', 'ab 2', 'w 60', 'szene 2', f'rede {INO}@fk_ino3 / Vergleicht', f'rede {SMOT}@fk_mothma3 / Warum / Jemand / (Die', 'w 700', 'bild c'])
lauf('funke4a', 'cwtp', ['bild a', f'rede {SEFA}@fk_sefa4 / Nachts', 'karte ISF', 'bild b', 'ab 6', 'rede Teela@fk_teela / Einmal / Raus', 'w 400', 'bild tor', 'rede Teela@fk_teela / [Kesh / Als', 'w 900', 'karte cwtp', f'rede {AMAR}@fk_amar4 / Er hat / Er hat', 'szene 1', 'bild c', 'szene 1'], 'wert funke_satz =1')
lauf('funke5', '2010_16a', ['bild a', f'rede {INO}@fk_ino5 / Dann / Wir sehen', 'ab 3', 'szene 1', 'bild b', 'rede Reporterin Liv Santo@fk_stimme / Woher / [Die / (Weiter', 'ab 1', f'rede {AMAR}@fk_amar5 / [Halten / (Den', 'szene 1', 'bild c', 'szene 1'])
lauf('funke6', 'duel_senate', ['bild a', f'rede {SMOT}@fk_mothma6 / Wer hat / Dann schreiben', 'karte 2010_16', 'bild b', 'w 150', 'ab 4', f'rede {INO}@fk_ino6 / (Zu', 'szene 1', 'w 60', f'rede {PEG}@fk_pegel6 / [Auf / (Zuh', 'szene 1', 'bild d', f'rede {INO}@fk_ino6 / Und was / [Ino / (Ihm', 'szene 1', 'bild c', 'szene 1'])
lauf('funke7', 'duel_dantooine_enclave', ['bild a', f'rede {SEFA}@fk_sefa7 / Komm', 'w 500', f'rede {MOT}@fk_mothma7 / Er schreibt / ALLE', 'ab 4', f'rede {PEG}@fk_pegel7 / Gute', f'rede {MOT}@fk_mothma7 / [Genannt / (Lesen', 'szene 1', 'bild c', 'szene 1'], 'wert funke_unter =1')
lauf('funke8a', 'cwtp', ['bild a', f'rede {SEFA}@fk_sefa8 / [Oben / Du, Sefa / Am Seil / Los', 'karte JKG_ImperialBase', 'w 100', 'bild b', 'ow_rebell stand', 'ow_rebell hol', 'w 60', 'bild d1', 'ow_rebell hol', 'w 120', 'bild d2', 'ow_rebell stand', 'ow_rebell hol', 'w 60', 'ow_rebell raus', 'w 40', 'bild raus', 'w 500', 'ow_rebell stand', 'rede Supervisorin Neva Karsh@fk_faelscher / Der Platz / Schluss / [Die Leute / Sagen', 'szene 1', 'bild c', 'szene 2', 'w 30'], 'wert rb_weg_amar =1')
