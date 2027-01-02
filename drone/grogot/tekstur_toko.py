"""Papan & spanduk toko di sekitar masjid (digambar sendiri; susunan, warna, dan tulisan mengikuti Street View Okt 2025). Atlas 2 kolom x 14 baris, tiap papan 4:1."""
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); W,T=1024,256; L='/usr/share/fonts/'
F={'t':L+'opentype/inter/Inter-ExtraBold.otf','s':L+'truetype/dejavu/DejaVuSerif-Bold.ttf','m':L+'truetype/freefont/FreeSansBoldOblique.ttf'}
def ft(k,s):
    try: return ImageFont.truetype(F[k],s)
    except OSError: return ImageFont.truetype(L+'truetype/dejavu/DejaVuSerif-Bold.ttf',s)
def tulis(d,x,y,s,isi,w,k='t',garis=None,tb=0,maks=940):
    f=ft(k,s)
    while d.textlength(isi,font=f)>maks: s-=3; f=ft(k,s)
    d.text((x,y),isi,font=f,fill=w,anchor='mm',stroke_width=tb,stroke_fill=garis)
P=[ # dasar, dasar2, [(y,ukuran,isi,warna,huruf,warna tepi,tebal tepi)], hiasan
('#1a9ad8','#0b6fb4',[(78,84,'MIE AYAM & BAKSO','#d8141a','t','#ffe34d',5),(170,96,'"SOLO SIRING"','#d8141a','t','#ffe34d',6),(234,26,'Samping Masjid Agung Nurul Falah, Tanah Grogot','#10305c','t',None,0)],'mangkuk'),
('#c5161d','#8f0d14',[(96,92,'BAKSO & MIE AYAM','#ffd21e','m','#3a0d08',5),(184,54,'Putra Arema','#ffffff','m',None,0)],'mangkuk'),
('#b4141c','#3b0c10',[(74,74,'TOKO ATTA PLASTIK','#f3d9a0','t',None,0),(160,32,'Kantong Plastik - Styrofoam - Gelas & Cup','#ffffff','t',None,0),(208,32,'Kertas Nasi - Tali Rafia - Mika','#ffffff','t',None,0)],'kotak'),
('#2b7fb0','#3f95bf',[(84,66,'MENJUAL DAN MENERIMA','#ffe34d','t','#7a1a10',4),(170,66,'KALIGRAFI FIGURA HIASAN','#ffffff','t','#b01818',4)],''),
('#0c6b4f','#0a5a45',[(74,68,'PUSAT PERBELANJAAN','#e9a326','t','#6b4207',3),(174,106,'NURUL FALAH','#e9a326','s','#6b4207',4)],''),
('#f2f3ef','#e4e8e3',[(90,62,'Apotek','#3b8f5a','t',None,0),(168,84,'Mitra Medika','#1e3f7a','t',None,0)],'salib'),
('#8fcbe0','#5fabd0',[(92,90,'Sahabat','#ffffff','m','#1b6a93',4),(182,112,'pets','#ffffff','m','#1b6a93',5)],'tapak'),
('#e9bf2a','#d8a514',[(84,58,'MASAKAN PADANG','#7a1410','t',None,0),(168,104,'MERIAH','#7a1410','s','#fff2b0',4)],'mangkuk'),
('#c9181f','#a31017',[(88,72,'TEPIAN GROUP TRAVEL','#ffe34d','t',None,0),(168,34,'Grogot - Penajam - Balikpapan - Samarinda','#ffffff','t',None,0)],'mobil'),
('#21418f','#183070',[(74,82,'GORENGAN SALWA','#ff6b81','t','#ffffff',5),(170,42,'PISANG KEJU - PISANG KARAMEL - PISANG MOLEN','#ffffff','t',None,0)],''),
('#1c3f86','#16336f',[(96,104,'AgenBRILink','#ffffff','t',None,0),(192,36,'Layanan Transaksi Keuangan Tanpa Kantor','#ffd9a0','t',None,0)],''),
('#1f78d6','#1460b8',[(126,168,'vivo','#ffffff','t',None,0)],''),
('#f0e6e2','#e4d3cf',[(92,92,'TOKO SEMBAKO','#c21f2a','t',None,0),(180,44,'Grosir & Eceran','#245a9a','t',None,0)],''),
('#3d2c73','#eee9f5',[(80,84,'BINTANG MOTOR','#ffffff','t','#2a1c55',4),(186,56,'SERVIS, GANTI OLI, DAN SPAREPART','#2a1c55','t','#ffffff',3)],''),
('#e37fa6','#d4648f',[(88,104,'ES SEGAR','#ffffff','t','#1f6a3c',6),(188,66,'Rp. 5.000','#1d2f6e','t',None,0)],''),
('#0d2f5e','#0b2850',[(122,130,'mandiri','#ffffff','t',None,0)],'pita'),
('#15161a','#101114',[(92,110,'GADGET 21','#e9e9e9','t',None,0),(188,40,'EXPERT HARDWARE & SOFTWARE','#a8a8a8','t',None,0)],''),
('#16171c','#24262e',[(84,110,'SAMSON','#f2f2f2','t',None,0),(184,62,'ELEKTRONIK','#f2f2f2','t',None,0)],''),
('#c41a22','#a81219',[(122,92,'TOKO ABC','#ffffff','t',None,0)],'kotak'),
('#3f8f3a','#2c7030',[(122,100,'BUAH SEGAR','#fff27a','t','#16401a',5)],'bulat'),
('#e9ecee','#cfd6da',[(122,62,'DIJUAL / DIKONTRAKKAN','#5a5f66','t',None,0)],''),
('#d6e6ee','#b9d3e2',[(84,64,'PHOTO COPY & ATK','#15407d','t',None,0),(170,48,'Cetak Undangan - Laminating','#c0202a','t',None,0)],''),
('#f4f0df','#e8dfbf',[(92,82,'DEPOT SARI LAUT','#b3261e','s',None,0),(180,46,'Ayam - Lele - Ikan Bakar','#1f5b33','t',None,0)],''),
('#6e1f6a','#52154f',[(92,86,'BUTIK MUSLIMAH','#ffe9b8','s',None,0),(180,44,'Gamis - Hijab - Mukena - Koko','#ffffff','t',None,0)],''),
('#3a3b38','#2c2d2b',[(128,92,'SAHABAT FIT CLUB','#f0e6b4','t','#8d8660',2)],'fit'),
('#8b9196','#6f757a',[(92,78,'IPHONE FIX SOLUTION','#f4f5f5','t',None,0),(178,40,'Servis - Aksesoris - Tukar Tambah','#e6e8ea','t',None,0)],''),
('#e9f1f2','#2f93a6',[(58,62,'Sahabat pets','#f08a6a','t','#ffffff',3),(128,42,'PARTAI & ECERAN','#1b4f78','t',None,0),(184,36,'Pakan Kucing - Ikan - Ayam - Burung','#123c5c','t',None,0),(228,30,'Obat Hewan & Aksesoris Pet','#ffffff','t',None,0)],''),
('#e8c83a','#d9482b',[(92,92,'WARUNG HADIJAH','#b3121a','t','#fff3c0',5),(184,54,'Lontong Sayur - Nasi Kuning','#ffffff','t','#6b140e',4)],'mangkuk')]
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
R=random.Random(4); A=Image.new('RGB',(2*W,14*T))
for n,(a,c,B,h) in enumerate(P):
    a,c=hx(a),hx(c); im=Image.new('RGB',(W,T)); d=ImageDraw.Draw(im)
    for y in range(T): d.line((0,y,W,y),fill=tuple(int(p+(q-p)*y/T) for p,q in zip(a,c)))
    if h=='mangkuk':
        for x in (60,W-60): d.ellipse((x-58,64,x+58,180),fill='#e8ecee',outline='#2f6aa8',width=6); d.ellipse((x-44,76,x+44,150),fill='#d9953a'); [d.ellipse((x+e-13,y-13,x+e+13,y+13),fill=w) for e,y,w in ((-18,104,'#8a5a3c'),(14,98,'#9c6b48'),(0,126,'#7e4f33'),(26,122,'#4f9a3c'),(-30,126,'#d23b28'))]
    if h=='salib': d.rounded_rectangle((70,60,190,180),24,fill='#3b8f5a'); d.rectangle((118,78,142,162),fill='white'); d.rectangle((88,108,172,132),fill='white')
    if h=='tapak':
        for x in (90,W-100): d.ellipse((x-36,120,x+36,186),fill='#fff3d8'); [d.ellipse((x+e-14,y-18,x+e+14,y+18),fill='#fff3d8') for e,y in ((-40,104),(-14,84),(14,84),(40,104))]
    if h=='kotak': [d.rectangle((x,y,x+46,y+34),fill=R.choice(('#d9dfe3','#b9c2c8','#e8d9b0'))) for x in (14,66,W-112,W-60) for y in (130,172,214)]
    if h=='mobil': [d.rounded_rectangle((x,196,x+90,236),12,fill='#e8ecee') for x in (40,W-130)]
    if h=='fit':      # lambang: segi enam berbentuk S ditembus barbel miring
        K='#f0e6b4'; d.line([(200,70),(150,44),(96,70),(96,116),(200,140),(200,186),(146,212),(92,186)],fill=K,width=20,joint='curve'); d.line((60,176,236,84),fill=K,width=13); [d.line((x-11,y-26,x+15,y+24),fill=K,width=16) for x,y in ((70,170),(94,158),(202,102),(226,90))]
    if h=='pita': d.polygon([(330,40),(480,22),(620,48),(740,26),(740,40),(620,62),(480,36),(330,54)],fill='#f0b21c')
    if h=='bulat': [d.ellipse((x-26,y-26,x+26,y+26),fill=R.choice(('#e8761c','#d6261c','#e9c21c','#7ab32a'))) for x in (50,102,154,W-154,W-102,W-50) for y in (60,128,196)]
    for y,s,isi,w,k,g,tb in B: tulis(d,W/2+(60 if h=='salib' else 120 if h=='fit' else 0),y,s,isi,w,k,g,tb,700 if h in('mangkuk','kotak','bulat','salib','tapak','fit') else 940)
    o=Image.effect_noise((W//8,T//8),60).resize((W,T)).filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(max(0,min(34,(v-128)*.6+14)))); im=Image.composite(Image.new('RGB',(W,T),(120,116,104)),im,o)      # pudar & debu tipis seperti spanduk asli
    A.paste(im,((n%2)*W,(n//2)*T))
A.save(H+'/tex/papan_toko.png')

# papan besar toko baju muslim di lantai dua (gambar sendiri: siluet busana tanpa wajah)
im=Image.new('RGB',(1040,840)); d=ImageDraw.Draw(im)
for y in range(840): d.line((0,y,1040,y),fill=(int(222-14*y/840),int(230-20*y/840),int(236-16*y/840)))
def sosok(x,y,s,g,h):      # perempuan berhijab, siluet datar
    q=lambda *P:[(x+a*s,y+b*s) for a,b in P]; d.polygon(q((-34,60),(34,60),(74,330),(-74,330)),fill=g); d.polygon(q((-34,62),(-58,190),(-40,196),(-22,90)),fill=g); d.polygon(q((34,62),(58,190),(40,196),(22,90)),fill=g)
    d.ellipse((x-34*s,y-34*s,x+34*s,y+44*s),fill=h); d.polygon(q((-32,18),(32,18),(50,112),(0,138),(-50,112)),fill=h); d.ellipse((x-19*s,y-18*s,x+19*s,y+26*s),fill='#e6c3a5'); d.line(q((-46,110),(0,134),(46,110)),fill='#ffffff',width=max(1,int(3*s)))
for x,y,s_,g,h in ((170,250,1.72,'#7d8f76','#c9d2bf'),(400,420,1.2,'#8b5a6b','#dcb9c2'),(560,440,1.14,'#4d6a86','#b9cbd9'),(715,425,1.18,'#a88757','#e3d2b4'),(880,440,1.14,'#57504f','#b7aca6')): sosok(x,y,s_,g,h)
tulis(d,620,110,112,'Busana Muslim','#3c6b5c','s',maks=720); tulis(d,620,206,52,'Gamis - Hijab - Mukena - Koko','#6a5b52','t',maks=690); d.rectangle((0,800,1040,840),fill='#3c6b5c'); im.save(H+'/tex/papan_butik.png')
