# v2.75 (M42): zwei weisse Muendungsblitze, die das Spiel in der Gasfarbe einfaerbt. 128x128 / 128x64
import numpy as np,os
from PIL import Image
Z=os.path.dirname(os.path.abspath(__file__))+'/../gfx/ow/'; rng=np.random.default_rng(5)
N=128; y,x=np.mgrid[0:N,0:N]; x=(x-63.5)/63.5; y=(y-63.5)/63.5; r=np.hypot(x,y); w=np.arctan2(y,x)
st=sum(a*np.abs(np.cos((w-p)*k/2))**24 for a,k,p in((.9,6,.2),(.55,8,.9),(.4,10,1.7)))
v=np.exp(-(r/.16)**2)*1.1+np.exp(-r/.17)*.75+st*np.exp(-r/.24)*.8; v*=np.clip((1-r)/.35,0,1)
Image.fromarray((np.clip(v,0,1)*255).astype('uint8')).convert('RGB').save(Z+'gas_vorn.jpg',quality=93)
H,B=64,128; y,x=np.mgrid[0:H,0:B]; u=(x+.5)/B; q=(y-31.5)/31.5
breit=.10+.42*np.sin(np.pi*np.clip(u,0,1)**.55)*(1-u*.35); n=1+.25*np.sin(u*23+3*np.sin(q*4))+.15*np.sin(u*51+q*9)
v=np.exp(-(q/breit)**2)*np.clip((1-u)*1.5,0,1)**1.2*n+np.exp(-(q/(breit*.35))**2)*np.clip(1-u*1.4,0,1); v*=np.clip(u/.05,0,1)*np.clip((1-np.abs(q))/.2,0,1)
Image.fromarray((np.clip(v,0,1)*255).astype('uint8')).transpose(Image.ROTATE_90).convert('RGB').save(Z+'gas_seite.jpg' # Muendung unten: Linien laufen im Bild von unten nach oben
   ,quality=93)
