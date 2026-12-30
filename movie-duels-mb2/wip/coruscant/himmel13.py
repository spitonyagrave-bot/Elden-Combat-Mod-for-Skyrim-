import sys, os, math, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from texlib import noise
W, H = 6144, 3072          # Rundbild: Spalte = Winkel, Zeile = Hoehe
def zeile(grad): return H / 2 - grad / 180 * H
def seite(q):
    i, a = q; N = 1024; s, t = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, 1 - (np.arange(N) + .5) / N * 2); o = np.ones_like(s)
    v = np.stack([(o, -s, t), (-o, s, t), (s, o, t), (-s, -o, t), (-t, -s, o), (t, -s, -o)][i], -1); v /= np.linalg.norm(v, axis=-1)[..., None]
    x = (np.arctan2(v[..., 1], v[..., 0]) / (2 * np.pi) % 1) * W; y = (.5 - np.arcsin(v[..., 2]) / np.pi) * H
    return i, np.stack([map_coordinates(a[..., k], [y, x], order=1, mode='grid-wrap') for k in range(3)], -1)
