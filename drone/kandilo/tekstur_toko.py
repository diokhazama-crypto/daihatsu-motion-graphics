"""Papan nama toko asli di sekitar MTQ & Kandilo Plaza (nama dari Street View Okt 2023, digambar ulang sendiri, tanpa nomor telepon & tanpa iklan rokok) -> tex/papan_asli.png, atlas 4 x 13 sel 1024x256"""
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os; D=os.path.dirname(os.path.abspath(__file__))+'/tex/'
L='/usr/share/fonts/truetype/'; import glob
def ft(n): return [p for p in glob.glob('/usr/share/fonts/**/*',recursive=True) if p.endswith('/'+n)][0]
F={k:ft(v) for k,v in dict(b='Inter-Black.otf',i='Inter-BlackItalic.otf',t='Inter-Bold.otf',s='FreeSerifBold.ttf',k='Caladea-BoldItalic.ttf',m='Carlito-Bold.ttf').items()}
PU,HI,ME,KU,BI,HJ=(250,250,246),(22,22,26),(206,28,34),(250,206,40),(22,70,150),(24,110,62)
# kunci: latar(atas,bawah), [(teks, pusat x, pusat y, lebar, tinggi, font, warna, garis tepi)], hiasan
T=dict(
 garuda=((ME,(170,16,20)),[('DEPOT GARUDA',.60,.36,.74,.44,'s',KU,None),('Gulai - Tengkleng - Rawon - Soto - Nasi Campur',.60,.78,.74,.16,'m',PU,None)],'mkl'),
 gfc=(((214,96,142),(190,64,112)),[('GARUDA FRIED CHICKEN',.50,.24,.62,.25,'i',PU,HI),('GFC AYAM GEPREK',.50,.56,.56,.25,'b',PU,HI),('Lezat Hemat',.50,.85,.36,.18,'k',PU,HI)],'ayam'),
 edamm=((KU,(244,190,20)),[("Edamm's Kitchen",.50,.38,.84,.44,'k',(214,60,24),HI),('Pelopor Kebab dan Burger di Kabupaten Paser',.50,.80,.86,.15,'t',HI,None)],''),
 edamm2=(((58,64,70),(40,44,50)),[("Edamm's Kitchen",.48,.40,.80,.52,'k',PU,None),('Jl. Panglima Sentik, Seberang Panggung MTQ',.50,.83,.8,.14,'t',PU,None)],''),
 bakwan=(((92,160,214),(60,128,190)),[('BAKWAN IDOLA MALANG',.40,.50,.72,.44,'s',(196,36,30),PU)],'mkr'),
 tiga=(((150,146,142),(124,120,118)),[('SEMEN TIGA RODA',.62,.34,.66,.24,'b',PU,None),('TB. NURHIDAYATULLAH',.62,.72,.64,.18,'t',PU,None)],'bulat'),
 nippon=((ME,(190,20,26)),[('NIPPON PAINT',.50,.40,.76,.42,'i',PU,None),('TB. Nurhidayatullah Tanah Grogot',.50,.86,.8,.13,'t',BI,None)],'kakiputih'),
 mama=(((226,240,190),(150,206,110)),[('WARUNG MAMA NURUL',.50,.20,.90,.27,'s',ME,None),('Menjual macam-macam Wadai',.50,.48,.80,.20,'t',(20,80,40),None)],'kue'),
 bangkalan=(((126,184,222),(40,104,172)),[('GADO-GADO BANGKALAN',.50,.20,.90,.27,'s',ME,PU),('Gado-Gado - Rujak Cingur - Sedia Lontong',.50,.90,.86,.13,'t',PU,None)],'kue'),
 toxic=(((224,222,214),(206,204,196)),[('TOXIC',.50,.50,.60,.50,'b',(40,120,64),None)],''),
 hustle=(((52,74,112),(38,56,92)),[('TOXIC HUSTLE',.50,.50,.66,.40,'t',PU,None)],''),
 bintang=(((238,150,186),(224,110,158)),[('TOKO BINTANG KOSMETIK',.38,.38,.68,.34,'b',PU,None),('Kosmetik & Perawatan Wajah',.38,.74,.6,.17,'m',PU,None)],'lipstik'),
 gado=(((244,244,240),(226,232,236)),[('GADO GADO',.52,.40,.80,.46,'s',(28,110,190),None),('Rujak Cingur - Rujak Buah - Es Teh - Kopi',.5,.82,.84,.15,'t',HI,None)],''),
 unisel=(((240,206,120),(236,190,96)),[('TOKO UNI SEL',.48,.34,.64,.44,'i',(216,40,60),PU),('MENJUAL : BARANG PECAH BELAH & ELEKTRONIK',.48,.76,.70,.15,'t',(20,40,110),None)],'segi'),
 ipau=(((60,130,206),(34,96,176)),[('TOKO H. IPAU',.60,.18,.5,.22,'b',PU,None),('MENJUAL BERBAGAI MACAM',.60,.38,.5,.11,'t',KU,None),('Karpet - Tikar - Ambal - Sajadah - Kasur',.62,.60,.66,.13,'t',PU,None),('Sprei - Gorden - Kelambu - Taplak Meja',.62,.80,.66,.13,'t',PU,None)],'karpet'),
 pacifics=(((116,120,122),(92,96,98)),[('PACIFIC',.5,.42,.7,.5,'s',PU,None),('Tanah Grogot',.5,.84,.4,.15,'t',PU,None)],''),
 sumber=(((232,66,70),(214,44,50)),[('MITRA',.14,.24,.2,.14,'t',PU,None),('Sumber Hidup',.33,.52,.56,.34,'t',PU,None),('SOLUSI BELANJA GROSIR',.82,.50,.30,.12,'b',PU,None)],''),
 bahrian=(((236,110,150),(222,80,126)),[('TOKO BAHRIAN',.5,.34,.84,.40,'b',HI,PU),('ELEKTRONIK - TANAH GROGOT',.5,.76,.76,.18,'t',HI,None)],''),
 tokopac=(((60,140,200),(24,84,150)),[('Toko PACIFIC',.60,.42,.66,.44,'i',PU,None),('Cat - Alat Bangunan - Tanah Grogot',.60,.80,.66,.14,'t',PU,None)],'kaleng'),
 paragon=(((84,176,220),(40,132,196)),[('COLOR IS',.45,.18,.34,.17,'t',KU,None),('PARAGON',.52,.46,.72,.36,'i',ME,PU)],'kaleng2'),
 blinken=(((190,208,40),(168,188,24)),[('BLINKEN',.38,.38,.58,.38,'s',(226,90,30),None),('cat mobil polyurethane',.38,.74,.56,.17,'k',(40,70,130),None)],'kipas'),
 missa=(((226,222,230),(206,202,214)),[('MISS A BEAUTY COSMETIC',.5,.50,.88,.44,'m',(96,70,110),PU)],''),
 missb=(((246,214,226),(240,180,206)),[('MISS A BEAUTY COSMETIC',.65,.50,.62,.34,'b',HI,None)],'lipstikl'),
 mbaus=(((244,232,214),(236,216,196)),[('"KULINER MBA US"',.5,.38,.74,.50,'b',(130,40,90),PU),('MENERIMA PESANAN',.5,.82,.44,.17,'b',HI,None)],'kuesisi'),
 welly1=(((246,216,40),(238,200,20)),[('SUKU CADANG TERBAIK',.60,.34,.66,.28,'i',(26,60,130),None)],'pitamerah:WELLY MOTOR'),
 welly2=(((220,36,38),(196,20,26)),[('FDR',.5,.34,.4,.48,'i',PU,HI)],'pitaputih:WELLY MOTOR'),
 welly3=(((90,170,206),(60,140,186)),[('OLI MOBIL & MOTOR',.5,.36,.8,.34,'i',PU,None)],'pitaputih:WELLY MOTOR'),
 wonogiri=(((210,40,36),(186,24,24)),[('BAKSO DAN MIE AYAM PANGSIT',.5,.20,.90,.20,'b',PU,None),('WONOGIRI',.5,.52,.50,.34,'b',KU,None),('Sedia Bakso Jumbo',.5,.85,.4,.14,'m',PU,None)],'mk2'),
 jastip=(((234,226,224),(220,210,208)),[('JASTIP MANDIRI CARGO',.58,.30,.74,.28,'b',ME,None),('Solusi Belanja Ongkir Murah',.58,.64,.70,.22,'i',HI,None)],'truk'),
 enis=(((34,60,140),(24,44,112)),[('TOKO ENIS CAKE 2',.45,.32,.78,.42,'s',(236,84,64),PU),('Donat - Brownies - Bolu Pandan - Bolu Gulung - Snack Box',.5,.78,.92,.14,'t',PU,None)],''),
 pijat=(((210,232,160),(164,208,100)),[('PIJAT SARAF',.60,.26,.68,.32,'b',ME,PU),('Sakit Pinggang - Syaraf Kejepit - Keseleo',.60,.66,.72,.14,'t',(20,60,30),None)],''),
 surya=(((226,90,140),(206,64,118)),[('TOKO SURYA KENCANA',.5,.46,.82,.38,'b',HI,PU)],''),
 radi=(((232,232,228),(210,214,216)),[('RADI CELL',.58,.50,.60,.42,'t',HI,None)],'biru'),
 pulsa=(((226,36,44),(200,20,30)),[('PULSA & PAKET DATA',.5,.50,.82,.34,'b',PU,None)],''),
 tri=(((206,36,120),(150,24,120)),[('Lebih puas internetan',.42,.38,.64,.26,'t',PU,None),('Isi Ulang Pulsa',.42,.74,.4,.18,'t',KU,None)],''),
 honda=(((212,212,208),(190,192,192)),[('HONDA',.25,.42,.40,.42,'b',(150,40,40),None),('Generator - Mesin Serbaguna',.72,.42,.46,.16,'t',HI,None)],''),
 gt=(((244,244,244),(232,232,232)),[('GT RADIAL',.5,.45,.86,.56,'i',(24,60,150),None)],'garismerah'),
 mariola=(((40,14,16),(90,14,20)),[('HOTEL',.5,.16,.26,.16,'b',KU,None),('MARIOLA',.5,.58,.74,.46,'b',KU,None)],''),
 kelurahan=(((16,18,20),(10,11,13)),[('PEMERINTAH KABUPATEN PASER',.5,.16,.60,.14,'t',PU,None),('KECAMATAN TANAH GROGOT',.5,.36,.50,.13,'t',PU,None),('KELURAHAN TANAH GROGOT',.5,.60,.76,.22,'b',PU,None),('JL. PANGLIMA SENTIK',.5,.84,.36,.12,'t',PU,None)],'ubin'),
 bapenda=(((26,34,32),(18,24,22)),[('PEMERINTAH KABUPATEN PASER',.5,.18,.62,.14,'t',(200,204,200),None),('BADAN PENDAPATAN DAERAH',.5,.46,.86,.24,'b',(214,216,210),None),('JL. BASUKI RAHMAT - TANA PASER',.5,.80,.6,.14,'t',(200,204,200),None)],''),
 ugd=(((232,230,222),(214,210,200)),[('PUSKESMAS TANAH GROGOT',.5,.20,.84,.20,'b',HJ,None),('MELAYANI UGD 24 JAM',.5,.62,.76,.36,'b',ME,None)],''),
 bank=(((240,244,248),(226,232,240)),[('bankaltimtara',.56,.50,.68,.44,'t',(20,90,180),None)],'bankl'),
 pegadaian=(((36,92,84),(24,76,70)),[('Pegadaian',.34,.42,.52,.40,'t',PU,None),('Mengatasi Masalah Tanpa Masalah',.34,.80,.5,.12,'t',PU,None)],''),
 dewi=(((150,176,170),(132,160,156)),[('DEWI SALON',.5,.34,.90,.48,'t',HI,None),('PRIA & WANITA',.5,.80,.74,.24,'i',HI,None)],''),
 any=(((20,74,140),(16,60,120)),[('ANY SALON',.5,.32,.84,.46,'s',KU,None),('PRIA DAN WANITA',.5,.78,.86,.30,'s',KU,None)],''),
 nilam=(((70,160,170),(20,120,150)),[('NILAM SALON',.5,.42,.80,.38,'i',(10,90,120),PU),('Pria dan Wanita',.5,.82,.5,.20,'t',PU,None)],''),
 vny=(((158,128,128),(142,112,112)),[("V'ny hair",.5,.48,.70,.56,'s',HI,None)],''),
 meysha=(((206,30,40),(180,20,30)),[('Meysha Salon',.5,.34,.74,.36,'s',KU,None),('PRIA DAN WANITA',.5,.76,.84,.28,'s',KU,None)],''),
 amel=(((176,142,142),(160,126,126)),[('Amel Salon',.58,.28,.56,.34,'k',HI,None),('menerima potong rambut',.58,.60,.66,.18,'t',HI,None),('Pria dan Wanita',.58,.84,.44,.16,'t',HI,None)],''),
sharp=(((232,232,230),(216,216,214)),[('SHARP',.5,.36,.80,.44,'b',(214,24,52),None),('TOKO ACC',.5,.84,.4,.20,'t',HI,None)],''),
 lg=(((214,212,204),(196,194,186)),[('LG',.62,.40,.34,.52,'t',(96,98,100),None),('Toko ACC Elektronik',.5,.86,.66,.16,'t',HI,None)],'lgb'),
 panasonic=(((92,160,214),(64,134,196)),[('Panasonic',.5,.5,.80,.52,'t',PU,None)],''),
 sukajadi=(((28,52,44),(20,40,34)),[('TOKO SUKA JADI',.5,.34,.74,.34,'t',(214,216,206),None),('Menjual alat-alat listrik',.5,.74,.6,.16,'t',(190,196,186),None)],''),
 maximal=(((222,228,234),(206,214,224)),[('MAXIMAL',.5,.19,.50,.24,'s',(168,180,192),(90,104,120)),('KUALITAS MALL HARGA GROSIRAN',.5,.50,.92,.22,'b',(44,112,178),None),('PROMO BESAR-BESARAN',.5,.76,.66,.14,'b',(70,80,92),PU)],''),
 maxtoko=((ME,(184,20,26)),[('MAXIMAL',.5,.34,.84,.44,'b',PU,None),('TOSERBA GROSIR',.5,.78,.66,.22,'b',KU,None)],''),
 gorengan=(((214,50,84),(190,36,70)),[('GORENGAN BERKAH DUA PUTRI',.5,.36,.92,.26,'b',PU,None),('Pisang Goreng - Tahu Isi - Bakwan - Tempe',.5,.74,.86,.16,'t',KU,None)],''),
 andy=(((52,44,104),(38,32,84)),[('A Step Ahead Technology',.34,.14,.5,.13,'t',PU,None),('ANDY JAYA MOTOR',.5,.48,.92,.38,'i',PU,None),('SERVICE, GANTI OLI DAN SPAREPART',.5,.86,.72,.15,'b',KU,None)],''),
 mandirif=(((244,244,242),(232,232,230)),[('mandiri',.5,.52,.30,.50,'t',(0,58,112),None)],'mandiri'),
 atmm=(((244,244,242),(232,232,230)),[('atm',.14,.5,.14,.34,'t',(0,58,112),None),('mandiri',.56,.5,.5,.52,'t',(0,58,112),None)],'mandiri2'),
 mega=(((238,234,226),(226,222,214)),[('BANK MEGA',.66,.52,.54,.34,'t',(92,90,92),None)],'mega'),
 lontong=(((246,216,60),(236,200,40)),[('WARUNG',.5,.18,.6,.22,'b',ME,None),('Lontong Sayur - Pisang Goreng',.5,.50,.9,.20,'t',HI,None),('Roti Pisang - Tahu Isi',.5,.78,.7,.18,'t',HI,None)],''),
 buka24=(((226,232,236),(210,218,224)),[('WARUNG MAKAN',.5,.30,.74,.28,'b',HJ,None),('BUKA 24 JAM',.5,.70,.66,.32,'b',(20,90,110),None)],''),
 man=(((200,206,206),(184,190,190)),[('MAN SPORTS',.5,.5,.86,.52,'i',(40,120,140),None)],''),
 adry=(((206,212,214),(190,196,200)),[('ADRY CELL',.5,.50,.76,.48,'b',HI,None)],''),
 livia=(((196,214,216),(60,110,160)),[('LIVIA Salon',.5,.44,.78,.46,'t',(16,40,70),PU)],''),
 aymona=(((50,20,24),(36,12,16)),[('AYMONA',.58,.5,.70,.58,'b',PU,None)],'kacamata'),
 selamat=(((244,244,240),(230,234,236)),[('Selamat Datang',.5,.30,.7,.42,'k',ME,None),('DI KANTOR KELURAHAN TANAH GROGOT',.5,.74,.86,.18,'b',HI,None)],''),
 tsa=(((40,42,46),(26,28,30)),[('TSA',.5,.40,.5,.56,'b',PU,None),('OFFICIAL STORE',.5,.84,.6,.18,'b',PU,None)],''))
K=list(T); W,H=1024,256
def buat():
    R=random.Random(8); nb=-(-len(K)//4); A=Image.new('RGB',(W*4,H*nb))
    def teks(d,t,x,y,w,h,f,c,g):
        k=int(h*1.6)
        while k>8:
            o=ImageFont.truetype(F[f],k); s=max(2,k//16) if g else 0; b=d.textbbox((0,0),t,font=o,stroke_width=s)
            if b[2]-b[0]<=w and b[3]-b[1]<=h: break
            k-=2
        d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=o,fill=c,stroke_width=s,stroke_fill=g)
    def piring(d,x,y,r):      # mangkuk makanan
        d.ellipse((x-r,y-r,x+r,y+r),fill=(240,236,226)); d.ellipse((x-r*.84,y-r*.84,x+r*.84,y+r*.84),fill=(160,92,36)); [d.ellipse((x+a-r*.2,y+b-r*.16,x+a+r*.2,y+b+r*.16),fill=c) for c in ((206,150,70),(232,196,120),(90,140,50),(196,60,36),(222,170,90)) for a,b in [(R.uniform(-.5,.5)*r,R.uniform(-.5,.5)*r) for _ in range(3)]]
    for i,k in enumerate(K):
        (c0,c1),TX,hi=T[k]; y=np.linspace(0,1,H)[:,None,None]; im=Image.fromarray((np.array(c0)*(1-y)+np.array(c1)*y).repeat(W,1).astype('u1')); d=ImageDraw.Draw(im)
        if hi=='mkl': piring(d,112,128,92)
        if hi=='karpet': [(d.rounded_rectangle((24+q*50,40,66+q*50,226),18,fill=c),d.ellipse((24+q*50,30,66+q*50,62),fill=tuple(int(v*.7) for v in c))) for q,c in enumerate(((170,40,50),(210,170,90),(40,110,90),(120,60,130)))]
        if hi=='mkr': piring(d,830,130,84); piring(d,960,120,60)
        if hi=='mk2': piring(d,110,170,80); piring(d,915,170,80)
        if hi=='ayam':
            d.ellipse((40,70,170,220),fill=PU,outline=HI,width=5); d.ellipse((70,24,150,110),fill=PU,outline=HI,width=5); [d.ellipse((84+q*18,6,110+q*18,40),fill=ME,outline=HI,width=3) for q in range(3)]; d.polygon([(146,62),(182,74),(146,88)],fill=KU,outline=HI); d.ellipse((116,48,130,64),fill=HI); d.ellipse((850,60,1000,210),fill=(240,236,226)); [d.ellipse((a,b,a+52,b+38),fill=(196,120+R.randint(-14,20),44),outline=(120,64,20),width=2) for a,b in ((868,90),(910,78),(934,112),(880,130),(920,146))]
        if hi=='kue': [(d.rectangle((40+q*136,148 if k=='mama' else 92,160+q*136,236 if k=='mama' else 206),fill=PU),[d.ellipse((60+q*136+e*28,158+e%2*26 if k=='mama' else 112+e%2*36,92+q*136+e*28,192+e%2*26 if k=='mama' else 148+e%2*36),fill=((90,150,60),(214,150,60),(150,80,40),(230,200,120),(200,60,50))[(q+e)%5]) for e in range(3)]) for q in range(7)]
        if hi=='kuesisi': [piring(d,x,y_,50) for x,y_ in ((60,70),(60,186),(964,70),(964,186))]
        if hi=='bulat': d.ellipse((30,40,200,210),outline=(190,60,50),width=14); [d.ellipse((115+a-26,125+b-26,115+a+26,125+b+26),outline=PU,width=8) for a,b in ((0,-26),(-24,18),(24,18))]
        if hi=='kakiputih': d.rectangle((0,194,W,H),fill=PU)
        if hi in('lipstik','lipstikl'):
            o=0 if hi=='lipstikl' else 760; [(d.rectangle((o+30+q*44,110,o+56+q*44,226),fill=((120,30,60),(60,40,60))[q%2]),d.polygon([(o+33+q*44,110),(o+33+q*44,66),(o+53+q*44,48),(o+53+q*44,110)],fill=((206,40,70),(226,110,120),(170,30,70),(240,150,130))[q%4])) for q in range(5)]
        if hi=='segi': [(d.polygon([(s0,0),(s0+s_*110,0),(s0+s_*60,128),(s0+s_*110,256),(s0,256)],fill=(40,70,140)),d.polygon([(s0+s_*110,0),(s0+s_*136,0),(s0+s_*86,128),(s0+s_*136,256),(s0+s_*110,256),(s0+s_*60,128)],fill=PU)) for s0,s_ in ((0,1),(W,-1))]
        if hi.startswith('kaleng'):
            n=3 if hi=='kaleng' else 6; [(d.rectangle((40+q*(84 if n==3 else 150),110 if n==3 else 178,108+q*(84 if n==3 else 150),210 if n==3 else 250),fill=PU),d.rectangle((40+q*(84 if n==3 else 150),140 if n==3 else 200,108+q*(84 if n==3 else 150),180 if n==3 else 232),fill=((40,110,180),ME,(40,140,80),KU,(230,120,40),HI)[q])) for q in range(n)]
        if hi=='kipas': [d.pieslice((720,20,1180,480),180+q*22,202+q*22,fill=c) for q,c in enumerate(((150,70,160),(70,130,200),(60,170,150),(120,190,70),(240,190,50),(236,120,40),(214,50,60),(160,40,90)))]
        if hi.startswith('pita'): a,n=hi.split(':'); d.rectangle((0,172,W,H),fill=ME if a=='pitamerah' else PU); teks(d,n,W/2,214,520,56,'b',KU if a=='pitamerah' else HI,None)
        if hi=='truk': d.rectangle((30,90,130,180),fill=ME); d.polygon([(130,120),(172,120),(190,150),(190,180),(130,180)],fill=(60,64,70)); [d.ellipse((x,166,x+34,200),fill=HI) for x in (48,140)]
        if hi=='biru': d.rectangle((0,0,210,H),fill=(36,110,190)); d.ellipse((60,60,160,190),outline=PU,width=10)
        if hi=='garismerah': d.polygon([(40,216),(960,206),(960,222),(40,232)],fill=ME)
        if hi=='lgb': d.ellipse((190,40,330,180),fill=(150,148,146)); d.arc((212,62,308,158),0,270,fill=PU,width=9); d.line((260,84,260,134,286,134),fill=PU,width=9)
        if hi=='mega': d.polygon([(232,176),(284,80),(316,80),(264,176)],fill=(236,104,62)); d.polygon([(318,84),(372,176),(338,176),(300,112)],fill=(92,90,92)); d.polygon([(0,256),(70,120),(118,120),(48,256)],fill=(244,190,160))
        if hi.startswith('mandiri'): [d.line([(x0+q*6,y0+18*math.sin(q*.33)) for q in range(int(w/6))],fill=(246,172,44),width=13) for x0,y0,w in (((520,58,150),) if hi=='mandiri' else ((560,52,260),))]; hi=='mandiri' and ([d.polygon([(0,60+k*66),(150-k*40,20+k*70),(290-k*60,120+k*40),(120,256),(0,256)],fill=c) for k,c in enumerate(((240,120,50),(0,58,112),(246,180,70)))],[d.polygon([(1024,40+k*66),(880+k*40,0+k*70),(760+k*60,110+k*40),(900,256),(1024,256)],fill=c) for k,c in enumerate(((240,120,50),(0,58,112),(200,60,40)))])
        if hi=='ubin': [d.line((x,0,x,H),fill=(46,48,50),width=2) for x in range(0,W,86)]; [d.line((0,y_,W,y_),fill=(46,48,50),width=2) for y_ in range(0,H,86)]
        if hi=='bankl': d.pieslice((70,60,180,170),90,360,fill=(20,90,180)); d.pieslice((110,100,220,210),270,90,fill=KU)
        if hi=='kacamata': [d.ellipse((x,90,x+90,166),fill=(220,120,140)) for x in (40,150)]; d.line((126,112,156,112),fill=(220,120,140),width=10)
        for t,x,y_,w,h,f,c,g in TX: teks(d,t,x*W,y_*H,w*W,h*H,f,c,g)
        A.paste(im,(i%4*W,i//4*H))
    a=np.asarray(A,float); g=np.random.default_rng(3).normal(0,1,(A.height//24,A.width//24)); g=np.asarray(Image.fromarray((g*36+128).clip(0,255).astype('u1')).resize(A.size,3),float)/255; A=Image.fromarray((a*(.90+.14*g)[...,None]).clip(0,255).astype('u1')); A.save(D+'papan_asli.png'); print(A.size,len(K))
if __name__=='__main__': buat()
