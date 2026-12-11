import sys, os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); os.chdir(R)
import cairo, aset_dasar as lib, aset_dio, aset_ayla as A
from aset_dasar import hx, text
lib.VOLUME=True
W,H=2400,1500; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx('#F4F6FA')); g.add_color_stop_rgb(1,*hx('#D6DCE6')); c.set_source(g); c.paint()
v=[(600,560,-90,4,'SAMPING'),(1750,560,-40,10,'SERONG DEPAN'),(400,1300,0,6,'DEPAN'),(1200,1300,-140,10,'SERONG BELAKANG'),(2000,1300,180,6,'BELAKANG')]
for x,y,az,el,lab in v:
    sk = 1.0 if y<1000 else .62
    A.ayla25(c,x,y,s=sk,az=az,el=el,roda=.3, sopir={'who':'mama','expr':'grin','eyes':'happy'} if lab=='SERONG DEPAN' else None)
    text(c,lab,x,y+60,30,hx('#7A4A2E'),font="Inter Black")
text(c,"DAIHATSU AYLA 1.2 R ADS - 2,5D (ukuran asli 3,66 x 1,66 x 1,52 m)",W/2,50,44,hx('#7A4A2E'),font="Inter Black")
s.write_to_png(sys.argv[1])
