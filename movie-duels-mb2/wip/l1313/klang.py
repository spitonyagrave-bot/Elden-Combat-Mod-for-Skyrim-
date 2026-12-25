# klang.py: Klangpunkte der Karte TEIL. Nur echte Aufnahmen (klang/quellen.txt), was als Datei fehlt, bekommt keinen Punkt.
# Schleife: laeuft immer, an einem Ort. Zufall: eine Aufnahme alle PAUSE Sekunden, mehr oder weniger STREUUNG
KLANG = os.environ.get('KLANG', '/home/user/work/l13/klang')
def _da(n):
    ok = os.path.exists(f'{KLANG}/sound/ow_13/{n}.wav')
    if not ok: print('   Klang fehlt:', n)
    return ok
def schleife(n, *orte):
    if _da(n):
        for p in orte: b.punkt('target_speaker', p, noise=f'sound/ow_13/{n}.wav', spawnflags=1)
def zufall(n, p, pause, streuung):
    if _da(n): b.punkt('target_speaker', p, noise=f'sound/ow_13/{n}.wav', wait=pause, random=streuung)
if TEIL == 'strasse':
    schleife('kneipe', (-1690, -60, 80), (-1180, -180, 80)); schleife('band', (-1480, 320, 70))
    schleife('markt', (-1420, 0, -300), (-1200, 420, -300)); schleife('menge', (-500, 0, -290))
    schleife('gasse', (-560, 1180, 90), (-560, -700, 90)); schleife('waesche', (60, 1000, 60))
    schleife('luefter', (300, -1250, 160), (-900, 700, 200), (700, 1300, 200), (900, -300, 200)); schleife('schacht', (0, 0, 40), (0, 0, -300))
    schleife('hafen', (1250, 1100, 60), (1250, 200, 60))
    schleife('feuer', *((x, y, 45) for x, y in ((-640, -1330), (560, -520), (-360, 1000), (480, 1420), (-900, -430), (600, 700), (-1130, -1200), (-820, -1440))), (-1270, -1040, -335), (-1165, 0, -335))
    for n, p, w, s in (('lachen1', (-1690, 40, 80), 17, 9), ('lachen2', (-1130, 260, 80), 23, 11), ('lachen3', (-1240, -240, 80), 29, 13), ('lachen4', (-360, 1000, 70), 41, 19), ('glaeser1', (-1750, 0, 70), 11, 6), ('glaeser2', (-1240, -240, 70), 19, 9),
        ('rufen1', (-1380, 60, -300), 14, 7), ('rufen2', (-1180, 440, -300), 21, 10), ('rufen3', (-470, -320, 80), 47, 22), ('jubel1', (-500, 150, -290), 26, 12), ('jubel2', (-500, -150, -290), 37, 17),
        ('tropfen1', (-1320, -700, -330), 6, 3), ('tropfen2', (-840, -1440, 60), 8, 4), ('tropfen1', (400, -900, 60), 9, 5), ('tropfen2', (560, 760, -330), 7, 4), ('dampf1', (-1400, -1040, 60), 18, 9), ('dampf2', (120, 1000, 90), 13, 6), ('dampf1', (500, 1250, 60), 31, 15),
        ('blech1', (1250, 900, 60), 22, 11), ('blech2', (1000, 1300, 60), 34, 16), ('blech1', (200, -1300, 60), 27, 13)): zufall(n, p, w, s)
else:
    schleife('esse', (0, 0, 60)); schleife('trommeln', (390, 100, 80)); schleife('luefter', (0, 700, 220), (-700, -300, 200))
    schleife('feuer', (-420, -240, 45), (420, 420, 45), (-300, 840, 45))
    for n, p, w, s in (('lachen1', (470, -600, 80), 27, 13), ('lachen2', (0, -470, 70), 39, 18), ('lachen3', (300, 60, 80), 53, 25), ('glaeser1', (470, -640, 70), 16, 8), ('glaeser2', (0, -470, 60), 24, 11), ('dampf1', (90, 40, 60), 21, 10), ('tropfen1', (-840, -420, 60), 12, 6), ('blech2', (-700, 500, 60), 45, 20)): zufall(n, p, w, s)
