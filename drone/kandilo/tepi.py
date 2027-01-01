# Tepi jalan yang dilewati kamera, dicocokkan titik demi titik dengan Street View: kaki jembatan, trotoar sisi kota, Taman Simpang Lima Putri Petong, ruko belakang taman, Bankaltimtara & Jl. selatan, tembok hijau samping gapura
b=Batch(); AK[0]=b; rt=random.Random(51); g_=lambda d:geser(RS,d if geser(RS,1)[40][1]<RS[40][1] else -d); UNG=(.34,.30,.52); HM=(.36,.60,.40); KRM=(.74,.68,.44)
def rumput_isi(P,n,h=(.25,.55),s=(.9,1.3)):
    X=[p[0] for p in P]; Y=[p[1] for p in P]
    for i in range(n): x,y=rt.uniform(min(X),max(X)),rt.uniform(min(Y),max(Y)); tata.di(list(P),x,y) and inst(rt.choice(RUMPUT),(x,y,.06),rt.random()*6,(rt.uniform(*s),rt.uniform(*s),rt.uniform(*h)))
def led(x,y,a,w=5.4,h=3.9,z=4.6):      # papan LED ungu satu tiang
    f=Muka(b,x-w/2*math.cos(a),y-w/2*math.sin(a),a); K(f,'catv',w/2-.75,w/2+.75,-.75,-.05,0,z,UNG); K(f,'catv',0,w,-.85,0,z,z+h,UNG); K(f,'catv',.32,w-.32,0,.05,z+.32,z+h-.3,(.030,.030,.034)); [K(f,'catv',.32,w-.32,.05,.055,q,q+.012,(.07,.07,.08)) for q in np.arange(z+.5,z+h-.3,.28)]; [K(f,'catv',u,u+.012,.05,.055,z+.32,z+h-.3,(.07,.07,.08)) for u in np.arange(.8,w-.3,.5)]; K(f,'catv',w/2-.78,w/2+.78,-.78,-.02,z*.5,z*.5+.04,(.24,.21,.40)); [K(f,'catv',u-.1,u+.1,-.7,-.15,z-.2,z,(.24,.21,.40)) for u in (.6,w-.6)]
def trotoar(P,w=1.9,st=1.25,z0=.05,z1=.17):      # lembar beton penutup saluran bercelah gelap
    for c,t in jejer(P,st): b.obox('betonk',*c,st-.07,w,z0,z1+rt.uniform(-.012,.012),math.atan2(t[1],t[0])+rt.uniform(-.008,.008))
# ---------------- KAKI JEMBATAN: pilar gapura merah berjendela, pulau pilar, aspal simpang bawah, taman rumput, LED, kaki lima
datar(b,'aspalj',[(-641,-287),(-634,-264),(-624,-251),(-607,-246),(-595,-249),(-587,-262),(-596,-270.5),(-611,-279),(-628,-290)],.058)
for v0,v1,z0,z1 in ((-5.7,-1.5,0,9),(1.5,5.7,0,9),(-1.6,1.6,0,1.0),(-1.6,1.6,3.6,9)): z_=float(zj(158.7))-1.85; c=J(158.7,(v0+v1)/2); b.obox('merahj',c[0],c[1],2.9,v1-v0,z0,min(z1,z_),JSd)
for v0,v1 in ((-5.72,-1.48),(1.48,5.72)): [(lambda c:b.obox('merahp',c[0],c[1],2.94,.05,1.,z_-.3,JSd))(J(158.7,v)) for v in np.arange(v0+.3,v1,.52)]
c=J(158.7,0); b.obox('merahp',c[0],c[1],3.3,11.9,z_-.55,z_,JSd); b.obox('betonk',c[0],c[1],6.4,13.4,.05,.19,JSd)
for v,m in ((-4.6,'hijaum'),(-3.4,'hijaum'),(-2.2,'catv'),(3.6,'catv')): c=J(155.6,v); b.obox(m,c[0],c[1],.62,.55,.19,1.05,JSd,(.62,.33,.22)); b.obox('hitamk',c[0],c[1],.66,.59,1.05,1.12,JSd)
I_=[J(u,v)[:2] for u,v in ((92,-5.6),(122,-5.8),(131,-5.9),(136,-4.6),(138.6,-1.8),(138.6,1.8),(136,4.6),(131,5.9),(122,5.8),(92,5.6))]; datar(b,'betonk',I_,.20); kanstin_bw(b,I_+[I_[0]],.05); I2=[J(u,v)[:2] for u,v in ((92,-4.),(131,-4.2),(135,-2.5),(136.4,0),(135,2.5),(131,4.2),(92,4.))]; datar(b,'tanaht',I2,.225); rumput_isi(I2,420,(.2,.5))
for k in range(6): c=J(rt.uniform(112,126),rt.uniform(-2,2)); [b.obox('betonk',c[0]+rt.uniform(-.2,.2),c[1]+rt.uniform(-.2,.2),2.2,.8,.22+q*.13,.34+q*.13,JSd+rt.uniform(-.4,.4)) for q in range(rt.randint(1,3))]
FR=[J(u,8.6)[:2] for u in np.arange(70,137,3.)]; FR3=np.array([(*p,0) for p in FR]); pita(b,'aspalj',FR3,-2.3,2.3,.056); FL_=[J(u,-9.)[:2] for u in np.arange(70,134,3.)]; pita(b,'aspalj',np.array([(*p,0) for p in FL_]),-3,3,.056)
TR_=[J(u,11.6)[:2] for u in np.arange(74,131,3.)]; trotoar(TR_,1.3); kanstin_bw(b,[J(u,6.1)[:2] for u in np.arange(74,122,3.)],.05)
YD=[J(126,12.4)[:2],J(84,12.4)[:2],(-601,-205),(-589.5,-240),(-601.5,-245)]; datar(b,'tanaht',YD,.05); rumput_isi(YD,520,(.25,.8))
f=Muka(b,-620.,-219.5,.33); blk(f,0,16,-8,0,0,3.3,(.78,.76,.72)); K(f,'catv',0,16,0,.03,0,.7,(.10,.19,.16)); gmuka(Muka(b,-604.9,-214.3,.33+math.pi/2),0,7.6,3.3,1.7,16,.7,(.27,.11,.07),(.72,.70,.66),'seng_r','kayup',.5); [jendela(f,u,1.05,1.2,1.3,3) for u in (2.6,7.8,13)]; K(f,'kayutua',5,5.9,0,.05,.1,2.2); kanopi(f,-3.6,-.2,2.7,2.6,(.45,.46,.46),turun=.35); ac(f,10.4,2.3)
f=Muka(b,-601.5,-229.5,-1.22); petak(f,[(0,4.4,'kain',(.78,.56,.07)),(4.4,8.8,'makan',(.78,.56,.07))],6,3.1,2.8); blk(f,0,8.8,-6,0,3.1,3.7,(.78,.56,.07)); kanopi(f,-.3,9.1,3.3,2.3,(.42,.12,.07),turun=.5); atapg(f,8.8,6,3.7,1.1,.5,(.30,.13,.08),'seng_r'); g=Muka(b,*f.P(8.8,0,0)[:2],-1.22+math.pi/2); jendela(g,1.7,1.0,1.2,1.3,3); K(g,'kayutua',3.9,4.8,0,.05,.1,2.2); K(g,'catv',0,6,0,.02,0,.6,(.45,.26,.05)); ac(g,1.8,2.7); [mejakursi(g,u,1.6) for u in (1.6,4.4)]
tanam(MANGGA,-583.5,-239,1.15,.05); tanam(RB[1],-604,-243.4,.55); tanam(FOX[1],-606,-222,.7); tiang_papan(Muka(b,-608.5,-246,.6),0,0,'suplemen' if 0 else 'buka24',.01,.3) if 0 else None
# taman sisi sungai: rumput, jalan setapak ke tugu, lempeng beton, pagar gelombang biru, LED ungu
TMK=[(-588.5,-266.5),(-596.5,-272.2),(-584.5,-301.5),(-576,-296),(-566,-288),(-585,-270)]; datar(b,'rumputl',TMK,.17)
def rumput_siring(x0,x1,d0,d1):
    Q_=[s for s in ST if x0<s[0][0]<x1]
    for (p,n,L,_),(q,o,M_,_) in zip(Q_[:-1],Q_[1:]): b.add('rumputl',[(*(p+n*d0),.185),(*(p+n*min(d1,L-3.3)),.185),(*(q+o*min(d1,M_-3.3)),.185),(*(q+o*d0),.185)],[(0,1,2,3)],[[tuple(v) for v in (p+n*d0,p+n*d1,q+o*d1,q+o*d0)]])
rumput_siring(-589,-546,2.0,99); rumput_siring(-546,-498,2.0,5.2)
for i in range(2400):
    s=ST[rt.randrange(len(ST))]; d=rt.uniform(2.2,16 if s[0][0]<-546 else 5.); -589<s[0][0]<-498 and d<s[2]-3.5 and inst(rt.choice(RUMPUT),(*(s[0]+s[1]*d),.16),rt.random()*6,(1.1,1.1,rt.uniform(.18,.38)))
p0=np.array((-574.5,-263.0)); d_=np.array((-563.5,-272.5))-p0; ln=np.linalg.norm(d_); d_/=ln; o_=np.array((-d_[1],d_[0])); datar(b,'ubinp',[tuple(p0+o_*1.5),tuple(p0-o_*1.5),tuple(p0-o_*1.5+d_*ln),tuple(p0+o_*1.5+d_*ln)],.20); bubut(b,'ubinp',-563.5,-272.5,[(7.2,.1),(7.2,.21),(0,.215)],40); b.obox('hijaumt',*(p0+d_*3),1.,1.3,.2,.95,math.atan2(d_[1],d_[0])); inst(SEMAK_K,(*(p0+d_*3),.9),.4,(.7,.7,.6))
for k in range(13):
    p,q=[np.array(J(160+e*1.9,8.6)[:2]) for e in (k,k+1)]; b.quad('catv',(*p,.2),(*q,.2),(*q,1.35+.25*math.sin(k*1.1+1.1)),(*p,1.35+.25*math.sin(k*1.1)),None,(.05,.20,.50)) if 0 else b.add('catv',[(*p,.2),(*q,.2),(*q,1.35+.25*math.sin(k*1.1+1.1)),(*p,1.35+.25*math.sin(k*1.1))],[(0,1,2,3)],None,(.10,.30,.56)); cap(b,'putih',(*p,.1),(*p,1.7),.05,.05,8)
for x,y,s in ((-592.3,-270.3,.85),(-588.8,-273,.6),(-578,-275,.62),(-571,-279.5,.5),(-553,-262,.72),(-556,-271,.5),(-581,-284,.5)): tanam(RB[int(-x*7)%len(RB)],x,y,s*1.25,.15)
led(-585.6,-267.2,2.15); [lampu_taman(x,y,.17) for x,y in ((-576,-268),(-568,-262.5),(-553,-256.5))]
for x0,y0,x1,y1 in ((-590,-277,-586,-286),(-585.5,-288,-582,-296)): a=math.atan2(y1-y0,x1-x0); b.obox('betonk',(x0+x1)/2,(y0+y1)/2,math.hypot(x1-x0,y1-y0),2.6,.17,.24,a)
kanstin_bw(b,[(-584.5,-265.6),(-590,-268),(-596.5,-271.2)],.05); kanstin_bw(b,[(-611,-279.3),(-628,-290.4),(-646,-301.5)],.05); trotoar(np.array([(-612,-280.6),(-629,-291.7),(-646.5,-302.8)]),1.7)
# kaki lima sisi barat jembatan: pagar seng marun, gerobak, payung polos
PG_=np.array([(-609.5,-283.4),(-627.5,-294.6),(-647.,-306.8)]); k=0
for c,t in jejer(PG_,.82): b.obox('seng_r',*c,.80,.05,.05,1.95+.10*(k%4==0),math.atan2(t[1],t[0]),(.23,.045,.085)); k+=1
datar(b,'rumputl',[(-610,-284),(-648,-308),(-634,-334),(-596,-306)],.045); rumput_isi([(-610,-284),(-648,-308),(-634,-334),(-596,-306)],900,(.3,.9))
for k,(x,y,cp) in enumerate(((-615.,-281.2,(.16,.32,.55)),(-619.6,-284.2,(.72,.72,.70)),(-624.4,-287.1,(.66,.12,.14)),(-630.6,-291.,(.10,.38,.24)),(-635.3,-293.9,(.70,.70,.68)),(-640.,-296.8,(.62,.34,.38)))):
    a=.56+math.pi; f=Muka(b,x,y,a); gerobak(f,-.8,.1,((.62,.10,.12),(.72,.72,.70),(.60,.20,.25))[k%3]); z=2.15; b.cyl('galv',*f.P(0,-1.5,0)[:2],.03,.03,0,z+.45,6); c=f.P(0,-1.5,0); V=[(c[0]+1.35*math.cos(q),c[1]+1.35*math.sin(q),z) for q in np.linspace(0,2*math.pi,9)[:-1]]; b.add('catv',V+[(c[0],c[1],z+.5)],[(i,(i+1)%8,8) for i in range(8)],None,cp); [b.add('catv',[V[i],V[(i+1)%8],(*V[(i+1)%8][:2],z-.16),(*V[i][:2],z-.16)],[(0,1,2,3)],None,cp) for i in range(8)]; orang(('jual1','jual2')[k%2],*f.P(.9,-1.9,0)[:2],.1,a+math.pi,'bicara'); k%2 and orang(('tamu1','tamu2','tamu3')[k%3],*f.P(.2,1.3,0)[:2],.1,a,'bicara')
# deretan kios sisi utara jalan, barat jembatan
f=Muka(b,-661.,-283.5,.50); q=0
for w,tm,cd,ca,gm in ((6.2,'sembako',(.40,.17,.12),(.34,.13,.08),True),(5.4,'kain',(.50,.45,.36),(.40,.15,.09),False),(6.,'motor',(.10,.28,.42),(.45,.46,.46),False),(5.2,'makan',(.08,.24,.46),(.10,.22,.42),False),(5.6,'sembako',(.28,.20,.14),(.33,.15,.10),False),(4.2,'makan',(.09,.30,.42),(.42,.43,.43),False)): warung(geser_f(f,q,0),w-.15,7,tm,cd,ca,None,2.2,gm=gm); q+=w
trotoar(np.array([f.P(-2,2.9,0)[:2],f.P(33,2.9,0)[:2]]),1.5); kanstin_bw(b,[f.P(-2,3.8,0)[:2],f.P(34,3.8,0)[:2]],.05); tanam(MANGGA,-630.5,-258.5,1.35,.05); [motor(JM[k%7][0],*f.P(4+k*4.3,2.7,0)[:2],.17,.5+math.pi/2+rt.uniform(-.2,.2),JM[k%7][1]) for k in range(7)]
b.build('kaki_jembatan',True,('galv','merahp','hijaum'))
# ---------------- TROTOAR sisi kota sepanjang siring + kanstin; bendera & pot di median
b=Batch(); AK[0]=b; G9=g_(-10.75); i_=lambda a,c:[i for i in range(len(RS)) if a<RS[i][0]<c]
for a,c in ((-584,-505),(-493,-398)): trotoar(G9[i_(a,c)],2.3); a==-584 and kanstin_bw(b,g_(-9.32)[i_(a,-500)],.05)
pitak('tanaht',g_(-11.9)[i_(-584,-505)],g_(-13.5)[i_(-584,-505)],.045)
for x in (-566,-530,-472,-434):
    i=min(range(len(RS)),key=lambda k:abs(RS[k][0]-x)); t=(RS[i+1]-RS[i])[:2]; t/=np.linalg.norm(t); a=math.atan2(t[1],t[0]); b.obox('batub',*RS[i][:2],1.3,1.1,.1,.75,a); b.obox('putih',*RS[i][:2],1.45,1.25,.75,.85,a)
    for s_ in (-1,1): c=RS[i][:2]+t*s_*1.35; b.obox('batub',*c,1.25,1.0,.1,.45,a); b.obox('hijaum',*c,1.4,1.15,.45,.55,a); bendera(b,*c,5.6,rt.uniform(.3,.8))
# gerbang parkir siring: palang oranye & atap putih
for x in (-527.,-505.): p,a=titik(x,3.4); f=Muka(b,*p,a); [K(f,'oranye',u,u+.35,-.2,.2,.16,1.35) for u in (-2.6,2.3)]; K(f,'putih',-2.3,2.3,-.04,.04,1.0,1.1); [K(f,'putih',u,u+.1,-1,-.9,.16,2.9) for u in (-2.8,2.8)]; K(f,'putih',-3.2,3.2,-1.8,.9,2.9,3.02)
b.build('tepi_siring',True,('galv',))
# ---------------- TAMAN SIMPANG LIMA PUTRI PETONG: pagar batu berkepala hijau, teralis krem, perdu asoka, LED, pos, tembok mural
b=Batch(); AK[0]=b; LU_=tata.halus(tata.TAMAN[:7],1.5); WLT=(.47,.37,.27)
def luar(P,d): t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.column_stack([t[:,1],-t[:,0]]); n=n if (n[len(P)//2]@(P[len(P)//2]-np.array((-370,-45))))>0 else -n; return P+n*d
trotoar(luar(LU_,1.7),2.4); kanstin_bw(b,luar(LU_,3.05),.05); TT_=jejer(LU_,3.7)
for k,(c,t) in enumerate(TT_):
    a=math.atan2(t[1],t[0]); b.obox('tembok',*c,.75,.62,0,1.25,a,WLT); b.obox('hijaum',*c,.24,.66,.35,1.15,a) if 0 else b.obox('catv',*c,.22,.66,.3,1.1,a,(.78,.74,.52)); [b.obox('catv',*c,.84+e*.1,.72+e*.1,1.25+e*.13,1.36+e*.13,a,HM) for e in range(3)]
    if k==len(TT_)-1 or k in (3,): continue
    d,_=TT_[k+1]; d=np.array(d); c=np.array(c); m_=(c+d)/2; L=np.linalg.norm(d-c)-.75; a=math.atan2(*(d-c)[::-1]); f=Muka(b,*(m_-np.array((math.cos(a),math.sin(a)))*L/2),a); K(f,'tembok',0,L,-.15,.15,0,.62,WLT)
    [K(f,'catv',0,L,-.03,.03,z,z+.06,KRM) for z in (.72,1.30)]; [K(f,'catv',u,u+.03,-.015,.015,.72,1.32,KRM) for u in np.arange(.05,L,.14)]
    for u in np.arange(.4,L,.55):
        c_=luar(np.array([f.P(u-.1,0,0)[:2],f.P(u,0,0)[:2],f.P(u+.1,0,0)[:2]]),.42)[1]; inst(SEMAK_K,(*c_,.12),a,(.36,.55,rt.uniform(.45,.75)))
        for q in range(7): x,y=c_[0]+rt.uniform(-.35,.35),c_[1]+rt.uniform(-.3,.3); z=rt.uniform(.5,.85); b.add('catv',[(x-.05,y,z),(x,y-.05,z+.03),(x+.05,y,z),(x,y+.05,z+.03)],[(0,1,2,3)],None,(.70,.16,.03))
def ke_luar(c,t): a=math.atan2(t[1],t[0]); n=np.array((math.sin(a),-math.cos(a))); return a if n@(np.array(c)-np.array((-370,-45)))>0 else a+math.pi
c=np.array((-383.3,-31.)); a=ke_luar(c,(.76,.65)); f=Muka(b,*c,a); led(c[0]+3.2*.62,c[1]-3.2*.78,a,5.2,3.7,4.7)
K(f,'catv',-3.3,3.3,.0,.35,0,.35,HM); E=[(-2.,.35),(2.,.35),(2.35,1.35)]+[(2.35*math.cos(q),1.35+.62*math.sin(q)) for q in np.linspace(.2,math.pi-.2,12)]+[(-2.35,1.35)]; f.poli('catv',[(u*1.05,z*1.03) for u,z in E],.36) if 0 else None; f.b.add('catv',[f.P(u*1.06,.30,.3+(z-.3)*1.06) for u,z in E],[tuple(range(len(E)))],None,HM); f.poli('putih',E,.36); tulis('TAMAN SIMPANG LIMA','hitamk',f,-1.66,1.18,.22,.37,.03,'r'); tulis('PUTRI PETONG','hitamk',f,-1.62,.66,.36,.37,.03,'r')
for s_ in (-1,1): [K(f,'catv',s_*u-.07,s_*u+.07,.1,.3,.35,1.35-.1*k,(.03,.03,.035) if k%2 else (.8,.8,.77)) for k,u in enumerate((2.6,2.85,3.1,3.35))]
f=Muka(b,-358.6,-19.9,ke_luar((-360,-20),(1,.1))); blk(f,-1.9,1.9,-3.2,-.3,0,2.7,(.76,.68,.50)); K(f,'catv',-2.3,2.3,-3.5,.5,2.7,2.95,HM); [K(f,'tembok',s_*1.25-.55,s_*1.25+.55,-.3,.15,0,2.7,(.78,.70,.52)) for s_ in (-1,1)]; [K(f,'catv',s_*1.25-.25,s_*1.25+.25,.15,.18,1.2,2.1,HM) for s_ in (-1,1)]; [K(f,'gelapm',s_*1.25-.15,s_*1.25+.15,.18,.19,1.3,2.0) for s_ in (-1,1)]; K(f,'gelapm',-.68,.68,-.3,-.28,.1,2.6)
[tanam((MANGGA,KETAPANG)[k%2],x,y,s,.1) for k,(x,y,s) in enumerate(((-373.2,-25.5,.72),(-358.6,-33,.95),(-355.6,-42,.95),(-387.2,-43,.85),(-387,-50.5,.75),(-385.5,-59.5,.95)))]
MU=[((-385.5,-69.6),(-373.,-66.5)),((-373,-66.5),(-368,-70.2)),((-368,-70.2),(-359,-66)),((-359.,-66),(-353.2,-50.)),((-353.2,-50.),(-356.6,-24))]
for (x0,y0),(x1,y1) in MU:      # tembok mural biru: langit, bukit, rumah panggung, orang
    L=math.hypot(x1-x0,y1-y0); a=math.atan2(y1-y0,x1-x0); n=np.array((math.sin(a),-math.cos(a))); flip=(n@(np.array((-371,-45))-np.array((x0,y0))))<0; f=Muka(b,*((x1,y1) if flip else (x0,y0)),a+(math.pi if flip else 0)); K(f,'tembok',0,L,-.2,0,0,2.5,(.20,.42,.60)); K(f,'betonm',-.05,L+.05,-.24,.06,2.5,2.62); u=0.
    for z0,c_ in ((1.35,(.15,.33,.44)),(.95,(.10,.25,.28)),(.5,(.055,.15,.13))):      # tiga lapis bukit & hutan mural, bayangannya sudah pudar
        g_r=np.random.default_rng(int(L*10+z0*100)); U=np.linspace(0,L,max(8,int(L/.45))); Z=z0+.28*np.sin(U*.55+z0*9)+.14*np.sin(U*1.7+z0*4)+g_r.normal(0,.045,len(U)); d_w=.004+.004*(1.4-z0)
        for q in range(len(U)-1): f.b.add('catv',[f.P(U[q],d_w,0),f.P(U[q+1],d_w,0),f.P(U[q+1],d_w,Z[q+1]),f.P(U[q],d_w,Z[q])],[(0,1,2,3)],None,tuple(v*g_r.uniform(.86,1.12) for v in c_))
b.build('taman_petong',True,('galv',))
# ---------------- belakang taman: gedung putih berlis toska, kios gang, ruko tiga lantai tua & gedung abu tinggi
b=Batch(); AK[0]=b; TS=(.11,.25,.27); PTB=(.76,.79,.80); H=11.6; x0,x1,y0,y1=-353.,-342.,-82.,-66.5; dd(x0,x1,y0,y1,0,H,PTB); dak(x0,x1,y0,y1,H,3,31)
for f,W in ((Muka(b,x0,y1,-math.pi/2),16.),(S_(x1,y1),11.)):
    n=round(W/3.7); [K(f,'catv',k*W/n-.14,k*W/n+.14,0,.08,0,H+.5,TS) for k in range(n+1)]; [K(f,'catv',0,W,0,.09,z,z+.24,TS) for z in (3.6,7.3,11.3)]
    for k in range(n):
        u=(k+.5)*W/n; [jendela(f,u,z,.8,1.6,2,0,TS) for z in (4.6,8.1)]; [f.b.add('catv',[f.P(u+e+.14*math.cos(q),.02,zc+.18*math.sin(q)) for q in (0,1.57,3.14,4.71)],[(0,1,2,3)],None,TS) for e in (-1,-.5,0,.5,1) for zc in (6.95,10.9)]
f=Muka(b,-348.6,-50.,math.pi/2); q=0
for w,tm,cd,ca in ((6.,'makan',(.34,.25,.18),(.36,.15,.09)),(6.,'sembako',(.28,.24,.20),(.45,.45,.44)),(5.5,'makan',(.42,.30,.20),(.33,.13,.08)),(6.,'kain',(.20,.27,.34),(.42,.43,.43))): warung(geser_f(f,q,0),w-.15,6,tm,cd,ca,None,1.6,H=3.1); q+=w
lantai('tanaht',-347.5,-341.2,-70,-17.5,.05); f=S_(-349.2,-21.2); warung(f,6.4,4.8,'makan',(.12,.22,.40),(.12,.24,.44),None,2.2,H=3.0); gerobak(f,1.2,2.6,(.70,.70,.66)); mejakursi(f,4.6,2.2); kanopi(S_(-341.4,-21),0,6.,2.9,2.4,(.45,.45,.44),turun=.4); f=S_(-341.5,-21); K(f,'catv',0,6,-.1,0,2.9,4.2,(.10,.24,.50)); trotoar(np.array([(-356,-18.),(-325,-17.4)]),1.8); [motor(JM[k][0],-343.5-k*1.1,-19.2,.17,1.4+k*.1,JM[k][1]) for k in range(3)]
x0,x1=-340.8,-323.; TUA=(.66,.64,.58); dd(x0,x1,-70,-47.5,0,10.2,TUA); dd(x0+.6,-331,-47.5,-34.6,0,18.2,(.62,.64,.68)); dak(x0+.6,-331,-47.5,-34.6,18.2,4,33); dd(-331,x1,-47.5,-35,0,10.2,TUA); atapg(Muka(b,x1,-47.5,math.pi/2),12.5,8,10.2,1.6,.6,(.34,.33,.32),'seng_r'); datar(b,'aspalj',[(-323,-14),(-313.5,-14),(-313,-64),(-321.5,-64)],.053); trotoar(np.array([(-312,-20.),(-271,-20.9)]),1.7); trotoar(np.array([(-322.2,-21),(-321.8,-66)]),1.5); tanam(FOX[0],-315.,-25,1.25,.05); tanam(FOX[1],-314.,-31,1.1,.05)
for f,W,ti in ((Muka(b,x0,-47.5,-math.pi/2),22.5,0),(Muka(b,x1,-70,math.pi/2),35.,1)):
    n=round(W/4.5); w=W/n
    if ti: petak(f,[(k*w,(k+1)*w,('motor','elektronik','sembako','kain','cat')[k%5],TUA) for k in range(n)],.1,3.25,.05) if 0 else [etalase(f,k*w+.5,(k+1)*w-.5,1.2) for k in range(n)]; [(K(f,'gelapm',k*w+.3,(k+1)*w-.3,0,.03,.15,2.9),K(f,'lampt',k*w+1,(k+1)*w-1,.03,.08,2.6,2.7),rak(f,k*w+.5,(k+1)*w-.5,.2,.2+.55*0,('motor','elektronik','sembako','kain','cat')[k%5])) for k in range(n)]; kanopi(f,0,W,3.3,2.2,(.42,.42,.41),turun=.4)
    for l,z in enumerate((3.5,6.85)):
        balkon(f,0,W,z,1.2,gaya=1); [(jendela(f,(k+.34)*w,z+.95,1.5,1.35,3,0,(.20,.15,.11)),K(f,'kayutua',(k+.75)*w-.42,(k+.75)*w+.42,0,.05,z+.08,z+2.2)) for k in range(n)]; [K(f,'tembok',k*w-.12,k*w+.12,0,1.2,z,z+3.3,TUA) for k in range(n+1)]
    kanopi(f,-.3,W+.3,10.2,1.5,(.30,.17,.12),'genteng',tiang=False,turun=.4)
atapg(Muka(b,x1,-70,math.pi/2),22.5,17.8,10.2,2.4,.6,(.34,.33,.32),'seng_r'); parabola(x0+2,-66,11,2.4); parabola(x0+1.6,-52,11,2.7)
for f,W in ((Muka(b,x0+.6,-34.6,-math.pi/2),12.9),(S_(-331,-34.6),9.2)): [K(f,'gelapm',u-.1,u+.1,0,.02,z,z+.1) for u in np.arange(1,W,1.5) for z in (5,8.6,12.2,15.6)]; [jendela(f,W*.8,z,1.1,1.2,2) for z in (4,7.6,11.2,14.6)]; K(f,'catv',W*.35,W*.35+.09,0,.1,0,18,(.72,.72,.70))
b.build('belakang_taman',True,('galv','hitamk'))
# ---------------- BANKALTIMTARA: empat lantai panel putih, kaca pita biru, lantai bawah parkir, pagar abu rel biru
b=Batch(); AK[0]=b; a=math.pi/2+.145; f=Muka(b,-212.5,-101.,a); W,D=40.,42.; PB2=(.74,.76,.79); AB2=(.34,.36,.40)
blk(f,0,W,-D,-8,0,4.1,(.45,.46,.48)); blk(f,0,W,-D,0,4.1,16.6,PB2); K(f,'catv',-.5,W+.5,-D-.5,.5,16.6,17.5,AB2); K(f,'catv',-.3,W+.3,-.2,.35,3.9,4.5,AB2); [K(f,'catv',u-.45,u+.45,-1,-.1,0,4.1,PB2) for u in np.linspace(.6,W-.6,7)]; K(f,'gelapm',0,W,-7.98,-7.95,0,4.)
[K(f,'catv',0,W,0,.01,z,z+.035,(.58,.60,.63)) for z in np.arange(5.2,16.6,1.25)]; [K(f,'catv',u,u+.035,0,.01,4.5,16.6,(.58,.60,.63)) for u in np.arange(2,W,2.)]
for z in (5.3,9.2,13.1): [tirai(f,'kacabr',u0,u1,z,z+2.5,.06,4,2,(.20,.24,.30)) for u0,u1 in ((3,10.5),(12,19.5))]; [tirai(f,'kacabr',u,u+3.,z+1.1,z+1.75,.06,3,1,(.20,.24,.30)) for u in (23.5,28,32.5)]
g=Muka(b,*f.P(0,-D,0)[:2],a-math.pi/2); [tirai(g,'kacabr',u,u+7.5,z,z+2.5,.06,4,2,(.20,.24,.30)) for z in (5.3,9.2,13.1) for u in (3,13,23,32.5)]; [K(g,'emas',u,u+.5,.05,.25,4.5,16.6) for u in (20.9,21.7)]; K(g,'catv',10,32,0,7,4.1,4.9,PB2); [K(g,'catv',u-.3,u+.3,6,6.6,0,4.1,PB2) for u in (10.6,17.5,24.5,31.4)]
tulis('bankaltimtara','kacabr',f,13.5,17.7,1.25,.0,.2,'s',.02); f.poli('kacabr',[(18.2,19.4),(19.,20.2),(19.8,19.4),(19.,18.95)],.1); dak(-250,-226,-92,-72,17.5,7,41)
lantai('aspalj',-211,-182,-100.5,-59,.05); BL=(.06,.16,.46)
for P0,P1 in (((-180.6,-97.5),(-183.6,-62.)),((-211.5,-105.5),(-181.5,-98.8))):
    P0,P1=np.array(P0),np.array(P1); L=np.linalg.norm(P1-P0); a_=math.atan2(*(P1-P0)[::-1]); h=Muka(b,*P0,a_); K(h,'tembok',0,L,-.2,.05,0,.95,(.56,.59,.66)); n=round(L/6); [(K(h,'tembok',u-.3,u+.3,-.35,.2,0,2.2,(.56,.59,.66)),K(h,'catv',u-.36,u+.36,-.41,.26,2.2,2.34,BL)) for u in np.linspace(0,L,n+1)]; [cap(b,'biru',h.P(0,-.08,z),h.P(L,-.08,z),.035,.035,6) for z in (1.15,1.45,1.75)]; [inst(SEMAK_K,h.P(u,-1.1,.05),a_,(1.,.8,1.25)) for u in np.arange(1,L,2.1)]; trotoar(np.array([h.P(0,1.35,0)[:2],h.P(L,1.35,0)[:2]]),1.8)
for x in (-206,-199,-192): [b.box('putih',x-.05,x+.05,-66-k*3-.0,-63.4-k*3,.053,.058) for k in range(0)]
[put_car(x,y,a_,.06) for x,y,a_ in ((-196,-70,.1),(-196,-76.5,.1),(-196.2,-83,.1),(-205,-73,.1),(-205,-79,.1),(-205,-88,.1),(-190,-92,1.6))]; [tanam(FOX[k%3],x,y,.9,.05) for k,(x,y) in enumerate(((-186,-66),(-185,-75),(-184.5,-84),(-184,-93)))]
# seberangnya: Bintang Jaya, Photo Express, deretan ruko beratap merah; kios sisi jalan & deretan menghadap jalan sungai
g=Muka(b,-168.,-41,-math.pi/2); K(g,'catv',.3,4.,.25,.3,2.25,3.05,(.16,.15,.15)); tulis('BINTANG JAYA','putihj',g,.62,2.45,.36,.3,.05,'s'); K(g,'catv',6.4,8.9,.9,1.02,3.35,4.2,(.05,.16,.24)); tulis('Photo Express','putihj',g,6.55,3.62,.30,1.02,.04,'s'); [barang(g,u,u+1.3,1.55,1.85,z+.03,.30,PAL['kain'],(.07,.16)) for u in (.4,2.7) for z in (.5,1.,1.5)]; r9=random.Random(9); [K(g,'catv',0,13,.01,.035+.012*(i%2),z,z+.17,tuple(v*r9.uniform(.75,1.3) for v in (.33,.32,.30))) for i,z in enumerate(np.arange(3.12,6.85,.18))]; [jendela(g,u,4.6,1.,1.3,2,.05,(.22,.19,.16)) for u in (4.6,10.4)]; [K(g,'catv',u,u+.34,2.0,2.02,1.35,2.0,c) for u,c in ((.35,(.42,.12,.16)),(.8,(.14,.22,.38)),(3.1,(.55,.46,.30)),(3.6,(.24,.36,.28)))]; [K(g,'galv',u,u+1.3,1.45,1.95,z,z+.03) for u in (.4,2.7) for z in (.5,1.,1.5)]
q=0; datar(b,'aspalj',[(-189,-40),(-171.6,-40),(-170.6,-56),(-163.4,-95),(-163,-101),(-180,-101),(-178.3,-95),(-181.6,-62),(-182.5,-56)],.054); f=Muka(b,-167.4,-54.6,-math.pi/2+.19)
for k,(w,tm,c,ca) in enumerate(((6.,'kosmetik',(.20,.46,.42),(.33,.10,.07)),(7.,'kain',(.72,.70,.64),(.42,.12,.08)),(7.,'elektronik',(.80,.79,.76),(.42,.12,.08)),(7.,'sembako',(.74,.66,.50),(.42,.12,.08)),(7.5,'makan',(.70,.58,.42),(.33,.17,.12)))):
    h=geser_f(f,q,0); rk(h,w-.1,15,[(0,w/2,tm,c),(w/2,w-.1,tm,c)],2,[(w*.28,1.5,1.4,3),(w*.72,1.5,1.4,3)],6.8,c,(ca,'seng_r',2.)); atapg(h,w,15,6.8,2.2,.7,ca,'seng_r'); ac(h,w*.5,4.); q+=w
trotoar(np.array([f.P(0,3.0,0)[:2],f.P(q,3.0,0)[:2]]),1.6)
q=0; f=U_(-158.5,-92.5)
for k in range(11): w=(6.4,5.6,7.)[k%3]; warung(geser_f(f,q,0),w-.15,(20,16,24)[k%3],('makan','sembako','kain','motor')[k%4],((.44,.36,.28),(.62,.58,.50),(.30,.38,.34),(.52,.34,.24))[k%4],((.30,.09,.08),(.40,.15,.10),(.46,.46,.45),(.26,.10,.10))[k%4],None,2.3,H=3.3+.5*(k%2)); q+=w; (q>62) and None
f=Muka(b,-185.2,-57.,math.pi/2); warung(f,10.5,7,'makan',(.30,.22,.17),(.38,.15,.08),None,2.4,H=3.1); warung(geser_f(f,10.7,0),8.,7,'sembako',(.34,.28,.22),(.44,.44,.42),None,2.2,H=3.1); [gerobak(f,u,2.9,c) for u,c in ((1.,(.55,.16,.12)),(6.,(.72,.70,.55)),(12.,(.20,.40,.50)))]; blk(f,1,12,-15,-7,0,6.6,(.50,.48,.44)); atapg(geser_f(f,1,-7),11,8,6.6,1.6,.6,(.26,.12,.08),'genteng')
# ---------------- jalan gapura: tembok hijau lengkung kembar, dinding beton berpipa, rumah papan
f=Muka(b,-85.2,-97.5,math.pi/2); L=58.; LM=(.34,.50,.06); TO=(.03,.25,.14); K(f,'tembok',0,L,-.2,0,0,2.1,LM); K(f,'putih',0,L,-.24,.05,2.1,2.2)
for c in np.arange(2.6,L-1.5,4.4):
    def lk(s,o): return [(c-1.75*s-o,.35-o),(c+1.75*s+o,.35-o),(c+1.75*s+o,1.0+o)]+[(c+1.05+(.52+o)*math.cos(q),1.05+(.62+o*1.2)*math.sin(q)) for q in np.linspace(.15,math.pi-.15,9)]+[(c+.48-o,.95+o),(c-.48+o,.95+o)]+[(c-1.05+(.52+o)*math.cos(q),1.05+(.62+o*1.2)*math.sin(q)) for q in np.linspace(.15,math.pi-.15,9)]+[(c-1.75*s-o,1.0+o)]
    f.bingkai('putih',lk(1,0),lk(1,.10),0,.06); f.b.add('catv',[f.P(u,.02,z) for u,z in lk(1,0)],[tuple(range(len(lk(1,0))))],None,TO)
trotoar(np.array([(-84.1,-97),(-84.1,-41)]),1.5); blk(f,30,49,-.62,-.3,0,6.4,(.36,.36,.35)); K(f,'betonm',29.8,49.2,-.7,.15,6.2,6.6); [K(f,'putih',u,u+.14,-.3,-.14,2.1,6.1) for u in (31,32,36,36.6,43,47.5,48)]; K(f,'seng_r',52.5,L+.4,-.5,-.25,2.1,5.2,(.40,.09,.07)); K(f,'hitamk',L+.3,L+.4,-.3,0,0,5.6); lantai('aspalj',-83.3,-74.5,-100,-36,.052); g=geser_f(f,2,-1.6); blk(g,0,17,-10,0,0,6.1,(.48,.47,.44)); [K(g,'catv',0,17,0,.03,z,z+.02,(.33,.32,.30)) for z in np.arange(3,6.1,.2)]; atapg(g,17,10,6.1,2.3,1.1,(.20,.09,.06),'seng_r'); [jendela(g,u,3.9,.8,1.4,2,.03,(.25,.20,.16)) for u in (4,10)]; balkon(g,13,17,3.3,1.2,gaya=0)
P0,t,n,a=DRT[2]; [tanam(MANGGA,*(P0+t*q+n*3.4),s,.08) for q,s in ((38,1.0),(56,1.15),(71,.9))]; [tanam(FOX[k%3] if k%2 else MANGGA,x,y,1.1 if k%2 else .85,.1) for k,(x,y) in enumerate(((-432,-181.5),(-428.5,-180),(-425,-178.6),(-421.5,-177),(-400,-168.6),(-396.5,-167),(-393,-165.4),(-389.5,-164)))]
b.build('ruas_selatan',True,('galv','hitamk'))
