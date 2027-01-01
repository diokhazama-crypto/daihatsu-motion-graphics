# Orang, motor, dan kegiatan di sekitar masjid & siring (orang & motor dari drone/penajam)
_h0=hidup; 
def pejalan(n,P,z,v=1.15,t0=0.):      # berjalan menyusuri titik-titik P
    t=t0; J=[(t,*P[0])]
    for p,q in zip(P[:-1],P[1:]): t+=math.dist(p,q)/v; J.append((t,*q))
    return orang(n,*P[0],z,0,'jalan',J)
_zs=.14
q0=lambda x,d: (lambda p:(float(p[0]),float(p[1])))(tk(float(np.interp(x,_sx,_sq)),d)[0])
# siring: keluarga berjalan, orang memandang sungai, mengobrol
pejalan('tamu1',[q0(x,-2.6) for x in (-96,-80,-64,-48)],_zs,1.1,-6); pejalan('tamu2',[q0(x,-3.3) for x in (-96.6,-80.6,-64.6,-48.6)],_zs,1.1,-6); pejalan('jual2',[q0(x,1.2) for x in (38,20,2,-20)],_zs,1.2,-4); pejalan('tamu3',[q0(x,.2) for x in (-38,-20,0,25)],_zs,1.05,-8)
for n,x,d,a,j in (('jual1',-9.5,2.05,0,'diam'),('ngopi1',-8.4,2.0,.5,'bicara'),('ngopi2',15,2.1,-.15,'diam'),('ngopi3',-58,-1.1,.9,'bicara'),('jual1',-59.1,-1.0,2.3,'bicara'),('jual2',-47.5,4.9,.1,'diam')): orang(n,*q0(x,d),_zs,a,j)
# halaman & tangga masjid
pejalan('tamu3',[(-17,-27),(-6,-12),(-1.2,-4.5)],ZP,1.1,-3) if 0 else None
pejalan('ngopi1',[(-26,-46),(-14,-30),(-6,-19.6)],.10,1.2,-4); pejalan('jual1',[(9,-15),(4,-7),(1.3,-4.6)],ZP,1.1,0); pejalan('tamu2',[(20,-12),(11,-9),(2.2,-5)],ZP,1.0,-2); pejalan('tamu1',[(20.8,-12.6),(11.6,-9.8),(2.8,-5.6)],ZP,1.0,-2)
for n,x,y,a,j in (('tamu3',-9.5,-14,2.4,'bicara'),('jual2',-8.6,-14.9,-.8,'bicara'),('ngopi2',-36.0,-67,1.2,'diam'),('tamu1',-36.6,-65.9,1.35,'bicara'),('ngopi3',-3.0,-79,-1.4,'diam')): orang(n,x,y,(ZP if y>-18 else .24 if math.hypot(x+20.5,y+74)<16 else .10),a,j)
# motor parkir di tepi siring dan di halaman
JM=(('nmax',''),('scoopy',''),('vario',''),('scoopy','b'),('nmax','b'),('stylo',''),('vario','b'))
for k,x in enumerate((-99,-97.9,-96.7,-90,-84,-82.8,-81.9,-80.6,-66.5,-65.4,-64.2,-54.6,-53.4)): p=q0(x,-7.35); motor(JM[k%7][0],*p,.05,1.57+R.uniform(-.25,.15),JM[k%7][1])
for k in range(13): motor(JM[(k*3)%7][0],-60.0+(k%2)*.1,-38+k*1.02,.11,R.uniform(-.12,.12),JM[(k*3)%7][1])
# motor berjalan di jalan tepi sungai
# arus pejalan kaki sepanjang siring, trotoar masjid, dan jamaah menuju masjid
ORG_=('jual2','tamu1','ngopi3','jual1','jual2','tamu3','ngopi1','ngopi3','jual2','tamu1','jual1','tamu3'); _rw=random.Random(21)
def lajur(x,p,g): u=min(1,max(0,(x+52)/8)); return p+(g-p)*u
for k in range(20):
    ar=1 if k%2 else -1; x0=-175+k*13.5+_rw.uniform(-4,4) if ar>0 else 100-k*13.5+_rw.uniform(-4,4); p_,g_=((-2.75,-.9),(-3.35,.6),(-3.0,1.5))[k%3]; v=_rw.uniform(.95,1.25); X=[x0+ar*q for q in range(0,65,8)]; pejalan(ORG_[k%12],[q0(x,lajur(x,p_,g_)) for x in X],_zs,v,-3)
    if k%4==1: pejalan(('jual2','tamu2','jual1')[k//4%3],[q0(x-.25*ar,lajur(x,p_-.55,g_-.6)) for x in X],_zs,v,-3)      # berdua
_ty=lambda x:float(np.interp(x,JL[0][0][:,0],JL[0][0][:,1]))+7.9
for k,(n,x0,ar) in enumerate((('tamu3',-58,1),('jual2',-20,1),('ngopi1',34,-1),('jual1',5,-1))): pejalan(n,[(x0+ar*q,_ty(x0+ar*q)) for q in range(0,57,8)],.05,1.1,-2)
for k,(n,P,t0) in enumerate((('tamu1',[(-25,-103),(-27,-97),(-41,-88),(-42,-62),(-30,-40),(-10,-19.8)],-9),('jual2',[(-25.8,-103),(-27.8,-97),(-41.9,-88),(-42.8,-62),(-30.8,-40),(-11,-19.8)],-9),('ngopi3',[(-24,-104),(-20,-95),(0,-84),(2,-55),(1,-19.8)],-20),('jual1',[(25,-92),(22,-60),(8,-34),(4,-19.8)],-6),('ngopi1',[(-50,-26),(-30,-27),(-14,-19.8)],2),('tamu3',[(14,-27),(14,-40),(-6,-60),(-22,-98)],0))): pejalan(n,P,.10,1.15,t0)
for n,a_ in (('ngopi3',-.5),('jual2',-.72),('tamu1',-2.3),('jual1',-2.5),('jual2',3.0)): orang(n,KX+17.2*math.cos(a_),KY+17.2*math.sin(a_),.10,a_-math.pi/2,'bicara' if a_<-2 else 'diam')
# pedagang kaki lima: gerobak kayu beretalase kaca, terpal, bangku plastik, pembeli
b=Batch()
def gerobak(x,y,z,a,wn,wt):
    c_,s_=math.cos(a),math.sin(a); f=lambda u,v:(x+u*c_-v*s_,y+u*s_+v*c_); o_=lambda m,u,v,w,d,z0,z1:b.obox(m,*f(u,v),w,d,z+z0,z+z1,a)
    o_(wn,0,0,1.55,.72,.42,.92); o_('kayup',0,0,1.66,.82,.92,.96); o_('kayup',0,0,1.5,.68,.38,.42); [o_('kayup',u,v,.05,.05,.96,2.05) for u in (-.74,.74) for v in (-.33,.33)]; o_('kacag',-.3,-.02,.8,.5,.97,1.42); o_('putih',-.3,-.02,.84,.54,1.42,1.45)
    P_=[(*f(u,v),z+q) for u,v,q in ((-1.15,-1.05,1.92),(1.15,-1.05,1.92),(1.15,.55,2.22),(-1.15,.55,2.22))]; b.add(wt,P_,[(0,1,2,3)]); [cap(b,'kayup',p,q,.02,.02,5) for p,q in zip(P_,P_[1:]+P_[:1])]; b.add(wt,[P_[0],P_[1],(P_[1][0],P_[1][1],P_[1][2]-.20),(P_[0][0],P_[0][1],P_[0][2]-.20)],[(0,3,2,1)])
    for s2 in (-1,1): w_=f(.1,s2*.40); E=[(w_[0]+.31*math.cos(e)*c_,w_[1]+.31*math.cos(e)*s_,z+.32+.31*math.sin(e)) for e in np.linspace(0,2*math.pi,17)]; [cap(b,'hitamc',p,q,.028,.028,6) for p,q in zip(E[:-1],E[1:])]; [cap(b,'abu',(*w_,z+.32),p,.008,.008,4) for p in E[:-1:2]]
    [b.cyl(R.choice(('merahb','kuningcat','putih','hijau')),*f(.35+.14*(q%3),-.2+.17*(q//3)),.045,.04,z+.96,z+1.2,8) for q in range(7)]; b.cyl('abu',*f(.5,.15),.17,.17,z+.96,z+1.2,14)
    for u,v,w in ((-.9,-1.5,'merahb'),(.1,-1.75,'biru'),(1.0,-1.5,'merahb')): p=f(u,v); b.cyl(w,*p,.19,.14,z,z+.43,10); b.cyl(w,*p,.16,.16,z+.43,z+.46,10)
    return f
for k,(x,wn,wt,pj,pb) in enumerate(((-71,'catbiru','terpal','jual1','tamu2'),(-99,'catputih','payungh','ngopi3','jual2'),(-127,'catbiru','payungm','ngopi1','tamu3'),(-26,'catputih','terpal','tamu1','jual2'),(8,'catbiru','payungk','tamu3','ngopi1'))):
    p,a=tk(float(np.interp(x,_sx,_sq)),-1.7 if x<-45 else -2.2); f=gerobak(*p,_zs,a-math.pi/2,wn,wt); a_=a-math.pi/2; orang(pj,*f(.2,.85),_zs,a_,'bicara'); orang(pb,*f(-.35,-1.15),_zs,a_+math.pi,'bicara')
x_=-9.; y_=float(np.interp(x_,JL[0][0][:,0],JL[0][0][:,1])); [b.quad('marka',(x_-1.7,y_+v-.22,.098),(x_+1.7,y_+v-.22-.1,.098),(x_+1.7,y_+v+.22-.1,.098),(x_-1.7,y_+v+.22,.098)) for v in np.arange(-6.3,6.4,.9)]      # zebra cross di depan masjid
b.build('pedagang',True,('hitamc','abu'))
# arus motor: satu laju per lajur supaya tidak bertabrakan
JMR=[]; _jm=(('scoopy',''),('nmax',''),('vario','b'),('stylo',''),('scoopy','b'),('nmax','b'),('vario',''))
def arus_motor(j,n_,v,lat,jmin,jmax):
    Pj,l=JL[j]; sp_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj,axis=0),axis=1))]; q=10.-v*23
    while q<sp_[-1]-v*23-10:
        k=len(JMR); e=bpy.data.objects.new('motor_jalan',None); COL.objects.link(e); L_=naik(*_jm[k*3%7],('naik1','naik2')[(k*5//3)%2],0,0,0,0); [setattr(w_,'parent',e) for w_ in L_]; ganti_baju(L_[-1],k%6); JMR.append((e,Pj,sp_,q,v,lat+R.uniform(-.25,.25))); q+=R.uniform(jmin,jmax)
arus_motor(0,0,9.2,4.75,9,30); arus_motor(0,0,-8.8,-4.75,9,30); arus_motor(1,0,7.,3.7,20,50); arus_motor(1,0,-7.,-3.7,20,50)
# burung merpati mengitari kubah
_NB=18; _mb2=bpy.data.meshes.new('burung'); _mb2.from_pydata([(0,0,0)]*(_NB*6),[],[[i*6+q for q in f] for i in range(_NB) for f in ((0,1,2),(0,2,3),(0,4,2),(0,2,5),(2,1,3))]); _mb2.materials.append(MT['abu']); COL.objects.link(bpy.data.objects.new('burung',_mb2)); _fb=np.random.default_rng(4).random((_NB,5))
def burung(t):
    V=[]
    for i,(a,r,h,w,p) in enumerate(_fb):
        th=.27*t+a*1.3; q=np.array([6+(30+9*r)*math.cos(th),12+(36+9*r)*math.sin(th),37+9*h+2*math.sin(.5*t+p*6)]); d=np.array([-math.sin(th),math.cos(th),0]); s=np.array([math.cos(th),math.sin(th),.25]); k=math.sin(t*21+p*6.28)*(1 if math.sin(t*.8+w*6)>-.2 else .12)*.20
        V+=[q+d*.17,q-d*.10-s*.02,q-d*.17,q-d*.10+s*.02,q+s*.34+[0,0,k],q-s*.34+[0,0,k]]
    _mb2.vertices.foreach_set('co',np.array(V,'f').ravel()); _mb2.update()
def hidup(t):
    _h0(t); orang_bergerak(t); burung(t)
    for o,Pj,s,s0,v,lat in JMR:
        q=s0+v*t; u_=not 4<q<s[-1]-4; [setattr(w_,'hide_render',u_) for w_ in o.children]
        if u_: continue
        p,p2=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]) for e in (-1.,1.)]; d=p2-p; d/=np.linalg.norm(d)+1e-9; c=(p+p2)/2-np.array([-d[1],d[0]])*lat; o.location=(c[0],c[1],.06); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
