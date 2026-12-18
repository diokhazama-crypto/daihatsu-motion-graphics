import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+'/f_*.jpg'),key=lambda f:float(f.split('f_')[1][:-4]))
n=int(sys.argv[2]) if len(sys.argv)>2 else 6
for k in range(0,len(fs),n):
  ims=[Image.open(f) for f in fs[k:k+n]]
  w,h=ims[0].size; s=Image.new('RGB',(w*len(ims),h),'white')
  for i,im in enumerate(ims): s.paste(im,(i*w,0))
  s.save(f'{d}/sheet{k//n}.jpg',quality=85)
  print(f'{d}/sheet{k//n}.jpg',[f.split('f_')[1] for f in fs[k:k+n]])
