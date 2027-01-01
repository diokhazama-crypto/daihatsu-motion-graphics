# Knuffa (coffee, resto, bakery), Jl. HOS Cokroaminoto (sisi selatan). Acuan: foto udara malam di Google Maps (sumber.md).
Z=.24; B=Batch(); L0,L1=-5.2,6.2; F=3.55; A=6.75
B.quad('aspalm',(-60,-31,0),(60,-31,0),(60,-23.5,0),(-60,-23.5,0)); B.box('pvk',-10.6,8.2,-23.5,16,-.2,.05); B.box('semen',-60,-10.6,-23.5,-22,-.2,.06); B.box('semen',8.2,60,-23.5,-22,-.2,.06); [B.quad('putihcat',(x,-27.3,.006),(x+2,-27.3,.006),(x+2,-27.2,.006),(x,-27.2,.006)) for x in range(-48,48,5)]
# tembok batas kiri & kanan; kanan bagian depan bata berpola
B.box('abud',-10.75,-10.6,-22,16,0,2.3); B.box('abug',8.2,8.35,-22,16,0,3.2)
for r_ in range(20):
    for k in range(22): B.box('batub',8.14,8.2,-6+k*.28+(.14 if r_%2 else 0),-6+k*.28+.24+(.14 if r_%2 else 0),.2+r_*.14,.2+r_*.14+.10)
# badan gedung
B.box('ubinm',L0,L1,-5.6,12,0,Z); B.box('garisled',L0+.3,L1-2.6,-5.63,-5.60,.06,.11); B.box('putihd',L0,L0+.15,0,12,Z,A); B.box('putihd',L1-.15,L1,0,12,Z,A); B.box('putihd',L0,L1,11.9,12,Z,A); B.box('ubinm',L0,L1,0,12,F-.05,F+.12); B.box('putihd',L0,L1,.06,11.9,F-.12,F-.05); B.box('putihd',L0,L1,.05,12,A-.08,A)
B.box('abug',L0-.1,L1+.1,-.2,12.2,A,A+.15); B.box('abug',L0-.1,L1+.1,11.9,12.1,A,A+.9)
B.box('batur',L0-.2,L1+.2,-.75,-.35,A-.05,A+1.75); B.box('hitam',L0-.25,L1+.25,-.80,-.30,A+1.75,A+1.80); B.box('hitam',L0-.25,L1+.25,-.80,-.30,A-.10,A-.05); B.box('garisled',L0,L1,-.84,-.82,A-.03,A+.02); B.box('garisled',L0+.2,L1-.2,-.84,-.82,A+.20,A+.22) if False else None
for x in np.arange(L0+.6,L1,1.35): lampu_((x,-1.02,A+.02),9,(1,.80,.46),.04,(x,-.72,A+1.6),115)
# papan nama: kotak biru berhuruf K + tulisan (bentuk logo asli menunggu izin pemilik)
B.box('hurufputih',L0+.92,L0+2.38,-.86,-.80,A+.22,A+1.60); B.box('nyalabiru',L0+1.0,L0+2.3,-.90,-.84,A+.30,A+1.52); teks('K',L0+1.65,-.93,A+.55,1.0,'hurufputih',.02)
teks('Knuffa',L1-2.55,-.94,A+.62,1.05,'abug',.04,0,lebar=3.7); teks('Knuffa',L1-2.55,-.86,A+.62,1.05,'hurufputih',.02,.035,lebar=3.84); teks('COFFEE | RESTO | BAKERY',L1-2.55,-.92,A+.34,.19,'hurufputih',.01,lebar=3.3)
# kaca lantai 2 tiga lajur & kaca lantai 1
for z0,z1,y in ((F+.12,A-.10,-.05),(Z,F-.12,.0)):
    B.quad('kacab',(L0,y,z0),(L1,y,z0),(L1,y,z1),(L0,y,z1))
    for k in range(3):
        a=L0+(L1-L0)*k/3; c=L0+(L1-L0)*(k+1)/3; kisi(B,a+.06,c-.06,y,z0+.03,z1-.03,[a+(c-a)*j/5 for j in range(1,5)],[z0+(z1-z0)*j/4 for j in range(1,4)] if y<0 else [z0+2.2],t=.018)
    for k in range(4): x=L0+(L1-L0)*k/3; B.box('hitam',x-.09,x+.09,y-.10,y+.08,z0-.1,z1+.1)
# kanopi kaca berangka hitam di atas teras
zk=lambda y:F-.02+.045*y; YK=-6.0
B.quad('kacat',(L0-.3,YK,zk(YK)+.06),(L1+.3,YK,zk(YK)+.06),(L1+.3,-.1,zk(0)+.06),(L0-.3,-.1,zk(0)+.06))
for k in range(15): x=L0-.3+k*(L1-L0+.6)/14; cap(B,'hitam',(x,YK,zk(YK)),(x,-.1,zk(0)),.026,.026,4)
for k in range(8): y=YK+k*(-YK-.1)/7; B.box('hitam',L0-.3,L1+.3,y-.03,y+.03,zk(y)-.04,zk(y)+.05)
B.box('hitam',L0-.3,L1+.3,YK-.08,YK,zk(YK)-.16,zk(YK)+.07); B.box('garisled',L0,L1,YK-.095,YK-.08,zk(YK)+.06,zk(YK)+.085)
for x in (L0+.05,L0+3.9,L1-3.6,L1-.05): B.box('hitam',x-.07,x+.07,-5.55,-5.41,Z,zk(-5.5))
teks('COFFEE | RESTO | BAKERY',L1-2.3,YK-.05,zk(YK)+.12,.24,'hurufputih',.015,lebar=3.7); B.box('nyalabiru',L0+1.2,L0+2.3,YK-.13,YK-.09,zk(YK)-.20,zk(YK)+.22); teks('K',L0+1.75,YK-.15,zk(YK)-.13,.40,'hurufputih',.01)
for x in (L0+1.9,L0+5.7,L1-1.9):
    for y in (-4.4,-1.8): B.cyl('nyalap',x,y,.06,.06,zk(y)-.10,zk(y)-.06,16); lampu_((x,y,zk(y)-.16),58,(1,.84,.60),.07)
# lorong motor di kiri: rangka besi berlampu, batu alam, motor berjajar
for k in range(30): y=-7+k*.78; B.box('hitam',-8.0,-5.5,y-.025,y+.025,3.10,3.15); k%3==1 and (B.cyl('nyalap',-6.7,y,.05,.05,3.04,3.09,12),lampu_((-6.7,y,2.98),26,(1,.86,.62),.05))
for x in (-8.0,-5.5): B.box('hitam',x-.04,x+.04,-7.1,15.8,3.05,3.16); [B.box('hitam',x-.04,x+.04,y-.04,y+.04,.05,3.05) for y in (-7,-2,3,8,13)]
M_=(('scoopy',''),('nmax',''),('vario',''),('stylo',''),('scoopy','b'),('vario','b'),('nmax','b'))
for k in range(26): n,v=M_[(k*5+k//7)%7]; motor(n,-9.15+.06*math.sin(k*2.1),-12.5+k*.80,.05,.10*math.sin(k*1.7)+(pi if k%5==2 else 0),v)
for x,y,a,n,v in ((-6.4,-9.9,2.6,'nmax','b'),(-6.9,-11.2,2.5,'scoopy',''),(-5.6,-10.5,2.7,'vario',''),(6.9,-9.3,1.9,'vario','b'),(7.5,-9.5,1.8,'scoopy','')): motor(n,x,y,.05,a,v)
# ruang dalam atas: putih, meja kayu, bar; bawah: terang hangat
B.box('kayum',L0+7.0,L0+7.7,3.0,9.0,F+.12,F+1.15); B.box('putihd',L0+6.9,L0+7.8,2.9,9.1,F+1.15,F+1.20); [B.box('kayum',L1-.55,L1-.2,2+k*1.5,3.3+k*1.5,F+.6+j*.55,F+.64+j*.55) for k in range(5) for j in range(4)]; gr=random.Random(3)
[B.cyl(gr.choice(('kertas','kayum','putihd','hijaub')),L1-.38,2.1+k*.24,.05,.045,F+.64+j*.55,F+.64+j*.55+gr.uniform(.14,.30),10) for k in range(28) for j in range(3)]
for x,y in ((L0+1.5,2.2),(L0+3.9,2.2),(L0+1.5,5.5),(L0+3.9,5.5)):
    cap(B,'hitam',(x,y,A-.9),(x,y,A-.1),.006,.006,5); [B.cyl('nyalap',x,y,.17*math.sin(pi*k/10),.17*math.sin(pi*(k+1)/10),A-1.2-.17*math.cos(pi*k/10),A-1.2-.17*math.cos(pi*(k+1)/10),22,cap=False) for k in range(10)]
for x in (L0+2.2,L0+5.7,L1-2.0):
    for y in (2.5,7.0): lampu_((x,y,A-.25),85,(1,.90,.76),.25); lampu_((x,y,F-.35),55,(1,.84,.62),.25)
B.box('kayum',L0+6.5,L1-.6,6,6.7,Z,Z+1.1); B.box('putihd',L0+6.4,L1-.5,5.9,6.8,Z+1.1,Z+1.15); B.box('hijaub',L1-5.3,L1-4.8,-5.95,-5.55,.05,.95)
# taman kanan depan berbatas batu + pohon kiri depan
B.box('semen',L1-4.6,8.1,-7.6,-7.45,.0,.28); B.box('semen',L1-4.6,L1-4.45,-7.5,-5.7,0,.28); B.box('soil',L1-4.45,8.1,-7.45,-5.65,0,.22)
for k in range(8): a=k*pi/4; B.obox('semen',-8.3+.72*math.cos(a),-15.6+.72*math.sin(a),.16,.64,.05,.38,a)
B.cyl('soil',-8.3,-15.6,.68,.68,.05,.30,20); B.build('knuffa',True,('nyalap',))
g=random.Random(8)
for k in range(46): inst(TR[g.randrange(3)],(g.uniform(L1-4.3,7.9),g.uniform(-7.3,-5.8),.2),g.random()*6,g.uniform(.9,1.5))
for k in range(34): inst(TR[g.randrange(3)],(-10.4,-21+k*1.05,.05),g.random()*6,g.uniform(.8,1.5))
for k in range(8): inst(TR[g.randrange(3)],(-8.3+g.uniform(-.4,.4),-15.6+g.uniform(-.4,.4),.3),g.random()*6,.7)
exec(compile(open(D0+'/penajam/pohon.py').read().split("PISANG=")[0].split("MANGGA=")[0],'pohon','exec')); PK=pohon(91,3.6,(5,4,3),60,.10,.030,.34,.25,.9,[(.10,.30,.04),(.16,.40,.05)],1.0,.055); inst(PK,(-8.3,-15.6,.3)); inst(PK,(L0+.8,-5.0,Z),1.,.28)
for x,y in ((L1-3.2,-7.0),(L1-.6,-7.1),(7.4,-6.6),(-8.0,-16.0),(-10.2,-12),(-10.2,-6)): lampu_((x,y,.55),16,(1,.82,.50),.05)
# teras: meja & kursi jingga, orang; lantai atas: kursi cokelat
for x,y,o in ((L0+6.3,-3.9,('tamu1',None,'ngopi1')),(L0+9.3,-3.9,(None,'jual2')),(L0+6.3,-1.5,()),(L0+9.3,-1.5,('ngopi3',None,None,'tamu3'))): semeja(x,y,Z,0,'kk','mk',4,o)
for x,y,o in ((L0+1.5,2.2,('tamu2','ngopi2',None,'jual1')),(L0+3.9,2.2,()),(L0+1.5,5.5,('tamu3',)),(L0+3.9,5.5,(None,'ngopi1'))): semeja(x,y,F+.12,0,'kf','mk',4,o)
put_car(4.6,-16.2,2.45,.05,'rocky',(.86,.87,.88)); put_car(-3.2,-25.3,0,0,'rocky',(.62,.02,.03),True)
N=Batch(); N.box('abug',-24,-11.5,-12,4,0,4.2); N.box('abug',9.5,24,-14,2,0,3.8); N.box('abud',9.2,24,4,14,0,6.5); N.build('tetangga')      # tetangga: bentuk sementara, belum ada acuan
lampu_((-11.5,-22.5,7.5),1500,(1,.78,.50),.15,(-10,-26,0),125); lampu_((12,-22.5,7.5),1500,(1,.78,.50),.15,(11,-26,0),125); lampu_((0,-17,13),420,(.62,.74,1.),uk=(16,8),ke=(0,-9,0))
KAM.update(udara=((-4.6,-20.5,13.2),(-.6,-4.4,2.3),18.5), depan=((-.2,-16.6,3.4),(.5,0,3.5),16.2), teras=((-3.6,-9.0,2.1),(3.0,-2.0,1.7),17))
