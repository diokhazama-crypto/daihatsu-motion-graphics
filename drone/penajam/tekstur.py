"""Papan, spanduk & bendera Astra Daihatsu Penajam -> drone/tex/pnj_*.png"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tex/'); F="/usr/share/fonts/opentype/inter/Inter-Black.otf"; FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FB=FB if os.path.exists(FB) else F
MR=(214,14,38); L=np.array(Image.open(D+'logo.png').convert('RGBA')).astype(float)
e=L[70:258,30:480]; merah=np.clip((e[...,0]-(e[...,1]+e[...,2])/2)/200,0,1); EMB=Image.fromarray((merah*255).astype('uint8'))           # lambang (topeng)
w=L[:,500:,3]; xs=np.where(w.max(0)>20)[0]; ys=np.where(w.max(1)>20)[0]; WRD=Image.fromarray(w[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].astype('uint8'))   # tulisan DAIHATSU (topeng)
def tempel(im,m,x,y,lebar,warna): h=round(m.height*lebar/m.width); q=m.resize((round(lebar),h),Image.LANCZOS); im.paste(Image.new('RGB',q.size,warna),(round(x),round(y)),q); return h
def tulis(d,x,y,t,z,warna,maks=None,f=F,anchor='mm'):
    while maks and d.textlength(t,font=ImageFont.truetype(f,z))>maks: z-=2
    d.text((x,y),t,font=ImageFont.truetype(f,z),fill=warna,anchor=anchor)
P=(255,255,255); B=(16,60,140)
im=Image.new('RGB',(2048,832),MR); h=tempel(im,EMB,694,110,660,P); tempel(im,WRD,424,500,1200,P); im.save(D+'pnj_papan.png')
im=Image.new('RGB',(1024,900),MR); tempel(im,EMB,122,290,780,P); im.save(D+'pnj_kotak.png')
im=Image.new('RGB',(1024,250),P); tempel(im,WRD,92,62,840,(20,22,26)); im.save(D+'pnj_nama.png')
im=Image.new('RGB',(2048,620),MR); d=ImageDraw.Draw(im); d.polygon([(0,0),(560,0),(500,120),(0,120)],fill=P); tulis(d,250,60,'ASTRA DAIHATSU',52,B); tulis(d,1024,265,'ASTRA DAIHATSU PENAJAM',190,P,1900); tulis(d,1024,420,'MELAYANI PENJUALAN & SERVICE',96,P,1700); d.rectangle((0,510,2048,620),fill=P); tulis(d,1024,565,'JL. PROVINSI KM. 17, PETUNG, PENAJAM PASER UTARA',58,(30,30,34),1900); im.save(D+'pnj_sp1.png')
im=Image.new('RGB',(2048,620),P); d=ImageDraw.Draw(im); d.polygon([(0,0),(430,0),(300,620),(0,620)],fill=MR); tempel(im,EMB,50,230,270,P); tulis(d,1230,130,'ASTRA DAIHATSU PENAJAM',110,MR,1450); tulis(d,1230,290,'SERVICE BUKA SENIN - SABTU',104,B,1450); tulis(d,1230,430,'JAM 08.00 - 16.00',110,B,1450); d.rectangle((300,520,2048,620),fill=B); d.polygon([(0,520),(321,520),(300,620),(0,620)],fill=MR); im.save(D+'pnj_sp2.png')
im=Image.new('RGB',(1024,620),(20,110,200)); d=ImageDraw.Draw(im)
for i in range(620): d.line((0,i,1024,i),fill=(20+int(i*.18),110+int(i*.17),200+int(i*.05)))
tulis(d,512,120,'PILIHAN KELUARGA',110,(255,214,20),940); tulis(d,512,265,'ROCKY  AYLA',104,P,900); tulis(d,512,385,'SIGRA  GRAN MAX',104,P,900); d.rectangle((0,480,1024,620),fill=(255,214,20)); tulis(d,512,550,'TANYA SALES KAMI',74,(20,30,60),900); im.save(D+'pnj_sp3.png')
im=Image.new('RGB',(2048,220),P); d=ImageDraw.Draw(im); tulis(d,420,110,'ASTRA',120,B); d.rectangle((760,40,1010,180),fill=MR); tempel(im,EMB,785,68,200,P); tempel(im,WRD,1060,70,620,MR); im.save(D+'pnj_tenda.png')
t=Image.new('RGB',(1600,360),MR); tempel(t,EMB,70,95,400,P); tempel(t,WRD,540,110,980,P); t=t.rotate(90,expand=True); t.save(D+'pnj_umbul.png')
im=Image.new('RGB',(1536,768),P); d=ImageDraw.Draw(im); d.polygon([(0,0),(620,0),(760,300),(700,768),(0,768)],fill=MR); d.polygon([(620,0),(680,0),(820,300),(760,768),(700,768),(760,300)],fill=(150,155,162)); tempel(im,EMB,90,140,430,P); tempel(im,WRD,60,360,480,P); tulis(d,1160,250,'mobile',190,B,640); tulis(d,1160,440,'service',190,(20,140,70),640); im.save(D+'pnj_van.png')
