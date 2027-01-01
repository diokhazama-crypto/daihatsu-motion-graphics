import bmesh
# kegiatan warga sepanjang jalur: pejalan kaki, pedagang, pembeli, pemancing, main bola, bianglala, layang-layang, keluarga menyambut. Dijalankan di dalam scene.py.
W_=random.Random(23); WG=[]; BNV=[]; zl=ZP+.045
def muka_(x,y):      # tinggi permukaan tempat orang berpijak
    d,i=dekat(x,y); i=int(i[0]); d=float(d[0]); s=i-S0
    if kotak(x,y,186,448,-992,-797)<0: return zl+(.01 if y>-824 else 0)
    if -5<x<50 and -246<y<-180 and d>8.5: return ZTM+.13
    if 62<x<84 and -213<y<-191 and d>8.5: return ZTM+.13
    if s>-4 and d<8.6: return float(JZ[i])-.03*(d>7.8)
    if -86<s<-46 and d<14 and x>jalan(s)[0]: return zS
    if s<=-4 and d<5+2.8*float(ss(-32,-8,s)): return float(JZ[i])
    e=8.5 if s>-4 else 5+2.8*float(ss(-32,-8,s)); return float(JZ[i])-.03-min(.47,(d-e)/3.4*.47) if d<e+3.4 else max(float(tinggi(x,y)[0]),WL+.35)
SIPIL=dict(l=('tamu1','ngopi1','ngopi3','jual1','tamu3'),p=('tamu2','ngopi2','jual2')); _vr={}; _lod={}
def ringan(n):      # bentuk ringan untuk orang yang jauh dari kamera
    if n not in _lod:
        me=ORG[n].data.copy(); bm=bmesh.new(); bm.from_mesh(me); hl=[i for i,m in enumerate(me.materials) if m and m.name.startswith('helai')]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in hl],context='FACES'); bm.to_mesh(me); bm.free()
        q=bpy.data.scenes.get('lod') or bpy.data.scenes.new('lod'); o=bpy.data.objects.new('lod',me); q.collection.objects.link(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=.24; vl=q.view_layers[0]; vl.update(); _lod[n]=bpy.data.meshes.new_from_object(o.evaluated_get(vl.depsgraph),preserve_all_data_layers=True,depsgraph=vl.depsgraph); bpy.data.objects.remove(o)
    return _lod[n]
def ragam(n,jauh=False):      # orang dasar yang sama dengan warna baju lain
    u=W_.randrange(7); k=f"{n}{'j' if jauh else 'd'}{u}"
    if k in _vr: return k
    h=(0.,.0,.13,.33,.52,.62,.88)[u]; me=(ringan(n) if jauh else ORG[n].data).copy(); me.name=k
    for i,m in enumerate(me.materials):
        if m and ('kain' in m.name or 'hijab' in m.name):
            c=m.copy(); nt=c.node_tree; bs=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]; ln=bs.inputs['Base Color'].links
            if ln: src=ln[0].from_socket; hs=nt.nodes.new('ShaderNodeHueSaturation'); nt.links.new(src,hs.inputs['Color']); hs.inputs['Hue'].default_value=(.5+h)%1; hs.inputs['Saturation'].default_value=W_.uniform(.8,1.3); hs.inputs['Value'].default_value=W_.uniform(.75,1.45); nt.links.new(hs.outputs[0],bs.inputs['Base Color'])
            me.materials[i]=c
    o=bpy.data.objects.new(k,me); o['sendi']=ORG[n]['sendi']; _vr[k]=1; ORG[k]=o; return k
def org(jk,x,y,a,jenis='diam',t0=0,t1=99,jl=None,z=None,dekat_=None,**k):
    t0,t1=[v+3 if v>=14 else v for v in (t0,t1)]      # cerita digeser 3 detik sesudah terminal
    n=ragam(W_.choice(SIPIL[jk]) if jk in SIPIL else jk,t0>=14 if dekat_ is None else not dekat_); z0=muka_(x,y) if z is None else z; rg=hidup(n,x,y,z0,a,jenis,jl); rg['tampil']=(float(t0),float(t1))
    for q,v in k.items(): rg[q]=v
    WG.append((rg,jl,z0)); return rg
mk=lambda x,y,tx,ty: math.atan2(ty-y,tx-x)+math.pi/2      # arah badan menghadap titik
def jalur(P,v=1.25,t0=0.,jeda=0.):      # lintasan bolak-balik selama video
    T,L,i,d=t0,[(t0-60*0,*P[0])],0,1
    while T<74:
        j=i+d
        if not 0<=j<len(P): d=-d; continue
        T+=math.hypot(P[j][0]-P[i][0],P[j][1]-P[i][1])/v; i=j; L.append((T,*P[i]))
        if jeda and i in (0,len(P)-1): T+=jeda; L.append((T,*P[i]))
    return L
def pejalan(jk,P,v=1.25,t0=0,t1=99,mulai=0.,z=None,**k): return org(jk,*P[0],0,'diam',t0,t1,jalur(P,v,-mulai),z,**k)
sj=lambda s,o:tuple(float(q) for q in jalan(s,o)[:2])
def tepi(jk,s0,s1,o,t0,t1,mulai=0,v=1.25): P=[sj(s,o) for s in np.linspace(s0,s1,max(2,int(abs(s1-s0)/8)+1))]; return pejalan(jk,P,v,t0,t1,mulai)
def obrol(x,y,t0,t1,n=2,r=.55,z=None):
    a0=W_.random()*6.28
    for k in range(n): a=a0+6.283*k/n; p=(x+r*math.cos(a),y+r*math.sin(a)); org('lp'[k%2],*p,mk(*p,x,y),'bicara' if k==0 else 'dengar',t0,t1,None,z)
# ---------- benda ----------
B=Batch()
def payung(x,y,z,m,h=2.3,r=1.35): cap(B,'rangkab',(x,y,z),(x,y,z+h+.25),.022,.022,6); N=10; V=[(x+r*math.cos(6.283*k/N),y+r*math.sin(6.283*k/N),z+h-.25) for k in range(N)]; [B.add(m if k%2 else 'kputih',[V[k],V[(k+1)%N],(x,y,z+h+.2)],[(0,1,2)]) for k in range(N)]; [B.quad(m if k%2 else 'kputih',V[k],V[(k+1)%N],(*V[(k+1)%N][:2],z+h-.42),(*V[k][:2],z+h-.42)) for k in range(N)]
MT['kputih']=kain('kputih',(.84,.83,.79),None,True,.05)
def gerobak(x,y,a,z,m,bar,papan_,py=True):      # a = arah muka pembeli
    c,s=math.cos(a),math.sin(a); f=lambda u,v,q:(x+u*c-v*s,y+u*s+v*c,z+q)
    def bx(mm,u0,u1,v0,v1,z0,z1): B.add(mm,[f(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)])
    bx(m,-.38,.38,-.85,.85,.38,.92); bx('kayutua',-.45,.62,-.92,.92,.92,.97); [bx('rangkab',u-.02,u+.02,v-.02,v+.02,.97,1.98) for u in (-.36,.36) for v in (-.83,.83)]; bx(m,-.50,.55,-.98,.98,1.98,2.06); bx(m,.55,.58,-.98,.98,1.80,2.06)
    B.add('papan',[f(.385,-.80,.45),f(.385,.80,.45),f(.385,.80,.86),f(.385,-.80,.86)],[(0,1,2,3)],[[(0,1-(papan_+1)/10),(1,1-(papan_+1)/10),(1,1-papan_/10),(0,1-papan_/10)]])
    for v in (-.5,.5): R_=[f(u,v,.30+h) for u,h in [(.30*math.cos(6.283*k/16),.30*math.sin(6.283*k/16)) for k in range(16)]]; tabung(B,'hitamk',R_+R_[:1],.035,6)
    for k in range(7): v=-.72+k*.24; q=f(-.05+.2*(k%2),v,.97); B.cyl(WR[(k+bar)%6],q[0],q[1],.055,.055,q[2],q[2]+.16+.10*(k%3),8)
    if py: payung(*f(1.25,1.0,0)[:2],z,('tr','tb','tg','ty')[bar%4])
def meja(x,y,z,m='w_biru'):
    B.cyl('kputih',x,y,.42,.42,z+.72,z+.75,14); B.cyl('rangkab',x,y,.03,.03,z,z+.72,6); B.cyl(WR[W_.randrange(6)],x+.12,y-.1,.035,.04,z+.75,z+.87,8); B.cyl('kopi' if 'kopi' in MT else 'kayutua',x-.15,y+.12,.035,.04,z+.75,z+.83,8)
def bangku(x,y,z,m): B.box(m,x-.19,x+.19,y-.19,y+.19,z+.40,z+.44); [B.box(m,x+a-.02,x+a+.02,y+b-.02,y+b+.02,z,z+.40) for a in (-.16,.16) for b in (-.16,.16)]
def duduk(jk,x,y,tx,ty,t0,t1,z=None,j='ngopi'): z=muka_(x,y) if z is None else z; bangku(x,y,z,W_.choice(('w_merah','w_biru','w_hijau'))); org(jk,x,y,mk(x,y,tx,ty),j,t0,t1,None,z-.09,mj=.86)
def warung(s,o,sisi,pp,t0,t1,bar):      # gerobak, penjual, pembeli, meja berpengunjung, motor parkir di tepi jalan
    x,y=sj(s,o); z=muka_(x,y); th=float(jalan(s)[3]); a=th-sisi*math.pi/2; f=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)); gerobak(x,y,a,z,('w_hijau','w_merah','w_biru','w_kuning')[bar%4],bar,pp)
    q=f(-.95,0); org('jual1' if bar%2 else 'jual2',*q,mk(*q,x,y),'meracik',t0,t1); q=f(1.15,-.3); org('lp'[bar%2],*q,mk(*q,x,y),'bicara',t0,t1); q=f(1.35,.45); org('lp'[1-bar%2],*q,mk(*q,x,y),'dengar',t0,t1)
    m_=f(-.2,-3.0); zm=muka_(*m_); meja(*m_,zm); [duduk('lp'[k%2],*f(-.2+u,-3.0+v),*m_,t0,t1) for k,(u,v) in enumerate(((.72,0),(-.72,0),(0,-.75)))]; q=f(1.0,2.9); motor(('vario','scoopy','nmax','stylo')[bar%4],*q,muka_(*q),a+.5,''); q=f(.9,3.8); motor(('stylo','vario','scoopy','nmax')[bar%4],*q,muka_(*q),a+.6,'')
# ---------- 1. gerbang & ruas awal (detik 0-17) ----------
aS=.27; fS_=lambda u,v:(17+u*math.cos(aS)-v*math.sin(aS),67+u*math.sin(aS)+v*math.cos(aS)); zS=ZSP+.035      # SPBU: petugas, antrean mobil & motor
for k,(u,v,n,c) in enumerate(((-5.6,-.6,'ayla',(.62,.02,.03)),(1.9,.4,'sigra',(.86,.87,.88)),(-5.6,-6.8,'granmax',(.86,.87,.88)),(9.5,0,'rocky',(.45,.46,.48)))): put_car(*fS_(u,v),aS+math.pi/2,zS,n,c); q=fS_(u-.95-.2,v+1.6); org('jual1',*q,aS+1.2,'kerja',0,6,None,zS)
for k in range(5): q=fS_(-9.4,-1.5-2.1*k); [x for x in (motor(('vario','scoopy','nmax','stylo','vario')[k],*q,zS,aS+math.pi/2,''))]; q=fS_(-10.1,-1.4-2.1*k); org('lp'[k%2],*q,aS+math.pi,'diam' if k%2 else 'dengar',0,6,None,zS)
obrol(*fS_(12,7.5),0,6,3,.6,zS); obrol(*fS_(18,8),0,6,2,.6,zS); put_car(*fS_(20,2),aS+.1,zS,'sigra',(.03,.03,.035)); pejalan('p',[fS_(-16,-12),fS_(5,8.5)],1.1,0,6,0,zS)
warung(-25,-13.2,-1,5,0,9,1);  warung(63,11.8,1,7,3,17,3); warung(112,-11.6,-1,1,6,20,0); warung(150,11.6,1,4,9,20,2)
for a in (('l',14,70,8.2,2,15,6),('p',15.2,71,8.9,2,15,6.1),('l',60,10,-8.2,1,15,3),('p',96,40,8.15,4,16,10),('l',120,70,-8.2,6,18,0),('p',121,71,-8.9,6,18,0),('l',170,130,8.2,8,20,12),('p',-40,-16,8.6,0,8,0),('l',-18,-50,-8.9,0,8,0)): tepi(*a)
f=g_w=lambda u,v:(u*math.cos(AG)-v*math.sin(AG),u*math.sin(AG)+v*math.cos(AG))
FT=[]      # yang memotret: dua tangan memegang ponsel setinggi wajah
def foto_orang(pg,objek,t0,t1,z=None):      # noqa
    c=np.mean(objek,0); [org('plp'[k%3],*p,mk(*p,*pg),'sambut' if k==1 else 'diam',t0,t1,None,z) for k,p in enumerate(objek)]; rg=org('l',*pg,mk(*pg,*c),'diam',t0,t1,None,z); FT.append(rg)
foto_orang(f(13.6,14.5),[f(12.4,9.6),f(13.2,9.5),f(14.0,9.7)],0,8)
for s,o in ((26,-9.9),(44,-10.2),(88,-10.0),(95,10.3),(134,-11.3)): obrol(*sj(s,o),2,20,2+W_.randrange(2))
for s,o in ((34,-9.9),(36,-9.9),(72,-11.6),(104,11.4),(106,11.5)): x,y=sj(s,o); motor(W_.choice(('vario','scoopy','nmax','stylo')),x,y,muka_(x,y),W_.uniform(.2,.7),'')
# pasar Desa Janju: pengunjung, pedagang, motor & mobil parkir
zp=float(tinggi(8,-92)[0])+.07
for x,y,n in ((6,-90,3),(10,-96,2),(8,-101,3),(13,-92,2)): obrol(x,y,2,20,n,.6,zp)
for P,v,j in (([(14,-88),(3,-93),(4,-102)],1.,'p'),([(15,-102),(5,-89)],1.1,'l'),([(11,-86),(12,-103)],1.,'p'),([(3,-97),(15,-95)],1.1,'l')): pejalan(j,P,v,2,20,W_.uniform(0,6),zp)
for k in range(9): x,y=(-4+1.5*(k%3),-82.6) if k<3 else (-9+4*(k%3),-90.2) if k<6 else (-10+4*(k%3),-104.); org('lp'[k%2],x,y,W_.uniform(0,6.28),'bicara' if k%3 else 'dengar',2,20,None,zp+.22)
for k in range(5): motor(('vario','scoopy','nmax','stylo','vario')[k],12.6+.35*k,-97.5-1.1*k,zp,.25,'')
put_car(9,-86.6,1.8,zp,'granmax',(.86,.87,.88))
# terminal & Indomaret (detik 11-22): calon penumpang, sopir, pembeli
for x,y,n in ((41,-243.5,3),(45,-242.5,2),(36,-243,2),(8.5,-204,3),(18,-219,2),(9,-222,3),(30,-241.5,2),(39,-214,2)): obrol(x,y,7,20,n)
for P,v,j in (([(38,-206),(30,-240)],1.2,'l'),([(12,-215),(40,-240)],1.25,'p'),([(44,-200),(10,-199)],1.2,'l'),([(6,-228),(25,-205)],1.1,'p'),([(68.4,-200),(65.5,-206),(67.8,-208)],1.,'p'),([(66,-197),(68,-205)],1.1,'l')): pejalan(j,P,v,7,20,W_.uniform(0,6))
obrol(67.2,-199.3,7,20,2); [motor(n,x,y,ZTM+.13,a,'') for n,x,y,a in (('vario',67.3,-195.6,-.1),('scoopy',67.5,-196.7,-.1),('nmax',40,-236.5,1.2),('stylo',41.2,-236.8,1.2),('vario',42.4,-237,1.2))]
gerobak(43.5,-225,.1,ZTM+.13,'w_kuning',1,5); org('jual1',42.5,-225,math.pi/2,'meracik',7,20); obrol(45.3,-225.3,7,20,2)
# ---------- 2. stadion: latihan bola (detik 14-27) ----------
sx_,sy_=STAD
for k in range(12): a,b=W_.uniform(-26,26),W_.uniform(-62,62); pejalan('l',[(sx_+a+W_.uniform(-12,12),sy_+b+W_.uniform(-14,14)) for _ in range(4)],2.9,14,29,W_.uniform(0,6),ZS+.09)
for k in range(5): P=[(sx_+51*math.cos(t),sy_+51*math.sin(t)+(40 if math.sin(t)>0 else -40)) for t in np.linspace(-1.2,1.2,14)]; pejalan('lp'[k%2],P,2.5,14,29,k*5.,ZS+.07)
la_lp=math.radians(-12); fb_lp=lambda u,v,q=.13:(86+u*math.cos(la_lp)-v*math.sin(la_lp),-678+u*math.sin(la_lp)+v*math.cos(la_lp))
tx_lp,ty_lp,ta_lp=63.8,-751.,math.radians(13.4); ft_lp=lambda u,v:(tx_lp+u*math.cos(ta_lp)-v*math.sin(ta_lp),ty_lp+u*math.sin(ta_lp)+v*math.cos(ta_lp)); zt_lp=float(tinggi(tx_lp,ty_lp)[0])+.30
# lapangan berpagar: main bola; lapangan tenis: ganda
for k in range(14): u,v=W_.uniform(-13,13),W_.uniform(-20,20); pejalan('l',[fb_lp(u+W_.uniform(-8,8),v+W_.uniform(-10,10)) for _ in range(4)],2.8,14,34,W_.uniform(0,6),ZS+.12,dekat_=True)
for u,v in ((-3,-10.5),(2.6,-6),(3,10.8),(-2.4,6.5)): pejalan('lp'[u>0],[ft_lp(u+a,v+b) for a,b in ((-1.6,0),(1.5,.7),(-.4,-1.),(1.2,.2))],2.1,14,34,W_.uniform(0,3),zt_lp+.03,dekat_=True)
for x,y in (ft_lp(-7.6,4),(58,-730),(50,-735)): obrol(x,y,14,34,2,.6,zt_lp+.03 if y<-740 else None)
# ---------- 3. danau utara & danau samping tugu: pemancing, dermaga, perahu ----------
DM=(279.,-1003.); zd=WL+.75; B.box('kayutua',277.6,280.4,-1021,-1001,zd-.12,zd); B.box('kayutua',275,283,-1026,-1021,zd-.12,zd); [B.cyl('kayutua',x,y,.10,.10,WL-1.8,zd+(.9 if abs(y+1021)<6 else .0),8) for x,y in ((277.7,-1006),(280.3,-1006),(277.7,-1013),(280.3,-1013),(275.1,-1021),(282.9,-1021),(275.1,-1025.9),(282.9,-1025.9))]; [cap(B,'kayutua',p,q,.04,.04,6) for p,q in (((275.1,-1025.9,zd+.85),(282.9,-1025.9,zd+.85)),((275.1,-1021,zd+.85),(275.1,-1025.9,zd+.85)),((282.9,-1021,zd+.85),(282.9,-1025.9,zd+.85)))]
JR=[]
def mancing(x,y,tx,ty,t0,t1,z=None): rg=org('l',x,y,mk(x,y,tx,ty),'diam',t0,t1,None,z); JR.append((rg,Vector((tx,ty,WL))))
mancing(276.4,-1025.2,270,-1040,27,99,zd); mancing(281.6,-1025.2,286,-1040,27,99,zd); mancing(282.3,-1022.3,296,-1026,27,99,zd); obrol(279,-1023.2,27,99,2,.5,zd)
SH=DANAU[0]
def pantai(x,y):      # geser ke tepi danau terdekat, 2 m di darat
    c=SH.mean(0); d=c-np.array([x,y]); d/=np.hypot(*d); p=np.array([x,y],float)
    while jtepi(p[:1],p[1:],SH)[0]>1.8 and not dalam(p[0],p[1],SH): p+=d*.2
    return tuple(p),tuple(p+d*9)
for x,y in ((318,-985),(333,-985),(346,-985),(372,-990),(250,-1090),(250,-1120)): p,q=pantai(x,y); mancing(*p,*q,27,99)
for P in ([(296,-1001.5),(330,-1002),(352,-1002),(376,-1008)],[(375,-1007),(340,-1001),(310,-1001)],[(262,-1002.5),(292,-1000.5),(300,-990),(300,-978)]): a=W_.uniform(0,20); pejalan('l',P,1.15,27,99,a); pejalan('p',[(x+.3,y+.75) for x,y in P],1.15,27,99,a)
b_=Batch(); N=14; U=lambda u:(.62*math.sin(math.pi*min(1,max(0,.04+.92*u)))**.55)
for k in range(N):
    a,c=k/N,(k+1)/N; X_=lambda u:-2.9+5.8*u; Z_=lambda u:.42+.35*abs(2*u-1)**3
    for sg in (-1,1): b_.quad('w_biru' if sg else 'w_biru',(X_(a),sg*U(a),Z_(a)),(X_(c),sg*U(c),Z_(c)),(X_(c),sg*U(c)*.5,-.12),(X_(a),sg*U(a)*.5,-.12)); b_.quad('w_putih',(X_(a),sg*U(a),Z_(a)),(X_(c),sg*U(c),Z_(c)),(X_(c),sg*(U(c)+.05),Z_(c)+.06),(X_(a),sg*(U(a)+.05),Z_(a)+.06))
    b_.quad('kayutua',(X_(a),-U(a)*.7,.06),(X_(c),-U(c)*.7,.06),(X_(c),U(c)*.7,.06),(X_(a),U(a)*.7,.06))
b_.box('kayutua',-1.5,-1.1,-.5,.5,.30,.34); b_.box('kayutua',.9,1.3,-.5,.5,.30,.34); PRH=b_.build('perahu',False); PR_=[]
for (cx,cy,rx,ry,w0,f0),(t0,t1) in (((322,-1075,42,36,.035,1.025),(27,99)),((290,-1050,16,12,.05,.65),(27,99)),((285,-560,22,60,.03,0.),(14,30)),((240,-700,12,20,.05,2.),(14,32))):
    o=inst(PRH,(0,0,0)); r1=org('l',cx,cy,0,'ngopi',t0,t1,None,WL,mj=.62); r2=org('lp'[int(f0)%2],cx,cy,0,'ngopi',t0,t1,None,WL,mj=.62); PR_.append((o,r1,r2,cx,cy,rx,ry,w0,f0))
# ---------- 4. lapangan tugu (detik 26-60) ----------
T0,T1=26,99
for k in range(13):      # pengunjung & penjual angkringan di tenda yang sudah ada
    x=228+k*4.3; y=-976.+(k%2)*.5
    for i,(dx,dy) in enumerate(((-.6,.75),(.3,.8),(-.3,-.8),(.6,-.75))):
        if (k*3+i*2)%5<3: org('lp'[(k+i)%2],x+dx,y+dy,0 if dy>0 else math.pi,'ngopi' if i%2 else 'makan',T0,T1,None,zl-.09,mj=.84)
for k,x in enumerate((230,243,256,269,282)): gerobak(x,-980.2,math.pi/2,zl,('w_merah','w_hijau','w_biru','w_kuning')[k%4],k,(9,8,4,0,5)[k],False); org('jual1' if k%2 else 'jual2',x+.2,-981.1,math.pi,'meracik',T0,T1)
for k,(x,y,pp) in enumerate(((330,-905,8),(336,-905.5,5),(342,-905,9),(326,-966,7),(333,-967,8),(258,-905,5),(252,-905.4,8))):      # gerobak di pelataran + pembeli
    gerobak(x,y,math.pi/2,zl,('w_hijau','w_merah','w_kuning','w_biru')[k%4],k,pp); org('jual2' if k%2 else 'jual1',x,y-.95,math.pi,'meracik',T0,T1); org('pl'[k%2],x-.3,y+1.2,0,'bicara',T0,T1); k%3 or org('lp'[k%2],x+.5,y+1.35,0,'dengar',T0,T1); q=(x+.3,y+4.); meja(*q,zl); [duduk('lp'[(k+i)%2],q[0]+u,q[1]+v,*q,T0,T1) for i,(u,v) in enumerate(((.75,0),(-.75,.1),(0,.78))) if (k+i)%3]
for P,jk in (([(262,-846),(276,-872),(272,-930),(250,-955)],'lpl'),([(322,-850),(352,-880),(350,-932),(326,-938)],'pl'),([(228,-900),(268,-915),(282,-936)],'lp'),([(395,-850),(360,-895),(385,-955)],'plp'),([(318,-900),(326,-925),(345,-975)],'pl'),([(240,-950),(285,-984),(300,-985),(300,-1000)],'lp'),([(225,-845),(240,-880),(232,-925)],'pl'),([(405,-840),(405,-980)],'l'),([(215,-980),(290,-972)],'p')):
    m0=W_.uniform(0,40); [pejalan(j,[(x+.75*k,y+.35*k) for x,y in P],1.15,T0,T1,m0) for k,j in enumerate(jk)]
OV=[(313+62*math.cos(t),-905+58*math.sin(t)) for t in np.linspace(math.pi*.55,math.pi*1.95,26)]
for k in range(5): pejalan('lp'[k%2],OV,2.5,T0,T1,7*k+.4*k)      # joging mengitari lapangan
foto_orang((307.5,-914.),[(306.2,-919.4),(307.1,-919.6),(308.0,-919.4),(308.9,-919.5)],T0,T1,zl); foto_orang((280,-951),[(285.3,-950.2),(285.4,-951.2)],T0,T1,zl); foto_orang((304,-985),[(303,-979.8),(304,-980),(305,-979.8)],T0,T1,zl)
for k,(x,y) in enumerate(((219.8,-842),(220.2,-856),(219.6,-874),(220.1,-892),(219.8,-934),(220.3,-950))):      # depan kios
    obrol(x,y,T0,T1,2+k%2); meja(x+.2,y-3,zl); [duduk('pl'[i],x+.2+d,y-3.,x+.2,y-3,T0,T1) for i,d in enumerate((-.75,.75))]; payung(x+.2,y-2.9,zl,('tr','tb','tg','ty')[k%4])
for k in range(16): motor(('vario','scoopy','nmax','stylo')[k%4],226+(k%8)*.95,(-866. if k<8 else -938.)+W_.uniform(-.1,.1),zl,1.57+W_.uniform(-.08,.08),'b' if k%4==0 else '')
for k in range(9): motor(('scoopy','vario','stylo','nmax')[k%4],320+k*.95,-973.+W_.uniform(-.1,.1),zl,1.57+W_.uniform(-.08,.08),'')
for k in range(8): x,y=348+(k%4)*3.2,-948-(k//4)*3.4; B.box(WR[k%6],x,x+2.2,y,y+1.7,zl,zl+.03); [B.box(WR[W_.randrange(6)],x+.2+i*.38,x+.45+i*.38,y+.2+j*.45,y+.5+j*.45,zl+.03,zl+.12+.2*W_.random()) for i in range(5) for j in range(3)]; k%2 or org('pl'[k//2%2],x+1.1,y+2.3,0,'bicara',T0,T1); k%3 or org('p',x+1.,y-.6,math.pi,'dengar',T0,T1)      # lapak gelaran
# tambahan keramaian: rombongan, keluarga, anak-anak berlarian, tenda jajanan & lingkaran motif lantai (ada di citra satelit)
def bebas(x,y): return math.hypot(x-TUGU[0],y-TUGU[1])>17 and not(288<x<313 and y>-914) and math.hypot(x-330,y+842)>10
def acak():
    while True:
        x,y=W_.uniform(222,410),W_.uniform(-984,-836)
        if bebas(x,y): return x,y
def lintas(n=4):
    while True:
        P=[acak()]
        while len(P)<n:
            q=acak(); p=P[-1]
            if 18<math.dist(p,q)<60 and all(bebas(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u) for u in np.linspace(0,1,12)): P.append(q)
        return P
for k in range(34):
    P=lintas(); m0=W_.uniform(0,40); jk=('lp','pl','p','l','lpp','ll')[k%6]; [pejalan(j,[(x+.7*i,y+.3*i) for x,y in P],1.1+.03*(k%7),T0,T1,m0) for i,j in enumerate(jk)]
    if k%4==0: pejalan('pl'[k%2],[(x-.6,y-.35) for x,y in P],1.1+.03*(k%7),T0,T1,m0).scale=(.64,)*3
for k in range(9): P=[(326+W_.uniform(-14,34),-880+W_.uniform(-22,22)) for _ in range(6)]; pejalan('lp'[k%2],P,2.1,T0,T1,W_.uniform(0,9)).scale=(.62,)*3
for k in range(20): x,y=acak(); obrol(x,y,T0,T1,2+k%3,.6+.1*(k%3))
pejalan('p',[(306,-903),(330,-899),(346,-905)],1.1,T0,T1,11); pejalan('l',[(306,-902),(330,-898),(346,-904)],1.1,T0,T1,11); pejalan('l',[(305.4,-901.3),(329.4,-897.3),(345.4,-903.3)],1.1,T0,T1,11).scale=(.64,)*3; obrol(316,-907,T0,T1,3); obrol(290,-917,T0,T1,2)
MT['motif1']=halus_mat('motif1',(.30,.13,.085),(.24,.12,.08),.45,.6,.4,60); MT['motif2']=halus_mat('motif2',(.62,.58,.48),(.54,.50,.41),.45,.6,.4,60); cm_=(345.6,-889.)
for r0,r1,m in ((14.6,13.9,'motif1'),(13.9,13.0,'motif2'),(13.0,12.7,'motif1'),(5.2,4.6,'motif1')):
    for k in range(96): a,c=6.283185*k/96,6.283185*(k+1)/96; B.quad(m,*[(cm_[0]+r*math.cos(t_),cm_[1]+r*math.sin(t_),zl+.004) for r,t_ in ((r1,a),(r0,a),(r0,c),(r1,c))])
for k in range(8): a=6.283185*k/8; q=lambda r,t_:(cm_[0]+r*math.cos(t_),cm_[1]+r*math.sin(t_),zl+.006); B.quad('motif1',q(4.6,a-.20),q(12.7,a),q(4.6,a+.20),q(3.6,a)); 
for k in range(10):      # tenda jajanan di sisi timur
    x,y=404.,-978+k*13.; m=('tr','ty','tb','tg')[k%4]; [cap(B,'rangkab',(x+a,y+b,zl),(x+a,y+b,zl+2.3),.03,.03,6) for a in (-1.5,1.5) for b in (-1.5,1.5)]; V=[(x-1.7,y-1.7,zl+2.3),(x+1.7,y-1.7,zl+2.3),(x+1.7,y+1.7,zl+2.3),(x-1.7,y+1.7,zl+2.3),(x,y,zl+3.4)]; B.add(m,V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]); [B.quad(m,V[i],V[(i+1)%4],(*V[(i+1)%4][:2],zl+2.0),(*V[i][:2],zl+2.0)) for i in range(4)]
    gerobak(x-1.1,y,math.pi,zl,('w_hijau','w_merah','w_kuning','w_biru')[k%4],k,k,False); org('jual1' if k%2 else 'jual2',x-.1,y,-math.pi/2,'meracik',T0,T1); org('p' if k%2 else 'l',x-2.4,y+.3,math.pi/2,'bicara',T0,T1); k%2 and org('l',x-2.5,y-.5,math.pi/2,'dengar',T0,T1)
# penjual balon
BL=Batch(); r_=random.Random(4)
for k in range(26): a,h=k*2.4,r_.uniform(0,1); q=(.55*math.cos(a)*(1-abs(h-.5)),.55*math.sin(a)*(1-abs(h-.5)),2.5+1.1*h); bola(BL,WR[k%6],*q,.17,12,8); cap(BL,'kputih',(0,0,1.25),q,.004,.004,4)
BLN=inst(BL.build('balon',False),(0,0,0)); BLR=pejalan('jual1',[(318,-912),(324,-930),(316,-908)],.6,T0,T1,4)
# keramaian di timur tugu (detik 55-62)
gerobak(333,-938,.5,zl,'w_merah',2,8); org('jual2',332.1,-938.5,mk(332.1,-938.5,334,-937.5),'meracik',T0,T1); obrol(334.9,-936.6,T0,T1,3); meja(329,-931,zl); [duduk('lpl'[i],329+a,-931+b,329,-931,T0,T1) for i,(a,b) in enumerate(((.75,0),(-.75,0),(0,-.75)))]; payung(329.1,-930.9,zl,'tb')
for k in range(7): a,b=323+W_.uniform(-6,6),-922+W_.uniform(-6,6); pejalan('l',[(a+W_.uniform(-5,5),b+W_.uniform(-5,5)) for _ in range(4)],2.4,T0,T1,W_.uniform(0,6),mj=.74)      # anak-anak main bola
for x,y,n in ((340,-928,3),(336,-948,2),(326,-944,4),(345,-941,2)): obrol(x,y,T0,T1,n)
# keluarga menyambut perantau
SAMBUT=(52.5,63.8); [org(j,x,y,mk(x,y,297.5,-909.5),g,T0,T1,None,zl,True) for j,x,y,g in (('tamu3',300.6,-908.6,'sambut'),('jual2',301.2,-907.5,'sambut'),('tamu2',300.3,-906.6,'sambut'),('l',302.1,-909.3,'dengar'))]
# bianglala pasar malam di timur pintu masuk (ada di foto udara)
CX,CY,RB,ZC=330.,-842.,6.2,zl+7.4
for sg in (-1,1): [cap(B,'w_putih',(CX+d,CY+sg*1.5,zl),(CX,CY+sg*.9,ZC),.09,.07,8) for d in (-4,4)]
KR=Batch(); [cap(KR,'w_biru',(0,-.75,0),(0,.75,0),.12,.12,10)]
for sg in (-.7,.7):
    for k in range(10): a,c=6.283*k/10,6.283*(k+1)/10; p,q=(RB*math.cos(a),sg,RB*math.sin(a)),(RB*math.cos(c),sg,RB*math.sin(c)); cap(KR,'w_putih',(0,sg,0),p,.04,.04,6); cap(KR,WR[k%6],p,q,.05,.05,6); cap(KR,'w_putih',tuple(.55*v if i!=1 else v for i,v in enumerate(p)),tuple(.55*v if i!=1 else v for i,v in enumerate(q)),.03,.03,6)
for k in range(10): a=6.283*k/10; cap(KR,'rangkab',(RB*math.cos(a),-.7,RB*math.sin(a)),(RB*math.cos(a),.7,RB*math.sin(a)),.03,.03,6)
RD=inst(KR.build('bianglala',False),(CX,CY,ZC)); GD=[]
for k in range(10):
    g=Batch(); m=WR[k%6]; g.box(m,-.62,.62,-.55,.55,-1.75,-1.68); [g.box(m,*q,-1.68,-1.05) for q in ((-.62,.62,-.55,-.51),(-.62,.62,.51,.55),(-.62,-.58,-.55,.55),(.58,.62,-.55,.55))]; [cap(g,'w_putih',(a,b,-1.05),(0,b,0),.02,.02,5) for a in (-.55,.55) for b in (-.52,.52)]; N=10; V=[(.85*math.cos(6.283*i/N),.85*math.sin(6.283*i/N),-.28) for i in range(N)]; [g.add(m if i%2 else 'kputih',[V[i],V[(i+1)%N],(0,0,.10)],[(0,1,2)]) for i in range(N)]; GD.append(inst(g.build(f'gondola{k}',False),(0,0,0)))
[B.obox('w_kuning',CX+dx,CY-6,1.6,1.2,zl,zl+2.2,0) for dx in (-3,)]; obrol(CX-.5,CY-5,T0,T1,3,.8); obrol(CX+3.2,CY-6.2,T0,T1,2)
# layang-layang
LY=[]
for k,(x,y) in enumerate(((372,-870),(382,-900),(262,-890))): g=Batch(); g.add(WR[k],[(0,0,.9),(.62,0,.25),(0,0,-.75),(-.62,0,.25)],[(0,1,2,3)]); [g.quad(WR[(k+2)%6],(.03*(-1)**i,0,-.75-i*.3),(.10*(-1)**i,0,-.75-i*.3),(.08*(-1)**(i+1),0,-1.05-i*.3),(.0,0,-1.05-i*.3)) for i in range(7)]; o=inst(g.build(f'layang{k}',False),(0,0,0),0,1.5); rg=org('l',x,y,mk(x,y,x-14,y-16),'diam',T0,T1,None,zl); LY.append((o,rg,x,y)); obrol(x+2.5,y+1,T0,T1)
B.build('warga_benda')
# joran pancing
jb=Batch(); cap(jb,'kayutua',(0,0,0),(0,0,3.3),.014,.004,6); JRN=jb.build('joran',False); JO=[inst(JRN,(0,0,0)) for _ in JR]
ph=Batch(); ph.box('hitamk',-.075,.075,-.006,.006,-.04,.04); PHN=ph.build('ponsel',False); PO=[inst(PHN,(0,0,0)) for _ in FT]
# kendaraan di jalan lapangan & jalan kantor: (benda, lintasan, laju, jarak awal, motor)
RT=[]
def rute(os_,P,v,d0,mt): P=_hl(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; RT.append((os_,P,d,v,d0,mt))
def _hl(P,it=3):
    P=np.array(P,float)
    for _ in range(it): Q=np.empty((2*len(P)-2,2)); Q[0::2]=P[:-1]*.75+P[1:]*.25; Q[1::2]=P[:-1]*.25+P[1:]*.75; P=np.vstack([P[:1],Q,P[-1:]])
    return P
T_IM=[(194,-806.3),(300,-806.3),(424,-806.3),(436,-808),(436.5,-830),(436.5,-1000),(436.5,-1320)]; T_BR=[(430,-1320),(430,-1000),(430,-835),(428,-816),(415,-815.5),(300,-815.5),(194,-815.5)]
for k,(n,pr_) in enumerate((('vario','naik1'),('scoopy','naik2'),('nmax','naik1'),('stylo','naik2'),('scoopy','naik1'),('vario','naik2'))): rute(naik(n,'b' if k%3==0 and n in('scoopy','vario','nmax') else '',pr_,0,0,0,0),T_IM if k%2 else T_BR,8.5+k*.4,k*118.,1)
for k,(n,c) in enumerate((('ayla',(.75,.62,.03)),('sigra',(.86,.87,.88)),('rocky',(.62,.02,.03)),('granmax',(.86,.87,.88)))): rute([put_car(0,0,0,0,n,c)],T_IM if k%2 else T_BR,8.,60+k*165.,0)
def letak(o,x,y,z,h,mt,akhir):
    o.rotation_mode='XYZ'
    if mt and akhir and 'dx' not in o: o['dx']=o.location.x; o['dz']=o.location.z
    px=o.get('dx',0.) if akhir else 0.; o.location=(x+px*math.cos(h),y+px*math.sin(h),z+(o.get('dz',0.) if akhir else 0)); o.rotation_euler=(0,0,h+(math.pi/2 if mt and akhir else 0))
def warga(t):
    s=math.sin; w=kamera.W(t)
    for os_,P,d,v,d0,mt in RT:
        m=(d0+v*w)%d[-1]; x,y=np.interp(m,d,P[:,0]),np.interp(m,d,P[:,1]); u,q=np.interp(min(m+.8,d[-1]),d,P[:,0]),np.interp(min(m+.8,d[-1]),d,P[:,1]); a,b=np.interp(max(m-.8,0),d,P[:,0]),np.interp(max(m-.8,0),d,P[:,1]); h=math.atan2(q-b,u-a)
        for j,o in enumerate(os_):
            letak(o,x,y,ZP+.062,h,mt,mt and j==len(os_)-1)
            for w_ in (roda(o) if not mt else []): w_.rotation_euler[1]=(m/.31)%6.2832
    for o,r1,r2,cx,cy,rx,ry,w0,f0 in PR_:
        a=f0+w0*t; x,y=cx+rx*math.cos(a),cy+ry*math.sin(a); h=math.atan2(ry*math.cos(a),-rx*s(a)); z=WL+.03*s(t*1.1+f0); o.location=(x,y,z); o.rotation_euler=(.025*s(t*.9+f0),.02*s(t*1.3),h); c_,s_=math.cos(h),math.sin(h)
        for i,(rg,j,f_,p,jl) in enumerate(ORANGG):
            if rg is r1 or rg is r2: k=-1.3 if rg is r1 else 1.1; q=(x+k*c_,y+k*s_,z-.20,h+math.pi/2); ORANGG[i]=(rg,j,f_,q,jl); rg.location=(q[0],q[1],z-.20+.56-json.loads(ORG[rg.name.split('.')[0][2:]]['sendi'])['upperleg01.L'][2]); rg.rotation_euler[2]=q[3]
    orang_bergerak(t)
    for rg,jl,z0 in WG:
        if jl and rg['tampil'][0]<=t<=rg['tampil'][1]: bob=rg.location[2]-z0; rg.location[2]=(muka_(rg.location[0],rg.location[1]) if abs(z0-ZS)>.5 and z0!=zS else z0)+bob
    for (rg,tj),o in zip(JR,JO):
        R_=Matrix.Rotation(rg.rotation_euler[2],3,'Z'); p=rg.location+R_@Vector((-.06,-.36,1.02+.015*s(t*.9+rg.location[0]))); sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); _capai(rg,sd,'R',p); _capai(rg,sd,'L',p+R_@Vector((.08,-.16,.10))); d=R_@Vector((.05*s(t*.5+rg.location[1]),-1,.62+.05*s(t*.7+rg.location[0]))); o.location=p-d.normalized()*.25; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
    for rg,o in zip(FT,PO):
        R_=Matrix.Rotation(rg.rotation_euler[2],3,'Z'); sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); p=rg.location+R_@Vector((.01*s(t*.8),-.42,sd['head'][2]+.06+.008*s(t*1.1))); [_capai(rg,sd,b,p+R_@Vector((k*.07,.05,-.03))) for b,k in (('L',1),('R',-1))]; o.location=p; o.rotation_euler=(0,0,rg.rotation_euler[2])
    for (o,rg,x,y) in LY: k=x*.1; o.location=(x-13+2.5*s(t*.43+k),y-16+2*s(t*.31+k),zl+19+1.8*s(t*.57+k)); o.rotation_euler=(.5,.35*s(t*.9+k),.3*s(t*.6+k)); R_=Matrix.Rotation(rg.rotation_euler[2],3,'Z'); sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); [_capai(rg,sd,b,rg.location+R_@Vector((q*.06,-.38,1.30+.05*s(t*1.7+q)))) for b,q in (('L',1),('R',-1))]
    BLN.location=BLR.location+Matrix.Rotation(BLR.rotation_euler[2],3,'Z')@Vector((.34,-.12,0)); BLN.rotation_euler=(.03*s(t*1.3),.03*s(t*.9),t*.15)
    a0=t*.22; RD.rotation_euler=(0,-a0,0)
    for k,o in enumerate(GD): a=a0+6.283*k/10; o.location=(CX+RB*math.cos(a),CY,ZC+RB*s(a)); o.rotation_euler=(0,.05*s(t*1.1+k),0)
print('WARGA',len(WG),'orang',flush=True)
