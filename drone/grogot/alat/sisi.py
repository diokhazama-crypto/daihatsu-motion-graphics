import pers,sys,concurrent.futures as cf
from PIL import Image,ImageDraw
T=sorted(pers.P.items(),key=lambda a:a[1][3])
# keluar.jpg  no:yaw[:pitch:fov] ...
J=[a.split(':') for a in sys.argv[2:]]
def f(a):
    i,j=a; pid=T[int(j[0])][0]; o=f'{sys.argv[1]}_{i}'; pers.view(pid,float(j[1]),float(j[2]) if len(j)>2 else 6,float(j[3]) if len(j)>3 else 95,1000,640,f'ref/{o}.jpg'); return o
with cf.ThreadPoolExecutor(2) as p: O=list(p.map(f,enumerate(J)))
c=2;r=-(-len(J)//c);im=Image.new('RGB',(2000,640*r));g=ImageDraw.Draw(im)
for i,o in enumerate(O): im.paste(Image.open(f'ref/{o}.jpg'),(1000*(i%c),640*(i//c)));g.text((1000*(i%c)+10,640*(i//c)+8),':'.join(J[i]),fill=(255,0,0),font_size=36)
im.save(f'ref/{sys.argv[1]}.jpg',quality=88)
