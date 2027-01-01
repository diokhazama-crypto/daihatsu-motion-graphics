"""Papan nama toko antara simpang Silkar dan dealer (digambar ulang menurut Street View) -> drone/tex/smr_*.png. Tanpa nomor telepon."""
import os, sys
sys.argv=['x']; _d=os.path.dirname(os.path.abspath(__file__)); _s=open(_d+'/tekstur_simpang.py').read(); exec(_s[:_s.index('# 1. papan panjang')])
R_=(206,24,34); B_=(20,70,160); G_=(20,110,60); Y_=(250,206,40); K=(250,244,228)
def papan(n,w,h,bg,baris,lis=None,hias=None):
    im,d=baru(w,h,bg)
    if hias: hias(im,d,w,h)
    for s,y,z,c,f in baris: t(d,w*.5,h*y,s,int(h*z),c,f,int(w*.90))
    if lis: d.rectangle((0,0,w-1,h-1),outline=lis,width=max(6,h//40))
    im.save(D+'smr_'+n+'.png')
def pita(c,y0,y1): return lambda im,d,w,h: d.rectangle((0,h*y0,w,h*y1),fill=c)
def mangkuk(im,d,w,h):
    for x in (w*.10,w*.90): r=h*.34; d.ellipse((x-r,h*.5-r,x+r,h*.5+r),fill=P); d.ellipse((x-r*.84,h*.5-r*.84,x+r*.84,h*.5+r*.84),fill=(226,140,50)); [d.ellipse((x+r*a-r*.2,h*.5+r*b-r*.2,x+r*a+r*.2,h*.5+r*b+r*.2),fill=c) for a,b,c in ((-.3,-.2,(150,80,40)),(.25,-.3,(150,80,40)),(.1,.25,(250,240,200)),(-.3,.35,(70,150,50)))]
papan('pln',500,1500,(16,150,160),[('PLN',.16,.10,Y_,XI),('UP3 Balikpapan',.34,.045,P,SB),('ULP PETUNG',.42,.06,P,BL),('Pelayanan Pelanggan',.60,.035,P,SB),('Pembayaran',.66,.035,P,SB),('Pasang Baru',.72,.035,P,SB)])
papan('ulp',500,900,(70,130,205),[('ULP',.16,.14,P,BL),('PETUNG',.30,.14,P,BL),('PLN',.66,.16,(20,90,170),XI)],None,lambda im,d,w,h: d.rectangle((w*.2,h*.5,w*.8,h*.82),fill=P))
papan('central',2000,420,(28,44,140),[('Central',.34,.50,P,SC),('TOKO MAHKOTA MEBEL',.78,.22,P,BL)],P,pita((206,30,40),.62,.94))
papan('active',1500,360,P,[('ACTIV FURNITURE',.36,.36,(190,30,36),BL),('TOKO MAHKOTA MEBEL',.76,.22,HT,SB)],(190,30,36))
papan('delux',2200,520,(36,120,190),[('WARUNG SEMBAKO',.34,.36,P,BL),('KOPI  ·  MINUMAN  ·  SNACK',.74,.20,Y_,BL)],None,lambda im,d,w,h: d.rectangle((0,0,w*.06,h),fill=(120,24,28)))
papan('acil',2200,560,(90,180,60),[('WARUNG ACIL',.28,.42,(190,26,30),BL),('NASI KUNING  ·  LONTONG SAYUR',.72,.20,HT,BL)],None,lambda im,d,w,h:(d.rectangle((0,h*.52,w,h),fill=(250,214,70)),))
papan('sol',700,420,(150,110,120),[('SOL',.32,.36,HT,BL),('SEPATU',.70,.30,HT,BL)])
papan('java',1800,420,(226,222,206),[('JAVA HOME DECOR',.38,.34,(60,80,50),SR),('GORDEN · WALLPAPER · KARPET',.76,.18,(90,90,70),SB)])
papan('asgard',1800,300,HT,[('ASGARD VAPE',.5,.56,P,XI)])
papan('toko1',1400,300,(244,150,40),[('TOKO SERBA ADA',.5,.46,P,BL)],P)
papan('toko2',1400,300,(44,150,60),[('BERKAH JAYA',.5,.50,P,BL)],P)
papan('toko3',1400,300,(70,140,80),[('RAPI TAILOR',.5,.50,K,SR)],K)
papan('foom',700,700,(40,44,60),[('FOOM',.45,.22,P,BL),('OFFICIAL SELLER',.66,.08,P,SB)])
papan('sekawan',2200,620,(60,150,190),[('PT SEKAWAN JAYA',.28,.28,P,BL),('CABANG PENAJAM',.60,.24,P,BL),('JASA & KONSULTASI',.86,.12,P,SB)],P)
papan('kosmetik',1500,620,(20,104,70),[('BULE KOSMETIK',.40,.30,Y_,SR),('SKINCARE · MAKE UP · PARFUM',.74,.14,P,SB)],Y_)
papan('motor',2200,420,(18,40,80),[('BENGKEL MOTOR',.36,.44,P,XI),('SERVICE · OLI · SPAREPART',.78,.22,Y_,BL)],Y_)
papan('ssfashion',1400,560,(24,120,200),[('SS FASHION',.36,.34,P,BL),('GROSIR & ECERAN',.74,.20,Y_,BL)],Y_)
papan('stationery',2400,500,(204,26,48),[('SS STATIONERY',.36,.44,P,SR),('FOTOCOPY · ATK · PRINT · JILID',.78,.20,Y_,BL)],P)
papan('buana',260,1300,R_,[('G',.10,.11,P,BL),('B',.30,.12,P,BL),('U',.43,.12,P,BL),('A',.56,.12,P,BL),('N',.69,.12,P,BL),('A',.82,.12,P,BL)])
papan('bakso',2400,460,(40,70,150),[('MIE AYAM & BAKSO',.34,.33,P,BL),('ES TEH · ES JERUK · KOPI',.76,.20,Y_,BL)],None,mangkuk)
papan('hotel',1600,420,(60,170,110),[('TERIMA KAMAR',.34,.34,P,BL),('HARIAN & BULANAN',.74,.24,P,SB)],P)
papan('faza',1500,360,(196,222,206),[('FAZA',.34,.46,(130,30,80),SR),('BUSANA MUSLIM & AKSESORIS',.78,.20,(60,70,70),SB)])
papan('serba',2200,900,P,[('SERBA MULIA AUTO',.36,.24,(30,44,110),BL),('PETUNG',.60,.14,HT,BL),('SERVICE · SPAREPART',.80,.12,R_,SB)],(30,44,110))
papan('padang',1800,620,(190,30,34),[('RUMAH MAKAN',.18,.16,Y_,BL),('SIANG MALAM',.50,.34,P,SR),('MASAKAN PADANG',.82,.18,Y_,BL)],Y_)
papan('vins',1500,520,(40,160,110),[('VINS CELL',.36,.40,P,XI),('PULSA · AKSESORIS · SERVICE',.78,.18,Y_,BL)],P)
papan('kopi',2000,360,(46,34,30),[('SANTAP & NGOPI',.5,.46,(236,190,120),SR)])
papan('donat',900,900,(246,214,50),[('ARA',.24,.22,(190,30,50),BL),('DONAT',.52,.24,(190,30,50),BL),('SNACK & MINUMAN',.80,.09,HT,SB)],(190,30,50))
papan('kenda',1700,460,HT,[('KENDA TIRES',.5,.50,P,XI)],None,lambda im,d,w,h:(d.polygon([(0,0),(w*.10,0),(w*.02,h),(0,h)],fill=R_),d.polygon([(w,0),(w*.90,h),(w,h)],fill=R_)))
papan('ban',2600,420,(40,60,160),[('BAN  ·  OLI  ·  AKI  ·  TAMBAL BAN',.5,.38,Y_,BL)],Y_)
papan('juara',1500,520,(90,80,170),[('JUARA',.36,.46,P,XI),('TOKO SEMBAKO',.78,.22,Y_,BL)],Y_)
papan('adipa',1500,520,(190,40,60),[('ADIPA CELL',.40,.38,Y_,SR),('PULSA & AKSESORIS',.78,.20,P,BL)])
papan('ninja',1500,800,(24,36,130),[('NINJA CELL',.24,.26,P,BL),('SERVICE HP',.54,.18,Y_,BL),('ANDROID & IPHONE',.80,.12,P,SB)],P)
papan('imfi',1200,800,P,[('IMFI',.42,.46,(30,50,140),BL),('Indomobil Finance',.78,.12,(190,30,40),SB)])
papan('buah',1800,360,(70,160,70),[('BUAH SEGAR',.5,.50,P,BL)],Y_)
papan('kafe',900,1700,(40,40,46),[('KAFE',.14,.10,(240,200,140),SR),('KOPI',.34,.06,P,SB),('MAKAN',.44,.06,P,SB),('WIFI',.54,.06,P,SB)])
papan('apang',1800,560,(226,170,40),[('APANG PANAS',.40,.38,(196,24,30),BL),('KUE HANGAT SETIAP HARI',.80,.16,(120,20,20),SB)],(196,24,30))
papan('bri',1500,560,(20,80,170),[('AgenBRILink',.40,.34,P,XI),('SETOR · TARIK · TRANSFER',.78,.17,(250,170,50),BL)])
papan('notaris',1000,1000,P,[('NOTARIS',.28,.18,HT,SR),('PEJABAT PEMBUAT',.52,.08,HT,SB),('AKTA TANAH',.64,.08,HT,SB)],HT)
papan('astramotor',2400,760,(226,228,230),[('POS HONDA',.16,.13,R_,SB),('ASTRA MOTOR',.44,.30,HT,BL),('PENAJAM',.76,.28,HT,BL)],None,lambda im,d,w,h: d.rectangle((0,0,w*.03,h),fill=R_))
papan('honda',300,1500,R_,[(c,.12+.15*k,.12,P,BL) for k,c in enumerate('HONDA')])
papan('queen',1900,620,(216,206,214),[('Queen',.38,.48,(90,30,70),SC),('OF FASHION',.78,.22,(90,30,70),SR)])
papan('pizza',1000,420,(240,190,40),[('PIZZA DUN',.5,.42,R_,BL)],R_)
# isi toko: lima jenis, warna diredam karena di dalam ruangan (bawah & atas lebih gelap)
def simpan_isi(im,n):
    import numpy as np
    a=np.asarray(im).astype('f4'); g=a.mean(2,keepdims=True); a=g+(a-g)*.72; y=np.linspace(0,1,a.shape[0])[:,None,None]; a*=.50+.34*np.sin(np.pi*(y*.8+.12)); Image.fromarray(a.clip(0,255).astype('uint8')).save(D+f'smk_{n}.png')
W,H=1600,800; wr=lambda r,*c: r.choice(c)
r=random.Random(1); im,d=baru(W,H,(150,138,120))      # sembako
for j in range(5):
    y=150+j*160; x=8
    while x<W:
        c=wr(r,(190,60,50),(214,170,80),(90,130,80),(70,100,150),(226,220,206),(150,100,60),(200,120,60),(120,70,50)); n=r.randint(3,7); w=r.randint(20,40); h=r.randint(60,118)
        for _ in range(n): d.rounded_rectangle((x,y-h,x+w-3,y),4,fill=c); d.rectangle((x+4,y-h*.6,x+w-7,y-h*.35),fill=(232,226,212)); x+=w
        x+=r.randint(0,8)
    d.rectangle((0,y,W,y+12),fill=(96,84,70))
simpan_isi(im,1)
r=random.Random(2); im,d=baru(W,H,(188,182,172))      # baju tergantung
for j in range(2):
    y=60+j*390; d.rectangle((0,y,W,y+10),fill=(90,90,92)); x=10
    while x<W: w=r.randint(46,86); h=r.randint(230,320); c=wr(r,(60,70,100),(160,60,70),(210,200,186),(90,110,90),(50,50,56),(190,150,120),(120,90,130),(222,214,206),(140,150,170)); d.polygon([(x,y+50),(x+w*.35,y+16),(x+w*.65,y+16),(x+w,y+50),(x+w*.9,y+h),(x+w*.1,y+h)],fill=c); d.line((x+w*.5,y+50,x+w*.46,y+h-8),fill=tuple(int(v*.8) for v in c),width=5); x+=w*.72
simpan_isi(im,2)
r=random.Random(3); im,d=baru(W,H,(214,216,220))      # aksesoris ponsel: bungkus kecil berbaris
for j in range(7):
    for k in range(34): x=14+k*47; y=14+j*112; c=wr(r,(240,240,240),(60,64,80),(220,90,60),(80,130,190),(236,200,90),(120,180,150)); d.rounded_rectangle((x,y,x+38,y+88),5,fill=c); d.rectangle((x+9,y+28,x+29,y+74),fill=(44,46,54)); d.ellipse((x+15,y+6,x+23,y+14),fill=(150,150,150))
simpan_isi(im,3)
r=random.Random(4); im,d=baru(W,H,(84,80,78))      # bengkel: ban, botol oli, kotak suku cadang
for k in range(11): x=80+k*146; d.ellipse((x-66,20,x+66,152),fill=(26,26,28)); d.ellipse((x-38,48,x+38,124),fill=(84,80,78))
for j in range(3):
    y=330+j*200; x=8; d.rectangle((0,y,W,y+14),fill=(60,60,64))
    while x<W: w=r.randint(34,70); h=r.randint(80,150); d.rounded_rectangle((x,y-h,x+w,y),6,fill=wr(r,(40,70,130),(200,160,50),(150,40,40),(60,60,66),(206,204,198),(60,110,80))); d.rectangle((x+6,y-h*.55,x+w-6,y-h*.25),fill=(222,220,212)); x+=w+5
simpan_isi(im,4)
r=random.Random(5); im,d=baru(W,H,(204,186,156)); d.rectangle((0,560,W,H),fill=(150,112,76)); [d.line((x,560,x,H),fill=(126,92,60),width=5) for x in range(0,W,80)]      # ruang makan / kantor: dinding, kalender, bingkai, kipas
for k in range(8): x=60+k*195; c=wr(r,(120,60,50),(70,90,120),(200,190,170)); d.rectangle((x,130,x+110,300),fill=c); d.rectangle((x+10,142,x+100,230),fill=(226,222,210))
for k in range(6): x=40+k*268; d.rectangle((x,470,x+200,496),fill=(108,70,44)); d.rectangle((x+14,496,x+30,700),fill=(90,58,36)); d.rectangle((x+170,496,x+186,700),fill=(90,58,36))
simpan_isi(im,5)
