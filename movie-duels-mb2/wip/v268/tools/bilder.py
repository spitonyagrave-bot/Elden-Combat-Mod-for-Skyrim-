# v2.68: drei Symbole fuer die Crew-Seite der Werkbank (weiss, die Form liegt im Alphakanal, 64x64)
import sys, math
from PIL import Image, ImageDraw
Z = sys.argv[1]
def bild(name, f):
    m = Image.new('L', (256, 256), 0); f(ImageDraw.Draw(m)); m = m.resize((64, 64), Image.LANCZOS)
    i = Image.new('RGBA', (64, 64), (255, 255, 255, 0)); i.putalpha(m); i.save(f'{Z}/{name}.tga')
def platten(d):
    d.polygon([(128, 24), (216, 52), (206, 150), (128, 232), (50, 150), (40, 52)], fill=255)
    d.polygon([(128, 52), (188, 72), (180, 142), (128, 198), (76, 142), (68, 72)], fill=0)
    d.polygon([(128, 72), (170, 86), (163, 134), (128, 172), (93, 134), (86, 86)], fill=255)
def modul(d):
    d.rectangle((68, 68, 188, 188), fill=255); d.rectangle((92, 92, 164, 164), fill=0); d.rectangle((108, 108, 148, 148), fill=255)
    for k in range(4):
        p = 80 + k * 28
        for a in ((p, 34, p + 12, 68), (p, 188, p + 12, 222), (34, p, 68, p + 12), (188, p, 222, p + 12)): d.rectangle(a, fill=255)
def andenken(d):
    d.line([(60, 26), (128, 120)], fill=255, width=12); d.line([(196, 26), (128, 120)], fill=255, width=12)
    d.ellipse((74, 108, 182, 216), fill=255); d.ellipse((94, 128, 162, 196), fill=0); d.ellipse((112, 146, 144, 178), fill=255)
bild('wb_platten', platten); bild('wb_modul', modul); bild('wb_andenken', andenken)
