# Liberil Coffee, belakang jalan kecil dekat Jl. HOS Cokroaminoto. Halaman panjang ke dalam, rumah beratap hijau di ujung. Acuan: Street View Agustus 2025 (kiriman pengguna) + foto sudut dalam di Google Maps.
jalan(-9,-3.6); B=Batch(); g=random.Random(7)
MT.update(tanah=halus_mat('tanah',(.40,.325,.24),(.30,.24,.175),1.6,.9,.7,26), semenk=halus_mat('semenk',(.46,.44,.40),(.37,.355,.325),1.1,.6,.3,30), semenh=halus_mat('semenh',(.50,.49,.46),(.42,.41,.385),.9,.6,.25,30), atapk=halus_mat('atapk',(.26,.075,.05),(.17,.05,.035),1.3,.55,.3,20), ataph=mat('ataph',(.16,.34,.17),.42,coat=.2), kayuh=halus_mat('kayuh',(.19,.055,.04),(.13,.035,.028),2,.4), krikil=halus_mat('krikil',(.20,.20,.21),(.055,.055,.06),16,.8,1.,22), kelabu=mat('kelabu',(.11,.11,.115),.5), hijaul=halus_mat('hijaul',(.40,.66,.30),(.34,.58,.25),.7,.6), pinkp=mat('pinkp',(.66,.40,.40),.6), cermin=mat('cermin',(.85,.87,.88),.02,1), batar=mat('batar',(.46,.27,.17),.8))
B.box('tanah',-14,20,-3.62,34,-.06,.05); B.box('semenk',-5.3,-2.6,-2.3,14.5,.02,.10)
for k in range(260):      # kerikil tepi halaman
    x,y=g.uniform(-2.5,6.4),g.uniform(-1,21); r=g.uniform(.018,.045); B.cyl('semenk',x,y,r,r*.6,.05,.05+r*.7,7)
# tetangga kiri: rumah putih beratap seng merah karat
Y0,Y1=1.2,12.5; B.box('putihd',-12,-5.3,Y0,Y1,0,3.05); B.box('semenk',-12,-5.27,Y0-.02,Y1,0,.22); B.box('kelabu',-5.6,-5.28,Y0-.03,Y0+.5,0,2.35)
V=[]; n=46
for k in range(n):
    for f,o in ((0,0),(.35,0),(.5,.035),(.85,.035)): y=Y0-.7+(k+f)*(Y1-Y0+1.2)/n; V+=[(-4.95,y,2.98+o),(-8.9,y,5.25+o),(-12.9,y,2.98+o)]
m=len(V)//3; B.add('atapk',V,[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(m-1) for j in (0,1)])
B.add('pinkp',[(-5.3,Y0,3.05),(-12,Y0,3.05),(-8.9,Y0,5.1)],[(0,1,2)]); B.add('putihd',[(-5.3,Y1,3.05),(-12,Y1,3.05),(-8.9,Y1,5.1)],[(0,1,2)])
for y in (2.4,5.9,9.4): B.box('abud',-5.31,-5.28,y,y+.7,2.55,2.72); [B.box('hitam',-5.30,-5.272,y+.05+j*.13,y+.13+j*.13,2.58,2.69) for j in range(5)]
B.box('kacab',-9.6,-6.2,Y0-.03,Y0,1.0,2.4); B.box('gelapb',-9.6,-6.2,Y0-.01,Y0+.01,1.0,2.4); B.box('abud',-10.5,-5.0,Y0-1.3,Y0,2.50,2.55)
# ujung kiri: pagar hitam, dinding kecil
B.box('hitam',-5.3,-2.4,15.4,15.46,0,2.2); [B.box('kelabu',x-.01,x+.01,15.38,15.4,0,2.2) for x in np.arange(-5.2,-2.4,.16)]; B.box('abud',-5.6,-2.2,15.3,19,2.45,2.5); B.box('logam',-2.42,-2.36,15.36,15.44,0,4.3)
# rumah kafe: dinding putih, tiang, atap genteng logam hijau
YK=24.; B.box('semenh',-4.5,8.2,YK-2.6,YK,0,.22); B.box('putihk',-4.2,8.2,YK,YK+7,0,3.2); B.box('putihk',-2.2,.55,20.4,20.6,0,2.9); B.box('semenh',-2.25,.6,20.38,20.62,2.9,2.96)
for z in (.75,1.25,1.75,2.25): B.box('kayum',-2.0,-.95,20.18,20.4,z,z+.03)      # rak tanaman di dinding putih
for x in (.9,2.4,3.5): B.box('putihk',x-.09,x+.09,YK-2.5,YK-2.3,0,2.95)
for x0,x1,pd in ((.95,2.05,(1.5,)),(2.35,4.7,(2.93,3.52,4.11))): B.box('kayum',x0,x1,YK-.05,YK,.25,2.45); B.box('kelabu',x0,x1,YK-.07,YK-.05,.25,2.45); B.quad('kacab',(x0,YK-.1,.25),(x1,YK-.1,.25),(x1,YK-.1,2.45),(x0,YK-.1,2.45)); kisi(B,x0,x1,YK-.09,.27,2.45,pd,(),'hitam',.035,.04)
def genteng_(x0,x1,ya,yb,za,zb,nj=13):      # genteng logam berundak
    for j in range(nj):
        a,c=j/nj,(j+1)/nj; y,Y=ya+(yb-ya)*a,ya+(yb-ya)*c; z,Z_=za+(zb-za)*a,za+(zb-za)*c; B.quad('ataph',(x0,y,z+.045),(x1,y,z+.045),(x1,Y,Z_),(x0,Y,Z_)); B.quad('ataph',(x0,y,z),(x1,y,z),(x1,y,z+.045),(x0,y,z+.045))
    for x in np.arange(x0,x1,.24): cap(B,'ataph',(x,ya,za+.05),(x,yb,zb+.02),.022,.022,5)
genteng_(-4.8,3.0,YK-2.9,YK+3.6,3.0,5.3); genteng_(3.0,8.6,YK-2.4,YK+3.6,3.15,5.1); B.box('putihk',-4.8,8.6,YK-2.95,YK-2.86,2.86,3.04); B.box('ataph',-4.8,3.0,YK+3.5,YK+3.7,5.28,5.38); B.box('putihk',-4.7,8.5,YK-2.85,YK,2.90,2.95)
# dinding roster abu di kanan
RX0,RX1,RY=3.15,7.5,19.6; B.box('semenh',RX0,RX0+.35,RY,RY+.18,0,3.05); B.box('semenh',RX1-.1,RX1,RY,RY+.18,0,3.05); B.box('semenh',RX0,RX1,RY,RY+.18,2.62,3.05); B.box('semenh',RX0,RX1,RY,RY+.18,0,.24)
nx,nz=14,9; dx,dz=(RX1-.1-RX0-.35)/nx,2.38/nz
for i in range(nx+1): x=RX0+.35+i*dx; B.box('semenh',x-.028,x+.028,RY+.01,RY+.17,.24,2.62)
for j in range(nz+1): z=.24+j*dz; B.box('semenh',RX0+.35,RX1-.1,RY+.015,RY+.165,z-.028,z+.028)
# teras belakang roster: plester semen, kaca gelap, kisi kayu merah, cermin, pohon, kerikil
TY=23.4; B.box('krikil',RX0+.2,RX1,RY+.18,TY,.05,.09); B.box('semenh',RX0+.3,5.0,RY+.9,TY-1.1,.05,.14); B.box('semenh',RX1,RX1+.18,RY,TY+.2,0,3.1); B.box('semenh',RX0+.9,RX1+.1,TY,TY+.15,0,3.1)
B.box('kelabu',4.15,5.75,TY-.03,TY,.3,2.35); B.quad('kacab',(4.15,TY-.05,.3),(5.75,TY-.05,.3),(5.75,TY-.05,2.35),(4.15,TY-.05,2.35)); kisi(B,4.15,5.75,TY-.05,.3,2.35,(),(1.25,),'hitam',.04,.05); B.box('hitam',4.05,5.85,TY-.55,TY-.1,.10,.19)
B.box('hitam',RX1-.045,RX1,20.7,21.9,.15,2.25); B.box('cermin',RX1-.055,RX1-.045,20.74,21.86,.19,2.21); B.box('hitam',6.05,6.4,TY-.45,TY-.1,.09,.85); B.box('logam',6.07,6.38,TY-.43,TY-.12,.85,.87)
for k in range(8): y=RY+.35+k*.48; B.box('kayuh',RX0+.4,RX1+.1,y,y+.05,2.72,2.98)
for x in (4.3,6.1): B.box('hitam',x-.03,x+.03,RY+.15,TY,2.98,3.04)
B.quad('kacab',(RX0+.3,RY,3.10),(RX1+.1,RY,3.10),(RX1+.1,TY,3.16),(RX0+.3,TY,3.16))
# pagar kanan: panel semen, tiang hitam, bangunan rangka yang belum jadi
B.box('semenh',7.5,7.62,3.4,19.6,0,2.35); [B.box('semenk',7.44,7.68,y-.07,y+.07,0,2.45) for y in np.arange(3.4,19.7,2.3)]; [B.box('semenk',7.49,7.63,3.4,19.6,z-.006,z+.006) for z in (.5,1.,1.5,2.)]
for y in (4.,8.,12.): B.box('hitam',7.14,7.20,y-.03,y+.03,0,2.9)
for x in (9.5,12.5,15.5):
    for y in (6.,10.,14.): B.box('semenk',x-.13,x+.13,y-.13,y+.13,0,5.6); [cap(B,'kelabu',(x+a,y+c,5.6),(x+a,y+c,6.3),.01,.01,5) for a in (-.08,.08) for c in (-.08,.08)]
for z in (2.9,5.4): [B.box('semenk',9.4,15.6,y-.1,y+.1,z,z+.3) for y in (6.,10.,14.)]; [B.box('semenk',x-.1,x+.1,6,14,z,z+.3) for x in (9.5,12.5,15.5)]
B.box('batar',9.6,12.4,13.9,14.05,0,2.9); [B.box('kayug',9.5+k*.5,9.56+k*.5,5.75,5.8,3.2,5.4) for k in range(13)]
# tembok nama beton di depan kanan + bak tanaman
MX0,MX1=5.35,9.6; B.box('semenh',MX0,MX1,-.15,.10,0,2.30); B.box('semenh',MX0-.06,MX1+.06,-.21,.16,2.30,2.42)
for z in (.58,1.16,1.74): B.box('semenk',MX0,MX1,-.153,-.149,z-.004,z+.004)
B.box('semenh',MX0-.15,MX1,-1.55,-1.40,0,.36); B.box('semenh',MX0-.15,MX0,-1.55,-.15,0,.36); B.box('krikil',MX0,MX1,-1.40,-.15,.05,.26)
teks('LIBERIL',MX0+.35,-.155,1.62,.36,'kelabu',.012,rata='LEFT'); teks('COFFEE & COOKIES',MX0+.35,-.155,.72,.15,'kelabu',.008,rata='LEFT')
B.box('kayug',-5.2,-4.95,-2.7,1.0,.06,.17); B.box('kayug',-4.75,-4.5,-2.7,1.0,.06,.17)
# meja logam hitam & lampu untai di halaman dalam
untai(B,(-5.0,13.2,3.2),(7.5,14.2,2.9),16,.5,4,16); untai(B,(-2.4,15.4,4.2),(7.5,18.6,2.9),14,.5,4,16); B.box('semenk',5.9,6.05,2.2,19.4,.03,.18); B.build('liberil')
def _mbesi(b): b.box('hitam',-.36,.36,-.36,.36,.70,.725); [b.box('hitam',x-.015,x+.015,y-.015,y+.015,0,.70) for x in (-.33,.33) for y in (-.33,.33)]
P_['me']=jadi(_mbesi,'me')
for x,y,o in ((-.9,15.3,('ngopi1',None,'tamu3')),(1.3,16.6,(None,'tamu1',None,'ngopi2')),(-1.1,18.4,('jual1',)),(2.0,19.4,(None,'ngopi3','tamu2')),(4.5,17.6,())): semeja(x,y,.05,g.uniform(-.15,.15),'kb','me',4,o)
semeja(4.6,21.5,.14,.1,'kb','me',2,('tamu3',)); hidup('jual2',-.1,13.4,.05,2.6,'bicara'); hidup('tamu2',-.75,12.9,.05,-.6,'bicara')
# papan berdiri hitam di teras
q=Batch(); x,y=6.35,22.3
for s in (-.3,.3): cap(q,'hitam',(x+s,y-.18,.09),(x+s,y,1.15),.014,.014,6); cap(q,'hitam',(x+s,y+.2,.09),(x+s,y,1.15),.014,.014,6)
cap(q,'hitam',(x-.3,y,1.15),(x+.3,y,1.15),.014,.014,6); q.box('gelapb',x-.25,x+.25,y-.10,y-.08,.42,1.10); q.build('papanl'); teks('LIBERIL',x,y-.105,.82,.10,'hurufputih',.002); teks('COFFEE SPACE',x,y-.105,.74,.045,'hurufputih',.002)
# tanaman: semak rimbun sepanjang pagar kanan, bak nama, pohon teras, pinang di belakang
for k in range(20): inst(TR[k%3 if k%3<2 else 1],(6.55+g.uniform(-.18,.25),2.6+k*.82,.08),g.uniform(0,6.3),g.uniform(.95,1.45))
for k in range(6): inst(TR[2],(MX0+.5+k*.68,-.8,.25),k*1.3,g.uniform(.6,.85))
for k,z in enumerate((.78,1.28,1.78,2.28)): [inst(TR[1],(-1.8+j*.33,20.28,z),j*2.+k,.22) for j in range(3)]
inst(pohon(5,2.6,(4,3,3),16,.17,.045,.46,.35,.75,[(.045,.15,.018),(.07,.21,.025),(.11,.28,.03)],1.0,.15),(6.8,22.7,.08),.4,.95)
P=Batch(); cap(P,'kayug',(-5.6,27,0),(-5.3,27,8.2),.13,.09,12); P.build('pinang'); inst(tropis(9,15,.6,1.05,.17),(-5.3,27,7.9),0,1.7)
for i,(n,a,v) in enumerate((('nmax',-.35,''),('scoopy',-.30,''),('vario',-.35,'b'),('stylo',-.28,''),('vario',-.33,''),('scoopy',-.3,''))): motor(n,-3.45,5.2+i*1.15,.10,a,v)
put_car(3.35,10.2,pi/2,.05,'granmax',(.02,.02,.022),False)
# cahaya: halaman, tembok nama, rak, teras, dalam rumah
for p,en,c in (((-5.0,4.,2.75),60,(1,.84,.62)),((-5.0,9.,2.75),60,(1,.84,.62)),((1.5,23.,2.75),90,(1,.86,.66)),((3.6,23.,2.75),70,(1,.86,.66)),((-.8,19.6,2.9),60,(1,.84,.6)),((4.9,21.4,2.55),85,(1,.80,.55)),((6.6,20.6,2.55),60,(1,.80,.55))): lampu_(p,en,c,.10)
for x in (6.2,8.3): lampu_((x,-1.35,.42),70,(1,.86,.66),.08,(x,-.1,1.5),100)
for y in (4.,8.,12.): lampu_((7.0,y,2.9),75,(1,.82,.56),.08,(5.6,y,0),130)
lampu_((1.5,-2.5,7.),420,(1,.86,.68),.3,(1.2,6.,0),100); lampu_((1.2,11.,6.),260,(1,.84,.62),.3,(1.2,15.5,0),110)
KAM.update(depan=((2.3,-5.2,2.5),(1.6,12,1.15),17), halaman=((.9,8.2,2.3),(1.1,20,1.35),18), teras=((4.0,20.05,1.55),(6.0,23.2,1.35),15), udara=((3.2,-9.5,8.5),(.9,11,0),20))
