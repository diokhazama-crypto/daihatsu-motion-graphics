# Deretan toko & bangunan ASLI di sekitar MTQ, bundaran, & Kandilo Plaza: urutan, bentuk, warna, & nama dari Street View Okt 2023; semua toko buka. q = meter dari P0 sepanjang garis tata.DERET
b=Batch(); AK[0]=b; DRT=[]
PI,KR,PT_,KN,HJ_,AB=(.72,.33,.27),(.78,.68,.46),(.80,.79,.75),(.78,.62,.13),(.30,.52,.20),(.40,.41,.41); KRT=(.30,.13,.08); MR=(.33,.045,.045); ABG=(.17,.155,.14); MRT=(.16,.055,.06)
def geser_f(f,u,d): return Muka(b,*f.P(u,d,0)[:2],math.atan2(f.u[1],f.u[0]))
def blk(f,u0,u1,d0,d1,z0,z1,c,m='tembok'): x,y,_=f.P((u0+u1)/2,(d0+d1)/2,0); b.obox(m,x,y,u1-u0,d1-d0,z0,z1,math.atan2(f.u[1],f.u[0]),c)
def gmuka(f,u0,u1,z,h,D,ov,ca,cd,m='genteng',lis='catputih',maju=.9):      # atap pelana menghadap jalan (gunungan di muka)
    P=f.P; um=(u0+u1)/2; w=(u1-u0)/2; t=h*ov/w; sl=math.hypot(w+ov,h+t); b.add('tembok',[P(u0,0,z),P(u1,0,z),P(um,0,z+h)],[(0,1,2)],[[(0,0),(2*w,0),(w,h)]],cd); b.add('tembok',[P(u0,-D,z),P(u1,-D,z),P(um,-D,z+h)],[(2,1,0)],[[(0,0),(2*w,0),(w,h)]],cd)
    for s in (-1,1): E=[P(um+s*(w+ov),maju,z-t),P(um,maju,z+h),P(um,-D-.4,z+h),P(um+s*(w+ov),-D-.4,z-t)]; b.add(m,E,[(0,1,2,3)],[[(0,0),(0,sl),(D,sl),(D,0)]],ca); b.add('kayup',[(x,y,q-.07) for x,y,q in E],[(3,2,1,0)]); balok(b,lis,(*E[0][:2],E[0][2]-.06),(*E[1][:2],E[1][2]-.06),.05,.24)
    balok(b,m,P(um,maju,z+h+.03),P(um,-D-.4,z+h+.03),.24,.1)
def petak(f,U,D,H1=3.25,R=3.2,cb=(.7,.66,.56)):      # lantai bawah berlubang: sekat antar petak, isi toko; U=[(u0,u1,tema,warna)]
    W0,W1=U[0][0],U[-1][1]; blk(f,W0,W1,-D,-R,0,H1,cb); K(f,'betonm',W0-.1,W1+.1,-R,1.9,0,.13)
    for u0,u1,tm,c in U: [K(f,'tembok',a,a+.16,-R,0,0,H1,c) for a in (u0,u1-.16)]; K(f,'tembok',u0,u1,-.22,0,2.86,H1,c); ruang(f,u0+.16,u1-.16,2.86,R,tm,.15)
def rk(f,W,D,U,nl=2,atas=(),H=6.6,c=PT_,kan=None,bal=None):      # ruko asli: U petak; atas=daftar jendela (u,lebar,tinggi,daun); kan=(warna,bahan,kedalaman); bal=(u0,u1,dp,gaya)
    petak(f,U,D); 
    if nl>1:
        blk(f,0,W,-D,0,3.25,H,c); K(f,'putih',0,W,0,.10,3.2,3.4)
        for u0,u1,_,cu in U: K(f,'tembok',u0,u1,0,.03,3.4,H,cu)
        for a in atas: jendela(f,a[0],a[4] if len(a)>4 else 4.25,a[1],a[2],a[3],.03,a[5] if len(a)>5 else (.86,.86,.82),kaca='kacag')
        for q in np.arange(2,D-1,3.4): [jendela(Muka(b,*f.P(W,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi/2),q,4.5,.8,1.,2,0,atas=False)]
    else: blk(f,0,W,-D,0,3.25,H,c)
    for z_ in bal or (): balkon(f,z_[0],z_[1],3.5,z_[2],gaya=z_[3]); [K(f,'kayutua',q-.42,q+.42,.03,.08,3.5,5.6) for q in z_[4:]]
    kan and kanopi(f,-.05,W+.05,3.38,kan[2],kan[0],kan[1],turun=.42)
def warung(f,W,D,tema,cd,ca,nm=None,dp=2.0,nw=None,zt=2.62,m='seng_r',H=3.3,R=2.8,gm=False,kol=(.5,.5,.48)):      # warung satu lantai: dinding papan, atap seng, spanduk di ujung atap
    petak(f,[(0,W,tema,cd)],D,3.0,R); blk(f,0,W,-D,0,3.0,H,cd)
    if gm: gmuka(f,0,W,3.0,W*.22,D,.5,ca,cd,m,'hijaum' if gm=='h' else 'biru' if gm=='b' else 'kayup',dp); [f.b.cyl('hijaum' if gm=='h' else 'galv',*f.P(u,dp-.25,0)[:2],.05,.05,0,2.9,8) for u in (.15,W-.15)]
    else: P=f.P; b.add(m,[P(-.25,.1,H+.35),P(W+.25,.1,H+.35),P(W+.25,-D-.3,H+.05),P(-.25,-D-.3,H+.05)],[(0,1,2,3)],[[(0,0),(W,0),(W,D),(0,D)]],ca); kanopi(f,-.2,W+.2,H+.02,dp,ca,m,turun=.48)
    nm and nama(f,nm,W/2,nw or min(W-.1,5.2),zt+.3,dp+.04 if not gm else dp-.15,rangka=False)
    for u in np.arange(.2,W,.38): K(f,'catv',u,u+.012,0,.012,.1,2.9,(.2,.18,.15)) if u<.17 or u>W-.17 else None
def gerobak(f,u,d,c=(.75,.77,.77),nm=None):      # gerobak kaca
    g=geser_f(f,u,d); K(g,'catv',0,1.7,-.7,0,.45,1.05,c); K(g,'kacag',.05,1.65,-.65,-.05,1.05,1.7); barang(g,.15,1.55,-.5,-.2,1.06,.35,PAL['makan'],(.1,.2)); K(g,'catv',-.15,1.85,-.9,.25,1.95,2.03,c); [K(g,'alum',a,a+.04,e,e+.04,1.0,1.95) for a in (.02,1.64) for e in (-.68,-.06)]; [cap(b,'hitamk',g.P(a,-.72,.3),g.P(a,-.66,.3),.3,.3,14) or cap(b,'hitamk',g.P(a,-.02,.3),g.P(a,.04,.3),.3,.3,14) for a in (.5,)]; nm and nama(g,nm,.85,1.5,1.0,.02,rangka=False)
def etalase(f,u0,u1,d): g=geser_f(f,u0,d); w=u1-u0; K(g,'ubinkr',0,w,-.6,0,.08,.9); K(g,'kacag',.05,w-.05,-.5,-.05,.9,1.45); barang(g,.12,w-.12,-.4,-.15,.92,.3,PAL['makan'],(.12,.25)); K(g,'alum',0,w,-.55,0,1.45,1.5)
def tiang_papan(f,u,d,nm,w,z,c='merahb',h=None): h=h or w/4; cap(b,c,f.P(u,d-.12,0),f.P(u,d-.12,z),.09,.08,10); K(f,'putih',u-w/2-.06,u+w/2+.06,d-.24,d-.02,z-h-.06,z+.06); nama(f,nm,u,w,z,d,h,rangka=False); g=Muka(b,*f.P(u+w/2,d-.13,0)[:2],math.atan2(-f.u[1],-f.u[0])); nama(g,nm,w/2,w,z,.14,h,rangka=False)
def mejakursi(f,u,d): x,y,_=f.P(u,d,0); b.cyl('kayup',x,y,.42,.42,.72,.76,14); b.cyl('hitamk',x,y,.04,.04,.1,.72,6); [b.cyl(('merahp','biru')[k%2],*f.P(u+.72*math.cos(k*1.57),d+.72*math.sin(k*1.57),0)[:2],.16,.14,.08,.5,8) for k in range(4)]
# ---------------- bangunan khusus
def b_gudang(f,W,D): blk(f,0,W,-D,0,0,4.2,(.42,.40,.36)); gmuka(f,0,W,4.2,1.1,D,.4,(.10,.22,.42),(.38,.37,.34),'seng_r'); ruang(f,.3,W-.3,3.0,.6,'sembako',.12)
def b_wisma(f,W,D):      # rumah toko kayu besar: gunungan seng, balkon panjang berlangkan, tiang putih, garasi
    H=6.4; petak(f,[(0,W*.26,'sembako',(.50,.20,.09)),(W*.26,W*.5,'sembako',(.50,.20,.09)),(W*.5,W*.74,'kain',PT_),(W*.74,W,'kain',PT_)],D); blk(f,0,W,-D,0,3.25,H,(.27,.095,.06)); gmuka(f,0,W,H,4.1,D,.8,(.33,.34,.33),(.42,.36,.22),'seng_r','kayup',2.2)
    for u in np.arange(.2,W,.22): z=4.0*(1-abs(u-W/2)/(W/2)); z>.15 and K(f,'catv',u,u+.05,0,.03,H,H+z,(.36,.30,.18))
    balkon(f,-.1,W+.1,3.45,2.1); [K(f,'putih',u-.17,u+.17,1.75,2.08,0,3.3) for u in np.linspace(.2,W-.2,6)]; [K(f,'catv',u-.06,u+.06,1.9,2.02,3.5,6.3,(.36,.05,.05)) for u in np.linspace(.2,W-.2,6)]; kanopi(f,-.3,W+.3,3.42,2.5,MR,'seng_r',tiang=False,turun=.35)
    for k,u in enumerate(np.linspace(1.6,W-1.6,5)): jendela(f,u,4.3,1.5,1.25,3,0) if k!=2 else K(f,'kayutua',u-.5,u+.5,0,.06,3.5,5.7)
def b_kelurahan(f,W,D):      # kantor kelurahan: batu alam krem, lis merah, atap miring, papan granit hitam
    hm=6.5; g=geser_f(f,0,-hm); d=D-hm+3; KB=(.72,.61,.38); blk(g,0,W,-d,0,0,6.4,KB); blk(g,W*.20,W*.66,-d,.5,0,7.9,KB); blk(g,W*.66,W,-d,.9,0,7.3,KB); K(g,'catv',W*.69,W-.5,.9,1.0,3.2,7.2,(.62,.02,.05))
    for u0,u1,z,dp in ((-.5,W*.20,6.5,1.),(W*.18,W*.68,8.0,1.7),(W*.64,W+.8,7.4,2.)): P=g.P; E=[P(u0,dp,z+.5),P(u1,dp,z+.9),P(u1,-d-.5,z),P(u0,-d-.5,z)]; b.add('genteng',[(x,y,q+.1) for x,y,q in E],[(0,1,2,3)],[[(0,0),(u1-u0,0),(u1-u0,d),(0,d)]],(.42,.36,.28)); b.add('putih',E,[(3,2,1,0)]); balok(b,'catputih',(*E[0][:2],E[0][2]+.02),(*E[1][:2],E[1][2]+.02),.06,.26)
    K(g,'catv',-.2,W*.66,.5,1.3,5.1,5.45,(.62,.03,.05)); [K(g,'catv',u-.05,u+.05,.02,.53,0,7.8,(.58,.48,.30)) for u in np.linspace(W*.2,W*.66,5)]
    for u,z,w,h,o in ((W*.10,1.1,1.8,1.5,0),(W*.29,1.1,1.7,1.5,.5),(W*.56,1.1,1.6,1.6,.5),(W*.83,1.0,3.4,1.8,1.0),(W*.10,4.0,1.5,1.2,0),(W*.30,5.7,1.9,1.0,.5),(W*.56,5.7,1.6,1.0,.5)): jendela(g,u,z,w,h,2,o,(.10,.10,.11),atas=False)
    b.add('perisaim',[g.P(W*.83+(x-300)/300*.95,1.03,5.7+(390-y)/300*.95) for x,y in ((100,480),(300,660),(500,480),(490,110),(110,110))],[(0,1,2,3,4)],[[(x/600,1-y/780) for x,y in ((100,480),(300,660),(500,480),(490,110),(110,110))]]); K(g,'gelapm',W*.41,W*.49,.5,.55,.1,2.5); kanopi(g,W*.02,W,3.25,3.1,(.30,.08,.06),d=1.0); nama(g,'selamat',W*.45,3.4,3.9,1.1); [ac(g,W*.22+q,2.5,.5) for q in (0,5.6)]
    L=W*.72; P=[(0,0),(L,0),(L,1.35),(L*.82,2.0),(L*.18,2.0),(0,1.35)]; [f.poli('marunp',[(u if s else L-u,z) for u,z in P],d_) if s else None for s,d_ in ((1,-.5),)]; K(f,'marunp',0,L,-.9,-.5,0,1.3); f.poli('hitamk',[(min(L-.16,max(.16,u)),max(0,z-.14)) for u,z in P],-.48); nama(f,'kelurahan',L*.5,L*.60,1.82,-.46,1.6,rangka=False); bendera(b,*f.P(L*.3,-3.4,0)[:2],7.,.5); datar(b,'betonk',[f.P(0,0,0)[:2],f.P(W,0,0)[:2],f.P(W,-hm,0)[:2],f.P(0,-hm,0)[:2]],.07)
def b_edamm(f,W,D): warung(f,W,D,'makan',(.20,.21,.22),(.30,.31,.31),None,2.4); nama(f,'edamm2',W*.45,6.8,4.95,.35); K(f,'catv',.2,W-.2,.0,.28,3.3,5.05,(.07,.08,.09)); tiang_papan(f,1.0,2.9,'edamm',3.4,5.6,'hitamk',1.35); [mejakursi(f,u,1.2) for u in (2.6,5.2,7.6)]
def b_bapenda(f,W,D):      # Badan Pendapatan Daerah: sayap putih bergunungan + gedung utama berkaca
    w=W*.24; g=geser_f(f,0,-7.); blk(g,0,w,-9,0,0,7.2,PT_); gmuka(g,0,w,7.2,2.4,9,.7,(.36,.07,.05),PT_); g.poli('genteng',[(w/2-1.2,7.7),(w/2+1.2,7.7),(w/2,8.9)],.03); [jendela(g,u,4.3,1.9,1.9,3,0,(.35,.18,.10)) for u in (w*.28,w*.72)]; [ac(g,u,3.5) for u in (w*.4,w*.85)]; [K(g,'catv',u-.1,u+.1,0,.06,0,7.2,(.33,.16,.09)) for u in (.1,w/2,w-.1)]; K(g,'catv',0,w,0,.07,3.3,3.55,(.33,.16,.09)); K(g,'gelapm',w*.15,w*.85,0,.05,.1,2.9); kanopi(f,.3,w+1,3.0,4.2,(.55,.55,.52),'seng_r',d=-6.9,turun=.2)
    kantor(geser_f(f,w+.6,0),W-w-.6,D,'bapenda')
def b_toxic(f,W,D): rk(f,W,D,[(0,W,'kain',PT_)],2,(),6.4,PT_,((.10,.15,.26),'seng_r',1.7)); blk(f,.1,W-.1,.0,.5,3.5,6.3,(.80,.20,.24)); nama(f,'toxic',W/2,W*.78,5.55,.56); nama(f,'hustle',W/2,W-.3,2.95,1.76,.85,False)
def b_mariola(f,W,D):      # hotel Mariola: kayu merah bata, serambi atas, atap gunungan
    petak(f,[(0,W*.5,'makan',KR),(W*.5,W,'makan',KR)],D); blk(f,0,W,-D,0,3.25,6.5,KR); gmuka(f,0,W,6.5,2.9,D,.9,(.42,.10,.07),(.62,.45,.30),'genteng','merahp',1.9); balkon(f,-.1,W+.1,3.45,1.9,gaya=1); kanopi(f,-.3,W+.3,3.45,2.5,(.50,.12,.09),'genteng',turun=.5); [K(f,'catv',u-.08,u+.08,1.7,1.86,0,6.5,(.50,.10,.08)) for u in np.linspace(.1,W-.1,5)]; [jendela(f,u,3.9,2.2,1.9,3,0,(.45,.10,.08)) for u in np.linspace(1.6,W-1.6,4)]; K(f,'catv',0,W,1.84,1.9,3.5,3.75,(.52,.13,.10)); nama(f,'mariola',W*.42,3.0,4.55,2.0,1.15)
def b_media(f,W,D):      # Hotel Media: putih 3,5 lantai, teras bertingkat, kusen cokelat, atap seng miring, parkir bergaris
    blk(f,0,W,-D,0,0,13.2,PT_); P=f.P; E=[P(-.9,1.6,15.2),P(W+.9,1.6,15.2),P(W+.9,-D-.8,13.4),P(-.9,-D-.8,13.4)]; b.add('seng_r',E,[(0,1,2,3)],[[(0,0),(W,0),(W,D),(0,D)]],(.45,.46,.46)); b.add('putih',[(x,y,z-.1) for x,y,z in E],[(3,2,1,0)]); blk(f,0,W,-D,0,13.2,14.7,PT_); KS=(.16,.05,.03)
    K(f,'putih',-.3,W+.3,0,1.5,3.55,4.15); K(f,'putih',-.5,W+.5,0,1.5,7.7,8.1); K(f,'putih',-.3,W+.3,1.4,1.5,8.1,8.7)
    for k in range(4):
        u=(k+.5)*W/4; K(f,'catv',u-.55,u+.55,0,.08,4.3,6.7,KS); f.q('kacag',u-.45,u+.45,4.4,6.6,.09); [jendela(f,u+s*1.05,4.5,.42,2.1,1,0,KS,atas=False) for s in (-1,1)]; balkon(f,u-.95,u+.95,4.2,1.0,gaya=1); K(f,'putih',u+W/8-.2,u+W/8+.2,0,.5,4.1,7.8) if k<3 else None
        K(f,'catv',u-.5,u+.5,0,.08,8.6,10.6,KS); [jendela(f,u+s*.95,9.4,.4,1.1,1,0,KS,atas=False) for s in (-1,1)]
    f.q('kacag',.3,W-.3,.5,3.2,.05); [K(f,'putih',u-.06,u+.06,0,.12,.2,3.3) for u in np.arange(.3,W,1.25)]; [K(f,'merahp',u-.25,u+.25,1.,1.45,0,3.6) for u in np.linspace(.2,W-.2,4)]; K(f,'putih',0,W,0,.1,.2,.5); K(f,'lampt',W*.1,W*.9,.06,.10,3.05,3.12); kanopi(f,0,W,3.2,3.4,(.14,.14,.14),turun=.12)
    K(f,'putih',W*.30,W*.70,1.3,1.5,3.55,4.95); lw=tulis('Media','hitamk',f,W*.40,3.74,.62,1.5,.14,'i'); tulis('HOTEL','hitamk',f,W*.40+lw*.25,4.56,.22,1.5,.1,'s'); [b.obox('putih',*f.P(u,5.8,0)[:2],.1,4.4,.08,.088,math.atan2(f.u[1],f.u[0])) for u in np.linspace(.5,W-.5,5)]
def b_lengkung(f,W,D):      # rumah krem dua lantai + peneduh lengkung penuh mobil
    g=geser_f(f,0,-6.); blk(g,0,W,-D+6,0,0,6.3,(.62,.55,.40)); atapg(g,W,D-6,6.5,1.8,1.3,(.28,.19,.14),'genteng',4); K(g,'catv',-.8,W+.8,0,1.3,6.1,6.55,(.78,.63,.32)); balkon(g,W*.25,W,3.3,1.3,gaya=1); [jendela(g,u,4.0,1.5,1.5,3,0,(.35,.48,.62)) for u in (W*.4,W*.72)]; [bubut(b,'putih',*g.P(u,1.1,0)[:2],[(.22,0),(.16,.3),(.15,5.6),(.24,6.1)],12) for u in (W*.25,W*.6,W-.2)]; jendela(g,W*.3,1,1.6,1.3,3,0); K(g,'kayutua',W*.6,W*.6+1,0,.06,.1,2.2)
    for s in range(12): t0,t1=math.pi*s/12,math.pi*(s+1)/12; p=lambda t,d:f.P(W*.5+W*.48*math.cos(t),d,2.4+1.25*math.sin(t)); b.add('seng_r',[p(t0,4.),p(t1,4.),p(t1,-5.),p(t0,-5.)],[(0,1,2,3)],[[(0,0),(0,1),(9,1),(9,0)]],(.36,.38,.32)); b.add('seng_r',[p(t0,4.),p(t0,-5.),p(t1,-5.),p(t1,4.)],[(0,1,2,3)],None,(.30,.32,.27)); [cap(b,'galv',p(t0,d),p(t1,d),.03,.03,5) for d in (4.,1,-2,-5.)]
    [b.cyl('galv',*f.P(u,d,0)[:2],.05,.05,0,2.45,8) for u in (W*.02,W*.98) for d in (3.9,1,-2,-4.9)]
def b_pacific(f,W,D):      # Toko Pacific: kotak muka hitam, huruf merah, dua papan cat, tiang & pagar oranye
    petak(f,[(0,W*.66,'cat',(.05,.05,.055)),(W*.66,W,'cat',(.05,.05,.055))],D); blk(f,0,W,-D,0,3.25,6.2,(.06,.06,.065)); blk(f,-.2,W+.2,.0,.7,4.3,8.4,(.035,.036,.04)); [K(f,'catv',u,u+.04,.0,.05,3.3,4.3,(.15,.15,.16)) for u in np.arange(.2,W,.35)]
    tulis('PACIFIC','merahb',f,W*.26,7.55,.78,.7,.14,'r'); nama(f,'paragon',W*.25,W*.48,7.3,.78,2.5); nama(f,'blinken',W*.74,W*.49,7.3,.78,2.0); O=(.72,.13,.03); [K(f,'catv',u-.1,u+.1,2.9,3.1,0,4.3,O) for u in (.1,W*.32,W*.60,W-.1)]; [K(f,'catv',u-.1,u+.1,.6,3.1,4.15,4.3,O) for u in (.1,W*.32,W*.60,W-.1)]; K(f,'ubinkr',-.1,W+.1,0,2.6,0,.25); K(f,'ubinkr',-.1,W+.1,2.6,3.,0,.13)
    [K(f,'catv',.2,W*.32,2.95,3.0,z,z+.05,O) for z in (.35,1.6)]; [K(f,'catv',u,u+.03,2.95,3.0,.1,1.75,O) for u in np.arange(.3,W*.32,.18)]; nama(f,'tokopac',W*.165,W*.27,1.5,3.05,.9,False); bendera(b,*f.P(W*.97,2.9,0)[:2],4.4,.7)
def b_catur(f,W,D): blk(f,0,W,-D,0,0,12.5,(.62,.53,.40)); [K(f,'catv',u,u+.9,0,.02,z,z+.9,(.36,.38,.33)) for i,u in enumerate(np.arange(.2,W-.8,.95)) for j,z in enumerate(np.arange(6.6,11.8,.95)) if (i+j)%2]; jendela(f,W*.2,7,.8,1.6,1,0,(.1,.1,.1)); ruang(f,.3,W-.3,3.,.7,'motor',.12); kanopi(f,0,W,3.4,1.6,(.36,.13,.10)); blk(f,-.1,W+.1,-D-.1,.1,12.5,13.,PT_)
def b_rumahijau(f,W,D): rumah_pagar(f,W,D,(.34,.60,.28),(.52,.44,.09),None,(.36,.66,.34))
def b_ramedho(f,W,D):      # Miss A Beauty Cosmetic (bawah) + Ramedho Cafe (atas, balkon terbuka beratap baja)
    petak(f,[(0,W*.3,'kosmetik',PT_),(W*.3,W*.65,'kosmetik',PT_),(W*.65,W,'kosmetik',PT_)],D); blk(f,0,W,-D,-4.5,3.25,7.2,(.10,.10,.10)); K(f,'betonm',0,W,-D,0,3.2,3.42); [K(f,'hitamk',u-.06,u+.06,d-.06,d+.06,3.4,7.4) for u in np.linspace(.1,W-.1,5) for d in (-.1,-4.4)]; [K(f,'hitamk',0,W,-.1,-.05,z,z+.05) for z in (3.6,4.5)]; [K(f,'hitamk',u,u+.02,-.1,-.06,3.45,4.5) for u in np.arange(0,W,.13)]
    E=[f.P(-.5,1.2,7.9),f.P(W+.5,1.2,7.9),f.P(W+.5,-D,7.2),f.P(-.5,-D,7.2)]; b.add('seng_r',E,[(0,1,2,3)],[[(0,0),(W,0),(W,D),(0,D)]],(.36,.38,.38)); b.add('galv',[(x,y,z-.06) for x,y,z in E],[(3,2,1,0)]); [balok(b,'galv',f.P(u,1.1,7.72),f.P(u,-4.4,7.35),.06,.12) for u in np.linspace(0,W,8)]; [mejakursi_(f,u,-2.2,3.42) for u in np.linspace(1.6,W-1.6,4)]; [b.cyl('lampt',*f.P(u,-1.5,0)[:2],.09,.06,6.2,6.4,8) for u in np.linspace(1,W-1,6)]
    lw=tulis('Ramedho','merahp',f,W*.3,6.15,.95,.1,.16,'i'); tulis('Cafe','putihj',f,W*.3+lw*.62,5.45,.45,.1,.12,'i'); kanopi(f,0,W,3.5,1.9,(.28,.11,.08),turun=.4); nama(f,'missa',W*.52,6.0,5.0,.1,1.3); [nama(f,'missb',W*q,W/3-.08,3.02,1.98,1.05,False) for q in (1/6,.5,5/6)]; gerobak(f,-.6,2.6,(.80,.27,.04))
def mejakursi_(f,u,d,z): x,y,_=f.P(u,d,0); b.cyl('kayup',x,y,.42,.42,z+.72,z+.76,14); b.cyl('hitamk',x,y,.04,.04,z,z+.72,6); [b.cyl('kayutua',*f.P(u+.72*math.cos(k*1.57),d+.72*math.sin(k*1.57),0)[:2],.16,.14,z,z+.45,8) for k in range(4)]
def b_notaris(f,W,D):      # rumah putih modern: kotak balkon, dinding batu krem, garasi, gerbang merah
    g=geser_f(f,0,-3.5); d=D-3.5; blk(g,0,W,-d,0,3.1,7.2,PT_); blk(g,0,W,-d,-5,0,3.1,PT_); [K(g,'putih',u,u+.35,-.4,0,0,3.1) for u in (0,W*.5,W-.35)]; f_=(.66,.57,.42); K(g,'catv',W*.58,W,0,.06,3.1,7.1,f_); jendela(g,W*.78,4.2,1.1,1.8,2,.06,(.08,.10,.14),atas=False,kaca='kacab'); K(g,'gelapm',.5,W*.55,0,.03,3.9,6.5)
    [K(g,'putih',*q) for q in ((-.1,.35,0,1.4,3.2,7.0),(W*.53,W*.58,0,1.4,3.2,7.0),(-.1,W*.58,0,1.4,6.6,7.0),(-.1,W*.58,0,1.4,3.1,3.4))]; [K(g,'putih',.35,W*.53,1.3,1.36,z,z+.05) for z in (3.7,4.0,4.3)]; E=[g.P(-.8,2.2,8.3),g.P(W+.6,2.2,8.3),g.P(W+.6,-d,7.3),g.P(-.8,-d,7.3)]; b.add('genteng',E,[(0,1,2,3)],[[(0,0),(W,0),(W,d),(0,d)]],(.40,.34,.26)); b.add('putih',[(x,y,z-.14) for x,y,z in E],[(3,2,1,0)]); balok(b,'putih',E[0],E[1],.08,.3)
    K(f,'catv',W*.28,W*.9,-.2,-.12,.3,1.9,(.24,.015,.03)); K(f,'hitamk',W*.28,W*.9,-.2,-.1,.15,.3); [K(f,'putih',u-.14,u+.14,-.3,0,0,2.1) for u in (W*.25,W*.93)]; K(f,'tembok',0,W*.22,-.3,-.1,0,1.5,PT_)
def b_puskesmas(f,W,D):      # Puskesmas Tanah Grogot: krem & marun, kaca hijau, pagar keramik catur
    g=geser_f(f,0,-4.5); d=D-4.5; CM=(.74,.66,.46); blk(g,0,W,-d,0,0,7.4,CM); K(g,'putih',-.7,W+.7,-d,.9,7.4,7.75); balkon(g,0,W,7.75,.4,gaya=1); M_=(.34,.085,.075)
    for u0,u1 in ((0,W*.10),(W*.26,W*.34),(W*.56,W*.66),(W*.92,W)): K(g,'catv',u0,u1,0,.5,0,7.4,M_)
    K(g,'catv',0,W,0,.12,3.3,3.7,M_); K(g,'kacahj',W*.38,W*.52,0,.55,3.8,6.0); K(g,'catv',W*.36,W*.54,.5,1.0,6.0,6.3,(.6,.55,.42)); [jendela(g,u,4.3,1.3,1.9,2,0,(.20,.12,.08)) for u in (W*.18,W*.74,W*.84)]; jendela(g,W*.78,.9,2.4,1.9,2,0); ruang(g,W*.37,W*.54,2.9,.5,'kosmetik',.12); kanopi(f,0,W,3.3,4.3,(.60,.61,.60),d=-4.4,turun=.1)
    for u0,u1,h in ((0,W*.42,2.0),(W*.58,W,1.05)): K(f,'tembok',u0,u1,-.3,-.1,0,h,(.60,.34,.20)); [K(f,'catv',u,u+.2,-.1,-.092,z,z+.2,(.36,.13,.07)) for i,u in enumerate(np.arange(u0,u1-.2,.2)) for j,z in enumerate(np.arange(.05,h-.2,.2)) if (i+j)%2]
    [K(f,'catv',u-.17,u+.17,-.4,0,0,1.7,M_) for u in (W*.42,W*.58,W*.72,W*.86,W-.2)]; tiang_papan(f,W*.63,.5,'ugd',3.4,3.0,'putihj',1.15); bendera(b,*f.P(W*.69,.3,0)[:2],5.,.7)
def b_krem3(f,W,D):      # gedung krem 3 lantai: lis marun, jendela tegak berpasangan
    C=(.74,.70,.60); blk(f,0,W,-D,0,0,11.4,C); [K(f,'catv',-.15,W+.15,0,.22,z,z+.28,(.15,.045,.035)) for z in (3.4,3.95,7.1,7.6,11.1)]; K(f,'catv',0,W,0,.05,.2,1.1,(.15,.045,.035))
    for z in (1.3,4.6,8.3):
        for k in range(int(W/3.2)): [(K(f,'putih',u-.32,u+.32,0,.10,z,z+2.0),f.q('terakota' if (k+e)%4 else 'kacab',u-.22,u+.22,z+.1,z+1.9,.11)) for e,u in enumerate((1.3+k*3.2,2.3+k*3.2))]
    [K(f,'ubinkr',u,u+.9,1.3,1.8,0,1.0) or K(f,'hitamk',u+.9,u+3,1.5,1.56,.5,.56) for u in np.arange(0,W-3,3)]
def b_welly(f,W,D):      # Welly Motor: ruko putih panjang, atap serong bertopang siku, spanduk bengkel
    n=5; w=W/n; rk(f,W,D,[(k*w,(k+1)*w,('sembako','motor','motor','motor','motor')[k],PT_) for k in range(n)],2,[((k+.5)*w,1.15,1.35,3,4.7,(.20,.07,.04)) for k in range(n)],7.6,PT_,((.55,.36,.18),'seng_r',1.7)); [nama(f,nm,(k+.5)*w,w-.2,3.0,1.78,1.05,False) for k,nm in ((1,'welly3'),(2,'welly1'),(3,'welly2'),(4,'welly2'))]
    E=[f.P(-1,1.8,8.1),f.P(W+1.4,1.8,8.1),f.P(W+1.4,-D-.5,7.3),f.P(-1,-D-.5,7.3)]; b.add('seng_r',E,[(0,1,2,3)],[[(0,0),(W,0),(W,D),(0,D)]],(.34,.33,.24)); b.add('kayup',[(x,y,z-.1) for x,y,z in E],[(3,2,1,0)]); [balok(b,'kayup',f.P(u,.03,6.9),f.P(u,1.5,7.9),.07,.1) for u in np.linspace(.5,W-.5,6)]
def b_wonogiri(f,W,D):
    w=W/4; rk(f,W,D,[(0,w,'sembako',(.74,.73,.64)),(w,2*w,'sembako',(.74,.73,.64)),(2*w,3*w,'sembako',(.74,.73,.64)),(3*w,W,'makan',(.74,.73,.64))],2,[(w*1.5,1.5,1.5,2),(w*2.6,1.5,1.5,2),(w*3.5,1.2,1.3,2)],7.0,(.74,.73,.64),((.50,.52,.53),'seng_r',1.9),[(.2,w*.95,1.2,1,w*.5)]); blk(f,-.5,W+.5,-D,1.2,7.0,7.6,(.50,.49,.46)); nama(f,'wonogiri',W-w/2-.3,w-.1,3.0,2.0,1.2,False); etalase(f,W-w*.8,W-w*.3,2.5); ac(f,w*1.1,5.8)
def b_bank(f,W,D):      # Bank Kaltimtara: gerbang & jalur parkir di kiri, galeri ATM, menara panel abu bersirip kuning
    g=geser_f(f,W*.48,-6); w=W*.5; A=(.50,.55,.60); d=D-3; blk(g,0,w,-d,0,0,18,A); blk(g,w*.62,w,-d,1.6,0,18,(.45,.50,.56)); [K(g,'catv',0,w,0,.012,z,z+.03,(.26,.29,.33)) for z in np.arange(1.5,18,1.5)]; [K(g,'catv',u,u+.03,0,.012,0,18,(.26,.29,.33)) for u in np.arange(1.4,w*.62,1.4)]
    [K(g,'catv',w*.36+k*.55,w*.36+k*.55+.3,0,.35,3.5,18.,(.80,.50,.02)) for k in range(3)]; [K(g,'kacab',u-.45,u+.45,0,.05,z,z+2.4) for u in (w*.16,w*.55) for z in (4.5,8.3,12.1)]; [K(g,'kacab',w*.66,w-.3,1.6,1.66,z,z+2.9) for z in (1,4.8,8.6,12.4)]; K(g,'catv',-.5,w+.5,-d-.5,2.1,18,18.7,(.30,.34,.40)); [b.add('catv',[g.P(u-.6,.4,18.7),g.P(u+.6,.4,18.7),g.P(u+.6,-.8,18.7),g.P(u-.6,-.8,18.7),g.P(u,-.2,20.3)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,(.30,.34,.40)) for u in (.6,w*.5,w-.6)]
    h=geser_f(f,W*.34,-2.2); K(h,'putih',0,6.6,-3.5,.3,3.0,3.9); nama(h,'bank',3.3,3.2,3.85,.32,.8,False); K(h,'catv',0,6.6,.3,.34,3.0,3.08,(.02,.16,.55)); K(h,'kacag',.2,6.4,-3.3,0,.5,3.); K(h,'ubinkr',-.3,6.9,-3.5,1.,0,.5); K(h,'lampt',.6,6.,-1.6,-1.5,2.9,2.96); [K(h,'catv',.5+k*1.5,1.3+k*1.5,-2.6,-2.0,.5,2.1,(.03,.18,.55)) for k in range(4)]
    BR=(.015,.13,.50); [K(f,'catv',u0,u1,-.24,-.18,z,z+.06,BR) for u0,u1 in ((0,W*.12),(W*.34,W*.62)) for z in (.5,1.3)]; [K(f,'catv',u,u+.05,-.24,-.18,.4,1.5,BR) for u0,u1 in ((0,W*.12),(W*.34,W*.62)) for u in np.arange(u0,u1,.2)]; [K(f,'putih',u0,u1,-.35,-.1,0,.4) for u0,u1 in ((0,W*.12),(W*.34,W*.62))]; [K(f,'catv',u-.3,u+.3,-.5,.1,0,2.1,BR) for u in (W*.13,W*.33)]
    u=W*.70; K(f,'putih',u-.5,u+.5,-.6,-.1,0,8.5); K(f,'catv',u+.5,u+.62,-.6,-.1,0,8.5,(.80,.50,.02)); K(f,'catv',u-.62,u-.5,-.6,-.1,0,7.6,BR); g2=Muka(b,*f.P(u,-.05,0)[:2],0); [tulis(ch,'biru',f,u-.2,6.3-i*.42,.26,-.1,.08,'s') for i,ch in enumerate('bankaltimtara')]; datar(b,'aspal' if 'aspal' in MT else 'betonk',[f.P(W*.14,1,0)[:2],f.P(W*.32,1,0)[:2],f.P(W*.32,-D,0)[:2],f.P(W*.14,-D,0)[:2]],.08)
def b_hijau4(f,W,D):      # ruko hijau muda 4 lantai, balkon putih
    C=(.42,.62,.50); rk(f,W,D,[(0,W/2,'motor',PT_),(W/2,W,'motor',PT_)],2,(),6.9,PT_); blk(f,0,W,-D,.9,6.9,14.2,C); K(f,'gelapm',.4,W*.47,0,.03,4.2,6.0); K(f,'gelapm',W*.53,W-.4,0,.03,4.2,6.0); balkon(f,0,W,3.5,1.2,gaya=1)
    [jendela(f,u,z,1.2,1.4,2,.9,(.10,.06,.05)) for u in (W*.27,W*.73) for z in (7.8,11.2)]; K(f,'putih',0,W,.9,1.05,10.3,10.45); [gmuka(geser_f(f,0,.9),k*W/2,(k+1)*W/2,14.2,1.2,3,.1,(.5,.64,.54),C,'seng_r','catputih',.3) for k in (0,1)]; gerobak(f,1.2,5.2,(.74,.76,.76))
def b_biru3(f,W,D):      # toko biru muda: jendela lengkung, balkon krem, umbul merah putih, Honda & GT Radial
    C=(.46,.60,.62); CR=(.72,.66,.50); petak(f,[(0,W*.6,'motor',(.66,.40,.32)),(W*.6,W,'motor',(.66,.40,.32))],D); blk(f,0,W,-D,0,3.25,12.6,C); K(f,'tembok',-.3,W+.3,0,1.4,7.0,7.5,CR); [K(f,'catv',u-.14,u+.14,0,.16,3.3,12.6,CR) for u in (.14,W/3,W*2/3,W-.14)]
    for z,r in ((4.9,.42),(8.5,.36)):
        for u in [W*q/24 for q in (2,4,6,10,14,18,20,22)]: P=[(u-r,z-.7),(u+r,z-.7)]+[(u+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(0,math.pi,9)]; f.poli('kacag',P,.03); f.bingkai('catputih',P,[(u+(a-u)*1.25,z-.1+(c-z+.1)*1.14) for a,c in P],0,.08)
    K(f,'kayutua',W*.47,W*.53,0,.06,7.5,9.4); [jendela(f,u,10.3,1.1,1.3,2,0,(.10,.06,.05)) for u in (W/6,W/2,W*5/6)]; [gmuka(f,k*W/3,(k+1)*W/3,12.6,1.1,3,.1,CR,C,'seng_r','catputih',.4) for k in range(3)]; kanopi(f,0,W,3.7,3.4,(.28,.29,.29),turun=.35); nama(f,'honda',W*.28,W*.5,4.45,3.5,1.2); tiang_papan(f,-.5,4.5,'gt',4.6,6.2,'merahb',1.25)
def pagar_teralis(f,W,tb): K(f,'tembok',0,W,-.3,-.1,0,1.75,tb); K(f,'tembok',0,W,-.34,-.06,1.75,1.9,tuple(v*.55 for v in tb))
GN=lambda f,n,w,cs,ca:[(gmuka(geser_f(f,0,1.2),k*w,(k+1)*w,6.75,1.5,4,.25,ca,cs[k%len(cs)],'genteng','kayup',.35),[f.bingkai('putih',[((k+.5)*w+(q-1)*.62+.15*math.cos(e),7.35+(.28 if q==1 else 0)+.15*math.sin(e)) for e in np.linspace(0,6.28,13)[:-1]],[((k+.5)*w+(q-1)*.62+.21*math.cos(e),7.35+(.28 if q==1 else 0)+.21*math.sin(e)) for e in np.linspace(0,6.28,13)[:-1]],1.2,1.25) for q in range(3)]) for k in range(n)]
# ---------------- daftar bangunan tiap deretan
def _gado(f,W,D): rk(f,W,D,[(0,W,'makan',(.74,.62,.46))],2,[(W*.3,1.1,1.3,2),(W*.7,1.1,1.3,2)],6.7,(.74,.62,.46),(AB,'seng_r',2.0),[(0,W,1.2,0)]); nama(f,'gado',W/2,W-.3,3.0,2.08,1.15,False); atapg(f,W,D,6.7,1.5,1.,ABG,'genteng'); etalase(f,.5,W*.6,2.9)
def _rkb(nm,tm,c,win,ca=ABG,kan=(KRT,'seng_r',1.9),bal=None,et=False,hs=1.0,gab=True,nw=None):      # petak ruko dua lantai bergunungan kecil
    def g(f,W,D):
        rk(f,W,D,[(0,W,tm,c)],2,[(W*q,1.15,1.35,3 if k else 2,4.25,win) for k,q in enumerate((.28,.72))],6.5,c,kan,[(0,W,1.1,0)] if bal is None else bal); atapg(f,W,D,6.5,1.7,.95,ca,'genteng'); nm and nama(f,nm,W/2,nw or W-.2,2.98,kan[2]+.08,hs*W/4 if W>3.5 else 1.,False)
        gab and gmuka(geser_f(f,0,-.2),W*.25,W*.75,7.0,1.25,2.6,.3,ca,c,'genteng','kayup',.5); et and etalase(f,.3,W-.5,2.7); parabola(*f.P(W*.8,.7,0)[:2],4.5,RT.uniform(3,5)) if not et else None
    return g
def _pacif(f,W,D): rk(f,W,D,[(0,W,'cat',(.74,.62,.46))],2,[(W*.35,1.5,1.2,3,4.5,(.05,.28,.25)),(W*.78,.9,1.2,2,4.5,(.05,.28,.25))],6.6,(.74,.62,.46),None,[(0,W,1.4,0)]); blk(f,-.05,W+.05,-D,1.5,6.6,7.9,AB); nama(f,'pacifics',W/2,W*.95,7.95,1.56); K(f,'catv',.1,W-.1,1.36,1.42,3.55,4.5,(.62,.62,.60))
def _sumber(f,W,D): rk(f,W,D,[(0,W,'sembako',(.72,.68,.58))],2,[(W*.3,1.2,1.5,3),(W*.72,1.1,1.5,2)],6.7,(.72,.68,.58),(MR,'seng_r',2.2)); blk(f,-.1,W+.3,-D,1.2,6.7,7.9,AB); nama(f,'sumber',W/2,W-.1,4.55,.16,1.15); barang(f,.3,W-.3,.5,1.0,.15,1.0,PAL['sembako'],(.2,.4))
def _bahrian(f,W,D): rk(f,W,D,[(0,W,'elektronik',(.56,.46,.42))],2,[(W*.5,1.6,1.7,4,4.1,(.10,.05,.04))],6.2,(.56,.46,.42),((.42,.09,.06),'genteng',1.7)); gmuka(f,0,W,6.2,2.0,D,.7,(.22,.12,.09),(.60,.50,.45),'genteng','kayup',1.5); nama(f,'bahrian',W/2,W-.3,2.98,1.78,.9,False); barang(f,.1,1.1,.3,.9,.15,1.2,PAL['elektronik'],(.4,.6))
def _tsa(f,W,D): C=(.78,.58,.05); rk(f,W,D,[(0,W,'kain',C)],2,[(W*.28,1.4,1.7,2,4.1,(.84,.80,.55)),(W*.74,1.4,1.7,2,4.1,(.84,.80,.55))],6.6,C,((.07,.055,.05),'genteng',1.7)); gmuka(f,0,W,6.6,2.7,D,.8,(.25,.14,.09),C,'genteng','kayup',1.9); tulis('TSA','putihj',f,W*.33,3.45,.72,1.75,.2,'s'); tulis('OFFICIAL STORE','putihj',f,W*.33,3.08,.22,1.75,.14,'s')
def _hijau(f,W,D): C=(.30,.52,.18); rk(f,W,D,[(0,W,'sembako',(.78,.60,.10))],2,(),6.9,C,((.03,.09,.24),'genteng',1.8),[(0,W,1.2,0)]); K(f,'gelapm',.5,W-.5,.03,.06,4.5,6.2); [K(f,'catv',u-.12,u+.12,0,1.1,4.4,6.9,C) for u in (.2,W/2,W-.2)]; gmuka(f,0,W,6.9,2.5,D,.9,(.14,.22,.10),C,'genteng','hijaum',1.9)
def _pasar(f,W,D): [warung(geser_f(f,k*W/3,0),W/3-.15,D,('sembako','kain','makan')[k],(.30,.24,.18),((.34,.13,.07),(.45,.45,.44),(.36,.15,.09))[k],None,2.4,H=3.0) for k in range(3)]; [(K(f,'kayup',u,u+2.6,2.6,3.7,.55,.62),barang(f,u+.1,u+2.5,2.7,3.6,.62,.3,((.7,.1,.05),(.1,.45,.1),(.8,.6,.1),(.75,.35,.08)),(.25,.4))) for u in np.arange(.4,W-2.6,3.2)]
def _lapak(f,W,D): [(kanopi(f,k*W/2,(k+1)*W/2-.2,2.9,3.4,((.50,.50,.49),(.38,.17,.11))[k],turun=.3),K(f,'kayup',k*W/2+.4,(k+1)*W/2-.6,1.2,2.2,.75,.8),K(f,'biru',k*W/2+.4,(k+1)*W/2-.6,2.3,2.65,.45,.5),barang(f,k*W/2+.5,(k+1)*W/2-.8,1.4,2.,.8,.35,PAL['makan'],(.12,.25)),ruang(f,k*W/2+.2,(k+1)*W/2-.4,2.5,.5,'sembako',.1)) for k in (0,1)]; blk(f,0,W,-3,0,0,2.95,(.36,.32,.28))
def _tiga(f,W,D):
    w=W/5; cs=((.70,.34,.27),(.66,.62,.50),(.55,.47,.24),(.66,.66,.62),(.36,.58,.48)); rk(f,W,D,[(k*w,(k+1)*w,('makan','makan','sembako','cat','cat')[k],cs[k]) for k in range(5)],2,[((k+q)*w,1.3,1.4,3,4.2,(.25,.17,.12)) for k in range(5) for q in (.28,.74)],6.5,(.7,.66,.58),(KRT,'seng_r',2.1),[(0,W,1.4,0)]); atapg(f,W,D,6.5,2.0,1.5,ABG,'genteng'); GN(f,5,w,((.62,.62,.52),(.62,.62,.52),(.62,.62,.52),(.62,.62,.52),(.36,.58,.48)),ABG)
    nama(f,'bakwan',w*.55,w*1.05,3.0,2.2,1.05,False); etalase(f,.6,w*.9,3.0); etalase(f,w*1.15,w*1.9,2.9); nama(f,'tiga',w*4.3,3.6,6.1,1.5); [tandon(*f.P(w*3.3+k*.95,.75,0)[:2],2.3,'terakota') if False else b.cyl('terakota',*f.P(w*3.4+k*1.0,.8,0)[:2],.42,.30,4.5,5.1,14) for k in range(3)]; tiang_papan(f,W+.9,1.6,'nippon',4.2,7.4,'hitamk',1.7)
PW=(.46,.60,.67)
ISI=[[(0,3.4,b_gudang),(4.6,11,lambda f,W,D:rumah_pagar(f,W,D,(.72,.63,.30),(.20,.075,.055),(.30,.13,.09))),(11.3,15.4,lambda f,W,D:warung(f,W,6,'makan',(.50,.10,.08),(.24,.25,.27),'garuda',2.6)),(15.6,22.2,lambda f,W,D:(warung(f,W,6,'makan',(.36,.10,.08),(.55,.55,.53),'gfc',2.7,6.2),etalase(f,1,3.,3.))),(22.5,28.2,lambda f,W,D:warung(f,W,7,'sembako',(.34,.20,.11),(.30,.12,.09),None,1.6)),(28.4,34,lambda f,W,D:warung(f,W,7,'sembako',(.28,.17,.11),(.42,.33,.28),None,2.2)),(34.4,52,b_wisma),(52.3,58,lambda f,W,D:(warung(f,W,7,'makan',PT_,(.38,.12,.09),None,2.8),mejakursi(f,1.5,1.4),mejakursi(f,4,1.4)))],
 [(0,15.3,b_kelurahan),(16,32.4,lambda f,W,D:rumah_pagar(f,W,D,(.62,.66,.66),(.22,.09,.06),PW)),(32.9,42,b_edamm),(42.8,66.3,lambda f,W,D:rumah_kayu(f,W,D,(.80,.72,.34)))],
 [(.3,25.8,_tiga),(30,77.8,b_bapenda)],
 [(0,3.28,_rkb(None,'sembako',PT_,(.5,.4,.2),KRT,et=False)),(3.3,8.18,_rkb('mama','makan',PT_,(.50,.40,.20),KRT,et=True)),(8.2,12.68,_rkb('bangkalan','makan',(.76,.66,.42),(.4,.3,.2),KRT)),(12.7,18.08,b_toxic),(18.1,23.08,_rkb('bintang','kosmetik',(.74,.60,.44),(.80,.82,.84),ABG,((.45,.12,.16),'seng_r',1.8),gab=False)),(23.1,27.48,_gado),(27.5,33.08,_rkb('unisel','elektronik',(.72,.66,.54),(.16,.06,.04))),(33.1,37.88,_rkb('ipau','kain',(.70,.64,.54),(.16,.06,.04))),(37.9,43.08,_pacif),(43.1,48.2,_sumber),(48.6,61,_pasar)],
 [(2.6,7,_bahrian),(7.1,12.2,_tsa),(12.3,18.4,_hijau)],
 [(0,7,_lapak),(7.3,19.4,b_pacific),(19.6,23,b_catur)],
 [(.5,13.6,b_mariola),(15,28.2,b_media),(30,43,b_lengkung),(43.8,51.4,lambda f,W,D:(_lapak(geser_f(f,0,2.5),W,D),None))],
 [(11.5,31.5,b_rumahijau),(33,46.4,b_ramedho),(48,56.4,b_notaris),(57,63.8,lambda f,W,D:(warung(f,W,9,'makan',(.62,.30,.27),AB,'mbaus',3.0,6.3),[mejakursi(f,u,1.5) for u in (1.5,4.2)])),(64.4,84.6,b_puskesmas)],
 [(1.5,26.8,b_krem3),(29,52,b_welly),(58,77.5,b_wonogiri),(79,105.4,b_bank)],
 [(-1.5,4.8,lambda f,W,D:warung(f,W,7,'makan',(.05,.18,.32),(.36,.13,.10),'enis',2.3)),(5,10.1,lambda f,W,D:warung(f,W,7,'elektronik',(.30,.55,.56),(.10,.17,.24),'jastip',1.8,4.,H=3.1,gm='b')),(10.4,15,lambda f,W,D:warung(f,W,7,'kain',(.12,.34,.44),(.22,.085,.075),'pijat',2.0,3.4,gm=True)),(15.2,20.2,lambda f,W,D:warung(f,W,7,'sembako',(.34,.28,.22),(.25,.24,.23),'surya',2.2)),(20.5,25,lambda f,W,D:(warung(f,W,7,'makan',(.24,.20,.13),(.30,.12,.07),None,2.4,gm='h'),etalase(f,.6,2.9,1.6))),(25.2,30,lambda f,W,D:warung(f,W,7,'elektronik',(.34,.30,.26),(.40,.15,.07),'radi',2.2)),(30.2,33.6,lambda f,W,D:warung(f,W,7,'elektronik',(.50,.48,.44),(.34,.08,.08),'pulsa',2.4)),(33.8,41,lambda f,W,D:warung(f,W,7,'sembako',(.50,.48,.44),(.42,.10,.12),'tri',2.4,6.6)),(42,49.2,lambda f,W,D:b_hijau4(geser_f(f,0,-5.5),W,D-6)),(50.5,64,lambda f,W,D:b_biru3(geser_f(f,0,-5.5),W,D-6))]]
for (P0,P1,D,_),L_ in zip(tata.DERET,ISI):
    P0,P1=np.array(P0,float),np.array(P1,float); t=(P1-P0)/np.linalg.norm(P1-P0); n=np.array((t[1],-t[0])); a=math.atan2(t[1],t[0]); datar(b,'betonk',[tuple(P0+n*3.2),tuple(P1+n*3.2),tuple(P1-n*7),tuple(P0-n*7)],.066,a,tuple(P0)); DRT.append((P0,t,n,a))
    for q0,q1,fn in L_: fn(Muka(b,*(P0+t*q0),a),q1-q0,D)
f=Muka(b,*DRT[7][0],DRT[7][3]); pagar_teralis(f,11.5,(.36,.66,.34))
b.build('deret_bangunan',True,('galv','hitamk'))
b=Batch(); AK[0]=b; [bendera(b,*c,5.5,RK.uniform(.2,.9)) for c,t in jejer([(-497,-48.2),(-438.5,-23.3)],9.)]; [bendera(b,*c,5.5,RK.uniform(.2,.9)) for c,t in jejer([(-380,-82),(-363.5,-148)],11.)]; b.build('bendera')
# kendaraan parkir: (deret, q, jarak dari muka, tegak?) ; motor berkelompok
for i,q,d,tg in ((0,37,3.9,1),(0,43.5,3.9,1),(0,50,3.9,1),(1,7,-4.2,0),(1,27,4.6,0),(1,46.5,4.2,1),(1,49.5,4.2,1),(1,55.5,4.2,1),(1,61,4.2,1),(2,19,4.9,0),(2,33,-3.4,1),(2,36,-3.4,1),(2,39,-3.4,1),(2,46,-3,1),(2,49,-3,1),(2,66,-3,1),(3,16,5.2,0),(5,10,5.2,0),(6,18,4.6,1),(6,24.5,4.6,1),(6,32,1.5,1),(6,34.8,1.5,1),(6,37.6,1.5,1),(6,40.4,1.5,1),(8,14,4.2,0),(8,62,4.9,0),(9,60,-2,1)): P0,t,n,a=DRT[i]; put_car(*(P0+t*q+n*d),a+(math.pi/2 if tg else 0),.08)
k=0
for i,q,m_,d in ((0,13,2,3.6),(0,18,3,3.9),(0,31,3,3.),(0,54,2,3.9),(1,36,3,3.9),(1,52,3,3.9),(2,3,3,4.1),(2,11,3,3.9),(3,5,2,3.9),(3,10,3,3.),(3,15,2,2.9),(3,20,3,2.9),(3,30,4,3.),(3,36,2,3.),(3,46,3,3.4),(4,5,2,2.9),(4,15,3,2.9),(6,3,4,3.6),(6,9,3,3.6),(7,39,3,3.4),(7,59,3,4.1),(7,72,3,-2.5),(8,31,4,3.),(8,37,4,3.),(8,46,4,3.),(8,68,3,3.2),(8,82,2,2.),(9,1,2,3.6),(9,12,2,3.3),(9,17,2,3.4),(9,28,2,3.4),(9,37,4,3.7)):
    P0,t,n,a=DRT[i]
    for e in range(m_): motor(JM[k%7][0],*(P0+t*(q+e*.95)+n*d),.08,a+math.pi/2+RK.uniform(-.15,.15),JM[k%7][1]); k+=1
# penjual & pembeli di depan toko (muka menghadap jalan / toko)
for k,(i,q,d) in enumerate(((0,14,1.6),(0,18.5,1.9),(0,30,1.2),(1,37,1.5),(2,2.5,1.8),(2,22,1.5),(3,5,1.5),(3,9.5,2.2),(3,20,1.0),(3,25,1.6),(3,30,1.5),(3,45,1.6),(4,9,1.0),(5,12,1.6),(6,22,2.),(7,40,1.2),(7,60,1.4),(8,38,1.1),(8,47,1.1),(8,74,1.4),(9,1,1.2),(9,17,1.4),(9,36,1.4))):
    P0,t,n,a=DRT[i]; nm=('jual1','tamu1','jual2','tamu3','ngopi1','tamu2')[k%6]; orang(nm,*(P0+t*q+n*d),.14,a+(0 if k%2 else math.pi)+RK.uniform(-.5,.5),'bicara')
# CEK=1: hitung jarak kamera ke benda terdekat sepanjang jalur, tanpa render (hanya benda yang kotaknya dalam 2,5 m dari kamera)
if os.environ.get('CEK'):
    from jalur import kamera,LAMA; from mathutils import Vector as V_; bpy.context.view_layer.update(); dg_=bpy.context.evaluated_depsgraph_get(); OB=[]; KT=[]
    for i_ in dg_.object_instances:
        o=i_.object
        if o.type!='MESH' or o.hide_render: continue
        M_=i_.matrix_world.copy(); c=np.array([M_@V_(v) for v in o.bound_box]); KT.append((c.min(0),c.max(0))); OB.append((o.original,M_))
    KT=np.array(KT); nb=0
    for t_ in np.arange(0,LAMA+.01,.25):
        p=V_(kamera(t_)[0]); pn=np.array(p); hit=[]
        for k in np.where(((KT[:,0]-2.5<pn)&(KT[:,1]+2.5>pn)).all(1))[0]:
            o,M_=OB[k]; e=o.evaluated_get(dg_)
            if not len(e.data.polygons): continue
            ok,l,n_,_=e.closest_point_on_mesh(M_.inverted()@p)
            if ok:
                w_=M_@l; r=(w_-p).length
                if r<2.5: hit.append((r,o.name))
        if hit: nb+=1; r=min(hit); print('DEKAT',round(float(t_),2),[round(c,1) for c in p],'%.1f m'%r[0],r[1],flush=True)
    print('CEK selesai, titik dekat:',nb,'dari',len(OB),'benda',flush=True)
