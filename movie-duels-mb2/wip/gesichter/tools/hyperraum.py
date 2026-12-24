# Hyperraum vor der Cockpitscheibe: Roehre + Lichtkern als MD3, eigene Texturen (nur Zweierpotenzen), Shader
# python3 hyperraum.py ZIELORDNER
import sys, math, os, numpy as np
from PIL import Image
ZIEL = os.path.abspath(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['dinge', '/tmp/hyper_dinge']
src = open(H + '/../../v267/tools/dinge.py').read().split('\ndef md3')
exec(src[0]); exec('def md3' + src[1].split('\n\n')[0].split('\ndef ')[0])
Z = ZIEL; D = Z + '/models/map_objects/ow'; T = Z + '/textures/ow_hyper'; os.makedirs(D, exist_ok=True); os.makedirs(T, exist_ok=True)
rng = np.random.default_rng(24)

def rausch(w, h, fx, fy):  # weiches Rauschen, in beide Richtungen nahtlos
    f = np.fft.fft2(rng.normal(size=(h, w)))
    x = np.fft.fftfreq(w)*w; y = np.fft.fftfreq(h)*h
    n = np.fft.ifft2(f*np.exp(-(x/fx)**2-(y[:, None]/fy)**2)).real
    n -= n.mean(); return n/n.std()
def weich(b, f):
    x = np.fft.fftfreq(b.shape[1])*b.shape[1]; y = np.fft.fftfreq(b.shape[0])*b.shape[0]
    return np.fft.ifft2(np.fft.fft2(b)*np.exp(-(x/f)**2-(y[:, None]/f)**2)).real
def stufe(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def farbe(k, punkte):  # Farbverlauf
    k = np.clip(k, 0, 1); p = [q[0] for q in punkte]
    return np.stack([np.interp(k, p, [q[1][c] for q in punkte]) for c in range(3)], -1)
def speichern(n, a): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{T}/{n}.jpg', quality=93)

W, V = 1024, 512   # u = rund um die Roehre, v = in Flugrichtung
grund = .5+.20*rausch(W, V, 9, 1.6)+.10*rausch(W, V, 34, 3)+.05*rausch(W, V, 90, 5)
speichern('grund', farbe(grund, [(0, (6, 0, 20)), (.3, (22, 6, 74)), (.55, (30, 24, 150)), (.8, (32, 70, 205)), (1, (50, 140, 225))]))
st = stufe(rausch(W, V, 6, 1.2)+.5*rausch(W, V, 22, 1.6)+.22*rausch(W, V, 70, 3), .55, 2.7)*(.75+.25*np.clip(rausch(W, V, 26, 9), -1, 1))
speichern('strahl', farbe(st, [(0, (0, 0, 0)), (.3, (6, 40, 110)), (.65, (30, 140, 200)), (1, (150, 240, 245))]))
fein = stufe(rausch(W, V, 150, 3.5), 2.0, 3.6)*stufe(rausch(W, V, 20, 4), -.2, 1.4)
speichern('faden', farbe(fein, [(0, (0, 0, 0)), (.5, (40, 90, 190)), (1, (215, 245, 255))]))

N = 512; y, x = np.mgrid[0:N, 0:N]; x = (x+.5)/N*2-1; y = (y+.5)/N*2-1; r = np.hypot(x, y); a = np.arctan2(y, x)
rand = 1-stufe(r, .55, .97)
def polar(n, dreh):  # Rauschen in Winkel und Radius, nach innen verdreht
    u = ((a/(2*math.pi)+dreh*np.exp(-r*3.2)) % 1*W).astype(int) % W; v = (np.log(r+.02)*90 % V).astype(int)
    return n[v, u]
wolke = weich(polar(rausch(W, V, 5, 5)+.6*rausch(W, V, 14, 12)+.3*rausch(W, V, 40, 24), .22), 60)
wirbel = np.clip(stufe(wolke, -.3, 2.6)*np.exp(-r*3.4)*2.1*stufe(r, 0, .06), 0, 1)*rand
speichern('wirbel', farbe(wirbel, [(0, (0, 0, 0)), (.35, (14, 60, 150)), (.7, (60, 170, 225)), (1, (190, 245, 255))]))
kern = np.clip(1.2*np.exp(-(r/.07)**2)+.62*np.exp(-r/.13)+.30*np.exp(-r/.33), 0, 1)*rand
speichern('kern', farbe(kern, [(0, (0, 0, 0)), (.2, (16, 34, 120)), (.5, (60, 150, 225)), (.85, (190, 240, 255)), (1, (255, 255, 255))]))

# Modell: +x ist die Flugrichtung, Einheiten mal 3,2 (Spielcode)
ro = S('roehre', 'textures/ow_hyper/roehre'); SEG, RINGE = 40, 16; L = 470.0
def rad(t): return 120-115*t**.72          # vorne weit, hinten ein Punkt: alle Strahlen laufen auf den Kern zu
def punkt(i, k):
    t = (k/RINGE)**1.5; w = 2*math.pi*i/SEG; q = rad(t)
    return (-12+L*t, math.cos(w)*q, math.sin(w)*q), (0, -math.cos(w), -math.sin(w)), (i/SEG, (L*t)/420)
for k in range(RINGE+1):
    for i in range(SEG+1): ro.v.append(punkt(i, k))
for k in range(RINGE):
    for i in range(SEG):
        p = k*(SEG+1)+i; o = p+SEG+1
        ro.t += [(p, p+1, o), (p+1, o+1, o)]
def scheibe(n, sh, x, q):
    s = S(n, sh); s.quad([(x, q, q), (x, -q, q), (x, -q, -q), (x, q, -q)]); return s
md3(D+'/hyperraum.md3', [ro, scheibe('wirbel', 'textures/ow_hyper/wirbelbild', 400, 80), scheibe('kern', 'textures/ow_hyper/kernbild', 380, 96)])
