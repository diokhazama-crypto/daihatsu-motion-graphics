# Sejenak Kopi, Jl. Jend. Sudirman (di sebelah Bank BTN). Halaman rumput sintetis lesehan, pagar seng hitam, kanopi hitam bertulisan SEJENAK. Acuan: foto sore Google Maps.
jalan(-25,-18); B=Batch(); Z=.10; XL,XR=-8.5,7.5
B.box('semen',-12,12,-18,-15,-.1,Z); B.quad('rumputs',(XL,-15,Z+.005),(XR,-15,Z+.005),(XR,0,Z+.005),(XL,0,Z+.005)); g=random.Random(5)
setapak(B,-1.15,-.05,-15,-.1,Z+.03,g)
seng(B,'abug',(XL,-15),(XL,7),Z,2.5,.22); seng(B,'abug',(XR,7),(XR,-15),Z,2.5,.22)
# bangunan berkanopi: lisplang seng hitam, dinding gelap bertulisan
F=3.3; seng(B,'abug',(XL+2.6,-.02),(XR,-.02),F,F+1.5,.20); B.box('hitam',XL+2.55,XR+.05,-.10,.02,F-.08,F); B.box('hitam',XL+2.55,XR+.05,-.10,.02,F+1.5,F+1.58); B.box('abud',XL+2.6,XR,0,7,F+.05,F+.15); B.box('semeng',XL+2.6,XR,0,7,0,Z+.08)
[cap(B,'putihk',(x,.0,Z),(x,.0,F),.05,.05,12) for x in (XL+2.8,-.9,3.3,XR-.2)]; B.box('abug',XL+2.6,XR,6.9,7,Z,F); B.box('abug',XL+2.6,XL+2.7,0,7,Z,F)
teks('SEJENAK',.9,-.16,F+.42,1.05,'hurufputih',.05); teks('COFFEE',-2.9,6.86,1.95,.62,'kertas',.01); teks('SHOP',-2.9,6.86,1.48,.42,'kertas',.01); teks('KOPI & CERITA',-2.9,6.86,2.62,.15,'kertas',.005) if False else None
B.box('kayug',.8,5.6,4.2,4.9,Z,Z+1.1); B.box('kayum',.7,5.7,4.1,5.0,Z+1.1,Z+1.15); mesin(B,2.2,4.55,Z+1.15); botol(B,3.4,5.4,6.7,1.95,14,g); B.box('kayum',3.2,5.6,6.55,6.88,1.90,1.94); botol(B,3.4,5.4,6.7,2.45,14,g); B.box('kayum',3.2,5.6,6.55,6.88,2.40,2.44)
for x in (1.2,2.6,4.0,5.3): gantung(B,x,4.4,2.35,F)
for x in (-4,-1.5,1.6,4.4): lampu_((x,3.0,F-.2),75,(1,.78,.50),.15)
for x in (-3.9,-1.9): lampu_((x,6.2,F-.1),26,(1,.72,.40),.05,(x,6.9,1.2),80)
for y in (-13,-9.5,-6,-2.5):      # lampu dinding di pagar
    for x,s in ((XL+.06,1),(XR-.06,-1)): B.box('kayum',*sorted((x,x+s*.10)),y-.05,y+.05,1.75,2.0); lampu_((x+s*.16,y,2.08),7,(1,.70,.36),.03); lampu_((x+s*.16,y,1.68),7,(1,.70,.36),.03)
for k,y in enumerate((-13.5,-11,-8.5,-6,-3.5,-1.2)): untai(B,(XL,y,3.3),(XR,y+.8,3.5),22,.55,7,15)
for x in (XL,XR):
    for y in (-13.5,-8.5,-3.5): cap(B,'hitam',(x,y,Z),(x,y+.3,3.5),.03,.03,8)
B.build('sejenak',True,('bohl',))
OR=[('ngopi1','tamu3'),(),('tamu1',),(None,'ngopi2'),('tamu2','jual1'),(),('ngopi3',),()]; k=0
for x in (-6.3,-3.2,2.0,5.2):
    for y in (-12.2,-8.9,-5.7,-2.6):
        a=.12*math.sin(k*2.3); pasang('rd',x,y,Z,a); pasang('hd',x-.15,y,Z+.35,a); o=OR[(k*3)%8]
        for i,(dx,dy,r) in enumerate(((-.38,.95,0),(.42,-.95,pi),(.45,.98,.1))[:2+k%2]):
            pasang('b%d'%(1+(k+i*3)%4),x+dx,y+dy*1.0,Z,r)
            if i<len(o) and o[i]: hidup(o[i],x+dx,y+dy*.86,Z-.02,r,'ngopi')
        k+=1
hidup('jual2',2.6,5.6,Z+.08,0,'meracik'); hidup('tamu3',-.6,-3.6,Z,pi,'diam',[(0,-.6,-9.5),(9,-.6,-1.0),(99,-.6,-1.0)])
# gedung bank di belakang kiri: tanpa nama/logo, hanya bentuk (kaca biru + pita kuning)
N=Batch(); N.box('putihk',-15,-5,8.5,20,0,13); N.box('kacabiru',-14.4,-5.6,8.35,8.5,5,12.2); [N.box('putihk',-14.4,-5.6,8.3,8.36,z,z+.10) for z in (6.8,8.6,10.4)]; [N.box('putihk',x-.05,x+.05,8.3,8.36,5,12.2) for x in np.arange(-13,-6,1.5)]; N.box('kuningl',-15,-5,8.2,8.5,3.9,4.9); N.box('abug',7.8,15,-12,6,0,4.5); N.build('tetangga')
for s_,x,y in ((21,-11.5,3),(22,-12.5,-5),(23,10.5,9)): inst(rimbun(s_,8.5,1.2),(x,y,0),s_,1.15)
for n,x,a,v in (('scoopy',-5.4,1.5,''),('vario',-4.4,1.6,'b'),('nmax',-3.4,1.5,''),('stylo',3.9,1.6,''),('scoopy',4.9,1.55,'b')): motor(n,x,-16.6,Z,a,v)
put_car(5,-19.8,0,0,'rocky',(.62,.02,.03),True)
KAM.update(halaman=((-.6,-13.4,3.9),(.5,0,1.9),17), dekat=((-4.9,-10.9,1.55),(1.6,0,2.6),17), udara=((6.0,-16.5,8.2),(-.6,-4.0,.9),18))
