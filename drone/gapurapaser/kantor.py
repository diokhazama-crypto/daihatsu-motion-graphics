# kompleks perkantoran Kabupaten Paser & RSUD di timur lapangan: letak, ukuran, warna atap dijiplak dari satelit; muka gedung dinas dari foto Dinas Pendidikan (3 lantai, krem, lis cokelat tua, kaca kehijauan)
B=Batch(); zk=ZP+.33; KK=[]; G5=np.random.default_rng(55)
MT.update(krem5=halus_mat('krem5',(.72,.62,.43),(.66,.56,.38),.45,.6,.3,60),cokl=mat('cokl',(.16,.055,.04),.5),kacah=mat('kacah',(.03,.12,.12),.06,spec=1,coat=1),biruat=mat('biruat',(.13,.19,.36),.4,metal=.2),abuat=mat('abuat',(.33,.34,.36),.45,metal=.2))
AM,AT,AO=(.58,.12,.09),(.36,.07,.06),(.55,.20,.12)
def gd(x,y,w,d,n,atap,a=0.,dinding='krem5',lis='cokl',h=3.7,tinggi_=.22):      # w = panjang arah a, d = tebal
    a=math.radians(a); c,s=math.cos(a),math.sin(a); H_=n*h; f=lambda u,v,q:(x+u*c-v*s,y+u*s+v*c,zk+q); KK.append((x,y,math.hypot(w,d)/2+1.5))
    def bx(m,u0,u1,v0,v1,z0,z1): B.add(m,[f(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)])
    bx(dinding,-w/2,w/2,-d/2,d/2,-1.2,H_)
    for k in range(n+1): z0=k*h-(.25 if k else 0); bx(lis,-w/2-.14,w/2+.14,-d/2-.14,d/2+.14,z0,z0+(.5 if k else .7))
    nu,nv=max(2,round(w/5)),max(2,round(d/5))
    for i in range(nu+1): u=-w/2+w*i/nu; [bx(lis,u-.22,u+.22,v-.16,v+.16,0,H_) for v in (-d/2,d/2)]
    for k in range(n):
        for i in range(nu):
            u=-w/2+w*(i+.5)/nu; l=w/nu*.34
            for sg in (-1,1): v=sg*d/2; bx('gputih',u-l-.1,u+l+.1,min(v,v+sg*.07),max(v,v+sg*.07),k*h+1.05,k*h+3.05); bx('kacah',u-l,u+l,min(v,v+sg*.10),max(v,v+sg*.10),k*h+1.15,k*h+2.95); bx('gputih',u-.05,u+.05,min(v,v+sg*.13),max(v,v+sg*.13),k*h+1.15,k*h+2.95)
        for i in range(nv):
            v=-d/2+d*(i+.5)/nv; l=d/nv*.34
            for sg in (-1,1): u=sg*w/2; bx('gputih',min(u,u+sg*.07),max(u,u+sg*.07),v-l-.1,v+l+.1,k*h+1.05,k*h+3.05); bx('kacah',min(u,u+sg*.10),max(u,u+sg*.10),v-l,v+l,k*h+1.15,k*h+2.95)
    if atap=='datar': bx('gputih',-w/2-.2,w/2+.2,-d/2-.2,d/2+.2,H_,H_+.9); bx('abuat',-w/2+.3,w/2-.3,-d/2+.3,d/2-.3,H_+.9,H_+.95); [bx('gputih',u,u+2.2,-1,1.2,H_+.9,H_+2.2) for u in (-w/4,w/5)]
    else: B.hip(x,y,w,d,zk+H_+.2,min(w,d)*tinggi_,a,atap,1.1) if w>=d else B.hip(x,y,d,w,zk+H_+.2,min(w,d)*tinggi_,a+math.pi/2,atap,1.1)
    return f
def serambi(f,u,lebar=9,dalam_=5):      # teras masuk bertiang di sisi barat
    B.add('cokl',[f(u-dalam_,-lebar/2,4.3),f(u,-lebar/2,4.3),f(u,lebar/2,4.3),f(u-dalam_,lebar/2,4.3),f(u-dalam_,-lebar/2,5.1),f(u,-lebar/2,5.1),f(u,lebar/2,5.1),f(u-dalam_,lebar/2,5.1)],[(0,1,5,4),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]); [cap(B,'krem5',f(u-dalam_+.4,v,0),f(u-dalam_+.4,v,4.3),.28,.28,10) for v in (-lebar/2+.5,lebar/2-.5)]
# deretan dinas, utara -> selatan
for x,y,w,d in ((600,-877,46,21),(596,-911,46,19),(592,-944,46,21),(588,-979,46,21),(583,-1031,48,23),(580,-1069,48,23),(572,-1157,48,23),(568,-1195,48,20),(566,-1229,46,18),(560,-1266,46,22)): serambi(gd(x,y,w,d,3,AM),-w/2)
gd(573,-1108,27,25,2,AM,tinggi_=.34)      # Bappeda
[gd(x,y,w,d,2,'datar',0,'gputih','abuat',3.6) for x,y,w,d in ((590,-894,16,11),(590,-961,16,11),(578,-1050,18,13),(570,-1176,18,14),(566,-1212,18,10),(560,-1247,20,14))]
gd(534,-866,46,21,3,AT); gd(532,-901,50,20,3,AT); B.box('krem5',527,541,-892,-876,zk,zk+7)
# pelataran taman berukir, parkir beratap, jalan dalam
P5=lambda m,x0,x1,y0,y1,q=.02: B.quad(m,(x0,y0,zk+q),(x1,y0,zk+q),(x1,y1,zk+q),(x0,y1,zk+q))
P5('betonp',454,632,-998,-852); P5('motif2',455,504,-912,-842,.04); [P5('motif1',*q,.06) for q in ((470,494,-862,-859),(470,494,-900,-897),(466,469,-897,-862),(495,498,-897,-862))]
for r0,r1,m in ((9,8,'motif1'),(4,0.1,'motif1')): [B.quad(m,*[(482+r*math.cos(t_),-880+r*math.sin(t_),zk+.07) for r,t_ in ((r1,a),(r0,a),(r0,c),(r1,c))]) for a,c in zip(np.linspace(0,6.2832,41),np.linspace(0,6.2832,41)[1:])]
CP=[(482,-925,24),(482,-932,24),(529,-930,42),(529,-939,42),(516,-948,18),(541,-949,18),(477,-974,24),(515,-970,18),(539,-973,18),(525,-980,42),(525,-988,42),(529,-1018,26),(529,-1030,26),(529,-1041,26)]
for x,y,w in CP:
    B.quad('sengp',(x-w/2,y-2.7,zk+2.5),(x+w/2,y-2.7,zk+2.5),(x+w/2,y+2.7,zk+3.0),(x-w/2,y+2.7,zk+3.0)); [B.cyl('rangkab',u,y+2,.07,.07,zk,zk+2.9,6) for u in np.arange(x-w/2+.5,x+w/2,5.8)]
    for u in np.arange(x-w/2+1.6,x+w/2-1.4,2.75):
        if G5.random()<.72: put_car(u,y,1.5708*(1 if G5.random()<.6 else -1),zk+.03,('sigra','ayla','granmax','rocky')[G5.integers(4)],((.86,.87,.88),(.45,.46,.48),(.03,.03,.035),(.62,.02,.03),(.86,.50,.02))[G5.integers(5)])
for x in np.arange(506,616,5.): B.quad('sengp',(x,-1011,zk+3),(x+4.6,-1011,zk+3),(x+4.6,-1005,zk+3.3),(x,-1005,zk+3.3)); B.cyl('rangkab',x,-1008,.06,.06,zk,zk+3.1,6)
JK=[([(547,-1006),(545,-1100),(541,-1200),(537,-1303)],6.5),([(613,-1036),(608,-1130),(602,-1230),(597,-1303)],8),([(434,-1306),(520,-1308),(640,-1306),(735,-1303),(762,-1318),(782,-1375),(803,-1445),(818,-1488),(812,-1530),(790,-1600),(776,-1690)],11),([(434,-1300),(434,-1500),(436,-1700)],13)]
def lajur(P,w,m,q):
    P=np.array(P,float)
    for _ in range(2): Q=np.empty((2*len(P)-2,2)); Q[0::2]=P[:-1]*.75+P[1:]*.25; Q[1::2]=P[:-1]*.25+P[1:]*.75; P=np.vstack([P[:1],Q,P[-1:]])
    r=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; e=np.linspace(0,r[-1],max(2,int(r[-1]/3))); P=np.stack([np.interp(e,r,P[:,0]),np.interp(e,r,P[:,1])],1)
    T=np.gradient(P,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]; N=np.stack([-T[:,1],T[:,0]],1)*w/2; zq=[zk+q if kotak(*p,436,790,-1560,-800)<0 else float(tinggi(*p)[0])+.35+q for p in P]
    for k in range(len(P)-1): B.add(m,[(*(P[k]-N[k]),zq[k]),(*(P[k]+N[k]),zq[k]),(*(P[k+1]+N[k+1]),zq[k+1]),(*(P[k+1]-N[k+1]),zq[k+1])],[(0,1,2,3)])
for P,w in JK: lajur(P,w+2,'beton',.03); lajur(P,w,'aspal2',.06); lajur(P,.14,'putihcat',.075)
# taman lingkar & gelanggang
for r,w in ((62,5),(34,4)):
    for a,c in zip(np.linspace(-2.2,1.5,40),np.linspace(-2.2,1.5,40)[1:]): B.quad('betonp',*[(636+q*math.cos(t_),-1140+q*math.sin(t_),zk+.05) for q,t_ in ((r,a),(r+w,a),(r+w,c),(r,c))])
for x,y,w,a in ((640,-1104,24,-42),(649,-1099,24,-42),(630,-1208,28,30),(634,-1219,28,30)): B.obox('sengp',x,y,w,5,zk+2.6,zk+2.8,math.radians(a)); B.obox('rangkab',x,y,w-1,.2,zk,zk+2.6,math.radians(a))
gd(716,-1112,48,25,2,(.17,.24,.44),100,'gputih','abuat',4.); gd(736,-1208,62,24,1,'datar',57,'gputih','abuat',6.); gd(762,-1172,22,20,2,'datar',57,'gputih','abuat'); P5('pasir',700,785,-1260,-1120,.015)
# RSUD Panglima Sebaya
P5('aspal2',452,500,-1520,-1322,.03); P5('betonp',500,700,-1530,-1316,.015)
gd(541,-1333,44,24,2,AO,0,'gputih'); gd(590,-1357,50,21,2,AM,0,'gputih'); gd(638,-1355,46,23,2,AM,90,'gputih'); gd(576,-1414,54,24,3,AT,-50,'krem5'); gd(606,-1430,20,18,2,AT,-50); gd(660,-1408,46,20,4,'datar',0,'gputih','abuat'); gd(658,-1438,42,19,3,AM,0,'gputih'); gd(660,-1472,20,26,2,AO,0,'gputih')
for k,a in enumerate(np.linspace(-58,18,7)): t_=math.radians(a); gd(478+50*math.cos(t_),-1372+50*math.sin(t_),13.5,11,4,'datar',a+90,'gputih','abuat',3.6)      # gedung melengkung pintu utama
for a in np.linspace(188,352,13): t_=math.radians(a); gd(575+47*math.cos(t_),-1447+40*math.sin(t_),12.5,13,1,AO,a+90,'gputih')
gd(500,-1457,26,12,2,'datar',0,'gputih','abuat'); gd(506,-1485,26,22,2,'datar',0,'gputih','abuat'); gd(499,-1532,40,13,1,AT)
for x in (712,738): [gd(x,y,15,13,2,(.22,.28,.40),0,'gputih','abuat',3.3,.3) for y in (-1367,-1386,-1405,-1432,-1452)]
gd(737,-1482,46,15,1,(.42,.43,.44),0,'gputih','abuat',4.5); gd(728,-1540,26,30,2,(.70,.68,.62),10); gd(706,-1600,54,24,2,AT)
for k in range(46):
    x,y=(458+6.2*(k%7)),(-1330-4.8*(k//7)*5); put_car(x,y,1.5708,zk+.045,('sigra','ayla','granmax','rocky')[k%4],((.86,.87,.88),(.45,.46,.48),(.03,.03,.035),(.62,.02,.03),(.30,.17,.07))[G5.integers(5)])
# masjid Darusy Syifaa
B.obox('wall',676,-1336,17,15,zk-1,zk+5.5,.45,(.86,.86,.82)); B.obox('gputih',676,-1336,18.5,16.5,zk+5.5,zk+6,.45); bola(B,'biruat',676,-1336,zk+7,3.8,28,14,-.3); B.cyl('gputih',665,-1326,.9,.7,zk,zk+15,14); bola(B,'biruat',665,-1326,zk+15.3,1.1,16,8,-.3); KK.append((676,-1336,14))
# tiang bendera di halaman dinas
for x,y in ((528,-915),(540,-1157),(515,-1345)): B.cyl('rangkab',x,y,.07,.04,zk,zk+11,8); B.quad('mspbu',(x,y,zk+10.1),(x+1.9,y+.3,zk+10.0),(x+1.9,y+.3,zk+10.7),(x,y,zk+10.8)); B.quad('gputih',(x,y,zk+9.4),(x+1.9,y+.3,zk+9.3),(x+1.9,y+.3,zk+10.0),(x,y,zk+10.1))
B.build('kantor'); KEP.extend(KK); print('kantor',len(KK),'gedung',flush=True)
def jkantor(x,y):      # jarak ke jalan kompleks
    b=np.full(np.shape(x),1e9)
    for P,w in JK:
        for p,q in zip(P,P[1:]): p,q=np.array(p,float),np.array(q,float); u=np.clip(((x-p[0])*(q[0]-p[0])+(y-p[1])*(q[1]-p[1]))/((q-p)@(q-p)),0,1); b=np.minimum(b,np.hypot(x-p[0]-u*(q[0]-p[0]),y-p[1]-u*(q[1]-p[1]))-w/2)
    return b
