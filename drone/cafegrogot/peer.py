# Peer Kofie & Roastery, Jl. Modang (sisi utara). Ruko kembar, acuan: foto depan malam di Google Maps (sumber.md).
Z=.42; B=Batch()
B.quad('aspalm',(-60,-11.8,0),(60,-11.8,0),(60,-4.6,0),(-60,-4.6,0)); B.box('semen',-60,60,-4.6,-3.3,-.2,.10); B.box('semen',-60,60,-13.2,-11.8,-.2,.10)
[B.quad('putihcat',(x,-8.26,.006),(x+2,-8.26,.006),(x+2,-8.14,.006),(x,-8.14,.006)) for x in range(-48,48,5)]
B.box('semen',-6.2,6.2,-3.3,.1,0,Z); B.box('semen',-6.2,6.2,-3.65,-3.3,0,Z*.5); [B.box('hitam',x-.006,x+.006,-3.3,0,Z,Z+.002) for x in (-4.1,-2.05,0,2.05,4.1)]
# dinding muka: tiang samping & tengah, ambang atas berlubang angin
ZP=Z+3.05; ZC=Z+4.15
for a,c in ((-5.75,-4.85),(-.42,.42),(4.85,5.75)): B.box('putihd',a,c,-.12,.22,Z,ZC)
lub=(-4.1,-3.0,-1.9,-.95,1.0,2.0,3.0,4.1); zv=Z+3.45; xs=[-4.85]+[q for v in lub for q in (v-.15,v+.15)]+[4.85]
B.box('putihd',-4.85,4.85,-.10,.20,ZP,zv); B.box('putihd',-4.85,4.85,-.10,.20,zv+.36,ZC)
for a,c in zip(xs[::2],xs[1::2]): B.box('putihd',a,c,-.10,.20,zv,zv+.36)
for v in lub:
    B.box('hitam',v-.19,v+.19,-.13,-.09,zv-.04,zv); B.box('hitam',v-.19,v+.19,-.13,-.09,zv+.36,zv+.40)
    for s in (-.17,-.01,.15): B.box('hitam',v+s-.02+.01,v+s+.02+.01,-.125,-.09,zv,zv+.36)
    for s in (.12,.24): B.box('hitam',v-.15,v+.15,-.12,-.095,zv+s-.012,zv+s+.012)
B.box('abug',-5.75,-4.2,-.13,-.11,Z,Z+.55) if False else None
# pintu lipat hitam + kaca berangka tak beraturan + pintu dengan gagang kayu miring
def muka_(x0,x1,g0,g1,pd,miring):
    lipat(B,x0,g0-.03,-.05,Z,ZP,n=9); lipat(B,g1+.03,x1,-.05,Z,ZP,n=7); B.quad('kacab',(g0,.06,Z),(g1,.06,Z),(g1,.06,ZP),(g0,.06,ZP)); kisi(B,g0,g1,.06,Z+.02,ZP,(pd,pd+.98),(Z+2.15,),t=.028)
    B.box('hitam',g0,pd,.03,.09,Z+1.02,Z+1.07); B.box('hitam',pd+.98,g1,.03,.09,Z+1.02,Z+1.07); B.box('hitam',pd+.55,pd+.60,.03,.09,Z+2.15,ZP); B.box('hitam',pd+.0,pd+.57,.03,.09,Z+2.68,Z+2.73); B.box('hitam',pd+.57,g1,.03,.09,Z+2.48,Z+2.53); B.box('hitam',g0+.45,g0+.49,.03,.09,Z+2.15,ZP)
    B.box('hitam',pd+.03,pd+.95,.02,.08,Z+.03,Z+.16); s=1 if miring else -1
    cap(B,'kayum',(pd+.08,-.06,Z+1.15-s*.13),(pd+.90,-.06,Z+1.15+s*.13),.034,.034,10)
muka_(-4.85,-.42,-4.0,-1.25,-2.75,False); muka_(.42,4.85,1.35,4.05,2.25,True)
B.add('abug',[(-4.0,.0,ZP),(-4.0,.0,Z+2.2),(-2.3,.0,ZP-.02)],[(0,1,2)])      # bidang miring gelap di kiri atas
# kanopi beton + papan nama menyala
YC=-2.35; B.box('putihd',-6.0,6.0,YC,0,ZC,ZC+.16); B.box('abud',-6.05,6.05,YC-.14,YC,ZC-.02,ZC+1.18); B.box('abud',-6.05,-5.9,YC,0,ZC,ZC+1.18); B.box('abud',5.9,6.05,YC,0,ZC,ZC+1.18)
for s in (-1,1): B.add('putihd',[(s*6.05,YC-.14,ZC-.02),(s*6.05,0,ZC-.02),(s*5.75,0,ZC-.9)],[(0,1,2)])
for x in (-4.1,-1.4,1.4,4.1): B.cyl('putihd',x,-1.3,.10,.10,ZC-.02,ZC+.01,24); B.cyl('nyalap',x,-1.3,.075,.075,ZC-.026,ZC-.021,24); B.quad('nyalap',(x-.05,-1.35,ZC-.028),(x-.05,-1.25,ZC-.028),(x+.05,-1.25,ZC-.028),(x+.05,-1.35,ZC-.028)); lampu_((x,-1.3,ZC-.10),95,(1,.96,.90),.05,(x,-1.15,0),125)
teks('peer',3.25,YC-.24,ZC+.40,.78,'hitam',.03); teks('peer',3.25,YC-.19,ZC+.40,.78,'hurufputih',.015,.035); teks('KOFIE & ROASTERY',3.25,YC-.22,ZC+.20,.105,'hurufputih',.01); lampu_((3.25,YC-.75,ZC+.75),16,(.92,.96,1),.3)
# lantai 2 & 3: balkon, pagar besi hitam, tiang tengah gelap, sirip samping berbingkai panjang
def lantai(z,h,pucuk):
    B.box('abud',-5.75,5.75,-.05,.20,z,z+h); B.box('abug',-.28,.28,YC,.0,z,z+h); B.box('putihd',-5.9,5.9,YC,0,z+h,z+h+.16)
    for s in (-1,1):
        a,c=sorted((s*4.15,s*6.05)); B.box('abud',a,c,YC,YC+.16,z-.02,z+h+(.9 if pucuk else .1)); B.box('abud',*sorted((s*5.9,s*6.05)),YC,0,z,z+h); [B.box('hitam',a+.1,c-.1,YC-.005,YC,z+.30+k*.42,z+.308+k*.42) for k in range(6)]
        p,q=sorted((s*4.75,s*5.35)); [B.box('hitam',p+u0,p+u1,YC-.05,YC,z+v0,z+v1) for u0,u1,v0,v1 in ((0,.07,.9,h-.25),(.53,.60,.9,h-.25),(0,.60,.9,.97),(0,.60,h-.32,h-.25))]
        xa,xc=sorted((s*.28,s*4.15)); [B.box('hitam',xa,xc,YC+.02,YC+.07,z+u-.02,z+u+.02) for u in (.12,.82,.95)]; n=24
        for k in range(n+1): x=xa+(xc-xa)*k/n; B.box('hitam',x-(.03 if k%8==0 else .009),x+(.03 if k%8==0 else .009),YC+.03,YC+.06,z,z+(1.0 if k%8==0 else .82))
        for k in range(5): x=s*(1.0+k*.62); B.box('hitam',x-.14,x+.14,-.08,-.04,z+h-1.05,z+h-.72)
        B.box('kayug',*sorted((s*1.1,s*2.0)),-.08,-.04,z,z+2.1); B.box('kaca2',*sorted((s*2.5,s*3.7)),-.08,-.04,z+.9,z+2.0)
lantai(ZC+1.16,3.1,False); lantai(ZC+4.42,2.9,True); B.box('abud',-6.05,6.05,YC-.14,YC+.1,ZC+4.26,ZC+4.62); B.box('abud',-6.05,6.05,YC-.14,YC+.1,ZC+7.4,ZC+8.4)
B.box('abud',-5.9,-5.75,0,13,0,ZC+8); B.box('abud',5.75,5.9,0,13,0,ZC+8); B.box('abud',-5.9,5.9,12.8,13,0,ZC+8); B.box('abug',-5.9,5.9,0,13,ZC+7.5,ZC+7.7)
for x in (-2.2,2.2): lampu_((x,-1.1,ZC+4.0),22,(.90,.94,1),.15)
# dalam kafe
YB=9.5; B.box('ubinm',-5.75,5.75,.1,YB,Z-.05,Z); B.box('putihd',-5.75,5.75,YB,YB+.1,Z,ZC); B.box('putihd',-5.76,-5.6,.2,YB,Z,ZC); B.box('putihd',5.6,5.76,.2,YB,Z,ZC); B.box('abug',-5.75,5.75,.2,YB,ZC-.02,ZC); B.box('putihd',-.15,.15,4.5,YB,Z,ZC)
B.box('kayum',-5.58,-5.52,.6,7,Z,Z+2.5); gr=random.Random(4)      # dinding kayu penuh foto kecil
for r_ in range(7):
    for k in range(20): y=.8+k*.30+gr.uniform(-.03,.03); z=Z+.75+r_*.235; B.box(gr.choice(('kertas','kertas2','putihd')),-5.515,-5.508,y,y+gr.uniform(.14,.22),z,z+gr.uniform(.12,.19))
B.box('kayug',5.2,5.58,1,7,Z,Z+.08); [B.box('kayug',5.2,5.58,1+k*1.2-.02,1+k*1.2+.02,Z,Z+2.5) for k in range(6)]; [B.box('kayug',5.2,5.58,1,7,Z+.5*k,Z+.5*k+.03) for k in range(1,6)]
for r_ in range(4):
    for k in range(60): y=1.06+k*.097; gr.random()<.8 and B.box(gr.choice(('kertas','kertas2','marun','biru','kayum')),5.27,5.5,y,y+.05,Z+.53+r_*.5,Z+.53+r_*.5+gr.uniform(.22,.36))
B.box('kayum',-4.6,-1.0,7.0,7.7,Z,Z+1.06); B.box('kayug',-4.7,-.9,6.9,7.8,Z+1.06,Z+1.11); B.box('krm',-3.9,-3.1,7.15,7.6,Z+1.11,Z+1.55) if 'krm' in MT else B.box('besi',-3.9,-3.1,7.15,7.6,Z+1.11,Z+1.55)
for k in range(9): B.box('hitam',-4.5+k*.45-.02,-4.5+k*.45+.02,6.9,7.0,ZC-1.2,ZC-.1)
for x,y in ((-3.6,2.2),(-2.1,2.8),(-3.2,4.6),(2.0,2.2),(3.3,2.9),(2.5,4.8),(-1.5,5.3),(4.1,5.0)): gantung(B,x,y,Z+2.35+(x*7%1)*.5,ZC)
for x,y,e in ((-3.,2.6,190),(-2.8,5.8,200),(2.8,2.6,160),(2.8,5.8,170)): lampu_((x,y,ZC-.3),e,(1,.86,.66),.25)
B.build('peer',True)
semeja(-3.4,2.3,Z,0,orang=('ngopi1',None,'tamu2')); semeja(-1.9,4.4,Z,pi/2,orang=('tamu1','ngopi2')); semeja(-3.8,5.2,Z,0); semeja(2.1,2.4,Z,0,orang=(None,'jual1','ngopi3')); semeja(3.6,4.2,Z,pi/2,orang=('tamu3',)); semeja(1.7,6.2,Z,0)
# teras: meja bundar, kursi anyaman, bangku kayu, orang, motor
pasang('mb',-4.9,-1.7,Z); pasang('kb',-4.1,-1.65,Z,-pi/2); pasang('kb',-5.45,-1.2,Z,.9); pasang('hd',-4.9,-1.7,Z+.715); pasang('bk',-.15,-1.15,Z); pasang('bk',1.9,-1.05,Z); pasang('mb',3.35,-1.2,Z,0,.85); pasang('kb',4.1,-1.15,Z,-pi/2+.3)
hidup('ngopi2',1.55,-1.05,Z-.06,.15,'ngopi'); inst(TR[2],(-1.05,-.45,Z+.3),0,1.1); inst(TR[1],(5.1,-.5,Z+.28),1,1.0)
q=Batch(); [q.cyl('hitam',x,y,.13,.16,Z,Z+.32,22) for x,y in ((-1.05,-.45),(5.1,-.5))]; q.box('hitam',-.98,-.32,-.62,-.58,Z+.55,Z+1.55); q.build('pot'); teks('BUKA',-.65,-.63,Z+1.28,.17,'hurufputih',.002); teks('24 JAM',-.65,-.63,Z+1.06,.15,'nyalah',.002); teks('kopi • teh • makanan',-.65,-.63,Z+.90,.055,'hurufputih',.002)
for n,x,a,v in (('scoopy',-3.4,1.45,''),('nmax',-2.4,1.62,''),('vario',3.0,1.50,'b'),('stylo',4.0,1.66,''),('scoopy',5.0,1.55,'b')): motor(n,x,-4.35,.10,a,v)
put_car(-9.3,-10.2,0,.0,'rocky',(.62,.02,.03),True)
# tetangga kanan: ruko dengan pintu lipat kuning (dari foto); kiri: tembok pendek
N=Batch(); N.box('abud',6.3,17,.4,12,0,9.0); N.box('putihd',6.3,17,-.9,.4,3.7,3.9); lipat(N,6.7,11.2,.36,.25,3.0,'kuningl',26); lipat(N,11.8,16.3,.36,.25,3.0,'kuningl',26); N.box('abug',6.3,17,-3.3,.4,0,.25); [N.box('hitam',7.2+k*1.3,7.5+k*1.3,.36,.40,3.2,3.45) for k in range(8)]; [N.box('kaca2',7.2+k*2.6,8.6+k*2.6,.36,.40,5.3,6.8) for k in range(4)]
N.box('abug',-17,-6.3,-.1,.1,0,2.3); N.box('semen',-17,-6.3,-3.3,0,0,.12); N.build('tetangga'); lampu_((9.5,-1.8,3.3),45,(1,.95,.88),.1)
lampu_((-9,-4.2,7.2),1500,(1,.78,.50),.15,(-7,-7.5,0),120); lampu_((14,-4.2,7.2),1300,(1,.78,.50),.15,(12,-7.5,0),120); lampu_((0,-16,9),240,(.60,.72,1.),uk=(14,4),ke=(0,0,5))
KAM.update(depan=((1.2,-10.6,3.3),(.15,0,3.75),16.5), kaca=((-1.0,-5.6,2.1),(-2.3,2,1.95),16), serong=((-8.6,-11.2,5.4),(.3,0,3.5),18.5))
