# Pipii Coffee, Tepian Batang. Taman memanjang: pagar bilah kayu di kanan, tembok putih di kiri, jalan setapak batu, bar di ujung. Acuan: foto senja Google Maps.
jalan(-11,-4); B=Batch(); Z=.10; XL,XR,YE=-4.2,4.4,17.
B.box('semen',-9,9,-4,0,-.1,Z); B.quad('rumputs',(XL,0,Z+.004),(XR,0,Z+.004),(XR,YE,Z+.004),(XL,YE,Z+.004)); g=random.Random(9)
setapak(B,-.98,.82,.05,16.7,Z+.03,g)
B.box('semen',-1.05,.90,0,16.7,Z,Z+.02)
B.box('putihd',XL-.12,XL,0,YE,0,3.0)
for k in range(15): z=.16+k*.175; B.box('papank',XR,XR+.05,0,YE,z,z+.155)
[B.box('hitam',XR+.05,XR+.13,y-.04,y+.04,0,2.8) for y in np.arange(0,17.1,1.9)]
# pagar & gerbang besi hitam depan
for a,c in ((XL,-1.2),(1.1,XR)): [B.box('hitam',a,c,-.03,.03,z,z+.05) for z in (.25,1.05)]; [B.box('hitam',x-.012,x+.012,-.015,.015,.15,1.08) for x in np.arange(a,c,.13)]
[B.box('hitam',x-.05,x+.05,-.05,.05,0,1.25) for x in (-1.2,1.1)]
# bar di ujung: dinding kayu, papan hitam, lampu gantung
B.box('papank',XL,XR,YE,YE+.1,0,3.1); B.box('abug',-3.2,-.4,YE-.06,YE,1.25,2.55); teks('COFFEE',-1.8,YE-.09,1.95,.44,'hurufputih',.006); teks('teh • susu • camilan',-1.8,YE-.09,1.62,.17,'kertas',.004); B.box('hitam',XL,XR,YE-3.4,YE+.1,3.1,3.2); [B.box('hitam',x-.05,x+.05,YE-3.4,YE-3.3,0,3.1) for x in (XL+.1,0.,XR-.1)]
B.box('papank',-3.2,2.9,YE-2.0,YE-1.4,Z,1.15); B.box('kayum',-3.3,3.0,YE-2.1,YE-1.3,1.15,1.20); mesin(B,.8,YE-1.7,1.20); botol(B,.3,2.8,YE-.18,1.75,16,g); B.box('kayum',.2,3.0,YE-.32,YE,1.70,1.74); botol(B,.3,2.8,YE-.18,2.25,16,g); B.box('kayum',.2,3.0,YE-.32,YE,2.20,2.24)
for x in (-2.8,-1.2,.6,2.3): B.box('nyalah',x-.10,x+.10,YE-1.9,YE-1.7,2.45,2.72); B.box('hitam',x-.12,x+.12,YE-1.92,YE-1.68,2.72,2.75); cap(B,'hitam',(x,YE-1.8,2.75),(x,YE-1.8,3.1),.008,.008,5); lampu_((x,YE-2.05,2.35),48,(1,.72,.42),.1)
for y in (1.6,5.4,9.2,13.0): B.cyl('hitam',1.05,y,.05,.05,Z,.42,14); B.cyl('nyalah',1.05,y,.055,.055,.42,.64,16); B.cyl('hitam',1.05,y,.07,.07,.64,.67,16); lampu_((1.05,y,.80),14,(1,.74,.44),.05)
for k,y in enumerate((1.2,3.6,6.,8.4,10.8,13.2)): untai(B,(XL,y,3.5),(XR,y+1.1,3.5),15,.45,5,17)
for x in (XL,XR): [cap(B,'hitam',(x,y,0),(x,y,3.5),.025,.025,8) for y in (1.2,6,10.8,14.3)]
B.cyl('batuan',2.45,6.3,.75,.70,Z,Z+.16,24); B.build('pipii',True,('bohl',)); inst(rimbun(31,6.4,.95),(2.45,6.3,Z+.05),1.2)
O=(('ngopi1','tamu3'),('tamu1',),(None,'ngopi2'),('tamu2',))
for k,y in enumerate((2.0,4.7,7.4,10.1)):
    pasang('pn',-2.65,y,Z); pasang('hd',-2.5,y,Z+.77,k); pasang('hd',-3.15,y+.05,Z+.77,k+2)
    for i,o in enumerate(O[k]): o and hidup(o,-2.9+.5*i,y+(.66 if i==0 else -.66),Z-.02,0 if i==0 else pi,'ngopi')
for y in (9.6,12.2): pasang('pn',3.0,y,Z,pi/2); pasang('hd',3.0,y,Z+.77,.4)
hidup('jual1',3.66,9.6,Z-.02,-pi/2,'ngopi')
for x,y,o in ((2.6,2.0,('ngopi3','tamu1')),(2.9,4.2,())): semeja(x,y,Z,.6,'kw','bw',4,o)
hidup('jual2',.2,YE-.95,Z,0,'meracik')
for k in range(26): inst(TR[g.randrange(3)],(g.choice((XL+.25,XR-.25)),g.uniform(.5,14),Z),g.random()*6,g.uniform(.5,.9))
for s_,x,y in ((32,-7.5,14),(33,2.,21),(34,8.5,12)): inst(rimbun(s_,8.5,1.2),(x,y,0),s_,1.1)
N=Batch(); N.box('abud',-12,XL-.15,1,15,0,4.2); N.box('abug',7,14,0,9,0,3.8); N.build('tetangga')
for n,x,a,v in (('scoopy',-4.8,1.5,''),('vario',-3.8,1.6,'b'),('nmax',2.9,1.5,''),('stylo',3.9,1.6,'')): motor(n,x,-2.2,Z,a,v)
put_car(6.4,-5.9,0,0,'rocky',(.62,.02,.03),True)
KAM.update(depan=((-.2,-6.4,3.0),(0,6,1.6),18), taman=((-.5,-.6,2.2),(.3,10,1.0),16.5), udara=((-1.8,-5.6,6.6),(.3,6,.4),18))
