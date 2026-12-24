import sys,glob
from PIL import Image
d,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]);fs=sorted(glob.glob(d+'/s*.jpg'),key=lambda f:float(f.split('/s')[-1][:-4]))
w,h=432,540
for k in range(0,len(fs),cols*2):
    g=fs[k:k+cols*2];im=Image.new('RGB',(w*cols,h*2),'white')
    for i,f in enumerate(g): im.paste(Image.open(f).resize((w,h)),((i%cols)*w,(i//cols)*h))
    im.save(f'{out}{k//(cols*2)}.jpg',quality=82)
