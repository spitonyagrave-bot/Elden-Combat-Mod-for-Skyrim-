from PIL import Image;import glob,sys
f=sorted(glob.glob('/home/user/work/rmd/home/MD/screenshots/*'));ims=[Image.open(x).convert('RGB') for x in f[:8]]
print(f)
o=Image.new('RGB',(1280,360*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m,(i%2*640,i//2*360))
o.save('/tmp/s.png')
