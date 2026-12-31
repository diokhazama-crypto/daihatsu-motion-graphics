# detail bagian depan: halaman, parkiran, tenda, pagar, tiang logo, fasad, jalan. Tiap benda dibuat sendiri-sendiri.
DP=Batch(); zh=H0; sx,sy=3.35,6.75; ns=3; rd=np.random.default_rng(77)
MT.update(karet=mat('karet',(.03,.03,.033),.75), daur1=mat('daur1',(.03,.30,.10),.4), daur2=mat('daur2',(.75,.48,.02),.4), daur3=mat('daur3',(.55,.02,.03),.4), tembaga=mat('tembaga',(.55,.27,.12),.35,metal=.8), hijaur=mat('hijaur',(.02,.34,.14),.5), amber=mat('amber',(1,.45,.05),.3,ealways=.6), kacab=mat('kacab',(.75,.80,.83),.08,spec=1), xb=mat('xb',(1,1,1),.55,tex='pnj_xbanner'), krm=mat('krm',(.62,.52,.40),.8), jok=mat('jok',(.55,.02,.035),.45), tanahp=mat('tanahp',(.10,.06,.035),.95))
FTB=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf',check_existing=True)
def huruf(t,x,y,z,s,m,rz=0,rx=0,tebal=0,ax='CENTER'):
    q=bpy.data.curves.new('h','FONT'); q.body=t; q.font=FTB; q.size=s; q.align_x=ax; q.align_y='CENTER'; q.extrude=tebal; q.materials.append(MT[m]); o=bpy.data.objects.new('h',q); o.location=(x,y,z); o.rotation_euler=(rx,0,rz); COL.objects.link(o); return o
TG_=math.pi/2
def baut(b,x,y,z,r=.011,m='besi'): b.cyl(m,x,y,r,r,z,z+.012,6); b.cyl(m,x,y,r*1.9,r*1.9,z,z+.003,10)
def bautv(b,x,y,z,r=.010,m='besi'): cakram(b,m,x,y,z,r,.007,6)
# ---- parkiran depan: pembatas roda, nomor, panah, zebra landaian ----
for k in range(3):
    x=-5.2+k*2.95
    for s_ in (-.55,.55):
        xx=x+s_; DP.add('beton2',[(xx-.38,12.72,zh),(xx+.38,12.72,zh),(xx+.38,12.90,zh),(xx-.38,12.90,zh),(xx-.36,12.75,zh+.10),(xx+.36,12.75,zh+.10),(xx+.36,12.87,zh+.10),(xx-.36,12.87,zh+.10)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)])
        for i in range(3): DP.box('kuning',xx-.30+i*.24,xx-.18+i*.24,12.715,12.905,zh+.012,zh+.103)
        for i in (-.28,.28): baut(DP,xx+i,12.81,zh+.10)
    huruf(f'D{k+1}',x-1.05,8.45,zh+.006,.36,'kuning')
for k,x in enumerate((5.75,7.05,9.75,12.4,15.1)):          # garis petak parkir tamu
    if k in (1,2): DP.quad('kuning',(x-.045,7.0,zh+.004),(x+.045,7.0,zh+.004),(x+.045,12.0,zh+.004),(x-.045,12.0,zh+.004))
    if k>2: DP.quad('kuning',(x-.045,11.0,zh+.004),(x+.045,11.0,zh+.004),(x+.045,15.4,zh+.004),(x-.045,15.4,zh+.004))
for s_ in (-.60,.60):
    xx=8.4+s_; DP.box('karet',xx-.42,xx+.42,11.72,11.88,zh,zh+.095); [DP.box('kuning',xx-.42+i*.21,xx-.34+i*.21,11.715,11.885,zh+.01,zh+.097) for i in range(4)]
huruf('TAMU',8.4,7.35,zh+.006,.44,'kuning')
# kursi roda / prioritas & panah arah di landaian
rz=lambda y:.05+(zh-.05)*(y-3.85)/(YP-3.85)
def panah(x,y0,l,d=1):
    P=[(-.07,0),(.07,0),(.07,.62),(.24,.62),(0,1.),(-.24,.62),(-.07,.62)]; V=[(x+p[0],(y0+p[1]*l) if d>0 else (y0+l-p[1]*l),0) for p in P]; V=[(a,b_,rz(b_)+.008) for a,b_,_ in V]; DP.add('kuning',V,[(0,1,2,6),(3,4,5)] if d>0 else [(6,2,1,0),(5,4,3)])
panah(6.4,4.0,1.3); panah(11.2,4.0,1.3,-1)
ang_=math.atan2(zh-.05,YP-3.85); 
for tk,xk,mk in (('MASUK',6.4,'hijaur'),('KELUAR',11.2,'daur3')):               # tulisan putih besar di atas kotak cat
    y0,y1=5.42,6.20; DP.quad(mk,(xk-1.02,y0,rz(y0)+.006),(xk+1.02,y0,rz(y0)+.006),(xk+1.02,y1,rz(y1)+.006),(xk-1.02,y1,rz(y1)+.006)); o_=huruf(tk,xk,5.81,rz(5.81)+.011,.44,'putihcat',0,ang_); o_.scale=(1.0,1.45,1)
for i in range(26): x=4.05+i*.36; DP.add('kuning' if i%2 else 'karet',[(x,YP+.02,zh),(x+.36,YP+.02,zh),(x+.36,YP+.32,zh),(x,YP+.32,zh),(x+.0,YP+.10,zh+.045),(x+.36,YP+.10,zh+.045),(x+.36,YP+.24,zh+.045),(x,YP+.24,zh+.045)],[(0,1,5,4),(4,5,6,7),(7,6,2,3),(1,2,6,5),(3,0,4,7)])     # polisi tidur karet
for x in (4.02,13.38):                                                      # tepi landaian bercat
    for i in range(6): y=3.86+i*.407; DP.box('kuning' if i%2 else 'hitamk2',x-.07,x+.07,y,y+.407,-.05,rz(y+.2)+.075)
# saluran air berkisi di depan fasad + di kaki landaian
def kisi_air(x0,x1,y):
    DP.box('hitamk2',x0,x1,y-.15,y+.15,zh+.001,zh+.003); DP.box('besi',x0,x1,y-.17,y-.145,zh,zh+.010); DP.box('besi',x0,x1,y+.145,y+.17,zh,zh+.010); [DP.box('besi',x-.009,x+.009,y-.15,y+.15,zh,zh+.009) for x in np.arange(x0+.03,x1,.055)]; [DP.box('besi',x-.014,x+.014,y-.17,y+.17,zh,zh+.011) for x in np.arange(x0,x1+.01,1.0)]
kisi_air(XL+.5,LA-.5,YF-.30); kisi_air(LB+.45,XR-.7,YF-.30)
for x,y in ((-8.7,7.6),(4.9,9.3)):                                           # tutup kontrol
    DP.cyl('besi',x,y,.31,.31,zh,zh+.008,28); DP.cyl('hitamk2',x,y,.275,.275,zh+.008,zh+.0095,28); [DP.box('besi',x-.22+i*.11,x-.17+i*.11,y-.13+.02*(i%2),y+.13-.02*(i%2),zh+.0095,zh+.013) for i in range(5)]
# kerucut lalu lintas, masing-masing miring sedikit beda
KR=Batch(); KR.box('karet',-.19,.19,-.19,.19,0,.03); KR.cyl('oranye',0,0,.135,.030,.03,.70,22)
for a_,b_ in ((.26,.36),(.46,.54)): KR.cyl('putihcat',0,0,.136-.105*(a_-.03)/.67+.002,.136-.105*(b_-.03)/.67+.002,a_,b_,22)
KR=KR.build('kerucut',False,('oranye','putihcat'))
for x,y,a in ((4.75,6.95,.3),(5.0,8.1,1.2),(-7.05,7.3,.1)): inst(KR,(x,y,zh),a)
# ---- tanaman pot, bangku, tempat sampah, kipas air ----
def pot(x,y,r,h,m,k,s,tipe=0):
    DP.cyl(m,x,y,r*.72,r,zh,zh+h,28); DP.cyl(m,x,y,r*1.07,r*1.07,zh+h-.05,zh+h,28); DP.cyl('tanahp',x,y,r*.94,r*.94,zh+h,zh+h+.004,24); DP.cyl('hitamk2',x,y,r*.95,r*.95,zh,zh+.018,24)
    if tipe==0: inst(PD[k],(x,y,zh+h-.05),x*3,s)
    elif tipe==1: inst(PISANG[k],(x,y,zh+h-.02),x*2,s)
def lidah(x,y,z,n,h,sd):          # lidah mertua
    g=np.random.default_rng(sd)
    for i in range(n):
        a=g.uniform(0,6.28); q=g.uniform(.01,.09); l=h*g.uniform(.6,1.1); w=.028; p=np.array([x+q*math.cos(a),y+q*math.sin(a),z]); s_=np.array([-math.sin(a+.4),math.cos(a+.4),0])*w; m_=np.array([math.cos(a),math.sin(a),0])*l*.16
        for (v0,k0),(v1,k1),c in (((0,.7),(.4,1),(.05,.17,.05)),((.4,1),(.75,.8),(.09,.25,.07)),((.75,.8),(1,.05),(.05,.18,.05))):
            A=p+m_*v0*v0+np.array([0,0,l*v0]); B_=p+m_*v1*v1+np.array([0,0,l*v1]); DP.add('leaf',[tuple(A-s_*k0),tuple(A+s_*k0),tuple(B_+s_*k1),tuple(B_-s_*k1)],[(0,1,2,3)],None,c)
            for sg in (-1,1): DP.add('leaf',[tuple(A+s_*k0*sg*.78+m_*.004),tuple(A+s_*k0*sg),tuple(B_+s_*k1*sg),tuple(B_+s_*k1*sg*.78+m_*.004)],[(0,1,2,3)],None,(.42,.46,.12))
for x,y,r,h,m,n_,l_,sd in ((-11.35,YG-1.05,.20,.34,'cat',13,.62,1),(-6.9,YG-.95,.17,.38,'hitamk2',11,.55,2),(-2.15,YG-1.02,.21,.30,'cat',15,.70,3)): pot(x,y,r,h,m,0,0,2); lidah(x,y,zh+h,n_,l_,sd)
pot(6.85,YG-1.55,.24,.40,'beton2',1,.62); pot(10.55,YG-1.5,.26,.36,'marun',2,.70); pot(12.65,YF-.75,.22,.44,'cat',0,.58); pot(.95,YF-.62,.23,.42,'beton2',2,.56); pot(5.75,YF-.62,.20,.46,'cat',0,.50)
bx,by=13.95,YG-.42                                                          # bangku tunggu besi
for z,y0 in ((zh+.42,by-.36),): [DP.box('kayutua',bx-.75,bx+.75,y0+i*.085,y0+i*.085+.07,z,z+.022) for i in range(5)]
[DP.box('kayutua',bx-.75,bx+.75,by+.10,by+.125,zh+.56+i*.11,zh+.63+i*.11) for i in range(3)]
for s_ in (-.62,.62): [cap(DP,'besi',a,b_,.016,.016,8) for a,b_ in (((bx+s_,by-.34,zh),(bx+s_,by-.34,zh+.42)),((bx+s_,by+.08,zh),(bx+s_,by+.14,zh+.88)),((bx+s_,by-.34,zh+.41),(bx+s_,by+.09,zh+.41)),((bx+s_,by-.34,zh+.42),(bx+s_,by-.30,zh+.62)),((bx+s_,by-.30,zh+.62),(bx+s_,by+.10,zh+.60)))]
for i,(m,t) in enumerate((('daur1','ORGANIK'),('daur2','ANORGANIK'),('daur3','B3'))):      # tempat sampah pilah
    x=-1.12+i*.46; y=YG-.30; DP.add(m,[(x-.15,y-.14,zh+.06),(x+.15,y-.14,zh+.06),(x+.15,y+.14,zh+.06),(x-.15,y+.14,zh+.06),(x-.19,y-.18,zh+.62),(x+.19,y-.18,zh+.62),(x+.19,y+.18,zh+.62),(x-.19,y+.18,zh+.62)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0)]); DP.box(m,x-.205,x+.205,y-.195,y+.195,zh+.62,zh+.665); DP.box(m,x-.15,x+.15,y-.14,y+.14,zh+.665,zh+.70); DP.box('hitamk2',x-.10,x+.10,y-.197,y-.193,zh+.50,zh+.58); huruf(t,x,y-.172,zh+.40,.045,'putihcat',0,TG_); [cap(DP,'karet',(x+s_*.13,y-.03,zh+.05),(x+s_*.13,y+.03,zh+.05),.05,.05,12) for s_ in (-1,1)]
# keran cuci + selang tergulung, APAR, kotak panel, meter listrik
kx=-1.62+.25; DP.box('beton2',5.62,6.18,YG-.42,YG-.02,zh,zh+.16); cap(DP,'logam',(5.9,YG-.02,zh+.75),(5.9,YG-.14,zh+.75),.014,.014,8); cap(DP,'logam',(5.9,YG-.14,zh+.75),(5.9,YG-.16,zh+.68),.012,.012,8); DP.box('daur3',5.875,5.925,YG-.13,YG-.10,zh+.775,zh+.785)
cx,cz_=6.08,zh+1.15; [cap(DP,'hijaur',(cx+q*math.cos(a),YG-.05-.02*(i%3),cz_+q*math.sin(a)),(cx+q*math.cos(a+.35),YG-.05-.02*(i%3),cz_+q*math.sin(a+.35)),.011,.011,6) for i in range(4) for q in (.14+.012*i,) for a in np.arange(0,6.28,.35)]; cap(DP,'besi',(cx,YG,cz_+.12),(cx,YG-.12,cz_+.13),.014,.014,8)
DP.box('abu',11.05,11.42,YG-.16,YG,zh+1.25,zh+1.80); DP.box('kacab',11.12,11.35,YG-.166,YG-.16,zh+1.47,zh+1.72); DP.box('putihcat',11.15,11.32,YG-.168,YG-.166,zh+1.55,zh+1.60); cap(DP,'pvc',(11.23,YG-.03,zh+1.80),(11.23,YG-.03,ZK),.013,.013,8); cap(DP,'pvc',(11.23,YG-.03,zh+.2),(11.23,YG-.03,zh+1.25),.013,.013,8)
cap(DP,'lis',(-1.30,YG-.09,zh+1.0),(-1.30,YG-.09,zh+1.38),.062,.062,18); DP.cyl('hitamk2',-1.30,YG-.09,.02,.02,zh+1.42,zh+1.50,10); DP.box('besi',-1.36,-1.24,YG-.12,YG-.06,zh+1.49,zh+1.505); cap(DP,'hitamk2',(-1.25,YG-.09,zh+1.45),(-1.215,YG-.10,zh+1.12),.009,.012,8); DP.box('daur3',-1.42,-1.18,YG-.012,YG-.004,zh+1.62,zh+1.86); huruf('APAR',-1.30,YG-.014,zh+1.74,.072,'putihcat',0,TG_)
# lampu dinding, CCTV, rambu, jam buka di kaca, stiker pintu
for x in (6.25,10.98,12.62): DP.box('hitamk2',x-.05,x+.05,YG-.05,YG,zh+2.02,zh+2.30); cap(DP,'lampud',(x,YG-.10,zh+2.07),(x,YG-.10,zh+2.25),.038,.038,14); DP.box('hitamk2',x-.055,x+.055,YG-.155,YG,zh+2.29,zh+2.31); DP.box('hitamk2',x-.055,x+.055,YG-.155,YG,zh+2.01,zh+2.03)
for x,y,z,a in ((-11.7,YF-.02,4.15,-.6),(-1.85,YF-.02,4.12,.5),(5.65,YF-.02,4.15,.35),(15.7,YF-.02,4.10,-.5)):
    DP.cyl('putihcat',x,y-.14,.052,.052,z,z+.05,18); cap(DP,'putihcat',(x,y,z+.03),(x,y-.14,z+.03),.02,.02,8); p=(x+.17*math.sin(a),y-.14-.17*math.cos(a),z-.05); cap(DP,'putihcat',(x,y-.14,z-.02),p,.036,.036,14); cap(DP,'hitamk2',p,(p[0]+.02*math.sin(a),p[1]-.02*math.cos(a),p[2]-.004),.030,.027,14)
def rambu(x,y,z,w,h,m,t,s=.06,dy=-1): DP.box(m,x-w/2,x+w/2,y-.012,y,z-h/2,z+h/2); DP.box('putihcat',x-w/2+.012,x+w/2-.012,y-.0135,y-.012,z-h/2+.012,z-h/2+.018); huruf(t,x,y-.0145,z+.01,s,'putihcat',0,TG_)
rambu(.45,YG-.0+0,zh+.62,.01,.01,'cat',''); rambu(-1.02+.0,YG-.0,zh+1.78,.34,.20,'hijaur','TITIK\nKUMPUL',.048); rambu(12.35,YG-.005,zh+1.72,.36,.20,'biru','KASIR &\nKANTOR',.046)
huruf('BUKA',-5.86,YG-.012,zh+1.72,.13,'putihcat',0,TG_); huruf('SENIN - SABTU  08.00 - 16.00',-5.86,YG-.012,zh+1.56,.040,'putihcat',0,TG_); 
for tk,k_,lx in (('DORONG',0,.55),('TARIK',1,-.55)):        # tulisan & garis pengaman menempel di daun pintu, ikut terbuka
    o_=huruf(tk,lx,-.012,1.22,.045,'putihcat',0,TG_); o_.parent=DAUN[k_][0]; gp=Batch(); [gp.box('kacab',x-.045,x+.045,-.006,-.004,1.42,1.445) for x in ([.18,.36,.54,.72,.90] if k_==0 else [-.18,-.36,-.54,-.72,-.90])]; o_=gp.build('garispintu',True); o_.parent=DAUN[k_][0]
for x0,x1 in ((-11.35,-7.45),(-6.35,-2.05)): [DP.box('kacab',x-.045,x+.045,YG-.006,YG-.004,zh+1.42,zh+1.445) for x in np.arange(x0+.1,x1,.18) if not -5.36<x<-3.04]      # garis pengaman kaca (bukaan pintu dikosongkan)
# talang, klem pipa, pipa AC, ambang parapet, kabel
for x in (-1.6,.9):
    for z in (F1+.6,F1+2.0,F1+3.4,F1+4.8): DP.box('alum',x-.075,x+.075,YF-.075,YF,z,z+.035); [bautv(DP,x+s_*.066,YF-.078,z+.018,.007) for s_ in (-1,1)]
    cap(DP,'cat',(x,YF-.06,F1+.02),(x,YF-.16,F1-.22),.05,.05,10)
for x,z in ((-10.25,4.45),(-3.88,4.62),(2.3,5.0)): cap(DP,'putihcat',(x+.34,YF-.05,z+.12),(x+.34,YF-.05,z-.35),.018,.018,8); cap(DP,'tembaga',(x+.40,YF-.22,z+.18),(x+.40,YF-.03,z+.20),.010,.010,8); cap(DP,'karet',(x-.38,YF-.12,z),(x-.36,YF-.10,z-.30),.008,.008,6); DP.box('kuning',x+.20,x+.33,YF-.426,YF-.42,z+.44,z+.52); huruf('DAIKIN' if 0 else 'AC',x+.26,YF-.4275,z+.48,.05,'hitamk2',0,TG_)
for x in np.arange(XL+.9,XR-.6,2.6): DP.box('cat',x-.05,x+.05,YF-.13,YF-.09,HT+.05,HT+.12)
# bingkai papan besar: baut & sambungan kotak lampu
for x in np.linspace(-9.6,-4.5,8): bautv(DP,x,YF-.232,7.285,.012); bautv(DP,x,YF-.232,5.015,.012)
# ---- tenda: tali & pemberat, ratchet, pelat kaki berbaut, lampu, meja promo ----
for x in np.linspace(tx0,tx1,ns+1):
    for y in (ty0+.05,ty1-.05):
        for a in (-.08,.08):
            for b_ in (-.08,.08): baut(DP,x+a,y+b_,zh+.03,.009)
        DP.box('alum',x-.045,x+.045,y-.045,y+.045,ZE-.62,ZE-.57)
for x,y,sx_,sy_ in ((tx0,ty0+.05,-1,-1),(tx0,ty1-.05,-1,1),(tx1,ty1-.05,1,1)):
    q=(x+sx_*.55,y+sy_*.45*(1 if y>10 else .8)); DP.box('beton2',q[0]-.17,q[0]+.17,q[1]-.17,q[1]+.17,zh,zh+.26); cap(DP,'besi',(q[0]-.05,q[1],zh+.25),(q[0]+.05,q[1],zh+.33),.010,.010,8); cap(DP,'kuning',(x,y,ZE-.1),(q[0],q[1],zh+.31),.009,.009,6); m_=(x*.35+q[0]*.65,y*.35+q[1]*.65,(ZE-.1)*.35+(zh+.31)*.65); cap(DP,'alum',(m_[0]-.02,m_[1],m_[2]-.05),(m_[0]+.02,m_[1],m_[2]+.05),.022,.022,8)
for k,x in enumerate((-5.1,-1.9,1.3)):
    zc=ZE+.62; cap(DP,'besi',(x-.55,10.55,zc+.35),(x-.55,10.55,zc+.05),.004,.004,5); cap(DP,'besi',(x+.55,10.55,zc+.35),(x+.55,10.55,zc+.05),.004,.004,5); DP.box('putihcat',x-.62,x+.62,10.50,10.60,zc,zc+.05); DP.box('lampud',x-.60,x+.60,10.51,10.59,zc-.012,zc)
mx_,my_=2.25,9.35                                                           # meja promo berkain merah + brosur + kursi
DP.box('putihcat',mx_-.42,mx_+.42,my_-.62,my_+.62,zh+.72,zh+.75)
for j in range(60):                                                          # rok meja bergelombang
    def tp(u): 
        L_=[(mx_+.44,my_-.64),(mx_-.44,my_-.64),(mx_-.44,my_+.64),(mx_+.44,my_+.64),(mx_+.44,my_-.64)]; D_=[.88,1.28,.88,1.28]; d=u*sum(D_)
        for (a,b_),l in zip(zip(L_,L_[1:]),D_):
            if d<=l: return (a[0]+(b_[0]-a[0])*d/l,a[1]+(b_[1]-a[1])*d/l)
            d-=l
        return L_[-1]
    a,b_=tp(j/60),tp(min(1,(j+1)/60)); w0=.018*math.sin(j*2.1); w1=.018*math.sin((j+1)*2.1); f=lambda p,w:(p[0]+(w if abs(p[0]-mx_)>.42 else 0),p[1]+(w if abs(p[0]-mx_)<=.42 else 0)); DP.quad('tendam',(*f(a,w0),zh+.02),(*f(b_,w1),zh+.02),(*b_,zh+.752),(*a,zh+.752))
DP.box('tendam',mx_-.44,mx_+.44,my_-.64,my_+.64,zh+.75,zh+.756)
for sx_ in (-1,1): DP.quad('nama',*[(mx_+sx_*.468,my_-sx_*u,zh+v) for u,v in ((.45,.32),(-.45,.32),(-.45,.54),(.45,.54))][::1 if sx_<0 else 1],[(0,0),(1,0),(1,1),(0,1)] if sx_<0 else [(0,0),(1,0),(1,1),(0,1)])
for i,(y,m) in enumerate(((my_-.42,'sp1'),(my_-.16,'sp3'),(my_+.12,'sp2'))): [DP.obox(m if k==4 else 'putihcat',mx_+.10+.004*k*(i-1),y+.003*k,.21,.148,zh+.757+k*.004,zh+.761+k*.004,rd.uniform(-.12,.12)) for k in range(5)]
DP.cyl('kacab',mx_-.22,my_+.46,.032,.036,zh+.756,zh+.86,16); [cap(DP,m,(mx_-.22+a,my_+.46+b_,zh+.76),(mx_-.22+a*2.2,my_+.46+b_*2.2,zh+.92),.004,.004,6) for m,a,b_ in (('biru',.01,.004),('hitamk2',-.008,.01),('daur3',.002,-.012))]; DP.box('hitamk2',mx_-.33,mx_-.12,my_-.10,my_+.18,zh+.757,zh+.775)
for x,y,m in ((3.05,9.0,'jok'),(3.1,9.75,'jok')):                            # bangku plastik
    DP.cyl(m,x,y,.15,.15,zh+.43,zh+.46,24); DP.cyl(m,x,y,.16,.15,zh+.40,zh+.43,24); [cap(DP,m,(x+.12*a,y+.12*b_,zh+.41),(x+.17*a,y+.17*b_,zh+.01),.017,.020,8) for a in (-1,1) for b_ in (-1,1)]; [cap(DP,m,(x+.145*a,y-.145,zh+.18),(x+.145*a,y+.145,zh+.18),.009,.009,6) for a in (-1,1)]
xb_=(3.0,11.6); DP.obox('xb',xb_[0],xb_[1],.012,.62,zh+.22,zh+1.82,.25) if 0 else DP.quad('xb',(xb_[0]-.30,xb_[1]-.06,zh+.20),(xb_[0]+.30,xb_[1]+.06,zh+.20),(xb_[0]+.30,xb_[1]+.10,zh+1.80),(xb_[0]-.30,xb_[1]-.02,zh+1.80),UVF)
cap(DP,'hitamk2',(xb_[0]-.30,xb_[1]-.04,zh+.20),(xb_[0]+.30,xb_[1]+.12,zh+1.80),.008,.008,6); cap(DP,'hitamk2',(xb_[0]+.30,xb_[1]+.08,zh+.20),(xb_[0]-.30,xb_[1]+.0,zh+1.80),.008,.008,6); cap(DP,'hitamk2',(xb_[0],xb_[1]+.04,zh+1.0),(xb_[0]-.08,xb_[1]+.45,zh),.009,.009,6)
# ---- tiang logo & pagar ----
[baut(DP,sx+a,sy+b_,.62,.018) for a in (-.22,.22) for b_ in (-.22,.22)]; DP.box('abu',sx-.28,sx+.28,sy-.28,sy+.28,.62,.645)
for a in (0,TG_,math.pi,-TG_): c_,s_=math.cos(a),math.sin(a); n_=(-s_*.008,c_*.008); DP.add('abu',[(sx+c_*.07+k*n_[0],sy+s_*.07+k*n_[1],.645) for k in (-1,1)]+[(sx+c_*.24+k*n_[0],sy+s_*.24+k*n_[1],.645) for k in (-1,1)]+[(sx+c_*.07+k*n_[0],sy+s_*.07+k*n_[1],.95) for k in (-1,1)],[(0,2,4),(1,5,3),(2,3,5,4)])
for z0,z1 in ((4.05,5.95),(3.25,3.87)):                                      # bingkai aluminium kotak lampu + sekrup
    for y in (sy-.196,sy+.196): DP.box('alum',sx-1.06,sx+1.06,y-.012,y+.012,z1-.035,z1+.012); DP.box('alum',sx-1.06,sx+1.06,y-.012,y+.012,z0-.012,z0+.035); [DP.box('alum',sx+s_*1.04-.02,sx+s_*1.04+.02,y-.012,y+.012,z0,z1) for s_ in (-1,1)]
    [bautv(DP,sx+x,sy-.21,z,.007) for x in np.linspace(-1.0,1.0,7) for z in (z0+.012,z1-.012)]
cap(DP,'karet',(sx+.08,sy,.66),(sx+.08,sy,3.25),.011,.011,6); [DP.box('besi',sx-.082,sx+.095,sy-.02,sy+.02,z,z+.02) for z in (1.2,1.9,2.6)]
for x in np.arange(XL+.1,2.7,.135): DP.cyl('besi',x,YP,.019,.002,H0+1.49,H0+1.585,4)                 # ujung tombak pagar
for x in np.linspace(XL,2.7,6): DP.cyl('besi',x,YP,.04,.055,H0+1.66,H0+1.70,14); cap(DP,'besi',(x,YP,H0+1.755),(x,YP,H0+1.757),.05,.05,14); [bautv(DP,x+s_*.03,YP-.055,H0+.34,.007) for s_ in (-1,1)]
for x in np.arange(XL+.35,2.6,1.08): DP.box('beton',x-.004,x+.004,YP-.104,YP-.10,-.1,H0+.18)           # nat tembok pagar
# ---- jalan & trotoar ----
for i in range(-40,40):
    for y0,y1 in ((3.598,3.852),(-5.652,-5.398)): DP.box('besi',i*1.2-.005,i*1.2+.005,y0,y1,.0,.0462)
    if not 2.2<i*6.5+4.8<2.3:
        for y,m in ((-.90,'amber'),(3.16,'putihcat'),(-4.96,'putihcat')): x=i*6.5+4.85; DP.box('abu',x-.04,x+.04,y-.045,y+.045,.021,.034); DP.box(m,x-.042,x-.038,y-.035,y+.035,.024,.032); DP.box(m,x+.038,x+.042,y-.035,y+.035,.024,.032)
for x in (-15.2,-4.6,17.6):                                                 # lubang air di kerb
    DP.box('hitamk2',x-.3,x+.3,3.30,3.60,.021,.024); [DP.box('besi',x-.3+i*.06,x-.27+i*.06,3.30,3.60,.022,.030) for i in range(11)]
cap(DP,'putihcat',(15.9,4.7,0),(15.9,4.7,2.55),.03,.03,10); cakram(DP,'biru',15.9,4.652,2.32,.265,.008,32); cakram(DP,'putihcat',15.9,4.664,2.32,.285,.006,32); huruf('P',15.9,4.640,2.32,.36,'putihcat',0,TG_); huruf('P',15.9,4.70,2.32,.36,'putihcat',math.pi,TG_)
DP.build('detaildepan',True,('besi','alum','hitamk2','putihcat','lis','pvc','tembaga','hijaur','oranye','amber','lampud','jok','karet','cat','beton2','daur3','kacab','logam','marun'))
