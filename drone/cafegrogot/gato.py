# Gato Caffe, di ujung lorong samping ruko. Bar kayu di bawah atap seng, lorong paving, dinding putih bergaris. Acuan: foto malam Juni 2026 di Google Maps.
jalan(-11,-4); B=Batch(); g=random.Random(3); YR=12.; XL=-1.55; XD=-5.9; YE=24.
MT.update(putihkt=halus_mat('putihkt',(.70,.68,.62),(.60,.575,.52),.9,.65,.25,20), krem=halus_mat('krem',(.74,.66,.51),(.68,.60,.46),.7,.65), kayub=halus_mat('kayub',(.40,.185,.06),(.25,.10,.032),2.6,.42,.35,24), baja=mat('baja',(.22,.225,.24),.45), sengp=mat('sengp',(.50,.52,.55),.38,.5), toska=mat('toska',(.02,.30,.34),.4), jingga=mat('jingga',(.90,.22,.02),.35,coat=.4), abut=mat('abut',(.22,.235,.25),.45), pintuh=mat('pintuh',(.028,.022,.02),.35,coat=.3)); pend('birul',(.35,.62,1.),5)
B.quad('pvk',(-14,-4,.06),(14,-4,.06),(14,YE,.06),(-14,YE,.06)); B.box('semen',-14,14,-4.05,-3.95,-.1,.065)
# ruko dua lantai memanjang di kiri lorong
B.box('putihkt',-9.6,XL,0,YR,0,7.2); B.box('abud',-9.7,XL+.06,-.06,YR+.02,7.2,7.34); B.box('semen',XL,XL+.03,0,YR,.06,.30)
for y in (.05,3.,6.,9.,11.9): B.box('putihkt',XL,XL+.06,y-.12,y+.12,0,7.2)
B.box('krem',-9.6,XL,YR,YR+.02,0,3.9)
for a,c in ((-9.2,-5.8),(-5.4,-2.0)): seng(B,'abug',(a,-.03),(c,-.03),.06,2.95,.12,.02); B.box('abud',a-.06,c+.06,-.12,0,2.95,3.1); B.box('gelapb',a+.3,c-.3,-.03,0,4.3,6.2); kisi(B,a+.3,c-.3,-.04,4.3,6.2,((a+c)/2,),(5.3,),'putihk',.04,.03)
B.box('abud',-9.7,XL+.1,-1.2,0,3.3,3.42)
def ac(x,y,z,arah):      # unit luar AC; arah: normal dinding (1,0)
    B.box('putihk',x+.06,x+.36,y-.40,y+.40,z,z+.56); cap(B,'abug',(x+.36,y+.10,z+.28),(x+.372,y+.10,z+.28),.235,.235,26); [cap(B,'putihk',(x+.376,y+.10,z+.28),(x+.376,y+.10+.22*math.cos(a),z+.28+.22*math.sin(a)),.006,.006,4) for a in [k*pi/6 for k in range(12)]]; [B.box('abud',x,x+.42,y+s-.02,y+s+.02,z-.05,z) for s in (-.3,.3)]; cap(B,'hitam',(x+.1,y-.3,z),(x+.03,y-.34,z-1.1),.014,.014,6)
for y,z in ((9.9,3.3),(7.4,3.5),(5.2,3.4)): ac(XL,y,z,1)
# dinding rumah bergaris di ujung (menghadap lorong), jendela sempit, pintu hitam berpanel
B.box('putihkt',XD-.2,XD,YR,YE,0,3.9); [B.box('abud',XD-.002,XD+.004,YR,18.1,z-.006,z+.006) for z in np.arange(.55,3.8,.5)]; B.box('putihkt',XD,XD+.28,16.5,18.1,0,3.4)
for y in (12.55,13.4): B.box('hitam',XD,XD+.03,y,y+.50,.95,2.45); B.box('gelapb',XD+.03,XD+.035,y+.05,y+.45,1.0,2.4)
B.box('putihkt',XD,XD+.55,12.2,14.3,2.52,2.60); B.box('putihkt',XD-.2,XD+1.5,16.4,YE,3.3,3.45); ac(XD,15.1,2.75,1); [cap(B,'hitam',(XD+.09,y,0),(XD+.09,y,3.9),.05,.05,10) for y in (15.95,16.12)]
PY0,PY1=18.3,20.3; B.box('pintuh',XD,XD+.05,PY0,PY1,.06,2.75)
for a in (PY0+.1,PY0+1.05):
    for z0,z1 in ((.25,1.0),(1.15,2.55)): B.box('hitam',XD+.05,XD+.07,a,a+.85,z0,z1); B.box('pintuh',XD+.07,XD+.085,a+.10,a+.75,z0+.1,z1-.1)
B.box('hitam',XD+.28,XD+.40,17.5,17.62,2.05,2.35); B.box('nyalah',XD+.30,XD+.38,17.52,17.60,2.10,2.30)
# atap seng miring di atas bar + rangka baja siku
zA=lambda x:3.10+(x-XD)*.13
ys=np.linspace(YR,YE,110)
for i in range(109):
    o=.03*(i%2); q=.03*((i+1)%2); B.quad('sengp',(XD,ys[i],zA(XD)+.14+o),(1.6,ys[i],zA(1.6)+.14+o),(1.6,ys[i+1],zA(1.6)+.14+q),(XD,ys[i+1],zA(XD)+.14+q))
for y in np.arange(YR+.15,YE,1.95):
    B.add('baja',[(x,yy,zA(x)+z) for x in (XD,1.6) for yy in (y-.04,y+.04) for z in (-.02,.07)],[(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5),(4,5,7,6)])
for x in np.arange(XD+.2,1.6,1.05): B.box('baja',x-.03,x+.03,YR,YE,zA(x)+.07,zA(x)+.13)
for z in (0,.24): B.box('baja',1.53,1.60,YR,YE,zA(1.55)-.28+z,zA(1.55)-.24+z)
for y in np.arange(YR+.2,YE,.55): cap(B,'baja',(1.565,y,zA(1.55)-.26),(1.565,y+.28,zA(1.55)-.02),.012,.012,5)
for y in (YR+.15,18.,YE-.1): B.box('baja',1.52,1.62,y-.05,y+.05,0,zA(1.55))
# bar kayu tua: bagian depan rendah untuk mesin, bagian samping lebih tinggi
XB=XL-.1
B.box('kayub',XB-.62,XB,12.9,15.6,.06,1.0); B.box('kayub',XB-.70,XB+.06,12.84,15.62,1.0,1.05); B.box('kayub',XB-.66,XB,15.6,19.6,.06,1.12); B.box('kayub',XB-.78,XB+.08,15.55,19.7,1.12,1.18)
for y in np.arange(12.9,19.6,.27): B.box('hitam',XB,XB+.004,y-.004,y+.004,.08,1.0)
for z in (.10,.92): B.box('kayub',XB,XB+.03,12.9,19.6,z-.05,z+.05)
for y in (12.92,15.6,17.6,19.57): B.box('kayub',XB,XB+.035,y-.05,y+.05,.06,1.0)
# mesin espresso krom berlampu biru, penggiling putih, alat penutup gelas, kotak sedotan
mx,my=XB-.33,14.35; B.box('logam',mx-.28,mx+.28,my-.38,my+.38,1.11,1.55); B.box('birul',mx-.29,mx+.29,my-.39,my+.39,1.55,1.57); B.box('hitam',mx-.30,mx+.30,my-.40,my+.40,1.05,1.11); [B.cyl('putihd',mx-.12+.12*(k%3),my-.25+.25*(k//3),.03,.042,1.57,1.64,12) for k in range(9)]
for y in (13.35,13.72): B.box('putihk',mx-.10,mx+.10,y-.11,y+.11,1.05,1.42); B.cyl('kacab',mx,y,.045,.10,1.42,1.62,18); B.cyl('kayug',mx,y,.045,.08,1.43,1.53,18); B.cyl('hitam',mx,y,.105,.105,1.62,1.64,18)
B.cyl('logam',mx+.1,13.05,.06,.06,1.05,1.18,16)
sx,sy=XB-.30,15.28; B.box('putihk',sx-.13,sx+.13,sy-.13,sy+.13,1.05,1.13); B.box('putihk',sx-.12,sx-.06,sy-.05,sy+.05,1.13,1.62); cap(B,'logam',(sx-.16,sy,1.62),(sx+.16,sy,1.62),.07,.07,16)
for s in (-.2,.2): [cap(B,'jingga',(sx+s,sy,1.62),(sx+s,sy+.13*math.cos(a),1.62+.13*math.sin(a)),.018,.026,8) for a in (.5,2.6,4.7)]
kx,ky=XB-.12,16.15; B.box('kayug',kx-.09,kx+.09,ky-.09,ky+.09,1.18,1.40); [cap(B,'hitam',(kx+g.uniform(-.06,.06),ky+g.uniform(-.06,.06),1.3),(kx+g.uniform(-.07,.07),ky+g.uniform(-.07,.07),1.60),.006,.006,5) for k in range(16)]
B.cyl('putihk',kx-.05,ky+.42,.055,.045,1.18,1.32,16)
# belakang bar: kotak pendingin, meja baja, botol saus, ember, krat
B.box('abut',XD+.75,XD+1.35,16.4,17.3,.12,.66); B.box('abud',XD+.72,XD+1.38,16.36,17.34,.66,.76); B.box('putihk',XD+1.35,XD+1.38,16.75,16.95,.55,.68)
B.box('logam',XD+.5,XD+1.1,18.0,20.6,.86,.90); B.box('logam',XD+.5,XD+1.1,18.0,20.6,.35,.38); [B.box('logam',x-.02,x+.02,y-.02,y+.02,.06,.86) for x in (XD+.53,XD+1.07) for y in (18.05,20.55)]
for k,m in enumerate(('merahl','hijaub','kacab','merahl','kacab','kuningl')): y=18.3+k*.16; B.cyl('kacab',XD+.72,y,.05,.05,.90,1.14,14); B.cyl('kertas' if m=='kacab' else m,XD+.72,y,.045,.045,.905,1.05,14); B.cyl(m if m!='kacab' else 'merahl',XD+.72,y,.052,.02,1.14,1.20,14)
B.cyl('toska',XD+.55,15.3,.21,.25,.06,.66,22); B.cyl('toska',XD+.55,15.3,.27,.25,.66,.72,22)
for z in (.06,.34): B.box('gelapb',XD+.4,XD+.95,14.3,14.75,z,z+.26)
B.cyl('kayug',XL+.35,12.55,.15,.17,.06,.44,4) ; B.cyl('krem',XL+.35,12.55,.19,.19,.44,.50,20)
# kanan lorong: pagar seng & tiang, kafe tetangga
seng(B,'abug',(1.95,0.),(1.95,YR-1),.06,2.1,.14,.025); [B.box('hitam',1.97,2.05,y-.04,y+.04,0,2.6) for y in np.arange(0,11.5,2.2)]; B.box('abug',2.1,7,1,10,0,2.3); B.box('abud',1.9,7.2,.8,10.2,2.3,2.38)
B.box('putihkt',7.,7.15,YR-1,YE,0,2.6); B.box('putihkt',1.95,7.15,YR-1.1,YR-1,0,2.6); B.box('putihkt',XD-.2,7.15,YE,YE+.15,0,3.9)
untai(B,(1.6,13.2,3.5),(7.,13.6,2.7),9,.35,3,14); untai(B,(1.6,18.,3.5),(7.,17.2,2.7),9,.35,3,14); untai(B,(1.6,22.6,3.5),(7.,21.4,2.7),9,.35,3,14); B.build('gato'); teks('GATO',kx,ky-.095,1.25,.055,'hitam',.001)
for p,en in (((-3.6,14.6,3.15),120),((-3.0,18.6,3.2),110),((.3,16.4,3.6),90),((.3,21.5,3.6),80)): q=Batch(); q.cyl('nyalap',p[0],p[1],.07,.07,zA(p[0])-.03,zA(p[0])-.02,18); q.build('bohlam'); lampu_((p[0],p[1],zA(p[0])-.14),en,(1,.90,.74),.09)
lampu_((mx+.5,my,1.5),9,(.45,.70,1.),.1)
for y in (2.5,7.): lampu_((XL+.25,y,3.0),70,(1,.86,.66),.08)
lampu_((-3.5,-3.4,5.5),260,(1,.84,.64),.2,(-3.5,0,1.6),110)
# orang, meja, motor
hidup('jual2',XB-1.15,14.5,.06,pi/2,'meracik'); hidup('jual1',XB-1.2,17.4,.06,pi/2,'diam'); hidup('tamu1',-.75,12.75,.06,-.9,'bicara'); hidup('tamu2',-.05,13.0,.06,1.9,'bicara')
for x,y,o in ((3.2,14.4,('ngopi1',None,'tamu3')),(5.5,15.6,(None,'ngopi2')),(3.4,18.4,('ngopi3','tamu2')),(5.6,20.2,(None,None,'tamu1')),(3.0,21.9,())): semeja(x,y,.06,g.uniform(-.2,.2),'kf','mk',4,o)
for i,(n,v) in enumerate((('vario','b'),('nmax',''),('scoopy',''),('stylo',''),('vario',''),('scoopy',''))): motor(n,1.05,2.2+i*1.25,.06,.5,v)
inst(TR[1],(XD+.55,13.2,.06),.5,1.5); inst(TR[0],(XD+.5,13.9,.06),2,1.5); [inst(TR[1],(6.5,y,.06),y,1.2) for y in (12.,14.,17.6,22.6)]
put_car(5.5,-9.4,0,0,'rocky',(.62,.02,.03),True)
KAM.update(bar=((.95,18.6,1.75),(-2.7,13.2,1.25),16), lorong=((.1,-2.6,2.0),(-.35,12,1.55),19), depan=((1.6,-9.3,3.0),(-1.0,2,2.3),18), duduk=((.2,13.3,2.1),(3.9,19.5,1.0),16))
