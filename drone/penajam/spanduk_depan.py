# spanduk pagar depan dengan foto mobil resmi; pakai: python3 spanduk_depan.py <folder berisi g_<model>>
import glob,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
G=sys.argv[1]; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tex/'); I="/usr/share/fonts/opentype/inter/Inter-Black.otf"; B="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
MR=(214,14,38); BR=(16,60,140); P=(255,255,255); K=(28,28,32)
L=Image.open(D+'logo.png').convert('RGBA'); px=L.load()
import numpy as np
a=np.array(L).astype(float); e=a[70:258,30:480]; EMB=Image.fromarray((np.clip((e[...,0]-(e[...,1]+e[...,2])/2)/200,0,1)*255).astype('uint8'))
w=a[:,500:,3]; xs=np.where(w.max(0)>20)[0]; ys=np.where(w.max(1)>20)[0]; WRD=Image.fromarray(w[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].astype('uint8'))
def lg(im,m,x,y,l,c): q=m.resize((l,round(m.height*l/m.width)),Image.LANCZOS); im.paste(Image.new('RGB',q.size,c),(x,y),q)
def t(d,x,y,s,z,c,mx=None,an='mm',f=I):
    while mx and d.textlength(s,font=ImageFont.truetype(f,z))>mx: z-=1
    d.text((x,y),s,font=ImageFont.truetype(f,z),fill=c,anchor=an)
def mobil(im,m,i,x,y,l,flip=False,isi=None):     # y = garis bawah roda
    c=Image.open(sorted(glob.glob(f'{G}/g_{m}/*'))[i]).convert('RGBA'); b=c.getchannel('A').point(lambda v:255 if v>140 else 0).getbbox(); c=c.crop(b)
    if isi: g=Image.new('RGBA',c.size,(0,0,0,0)); dd=ImageDraw.Draw(g); W,H=c.size; dd.polygon([(W*.27,H*.34),(W*.45,H*.08),(W*.86,H*.08),(W*.95,H*.36),(W*.60,H*.44)],fill=(52,58,66,255)); g.alpha_composite(c); c=g
    if flip: c=c.transpose(Image.FLIP_LEFT_RIGHT)
    c=c.resize((l,round(c.height*l/c.width)),Image.LANCZOS); s=Image.new('L',im.size,0); ImageDraw.Draw(s).ellipse((x+l*.04,y-l*.055,x+l*.97,y+l*.03),fill=130); s=s.filter(ImageFilter.GaussianBlur(l*.018)); im.paste(Image.new('RGB',im.size,(20,10,14)),(0,0),s); im.paste(c,(int(x),int(y-c.height)),c)
def dasar(W,H,c1,c2):
    a=np.linspace(0,1,W)[None,:,None]*.7+np.linspace(0,1,H)[:,None,None]*.3; return Image.fromarray((np.array(c1)*(1-a)+np.array(c2)*a).astype('uint8'))
# 1. utama 4:1
im=dasar(3000,750,(226,20,42),(168,6,26)); d=ImageDraw.Draw(im)
for k in range(5): d.polygon([(1780+k*70,0),(1800+k*70,0),(1500+k*70,750),(1480+k*70,750)],fill=(236,60,74) if k%2 else (150,4,22))
d.polygon([(0,0),(900,0),(820,150),(0,150)],fill=P); t(d,60,76,'ASTRA',84,BR,None,'lm'); lg(im,WRD,380,42,400,MR)
t(d,60,300,'ASTRA DAIHATSU PENAJAM',210,P,1560,'lm'); t(d,62,450,'Melayani Penjualan, Service & Suku Cadang',84,(255,236,190),1500,'lm',B)
mobil(im,'terios',13,2130,520,800); mobil(im,'xenia',1,1640,612,760); mobil(im,'ayla',12,2270,655,640)
d=ImageDraw.Draw(im); d.rectangle((0,652,3000,750),fill=P); t(d,1500,702,'JL. PROVINSI KM. 17, PETUNG, PENAJAM PASER UTARA',66,K,2800); im.save(D+'pnj_sp1.png')
# 2. service 3.2:1
im=dasar(2400,750,(250,251,252),(214,224,236)); d=ImageDraw.Draw(im); d.polygon([(0,0),(520,0),(360,750),(0,750)],fill=MR); d.polygon([(520,0),(560,0),(400,750),(360,750)],fill=BR); lg(im,EMB,70,150,340,P); lg(im,WRD,60,330,330,P); t(d,205,470,'BENGKEL',62,P,300); t(d,190,545,'RESMI',62,P,280)
t(d,600,110,'SERVICE BERKALA',150,MR,1050,'lm'); t(d,600,250,'Buka Senin - Sabtu',92,BR,1000,'lm',B); t(d,600,370,'08.00 - 16.00',150,BR,840,'lm')
for i,s in enumerate(('Ganti Oli','Tune Up','Rem & Kaki-kaki','AC Mobil')):
    x,y=600+(i%2)*430,480+(i//2)*84; d.ellipse((x,y-22,x+44,y+22),fill=(20,140,70)); d.line((x+11,y,x+20,y+10,x+34,y-10),fill=P,width=7); t(d,x+60,y,s,50,K,350,'lm',B)
mobil(im,'sigra',21,1560,620,800,False,True); d=ImageDraw.Draw(im); d.rectangle((345,672,2400,750),fill=BR); d.polygon([(0,672),(377,672),(360,750),(0,750)],fill=MR); t(d,1390,711,'ASTRA DAIHATSU PENAJAM',58,P); im.save(D+'pnj_sp2.png')
# 3. pilihan keluarga 1.885:1
im=dasar(1600,850,(18,104,204),(96,190,236)); d=ImageDraw.Draw(im)
for k in range(12): d.polygon([(800,430),(800+1500*np.cos(k*.5236),430+1500*np.sin(k*.5236)),(800+1500*np.cos(k*.5236+.2),430+1500*np.sin(k*.5236+.2))],fill=(60,146,224))
t(d,800,105,'PILIHAN KELUARGA',150,(255,220,30),1500); t(d,800,225,'XENIA  -  SIGRA  -  AYLA  -  TERIOS',66,P,1450,'mm',B)
mobil(im,'xenia',16,40,560,560); mobil(im,'terios',7,1000,560,570); mobil(im,'ayla',1,505,685,590); d=ImageDraw.Draw(im); d.rectangle((0,705,1600,850),fill=(255,214,20)); t(d,800,778,'TANYA SALES KAMI DI SINI',92,(20,30,60),1450); im.save(D+'pnj_sp3.png')
