# Temu Cafe, Tepian Batang. Ruko putih satu lantai dua lajur: kiri dinding cokelat, kanan merah muda pucat. Acuan: foto malam Google Maps.
jalan(-13,-6); B=Batch(); Z=.30; H=3.55; X0,XM,X1,YB=-5.0,0.,5.0,9.
B.box('semeng',X0-.3,XM,-3.2,0,0,Z-.06); B.box('ubinkr',XM,X1+.3,-3.2,0,0,Z); [B.box('abud',x-.004,x+.004,-3.2,0,Z,Z+.002) for x in np.arange(.5,5.2,.5)]; [B.box('abud',XM,X1+.3,y-.004,y+.004,Z,Z+.002) for y in np.arange(-3,0,.5)]; B.box('semen',-9,9,-6,-3.2,-.1,.10)
B.box('semeng',X0,XM,0,YB,0,Z); B.box('ubinkr',XM,X1,0,YB,0,Z)
for a,c in ((X0-.3,X0+.05),(XM-.22,XM+.22),(X1-.05,X1+.3)): B.box('putihk',a,c,-.12,.2,0,H+.6)
B.box('putihk',X0,X1,-.10,.18,2.95,H+.6); B.box('putihk',X0-.3,X1+.3,-3.0,-.05,H+.02,H+.08)
for k in range(30): y=-3.0+k*.098; B.box('abud',X0-.3,X1+.3,y,y+.008,H+.012,H+.02)      # plafon bilah
B.box('putihk',X0-.45,X1+.45,-3.15,-3.0,H-.15,H+.95); B.box('abug',X0-.5,X1+.5,-3.2,-2.95,H+.95,H+1.02); B.box('abug',X0-.3,X1+.3,-3,YB,H+.9,H+.96); [B.box('putihk',x-.08,x+.08,-3.05,-2.89,0,H) for x in (X0-.2,X1+.2)]
# kusen putih + pintu lipat putih
def kusen(x0,x1,pd):
    B.quad('kacab',(x0,.05,Z),(x1,.05,Z),(x1,.05,2.95),(x0,.05,2.95)); kisi(B,x0,x1,.05,Z+.05,2.92,pd,(),'putihk',.045,.05); B.box('putihk',x0,x1,.0,.10,Z,Z+.16)
kusen(X0+.1,-1.05,(-3.6,-2.2)); B.box('putihk',X0+.1,-1.05,.0,.10,2.33,2.40); cap(B,'logam',(-2.28,-.03,1.2),(-2.28,-.03,1.6),.014,.014,8); kusen(1.05,X1-.1,(2.0,3.0,4.0)); lipat(B,-1.0,-.24,-.05,Z,2.95,'putihk',9); lipat(B,.24,1.0,-.05,Z,2.95,'putihk',9)
lampu_((0,-7,5),260,(1,.90,.78),.4,(0,-3,3.6),110)
# dalam: dua ruang
for a,c,m in ((X0,XM-.05,'coklatd'),(XM+.05,X1,'pinkd')): B.box(m,a,a+.05,.2,YB,Z,H); B.box(m,c-.05,c,.2,YB,Z,H); B.box(m,a,c,YB-.05,YB,Z,H); B.box('putihk',a,c,.2,YB,H-.06,H)
B.box('merahk',-4.2,-.9,YB-.10,YB-.05,Z,2.5); B.box('garisled',-4.2,-.9,YB-.13,YB-.10,2.5,2.56); B.box('putihk',-3.1,-2.1,YB-.3,YB-.08,2.75,3.05); [B.cyl('nyalah',x,YB-.2,.05,.05,1.9,2.08,12) for x in (-3.5,-1.6)]; B.box('gelapb',-.14,-.08,4.2,5.6,1.7,2.5); B.box('hitam',-.35,-.08,.5,.9,2.2,2.75)
B.box('sofac',X0+.08,X0+.65,1.6,6.4,Z,Z+.42); B.box('sofac',X0+.06,X0+.2,1.6,6.4,Z+.42,Z+.95)
B.box('putihk',1.0,1.6,3.4,7.0,Z,Z+1.05); B.box('kayum',.9,1.7,3.3,7.1,Z+1.05,Z+1.10); mesin(B,1.3,5.5,Z+1.10); B.box('putihk',.08,.4,3.2,7.2,2.3,2.34); botol(B,.24,.26,4.,2.34,2,random.Random(1))
for x in (-3.8,-1.6,1.9,3.9):
    for y in (2.,5.5): B.cyl('nyalap',x,y,.07,.07,H-.075,H-.065,18); lampu_((x,y,H-.2),62 if x<0 else 78,(1,.80,.54) if x<0 else (1,.92,.84),.15)
for x in (-2.6,2.6): B.cyl('nyalap',x,-1.5,.10,.10,H,H+.012,20); lampu_((x,-1.5,H-.10),85,(1,.96,.92),.12)
B.build('temu'); 
for x,y,o in ((-3.9,2.4,(None,'ngopi1')),(-3.9,4.6,('tamu3',)),(-1.7,2.6,('tamu1','ngopi2')),(-1.7,5.0,(None,'jual1',None,'tamu2')),(-3.,7.0,())): semeja(x,y,Z,0 if x>-3 else pi/2,'km','ml',4,o)
for x,y,o in ((3.2,2.2,('ngopi3','tamu3')),(4.0,4.8,('tamu2',)),(3.2,7.0,())): semeja(x,y,Z,.0,'km','ml',4,o)
hidup('jual2',.75,5.2,Z,pi/2+pi,'meracik'); hidup('tamu1',2.4,-1.7,Z,.5,'bicara'); hidup('tamu2',3.1,-1.9,Z,-1.0,'bicara')
# papan berdiri + OPEN
q=Batch(); x,y=1.25,-1.15
for a,c in (((x-.45,y-.1,Z),(x-.18,y+.05,1.9)),((x+.45,y-.1,Z),(x+.18,y+.05,1.9)),((x,y+.5,Z),(x,y+.07,1.8))): cap(q,'kayum',a,c,.018,.018,8)
q.box('abug',x-.34,x+.34,y-.05,y-.02,1.0,1.85); q.cyl('abug',0,0,.34,.34,0,.03,32) if False else None; V=[(x+.34*math.cos(pi*k/16),y-.05,1.85+.34*math.sin(pi*k/16)) for k in range(17)]; q.add('abug',V,[tuple(range(17))]); q.build('papanb'); teks('TEMU',x,y-.07,1.72,.17,'hurufputih',.004); teks('OPEN',x,y-.08,1.38,.17,'kuningny',.008)
inst(TR[1],(-5.0,-2.6,Z),0,1.1); inst(TR[2],(4.9,-2.6,Z),1,1.3)
for n,x,a,v in (('scoopy',-4.2,1.5,''),('vario',-3.2,1.6,'b'),('nmax',-2.2,1.5,''),('stylo',3.9,1.6,'')): motor(n,x,-4.3,.10,a,v)
put_car(-7.6,-11.6,0,0,'rocky',(.62,.02,.03),True); N=Batch(); N.box('abud',5.5,13,0,9,0,4.0); N.box('abug',-13,-5.5,0,9,0,3.6); N.build('tetangga')
KAM.update(depan=((.5,-8.2,2.3),(.2,0,1.75),17), serong=((-4.6,-6.4,2.5),(1.0,.5,1.45),18))
