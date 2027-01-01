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
# Bahan & bentuk muka gedung mengikuti FOTO ASLI (peresmian Agustus 2024, kotaku.co.id & iknbisnis.com)
MT['lisbatu']=mat('lisbatu',(.40,.365,.325),.55); MT['granit']=panel_mat('granit',(.040,.046,.042),(.040,.046,.042),.16,.24,.4); MT['ledk']=mat('ledk',(1,.62,.18),.5,em=3,ealways=3,ecol=(1,.55,.16)); MT['plafonk']=mat('plafonk',(.36,.365,.37),.12,coat=.6); MT['natputih']=mat('natputih',(.66,.68,.68),.45)
# --- fasia, lis merah, kanopi ---
FYY=Y0-1.504; panelY('white',X0-.5,X1+.4,FYY,FZ+.08,19.2,10,1,.045,.010); panelY('red',X0-.25,X1+.1,Y0-.75,6.24,8.31,7,1,.035,.008)
K_.box('baja',X0-.56,X1+.46,FYY-.10,FYY+.46,19.24,19.29); K_.box('baja',X0-.42,X1+.22,Y0-1.10,Y0-1.02,8.72,8.79); K_.box('baja',X0-.38,X1+.22,Y0-.95,Y0-.88,5.80,5.87)
panelY('white',1.5,14.6,11.5,6.20,KT-.04,4,1,.045,.010); panelX('white',1.5,11.5,Y0-1.1,6.20,KT-.04,3,1,-1,.045,.010); panelX('white',14.6,11.5,13,6.20,KT-.04,1,1,1); K_.box('baja',1.42,14.68,11.42,11.52,KT-.02,KT+.03); K_.box('baja',1.42,1.52,11.42,Y0-1.1,KT-.02,KT+.03)
for i in range(5):      # plafon kanopi: panel mengilap + lampu tanam bulat
    for j in range(5): x0,y0=1.62+i*2.58,11.62+j*2.27; K_.box('plafonk',x0+.006,x0+2.574,y0+.006,y0+2.264,6.045,6.085)
    for j in range(4): x,y=3+i*2.5-.1,13+j*2.6; K_.cyl('white',x,y,.16,.16,6.030,6.046,24); K_.cyl('lamp',x,y,.12,.12,6.024,6.031,24); K_.quad('lamp',(x-.08,y-.08,6.022),(x-.08,y+.08,6.022),(x+.08,y+.08,6.022),(x+.08,y-.08,6.022))
KY=12.2+KX1-KX0; panelY('white',KX0,KX1,12.2,.75,6.04,1,2,.03,.008); panelX('white',KX0,12.2,KY,.75,6.04,1,2,-1,.03,.008); panelX('white',KX1,12.2,KY,.75,6.04,1,2,1,.03,.008); K_.box('baja',KX0-.05,KX1+.05,12.15,KY+.05,.2,.5)
# --- dinding kaca: palang, tutup tiang, rangka pintu, gagang, keset ---
for z0,z1,mid in ((.9,5.85,()),(8.75,FZ,())):      # foto asli: kaca tinggi utuh, tanpa palang mendatar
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
B_=Batch(); rb=.42; PT=[]
def _busur(cx,cy,a0,a1,n=10): return [(cx+rb*math.cos(math.radians(a0+(a1-a0)*k/n)),cy+rb*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
PT=[(BX0,BY1)]+_busur(BX0+rb,BY0+rb,180,270)+_busur(BX1-rb,BY0+rb,270,360)+[(BX1,BY1)]; PT=np.array(PT); SL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(PT,axis=0),axis=1))]); nb=round(SL[-1]/UK); us=SL[-1]/nb; nbz=round(18/UK); uz=18/nbz
from mathutils import noise as _ns
def warna_balok(x,y,z):      # kaca bening abu kehijauan, seragam; bagian tertentu lebih gelap karena isi ruangan membayang, bukan mosaik acak
    k=.86+.38*(_ns.noise((x*.22,y*.22,z*.20))+.5*_ns.noise((x*.6,y*.6,z*.6)))+RR.uniform(-.05,.05); k=min(max(k,.45),1.25); return (.30*k,.355*k,.35*k)
def _p(s): return np.array([np.interp(s,SL,PT[:,0]),np.interp(s,SL,PT[:,1])])
for i in range(nb):
    a,c=_p(i*us+.016),_p((i+1)*us-.016); d=(c-a)/np.linalg.norm(c-a); n_=np.array([d[1],-d[0]])
    for j in range(nbz):
        z0,z1=3.4+j*uz+.016,3.4+(j+1)*uz-.016; xm=(a[0]+c[0])/2
        if abs(n_[1]+1)<.05 and wx0-FR<xm<wx1+FR and z0<wz1+FR-.02: continue
        k=warna_balok(*a,z0); e=.019; o0,o1=.003,.013; P=lambda q,o,z: (q[0]+n_[0]*o,q[1]+n_[1]*o,z); ai,ci=a+d*e,c-d*e
        V=[P(a,o0,z0),P(c,o0,z0),P(c,o0,z1),P(a,o0,z1),P(ai,o1,z0+e),P(ci,o1,z0+e),P(ci,o1,z1-e),P(ai,o1,z1-e)]; B_.add('blok',V,[(4,5,6,7)],None,k); g=.055; aj,cj=a+d*g,c-d*g; kk=tuple(v*.70 for v in k); B_.add('blok',[P(aj,.0145,z0+g),P(cj,.0145,z0+g),P(cj,.0145,z1-g),P(aj,.0145,z1-g)],[(0,1,2,3)],None,kk); B_.add('blok',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,tuple(min(1.35*v+.03,.55) for v in k))
B_.build('balok')
N_=Batch()
for i in range(nb):      # dinding nat putih, satu lajur per kolom balok supaya segaris dengan baloknya di sudut; bagian jendela dikosongkan
    a,c=_p(i*us),_p((i+1)*us); z0=wz1+.1 if abs(c[1]-a[1])<.01 and a[0]>wx0-FR-.02 and c[0]<wx1+FR+.02 else 3.4; N_.quad('gblock',(*a,z0),(*c,z0),(*c,21.4),(*a,21.4))
N_.build('nat')
# ruang tamu di balik jendela merah (foto: plafon putih berlampu lengkung kuning, meja taplak merah, vas bunga)
_a,_b,_d,_h=wx0-.9,wx1+.9,BY0+5.2,wz1+.35
K_.box('floor',_a,_b,BY0,_d,3.36,3.44); K_.box('white',_a,_b,_d,_d+.1,3.4,_h); K_.box('white',_a-.1,_a,BY0+.05,_d,3.4,_h); K_.box('white',_b,_b+.1,BY0+.05,_d,3.4,_h); K_.box('white',_a,_b,BY0+.05,_d,_h,_h+.1)
K_.box('red',_a+.8,_b-.8,_d-.06,_d-.01,4.6,6.3); K_.box('led',_a+.7,_b-.7,_d-.05,_d-.02,6.36,6.41)
for i in range(3):
    for j in range(3): K_.cyl('lamp',wx0+.5+i*(wx1-wx0-1)/2,BY0+1+j*1.5,.10,.10,_h-.02,_h-.005,20)
for k in range(28):      # lampu lengkung kuning
    q0,q1=(math.pi*(.08+.84*(k+e_)/28) for e_ in (0,1)); cx_,cy_=(wx0+wx1)/2,BY0+1.2; P=lambda q,R_: (cx_+R_*math.cos(q),cy_+R_*.95*math.sin(q),_h-.012); K_.quad('ledk',P(q0,1.9),P(q1,1.9),P(q1,2.08),P(q0,2.08))
K_.box('red',(wx0+wx1)/2+.1,wx1-.25,BY0+1.5,BY0+2.4,3.44,4.22); K_.box('white',(wx0+wx1)/2+.05,wx1-.2,BY0+1.45,BY0+2.45,4.22,4.26)
K_.cyl('white',wx1-1.1,BY0+1.9,.10,.17,4.26,4.66,20)
for k in range(60):
    q,s_=RR.uniform(0,6.28),RR.uniform(0,.30); x,y,z=wx1-1.1+s_*math.cos(q),BY0+1.9+s_*math.sin(q),4.72+RR.uniform(0,.34)-s_*.4; c=RR.choice(((.75,.75,.70),(.80,.35,.40),(.12,.30,.07),(.12,.30,.07))); K_.add('leaf',[(x-.05,y,z),(x+.05,y-.02,z),(x+.04,y,z+.09),(x-.04,y+.02,z+.09)],[(0,1,2,3)],None,c)
for i in range(10):      # dinding dasar granit gelap bersusun bata + lis krem
    for j in range(5): w=(BX1-BX0-.65)/10; x=BX0+.35+i*w; c=RR.uniform(.72,1.35); K_.box('granit',x+.003,x+w-.003,BY0+.27,BY0+.296,.2+j*.556+.003,.2+(j+1)*.556-.003,(c,c,c*RR.uniform(.94,1.04)))
for i in range(5): w=(BX1-BX0+.9)/5; x=BX0-.36+i*w; K_.box('lisbatu',x+.004,x+w-.004,BY0-.58,BY0+.25,2.96,3.43)
K_.box('lisbatu',BX0-.36,BX0+.1,BY0+.25,BY1+.2,2.96,3.43); K_.box('lisbatu',BX1+.1,BX1+.54,BY0+.25,BY1+.2,2.96,3.43)
# --- ukiran Dayak: papan berlubang setebal 7 cm, bukan gambar ---
_U=json.load(open(HERE+'/rinci/ukir.json')); SK=_U['lubang']
def ukiran(p0,p1,z0,z1):
    L=math.dist(p0,p1); ux,uy=(p1[0]-p0[0])/L,(p1[1]-p0[1])/L; cu=bpy.data.curves.new('ukir','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.035; cu.bevel_depth=.008; cu.bevel_resolution=1
    def sp(P):
        q=cu.splines.new('POLY'); q.points.add(len(P)-1); q.use_cyclic_u=True
        for k,(a,c) in enumerate(P): q.points[k].co=(a,c,0,1)
    H=z1-z0; sp([(0,0),(L,0),(L,H),(0,H)])
    for P in SK: sp([(a*L,c*H/_U['tinggi']) for a,c in P])
    cu.materials.append(MT['ukir']); o=bpy.data.objects.new('ukir',cu); COL.objects.link(o); nx_,ny_=uy,-ux; o.matrix_world=Matrix(((ux,0,nx_,p0[0]+nx_*.0),(uy,0,ny_,p0[1]+ny_*.0),(0,1,0,z0),(0,0,0,1)))
def _ramping(p0,p1,z0,z1,w=1.91): m_=[(a+b)/2 for a,b in zip(p0,p1)]; L=math.dist(p0,p1); u=[(b-a)/L for a,b in zip(p0,p1)]; return ((m_[0]-u[0]*w/2,m_[1]-u[1]*w/2),(m_[0]+u[0]*w/2,m_[1]+u[1]*w/2),z0,z1)
DYP=[_ramping(*q) for q in DYP]
for q in DYP: ukiran(*q)
for z in (7.4,10.3,13.2): K_.box('black',DX0+.1,DX1-.1,DY0+.10,DY0+.22,z,z+.14); K_.box('black',DX1-.20,DX1-.08,DY0+.1,DY1,z,z+.14)      # kisi hitam
K_.box('white',DX0,DX1+.02,DY0-.02,DY0+.45,18.0,18.45); K_.box('white',DX1-.45,DX1+.02,DY0,DY1+.3,18.0,18.45)      # rangka putih kedua, mengambang di atas
for i in range(6): x=DX0+.5+i*2.24; K_.box('black',x,x+.10,DY0+.15,DY0+.25,17.4,18.0); y=DY0+1.2+i*2.2; K_.box('black',DX1-.28,DX1-.18,y,y+.10,17.4,18.0)
K_.box('white',DX1-.64,DX1+.04,DY0-.05,DY0+.62,17.38,18.47); K_.box('white',DX0-.04,DX0+.64,DY0-.05,DY0+.62,17.38,18.47)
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
for x in (X0+.2,X1-.3,-2.0): cap(K_,'white',(x,FYY-.06,FZ-.45),(x,FYY-.34,FZ-.50),.035,.05,10); K_.box('white',x-.05,x+.05,FYY-.08,FYY+.02,FZ-.5,FZ-.1)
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
