# Dijalankan di dalam scene.py (exec): isi showroom, halaman, trotoar, kabel, bendera, burung, angin.
Z1,Z2=.93,8.56; I_=Batch()
MT['kayu']=mat('kayu',(.42,.24,.12),.45); MT['sofa']=mat('sofa',(.10,.105,.12),.7); MT['daunp']=mat('daunp',(.06,.20,.05),.5); MT['pot']=mat('pot',(.85,.85,.83),.4)
def quadw(m,x0,x1,y,z0,z1,uv): I_.quad(m,(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])])
def layar(x0,x1,y,z0,z1,i): I_.box('black',x0-.06,x1+.06,y,y+.08,z0-.06,z1+.06); quadw('layar',x0,x1,y-.01,z0,z1,(i/3,0,(i+1)/3,1))
def tanaman(x,y,z,s=1):
    cap(I_,'pot',(x,y,z+.12*s),(x,y,z+.42*s),.17*s,.24*s,12)
    for k in range(16):
        a=k*2.4; r=(.35+.35*FIX.random())*s; h=(1.0+.7*FIX.random())*s; c,q=math.cos(a),math.sin(a); I_.add('daunp',[(x,y,z+.4*s),(x+c*r*.6-q*.09*s,y+q*r*.6+c*.09*s,z+.4*s+h*.7),(x+c*r,y+q*r,z+.4*s+h*.8),(x+c*r*.6+q*.09*s,y+q*r*.6-c*.09*s,z+.4*s+h*.7)],[(0,1,2,3)])
def kursi(x,y,z,a,m='sofa'): I_.obox(m,x,y,.46,.46,z+.42,z+.50,a); I_.obox(m,x-.21*math.cos(a),y-.21*math.sin(a),.06,.46,z+.5,z+.95,a); cap(I_,'logam',(x,y,z),(x,y,z+.42),.03,.03,6)
def meja(x,y,z):
    I_.box('white',x-.55,x+.55,y-.4,y+.4,z+.72,z+.76); cap(I_,'logam',(x,y,z),(x,y,z+.7),.05,.05,8); I_.box('black',x-.12,x+.12,y+.05,y+.08,z+.78,z+.98); I_.box('white',x-.4,x-.15,y-.25,y-.05,z+.765,z+.775)
    kursi(x-.95,y,z,0); kursi(x+.95,y,z,math.pi); kursi(x+.95,y-.65,z,math.pi-.3)
def sofa(x,y,z,a,L=2.0):
    c,s=math.cos(a),math.sin(a); I_.obox('sofa',x,y,.85,L,z+.12,z+.44,a); I_.obox('sofa',x-.34*c,y-.34*s,.2,L,z+.44,z+.88,a)
    for sg in (-1,1): I_.obox('sofa',x-s*sg*L/2,y+c*sg*L/2,.85,.18,z+.12,z+.62,a)
YB=Y0+13.95
for z,zt in ((Z1,5.8),(Z2,14.4)):
    for i in range(int((X1-X0-1)/.42)): x=X0+.8+i*.42; I_.box('kayu',x,x+.24,YB-.07,YB,z,z+2.6)     # kisi kayu
    I_.box('red',X0+.5,X1-.1,YB-.12,YB,z+2.75,z+3.75); lw=3.6
    for cx in ((-1.2,) if z<2 else (-12,4)): quadw('logo',cx-lw/2,cx+lw/2,YB-.14,z+2.88,z+3.62,(.012,0,1,1))
    for i in range(9):                                                                     # lampu gantung + strip plafon
        x=X0+2.6+i*3.8; cap(I_,'black',(x,Y0+10.6,z+3.55),(x,Y0+10.6,zt),.012,.012,5); cap(I_,'black',(x,Y0+10.6,z+3.35),(x,Y0+10.6,z+3.55),.20,.05,12); I_.cyl('lamp',x,Y0+10.6,.13,.13,z+3.20,z+3.27,10)
    for yy in (Y0+4.4,Y0+8.4): I_.box('lamp',X0+1.5,X1-1.5,yy-.05,yy+.05,zt-.05,zt-.02)
    for i in range(12): x=X0+1.5+i*2.95; I_.quad('mesh',(x,Y0+.3,z+.012),(x+.025,Y0+.3,z+.012),(x+.025,YB,z+.012),(x,YB,z+.012))   # nat ubin
    for j in range(5): y=Y0+1.5+j*2.95; I_.quad('mesh',(X0+.5,y,z+.012),(X1,y,z+.012),(X1,y+.025,z+.012),(X0+.5,y+.025,z+.012))
for z,n_ in ((Z1,12),(Z2,12)):      # lampu sorot dinding + lis LED di bawah papan merah
    for i in range(n_): x=X0+2.2+i*2.95; I_.quad('sorot',(x-1.25,YB-.135,z),(x+1.25,YB-.135,z),(x+1.25,YB-.135,z+2.72),(x-1.25,YB-.135,z+2.72),[(0,0),(1,0),(1,1),(0,1)])
    I_.box('led',X0+.5,X1-.1,YB-.16,YB-.11,z+2.70,z+2.75); I_.box('led',X0+.5,X1-.1,YB-.16,YB-.11,z+3.76,z+3.81)
def cincin(x,y,z,r,w=.07,h=.09,m='led',n=40):   # lampu cincin
    Q=[(x+q*math.cos(k*2*math.pi/n),y+q*math.sin(k*2*math.pi/n),zz) for zz,q in ((z,r-w),(z,r),(z+h,r),(z+h,r-w)) for k in range(n)]
    I_.add(m,Q,[(a*n+k,a*n+(k+1)%n,((a+1)%4)*n+(k+1)%n,((a+1)%4)*n+k) for a in range(4) for k in range(n)])
# lantai 1
I_.box('white',-3.4,1.0,YB-2.7,YB-1.9,Z1,Z1+1.08); I_.box('red',-3.42,1.02,YB-2.73,YB-2.68,Z1+.72,Z1+.86); I_.box('kayu',-3.5,1.1,YB-2.8,YB-1.85,Z1+1.08,Z1+1.13)
for x in (-2.6,-.2): I_.box('black',x-.25,x+.25,YB-2.2,YB-2.17,Z1+1.2,Z1+1.52)
layar(-8.2,-5.4,YB-.2,Z1+1.0,Z1+2.55,0); layar(3.2,6.0,YB-.2,Z1+1.0,Z1+2.55,1); layar(-16.6,-14.0,YB-.2,Z1+1.0,Z1+2.5,2)
for x in (-16.8,-12.6): meja(x,YB-2.4,Z1)
sofa(12.6,YB-3.4,Z1,math.pi); sofa(9.8,YB-1.2,Z1,-math.pi/2); I_.box('kayu',10.1,11.1,YB-3.8,YB-3.0,Z1+.32,Z1+.38)
for x,y in ((14.2,YB-1.0),(-19,YB-.8),(2.2,YB-1.0),(-9.6,YB-1.0),(-19,Y0+1.2),(14.2,Y0+1.4)): tanaman(x,y,Z1)
for k,(n,x,y,a,c) in enumerate((('rocky',-1.9,Y0+2.55,2.7,(.86,.50,.02)),('ayla',4.2,Y0+9.2,-2.5,(.62,.02,.03)),('sigra',-7.6,Y0+9.4,-.55,(.86,.87,.88)),('granmax',11.4,Y0+5.8,-2.2,(.03,.03,.035)),('sigra',-16.2,Y0+4.3,-.9,(.50,.51,.53)))):
    I_.cyl('white',x,y,2.52,2.52,Z1,Z1+.05,48); I_.cyl('red',x,y,2.62,2.62,Z1,Z1+.03,48); cincin(x,y,Z1+.01,2.70,.06,.04); cincin(x,y,5.0,1.9); cincin(x,y,5.25,1.25); [cap(I_,'logam',(x+1.86*math.cos(q),y+1.86*math.sin(q),5.05),(x,y,5.8),.012,.012,4) for q in (0,2.1,4.2)]; put_car(x,y,a,Z1+.05,n,c)
    sx,sy=x+1.2,y-2.9 if y<Y0+5 else y-3.0; sy=max(sy,Y0+.9); cap(I_,'logam',(sx,sy,Z1),(sx,sy,Z1+1.0),.02,.02,6); I_.quad('spanduk',(sx-.35,sy-.02,Z1+1.0),(sx+.35,sy-.02,Z1+1.0),(sx+.35,sy+.10,Z1+1.35),(sx-.35,sy+.10,Z1+1.35),[(.5+.125*(k%4),0),(.625+.125*(k%4),0),(.625+.125*(k%4),.12),(.5+.125*(k%4),.12)])
# lantai 2
for x in (-15.5,-9,8): meja(x,YB-3.0,Z2)
sofa(1.5,YB-2.2,Z2,-math.pi/2); sofa(-3.5,YB-2.2,Z2,-math.pi/2); layar(-3.6,-.4,YB-.2,Z2+1.0,Z2+2.6,2); layar(9.4,12.4,YB-.2,Z2+1.0,Z2+2.6,0)
for x in (-19,-6,5,14): tanaman(x,Y0+1.5,Z2,1.1)
I_.build('isi',True,('pot','logam','black'))
UN=dict(baju=MERAH,cel=(.05,.05,.055))
for x in (-2.6,-.2): orang(x,YB-1.5,Z1,-math.pi/2,kepala=FIX.choice((0,1)),pose='bicara',**UN)
orang(-9.9,Y0+3.3,Z1,-1.0,pose='sapa',kepala=0,**UN); orang(1.6,Y0+7.6,Z1,.3,pose='bicara',kepala=1,**UN); orang(2.5,Y0+7.4,Z1,2.9,pose='diam'); orang(1.9,Y0+6.7,Z1,1.2,pose='diam')
orang(-4.6,Y0+11.0,Z1,2.8,pose='bicara',kepala=0,**UN); orang(-5.5,Y0+11.2,Z1,-.3,pose='diam'); orang(8.4,Y0+4.4,Z1,.2,pose='bicara',kepala=0,**UN); orang(8.6,Y0+3.4,Z1,1.1,pose='diam')
for x,zz in ((-16.8,Z1),(-12.6,Z1),(-15.5,Z2),(-9,Z2),(8,Z2)):
    y=YB-(2.4 if zz==Z1 else 3.0); orang(x-.95,y,zz,0,pose='duduk',**UN); orang(x+.95,y,zz,math.pi,pose='duduk'); orang(x+.95,y-.65,zz,math.pi-.3,pose='duduk')
orang(12.5,YB-3.7,Z1,math.pi,pose='duduk'); orang(12.5,YB-2.9,Z1,math.pi,pose='duduk'); orang(-3.8,YB-2.2,Z2,-math.pi/2,pose='duduk'); orang(1.8,YB-2.2,Z2,-math.pi/2,pose='duduk')
for P,t0,z,k in (([(13.5,Y0+1.6),(4.5,Y0+1.7),(5,Y0+4)],3,Z1,{}),([(-13.2,Y0+1.3),(-13.0,Y0+7.2),(-10.5,Y0+12.2)],6,Z1,UN),([(-18,Y0+2.3),(12,Y0+2.0)],9,Z2,{}),([(12,Y0+8),(-17,Y0+7.4)],2,Z2,UN),([(-12,Y0+1.4),(5,Y0+1.5)],14,Z2,{})): rute(orang(0,0,z,pose='jalan',**k),P,1.15,z,t0)
DLM=[]
for x0,x1,z,pw in ((X0+1,X1-1,5.6,520),(X0+1,X1-1,14.2,420)):    # cahaya ruangan
    d=bpy.data.lights.new('dlm','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=x1-x0,11; d.color=(1,.87,.70); d.energy=pw*1.15; DLM.append((d,pw*1.15)); q=bpy.data.objects.new('dlm',d); q.location=((x0+x1)/2,Y0+7,z); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)

for x,y,z in ((-1.9,Y0+2.55,5.0),(4.2,Y0+9.2,5.0),(-7.6,Y0+9.4,5.0),(11.4,Y0+5.8,5.0),(-16.2,Y0+4.3,5.0)):    # sorotan ke tiap mobil pajangan
    for dx,dy,pw,wr in ((-1.6,-2.0,900,(1,.93,.82)),(1.9,1.6,620,(.86,.93,1))):
        d=bpy.data.lights.new('sorotmobil','SPOT'); d.spot_size=1.25; d.spot_blend=.75; d.shadow_soft_size=.16; d.color=wr; d.energy=pw; DLM.append((d,pw)); q=bpy.data.objects.new('sorotmobil',d); q.location=(x+dx,y+dy,z+1.1); q.rotation_euler=(Vector((x,y,1.4))-q.location).to_track_quat('-Z','Y').to_euler(); COL.objects.link(q)

# ---------- halaman dealer ----------
orang(12.0,21.2,.2,-1.7,pose='sapa',kepala=0,**UN)
# Dio menyambut di depan pintu masuk
with bpy.data.libraries.load(HERE+'/mobil/dio.blend') as (a,b_): b_.objects=list(a.objects); b_.materials=list(a.materials)
for m in b_.materials: m.node_tree and fogify(m)
DIO=pt(None,(-8.9,20.3,.2),(0,0,.10)); DIO.scale=(.93,)*3
for o in b_.objects:
    if '_a' not in o.name and '_body' not in o.name: continue
    COL.objects.link(o); o.parent=DIO; o.hide_render='_a' in o.name
    if '_a' in o.name:      # satu pose per frame, bolak-balik 30 frame (1 detik)
        k=int(o.name.split('_a')[1].split('.')[0]); f=1; seq=list(range(16))+list(range(14,0,-1)); on=[seq[(f-1)%30]==k for f in range(1,NF+2)]
        for f in range(1,NF+1):
            if f==1 or on[f-1]!=on[f-2]: o.hide_render=not on[f-1]; o.keyframe_insert('hide_render',frame=f)
orang(11,16.2,.2,-2.0,pose='sapa',kepala=1,**UN)
for x,y,a in ((-3.2,17.0,.2),(6.4,18.2,1.6),(-17.6,17.6,.4),(17,11.8,-1.2),(26,11.6,.3)): orang(x,y,.2,a,pose='bicara',kepala=0,**UN); orang(x+.95*math.cos(a),y+.95*math.sin(a),.2,a+math.pi,pose='diam'); FIX.random()<.6 and orang(x+.7*math.cos(a+.9),y+.7*math.sin(a+.9),.2,a+math.pi+.8,pose='diam')
for P,t0,k in (([(10.5,10.9),(9.5,15),(6.5,21)],1,{}),([(-6,11.4),(-7.5,16.2),(-3,21)],13,{}),([(-19,15.8),(-3,15.4),(7,16.6)],11,UN),([(30,11.8),(16,12),(9,17)],7,{}),([(-18.5,21.3),(-1,21.2)],2,UN),([(3,11.2),(1.5,16),(4.5,21)],18,{}),([(4,10.8),(2.6,16),(5.3,21)],18,{})): rute(orang(0,0,pose='jalan',**k),P,1.2,.2,t0)
def jalur_mobil(o,P,z=.2):   # [(detik,x,y,arah)]
    d=0; K=[]; pr=None
    for t,x,y,a in P:
        if pr: d+=math.dist(pr,(x,y))
        pr=(x,y); o.location=(x,y,z); o.rotation_euler[2]=a; f=1+t*FPS; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',index=2,frame=f); K.append((f,d))
    spin(o,K)
def halus(t0,t1,P,n=16):
    P=np.array(P,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); R=[]
    for i in range(n+1): u=i/n; q=u*u*(3-2*u)*s[-1]; e=min(q+.4,s[-1]); f=lambda v:np.array([np.interp(v,s,P[:,0]),np.interp(v,s,P[:,1])]); p=f(q); a=f(e)-f(max(e-.8,0)); R.append((t0+(t1-t0)*u,p[0],p[1],math.atan2(a[1],a[0])))
    return R
def lengkung(a,b,c,n=10): return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in (k/n for k in range(n+1))]
o=put_car(0,0,0,.2,'sigra',(.86,.87,.88),True); jalur_mobil(o,halus(5.2,10.6,[(11.2,8.6)]+lengkung((10.8,10),(10.4,13.4),(6,13.6))+[(1.5,13.7)]))
o=put_car(0,0,0,.2,'ayla',(.62,.02,.03),True); jalur_mobil(o,halus(39.2,46.5,[(-17.5,13.6),(-10,13.5)]+lengkung((-10,13.5),(-6.6,13.3),(-5.4,10.0))))

# umbul-umbul + bendera
F_=Batch(); LU=[(0,0,.125,1),(.125,0,.25,1),(.25,0,.375,1),(.375,0,.5,1)]
for i,x in enumerate((-31.5,-28.5,-25.5,-22.5,-19.5,-16.5,-13.5,-10.5,15.2,18.2,21.2,24.2,27.2,30.2)):
    cap(F_,'white',(x,10.75,.2),(x,10.75,5.6),.035,.025,7); bendera(x+.03,10.75,1.7,.85,3.7,'spanduk',LU[i%4],-.25+.1*FIX.random(),.13,1.1+.3*FIX.random(),FIX.random(),6,10,.7)
for i,x in enumerate((-32.4,-30.6,-28.8)): cap(F_,'logam',(x,11.3,.2),(x,11.3,12.4),.06,.04,8); bendera(x+.05,11.3,10.4,2.7,1.8,'spanduk',((.52,.70,.98,.98) if i==1 else (.52,.40,.98,.66)),-.35,.26,1.35+.1*i,.3*i,14,5,1.3)
F_.build('tiang')

# ---------- trotoar & jalan: gerobak, kabel listrik, pejalan ----------
T_=Batch()
def gerobak(x,y,c,sg=1):
    T_.box('wall',x-.75,x+.75,y-.4,y+.4,.55,1.25,c); T_.box('winglass',x-.7,x+.7,y-.36,y+.36,1.25,1.7); T_.box('wall',x-.85,x+.85,y-.5,y+.5,1.7,1.78,c)
    for s in (-.5,.5): cakram(T_,'tyre',x+s,y-.40,.46,.26,.03)
    cap(T_,'logam',(x+1.6,y,.2),(x+1.6,y,2.5),.03,.03,6); n=12; P=[(x+1.6+1.35*math.cos(k*2*math.pi/n),y+1.35*math.sin(k*2*math.pi/n),2.15) for k in range(n)]
    for k in range(n): T_.add('wall',[P[k],P[(k+1)%n],(x+1.6,y,2.75)],[(0,1,2)],None,c if k%2 else (.92,.92,.90))
    for s in (-.4,.45): T_.box('tankr',x+1.6+s-.15,x+1.6+s+.15,y-sg*.8-.15,y-sg*.8+.15,.2,.62)
for x,y,c in ((-13,-12.4,(.10,.32,.55)),(8.5,-12.6,(.62,.10,.07)),(41,-12.2,(.12,.42,.25)),(-52,-12.4,(.75,.42,.06)),(78,-12.4,(.10,.32,.55)),(-60,9.4,(.62,.10,.07))): gerobak(x,y,c); orang(x,y+(.75 if y>0 else -.75),.18,math.copysign(math.pi/2,-y),pose='bicara'); orang(x+.6,y+(-1.0 if y>0 else 1.0),.18,math.copysign(math.pi/2,y),pose='diam')
def kabel(a,c,sag,r=.018):
    n=10; P=[Vector(a).lerp(Vector(c),k/n)-Vector((0,0,sag*4*(k/n)*(1-k/n))) for k in range(n+1)]
    for p,q in zip(P,P[1:]): T_.add('black',[tuple(p+Vector((0,0,r))),tuple(q+Vector((0,0,r))),tuple(q+Vector((0,r,-r))),tuple(p+Vector((0,r,-r))),tuple(p+Vector((0,-r,-r))),tuple(q+Vector((0,-r,-r)))],[(0,1,2,3),(3,2,5,4),(4,5,1,0)])
for ys,XS in ((-13.7,(-312,-282,-252,-222,-192,-162,-132,-102,-72,-44)),(-13.7,(64,94,124,154,184,214,244)),(10.0,(-252,-222,-192,-162,-132,-102,-72,-42)),(10.0,(104,134,164,194,224))):
    for x in XS:
        cap(T_,'concrete',(x,ys,.1),(x,ys,10.2),.17,.11,8); T_.box('concrete',x-.06,x+.06,ys-1.1,ys+1.1,9.3,9.45); T_.box('concrete',x-.05,x+.05,ys-.8,ys+.8,8.4,8.52)
        if FIX.random()<.3: cap(T_,'logam',(x+.45,ys,7.0),(x+.45,ys,7.9),.32,.32,10)
    for x,x2 in zip(XS,XS[1:]):
        for dy,z in ((-1,9.5),(0,9.5),(1,9.5),(-.7,8.55),(.7,8.55),(.2,7.6),(.25,7.4)): kabel((x,ys+dy,z),(x2,ys+dy,z),.35+.3*FIX.random(),.02 if z>7.7 else .04)
T_.build('trotoar',True,('tyre','logam','concrete'))
for i in range(64):
    n_=i%2; x=FIX.uniform(-75,85); y=FIX.uniform(7.9,9.9) if n_ else FIX.uniform(-13.2,-9.4)
    if n_ and -34<x<34 and FIX.random()<.35: continue
    o=orang(0,0,pose='jalan',z=.18); L=60; d=FIX.choice((-1,1)); rute(o,[(x-d*L/2,y),(x+d*L/2,y+FIX.uniform(-.2,.2))],FIX.uniform(1.0,1.4),.18,FIX.uniform(0,25),False)
for i in range(16): inst(PARKIR,(FIX.uniform(-32,-24)+i*.0,FIX.uniform(8,8.6),.18),1.57,1,FIX.choice(PAINT)) if False else None
b=at(20,-29)      # isi atap ruko seberang (dilewati drone)
A_=Batch(); wp=(b[2]-b[0])/5
for i in range(5):
    x0=b[0]+i*wp; z=.2+4.2+3.4
    for _ in range(3): x,y=x0+FIX.uniform(1.2,wp-1.2),FIX.uniform(b[1]+2,b[3]-2); A_.box('ac',x-.5,x+.5,y-.3,y+.3,z+.05,z+.75); A_.box('dark',x-.35,x+.15,y-.32,y-.30,z+.12,z+.68)
    x,y=x0+wp*.7,b[1]+4+FIX.random()*5
    if i%2: cap(A_,'tank',(x,y,z+1.1),(x,y,z+1.9),.55,.55,14); [A_.box('logam0',x+sx*.4-.04,x+sx*.4+.04,y+sy*.4-.04,y+sy*.4+.04,z,z+.7) for sx in (-1,1) for sy in (-1,1)]
    else: A_.box('wall',x-1.3,x+1.3,y-1.4,y+1.4,z,z+2.5,(.80,.78,.72),top='concrete'); A_.box('kayu0',x-.4,x+.4,y-1.45,y-1.4,z,z+2.0)
    if i in (0,3):
        for s in (0,3.6): cap(A_,'logam',(x0+1+s,b[1]+12,z),(x0+1+s,b[1]+12,z+1.9),.03,.03,6)
        for k in range(6): A_.box('wall',x0+1.15+k*.58,x0+1.6+k*.58,b[1]+11.99,b[1]+12.02,z+.85,z+1.8,FIX.choice(((.7,.1,.1),(.1,.2,.5),(.9,.9,.88),(.8,.6,.1),(.2,.5,.4))))
    cap(A_,'logam',(x0+.5,b[1]+1,z),(x0+.5,b[1]+1,z+3.2),.025,.02,5); [A_.box('logam0',x0-.1,x0+1.1,b[1]+1-.015,b[1]+1.015,z+2.4+k*.25,z+2.43+k*.25) for k in range(3)]
A_.build('atap',True,('tank','logam'))
# burung
burung((60,-150,46),(-60,60,62),1.0,9.5,13,3); burung((-90,40,30),(60,120,48),36,48,11,5); burung((40,110,60),(-50,30,72),29,38,9,8)
# angin: pohon dekat bergoyang
for o in list(COL.objects):
    if o.name.startswith(('tree','palm')) and abs(o.location.x)<75 and -75<o.location.y<40:
        A_=.030 if o.scale[0]>.5 else .07; ph=FIX.random()
        for ax,q in ((0,0),(1,.25)): cyc(o,'rotation_euler',ax,lambda u,q=q:A_*math.sin(2*math.pi*(u+q))+A_*.4*math.sin(4*math.pi*(u+q)),2.6+FIX.random(),ph)
