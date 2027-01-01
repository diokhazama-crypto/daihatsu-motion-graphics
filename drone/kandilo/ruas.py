# Ruas Kandilo Plaza -> Masjid Agung sesuai Street View Okt 2023 & satelit: toko elektronik ACC, warung, BANK MEGA, Toko Suka Jadi, BANK MANDIRI, Maximal (kiri); rumah papan, warung 24 jam, Andy Jaya Motor (kanan); jalan dua jalur bermedian pohon
b=Batch(); AK[0]=b; YU,YS=tata.YU,tata.YS
MT['kacam']=mat('kacam',(.20,.40,.33),.07,spec=1,coat=1); MT['kacaa']=mat('kacaa',(.24,.22,.205),.10,spec=1,coat=1); MT['kacabr']=mat('kacabr',(.035,.20,.44),.05,spec=1,coat=1); ubin_('pavingh',(.16,.25,.20),(.25,.29,.25),(.24,.12),.010,.8,.5,True,.8); MT['navy']=mat('navy',(.022,.028,.17),.38,spec=.6)
def U_(x,y): return Muka(b,x,y,0)               # muka ke selatan (sisi kiri jalan)
def S_(x,y): return Muka(b,x,y,math.pi)          # muka ke utara (sisi kanan jalan); u=0 di x terbesar
def lantai(m,x0,x1,y0,y1,z): datar(b,m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z)
def dd(x0,x1,y0,y1,z0,z1,c,m='tembok'): b.obox(m,(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,z0,z1,0,c)
def tirai(f,m,u0,u1,z0,z1,d,nu,nz,lis=(.55,.57,.58),t=.03):      # dinding kaca berpetak
    f.q(m,u0,u1,z0,z1,d); [K(f,'catv',u-t/2,u+t/2,d,d+.035,z0,z1,lis) for u in np.linspace(u0,u1,nu+1)]; [K(f,'catv',u0,u1,d,d+.035,z-t/2,z+t/2,lis) for z in np.linspace(z0,z1,nz+1)]
def dak(x0,x1,y0,y1,z,isi=3,sd=1):      # atap dak beton: bibir tembok, unit AC, tandon (terlihat dari drone)
    dd(x0,x1,y0,y1,z,z+.06,(1,1,1),'atapbeton'); [dd(*q,z,z+.75,(.66,.66,.63)) for q in ((x0,x1,y0,y0+.18),(x0,x1,y1-.18,y1),(x0,x0+.18,y0+.18,y1-.18),(x1-.18,x1,y0+.18,y1-.18))]; r=random.Random(sd)
    for k in range(isi): x,y=r.uniform(x0+1.2,x1-1.2),r.uniform((y0+y1)/2,y1-1.5); dd(x-.5,x+.5,y-.25,y+.25,z+.06,z+.85,(.74,.75,.74)) if k%3 else tandon(x,y,z,'oranye' if k%2 else 'biru')
# ---------------- aspal simpang, trotoar saluran bertutup beton, median
lantai('betonk',-207,-176.5,-47,-1,.036); datar(b,'aspalj',[(-200,-12.3),(-181,-3),(-176.5,-12),(-170,-16.2),(-162,-17),(-162,-33.8),(-170,-34.5),(-178,-43),(-188,-43),(-189,-30),(-194,-23),(-200,-22.2)],.05); datar(b,'aspalj',[(-188.5,-2),(-180,-2),(-180,-13),(-188.5,-13)],.052)
datar(b,'aspalj',[(-90,-17),(-60.5,-15),(-60.5,-39),(-72.8,-40),(-83,-40),(-83.5,-33.8),(-90,-33.8)],.049)
for x0,x1,y0,y1 in ((-163,-77,YU+3.6,YU+5.3),(-163,-84.5,YS-5.2,YS-3.6)):
    lantai('betonk',x0,x1,y0,y1,.16); [b.box('hitamk',x,x+.035,y0+.25,y1-.1,.158,.166) for x in np.arange(x0,x1,1.0)]; b.box('kanstin',x0,x1,(y0-.16 if y0>YU else y1),(y0 if y0>YU else y1+.16),0,.20)
YM=(YU+YS)/2; M0,M1=-161.5,-90; TM_=[(M0,YM-.9),(M0-.9,YM),(M0,YM+.9),(M1,YM+.9),(M1+.9,YM),(M1,YM-.9)]; kanstin_bw(b,TM_+[TM_[0]],.05); datar(b,'rumputl',TM_,.17)
for k,x in enumerate(np.arange(M0+2,M1-1,2.6)):
    if k%3==1: tanam(RB[(k*3)%len(RB)],x,YM,R.uniform(.50,.68),.15)
    elif k%9==3: pju(b,x,YM,math.pi/2,True,9.,.15)
    else: inst(SEMAK_K,(x,YM+R.uniform(-.1,.1),.15),R.choice((0,math.pi)),(R.uniform(.8,1.2),R.uniform(.9,1.2),R.uniform(.7,1.1)))
for i in range(260): inst(R.choice(RUMPUT),(R.uniform(M0,M1),YM+R.uniform(-.75,.75),.16),R.random()*6,(.9,.9,R.uniform(.3,.6)))
# ---------------- KIRI 1: toko elektronik ACC di pojok (hijau, dua muka) + panel biru + panel abu
HA,BP=(.10,.32,.13),(.36,.55,.68); x0,x1,y0,y1=-176.,-163.,-7.,12.; H=7.9
dd(x0+3.2,x1,y0+3.2,y1,0,3.3,(.6,.62,.56)); dd(x0,x1,y0,y1,3.3,H,HA)
for f,W in ((Muka(b,x0,y1,-math.pi/2),19.),(U_(x0,y0),13.)):
    n=round(W/3.2); w=W/n
    for k in range(n): K(f,'tembok',k*w,k*w+.22,-.25,0,0,3.3,HA); ruang(f,k*w+.22,(k+1)*w,2.95,3.2,'elektronik',.15,(.70,.74,.76))
    K(f,'tembok',W-.22,W,-.25,0,0,3.3,HA); K(f,'tembok',0,W,-.2,.02,2.95,3.3,HA); K(f,'catv',0,W,0,.9,3.25,3.42,(.05,.22,.08)); K(f,'catv',0,W,0,.16,3.42,4.65,BP); K(f,'catv',0,W,0,.14,6.45,H,(.66,.61,.49)); [K(f,'catv',u,u+.05,.14,.17,6.45,H,(.58,.53,.42)) for u in np.arange(.1,W,.32)]; [K(f,'catv',u,u+.05,.16,.18,3.42,4.65,(.30,.48,.61)) for u in np.arange(.1,W,.4)]
    [K(f,'catv',k*w-.16,k*w+.16,0,.12,4.65,6.45,HA) for k in range(1,n)]; [(jendela(f,(k+.5)*w,4.85,1.5,1.4,3,.0,(.13,.36,.16)),K(f,'catv',(k+.5)*w-.72,(k+.5)*w-.35,.03,.05,4.9,6.2,(.50,.08,.16))) for k in range(n)]; K(f,'betonm',0,W,-3.2,2.2,0,.13)
    kanopi(f,0,W,3.3,1.2,(.16,.34,.16),turun=.22,tiang=False)
f=Muka(b,x0,y1,-math.pi/2); nama(f,'sharp',8.6,6.2,8.35,.42,1.95); nama(f,'panasonic',10.2,4.4,4.75,.30); nama(f,'lg',16.9,3.4,5.65,.62,1.75); nama(U_(x0,y0),'lg',2.2,3.6,5.65,.62,1.75); dak(x0,x1,y0,y1,H,4,3); [parabola(x,y,H+.1,a) for x,y,a in ((-168,9.5,1.1),(-164.5,7,2.))]
[cap(b,'kuningr',(x0-2.9,y,.1),(x0-2.9,y,1.15),.03,.03,6) for y in np.arange(-6,12.1,1.5)]; [cap(b,'kuningr',(x0-2.9,-6,z),(x0-2.9,12,z),.025,.025,6) for z in (.55,1.1)]
f=Muka(b,x0,18,-math.pi/2); petak(f,[(0,5.9,'kain',(.3,.45,.5))],13,3.3); blk(f,0,5.9,-13,0,3.25,7.4,(.34,.52,.56)); [K(f,'catv',u,u+.06,0,.03,3.5,7.4,(.27,.44,.48)) for u in np.arange(.1,5.9,.35)]; kanopi(f,0,5.9,3.3,2.,(.45,.46,.46)); dak(-176,-163,12.1,18,7.4,2,5)
f=Muka(b,x0,30,-math.pi/2); petak(f,[(0,5.9,'sembako',PT_),(5.9,11.9,'kosmetik',PT_)],13,3.3); blk(f,0,11.9,-13,0,3.25,7.8,(.55,.55,.53)); [K(f,'catv',u,u+.04,0,.03,3.5,7.8,(.40,.40,.39)) for u in np.arange(0,12,1.5)]; [K(f,'catv',0,11.9,0,.03,z,z+.04,(.40,.40,.39)) for z in (4.7,6.2)]; kanopi(f,0,11.9,3.3,2.2,(.48,.48,.47)); dak(-176,-163,18.1,30,7.8,4,6)
# ---------------- KIRI 2: pohon mangga, bugenvil, pagar besi kuning, pangkalan ojek & warung papan
def bugenvil(x,y,s=1.):
    g=np.random.default_rng(int(abs(x*7)))
    for i in range(3600): q=g.normal(0,1,3); q/=np.linalg.norm(q); q*=g.uniform(.80,1.02)*(1+.22*math.sin(q[0]*5)*math.cos(q[2]*6)); p=np.array((x,y,2.35*s))+q*np.array((1.7,1.25,1.5))*s; p[2]=max(.3,p[2]); d=g.normal(0,1,3); d/=np.linalg.norm(d); e=np.cross(d,q); e/=np.linalg.norm(e)+1e-6; l=g.uniform(.05,.09)*s; c=(.62,.03,.20) if g.random()<.42+.25*q[2] else tuple(v*g.uniform(.7,1.2) for v in (.07,.17,.03)); b.add('catv',[tuple(p-d*l),tuple(p+e*l*.7),tuple(p+d*l),tuple(p-e*l*.7)],[(0,1,2,3)],None,c)
    [cap(b,'kayup',(x+a,y+a*.5,0),(x+a*2.2,y,2.*s),.045,.03,6) for a in (-.3,0,.3)]
bugenvil(-172.3,-11.,1.); tanam(MANGGA,-166.6,-12.6,1.02,.05); tanam(FOX[0],-174.6,-10.,.72,.05); lantai('tanaht',-177,-151.5,-15.,-7,.07)
[cap(b,'kuningr',(x,-15.1,.1),(x,-15.1,1.3),.03,.03,6) for x in np.arange(-174,-169,.35)]; [cap(b,'kuningr',(-174,-15.1,z),(-169.2,-15.1,z),.03,.03,6) for z in (.3,1.25)]
f=U_(-168.6,-14.6); kanopi(f,0,6.6,2.9,2.3,(.52,.53,.53),turun=.2); K(f,'kayup',.3,6.3,.7,1.7,.62,.68); [K(f,'kayutua',u,u+.07,e,e+.07,.1,.62) for u in (.35,2.3,4.2,6.2) for e in (.75,1.6)]; dd(-168.6,-162,-14.8,-14.6,.1,2.6,(.56,.34,.40))
warung(U_(-161.3,-12.6),9.0,6.,'sembako',(.13,.30,.17),(.36,.17,.11),None,2.9,H=3.0); rumah_x=U_(-160.5,-8.); [ (blk(U_(-160.6,-3.),0,8.6,-9,0,0,3.4,(.36,.27,.19)),gmuka(U_(-160.6,-3.),0,8.6,3.4,2.1,9,.6,(.27,.15,.12),(.40,.31,.22),'seng_r','kayup',.9)) ]; etalase(U_(-161.3,-12.6),.6,3.4,2.1)
# ---------------- KIRI 3: BANK MEGA (kaca hijau bersirip, menara abu, lisplang krem bernama, halaman paving hijau, pilon kuning-abu)
x0,x1,yf=-150.3,-138.3,-4.8; W=x1-x0; f=U_(x0,yf); D=31; PM=(.74,.71,.64)
dd(x0,x1,yf+2.6,yf+D,0,16,(.70,.70,.67)); dd(x0,x0+.5,yf,yf+3,0,5.4,PM); dd(x1-.5,x1,yf,yf+3,0,5.4,PM); dd(x0+.4,x1-.4,yf+.6,yf+2.7,5.3,16,(.55,.60,.58))
K(f,'catv',-.5,W+.5,-.3,1.3,4.05,5.45,(.80,.77,.70)); nama(f,'mega',W/2+.3,5.6,5.42,1.325,1.36,False); K(f,'ubinkr',0,W,-3,1.2,0,.22); K(f,'lampt',1,W-1,.2,.35,4.0,4.05)
f.q('kacag',.5,W-.5,.22,4.05,-.9); [K(f,'catv',u-.18,u+.18,-.9,-.1,.22,4.05,PM) for u in (4.9,8.1)]; [K(f,'alum',u-.03,u+.03,-.9,-.84,.22,4.05) for u in np.arange(.6,W,1.3)]; K(f,'alum',.5,W-.5,-.9,-.84,2.7,2.76); [K(f,'catv',u,u+1.3,-.86,-.83,1.,2.2,(.80,.30,.08)) for u in (9.,)]
for u0,u1 in ((.3,4.3),(7.7,W-.3)): tirai(f,'kacam',u0,u1,5.5,16.6 if u0<1 else 16.3,-.5,4,11,(.50,.60,.56)); [K(f,'alum',u0-.25,u1+.25,-.5,-.12,z,z+.06) for z in np.linspace(6.4,16.,10)]
tirai(f,'kacaa',4.2,7.8,6.3,19.2,-.1,2,13,(.34,.32,.30)); dd(x0+4.2,x0+7.8,yf+.12,yf+4,5.5,20.6,(.30,.29,.28)); [K(f,'alum',4.25,7.75,-.1,.12,z,z+.09) for z in (*np.arange(5.55,6.25,.16),*np.arange(19.3,20.5,.16))]; dd(x0+3.9,x0+8.1,yf-.3,yf+4.3,20.6,20.95,(.36,.36,.35)); cap(b,'galv',(x0+6,yf+2,20.9),(x0+6,yf+2,25),.04,.02,6)
dak(x0,x1,yf+4.3,yf+D,16,5,8); [ac(Muka(b,x1,yf+4+k*4,math.pi/2),0,z) for k in range(5) for z in (3,7)]; [jendela(Muka(b,x0,yf+6+k*5,-math.pi/2),0,z,1.3,1.4,2) for k in range(4) for z in (5,9,13)]
ym0=YU+5.3; dt=lambda x:x; lantai('pavingh',x0-1,x1+1,ym0,yf+.2,.09); [b.box('putih',x0-.8+k*2.5,x0-.72+k*2.5,yf-7.5,yf-2.8,.092,.097) for k in range(4)]; [b.box('putih',x1-2.2,x1,yf-9.5+k*.9,yf-9.44+k*.9,.092,.097) for k in range(7)]
for xa in (x0-1.2,x1+1.): dd(xa,xa+.2,ym0+.4,yf,0,2.,(.33,.32,.29)); dd(xa-.05,xa+.25,ym0+.4,yf,2.,2.16,(.74,.74,.70)); [dd(xa-.08,xa+.28,y-.03,y+.3,0,2.2,(.74,.74,.70)) for y in np.arange(ym0+.4,yf,2.7)]
px,py=x1+.1,ym0+1.6; dd(px-.55,px+.35,py-.28,py+.28,0,15,(.16,.17,.18)); dd(px-.62,px+.42,py-.33,py+.33,5.2,11.6,(.86,.56,.04)); dd(px-.62,px+.42,py-.34,py+.34,11.6,14.,(.78,.78,.76)); g=U_(px-.55,py-.34); [g.poli(m,[(.1+u*.7,12.3+z*.7) for u,z in P_],.012) for m,P_ in (('oranye',[(0,0),(.25,0),(.62,1.),(.4,1.)]),('batub',[(.5,.55),(.8,0),(1.,0),(.66,1.)]))]
# ---------------- KIRI 4: Toko Suka Jadi (papan hijau), warung lontong, tanah kosong berkerikil berpohon pisang
f=U_(-136.6,-12.); warung(f,5.,7.5,'elektronik',(.38,.62,.34),(.44,.24,.17),None,1.6,H=3.5); nama(f,'sukajadi',2.5,2.9,3.75,1.68,.82); gerobak(U_(-131.3,-13.4),0,1.2,(.62,.40,.24)); nama(U_(-131.3,-13.4),'lontong',.85,2.,2.55,1.5,.5,False); kanopi(U_(-131.9,-12.8),0,3.2,3.,2.4,(.45,.25,.17),turun=.25)
lantai('batuk' if 'batuk' in MT else 'tanaht',-131.5,-122.3,ym0,14,.05); [tanam(RB[k%len(RB)],x,y,s) for k,(x,y,s) in enumerate(((-130,13,.8),(-126,16,.95),(-131,20,.9),(-125,22,.8),(-129,26,.9)))]
for i in range(420): inst(R.choice(RUMPUT),(R.uniform(-131,-123),R.uniform(-8,24),.05),R.random()*6,(1,1,R.uniform(.3,.9)))
[b.cyl('kayup',x,ym0+.5,.05,.05,0,1.2,6) for x in np.arange(-131,-122.5,2.1)]; cap(b,'kayup',(-131,ym0+.5,1.05),(-122.6,ym0+.5,1.),.04,.04,6)
# ---------------- KIRI 5: BANK MANDIRI (panel navy, kaca biru bertulisan mandiri + pita emas) & ruko putih lis bata di kanannya
x0,x1,yf=-121.6,-110.9,-4.6; W=x1-x0; f=U_(x0,yf); BN=(.02,.10,.36)
dd(x0,x1+5.6,yf+3,yf+30,0,12.6,(.70,.70,.67)); dd(x0,x1,yf+.3,yf+3.1,4.6,13.,(.5,.52,.55)); K(f,'navy',-.3,3.1,-3,.55,4.2,14.8); [K(f,'catv',-.3,3.1,.55,.56,z,z+.03,(.05,.055,.26)) for z in np.arange(5.6,14.8,1.4)]; K(f,'catv',3.1,3.45,-.6,.85,3.9,15.1,(.86,.56,.20))
tirai(f,'kacabr',3.45,W,6.05,13.6,0,6,5,(.07,.26,.46),.02); K(f,'alum',3.45,W,-.3,.06,13.6,13.75); K(f,'catv',0,W+.1,-.2,1.5,4.45,6.05,(.82,.82,.80)); nama(f,'mandirif',W*.62,6.1,6.0,1.53,1.52,False)
tulis('mandiri','putihj',f,4.35,10.9,1.30,.12,.16,'s',.02); Z=[(7.2+k*.17,13.05+.20*math.sin(k*.62)) for k in range(21)]; [balok(b,'emas',f.P(u,.2,z),f.P(p,.2,q),.14,.20) for (u,z),(p,q) in zip(Z[:-1],Z[1:])]
K(f,'ubinp',0,W,-3,1.,0,.2); K(f,'lampt',.6,W-.6,.1,.25,4.38,4.44); [K(f,'catv',u-.32,u+.32,-.6,.2,.2,4.45,BN) for u in (.32,W*.5,W-.32)]
for u0,u1 in ((.64,W*.5-.32),(W*.5+.32,W-.64)): f.q('kacag',u0,u1,.2,3.6,-.5); K(f,'putih',u0,u1,-.5,-.3,3.6,4.45); K(f,'catv',u0,u1,-.49,-.47,1.25,1.75,(.01,.10,.55)); [K(f,'alum',u-.03,u+.03,-.5,-.44,.2,3.6) for u in np.linspace(u0,u1,4)]
f2=U_(x1+.1,yf+.3); W2=5.5; BT_=(.52,.17,.07); blk(f2,0,W2,-3,0,3.9,11.4,(.78,.77,.73)); K(f2,'catv',-.1,W2+.4,0,1.5,5.1,5.9,(.76,.72,.62)); [K(f2,'catv',u,u+.3,0,.12,5.9,11.4,BT_) for u in (0,W2-.8)]; K(f2,'catv',0,W2+.2,0,.3,9.2,9.45,BT_); K(f2,'catv',-.1,W2+.1,0,.35,11.3,11.6,BT_); jendela(f2,3.2,6.6,1.1,2.1,2); K(f2,'gelapm',.5,1.7,0,.03,6.2,8.3); [K(f2,'gelapm',u-.13,u+.13,0,.03,8.55,8.85) for u in np.linspace(.8,4.4,6)]
K(f2,'tembok',0,.3,-3,0,0,3.9,PT_); K(f2,'tembok',W2-.3,W2,-3,0,0,3.9,PT_); K(f2,'tembok',0,W2,-.3,0,3.3,3.9,PT_); ruang(f2,.3,W2-.3,3.3,3.,'kain',.15); dak(x0,x1+5.6,yf+3,yf+30,12.6,6,11)
y_=yf+20; atapg(U_(x0+1,y_),14,17,12.7,2.2,.5,(.46,.13,.10),'genteng',3.)
lantai('betonk',x0-.6,-110.5,ym0,yf+.1,.10); lantai('pavingb',-110.5,-105.3,ym0,yf+.2,.10); b.box('biru',-112.4,-110.6,ym0,yf-1,.102,.107); [b.box('kuningr',x0+1+k*1.2,x0+1.07+k*1.2,yf-7,yf-4.6,.102,.107) for k in range(6)]
dd(x0-.9,x0-.7,ym0+.3,yf,0,1.2,(.76,.76,.73)); dd(-105.5,-105.3,ym0+.3,yf,0,1.1,(.60,.60,.56))
px,py=x0+.3,ym0+1.3; dd(px-1,px+1,py-.6,py+.6,0,.7,(.78,.78,.75)); dd(px-.72,px+.72,py-.22,py+.22,.7,8.2,(.82,.82,.80)); dd(px-.95,px-.72,py-.25,py+.25,.7,8.3,(.03,.14,.55)); i_=TT.K.index('atmm'); xx,yy=i_%4/4,1-(i_//4+1)/_NB
for s_ in (-1,1):      # tulisan ATM mandiri tegak di dua muka pilon
    g=Muka(b,px,py,0 if s_<0 else math.pi); g.b.quad('namat',g.P(.55,.23,2.2),g.P(.55,.23,7.8),g.P(-.55,.23,7.8),g.P(-.55,.23,2.2),[(xx+.002,yy+.004),(xx+.248,yy+.004),(xx+.248,yy+1/_NB-.004),(xx+.002,yy+1/_NB-.004)])
g=U_(x0-.6,-11.); K(g,'putih',0,2.3,-2.2,0,2.7,3.1); [K(g,'putih',a,a+.14,e,e+.14,0,2.7) for a in (0,2.16) for e in (-2.2,-.14)]; [K(g,'catv',a,a+.04,-.1,-.05,.1,2.6,BN) for a in np.arange(.2,2.1,.16)]; parabola(x0+.6,-10,3.1,-1.2); bendera(b,x0-.3,yf-4.5,12.,.7)
# ---------------- gang bergapura merah putih
lantai('aspalj',-105.2,-102.9,ym0,30,.055)
for x in (-105.3,-102.7): dd(x-.45,x+.45,ym0+.2,ym0+1.1,0,.8,(.70,.03,.05)); dd(x-.34,x+.34,ym0+.31,ym0+.99,.8,4.9,(.82,.81,.78)); [dd(x-.36,x+.36,ym0+.29,ym0+1.01,a,c,(.70,.03,.05)) for a,c in ((2.,2.3),(4.5,4.75))]; [dd(x+e-.05,x+e+.05,ym0+.29,ym0+1.01,2.5,4.3,(.70,.03,.05)) for e in (-.18,.18)]; b.cyl('merahb',x,ym0+.65,.42,.02,4.9,5.5,4)
# ---------------- KIRI 6: MAXIMAL (krem batu, lengkung putih, kotak-kotak hijau-ungu di puncak)
x0,x1,yf=-102.2,-89.2,-9.; W=x1-x0; f=U_(x0,yf); KC=(.72,.56,.36); MB=(.34,.10,.05)
dd(x0,x1,yf+3.2,yf+23,0,11.2,(.50,.52,.49)); dd(x0,x1,yf,yf+3.3,3.9,11.2,KC); [K(f,'catv',0,W,0,.015,z,z+.035,(.84,.70,.50)) for z in np.arange(7.5,11.2,.42)]; w=W/3
for k in range(3):
    f.lubang if 0 else None; ruang(f,k*w+.25,(k+1)*w-.25,3.05,3.2,('sembako','kain','elektronik')[k],.16); L=[(k*w+.25+(w-.5)*q,2.75+.75*math.sin(math.pi*q)) for q in np.linspace(0,1,13)]; [b.add('putih',[f.P(a,1.6,z),f.P(c,1.6,q),f.P(c,1.6,3.95),f.P(a,1.6,3.95)],[(0,1,2,3)]) for (a,z),(c,q) in zip(L[:-1],L[1:])]
[ (K(f,'putih',k*w-.25,k*w+.25,1.1,1.62,0,2.9),K(f,'putih',k*w-.36,k*w+.36,1.02,1.7,2.55,2.75)) for k in range(4)]; K(f,'putih',-.5,W+.5,0,1.9,3.9,4.2); K(f,'ubinkr',-.2,W+.2,-3.2,1.7,0,.16); K(f,'lampt',1,W-1,.6,.7,3.84,3.9)
nama(f,'maximal',W/2,W-.7,7.45,.35,3.15)
for k in range(3): u=(k+.5)*w; f.q('kacag',u-1.,u+1.,8.3,9.9,.03); f.bingkai('catputih',[(u-1,8.3),(u+1,8.3),(u+1,9.9),(u-1,9.9)],[(u-1.15,8.15),(u+1.15,8.15),(u+1.15,10.05),(u-1.15,10.05)],0,.1); K(f,'catv',u-1.5,u+1.5,0,.75,10.1,10.35,MB); K(f,'catv',u-1.35,u+1.35,0,.5,7.75,8.0,MB); [K(f,'catv',u+s_*1.25-.06,u+s_*1.25+.06,0,.14,8.,10.1,MB) for s_ in (-1,1)]; [K(f,'catv',u-1.2+q*.6,u-.6+q*.6,0,.06,11.25+(q%2)*.0,11.95,((.10,.38,.24),(.36,.26,.38))[q%2]) for q in range(4)]; K(f,'catv',u-1.5,u+1.5,-.3,0,11.2,12.05,KC); K(f,'catv',u-1.6,u+1.6,-.35,.12,12.05,12.2,MB)
K(f,'catv',-.1,W+.1,0,.2,11.1,11.3,MB); [K(f,'catv',u-.1,u+.3,0,.14,4.2,11.2,(.66,.50,.32)) for u in (0,W-.2)]; dak(x0,x1,yf+.4,yf+23,11.2,5,17); [jendela(Muka(b,x1,yf+6+k*5,math.pi/2),0,z,1.2,1.3,2) for k in range(3) for z in (5,8)]
lantai('betonk',x0-.3,x1+1,ym0,yf,.09); g=U_(-91.3,-11.6); K(g,'catv',0,1.9,-1.6,0,.1,2.3,(.78,.50,.02)); K(g,'gelapm',.25,1.65,0,.02,1.2,1.9); K(g,'seng_r',-.15,2.05,-1.75,.3,2.3,2.38); tiang_papan(U_(-88.6,-14),0,1.,'maxtoko',3.,5.4,'hitamk',1.1)
# ---------------- KIRI 7: warung seng panjang & gorengan sebelum gapura
f=U_(-88.,-11.); warung(f,8.6,16,'makan',(.16,.36,.50),(.33,.13,.10),None,3.,H=3.4); K(f,'catv',1.6,6.9,.2,.3,3.7,5.5,(.66,.68,.68)); [K(f,'catv',u,u+.04,.3,.32,3.7,5.5,(.54,.56,.56)) for u in np.arange(1.7,6.9,.3)]; gmuka(f,0,8.6,3.5,1.9,15,.4,(.10,.24,.15),(.30,.34,.30),'seng_r','hijaum',.1); gerobak(f,6.,4.2,(.66,.60,.30)); nama(f,'gorengan',6.9,2.6,2.75,4.6,.66,False); [mejakursi(f,u,2.) for u in (1.6,3.8)]
# ---------------- KANAN 1: rumah papan kayu besar di pojok, semak & pohon trembesi
f=S_(-151.,-41.); blk(f,0,17,-13,0,0,6.9,(.19,.155,.125)); gmuka(f,0,17,6.9,3.7,13,.6,(.20,.17,.15),(.23,.19,.155),'genteng','kayup',.7); [K(f,'catv',0,17,0,.05,z,z+.02,(.08,.065,.05)) for z in np.arange(.3,6.9,.24)]; r_=random.Random(4); [K(f,'catv',u,u+r_.uniform(1.5,4),.02,.04,z,z+.2,tuple(v*r_.uniform(.7,1.5) for v in (.21,.17,.14))) for u in np.arange(0,13.5,2.3) for z in np.arange(.34,6.6,.48)]
jendela(f,8.5,4.3,.9,1.6,2,.05,(.14,.10,.08)); ac(f,11,3.0,.05); K(f,'catv',0,17,.02,.12,3.1,3.3,(.28,.16,.11)); kanopi(f,2,12,2.7,1.7,(.34,.20,.15),turun=.5); b.add('kayup',[],[]) if 0 else None
g=Muka(b,-168.,-41,-math.pi/2); petak(g,[(0,4.3,'sembako',(.4,.3,.2)),(4.3,8.6,'motor',(.4,.3,.2)),(8.6,13,'sembako',(.4,.3,.2))],2.6,3.1,.9); kanopi(g,0,13,3.3,2.,(.40,.22,.16)); lantai('tanaht',-168,-151,-40.8,YS-5.2,.06); [tanam(RB[3%len(RB)],-153.5,-37.6,1.05),tanam(RB[1],-163,-38.8,.5)]
for i in range(260): inst(R.choice(RUMPUT),(R.uniform(-167,-152),R.uniform(-40,-36),.06),R.random()*6,(1.1,1.1,R.uniform(.4,1)))
# ---------------- KANAN 2: toko berkanopi baja, warung 24 jam, rumah tua berpagar seng, rumah krem, Andy Jaya Motor
f=S_(-141.4,-37.2); warung(f,8.6,11,'motor',(.30,.22,.16),(.38,.35,.33),None,3.2,H=3.5); f=S_(-134.2,-37.2); warung(f,7.,12,'makan',(.20,.24,.20),(.48,.27,.18),'buka24',3.,3.6,H=3.9); [mejakursi(f,u,1.9) for u in (1.5,5.)]
f=S_(-120.3,-40.5); blk(f,0,13,-9,0,0,2.9,(.34,.27,.21)); gmuka(f,0,13,2.9,2.2,9,.9,(.20,.13,.10),(.30,.23,.17),'genteng','kayup',1.6); jendela(f,3.2,1.,1.6,1.3,3,0,(.36,.10,.08)); jendela(f,9.8,1.,1.6,1.3,3,0,(.36,.10,.08)); K(f,'kayutua',6,7.1,0,.05,.1,2.2); g=S_(-120.3,-36.6); [K(g,'seng_r',u,u+.78,0,.03+.02*(k%2),.05,1.75+.1*(k%3==0),(.50,.55,.58)) for k,u in enumerate(np.arange(0,13,.8))]; [tanam(RB[k],x,-38.4,.42) for k,x in ((0,-131),(2,-123))]
f=S_(-106.8,-42.); blk(f,0,11.6,-13,0,0,3.3,(.72,.66,.48)); gmuka(f,0,11.6,3.3,3.1,13,.8,(.24,.19,.15),(.74,.68,.50),'genteng','catputih',1.6); [jendela(f,u,.95,1.9,1.5,3) for u in (2.4,9.2)]; K(f,'kayutua',5.3,6.3,0,.05,.15,2.3); kanopi(f,3.6,8,3.1,2.2,(.30,.20,.15)); lantai('betonk',-118.4,-106.8,-42,YS-5.2,.07); tanam(RB[2],-113.5,-38.6,.55)
x0,x1=-102.5,-86.; W=x1-x0; f=S_(x1,-37.4); petak(f,[(0,5.5,'motor',(.10,.11,.12)),(5.5,11,'motor',(.10,.11,.12)),(11,W,'motor',(.10,.11,.12))],4.6,3.3); kanopi(f,-.2,W+.2,3.9,2.6,(.50,.50,.48),turun=.35); nama(f,'andy',W*.42,9.6,3.75,2.72,1.5,False); K(f,'catv',0,6.4,.1,.22,4.1,5.9,(.42,.09,.07)); dd(x0,x1,-42,-37.4,3.4,3.55,(1,1,1),'atapbeton')
PB_=(.50,.58,.66); g=S_(x1,-42.); blk(g,0,W,-15,0,0,13.,PB_); K(g,'putih',-.5,W+.5,-15.5,.9,13.,13.25); [K(g,'gelapm',u-.18,u+.18,0,.02,9.6,9.75) for u in np.arange(1,W,1.6)]; balkon(g,2,W-2,3.55,1.7,gaya=1); K(g,'putih',5.3,11.2,0,1.9,7.2,7.55); K(g,'putih',5.7,10.8,0,1.5,7.55,7.9); [K(g,'putih',u-.14,u+.14,1.5,1.8,3.6,7.2) for u in (5.7,10.8)]; K(g,'kayutua',7.6,8.9,0,.06,3.6,6.1); [jendela(g,u,4.1,2.1,2.3,3) for u in (3.6,13)]; ac(g,11.6,5.6)
dak(x0,x1,-57,-42,13.25,4,23); [jendela(Muka(b,x0,-44-k*4,-math.pi/2),0,z,1.2,1.4,2) for k in range(3) for z in (4.5,8)]; [jendela(Muka(b,x1,-54+k*4,math.pi/2),0,z,1.2,1.4,2) for k in range(3) for z in (4.5,8)]
# ---------------- pojok depan Plaza: ruko krem sudut dua muka
x0,x1,y0,y1=-204.5,-190.5,-40.,-27.; KS_=(.70,.62,.44); dd(x0+3,x1-3.2,y0,y1-3.2,0,3.3,KS_); dd(x0,x1,y0,y1,3.3,7.,KS_)
for f,W in ((S_(x1,y1),14.),(Muka(b,x1,y0,math.pi/2),13.)): n=3; w=W/n; [(K(f,'tembok',k*w,k*w+.2,-.3,0,0,3.3,KS_),ruang(f,k*w+.2,(k+1)*w,2.95,3.1,('sembako','kain','makan')[k],.15),jendela(f,(k+.5)*w,4.5,1.2,1.4,2,0,(.25,.15,.09)),kanopi(f,(k+.5)*w-.9,(k+.5)*w+.9,6.5,.8,(.28,.18,.12),'genteng',tiang=False,turun=.35)) for k in range(n)]; K(f,'tembok',0,W,-.2,.02,2.95,3.3,KS_); kanopi(f,-.6,W+.6,3.5,1.9,(.17,.14,.125),'genteng',turun=.5); K(f,'betonm',0,W+1.6,-3.1,2.2,0,.13)
atapg(S_(x1,y1),14,13,7.,2.6,.9,(.19,.155,.14),'genteng',4.5)
# ---------------- seberang Plaza: halaman parkir berpohon besar & pos jaga atap biru
lantai('aspalj',-321,-271,-60,-21.4,.045); kanstin_bw(b,[(-271,-22.),(-297,-21.2)],.05); kanstin_bw(b,[(-305,-20.8),(-321,-20.4)],.05); f=S_(-271.5,-25.6); K(f,'catv',0,3.2,-2.6,0,.35,1.3,(.72,.76,.62)); [K(f,'catv',a,a+.12,e,e+.12,.3,2.5,(.72,.76,.62)) for a in (0,3.08) for e in (-2.6,-.12)]; K(f,'catv',0,1.2,-2.6,0,1.3,2.5,(.72,.76,.62)); atapg(f,3.2,2.6,2.5,.8,.6,(.10,.27,.50),'genteng',1.3)
for k,(x,y) in enumerate(((-276,-34),(-283,-43),(-291,-33.5),(-300,-44),(-309,-34),(-317,-43),(-279,-54),(-305,-55))): tanam(RB[(k*2+4)%len(RB)],x,y,R.uniform(1.0,1.25),.05); bubut(b,'kanstin',x,y,[(1.15,.05),(1.15,.3),(.95,.3),(.95,.1)],20); datar(b,'tanaht',[(x+math.cos(a)*.95,y+math.sin(a)*.95) for a in np.linspace(0,6.28,13)[:-1]],.2)
b.build('ruas_masjid',True,('galv','hitamk','alum'))
# ---------------- kabel listrik, mobil & motor parkir, orang
b=Batch(); AK[0]=b; listrik(np.array([(x,YU,0) for x in np.linspace(-172,-76,12)]),8.9,(0,1),-900,900,30.); b.build('kabel_ruas')
for x,y,a in ((-147.6,-10.2,math.pi/2),(-118.6,-9.4,math.pi/2),(-108.2,-9.6,math.pi/2),(-99.6,-12.9,math.pi/2),(-95.4,-12.9,-math.pi/2),(-147,YS-2.45,math.pi),(-130,YS-2.45,math.pi),(-124,YS-2.45,math.pi),(-116,YS-2.45,math.pi),(-110,YS-2.45,math.pi),(-277,-26.5,0),(-284.5,-27,0),(-292,-26.5,0),(-312,-27,0),(-287,-37.5,1.57),(-296,-38,1.57),(-304.5,-38,1.57)): put_car(x,y,a,.09)
k=0
for x,y,n,dx,a in ((-140.9,-9,5,0,0),(-120.6,-12.2,4,1,1.57),(-115.6,-12.4,5,1,1.57),(-160,-16.6,3,1,-1.57),(-136,-14.6,2,1,-1.57),(-87,-15.2,3,1,-1.57),(-149,-36.,4,1,1.57),(-139,-35.9,3,1,1.57),(-98,-36.,4,1,1.57),(-178.6,1,4,0,0),(-178.6,14,4,0,0),(-178.6,24,3,0,0),(-202,-24.4,4,1,1.57)):
    for e in range(n): motor(JM[k%7][0],x+(e*.95 if dx else 0),y+(0 if dx else e*.95),.16 if dx==0 or y<-30 else .12,a+RK.uniform(-.14,.14),JM[k%7][1]); k+=1
for k,(x,y,a) in enumerate(((-164.4,-16.1,0),(-158,-16,2.9),(-155,-15.9,.4),(-145,-8.3,.3),(-130.4,-15.9,3.),(-113.4,-8.4,.2),(-109.2,-6.6,-.3),(-97,-11.3,.2),(-82.,-16.,2.9),(-85,-15.7,.6),(-145,-35.6,3.),(-136.6,-35.3,.3),(-94,-36.2,2.8),(-178.9,6,1.5),(-178.7,20,-1.5),(-196,-25.8,3.1),(-273,-24.3,.5))): orang(('jual1','tamu1','jual2','tamu3','ngopi1','tamu2')[k%6],x,y,.16,a,'bicara')
# ---------------- arus mobil & motor: jalur kiri ke arah masjid, jalur kanan ke arah Plaza
_r=lambda P:np.array(tata.halus(P,4),float)
JL.append((_r([(-352,-10.6),(-300,-10.2),(-253,-11.6),(-205,-14.2),(-182,-17.2),(-165,-19.9),(-150,-20.4),(-90,-20.4),(-81,-22.5),(-76.8,-29),(-75.5,-40),(-76.5,-60),(-77,-86)]),7)); ramai(len(JL)-1,6.2,0,13,30); arus_motor(len(JL)-1,0,6.9,-1.9,16,38)
JL.append((_r([(-80.5,-86),(-80.3,-60),(-80.5,-44),(-83,-34),(-91,-29.3),(-165,-29.3),(-178,-24.5),(-200,-19.2),(-253,-17.),(-300,-15.2),(-352,-14)]),7)); ramai(len(JL)-1,5.9,0,15,34); arus_motor(len(JL)-1,0,6.6,1.5,18,42)
