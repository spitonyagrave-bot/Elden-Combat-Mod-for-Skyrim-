import sys,glob,os
from PIL import Image,ImageDraw
S=sorted(sum([glob.glob(a) for a in sys.argv[2:]],[])); n=3; w,h=640,360
im=Image.new('RGB',(n*w,((len(S)+n-1)//n)*(h+14)))
d=ImageDraw.Draw(im)
for i,s in enumerate(S):
    x,y=i%n*w,i//n*(h+14); im.paste(Image.open(s).convert('RGB').resize((w,h)),(x,y+14)); d.text((x+4,y+1),os.path.basename(s),fill=(255,255,0))
im.save(sys.argv[1])
