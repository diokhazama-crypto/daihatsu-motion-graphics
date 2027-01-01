"""banding.py foto model keluar : foto asli di atas, model di bawah"""
import sys
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.load_default(34); I=[Image.open(p).convert('RGB') for p in sys.argv[1:3]]; W=I[0].width; I[1]=I[1].resize((W,I[1].height*W//I[1].width)); im=Image.new('RGB',(W,I[0].height+I[1].height+10),'white'); d=ImageDraw.Draw(im); y=0
for p,t,c in zip(I,('FOTO ASLI','MODEL 3D'),((40,40,40),(200,16,46))): im.paste(p,(0,y)); w=d.textlength(t,font=f); d.rectangle((14,y+14,42+w,y+64),fill=c); d.text((28,y+18),t,font=f,fill='white'); y+=p.height+10
im.save(sys.argv[3],quality=92)
