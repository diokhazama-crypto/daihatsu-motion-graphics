"""Papan nama di simpang Silkar (digambar ulang menurut Street View) -> drone/tex/smp_*.png. Tanpa nomor telepon & harga."""
import os, math, random
from PIL import Image, ImageDraw, ImageFont
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tex/'); I='/usr/share/fonts/opentype/inter/'; BL=I+'Inter-Black.otf'; SB=I+'Inter-SemiBold.otf'; XI=I+'Inter-BlackItalic.otf'; SC='/usr/share/fonts/truetype/crosextra/Caladea-BoldItalic.ttf'; SR='/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf'
P=(250,250,248); M=(196,22,36); HT=(24,24,28)
def t(d,x,y,s,z,c,f=BL,mx=None,an='mm',sw=0,sc=None):
    while mx and d.textlength(s,font=ImageFont.truetype(f,z))>mx: z-=1
    d.text((x,y),s,font=ImageFont.truetype(f,z),fill=c,anchor=an,stroke_width=sw,stroke_fill=sc)
def baru(w,h,c): im=Image.new('RGB',(w,h),c); return im,ImageDraw.Draw(im)
def lingkar(im,cx,cy,r,s,z,c,mulai,arah=1,f=BL,lebar=1.0):      # tulisan melingkar
    ft=ImageFont.truetype(f,z); a=mulai; W=[ft.getlength(q) for q in s]; tot=sum(W)*lebar/r; a=mulai-arah*tot/2
    for q,w in zip(s,W):
        a+=arah*w*lebar/2/r; g=Image.new('L',(z*2,z*2),0); ImageDraw.Draw(g).text((z,z),q,font=ft,fill=255,anchor='mm'); g=g.rotate(-math.degrees(a)+(0 if arah>0 else 180),Image.BICUBIC); im.paste(Image.new('RGB',g.size,c),(round(cx+r*math.sin(a)-z),round(cy-r*math.cos(a)-z)),g); a+=arah*w*lebar/2/r
def ayam(d,cx,cy,r,w,g):          # maskot ayam: jambul, kepala, paruh, badan, sayap mengacungkan jempol
    e=lambda x,y,a,b,c: d.ellipse((cx+(x-a)*r,cy+(y-b)*r,cx+(x+a)*r,cy+(y+b)*r),fill=c); p=lambda Q,c: d.polygon([(cx+x*r,cy+y*r) for x,y in Q],fill=c)
    p([(-.30,-.38),(-.42,-.72),(-.20,-.60),(-.12,-.86),(.02,-.62),(.20,-.78),(.16,-.42)],g); e(-.05,-.28,.26,.27,w); e(.02,.30,.44,.42,w); p([(.16,-.34),(.44,-.22),(.16,-.12)],g); e(.02,-.32,.055,.075,g); e(.10,-.04,.07,.12,g)
    p([(-.40,.10),(-.74,-.04),(-.66,.18),(-.80,.24),(-.60,.36),(-.34,.44)],w); p([(.36,.06),(.60,-.14),(.58,-.36),(.72,-.36),(.76,-.10),(.70,.18),(.42,.36)],w); d.arc((cx-.30*r,cy+.02*r,cx+.30*r,cy+.58*r),20,160,fill=g,width=max(2,int(r*.05))); d.line((cx-.16*r,cy+.72*r,cx-.16*r,cy+.92*r),fill=w,width=max(2,int(r*.09))); d.line((cx+.18*r,cy+.72*r,cx+.18*r,cy+.92*r),fill=w,width=max(2,int(r*.09)))
def logo_sonic(im,cx,cy,r,dasar=M,putih=P):
    d=ImageDraw.Draw(im); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=putih); q=r*.93; d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=dasar); q=r*.60; d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=putih); q=r*.56; d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=dasar)
    lingkar(im,cx,cy,r*.76,'SONIC',int(r*.30),putih,0,1,lebar=1.15); lingkar(im,cx,cy,r*.76,'CHICKEN',int(r*.27),putih,math.pi,-1,lebar=1.15); ayam(d,cx,cy+r*.02,r*.56,putih,dasar)
# 1. papan panjang Sonic Chicken 5:1
im,d=baru(2000,400,M); d.rectangle((0,0,1999,399),outline=(150,10,22),width=10); [logo_sonic(im,x,200,158) for x in (190,1810)]; t(d,1000,206,'SONIC CHICKEN',230,P,BL,1230); im.save(D+'smp_sonic.png')
# 2. papan kotak
im,d=baru(900,900,M); logo_sonic(im,450,450,410); im.save(D+'smp_sonic2.png')
# 3. spanduk paket chicken steak 3.3:1
def piring(d,cx,cy,w,isi):        # hot plate dari atas-samping
    h=w*.42; d.ellipse((cx-w*.56,cy-h*.5,cx+w*.56,cy+h*.62),fill=(70,40,24)); d.ellipse((cx-w*.5,cy-h*.56,cx+w*.5,cy+h*.44),fill=(26,34,52)); d.ellipse((cx-w*.44,cy-h*.48,cx+w*.44,cy+h*.34),fill=(40,52,78)); r=random.Random(int(w)+isi[0])
    d.ellipse((cx-w*.30,cy-h*.44,cx+w*.24,cy+h*.20),fill=isi)
    for _ in range(260): a=r.random()*6.283; q=r.random()**.5; x,y=cx-w*.03+w*.27*q*math.cos(a),cy-h*.12+h*.31*q*math.sin(a); s=r.uniform(2,w*.018); k=r.uniform(.7,1.25); d.ellipse((x-s,y-s*.7,x+s,y+s*.7),fill=tuple(min(255,int(v*k)) for v in isi))
    for k in range(9): x=cx+w*.24+(k%3)*w*.055; y=cy-h*.20+(k//3)*h*.14; d.rounded_rectangle((x,y,x+w*.075,y+h*.07),4,fill=((236,170,40),(70,140,50),(226,100,30))[k%3])
def gelas(d,x,y,h): d.polygon([(x,y),(x+h*.42,y),(x+h*.35,y+h),(x+h*.07,y+h)],fill=(206,34,30)); d.rectangle((x-h*.02,y-h*.05,x+h*.44,y+h*.03),fill=(240,240,240)); d.line((x+h*.24,y-h*.05,x+h*.34,y-h*.32),fill=(240,240,240),width=8); [d.rectangle((x+h*(.10+.11*k),y+h*(.16+.13*(k%2)),x+h*(.19+.11*k),y+h*(.26+.13*(k%2))),fill=(232,104,92)) for k in range(3)]
im,d=baru(2400,720,(244,240,233)); [d.line((0,y,2400,y),fill=(238,233,225),width=3) for y in range(40,720,60)]; piring(d,330,420,560,(222,150,74)); piring(d,2010,420,560,(120,62,34)); gelas(d,70,60,190); gelas(d,2240,60,190); logo_sonic(im,560,110,86); t(d,430,232,'Original',62,(70,50,40),SC); t(d,1960,232,'Blackpepper',62,(70,50,40),SC); t(d,1760,120,'NEW',96,M,BL)
for k,(s,z) in enumerate((('PAKET',150),('CHICKEN',190),('STEAK',180))): t(d,1160,120+k*165,s,z,(226,84,34),BL,820,sw=10,sc=(250,250,248))
t(d,1160,640,'"NIKMATNYA SAMPAI KE HATI"',64,(60,44,38),BL,900); d.rectangle((0,0,2399,719),outline=(226,84,34),width=8); im.save(D+'smp_steak.png')
# 4. spanduk hijau toska Supersonic 2.6:1
def paha(d,cx,cy,s,a):           # paha ayam goreng tepung
    r=random.Random(int(cx)); c,q=math.cos(a),math.sin(a); d.line((cx,cy,cx+s*1.25*c,cy+s*1.25*q),fill=(244,232,208),width=int(s*.20)); d.ellipse((cx+s*1.2*c-s*.16,cy+s*1.2*q-s*.16,cx+s*1.2*c+s*.16,cy+s*1.2*q+s*.16),fill=(244,232,208))
    for _ in range(170): u=r.random()*6.283; w=r.random()**.5*s*.62; x,y=cx+w*math.cos(u)*1.1,cy+w*math.sin(u); z=r.uniform(.07,.17)*s; d.ellipse((x-z,y-z,x+z,y+z),fill=r.choice(((214,116,34),(232,146,52),(196,92,26),(242,172,80))))
im,d=baru(1900,720,(38,150,150)); [d.ellipse((x,y,x+260,y+260),fill=(48,164,162)) for x,y in ((-60,420),(520,-120),(1300,480),(1720,-60))]; logo_sonic(im,880,92,80); t(d,950,250,'SUPERSONIC',190,P,XI,1000,sw=12,sc=(16,70,110)); [paha(d,x,y,s,a) for x,y,s,a in ((230,260,120,.9),(240,520,100,2.4),(640,500,120,.5),(900,560,100,2.7),(1260,500,120,.7),(1560,540,100,2.5),(1640,240,130,1.0))]
t(d,420,668,'Ayam 1 Ekor',74,P,SC); t(d,1460,668,'@sonicchicken',54,P,SB); im.save(D+'smp_super.png')
# 5. Indomaret 3:1 (papan & lis toko)
def indo(w,h):
    im,d=baru(w,h,(222,30,38)); d.rectangle((0,h*.34,w,h*.66),fill=(18,96,186)); d.rectangle((0,h*.66,w,h),fill=(250,180,28)); cx=w/2; a,b=h*1.16,h*.34; d.rounded_rectangle((cx-a,h*.5-b,cx+a,h*.5+b),int(b*.8),fill=(222,30,38)); q=h*.035; d.rounded_rectangle((cx-a+q,h*.5-b+q,cx+a-q,h*.5+b-q),int(b*.76),fill=(252,250,246))
    f=ImageFont.truetype(SC,int(h*.43)); W=d.textlength('Indomaret',font=f); x=cx-W/2; d.text((cx,h*.49),'Indomaret',font=f,fill=(18,84,172),anchor='mm',stroke_width=max(1,int(h*.008)),stroke_fill=(18,84,172)); o=x+d.textlength('Ind',font=f); o2=x+d.textlength('Indo',font=f); d.ellipse((o,h*.455,o2,h*.455+(o2-o)),fill=(222,30,38)); m=(o2-o)*.30; d.ellipse((o+m,h*.455+m,o2-m,h*.455+(o2-o)-m),fill=(252,250,246)); return im
indo(1500,500).save(D+'smp_indo.png'); W=Image.new('RGB',(3000,300)); s=indo(1000,300); [W.paste(s.crop((0,0,40,300)).resize((3000,300)),(0,0))]; W.paste(s,(1000,0)); W.save(D+'smp_indo2.png')
im,d=baru(1500,360,(22,96,214))
for k,s in enumerate(('pulsa','payment','DEBIT','PAKET')):
    x=190+k*375; d.rounded_rectangle((x-58,56,x+58,172),20,outline=P,width=12); d.line((x-26,140,x+26,92),fill=P,width=14); t(d,x,252,s,74,P,SB)
im.save(D+'smp_indo3.png')
# 6. Jotun + toko besi
im,d=baru(1400,660,(20,34,74)); d.rectangle((0,0,1400,440),fill=(244,150,62)); d.rectangle((0,300,1400,540),fill=(20,34,74)); d.rectangle((20,20,1380,410),fill=(20,34,74)); d.rectangle((34,34,1366,396),fill=(246,158,70)); d.ellipse((110,80,350,350),fill=(20,34,74)); d.pieslice((140,110,320,320),200,340,fill=(246,200,70)); d.rectangle((210,60,250,200),fill=P); t(d,820,218,'JOTUN',290,(20,34,74),BL,880); t(d,700,478,'Quality Paints',84,P,SB); t(d,700,596,'TOKO TRUBUS STEEL PETUNG',80,P,BL,1280); im.save(D+'smp_jotun.png')
im,d=baru(2400,420,(122,196,40)); d.rectangle((0,330,2400,420),fill=(40,140,60)); t(d,620,170,'TRUBUS STEEL 2',190,P,BL,1050,sw=8,sc=(30,110,50)); d.rectangle((1320,50,2300,300),fill=(250,214,40)); t(d,1810,176,'JOTUN',210,(20,34,74),BL,760); im.save(D+'smp_trubus.png')
# 7. Optik Semesta, laundry, dan warung seberang
def mata(d,x,y,r,c): d.ellipse((x-r*1.5,y-r,x+r*1.5,y+r),outline=c,width=int(r*.22)); d.ellipse((x-r*.5,y-r*.5,x+r*.5,y+r*.5),fill=c)
im,d=baru(2000,480,(206,24,34)); d.rectangle((0,300,2000,480),fill=P); mata(d,260,150,78,P); t(d,1160,156,'OPTIK SEMESTA',230,P,BL,1500); t(d,620,390,'PROMO PAKET FRAME + LENSA',84,(206,24,34),BL,1120); t(d,1610,390,'SOFTLENS CENTER',84,(206,24,34),BL,700); d.rectangle((0,0,1999,479),outline=P,width=14); im.save(D+'smp_optik.png')
im,d=baru(1000,760,(206,24,34)); d.rectangle((0,0,999,759),outline=P,width=24); [d.rounded_rectangle((x,140,x+270,350),90,outline=P,width=30) for x in (200,530)]; d.line((470,210,530,210),fill=P,width=26); mata(d,160,520,36,P); t(d,590,520,'OPTIK SEMESTA',110,P,BL,720); t(d,500,650,'PUSAT KACAMATA & SOFTLENS',60,P,SB,860); im.save(D+'smp_optik2.png')
im,d=baru(1800,600,(24,84,176)); [d.line((x,0,x-300,600),fill=(30,94,190),width=60) for x in range(100,2200,240)]; d.polygon([(150,380),(210,210),(300,180),(360,270),(470,330),(480,400),(150,420)],fill=P); d.rectangle((150,430,480,460),fill=P); t(d,1120,210,'SMITH LAUNDRY',200,P,BL,1160); t(d,1120,410,'SHOES',200,P,BL); im.save(D+'smp_laundry.png')
im,d=baru(2400,500,(200,40,46)); t(d,960,160,'QHYLA CELL',260,P,XI,1400,sw=18,sc=HT); [t(d,120+(k%3)*620,330+(k//3)*90,'> '+s,62,(255,232,200),SB,560,'lm') for k,s in enumerate(('PULSA ALL OPERATOR','SERVICE HP','WIFI / INDIHOME','PAKET DATA','TOP UP','AKSESORIS HP'))]; d.polygon([(1900,60),(2340,90),(2300,300),(1940,270)],fill=(250,206,60)); t(d,2120,180,'SERVICE HP',100,HT,BL,340); im.save(D+'smp_qhyla.png')
im,d=baru(1600,960,(250,196,44)); [d.pieslice((-400,-500,2000,1500),a,a+9,fill=(252,210,80)) for a in range(0,360,18)]; d.rectangle((90,120,620,720),fill=(206,34,30)); d.ellipse((250,300,500,600),fill=(250,224,196)); d.ellipse((220,150,530,330),fill=P); d.rectangle((270,260,480,340),fill=P); d.arc((290,420,460,540),20,160,fill=HT,width=14); d.ellipse((310,400,340,436),fill=HT); d.ellipse((410,400,440,436),fill=HT); d.polygon([(200,720),(540,720),(470,590),(280,590)],fill=P); t(d,355,830,'M F C',130,(206,34,30),SR)
for k,s in enumerate(('FRIED CHICKEN','&','BURGER')): t(d,1120,270+k*210,s,170,(36,44,110),BL,880,sw=10,sc=P)
im.save(D+'smp_mfc.png')
im,d=baru(700,760,(238,238,234)); d.rectangle((0,0,699,759),outline=(120,120,120),width=18); [t(d,350,190+k*190,s,z,(30,30,34),SR) for k,(s,z) in enumerate((('GATE',190),('&',150),('GOLE',190)))]; im.save(D+'smp_gate.png')
im,d=baru(1600,420,(20,110,220)); t(d,800,200,'vivo',330,P,XI); im.save(D+'smp_vivo.png')
im,d=baru(1000,760,(24,62,48)); d.rectangle((0,0,999,759),outline=(200,210,200),width=12)
for k,(s,z) in enumerate((('PERHATIAN !!!',120),('ANDA MEMASUKI',82),('KAWASAN PEMUKIMAN',82),('BATAS KECEPATAN',96),('MAX 40 KM/JAM',104))): t(d,500,110+k*135,s,z,(232,236,228),SR,900)
im.save(D+'smp_hati.png')
im,d=baru(600,600,(242,160,24)); d.rectangle((270,110,330,500),fill=HT); d.rectangle((330,280,480,340),fill=HT); im=im.rotate(0); im.save(D+'smp_simpang.png')
# 8. baliho: arah ke dealer
L=Image.open(D+'logo.png').convert('RGBA'); im,d=baru(1000,1500,(206,16,36))
for y in range(1500): k=y/1500; d.line((0,y,1000,y),fill=(int(222-60*k),int(20-8*k),int(42-16*k)))
d.rectangle((60,90,940,420),fill=P); q=L.resize((780,round(L.height*780/L.width)),Image.LANCZOS); im.paste(q,(110,255-q.height//2),q); px=im.load(); [px.__setitem__((x,y),(206,16,36)) for y in range(250-q.height//2,262+q.height//2) for x in range(110,890) if q.getpixel((x-110,min(q.height-1,max(0,y-255+q.height//2))))[3]>120]; t(d,500,560,'PENAJAM',190,P,BL,880); t(d,500,720,'JL. PROVINSI KM 17',92,P,BL,880); t(d,500,830,'PETUNG',92,P,BL); d.polygon([(500,930),(760,1180),(600,1180),(600,1420),(400,1420),(400,1180),(240,1180)],fill=(255,214,60)); im.save(D+'smp_baliho.png')
# 9. ubin warna-warni
r=random.Random(4); im,d=baru(640,640,P); [d.rectangle((x*40,y*40,x*40+39,y*40+39),fill=r.choice(((220,40,40),(240,150,30),(250,210,50),(60,160,70),(30,110,200),(130,60,160),(60,180,190),(240,240,235),(230,90,130)))) for x in range(16) for y in range(16)]; im.save(D+'smp_ubin.png')
# 10. rak barang (isi toko) & menu
r=random.Random(9); im,d=baru(1600,800,(236,236,232))
for j in range(5):
    y=150+j*160; x=6; d.rectangle((0,y,1600,y+14),fill=(150,152,156))
    while x<1590: w=r.randint(26,58); h=r.randint(70,126); c=r.choice(((214,40,40),(240,160,30),(250,214,60),(50,150,70),(30,100,190),(240,240,240),(150,70,40),(230,110,150),(90,190,210))); d.rounded_rectangle((x,y-h,x+w,y),5,fill=c); d.rectangle((x+5,y-h*.62,x+w-5,y-h*.30),fill=tuple(min(255,v+60) for v in c)); x+=w+4
im.save(D+'smp_rak.png')
im,d=baru(1600,700,(150,18,30)); [(d.rounded_rectangle((40+k*390,60,400+k*390,640),18,fill=(250,244,234)),paha(d,220+k*390,270,100,.5+k*.5),t(d,220+k*390,480,s,58,(150,18,30),BL,320),t(d,220+k*390,560,'+ Nasi + Es Teh',40,(60,44,38),SB,320)) for k,s in enumerate(('PAKET 1','PAKET 2','GEPREK','STEAK'))]; im.save(D+'smp_menu.png')
