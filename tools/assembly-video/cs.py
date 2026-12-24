import sys,os
from PIL import Image
d,o,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]);w,h=270,338
fs=[f for f in range(a,b,st) if os.path.exists(f'{d}/{f:05d}.jpg')][:32];im=Image.new('RGB',(w*8,h*4),'white')
for i,f in enumerate(fs): im.paste(Image.open(f'{d}/{f:05d}.jpg').resize((w,h)),(i%8*w,i//8*h))
im.save(o,quality=80)
