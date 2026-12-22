from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
N=[('p1',0,0,'Aqualish'),('p1',1,0,'Bith'),('p1',0,1,'Trandoshaner'),('p1',1,1,'Duros'),('p1',0,2,'Gotal'),('p2',0,0,'Advozse'),('p2',1,0,'Morseerianer'),('p2',0,1,'Snivvianer'),('p2',1,1,'Talz'),('p2',0,2,'Arcona'),('p2',1,2,'Kubaz')]
P={k:Image.open(f'/tmp/w/{k}.png').convert('RGB') for k in('p1','p2')}; w,h=1020,390
B=Image.new('RGB',(w*2+30,60+6*(h+62)),(30,33,38)); d=ImageDraw.Draw(B); d.text((20,16),'Zivilisten-Pack: 11 Koepfe, je 4 Zivilisten + Soeldner + Hutten-Schurke (Vorschau, nicht aus dem Spiel)',font=F,fill=(255,220,140))
S=['Buerger','Reisender','Arbeiter','Wohlhabend','Soeldner','Hutten-Schurke']
for i,(p,x,y,n) in enumerate(N):
    X=10+(i%2)*(w+10); Y=60+(i//2)*(h+62); d.text((X+6,Y),n,font=F,fill='white'); B.paste(P[p].crop((x*w,y*h,x*w+w,y*h+h)),(X,Y+28))
    for k,s in enumerate(S): d.text((X+k*170+85-d.textlength(s,font=f)/2,Y+30+h),s,font=f,fill=(200,205,212))
X=10+w+10;Y=60+5*(h+62)
for k,s in enumerate(['','Hinweis zu "Arbeiter" und "Hutten-Schurke":','Sie tragen Kleidung aus dem Grundspiel. Deren Bilder liegen hier nicht vor,','darum sind sie in der Vorschau nur glatt eingefaerbt. Im Spiel haben sie','die echte Stoff- und Ruestungsoberflaeche.','','Menschen und Taenzerinnen fehlen in der Vorschau aus demselben Grund.']): d.text((X+30,Y+110+k*28),s,font=f,fill=(210,214,220))
B.save('/tmp/w/vorschau.jpg',quality=88)
