# De.Kafe.in, Jl. Untung Suropati (Jone). Ruko satu lantai, pintu lipat hijau, spanduk kertas cokelat selebar muka. Acuan: foto senja Google Maps.
jalan(-13,-6); B=Batch(); Z=.28; H=3.15; X0,X1,YB=-2.45,2.45,7.6; YS=-1.75
MT.update(hijaug=mat('hijaug',(.02,.20,.085),.38,coat=.3), hijaum=halus_mat('hijaum',(.27,.60,.10),(.23,.53,.085),.7,.6), kuningp=mat('kuningp',(.72,.40,.02),.4,coat=.3), birut=halus_mat('birut',(.085,.19,.33),(.065,.15,.27),.6,.75,.3,40), birud=mat('birud',(.018,.026,.16),.55), kraf=halus_mat('kraf',(.66,.37,.20),(.57,.31,.16),9,.75,.4,120), kraft=mat('kraft',(.74,.47,.29),.75), jahit=mat('jahit',(.80,.58,.38),.8), sengc=mat('sengc',(.15,.095,.075),.5), genteng=halus_mat('genteng',(.62,.22,.07),(.52,.17,.05),4,.6), dado=mat('dado',(.035,.033,.036),.5), ubinp=mat('ubinp',(.74,.73,.70),.12,spec=.7))
B.box('semen',-12,12,-6,0,-.1,.08); B.box('semen',X0-.1,X1+.1,-.55,0,0,Z-.12); B.box('ubinp',X0,X1,-.02,YB,0,Z)
[B.box('abud',x-.003,x+.003,0,YB,Z,Z+.002) for x in np.arange(X0+.4,X1,.4)]; [B.box('abud',X0,X1,y-.003,y+.003,Z,Z+.002) for y in np.arange(.4,YB,.4)]
# dinding putih, bagian bawah hitam
for a,c in ((X0-.15,X0),(X1,X1+.15)): B.box('putihd',a,c,0,YB,0,H+.9); B.box('dado',a-.004 if a>0 else a,c if a>0 else c+.004,.02,YB,Z,Z+1.0)
B.box('putihd',X0,X1,YB,YB+.15,0,H+.9); B.box('dado',X0,X1,YB-.004,YB,Z,Z+1.0); B.box('putihd',X0,X1,.05,YB,H,H+.06); B.box('putihd',X0-.15,X1+.15,-.10,.06,2.80,H+.9); [B.box('putihd',a,c,-.10,.06,0,2.80) for a,c in ((X0-.15,X0+.06),(X1-.06,X1+.15))]
B.box('abug',X0-.3,X1+.3,-.2,YB+.2,H+.9,H+.97)
# pintu lipat hijau, rel atas bawah
lipat(B,X0+.06,X0+.58,.0,Z,2.74,'hijaug',8); lipat(B,X1-.58,X1-.06,.0,Z,2.74,'hijaug',8); B.box('hijaug',X0+.05,X1-.05,-.13,.02,2.72,2.80); B.box('logam',X0+.05,X1-.05,-.09,-.04,Z,Z+.012)
# sayap tembok kanan yang miring ke depan + wastafel
V=[(X1+x,y,z) for x in (0,.15) for y,z in ((-.1,0),(-2.0,0),(-2.0,1.75),(-.1,2.95))]; B.add('putihd',V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); B.box('dado',X1-.005,X1+.155,-2.005,-.1,0,1.12)
B.box('abug',X1-.50,X1-.02,-1.25,-.65,.78,.84); [B.box('hitam',x-.015,x+.015,y-.015,y+.015,.08,.78) for x in (X1-.47,X1-.05) for y in (-1.21,-.69)]; B.cyl('logam',X1-.26,-.95,.15,.17,.835,.843,24); cap(B,'logam',(X1-.07,-.95,.84),(X1-.07,-.95,1.08),.012,.012,8); cap(B,'logam',(X1-.07,-.95,1.08),(X1-.22,-.95,1.06),.012,.011,8); B.cyl('kuningl',X1-.12,-.75,.03,.03,.84,.98,12); B.cyl('putihk',X1-.12,-.75,.012,.012,.98,1.03,8)
cap(B,'hijaub',(X1+.02,-2.10,.45),(X1+.02,-2.06,1.75),.012,.012,8); B.box('hijaub',X1-.10,X1+.14,-2.13,-2.06,.42,.50); [cap(B,'kayum',(X1-.09+k*.022,-2.10,.43),(X1-.12+k*.028,-2.13,.10),.007,.005,5) for k in range(11)]
# spanduk kertas cokelat berjahit + rangka
SX0,SX1,S0,S1=-5.3,3.55,2.72,4.42; B.box('kraf',SX0,SX1,YS-.02,YS+.02,S0,S1); [B.box('hitam',SX0,SX1,YS+.02,YS+.06,z-.02,z+.02) for z in (S0+.03,(S0+S1)/2,S1-.03)]; n=int((SX1-SX0)/.16)
for k in range(n): x=SX0+.05+k*.16; [B.box('jahit',x,x+.10,YS-.024,YS-.018,z,z+.014) for z in (S0+.07,S1-.085)]
for x in (SX0+.1,-3.25): B.box('hitam',x-.035,x+.035,YS+.06,YS+.13,0,S1)
for x in (X1+.08,SX1-.02): B.box('kayug' if x<3 else 'kayum',x-.055,x+.055,YS+.06,YS+.17,0,S1+.3)
B.box('abug',SX0,SX1,YS+.05,-.1,S1-.10,S1-.06)
def daun(x,z,a,s):      # motif daun pudar di spanduk
    u=(math.cos(a),math.sin(a)); w=(-u[1],u[0]); cap(B,'kraft',(x,YS-.021,z),(x+u[0]*s,YS-.021,z+u[1]*s),.006,.004,5)
    for k in range(1,6):
        for q in (-1,1):
            b0=(x+u[0]*s*k/6,z+u[1]*s*k/6); d=(u[0]*.55+w[0]*q*.8,u[1]*.55+w[1]*q*.8); L=s*.30*(1-.09*k); e=(-d[1]*L*.22,d[0]*L*.22); P=[b0,(b0[0]+d[0]*L*.5+e[0],b0[1]+d[1]*L*.5+e[1]),(b0[0]+d[0]*L,b0[1]+d[1]*L),(b0[0]+d[0]*L*.5-e[0],b0[1]+d[1]*L*.5-e[1])]; P=[(min(max(p,SX0+.02),SX1-.02),min(max(r,S0+.02),S1-.02)) for p,r in P]; B.add('kraft',[(p,YS-.0225,r) for p,r in P],[(0,1,2,3)])
for p in ((-3.1,3.75,.5,.75),(-5.2,2.85,1.1,.7),(1.55,3.1,1.2,.9),(3.1,2.8,1.9,.6),(-.1,4.25,-2.6,.7),(2.9,4.3,-1.3,.5)): daun(*p)
def garis(P,r=.016,m='birud'): [cap(B,m,(a[0],YS-.03,a[1]),(c[0],YS-.03,c[1]),r,r,6) for a,c in zip(P,P[1:])]
E_=lambda cx,cz,a,b,t0,t1,n=28: [(cx+a*math.cos(t0+(t1-t0)*k/n),cz+b*math.sin(t0+(t1-t0)*k/n)) for k in range(n+1)]
cx,cz=-4.35,3.62; garis(E_(cx,cz,.50,.085,0,2*pi)); garis(E_(cx,cz,.50,.52,pi,2*pi)); garis(E_(cx+.52,cz-.19,.17,.16,-2.0,1.9,16)); garis(E_(cx,cz-.56,.72,.13,0,2*pi)); [garis([(cx+o+.05*math.sin(j*.75),cz+.16+j*.055) for j in range(9)],.014) for o in (-.16,0,.16)]
def keping(x,z,a,b,rot,m,y):      # biji kopi: lonjong pipih
    Q=[(x+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),y,z+a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot)) for t in np.linspace(0,2*pi,30,False)]; B.add(m,Q,[tuple(range(30))])
bx=-.55; keping(bx-.13,3.83,.21,.13,2.1,'kuningl',YS-.026); keping(bx+.10,3.78,.24,.16,.95,'marun',YS-.030); garis([(bx+.10+.03*math.sin(j*1.0)+(j-3)*.045,3.78+(j-3)*.062) for j in range(7)],.008,'kraf'); [garis([(bx+o+.035*math.sin(j*.85),4.06+j*.033) for j in range(8)],.012) for o in (-.05,.05)]
teks('DE.KAFE.IN',-.55,YS-.035,3.17,.42,'birud',.008,.004,lebar=3.1); teks('Jl. Untung Suropati (Jone)  |  Samping Gg. Sulaimana',-.55,YS-.03,2.89,.16,'birud',.002,font='InterDisplay-Medium',lebar=4.1)
B.box('putihk',1.92,3.36,YS-.05,YS-.025,2.93,4.24); [B.box('abud',1.95,3.33,YS-.053,YS-.049,z,z+.006) for z in np.arange(3.05,4.2,.13)]
for s,z in (('CAFE',3.90),('&',3.52),('RESTO',3.12)): teks(s,2.64,YS-.056,z,.27,'birud',.004,font='InterDisplay-Medium')
# papan bundar bercahaya di tiang kanan
pend('bundar',(1,.96,.86),1.6); cap(B,'hitam',(3.98,YS-.02,4.35),(3.98,YS+.18,4.35),.43,.43,40); cap(B,'bundar',(3.98,YS-.03,4.35),(3.98,YS+.19,4.35),.40,.40,40); B.box('hitam',3.5,3.62,YS+.05,YS+.12,4.32,4.38); teks('DE.KAFE.IN',3.98,YS-.045,4.31,.10,'hitam',.004,lebar=.60); B.build('dekafein')
# dalam
B=Batch(); B.box('kayum',-.55,X1-.35,5.2,5.75,Z,Z+1.04); [B.box('kayug',x-.004,x+.004,5.195,5.2,Z+.06,Z+1.0) for x in np.arange(-.45,2.1,.22)]; B.box('kayum',-.62,X1-.28,5.12,5.82,Z+1.04,Z+1.10); B.box('kayug',-.5,1.1,5.5,5.75,Z+1.10,Z+1.24); [B.cyl('kacab',-.4+k*.15,5.60,.035,.045,Z+1.24,Z+1.36,14) for k in range(5)]; mesin(B,.95+.55,5.5,Z+1.10)
B.box('gelapb',-1.75,-.85,YB-.06,YB-.005,Z,Z+2.05); B.box('hitam',-1.82,-.78,YB-.05,YB-.004,Z,Z+2.12); B.cyl('logam',-.95,YB-.09,.025,.025,Z+.98,Z+1.03,10)
for x in (.55,1.55): B.box('kayum',x-.45,x+.45,YB-.05,YB-.004,2.30,2.85); B.box('papanh' if 'papanh' in MT else 'gelapb',x-.40,x+.40,YB-.056,YB-.05,2.35,2.80); [B.box('kertas',x-.30,x-.30+w_,YB-.060,YB-.056,2.70-j*.075,2.715-j*.075) for j,w_ in enumerate((.35,.55,.45,.58,.40))]
B.box('hitam',-.2,.75,YB-.22,YB-.004,1.72,1.75); B.box('hitam',.85,1.7,YB-.22,YB-.004,1.90,1.93); g=random.Random(4); botol(B,-.1,.65,YB-.12,1.75,6,g); [B.cyl('putihd',.95+k*.14,YB-.12,.03,.042,1.93,2.0,14) for k in range(5)]
B.box('kertas',X0+.005,X0+.03,2.3,3.9,1.35,2.55); B.box('kayum',X0+.004,X0+.02,2.25,3.95,1.30,2.60)      # papan putih di dinding kiri
for p in ((X1-.06,2.6),): cap(B,'hitam',(X1,p[1],2.55),(X1-.22,p[1],2.50),.03,.03,10); cap(B,'hitam',(X1-.30,p[1]-.06,2.50),(X1-.36,p[1]-.10,2.48),.20,.20,24); cap(B,'abug',(X1-.37,p[1]-.105,2.478),(X1-.375,p[1]-.11,2.476),.185,.185,24)
for x,y in ((-.75,4.5),(.35,5.3),(1.35,5.3)): gantung(B,x,y,2.25,H); lampu_((x,y,2.12),52,(1,.74,.44),.06)
B.build('dalam'); [lampu_((x,y,H-.15),75,(1,.93,.84),.18) for x,y in ((-1.1,1.6),(1.1,1.6),(0,3.6))]; lampu_((.3,6.7,H-.2),60,(1,.90,.78),.15)
def _bulatp(b): b.cyl('putihk',0,0,.165,.165,.43,.455,26); b.cyl('putihk',0,0,.15,.165,.40,.43,26); [cap(b,'putihk',(.11*math.cos(a),.11*math.sin(a),.43),(.17*math.cos(a),.17*math.sin(a),0),.012,.012,8) for a in (pi/4,3*pi/4,5*pi/4,7*pi/4)]
def _kotakk(t): return lambda b: (b.box('kayum',-.17,.17,-.15,.15,t-.035,t),[cap(b,'kayum',(x*.8,y*.8,t-.03),(x,y,0),.018,.02,8) for x in (-.15,.15) for y in (-.13,.13)],[b.box('kayum',-.13,.13,y-.01,y+.01,t*.35,t*.35+.03) for y in (-.12,.12)])
def _mejaw(m,l): return lambda b: (b.box(m,-l,l,-.34,.34,.70,.745),b.box(m,-l+.05,l-.05,-.29,.29,.62,.70),[b.box(m,x-.03,x+.03,y-.03,y+.03,0,.70) for x in (-l+.06,l-.06) for y in (-.28,.28)])
P_.update(bp=jadi(_bulatp,'bp'),sk=jadi(_kotakk(.46),'sk'),sb=jadi(_kotakk(.72),'sb'),mw=jadi(_mejaw('kayum',.55),'mw'),mh=jadi(_mejaw('hitam',.48),'mh'))
def meja4(m,s,x,y,z,o=(),n=4):
    pasang(m,x,y,z); pasang('hd',x,y,z+.745,.3)
    for i,(dx,dy,r) in enumerate(((-.27,.58,0),(.27,.58,0),(-.27,-.58,pi),(.27,-.58,pi))[:n]):
        pasang(s,x+dx,y+dy,z); i<len(o) and o[i] and hidup(o[i],x+dx,y+dy,z-.02,r,'ngopi')
meja4('mw','sk',-1.55,2.2,Z); meja4('mw','sk',-1.55,4.1,Z,('ngopi1',None,None,'tamu3')); meja4('mw','sk',1.45,3.1,Z,('ngopi3',)); [pasang('sb',x,4.85,Z) for x in (-.3,.3,.9,1.5)]; hidup('jual2',.45,6.35,Z,0,'meracik')
meja4('mh','bp',-1.45,-1.0,.08,(None,'tamu1')); meja4('mh','bp',1.15,-1.15,.08,('ngopi2',None,None,'tamu2'))
# kiri: pagar seng cokelat + rumah hijau berpintu kuning; kanan: lorong semen + tembok biru atap jingga
B=Batch(); seng(B,'sengc',(-4.75,-1.35),(-2.62,-1.35),.08,1.95,.10,.02); B.box('hitam',-4.78,-2.6,-1.33,-1.30,1.9,1.95); B.box('kuningp',-3.0,-2.72,-.25,.02,0,3.6)
B.box('hijaum',-12,-2.72,.5,8,0,3.55); B.box('genteng',-12.4,-2.65,-.2,8.3,3.55,3.66)
for x in (-9.4,-6.1): 
    B.box('kuningl',x-.72,x+.72,.44,.52,.08,2.35); B.box('kuningp',x-.64,x+.64,.42,.46,.10,2.27); B.box('kayug',x-.005,x+.005,.41,.43,.1,2.27)
    for s in (-.33,.33):
        for z0,z1 in ((.25,.80),(.92,1.45),(1.57,2.12)): B.box('kuningl',x+s-.22,x+s+.22,.405,.425,z0,z1); B.box('kuningp',x+s-.17,x+s+.17,.398,.41,z0+.05,z1-.05)
    B.cyl('logam',x+.08,.39,.02,.02,1.12,1.26,10)
for x in (-7.75,-4.3): B.box('kuningl',x-.55,x+.55,.43,.52,1.0,2.2); B.box('gelapb',x-.47,x+.47,.42,.44,1.08,2.12); B.box('kuningl',x-.03,x+.03,.41,.44,1.08,2.12)
for x in np.arange(-10.2,-3,1.0): B.box('putihk',x-.24,x+.24,.44,.52,2.62,2.86); [B.box('coklatd',x-.18+k*.09,x-.14+k*.09,.43,.46,2.66,2.82) for k in range(5)]
B.box('semen',2.6,6.0,0,14,-.05,.085); B.box('birut',6.0,15,-1.2,14,0,4.3); [B.box('birut',5.94,6.02,y-.15,y+.15,0,4.3) for y in (-1.05,2.2,5.5,8.8)]; [(B.box('gelapb',5.97,6.01,y-.4,y+.4,1.5,2.6),B.box('abug',5.95,6.0,y-.46,y+.46,2.6,2.67)) for y in (.6,3.9)]
B.add('genteng',[(5.4,-1.9,4.15),(15.4,-1.9,4.15),(15.4,6,6.1),(5.4,6,6.1),(5.4,-1.9,4.28),(15.4,-1.9,4.28),(15.4,6,6.23),(5.4,6,6.23)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(0,4,7,3)]); B.add('birut',[(6,-1.2,4.25),(6,6,4.25),(6,6,6.1)],[(0,1,2)]); B.build('tetangga')
# lampu spanduk, lorong, teras
for x in (-4.4,-2.2,0,2.4): lampu_((x,YS-1.15,4.85),85,(1,.93,.84),.10,(x,YS,3.45),95)
lampu_((-1.4,-.9,2.55),34,(1,.90,.74),.12); lampu_((1.3,-.9,2.55),34,(1,.90,.74),.12); lampu_((-.3,-6.3,5.2),420,(1,.84,.62),.3,(-.3,-2.6,.2),105); lampu_((4.3,1.5,3.6),60,(1,.85,.62),.12); lampu_((-6.1,-.5,3.1),55,(1,.88,.64),.12)
for n,x,a,v in (('scoopy',-4.5,1.15,''),('vario',-3.55,1.25,'b'),('nmax',-2.6,1.2,''),('stylo',4.5,1.7,'')): motor(n,x,-3.0,.08,a,v)
put_car(6.9,-11.6,0,0,'rocky',(.62,.02,.03),True); inst(TR[1],(3.05,-.5,.08),0,.8)
KAM.update(depan=((.1,-7.6,2.1),(-.25,0,1.95),16), serong=((3.3,-6.6,2.0),(-.75,.2,1.75),16), dalam=((-.35,-.1,1.75),(.15,6,1.35),17))
