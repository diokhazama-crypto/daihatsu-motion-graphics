# spanduk showroom dari gambar resmi daihatsu.co.id (folder g_<model>); jalankan dari akar repo: python3 drone/penajam/spanduk.py <folder>
import glob,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='drone/tex/'; I="/usr/share/fonts/opentype/inter/Inter-Black.otf"; B="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; G=sys.argv[1]; W=2600
MR=(210,14,36); BR=(16,60,140)
def t(d,x,y,s,z,c,mx=None,a='mm',f=I):
    while mx and d.textlength(s,font=ImageFont.truetype(f,z))>mx: z-=1
    d.text((x,y),s,font=ImageFont.truetype(f,z),fill=c,anchor=a)
def ambil(m,i,b=None,bg=(226,229,232)):
    im=Image.open(sorted(glob.glob(f'{G}/g_{m}/*'))[i]).convert('RGBA'); 
    if b: w,h=im.size; im=im.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)))
    c=Image.new('RGBA',im.size,(*bg,255)); c.alpha_composite(im); return c.convert('RGB')
def isi(im,w,h):      # penuhi kotak tanpa gepeng
    k=max(w/im.width,h/im.height); im=im.resize((max(w,round(im.width*k)),max(h,round(im.height*k))),Image.LANCZOS); x,y=(im.width-w)//2,(im.height-h)//2; return im.crop((x,y,x+w,y+h))
def buat(m,nama,hero,hb,pita,rows,H=2160):
    c=Image.new('RGB',(W,H),(246,247,248)); d=ImageDraw.Draw(c); y0=850; c.paste(isi(ambil(m,hero,hb),W,y0),(0,0)); d.rectangle((0,y0,W,y0+300),fill=(22,22,26))
    d.polygon([(pita,y0-50),(W,y0-50),(W,y0+300),(pita,y0+300),(pita+95,y0+125)],fill=MR); d.rounded_rectangle((30,y0-75,900,y0+30),46,fill=(252,252,252)); t(d,70,y0-22,'ASTRA',78,BR,None,'lm'); t(d,370,y0-22,'DAIHATSU',78,MR,None,'lm')
    t(d,75,y0+168,nama,250,(255,255,255),pita-160,'lm'); xc=(pita+95+W)//2; [t(d,xc,y0+20+i*92,s,88,(255,255,255),W-pita-170) for i,s in enumerate(('Tersedia Paket','DP Atau Angsuran','Ringan'))]
    y=y0+325; hh=(H-y-20)//3
    for lab,cells in zip(('EKSTERIOR','INTERIOR','SAFETY'),rows):
        d.polygon([(24,y),(420,y),(470,y+36),(420,y+72),(24,y+72)],fill=MR); t(d,222,y+37,lab,52,(255,255,255),370); n=len(cells); g=26; w=(W-60-g*(n-1))//n; h=hh-72-14-62
        for j,(cap,i,b) in enumerate(cells):
            x=30+j*(w+g); c.paste(isi(ambil(m,i,b),w,h),(x,y+86)); t(d,x+w//2,y+86+h+24,cap,32,(30,30,34),w-6,f=B)
        y+=hh
    c.save(D+f'pnj_{m}.png')
buat('xenia','XENIA',10,(0,.13,1,.71),1420,[
 [('LED Head Lamp',5,(.03,.33,.36,.62)),('Front Grille',20,(.30,.42,.62,.75)),('Outer Mirror',13,(.40,.25,.66,.52)),('Roof & Glass',16,(.30,.02,.85,.42)),('Side Body',1,(.02,.02,.98,.98)),('17" Alloy Wheel',6,(.40,.50,.68,.92))],
 [('Dashboard',18,None),('Steering Wheel',18,(.45,.25,.85,.80)),('Head Unit',15,(.25,0,.80,.75)),('Shift Knob',19,(.1,0,.62,1)),('Start Stop Button',19,(.55,0,1,.7)),('Rear View Mirror',18,(.35,0,.75,.30))],
 [('Engine 1.5L',11,None),('Engine Bay',12,(.1,.1,.9,.8)),('Rear Camera',15,(.30,.05,.70,.65)),('Front Bumper',8,(.02,.5,.45,.98)),('City Drive',0,None),('Fog Lamp',9,(.05,.35,.75,.98))]])
buat('terios','TERIOS',6,None,1330,[
 [('LED Head Lamp',7,(.02,.30,.40,.62)),('Front Bumper Guard',2,(.02,.5,.45,.98)),('Front Grille',16,(.25,.40,.62,.85)),('Alloy Wheel',14,(.42,.52,.70,.98)),('Roof Rail',13,(.35,0,.95,.35)),('Rear Design',10,None)],
 [('Cabin',1,None),('Steering Wheel',1,(.48,.35,.80,.85)),('Center Console',1,(.36,.45,.60,1)),('Rear View Mirror',1,(.36,0,.66,.30)),('Three Row Seat',4,(.25,.35,.98,.98))],
 [('Side Curtain Airbag',4,(.05,0,.65,.65)),('Engine 1.5L',5,None),('Ground Clearance',15,(.25,.55,.98,1)),('Off Road Ready',17,None),('Outdoor',3,None),('City Drive',11,None)]])
buat('sigra','SIGRA',4,None,1240,[
 [('Head Lamp',21,(.02,.30,.38,.62)),('Front Grille',13,(.02,.40,.42,.85)),('Side Body',1,(.10,.25,.90,.95)),('Alloy Wheel',22,(.38,.55,.66,.98)),('Rear Design',17,(.22,.30,.80,.98)),('Orange Color',2,None)],
 [('Dashboard',11,None),('Audio',11,(.36,.35,.62,.85)),('Steering Wheel',11,(.56,.35,.86,.85)),('Side Glass',9,(.35,.05,.95,.5)),('Rear Wheel',10,(.70,.42,1,.88))],
 [('Dual SRS Airbag',20,None),('Driver Airbag',20,(.52,.3,.85,1)),('Engine 1.2L',8,None),('Side Protection',0,(.15,.3,.9,.95)),('Front Bumper',16,(.02,.5,.48,1)),('Outer Mirror',6,(.40,.40,.62,.65))]])
buat('ayla','AYLA',5,None,1150,[
 [('LED Head Lamp',0,(.02,.28,.36,.60)),('Front Body Kit & Bumper Desain',13,(.32,.35,.66,.90)),('Black Alloy Wheel',2,(.40,.50,.66,.98)),('Rear Spoiler',7,(.22,.30,.75,.85))],
 [('Cabin',15,None),('Digital AC & Head Unit',15,(.36,.35,.62,.85)),('Shift Knob',6,None),('Steering Switch',15,(.55,.30,.90,.90))],
 [('Dual SRS Airbag',9,None),('Engine 1.2L',3,(.15,0,.85,.7)),('Engine Bay',17,None),('Handling',16,None)]])
# latar Daifest: bagian atas dari foto, bawah digambar menurut fotonya
q=Image.open(D+'pnj_daifest.png').convert('RGB').resize((2400,2400),Image.LANCZOS); top=q.crop((0,272,2400,1040)); q=Image.new('RGB',(2400,2400)); d=ImageDraw.Draw(q)
for y in range(2400): k=y/2400; d.line((0,y,2400,y),fill=(int(18+80*k),int(88+110*k),int(186+50*k)))
mk=Image.new('L',top.size,0); ImageDraw.Draw(mk).rectangle((70,90,2330,760),fill=255); mk=mk.filter(ImageFilter.GaussianBlur(38)); ImageDraw.Draw(mk).polygon([(600,200),(1680,200),(1700,767),(600,767)],fill=255); q.paste(top.filter(ImageFilter.MedianFilter(5)),(0,272),mk); f=Image.new('L',(2400,2400),0); fd=ImageDraw.Draw(f); L=Image.new('RGB',(2400,2400),(240,247,253))
for x,y,r in ((260,1190,130),(330,1170,150),(470,1220,95),(1500,1130,110),(1640,1090,150),(1790,1140,110)): fd.ellipse((x-r,y-r*.62,x+r,y+r*.62),fill=255)
q.paste(L,(0,0),f.filter(ImageFilter.GaussianBlur(5))); d=ImageDraw.Draw(q)
cx,cy,r=1930,1330,300; [d.line((cx,cy,cx+r*math.cos(a*math.pi/6),cy+r*math.sin(a*math.pi/6)),fill=(235,240,248),width=9) for a in range(12)]; [d.ellipse((cx-r_,cy-r_,cx+r_,cy+r_),outline=(245,248,252),width=w_) for r_,w_ in ((r,16),(r*.8,8),(40,30))]; d.line((cx,cy,cx-190,1800),fill=(225,232,242),width=20); d.line((cx,cy,cx+190,1800),fill=(225,232,242),width=20)
for a in range(12): x,y=cx+r*math.cos(a*math.pi/6),cy+r*math.sin(a*math.pi/6)+34; d.rounded_rectangle((x-34,y-26,x+34,y+30),12,fill=((214,30,44),(248,184,32),(30,110,200))[a%3])
for x,y,r,c in ((120,1720,230,(38,140,66)),(480,1760,200,(52,158,74)),(900,1740,240,(44,148,68)),(1330,1770,200,(58,166,78)),(2280,1720,230,(40,142,66))): d.ellipse((x-r,y-r,x+r,y+r),fill=c); d.ellipse((x-r*.75,y-r*.9,x+r*.5,y+r*.2),fill=tuple(min(255,v+20) for v in c))
d.rectangle((0,1800,2400,2400),fill=(236,196,120)); d.polygon([(700,2400),(1700,2400),(1330,1800),(1070,1800)],fill=(246,222,164))
for k,(x,w,h,c1) in enumerate(((330,440,360,(236,96,26)),(860,330,290,(120,60,170)),(1500,360,310,(20,120,190)),(2090,470,380,(214,24,44)))):
    y=2140+(k%2)*60; d.rectangle((x-w//2+20,y-h,x+w//2-20,y),fill=(252,240,214)); d.rectangle((x-w//2+20,y-h//2,x+w//2-20,y),fill=tuple(int(v*.85) for v in c1)); d.rectangle((x-w//2+45,y-h+70,x+w//2-45,y-h//2-8),fill=(88,54,40)); n=8
    for i in range(n): a,b=x-w/2+w*i/n,x-w/2+w*(i+1)/n; cc=c1 if i%2 else (253,253,250); d.polygon([(a+18,y-h-90),(b+18-36*(i/n),y-h-90),(b,y-h+30),(a,y-h+30)],fill=cc); d.pieslice((a,y-h+8,b,y-h+54),0,180,fill=cc)
for x,c1 in ((120,MR),(640,(250,176,24)),(1190,MR),(2290,(20,90,180))):
    d.rectangle((x-6,1080,x+6,1980),fill=(210,214,220)); d.rounded_rectangle((x+8,1100,x+118,1640),10,fill=c1); u=Image.new('RGBA',(520,110)); ImageDraw.Draw(u).text((260,55),'DAIFEST',font=ImageFont.truetype(I,92),fill='white',anchor='mm'); u=u.rotate(90,expand=True); q.paste(u,(x+8,1110),u)
q.save(D+'pnj_daifest.png')
