# Relief dealer: semua sambungan panel, huruf, balok kaca, ukiran, pot tanaman, dan perabot jalan dibangun sebagai bentuk nyata.
RR=random.Random(5); K_=Batch()
def rona(a=.955,b=1.02): k=RR.uniform(a,b); return (k,k,k)
def panelY(m,x0,x1,y,z0,z1,nx_,nz_,t=.045,g=.022,b=K_):      # panel menghadap jalan (-y): latar gelap di celah, panel maju t
    b.quad('celah',(x0,y-.004,z0),(x1,y-.004,z0),(x1,y-.004,z1),(x0,y-.004,z1)); w,h=(x1-x0)/nx_,(z1-z0)/nz_
    for i in range(nx_):
        for j in range(nz_): b.box(m,x0+i*w+g/2,x0+(i+1)*w-g/2,y-t,y-.005,z0+j*h+g/2,z0+(j+1)*h-g/2,rona())
def panelX(m,x,y0,y1,z0,z1,ny_,nz_,sg=-1,t=.045,g=.022,b=K_):      # panel menghadap samping
    b.quad('celah',(x+sg*.004,y0,z0),(x+sg*.004,y1,z0),(x+sg*.004,y1,z1),(x+sg*.004,y0,z1)); w,h=(y1-y0)/ny_,(z1-z0)/nz_
    for i in range(ny_):
        for j in range(nz_): b.box(m,*sorted((x+sg*t,x+sg*.005)),y0+i*w+g/2,y0+(i+1)*w-g/2,z0+j*h+g/2,z0+(j+1)*h-g/2,rona())
# --- fasia, lis merah, kanopi ---
FYY=Y0-1.504; panelY('white',X0-.5,X1+.4,FYY,14.48,19.2,16,4); panelY('red',X0-.25,X1+.1,Y0-.75,6.24,8.31,9,1,.035,.014)
K_.box('baja',X0-.56,X1+.46,FYY-.10,FYY+.46,19.24,19.29); K_.box('baja',X0-.42,X1+.22,Y0-1.10,Y0-1.02,8.72,8.79); K_.box('baja',X0-.38,X1+.22,Y0-.95,Y0-.88,5.80,5.87)
panelY('white',1.5,14.6,11.5,6.20,7.31,9,1); panelX('white',1.5,11.5,Y0-1.1,6.20,7.31,8,1); panelX('white',14.6,11.5,13,6.20,7.31,1,1,1); K_.box('baja',1.42,14.68,11.42,11.52,7.33,7.38); K_.box('baja',1.42,1.52,11.42,Y0-1.1,7.33,7.38)
for x in np.arange(2.2,14.3,.28): K_.box('alum',x-.10,x+.10,11.75,Y0-.1,6.045,6.085)      # plafon kanopi bilah aluminium
panelY('white',12.3,13.7,12.2,.75,6.04,1,4); panelX('white',12.3,12.2,13.6,.75,6.04,1,4); panelX('white',13.7,12.2,13.6,.75,6.04,1,4,1); K_.box('baja',12.24,13.76,12.14,13.66,.2,.72); K_.box('kuningu',12.235,13.765,12.135,13.665,.42,.50)
# --- dinding kaca: palang, tutup tiang, rangka pintu, gagang, keset ---
for z0,z1,mid in ((.9,5.85,(3.0,)),(8.75,14.4,(10.0,12.9))):
    for i in range(25):
        x=X0+.4+(X1-X0-.4)*i/24
        if not(z0<5 and any(a_<x<c_ for a_,c_ in ((-11.2,-4.9),(3.9,11.2)))): K_.box('alum',x-.028,x+.028,Y0-.085,Y0-.02,z0,z1); K_.box('alumg',x-.012,x+.012,Y0-.092,Y0-.084,z0,z1)
    for zz in mid:
        for a_,c_ in (((X0+.4,-11.2),(-4.9,3.9),(11.2,X1)) if z0<5 else ((X0+.4,X1),)): K_.box('alum',a_,c_,Y0-.06,Y0+.14,zz-.03,zz+.03)
    for zz in (z0+.045,z1-.045): 
        for a_,c_ in (((X0+.4,-11.2),(-4.9,3.9),(11.2,X1)) if zz<4 else ((X0+.4,X1),)): K_.box('alum',a_,c_,Y0-.07,Y0+.2,zz-.045,zz+.045)
for a_,c_ in ((-11.2,-4.9),(3.9,11.2)):
    for xx,q in ((a_,1),(c_,-1)):      # daun pintu kaca terbuka merapat ke samping + gagang panjang
        K_.quad('glass',(xx+q*.10,Y0+.30,.95),(xx+q*.10,Y0+1.55,.95),(xx+q*.10,Y0+1.55,4.7),(xx+q*.10,Y0+.30,4.7)); K_.box('alum',xx+q*.10-.03,xx+q*.10+.03,Y0+.28,Y0+1.57,.93,1.06); K_.box('alum',xx+q*.10-.03,xx+q*.10+.03,Y0+.28,Y0+1.57,4.62,4.74); cap(K_,'baja',(xx+q*.18,Y0+1.35,1.7),(xx+q*.18,Y0+1.35,3.3),.022,.022,10)
    K_.box('karet',a_+.4,c_-.4,Y0+.5,Y0+1.7,.925,.938)
for i in range(5):      # anak tangga: bibir logam
    K_.box('baja',-1,13,Y0-1.62+i*.4,Y0-1.57+i*.4,.35+i*.18,.368+i*.18) if i<4 else None
# --- huruf & lambang timbul dari logo resmi ---
def huruf_logo(x0,x1,z0,z1,y,tebal):
    had=set(bpy.data.objects); bpy.ops.import_curve.svg(filepath=HERE+'/daihatsu-logo.svg'); baru=sorted([o for o in bpy.data.objects if o not in had],key=lambda o:o.name); kx=(x1-x0)/(397*.988); kz=(z1-z0)/80.; U=.0254/90
    for i,o in enumerate(baru):
        c=o.data
        if i<10:      # 0-7 huruf, 8 latar lambang, 9 lambang; sisanya slogan kecil
            c.dimensions='2D'; c.fill_mode='BOTH'; c.resolution_u=8; me=bpy.data.meshes.new_from_object(o); n=len(me.vertices); co=np.empty(n*3,'f'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); X=x0+(co[:,0]/U-397*.012)*kx; Z=z1-(135-co[:,1]/U)*kz; F=[tuple(p.vertices) for p in me.polygons]
            m,t0,t1=('huruf',0,tebal) if i!=9 else ('red',tebal-.01,tebal+.03); E_=set((p,q) for f in F for p,q in zip(f,f[1:]+f[:1]))
            K_.add(m,[(float(a),y-t1,float(b_)) for a,b_ in zip(X,Z)],F); K_.add(m,[(float(a),y-yy,float(b_)) for yy in (t1,t0) for a,b_ in zip(X,Z)],[(p,q,n+q,n+p) for p,q in E_ if (q,p) not in E_])
        bpy.data.objects.remove(o)
huruf_logo(-19.2,-9.6,6.32,8.24,Y0-.788,.07)
# --- menara balok kaca: tiap balok bantal kaca timbul di antara nat ---
B_=Batch(); rb=1.3; PT=[]
def _busur(cx,cy,a0,a1,n=10): return [(cx+rb*math.cos(math.radians(a0+(a1-a0)*k/n)),cy+rb*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
PT=[(BX0,BY1)]+_busur(BX0+rb,BY0+rb,180,270)+_busur(BX1-rb,BY0+rb,270,360)+[(BX1,BY1)]; PT=np.array(PT); SL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(PT,axis=0),axis=1))]); UK=.335; nb=int(SL[-1]/UK); us=SL[-1]/nb; nbz=int(18/UK); uz=18/nbz
WK=((.60,.69,.69),(.47,.57,.58),(.72,.78,.77),(.34,.43,.45),(.20,.27,.30),(.80,.84,.83))
def _p(s): return np.array([np.interp(s,SL,PT[:,0]),np.interp(s,SL,PT[:,1])])
for i in range(nb):
    a,c=_p(i*us+.014),_p((i+1)*us-.014); d=(c-a)/np.linalg.norm(c-a); n_=np.array([d[1],-d[0]])
    for j in range(nbz):
        z0,z1=3.4+j*uz+.014,3.4+(j+1)*uz-.014; xm=(a[0]+c[0])/2
        if abs(n_[1]+1)<.05 and wx0-.62<xm<wx1+.62 and z0<wz1+.58: continue
        k=WK[RR.choices(range(6),(4,4,3,2,1.4,2.2))[0]]; e=.035; o0,o1=.006,.040; P=lambda q,o,z: (q[0]+n_[0]*o,q[1]+n_[1]*o,z); ai,ci=a+d*e,c-d*e
        V=[P(a,o0,z0),P(c,o0,z0),P(c,o0,z1),P(a,o0,z1),P(ai,o1,z0+e),P(ci,o1,z0+e),P(ci,o1,z1-e),P(ai,o1,z1-e)]; B_.add('blok',V,[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,k)
B_.build('balok')
for i in range(9): x=BX0+.35+i*(BX1-BX0-.65)/9; panelY('alumg',x,x+(BX1-BX0-.65)/9,BY0+.30,.2,2.98,1,2,.03,.012)
K_.box('baja',BX0-.34,BX1+.54,BY0-.55,BY0-.49,2.98,3.05)
for z in (5.9,8.5): K_.box('alum',wx0,wx1,BY0-.33,BY0-.24,z-.035,z+.035)
# --- ukiran Dayak: papan berlubang setebal 7 cm, bukan gambar ---
SK=json.load(open(HERE+'/rinci/dayak.json'))
def ukiran(p0,p1,z0,z1):
    L=math.dist(p0,p1); ux,uy=(p1[0]-p0[0])/L,(p1[1]-p0[1])/L; cu=bpy.data.curves.new('ukir','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.035; cu.bevel_depth=.008; cu.bevel_resolution=1
    def sp(P):
        q=cu.splines.new('POLY'); q.points.add(len(P)-1); q.use_cyclic_u=True
        for k,(a,c) in enumerate(P): q.points[k].co=(a,c,0,1)
    H=z1-z0; sp([(0,0),(L,0),(L,H),(0,H)])
    for P in SK:
        if len(P)>4: sp([(a*L,c*H) for a,c in P])
    cu.materials.append(MT['ukir']); o=bpy.data.objects.new('ukir',cu); COL.objects.link(o); nx_,ny_=uy,-ux; o.matrix_world=Matrix(((ux,0,nx_,p0[0]+nx_*.0),(uy,0,ny_,p0[1]+ny_*.0),(0,1,0,z0),(0,0,0,1)))
for q in DYP: ukiran(*q)
for (p0,p1,z0,z1) in DYP:      # braket baja pemegang papan
    for zz in np.arange(z0+.8,z1,2.6):
        for p in (p0,p1): K_.box('baja',p[0]-.05,p[0]+.05,p[1]-.05,p[1]+.05,zz-.05,zz+.05)
# --- pot tanaman, semak bunga, tiang penghalang ---
def semak(seed,bunga=None,n=2600):
    g=np.random.default_rng(seed); b=Batch()
    for k in range(7): a=k*.9; cap(b,'bark',(0,0,0),(.22*math.cos(a),.22*math.sin(a),.42),.014,.006,5)
    for _ in range(n):
        d=g.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2]); r=g.uniform(.72,1.05)*(1+.22*math.sin(d[0]*7+seed)*math.cos(d[1]*6)); p=np.array([d[0]*.40*r,d[1]*.40*r,.10+d[2]*.52*r]); nn=d+g.normal(0,.5,3); nn/=np.linalg.norm(nn); t=np.cross(nn,[.3,.2,1]); t/=np.linalg.norm(t); q=np.cross(nn,t); f=bunga is not None and d[2]>.25 and g.random()<.22
        s=g.uniform(.024,.044)*(1.0 if not f else 1.1); c=np.array(bunga if f else ((.05,.15,.022),(.075,.20,.028),(.12,.27,.04))[g.integers(3)])*g.uniform(.75,1.25)*(.55+.45*d[2]); b.add('leaf',[tuple(p-t*s),tuple(p-q*s*.45+nn*s*.2),tuple(p+t*s),tuple(p+q*s*.45+nn*s*.2)],[(0,1,2),(0,2,3)],None,tuple(c))
    return b.build(f'semak{seed}',False)
SEMAK=[semak(1),semak(2),semak(3,(.72,.05,.20)),semak(4,(.80,.30,.03))]
for a_,c_ in ((-33,-7.6),(12.8,33)):
    K_.box('white',a_-.03,c_+.03,10.27,10.58,.80,.86); K_.box('white',a_,c_,11.18,11.26,.19,.42); K_.quad('tanahpot',(a_,10.55,.36),(c_,10.55,.36),(c_,11.18,.36),(a_,11.18,.36))
    for x in np.arange(a_+.35,c_-.2,.52): inst(SEMAK[RR.choices(range(4),(4,4,1.6,1))[0]],(x,10.87+RR.uniform(-.06,.06),.32),RR.random()*6,RR.uniform(.72,1.02))
for x in np.arange(-18.8,-12.2,1.3): cap(K_,'baja',(x,21.85,.2),(x,21.85,1.05),.055,.055,16); K_.box('karet',x-.075,x+.075,21.775,21.925,.19,.23)
for x in (-16.1,-14.9): pass
# --- trotoar: ubin pemandu bergaris timbul, talang, tutup saluran, lubang got ---
for x in np.arange(-70,90,.32):
    for yy in (8.8,-10.4): [K_.box('kuningu',x+.02,x+.30,yy+o-.016,yy+o+.016,.187,.196,bottom=False) for o in (-.12,-.04,.04,.12)]
K_.box('concrete',-90,110,N1-.34,N1,.002,.012,bottom=False); K_.box('concrete',-90,110,S1,S1+.34,.002,.012,bottom=False)
for x in np.arange(-84,104,11.5):
    for y in (N1-.17,S1+.17): K_.box('celah',x-.30,x+.30,y-.13,y+.13,.012,.014); [K_.box('alumg',x+q-.012,x+q+.012,y-.13,y+.13,.013,.022) for q in np.arange(-.27,.28,.06)]
for x,y in ((-3.5,4.7),(14.5,-5.9),(-22,1.9),(31,4.9)):
    K_.cyl('alumg',x,y,.36,.36,.0,.016,28); [K_.box('karet',x-math.sqrt(max(.31**2-q*q,0)),x+math.sqrt(max(.31**2-q*q,0)),y+q-.012,y+q+.012,.016,.021) for q in np.arange(-.28,.29,.07)]
# --- atap parkir stok: ganjal roda, pagar, lampu, ventilasi, CCTV ---
for i in range(11):
    for y in (28,36,44,52): x=X0+2.6+i*2.85; K_.box('karet',x-.80,x+.80,y-2.32,y-2.18,18.21,18.31); [K_.box('kuningu',x+q-.10,x+q+.10,y-2.325,y-2.175,18.212,18.313) for q in (-.5,0,.5)]
for z in (19.55,19.85): cap(K_,'baja',(X0-.3,FYY+.2,z),(X1+.2,FYY+.2,z),.022,.022,8); cap(K_,'baja',(X0-.3,Y1+.2,z),(X1+.2,Y1+.2,z),.022,.022,8); cap(K_,'baja',(X0-.3,FYY+.2,z),(X0-.3,Y1+.2,z),.022,.022,8)
for x in np.arange(X0-.3,X1+.3,2.2): [cap(K_,'baja',(x,y,19.25),(x,y,19.86),.022,.022,8) for y in (FYY+.2,Y1+.2)]
for y in np.arange(FYY+2.4,Y1,2.2): cap(K_,'baja',(X0-.3,y,19.25),(X0-.3,y,19.86),.022,.022,8)
for x in (-12.5,0,11.0): cap(K_,'alum',(x,61.8,18.2),(x,61.8,23.2),.07,.05,10); K_.box('alumg',x-.35,x+.35,60.8,61.9,23.15,23.25); K_.box('lamp',x-.28,x+.28,60.85,61.5,23.13,23.15)
for x in (X0+.2,X1-.3,-2.0): cap(K_,'white',(x,FYY-.06,13.95),(x,FYY-.34,13.90),.035,.05,10); K_.box('white',x-.05,x+.05,FYY-.08,FYY+.02,13.9,14.3)
# --- rak & dak ruko seberang yang dilewati drone ---
b=at(20,-29); wp=(b[2]-b[0])/5
for i in range(5):
    x0=b[0]+i*wp; z=.2+4.2+3.4
    for q in (.5,.72): cap(K_,'white' if q<.6 else 'alumg',(x0+q,b[1]+1,z+.10),(x0+q,b[3]-.3,z+.10),.045,.045,8)
    K_.box('white',x0-.13,x0+.33,b[1],b[3],z+.95,z+1.0); K_.box('white',b[0],b[2],b[3]-.25,b[3]+.05,z+.95,z+1.0) if i==0 else None
    for k in range(3): x,y=x0+RR.uniform(1.4,wp-1.2),RR.uniform(b[1]+1.5,b[3]-2); K_.cyl('alum',x,y,.12,.12,z,z+.55,12); K_.cyl('alum',x,y,.22,.05,z+.55,z+.72,12)
    for y in np.arange(b[1]+3.2,b[3],3.2): K_.box('celah',x0+.2,x0+wp-.1,y-.012,y+.012,z+.0,z+.004)
K_.build('rincian',True,('baja',))
# median: perdu lama diganti semak berdaun halus
for o in [o for o in COL.objects if o.name.startswith('tree') and abs(o.location.y+.7)<.02 and o.scale[0]<.4]:
    o.data=SEMAK[RR.choices(range(4),(3,3,2,2))[0]].data; o.animation_data_clear(); o.location=(o.location.x,-.7+RR.uniform(-.3,.3),.20); o.scale=(RR.uniform(1.1,1.55),)*3; o.rotation_euler=(0,0,RR.random()*6)
    for k in (-1.0,1.0,2.0): _instl(SEMAK[RR.choices(range(4),(3,3,2,2))[0]],(o.location.x+k*.78,-.7+RR.uniform(-.35,.35),.20),RR.random()*6,RR.uniform(.85,1.4)) if closed(o.location.x+k*.78,True) else None
