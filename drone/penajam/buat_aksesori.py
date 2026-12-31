import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/427785845302/scratchpad/mh/tx/'; g=np.random.default_rng(3)
for n,c in (('hijab1',(206,198,176)),('hijab2',(236,226,210)),('hijab3',(212,190,164))):
    a=np.ones((256,256,3))*c; a+=g.normal(0,3.5,(256,256,1)); a[::2]*=.985; a[:,::2]*=.985; Image.fromarray(a.clip(0,255).astype('uint8')).save(S+n+'.png')
Image.new('RGB',(16,16),(150,28,34)).save(S+'tali.png'); f=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
i=Image.new('RGB',(270,360),(246,246,248)); d=ImageDraw.Draw(i); d.rectangle((0,0,270,90),fill=(200,16,32)); d.text((40,24),'DAIHATSU',font=f(36),fill='white'); d.rectangle((85,115,185,240),fill=(120,150,190)); d.ellipse((112,130,158,180),fill=(214,170,140)); d.rectangle((98,190,172,240),fill=(26,40,96)); d.text((60,262),'SALES',font=f(44),fill=(30,40,90)); i.save(S+'kartu.png')
i=Image.new('RGB',(420,600),(198,14,32)); d=ImageDraw.Draw(i); d.text((40,40),'DAIHATSU',font=f(66),fill='white'); d.rectangle((0,150,420,430),fill=(245,245,246)); 
c=Image.open('/home/user/daihatsu-motion-graphics/drone/tex/pnj_xenia.png').convert('RGB'); c.thumbnail((420,280)); i.paste(c,((420-c.width)//2,150+(280-c.height)//2)); d.text((40,470),'PROMO SPESIAL',font=f(44),fill='white'); i.save(S+'brosur.png')
i=Image.new('RGB',(440,600),(92,60,36)); d=ImageDraw.Draw(i); d.rectangle((26,50,414,580),fill=(248,248,246)); d.rectangle((150,10,290,62),fill=(170,172,176)); d.text((60,80),'FORM SERVIS',font=f(40),fill=(30,30,30)); [d.line((60,150+k*42,380,150+k*42),fill=(120,130,150),width=3) for k in range(10)]; i.save(S+'papan.png')
