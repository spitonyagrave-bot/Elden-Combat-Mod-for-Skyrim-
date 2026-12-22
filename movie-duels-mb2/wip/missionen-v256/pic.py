import sys,PIL.Image as I,PIL.ImageDraw as D
pp,out,sc,x0,y1,zl,zh,txt=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]),sys.argv[8]
im=I.open(pp);d=D.Draw(im)
xs=range(int(x0//512)*512,int(x0+im.width*sc)+1,512)
for x in xs:
    d.line([((x-x0)/sc,0),((x-x0)/sc,im.height)],fill=(70,70,110));d.text(((x-x0)/sc+2,2),str(x),fill=(255,255,0))
for y in range(int((y1-im.height*sc)//512)*512,int(y1)+1,512):
    d.line([(0,(y1-y)/sc),(im.width,(y1-y)/sc)],fill=(70,70,110));d.text((2,(y1-y)/sc+2),str(y),fill=(255,255,0))
cols=[(255,60,60),(60,160,255),(255,0,255),(0,255,0),(0,255,255),(255,160,0),(255,255,255)]
for l in open(txt):
    a=l.split();x,y,z=map(float,a[:3])
    if zl<=z<=zh:
        px,py=(x-x0)/sc,(y1-y)/sc;d.ellipse([px-2,py-2,px+2,py+2],fill=cols[int(a[5])%7])
im.save(out)
