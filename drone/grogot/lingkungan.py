# Halaman, siring, Sungai Kandilo, jembatan, seberang sungai, kota Tanah Grogot (tata letak: kota.json)
from mathutils.geometry import delaunay_2d_cdt
K_=json.load(open(HG+'/kota.json')); S1=np.array(K_['sungai'][0]); S2=np.array(K_['sungai'][1]); AIR=-2.5; R=random.Random(8); g5=np.random.default_rng(8)
S1[:,1]+=(_sb:=np.interp(S1[:,0],[-260,-120,-60,-30,0,50,100,150],[0,-2.5,-3,-4,-7,-7,-4,0]))/2*(S1[:,1]>-260); S1[:,2]+=_sb*(S1[:,1]>-260)      # tepi sungai & jalan diluruskan ke letak asli (satelit z20 + titik kamera Street View)
def _geser(p): return np.interp(p[:,0],[-260,-120,-60,-20,0,50,100,150,200],[0,-2,-2.5,-3,-4.5,-6,-4,-1,0])
def jseg(X,Y,P):
    X,Y=np.atleast_1d(np.asarray(X,float)),np.atleast_1d(np.asarray(Y,float)); d=np.full(X.shape,1e9)
    for a,c in zip(P[:-1],P[1:]): e=c[:2]-a[:2]; t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/(e@e+1e-9),0,1); np.minimum(d,np.hypot(X-a[0]-t*e[0],Y-a[1]-t*e[1])-(a[2]+(c[2]-a[2])*t)/2,out=d)
    return d
def dsungai(X,Y): return np.minimum(jseg(X,Y,S1),jseg(X,Y,S2))
def tepi(S,s_): t=np.gradient(S[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return S[:,:2]+s_*np.column_stack([-t[:,1],t[:,0]])*S[:,2:3]/2
TK,TS=tepi(S1,1),tepi(S1,-1)       # TK = sisi kota (masjid), TS = seberang
if TK[np.argmin(abs(TK[:,0]))][1]<TS[np.argmin(abs(TS[:,0]))][1]: TK,TS=TS,TK
T2=[tepi(S2,1),tepi(S2,-1)]
# ---------- daratan dengan alur sungai ----------
P=[];E=[]
for L in (TK,TS,*T2):
    o=len(P); L=L[:len(L)]; P+=[tuple(p) for p in L]; E+=[(o+i,o+i+1) for i in range(len(L)-1)]
gr=np.arange(-1750,1751,35.); X_,Y_=np.meshgrid(gr,gr); ok=abs(dsungai(X_.ravel(),Y_.ravel()))>9; P+=list(zip(X_.ravel()[ok],Y_.ravel()[ok])); P+=[(r*math.cos(a),r*math.sin(a)) for r in (2600,4000,7000,16000) for a in np.arange(0,6.28,.2618)]
V,_,F,*_x=delaunay_2d_cdt([Vector(p) for p in P],E,[],0,1e-3); V=np.array([tuple(v) for v in V]); F=np.array([tuple(f) for f in F]); c=V[F].mean(1); d=dsungai(c[:,0],c[:,1]); F=F[d>-1.0]
tn=K_['tanah']; kk=np.array([[int(q) for q in r] for r in tn['k']]); WT=np.array([(.060,.135,.022),(.33,.24,.125),(.24,.215,.175)])
def jtanah(x,y): i=int((y+1750)/tn['sel']); j=int((x+1750)/tn['sel']); return kk[i,j] if 0<=i<len(kk) and 0<=j<kk.shape[1] else 0
VC=np.array([WT[jtanah(x,y)]*(1+.18*math.sin(x*.05)*math.cos(y*.043)) for x,y in V]); b=Batch()
b.add('tanahk',[(x,y,0) for x,y in V],[tuple(f) for f in F]); ob=b.build('daratan'); ca=ob.data.color_attributes['Col'].data; li=np.empty(len(ob.data.loops),'i'); ob.data.loops.foreach_get('vertex_index',li); ca.foreach_set('color',np.column_stack([VC[li],np.ones(len(li))]).astype('f').ravel())
b=Batch(); _g=np.arange(-1700,1701,20.); _xs=np.unique(np.r_[-4000,_g,np.arange(-340,341,4.),4000]); _ys=np.unique(np.r_[-4000,_g,np.arange(-260,-100,3.),4000]); _X,_Y=np.meshgrid(_xs,_ys,indexing='ij'); _D=dsungai(_X.ravel(),_Y.ravel()).reshape(_X.shape); ny=len(_ys)      # warna titik = kedalaman (0 tepi dangkal, 1 tengah)
_ok=(_D[:-1,:-1]<30); _HL=(np.minimum(np.minimum(_D[:-1,:-1],_D[1:,1:]),np.minimum(_D[1:,:-1],_D[:-1,1:]))<3)&(_X[:-1,:-1]>=-340)&(_X[1:,1:]<=340)&(_Y[:-1,:-1]>=-260)&(_Y[1:,1:]<=-100); _I=[(i,j) for i,j in zip(*np.where((_ok|(abs(_X[:-1,:-1])>=1700)|(abs(_Y[:-1,:-1])>=1700))&~_HL))]; b.add('sungai',[(x,y,AIR) for x,y in zip(_X.ravel(),_Y.ravel())],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i,j in _I]); ob=b.build('air'); li=np.empty(len(ob.data.loops),'i'); ob.data.loops.foreach_get('vertex_index',li); _k=np.clip(-_D.ravel()/11,0,1)**.7; _c=np.ones((len(li),4),'f'); _c[:,0]=_k[li]; ob.data.color_attributes['Col'].data.foreach_set('color',_c.ravel())
_GX,_GY=10,8; _ix={x:k for k,x in enumerate(np.arange(-340,341,4.))}; _nY=10**5; _q=[]      # kisi halus 40 x 37 cm; tiap petak kasar dibagi supaya tepinya pas
for i,j in zip(*np.where(_HL)):
    x0,y0,hx,hy=_xs[i],_ys[j],(_xs[i+1]-_xs[i])/_GX,(_ys[j+1]-_ys[j])/_GY; u,v=np.meshgrid(np.arange(_GX),np.arange(_GY),indexing='ij'); _q.append(np.stack([np.stack([i*_GX+u+a,j*_GY+v+c_],-1) for a,c_ in ((0,0),(1,0),(1,1),(0,1))],2).reshape(-1,4,2))
_q=np.concatenate(_q); _kd=_q[...,0].astype('i8')*_nY+_q[...,1]; _un,_iv=np.unique(_kd,return_inverse=True); _iv=_iv.reshape(-1,4); _fi,_fj=_un//_nY,_un%_nY; WX=np.interp(_fi/_GX,np.arange(len(_xs)),_xs); WY=np.interp(_fj/_GY,np.arange(len(_ys)),_ys); WM=np.clip((338-abs(WX))/14,0,1)*np.clip((WY+259)/8,0,1)*np.clip((-101-WY)/8,0,1)
WV=np.column_stack([WX,WY,np.full(len(WX),AIR)]).astype('f'); _mw=bpy.data.meshes.new('air_halus'); _mw.vertices.add(len(WV)); _mw.vertices.foreach_set('co',WV.ravel()); _mw.loops.add(_iv.size); _mw.loops.foreach_set('vertex_index',_iv.ravel().astype('i')); _mw.polygons.add(len(_iv)); _mw.polygons.foreach_set('loop_start',np.arange(len(_iv),dtype='i')*4); _mw.update(calc_edges=True); _mw.materials.append(MT['sungai']); _mw.polygons.foreach_set('use_smooth',[True]*len(_iv))
_c=np.ones((len(WV),4),'f'); _c[:,0]=np.clip(-dsungai(WX,WY)/11,0,1)**.7; _mw.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',_c.ravel()); COL.objects.link(bpy.data.objects.new('air_halus',_mw)); print('kisi air',len(WV),flush=True)
b=Batch()      # tebing: turap beton sisi kota dekat masjid, tanah miring di tempat lain
def tebing(L,mdl):
    t=np.gradient(L,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.column_stack([-t[:,1],t[:,0]]); m=L[len(L)//2]+n[len(L)//2]*3; n=n if dsungai(m[0],m[1])[0]<0 else -n
    for i in range(len(L)-1):
        btn=mdl and abs(L[i][0])<330; w=.5 if btn else 3.4; p,q=L[i],L[i+1]; pa,qa=p+n[i]*w,q+n[i+1]*w; m_='turap' if btn else 'tanaht'; Q=((*p,.0),(*pa,AIR-.6),(*qa,AIR-.6),(*q,.0)); b.add(m_,list(Q),[(0,1,2,3),(3,2,1,0)][:1],[[(i*12,0),(i*12,3.2),(i*12+12,3.2),(i*12+12,0)]])
    return n
NK=tebing(TK,True); NS_=tebing(TS,False); [tebing(l,False) for l in T2]; b.build('tebing')
# ---------- jalan ----------
JL=[(np.array(p,float),l) for p,l in K_['jalan']]; JL[0]=(JL[0][0],14); JL[0][0][:,1]+=_geser(JL[0][0]); b=Batch()
def pita(b,m,P,l0,l1,z,uvs=1,lo=0,hi=None):
    P=P[:,:2]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.column_stack([-t[:,1],t[:,0]]); hi=hi or len(P)-1; A,C=P+n*l0,P+n*l1; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(lo,hi): b.add(m,[(*A[i],z),(*A[i+1],z),(*C[i+1],z),(*C[i],z)],[(0,3,2,1)] if l1<l0 else [(0,1,2,3)],[[(s[i],0),(s[i+1],0),(s[i+1],l1-l0),(s[i],l1-l0)]])
def _potong(k,P):      # jalan samping mulai dari tepi jalan utama
    Q=P.copy()
    if k==7: Q[0]=(53.4,-31.8)+tuple(Q[0][2:])
    if k==3: Q[0]=(-76.6,-19.8)+tuple(Q[0][2:]); Q[1]=(-79.5,-19.8)+tuple(Q[1][2:])
    return Q
for k,(Pj,l) in enumerate(JL):
    z=.03+.004*k; pita(b,'aspalj',Pj,-l/2,l/2,z); D=np.hypot(Pj[:,0],Pj[:,1]).min()
    for s_ in (-1,1): pita(b,'marka',Pj,*sorted((s_*(l/2-.35),s_*(l/2-.47))),.075+.002*k) if l>=9 else 0; pita(b,'trotoar',_potong(k,Pj),*sorted((s_*l/2,s_*(l/2+1.3))),z-.01)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj,axis=0),axis=1))]
    if l>=9:
        for q in np.arange(0,s[-1]-3,6.): a=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]) for e in (0,2.6)]; t=(a[1]-a[0]); t/=np.linalg.norm(t)+1e-9; n=np.array([-t[1],t[0]])*.06; np.hypot(*a[0])<900 and b.quad('marka',(*(a[0]-n),.095),(*(a[1]-n),.095),(*(a[1]+n),.095),(*(a[0]+n),.095))
for k,(P0_,l) in enumerate(JL[1:],1):      # bahu jalan: beton di depan deret bangunan, rumput di tempat lain
    Pj=_potong(k,P0_)
    for i in np.where(np.hypot(P0_[:-1,0]-30,P0_[:-1,1]-10)<140)[0]:
        for s_ in (-1,1): pita(b,'betonm' if k in (1,2,3,7) else 'rumputt',Pj,*sorted((s_*(l/2+1.3),s_*(l/2+4.2))),.010+.003*k,1,int(i),int(i)+1)
b.build('jalan')
# ---------- pelataran, halaman aspal, parkir ----------
b=Batch()
def poligon(m,P,z0,z1,ms='putih'): b.add(m,[(x,y,z1) for x,y in P],[tuple(range(len(P)))],[[(x,y) for x,y in P]]); [b.quad(ms,(*p,z0),(*q,z0),(*q,z1),(*p,z1)) for p,q in zip(P,P[1:]+P[:1])]
poligon('ubin',[(-62,-19),(25.5,-19),(25.5,-9.5),(36.5,-9.5),(38,-6),(52,45),(28,47),(28,54.5),(-31.5,54.5),(-34,16),(-41,-14),(-62,-14)],0,ZP,'putih')
poligon('aspalh',[(-62,-100.5),(44,-100.5),(40,-40),(36,-19),(-62,-19)],0,.10,'trotoar'); BATAS=((-69.2,22.4),(-64.,69.),(-51.,78.),(-42.3,73.2),(49.2,62.3),(54.,57.)); KOMPLEKS=[(-76.,-10.5),(-62,-10.5),*[(-62,-101),(43,-101),(37,-9)],(52.6,45),(54.,57.),(49.2,62.3),(-42.3,73.2),(-51.,78.),(-64.,69.),(-69.2,22.4),(-76.,22.8)]
def dalam_(x,y,P=KOMPLEKS):      # di dalam tembok kompleks masjid
    r=np.zeros(np.shape(x),bool)
    for (a,c),(d,e) in zip(P,P[1:]+P[:1]): r^=((c>y)!=(e>y))&(x<(d-a)*(y-c)/((e-c) or 1e-9)+a)
    return r
poligon('aspalp',[(-67.5,-10),(-62,-10),(-62,-14),(-41,-14),(-34,16),(-31,61.9),(-31,71.8),(-42.3,73.1),(-51,77.9),(-63.9,69),(-69.1,22.4),(-67.5,22.4)],0,.10,'trotoar'); poligon('aspalp',[(-31.2,54.4),(28,54.4),(28,47),(52,45),(53.9,57),(49.2,62.2),(-31.2,71.8)],0,.104,'trotoar')
for k in range(34): x=-56+k*2.6; x<20 and not -5.4<x<3.6 and b.quad('marka',(x,-25.2,.112),(x+.10,-25.2,.112),(x+.10,-20,.112),(x,-20,.112))
for k in range(28): y=-10+k*2.6; [b.quad('marka',(x,y,.112),(x+5,y,.112),(x+5,y+.10,.112),(x,y+.10,.112)) for x in (-61,)]
def pagar(P0,P1,motif=True):      # pagar depan: dinding limau bermotif lengkung kembar, tiang putih-hijau berpanel emas, teralis bintang
    L=math.dist(P0,P1); n=max(1,round(L/6.2)); a=math.atan2(P1[1]-P0[1],P1[0]-P0[0]); f=Muka(b,*P0,a); w=L/n
    for k in range(n+1):
        u=k*w; f.kotak('putih',u-.42,u+.42,-.34,.34,0,2.12); f.kotak('hijaut',u-.34,u+.34,-.37,.37,.12,2.0); [f.q('emasu',u-.17,u+.17,.4,1.85,.385,[(.2,0),(.5,0),(.5,1),(.2,1)])]; f.kotak('putih',u-.48,u+.48,-.4,.4,2.12,2.22)
        g=Muka(b,*f.P(u,0,0)[:2],a+math.pi); g.q('emasu',-.17,.17,.4,1.85,.385,[(.2,0),(.5,0),(.5,1),(.2,1)])
        if k==n: break
        u0,u1=u+.42,u+w-.42; f.kotak('limau',u0,u1,-.11,.11,0,1.05); f.kotak('putih',u0,u1,-.15,.15,1.05,1.14)
        for sd in (f,):
            for q in range(3):
                c=u0+(u1-u0)*(q+.5)/3; m=(u1-u0)/3*.40
                for d in (.115,-.135): 
                    H=[(c+m,.25),(c+m,.5)]+[(c+m*.5+m*.5*math.cos(e),.5+.34*math.sin(e)**.8) for e in np.linspace(.2,math.pi/2,5)]+[(c+m*.12,.52),(c-m*.12,.52)]+[(c-m*.5-m*.5*math.cos(e),.5+.34*math.sin(e)**.8) for e in np.linspace(math.pi/2,.2,5)]+[(c-m,.5),(c-m,.25)]
                    M0=[(c+(x-c)*1.10,.55+(z-.55)*1.22) for x,z in H]; f.bingkai('putih',H,M0,d-.01,d+.03); f.poli('hijau',H,d+.012)
        for z in (1.25,1.95): cap(b,'perak',f.P(u0,0,z),f.P(u1,0,z),.028,.028,6)
        m_=int((u1-u0)/.72)
        for q in range(m_): c=u0+(u1-u0)*(q+.5)/m_; B_=bintang(c,1.60,.26,.72,4); [cap(b,'perak',f.P(x,0,z),f.P(x2,0,z2),.014,.014,4) for (x,z),(x2,z2) in zip(B_,B_[1:]+B_[:1])]; [cap(b,'perak',f.P(c,0,z0),f.P(c,0,z1),.014,.014,4) for z0,z1 in ((1.25,1.34),(1.86,1.95))]; cap(b,'perak',f.P(c+(u1-u0)/m_/2,0,1.25),f.P(c+(u1-u0)/m_/2,0,1.95),.014,.014,4)
pagar((-62,-101),(-31,-101)); pagar((-19,-101),(43,-101)); pagar((43,-100),(37,-46)); pagar((-62.3,-46),(-62.3,-100.5)); pagar((-31,-101),(-31.01,-100.99)) if 0 else None
for s_ in (-1,1):      # pintu dorong baja di tengah pagar
    x0=-25 if s_>0 else -30.6; [cap(b,'perak',(x0,-101.2,z),(x0+5.4,-101.2,z),.035,.035,6) for z in (.25,.95,1.9)]; [cap(b,'perak',(x0+q*.27,-101.2,.25),(x0+q*.27,-101.2,1.9),.018,.018,5) for q in range(21)]
for p,q in (((38.2,-7),(52.6,45)),):      # tembok utara: taman di atas batu hitam
    a=math.atan2(q[1]-p[1],q[0]-p[0]); f=Muka(b,*p,a-0); L=math.dist(p,q); f.kotak('hitamk',0,L,-.2,1.4,0,.55); f.kotak('hijaut',0,L,-.25,1.45,.55,.68); f.kotak('limau',0,L,-.2,0,.6,1.55); f.kotak('hijaut',0,L,-.3,.1,1.55,1.68); f.q('tanaht',0,L,0,0,0)
def lampu_taman(x,y,z=0.):
    b.cyl('hitamk',x,y,.24,.20,z,z+.5,12); b.cyl('emas',x,y,.16,.14,z+.5,z+.72,12); b.cyl('hitamk',x,y,.085,.07,z+.7,z+4.2,10); b.cyl('emas',x,y,.10,.10,z+2.6,z+2.72,10); b.cyl('emas',x,y,.09,.15,z+4.15,z+4.3,10); b.cyl('lampup',x,y,.14,.22,z+4.3,z+4.85,6); b.cyl('hitamk',x,y,.27,.05,z+4.85,z+5.1,6); [cap(b,'hitamk',(x+.14*math.cos(a),y+.14*math.sin(a),z+4.3),(x+.22*math.cos(a),y+.22*math.sin(a),z+4.86),.016,.016,4) for a in np.arange(0,6.2,math.pi/3)]
for x in range(-56,42,12): lampu_taman(x+(3 if abs(x+25)<8 else 0),-98.6,.1)
def tiang_tinggi(x,y,h=17):
    b.cyl('emas',x,y,.17,.11,0,h,12); [cap(b,'emas',(x,y,h),(x+.9*math.cos(a),y+.9*math.sin(a),h+.5),.04,.04,6) for a in np.arange(0,6.2,1.2566)]
    for a in np.arange(0,6.2,1.2566): b.obox('abu',x+.95*math.cos(a),y+.95*math.sin(a),.35,.5,h+.42,h+.56,a)
tiang_tinggi(40,-9); tiang_tinggi(-61,-47); tiang_tinggi(36.5,-48)
cap(b,'putih',(10,-14,ZP),(10,-14,13),.06,.04,8); b.quad('merahb',(10.05,-14,12.1),(11.9,-13.7,12.0),(11.9,-13.7,12.6),(10.05,-14,12.7)); b.quad('putih',(10.05,-14,11.5),(11.9,-13.7,11.4),(11.9,-13.7,12.0),(10.05,-14,12.1))
POT=[(-31+k*5.6,-17.6) for k in range(11)]+[(24+k*.0,22+k*6) for k in range(0)]
for x,y in POT: b.cyl('hijaut',x,y,.28,.42,ZP,ZP+.6,16); b.cyl('hijau',x,y,.46,.46,ZP+.55,ZP+.64,16); b.cyl('tanaht',x,y,.4,.4,ZP+.60,ZP+.61,12)
b.build('halaman',True,('perak','emas'))
# ---------- siring sesuai Street View Okt 2025: kiri = jalur pejalan berkeramik, pagar besi hitam, lampu & pohon; kanan = geladak kayu, tiang beton hijau muda ----------
b=Batch(); i0=np.argmin(abs(TK[:,0]+230)+1e3*(TK[:,1]<-400)); i1=np.argmin(abs(TK[:,0]-240)); i0,i1=sorted((i0,i1)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TK[i0:i1+1],axis=0),axis=1))]
def tk(q,d,s=s,i0=i0,i1=i1): x,y=[np.interp(q,s,TK[i0:i1+1,k]) for k in (0,1)]; n=np.array([np.interp(q,s,NK[i0:i1+1,k]) for k in (0,1)]); n/=np.linalg.norm(n); return np.array([x,y])+n*d,math.atan2(n[1],n[0])
_sq=np.arange(0,s[-1],.5); _sx=np.array([tk(q,0)[0][0] for q in _sq]); _o=np.argsort(_sx); _sx,_sq=_sx[_o],_sq[_o]; XS=-45.; ZS=.14
def bahu(q): p,_=tk(q,0); return -max(1.2,float(jseg(p[0],p[1],np.column_stack([JL[0][0][:,:2],np.full(len(JL[0][0]),14.)]))[0]))      # jarak tepi sungai ke kanstin jalan
def strip(m,q0,q1,a0,a1,c0,c1,z): A,B_,C_,D__=tk(q0,a0)[0],tk(q1,a1)[0],tk(q1,c1)[0],tk(q0,c0)[0]; P_=[(*A,z),(*B_,z),(*C_,z),(*D__,z)]; U_=[(q0,a0),(q1,a1),(q1,c1),(q0,c0)]; nz=(B_[0]-A[0])*(C_[1]-A[1])-(B_[1]-A[1])*(C_[0]-A[0]); b.add(m,P_,[(0,1,2,3) if nz>0 else (3,2,1,0)],[U_ if nz>0 else U_[::-1]])
TIANG=[]; STP=2.4; QS=np.arange(0,s[-1]-STP,STP)
for k,q in enumerate(QS):
    x=tk(q,0)[0][0]; w0,w1=bahu(q),bahu(q+STP); pl=x<XS; d1=-.25 if pl else 3.0
    strip('ubinm' if pl else 'geladak',q,q+STP,w0+.28,w1+.28,d1+.25,d1+.25,ZS)
    for u in range(4):      # kanstin balok: hitam-putih di jalur pejalan, beton kusam di geladak
        qa=q+u*STP/4; p0,a0=tk(qa+.3,w0+(w1-w0)*(u+.5)/4+.12); b.obox(('kanstin','hitamc')[(k*4+u)%2] if pl else 'kanstin',*p0,.30,.585,-.05,ZS+.05,a0)
    p,a=tk(q,d1); r,_=tk(q+STP,d1); r=np.array(r)
    if pl:      # pagar besi hitam berhias lingkaran & ikal
        b.obox('hitamk',*p,.10,.10,ZS,ZS+1.12,a); b.obox('hitamk',*p,.15,.15,ZS+1.12,ZS+1.17,a); [cap(b,'hitamk',(*p,z),(*r,z),.022,.022,5) for z in (ZS+.16,ZS+.34,ZS+.80,ZS+1.0)]
        for h in range(5):
            c=p+(r-p)*(h+.5)/5; t_=(r-p)/np.linalg.norm(r-p); E=[(*(c+t_*.20*math.cos(e)),ZS+.57+.20*math.sin(e)) for e in np.linspace(0,2*math.pi,11)]; [cap(b,'hitamk',u_,v_,.011,.011,4) for u_,v_ in zip(E[:-1],E[1:])]; [cap(b,'hitamk',(*(c+t_*s_*.045),ZS+.57-.19),(*(c-t_*s_*.045),ZS+.57+.19),.010,.010,4) for s_ in (-1,1)]
            [cap(b,'hitamk',(*(c+t_*e_),ZS+.16),(*(c+t_*e_),ZS+.34),.009,.009,4) for e_ in (-.16,0,.16)]; cap(b,'emas',(*c,ZS+.80),(*c,ZS+1.0),.018,.018,5)
    else:
        b.obox('mint',*p,.21,.21,ZS-.3,ZS+1.06,a); b.obox('mint',*p,.25,.25,ZS+1.06,ZS+1.11,a); [cap(b,'mint' if z>1 else 'putih',(*p,z),(*r,z),.034,.034,6) for z in (ZS+.28,ZS+.62,ZS+.95)]; t_=(r-p)/np.linalg.norm(r-p); c=(p+r)/2
        if k%3==0: E=[(*(c+t_*.27*u_),ZS+.615+.27*v_) for u_,v_ in ((1,0),(0,1),(-1,0),(0,-1),(1,0))]
        else: E=[(*(c+t_*u_),ZS+v_) for u_,v_ in ((-.55,.28),(-.55,.78),(-.18,.78),(-.18,.46),(.20,.46),(.20,.78),(.55,.78),(.55,.28))]
        [cap(b,'putih',u_,v_,.016,.016,4) for u_,v_ in zip(E[:-1],E[1:])]
        [(b.cyl('turap',*tk(q,d)[0],.15,.15,AIR-1.5,ZS-.3,10),TIANG.append(tuple(tk(q,d)[0]))) for d in (.9,2.8)]; A_,C_=tk(q,.1)[0],tk(q,3.1)[0]; cap(b,'kayup',(*A_,ZS-.2),(*C_,ZS-.2),.11,.11,4); strip('kayup',q,q+STP,3.25,3.25,3.24,3.24,ZS-.1); p0,p1_=tk(q,3.26)[0],tk(q+STP,3.26)[0]; b.add('kayup',[(*p0,ZS-.24),(*p1_,ZS-.24),(*p1_,ZS),(*p0,ZS)],[(0,1,2,3)],[[(0,0),(STP,0),(STP,.24),(0,.24)]])
_q=float(np.interp(-47.,_sx,_sq)); p,a=tk(_q,3.2); b.obox('ubinm2',*p,6.4,6.2,-.12,ZS+.02,a); [b.cyl('turap',p[0]+u,p[1]+v,.22,.22,AIR-1.5,-.1,12) for u in (-2.6,2.6) for v in (-2.6,2.6)]      # teras menjorok ke sungai: tiang besi pergola
for u in (-2.8,0,2.8):
    for v in (-2.7,2.7): c_=(p[0]+u*math.cos(a)-v*math.sin(a),p[1]+u*math.sin(a)+v*math.cos(a)); b.cyl('hitamk',*c_,.045,.045,ZS,3.0,8)
    cap(b,'hitamk',(p[0]+u*math.cos(a)+2.7*math.sin(a),p[1]+u*math.sin(a)-2.7*math.cos(a),3.0),(p[0]+u*math.cos(a)-2.7*math.sin(a),p[1]+u*math.sin(a)+2.7*math.cos(a),3.0),.035,.035,6)
for x in (-222,-205,-188,-171,-154,-137,-120,-103,-86,-69,-54): q=float(np.interp(x,_sx,_sq)); p,_=tk(q,-.9); lampu_taman(*p,ZS)
for x in (-112,-94,-77,-60):      # bangku beton & kayu
    p,a=tk(float(np.interp(x+4,_sx,_sq)),-1.5); b.obox('geladak',*p,.48,1.8,ZS+.42,ZS+.47,a); [b.obox('kanstin',p[0]-e*math.sin(a),p[1]+e*math.cos(a),.42,.12,ZS,ZS+.42,a) for e in (-.7,.7)]
for x in np.arange(-36,235,31.):      # tiang lampu jalan besi dua lengan
    q=float(np.interp(x,_sx,_sq)); p,a=tk(q,bahu(q)+.75); b.cyl('abu',*p,.10,.055,0,8.6,10); b.obox('abu',*p,.3,.3,ZS,ZS+.25,a); [(cap(b,'abu',(*p,8.0),(p[0]+1.3*math.cos(a+e),p[1]+1.3*math.sin(a+e),8.75),.03,.03,6),b.obox('hitamk',p[0]+1.5*math.cos(a+e),p[1]+1.5*math.sin(a+e),.55,.20,8.70,8.80,a+e)) for e in (.5,math.pi-.5)]
b.build('siring',True,('hitamk','emas','abu'))
# ---------- tiang listrik beton & kabel melendut ----------
b=Batch()
def listrik(Pj,l,sisi,lo,hi,jrk=36.):
    s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj[:,:2],axis=0),axis=1))]; T_=[]
    for q in np.arange(5,s_[-1]-5,jrk):
        p,r=[np.array([np.interp(q+e,s_,Pj[:,i]) for i in (0,1)]) for e in (-1,1)]; t=(r-p)/np.linalg.norm(r-p); n=np.array([-t[1],t[0]]); n=n if n@np.array(sisi)>0 else -n; c=(p+r)/2+n*(l/2+1.1)
        if lo<c[0]<hi and np.hypot(*c)<620: T_.append((c,n))
    for c,n in T_: b.cyl('kanstin',*c,.15,.09,0,9.6,10); [cap(b,'abu',(*(c-n*.9),z),(*(c+n*.9),z),.04,.04,4) for z in (9.3,8.5)]; [b.cyl('putih',*(c+n*e),.04,.05,9.34,9.52,8) for e in (-.8,-.3,.3,.8)]; R.random()<.25 and b.cyl('abu',*(c-n*.35),.27,.27,6.6,7.5,14)
    for (c,n),(d,m) in zip(T_[:-1],T_[1:]):
        L=np.linalg.norm(d-c)
        if L>jrk*1.5: continue
        for e,z,lk in ((-.8,9.5,.55),(-.3,9.5,.6),(.3,9.5,.5),(.8,9.5,.62),(-.1,7.9,.85),(.1,7.5,.7)): Q_=[(*(c+n*e+(d+m*e-c-n*e)*u),z-lk*4*u*(1-u)) for u in np.linspace(0,1,9)]; [cap(b,'hitamk',p,r,.012 if z>9 else .022,.012 if z>9 else .022,4) for p,r in zip(Q_[:-1],Q_[1:])]
listrik(JL[1][0],JL[1][1],(1,0),-900,900); listrik(JL[0][0],14,(0,1),-900,-76); listrik(JL[0][0],14,(0,1),56,900); listrik(JL[2][0],JL[2][1],(-1,0),-900,900)
b.build('listrik')
# ---------- seberang sungai: lintasan oval, gedung walet beton ----------
b=Batch(); b.box('betonm',-14,84,-272,-216,0,.18); n=72
def oval(r,l,z): return [((35+l*(1 if math.cos(a)>=0 else -1))+r*math.cos(a),-244+r*math.sin(a),z) for a in np.arange(n)*2*math.pi/n]
for r0,r1,m,z in ((15.5,22,'lintas',.22),(15.3,15.55,'putih',.235),(18.6,18.75,'putih',.235),(21.9,22.1,'putih',.235)): b.add(m,oval(r0,22,z)+oval(r1,22,z),[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)])
for x,y,w_,d_,h in ((-46,-262,15,20,14),(-66,-254,10,22,17),(-150,-236,26,13,7),(-152,-268,9,15,11),(-30,-285,12,16,12)):
    b.box('betonw',x-w_/2,x+w_/2,y-d_/2,y+d_/2,0,h); b.box('betonw',x-w_/4,x+w_/4,y-d_/4,y+d_/4,h,h+3); [b.box('gelapm',x+u-.18,x+u+.18,y+s_*d_/2-.02,y+s_*d_/2+.02,z,z+.18) for s_ in (-1,1) for u in np.arange(-w_/2+1,w_/2-.5,1.8) for z in np.arange(3,h-1,2.6)]; [b.box('betonm',x-w_/2-.12,x+w_/2+.12,y-d_/2-.12,y+d_/2+.12,z,z+.25) for z in np.arange(3.4,h,3.4)]
# pasar besar beratap merah muda di tepi kota, jembatan
b.box('krem',-370,-207,6,43,0,7.5); b.hip(-288.5,24.5,163,37,7.5,7,0,(.72,.30,.22),1.5); [b.box('krem',x-5,x+5,1.5,7,0,8.5) or b.hip(x,4.5,11,7,8.5,2.5,0,(.72,.30,.22)) for x in (-355,-320,-288,-256,-222)]
Pb,lb=JL[12]; sb=jseg(Pb[:,0],Pb[:,1],S1); I=np.where(sb<6)[0]; I=range(I[0]-1,I[-1]+2)
pita(b,'betonm',Pb,-lb/2-1.4,lb/2+1.4,-.02,1,I[0],I[-1]); [pita(b,'betonm',Pb,-lb/2-1.4,lb/2+1.4,-1.1,1,I[0],I[-1])]
for i in I[:-1]:
    t=Pb[i+1]-Pb[i]; L=np.linalg.norm(t); t/=L; n=np.array([-t[1],t[0]])
    for s_ in (-1,1):
        e=n*s_*(lb/2+1.35); b.add('betonm',[(*(Pb[j]+e),z) for j,z in ((i,-1.1),(i+1,-1.1),(i+1,.3),(i,.3))],[(0,1,2,3),(3,2,1,0)][:1]); [cap(b,'perak',(*(Pb[i]+e),z),(*(Pb[i+1]+e),z),.05,.05,6) for z in (.6,1.0)]; [b.cyl('putih',*(Pb[i]+t*u+e),.07,.07,.3,1.05,6) for u in np.arange(0,L,2.)]
    for s_ in (-3.5,0,3.5): b.cyl('betonm',*(Pb[i]+n*s_),.6,.6,AIR-2,-1.1,14)
b.build('seberang')
# ---------- rumah kota ----------
_TP=json.load(open(HG+'/tapak.json')) if os.path.exists(HG+'/tapak.json') else []      # denah bangunan asli (sekitar.py): rumah acak tidak dibangun di situ
def kena_petak(x,y,w,d):
    if abs(x)>260 or abs(y)>200: return False
    for P in _TP:
        for u in (-.45,0,.45):
            for v in (-.45,0,.45):
                X,Y,r=x+u*w,y+v*d,False
                for (a,c),(e,g) in zip(P,P[1:]+P[:1]):
                    if (c>Y)!=(g>Y) and X<(e-a)*(Y-c)/((g-c) or 1e-9)+a: r=not r
                if r: return True
        cx,cy=sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P)
        if abs(cx-x)<w/2 and abs(cy-y)<d/2: return True
    return False
RM=np.array(K_['rumah'],float); x,y=RM[:,0],RM[:,1]; C=RM[:,4:]; ds=dsungai(x,y); sel=y<np.interp(x,S1[:,0][np.argsort(S1[:,0])],S1[:,1][np.argsort(S1[:,0])]); dj=np.min([np.abs(jseg(x,y,np.column_stack([p[:,:2],np.full(len(p),l)]))) for p,l in JL],0)
hij=C[:,1]-C[:,0]>2; gelap=C.sum(1)<255; buang=hij|gelap|(ds<7)|((x>-25)&(x<95)&(y<-205)&(y>-285))|((x>-172)&(x<-15)&(y<-222)&(y>-300))|((x>-376)&(x<-200)&(y>-3)&(y<52))|(sel&(dj>24)&(np.hypot(x,y)<2000)&(abs(x)<1400))
RM=RM[~buang]; RM=RM[~np.any([dalam_(RM[:,0]+p*(RM[:,2]/2+.7),RM[:,1]+q*(RM[:,3]/2+.7)) for p in (-1,-.5,0,.5,1) for q in (-1,-.5,0,.5,1)],0)]; RM=RM[~((RM[:,0]>34)&(RM[:,0]<61)&(RM[:,1]>-12)&(RM[:,1]<60)&(np.min([np.abs(jseg(RM[:,0],RM[:,1],np.column_stack([p[:,:2],np.full(len(p),l)]))) for p,l in JL],0)<7))]; RM=RM[(np.hypot(RM[:,0],RM[:,1])<1750)]; print('rumah',len(RM),flush=True)
ATM=((.235,.082,.052),(.27,.125,.08),(.20,.066,.048),(.30,.165,.115)); ATC=((.20,.065,.045),(.15,.06,.045),(.26,.10,.06),(.24,.062,.045),(.17,.10,.075),(.34,.16,.09)); ATB=((.13,.20,.31),(.25,.30,.35),(.10,.16,.26)); ATH=((.12,.23,.16),(.21,.29,.23),(.09,.17,.12)); ATP=((.50,.50,.48),(.42,.43,.45),(.52,.48,.41),(.36,.34,.31))
WD=((.60,.56,.47),(.52,.56,.57),(.62,.50,.33),(.38,.52,.42),(.60,.44,.37),(.48,.48,.46),(.34,.47,.56),(.68,.66,.61)); BT={}
for x,y,w_,d_,*c in RM:
    D=math.hypot(x,y); b=Batch() if kena_petak(x,y,w_,d_) else BT.setdefault(0 if D<330 else 1,Batch()); q_=np.array(c)-(104,103,112); r=R.random(); tr=sum(c); rb=q_[0]-q_[2]; c=R.choice(ATP) if r<.30 else R.choice(ATM) if rb>24 else R.choice(ATP) if tr>520 else R.choice(ATB) if rb<-4 and tr>330 else R.choice(ATH) if q_[1]-q_[0]>-2 and tr>330 else R.choice(ATC); c=tuple(np.clip(np.array(c)*R.uniform(.8,1.2),.01,.85)); a=R.gauss(0,.035); h=R.choice((3.0,3.2,3.5,6.2)) if min(w_,d_)>6.5 else 3.; 
    if w_*d_>170: h=R.choice((5,7,9.5))
    wl=R.choice(WD); w1,d1=w_-.5,d_-.5; ca_,sa=math.cos(a),math.sin(a); f=lambda u,v,z: (x+u*ca_-v*sa,y+u*sa+v*ca_,z); b.obox('tembok',x,y,w1,d1,0,h,a,wl)
    if h>=6.2 and r<.35: b.obox('atapbeton',x,y,w1+.3,d1+.3,h,h+.5,a)
    else:
        W,Dd=w_/2+.35,d_/2+.35; pj=W>=Dd; A_,B_=(W,Dd) if pj else (Dd,W); H_=B_*R.uniform(.38,.62); g=(lambda u,v,z:f(u,v,z)) if pj else (lambda u,v,z:f(-v,u,z)); i_=B_ if r>.55 else 0; i_=min(i_,A_*.8); V=[g(-A_,-B_,h),g(A_,-B_,h),g(A_,B_,h),g(-A_,B_,h),g(-A_+i_,0,h+H_),g(A_-i_,0,h+H_)]; sl=math.hypot(B_,H_)
        b.add('seng_r',V,[(0,1,5,4),(2,3,4,5)],[[(0,0),(2*A_,0),(2*A_-i_,sl),(i_,sl)]]*2,c); b.add('seng_r' if i_ else 'tembok',V,[(1,2,5),(3,0,4)],[[(0,0),(2*B_,0),(B_,sl)]]*2,c if i_ else wl)
    if D<1300 and w_*d_>55 and R.random()<.62:      # sayap rumah: bagian tambahan beratap sendiri, arah dan tinggi berbeda
        sx=R.choice((-1,1)); lw,ld=w1*R.uniform(.32,.5),d1*R.uniform(.35,.55); sg_=R.choice((-1,1)); cu,cv=sx*(w1/2-lw/2),sg_*(d1/2+ld/2-.3); h2=min(h,3.)*R.uniform(.86,1.); b.obox('tembok',*f(cu,cv,0)[:2],lw,ld,0,h2,a,wl if R.random()<.6 else R.choice(WD)); c2=c if R.random()<.5 else R.choice(ATP+ATM); c2=tuple(np.clip(np.array(c2)*R.uniform(.8,1.15),.01,.85)); k_=R.uniform(.5,1.3)
        if R.random()<.55: W2=lw/2+.3; L2=ld/2+.3; V=[f(cu-W2,cv-L2,h2),f(cu+W2,cv-L2,h2),f(cu+W2,cv+L2,h2),f(cu-W2,cv+L2,h2),f(cu,cv-L2,h2+k_),f(cu,cv+L2,h2+k_)]; b.add('seng_r',V,[(0,4,5,3),(1,2,5,4)],[[(0,0),(0,W2),(2*L2,W2),(2*L2,0)],[(0,0),(2*L2,0),(2*L2,W2),(0,W2)]],c2); b.add('tembok',V,[(0,1,4),(2,3,5)],[[(0,0),(1,0),(.5,1)]]*2,wl)
        else: W2=lw/2+.3; L2=ld/2+.4; V=[f(cu-W2,cv-sg_*L2,h2+k_*.7),f(cu+W2,cv-sg_*L2,h2+k_*.7),f(cu+W2,cv+sg_*L2,h2+.02),f(cu-W2,cv+sg_*L2,h2+.02)]; b.add('seng_r',V,[(0,1,2,3)[::sg_]],[[(0,0),(2*W2,0),(2*W2,2*L2),(0,2*L2)]],c2)
    if D<620:      # kehidupan pekarangan: kanopi terpal, jemuran, parabola, pagar
        rr=R.random(); sg_=R.choice((-1,1)); hc=min(2.7,h-.2)
        if rr<.30: u0=R.uniform(-.3,.1)*w1; W2,L2=R.uniform(1.5,2.6),R.uniform(2.,3.2); V=[f(u0-W2,sg_*d1/2,hc),f(u0+W2,sg_*d1/2,hc),f(u0+W2,sg_*(d1/2+L2),hc-.35),f(u0-W2,sg_*(d1/2+L2),hc-.35)]; b.add(R.choice(('terpalb','terpalo','seng_r','seng_r')),V,[(0,1,2,3)[::-sg_]],[[(0,0),(2*W2,0),(2*W2,L2),(0,L2)]],R.choice(ATP)); [b.cyl('abu',*f(u0+e*W2*.95,sg_*(d1/2+L2*.95),0)[:2],.035,.035,0,hc-.33,5) for e in (-1,1)]
        elif rr<.52 and D<450:
            u0=sg_*(w1/2+1.3); [b.cyl('abu',*f(u0,v,0)[:2],.03,.03,0,1.9,5) for v in (-1.9,1.9)]; cap(b,'abu',f(u0,-1.9,1.85),f(u0,1.9,1.85),.008,.008,4)
            for q in range(6): v=-1.75+q*.6; hh=R.uniform(.55,1.05); b.quad('tembok',f(u0,v,1.85-hh),f(u0,v+.48,1.85-hh),f(u0,v+.48,1.85),f(u0,v,1.85),col=R.choice(((.7,.1,.1),(.1,.25,.6),(.85,.85,.82),(.8,.55,.1),(.1,.45,.3),(.55,.2,.5),(.15,.15,.18))))
        if R.random()<.22 and h>3.1: u0,v0=R.uniform(-.3,.3)*w1,sg_*(d1/2+.1); p_=f(u0,v0,h+1.1); b.cyl('abu',p_[0],p_[1],.03,.03,h-.5,h+1.1,5); n_=Vector((.5,.25,.83)).normalized(); e1=n_.cross(Vector((0,0,1))).normalized(); e2=n_.cross(e1); rg_=[tuple(Vector(p_)+n_*(.16*rq*rq)+(e1*math.cos(k*.5236)+e2*math.sin(k*.5236))*.62*rq) for rq in (.5,1) for k in range(12)]; b.add('abu',[p_]+rg_,[(0,1+k,1+(k+1)%12) for k in range(12)]+[(1+k,13+k,13+(k+1)%12,1+(k+1)%12) for k in range(12)])
    if D<420 and R.random()<.34: u,v=w1/2+.7,R.uniform(-.3,.3)*d1; tw=R.choice((('oranye',.55),('biru',.5),('perak',.5))); [b.cyl('abu',*f(u+e,v+e2,0)[:2],.04,.04,0,h+.6,5) for e in (-.45,.45) for e2 in (-.45,.45)]; b.cyl(tw[0],*f(u,v,0)[:2],tw[1],tw[1],h+.6,h+1.8,14); b.cyl(tw[0],*f(u,v,0)[:2],tw[1],.15,h+1.8,h+2.0,14)
    if D<330 and (y<330):      # pintu, jendela, teras
        for s_ in (-1,1):
            for q in range(max(1,int(w1/3.2))):
                u=-w1/2+(q+.5)*w1/max(1,int(w1/3.2)); v=s_*(d1/2+.03); [b.quad('kacag' if (q+z_)%3 or z_ else 'kayutua',*[f(u+s_*-e[0],v,e[1]) for e in ((-.55,z0),(.55,z0),(.55,z1),(-.55,z1))][::1]) for z_,(z0,z1) in enumerate([(.9 if q%3 else .1,2.2)]+([(4.0,5.2)] if h>6 else []))]
        for s_ in (-1,1):      # jendela sisi samping, lis lantai
            for q in range(max(1,int(d1/3.4))):
                v=-d1/2+(q+.5)*d1/max(1,int(d1/3.4)); u=s_*(w1/2+.03); [(b.quad('kacag',*[f(u,v+s_*e0,e1) for e0,e1 in ((-.5,z0),(.5,z0),(.5,z0+1.2),(-.5,z0+1.2))]),b.quad('putih',*[f(u-s_*.012,v+s_*e0,e1) for e0,e1 in ((-.58,z0-.08),(.58,z0-.08),(.58,z0+1.28),(-.58,z0+1.28))])) for z0 in ((1.,4.) if h>6 else (1.,))]
        if R.random()<.5: v=-d1/2; b.add('seng_r',[f(-w1/2,v,2.7),f(w1/2,v,2.7),f(w1/2,v-1.5,2.35),f(-w1/2,v-1.5,2.35)],[(0,3,2,1)],[[(0,0),(0,1.5),(w1,1.5),(w1,0)]],c); [b.cyl('putih',*f(u,v-1.4,0)[:2],.06,.06,0,2.4,6) for u in (-w1/2+.2,w1/2-.2)]
for k,b in BT.items(): b.build(f'rumah{k}')
# ---------- pohon ----------
def _tepi_aman(x,y):      # pohon yang jatuh di bibir tembok sungai sisi kota digeser masuk ke jalur pejalan
    if not(_sx[0]<x<_sx[-1] and -215<y<-95): return x,y
    q=float(np.interp(x,_sx,_sq)); p,a=tk(q,0); d=(x-p[0])*math.cos(a)+(y-p[1])*math.sin(a)
    if -1.1<d<3.5: p=tk(q,-1.9)[0]; print('pohon digeser',round(x,1),round(y,1),round(d,2),flush=True); return float(p[0]),float(p[1])
    return x,y
def tanam(o,x,y,s,z=0): (x,y)=_tepi_aman(x,y) if z==0 else (x,y); inst(o,(x,y,z),R.random()*6.28,(s*R.uniform(.88,1.12),s*R.uniform(.88,1.12),s*R.uniform(.9,1.15)))
RB=[MANGGA,KETAPANG,NANGKA,JATI,*RINDANG]; PH=K_['pohon']; XP=np.array([p[:2] for p in PH]); dp_=dsungai(XP[:,0],XP[:,1]); np_=0
for (x,y,k),d in zip(PH,dp_):
    if -14<x<84 and -272<y<-216 or d<4 or dalam_(x,y) and y>-10: continue
    sl=y<-200 and abs(x)<1300; u=R.random(); D=math.hypot(x,y); s=1 if D<700 else 1.45
    tanam(R.choice(PALMS) if u<(.45 if sl else .22) else PISANG[0] if u<.50 and D<500 and not sl else R.choice(RB),x,y,s*R.uniform(.75,1.15)); np_+=1
for L,nn,sd in ((TK,NK,0),(TS,NS_,1)):      # semak & nipah di tebing
    for i in range(len(L)-1):
        if math.hypot(*L[i])>1500: continue
        for q in range(5 if sd else 3):
            p=L[i]+(L[i+1]-L[i])*R.random(); d_=R.uniform(-5,1.2)
            if (not sd and -125<p[0]<330) or (-30<p[0]<95 and sd and R.random()<.8): continue
            p=p+nn[i]*d_; u=R.random(); tanam(PISANG[1] if u<.25 else R.choice(RB) if u<.85 else R.choice(PALMS),*p,R.uniform(.35,.75) if u<.85 else R.uniform(.7,1),-500. if not sd and -236<p[0]<=-125 else -.4 if d_>0 else 0)      # sepanjang siring tanpa pohon tebing (dibuang ke bawah tanah supaya urutan acak lainnya tetap)
_pk=RM[np.hypot(RM[:,0],RM[:,1])<900]      # pohon pekarangan di sela rumah
_pk=np.concatenate([_pk,RM[(np.hypot(RM[:,0],RM[:,1])>=900)][::2]])
for x,y,w_,d_,*c_ in np.concatenate([_pk,_pk[::2]]): a=R.random()*6.28; x,y=x+(w_/2+1.6)*math.cos(a),y+(d_/2+1.6)*math.sin(a); -64<x<56 and -126<y<70 or tanam(R.choice(RB) if R.random()<.72 else R.choice(PALMS),x,y,R.uniform(.70,1.30)*(1 if math.hypot(x,y)<900 else 1.35))
for i in range(7000):      # hutan & kebun di luar kota
    a,r=R.random()*6.283,1750*(1+R.random()*1.6)**1.0; x,y=r*math.cos(a),r*math.sin(a); d=dsungai(x,y)[0] if 0 else 50; tanam(R.choice(RB),x,y,R.uniform(1.8,3.4))
for x,y in [(-58+k*9.5,-96.5) for k in range(11)]: abs(x+25)>7 and tanam(FOX[int(abs(x*2))%3],x,y,1.,.1)
for x,y in [(41,2),(45.5,18),(49.5,33),(43,-3),(39,-52),(40,-64),(41,-76),(42,-88)]: tanam(FOX[int(x+y)%3],x-(3.4 if y<-40 else 0),y,1.)
for k,x in enumerate((-214,-196,-179,-163,-146,-128,-111,-92,-77.5,-61,-42.5)): q=float(np.interp(x,_sx,_sq)); tanam((MANGGA,KETAPANG,RINDANG[0],MANGGA)[k%4],*tk(q,-1.9 if x<-45 else -.4)[0],R.uniform(.55,.74),ZS)
for L,nn,kp in ((TS,NS_,5),(TK,NK,3)):
    for i in range(len(L)-1):
        if math.hypot(*L[i])>900: continue
        for q in range(kp*3 if math.hypot(*L[i])<420 else kp):
            p=L[i]+(L[i+1]-L[i])*R.random()+nn[i]*(d_:=R.uniform(-3.,2.6))
            if L is TK and -232<p[0]<242: continue
            inst(R.choice(ALANG),(*p,min(0,-.55*d_) if d_>0 else 0),R.random()*6,(R.uniform(1.1,1.9),)*2+(R.uniform(.9,1.6),))
for i in range(1500): x,y=R.uniform(-170,250),R.uniform(-330,-208); dsungai(x,y)[0]>1 and not(-16<x<86 and -274<y<-214) and inst(R.choice(ALANG+RUMPUT),(x,y,0),R.random()*6,R.uniform(1,2.1))
for x,y in [(-52,24),(-51,36),(-50,50),(-49,8),(-36,-4),(-46,-10)]: tanam(R.choice((KETAPANG,MANGGA)),x,y,.62,.1)
for x,y in POT: inst(PALMPOT,(x,y,ZP+.58),R.random()*6,R.uniform(.9,1.15))
# ---------- pegunungan di cakrawala ----------
b=Batch(); n=240
for r0,h0,sd in ((6500,90,1),(10500,330,2),(15500,620,3)):
    V=[]; 
    for k in range(n+1): a=k*2*math.pi/n; h=h0*(.55+.45*math.sin(a*3+sd)*math.sin(a*5+sd*2)+.25*math.sin(a*17+sd*3)+.12*math.sin(a*41+sd)+.06*math.sin(a*97))*(.35+.65*(.5+.5*math.sin(a))); V+=[(r0*math.cos(a),r0*math.sin(a),-20),((r0+h0*4)*math.cos(a),(r0+h0*4)*math.sin(a),max(8,h))]
    b.add('gunung',V,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)])
b.build('gunung')
# ---------- perahu: ketinting kayu & klotok beratap, menyusuri sungai ----------
def lambung(b,m,L,w,h,ms=None,n=30,k=7,tbl=.05,sr=.55):      # lambung kayu ramping: dasar agak rata, haluan naik, papan mengikuti panjang; lis atas cat pudar
    def titik(u,j,dl):
        a_=1-abs(2*u-1)**(3.4 if u<.5 else 2.3); hw=(w/2)*(max(.02,a_)**.62 if u>=.5 else max(.34,a_**.5)); sh=h*(1+sr*(max(0,(u-.55)/.45)**2.2)+.20*max(0,(.3-u)/.3)**2); kl=h*(.62*max(0,(u-.72)/.28)**2); v=j/k; y=(hw-dl)*(.42+.58*v**.55)*(1 if j else .0); return ((u-.5)*L,y,kl+dl+(sh-kl-dl)*(v**1.35 if j else 0))
    for dl,bal in ((0,1),(tbl,-1)):
        for s_ in (-1,1):
            V=[(x,s_*y,z) for i in range(n+1) for x,y,z in [titik(i/n,j,dl) for j in range(k+1)]]
            for i in range(n):
                for j in range(k): f=(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1); mm=(ms if (ms and j>=k-2 and dl==0) else m); b.add(mm,[V[q] for q in f],[(0,1,2,3) if s_*bal<0 else (3,2,1,0)],[[(i*L/n,j*h/k),((i+1)*L/n,j*h/k),((i+1)*L/n,(j+1)*h/k),(i*L/n,(j+1)*h/k)][::(1 if s_*bal<0 else -1)]])
    for s_ in (-1,1):
        P_=[titik(i/n,k,0) for i in range(n+1)]; [cap(b,'kayup',(p[0],s_*p[1],p[2]),(q[0],s_*q[1],q[2]),.035,.035,6) for p,q in zip(P_[:-1],P_[1:])]
    y0=titik(0,k,0); b.add(m,[(-L/2,-y0[1],y0[2]),(-L/2,y0[1],y0[2]),(-L/2,y0[1]*.45,.05),(-L/2,-y0[1]*.45,.05)],[(0,1,2,3)],[[(0,1),(1,1),(1,0),(0,0)]]); return titik
def perahu(jn):
    b=Batch(); L,w_,h=(7.4,1.05,.50) if jn=='k' else (13.2,2.15,.98); tt=lambung(b,'lambungk',L,w_,h,'catbiru' if jn=='k' else 'catputih'); k=7
    for i in range(3,27,3): x,y,z=tt(i/30,k,.05); b.box('kayup',x-.06,x+.06,-y*.98,y*.98,z-.16,z-.11) if jn!='k' else (i%2 and b.box('geladak',x-.13,x+.13,-y*.97,y*.97,z-.15,z-.11))
    if jn!='k':      # klotok: geladak papan, atap seng lengkung di atas tiang kayu, kap mesin, ban bekas, jeriken, terpal muatan
        b.box('geladak',-5.6,4.2,-.86,.86,.50,.55); n=9; A_=np.linspace(-1.12,1.12,n)
        for x0,x1 in ((-5.4,-2.1),(-2.14,1.16),(1.12,2.9)): V=[(x,1.22*math.sin(a),2.10+.40*math.cos(a)+(.012 if x0==-2.14 else 0)) for x in (x0,x1) for a in A_]; b.add('seng_r',V,[(j,n+j,n+j+1,j+1) for j in range(n-1)],[[(x0,j*.3),(x1,j*.3),(x1,j*.3+.3),(x0,j*.3+.3)] for j in range(n-1)],(.40,.41,.41)); b.add('kayup',[(x,y,z-.03) for x,y,z in V],[(j+1,n+j+1,n+j,j) for j in range(n-1)])
        for x in (-5.2,-3.6,-2.,-.4,1.2,2.7):
            for s_ in (-1,1): cap(b,'kayup',(x,s_*.98,.55),(x,s_*1.03,2.26),.035,.032,6)
            cap(b,'kayup',(x,-1.03,2.24),(x,1.03,2.24),.03,.03,5)
        for s_ in (-1,1): cap(b,'kayup',(-5.4,s_*1.05,2.25),(2.9,s_*1.05,2.25),.03,.03,5); cap(b,'kayup',(-5.2,s_*1.0,1.25),(1.2,s_*1.0,1.25),.022,.022,5); b.box('geladak',-4.9,1.0,*sorted((s_*.55,s_*.90)),.86,.90)
        b.box('catbiru',-4.7,-3.5,-.42,.42,.55,1.02); cap(b,'besi',(-4.1,.2,1.0),(-4.1,.2,2.75),.04,.04,8)
        for x,s_ in ((-4.6,-1),(-1.4,-1),(1.9,-1),(-4.6,1),(-1.4,1),(1.9,1)):      # ban penahan benturan
            y=s_*(tt((x/13.2)+.5,k,0)[1]+.09); c=[(x+.27*math.cos(e),y,.66+.27*math.sin(e)) for e in np.linspace(0,2*math.pi,13)]; [cap(b,'hitamc',p,q,.085,.085,7) for p,q in zip(c[:-1],c[1:])]; cap(b,'kayup',(x,y,.9),(x,y*.97,1.05),.012,.012,4)
        V=[(3.0+.9*math.cos(e)*r_,.55*math.sin(e)*r_,.55+.42*(1-r_**2.5)+.05*math.sin(e*5+r_*9)) for r_ in np.linspace(0,1,6) for e in np.linspace(0,2*math.pi,17)[:-1]]; b.add('terpal',V,[(i*16+j,(i+1)*16+j,(i+1)*16+(j+1)%16,i*16+(j+1)%16) for i in range(5) for j in range(16)]); [b.box(c_,x,x+.24,y,y+.18,.55,.92) for c_,x,y in (('biru',-5.4,-.2),('kuningcat',-5.4,.1),('putih',-5.05,.55))]
        cap(b,'kayup',(5.3,0,1.05),(5.3,0,1.45),.05,.04,6); cap(b,'kayup',(-6.3,0,.9),(-7.0,0,-.3),.05,.05,6)
    else: b.box('besi',-3.3,-2.85,-.16,.16,.42,.74); cap(b,'besi',(-3.3,0,.62),(-5.1,.1,-.12),.022,.022,6); cap(b,'kayup',(-1.2,.28,.42),(2.1,.18,.50),.02,.02,5)
    return b.build('perahu_'+jn,False,('kayup','besi','hitamc','terpal','lambungk','catbiru','catputih'))
def speed(wr):      # speedboat kecil fiberglass: lambung V, strip warna, atap terpal, kaca depan, jok, mesin tempel
    b=Batch(); L,w_,h=6.6,1.95,.80; tt=lambung(b,'putihfg',L,w_,h,wr,n=34,k=7,tbl=.04,sr=.30); k=7
    V=[]; n=16
    for i in range(n+1): x,y,z=tt(.64+.355*i/n,k,0); V+=[(x,-y,z+.0),(x,0,z+.10*(1-i/n)+.03),(x,y,z+.0)]
    b.add('putihfg',V,[q for i in range(n) for q in ((i*3,(i+1)*3,(i+1)*3+1,i*3+1),(i*3+1,(i+1)*3+1,(i+1)*3+2,i*3+2))])      # geladak haluan
    b.box('abu',-3.1,1.0,-.66,.66,.24,.28); x0=.95; zt=tt(.64,k,0)[2]
    b.add('kacag',[(x0,-.86,zt),(x0,.86,zt),(x0-.38,.74,zt+.50),(x0-.38,-.74,zt+.50)],[(0,1,2,3)]); [cap(b,'perak',(x0,s_*.86,zt),(x0-.38,s_*.74,zt+.5),.018,.018,6) for s_ in (-1,1)]; cap(b,'perak',(x0-.38,-.74,zt+.5),(x0-.38,.74,zt+.5),.018,.018,6)
    for x in (-.25,-1.25,-2.2): b.box(wr,x-.22,x+.22,-.64,.64,.50,.62); b.box(wr,x-.28,x-.20,-.64,.64,.60,1.02); b.box('putihfg',x-.2,x+.2,-.6,.6,.28,.50)
    for x in (.25,-1.0,-2.5):
        for s_ in (-1,1): cap(b,'perak',(x,s_*.90,h),(x,s_*.84,2.02),.02,.02,6)
    A_=np.linspace(-1,1,9); V=[(x,.95*q,2.16-.14*q*q-(.03 if abs(x+1.1)>1.5 else 0)) for x in (.45,-.5,-1.6,-2.7) for q in A_]; b.add(wr,V,[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(3) for j in range(8)])
    b.box('hitamk',-3.72,-3.28,-.19,.19,.72,1.20); b.box('hitamk',-3.62,-3.38,-.09,.09,-.30,.75); b.box('merahb',-3.73,-3.27,-.195,.195,.80,.86); cap(b,'hitamk',(-3.28,0,1.0),(-2.85,.05,1.10),.025,.025,6)
    return b.build('speed_'+wr,False,('perak','putihfg'))
MT['putihfg']=mat('putihfg',(.80,.81,.80),.18,coat=.6); SPD=[speed(w) for w in ('biru','merahb','hijaut','oranye')]
PJLB=lambda v:(86,29) if abs(v)>6 else (46,16)
def gelombang(L,v,x,y):      # tinggi gelombang haluan berbentuk V (Kelvin) di koordinat perahu (x ke haluan)
    v=abs(v); kc=v>6; PJ,LB=PJLB(v); lm=min(5.5,.67*2*math.pi*v*v/9.81); d=np.maximum(L/2-x,0); a=abs(y); sb=.10*np.exp(-((a-.30*d-.25)/(.42+.060*d))**2); h=sb*np.cos(2*math.pi*(d*.80+a*.60)/lm)*np.exp(-d/(48 if kc else 24))*np.minimum(1,d/1.2)*(2.6 if kc else 1.35); h+=.032*np.exp(-(a/(.5+.2*d))**2)*np.cos(2*math.pi*d/(lm*1.5))*np.exp(-d/20)*np.clip((d-L)/2,0,1)
    return h*np.clip((PJ-1-d)/(PJ*.3),0,1)*np.clip((LB-.5-a)/4,0,1)
def buih_perahu(L,v):      # titik buih di koordinat perahu: buritan, haluan, garis di lengan V
    v=abs(v); kc=v>6; V,F,U=[],[],[]
    def pita_(xs,c,w,pd,m=8):
        o=len(V)
        for x in xs:
            for k in range(m+1): e=2*k/m-1; V.append((x,c(x)+e*w(x))); U.append(pd(x)*(1-abs(e)**2.2))
        F.extend((o+i*(m+1)+k,o+(i+1)*(m+1)+k,o+(i+1)*(m+1)+k+1,o+i*(m+1)+k+1) for i in range(len(xs)-1) for k in range(m))
    bp=36 if kc else 11; u_=lambda x:(-L/2+.2-x)/bp; pita_(np.linspace(-L/2+.2,-L/2+.2-bp,90),lambda x:0,lambda x:(.55+1.9*max(0,u_(x))**.7 if kc else .22+.55*u_(x)),lambda x:(1.0 if kc else .85)*max(0,1-u_(x))**.8+.02)
    yl=lambda x:.10+.28*max(0,L/2-x)**.75*min(1,L/9)
    for s_ in (-1,1):
        n_=10. if kc else 4.; x1=L/2-.25; pita_(np.linspace(x1,x1-n_,40),lambda x:s_*(yl(x)+(.10+.22*(x1-x) if kc else .05+.10*(x1-x))),lambda x:(.16+.085*(x1-x) if kc else .07+.05*(x1-x)),lambda x:(1.25 if kc else .8)*max(0,1-(x1-x)/n_)**.6)
        if kc: pita_(np.linspace(x1-6,x1-34,70),lambda x:s_*(.30*(L/2-x)+.45),lambda x:.30+.022*(x1-x),lambda x:.62*(1-(x1-6-x)/28))
    return np.array(V),np.array(F),np.array(U)
PK,PB_=perahu('k'),perahu('b'); SP=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S1[:,:2],axis=0),axis=1))]; i_=np.argmin(np.hypot(S1[:,0],S1[:,1]+165)); S0=SP[i_]
PRH=[]; _nk=0; _am=lambda *d:d
# lajur: ke kanan (+) dan ke kiri (-) dipisah menurut jarak ke tengah sungai; kapal cepat punya lajur sendiri
ARMADA=[('b',-96,11,2.6),('b',190,-16,-2.3),('b',-330,14,2.6),('b',470,-16,-2.3),('k',25,20,3.4),('k',70,-22,-3.2),('k',-210,20,3.4),('k',330,-22,-3.2),('k',-60,20,3.4),('k',190,-22,-3.2),('k',-20,33,0),('k',9,34.5,0),('k',-44,34,0),('k',-120,20,3.4),('k',250,-22,-3.2)]+[('s',-440+k*57+(k*37%23),(5,7.5)[k%2],8.5) for k in range(9)]+[('s',420-k*57-(k*29%23),(-5,-8)[k%2],-8.) for k in range(9)]
for jn,q,lat,v in ARMADA:
    _nk+=1; o=inst(SPD[_nk%4] if jn=='s' else PB_ if jn=='b' else PK,(0,0,0)); w_=None
    if v: w_=dict(b=13.2,s=6.6,k=7.4)[jn]
    _or=('tamu1','jual2','tamu3','ngopi1','jual1','jual2','ngopi3','tamu2','ngopi2'); og=lambda i:_or[(_nk*2+i)%9]
    dd=dict(b=(('jual1',-5.35,0,.55,1.57,0),(og(0),-1.5,-.35,.55,2.9,0),(og(1),.2,.3,.55,.4,0),(og(2),-3.0,.72,.90,0,1),(og(3),-2.2,.72,.90,0,1),(og(4),-2.6,-.72,.90,math.pi,1),(og(5),.6,-.72,.90,math.pi,1)),k=((('ngopi3','tamu3','jual1')[_nk%3],-2.35,0,.14,1.57,0),(og(1),1.6,0,.36,1.57,1))+(((og(3),.4,0,.36,1.57,1),) if _nk%2 else ()),s=((('jual1','ngopi1','tamu1')[_nk%3],-.25,.3,.64,1.57,1),(og(0),-.25,-.32,.64,1.57,1),(og(1),-1.25,.32,.64,1.57,1),(og(2),-1.25,-.32,.64,1.57,1),(og(3),-2.2,.30,.64,1.57,1))+(((og(4),-2.2,-.32,.64,1.57,1),) if _nk%2 else ()))[jn]
    for i_,(nm_,x_,y_,z_,a_,dk) in enumerate(dd):
        if v: m_=inst(DUDUK[nm_] if dk else ORG[nm_],(x_,y_,z_),a_); m_.parent=o; ganti_baju(m_,(_nk+i_)%7)
    PRH.append((o,S0+q,lat,v,R.random()*6,w_))
def perahu_jalan(t):
    for o,q,lat,v,ph,jj in PRH:
        s_=q+v*(t-10); p,p2=[np.array([np.interp(s_+e,SP,S1[:,k]) for k in (0,1)]) for e in (-3,3)]; d=p2-p; d/=np.linalg.norm(d); c=(p+p2)/2+np.array([-d[1],d[0]])*lat; o.location=(c[0],c[1],AIR-.20+.03*math.sin(1.3*t+ph)); o.location[2]+=.13 if abs(v)>6 else 0; o.rotation_euler=(.03*math.sin(1.1*t+ph),(-.065 if abs(v)>6 else 0)+.012*math.sin(.9*t+ph),math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
_BH=[(q,*buih_perahu(q[5],q[3])) for q in PRH if q[5]]; _no=np.r_[0,np.cumsum([len(x[1]) for x in _BH])]; _mf=bpy.data.meshes.new('buih_perahu'); _mf.from_pydata(np.zeros((_no[-1],3)).tolist(),[],np.concatenate([x[2]+o for x,o in zip(_BH,_no)]).tolist()); _mf.materials.append(MT['buih2']); _ul=_mf.uv_layers.new(name='UVMap'); _li=np.empty(len(_mf.loops),'i'); _mf.loops.foreach_get('vertex_index',_li); _uu=np.concatenate([x[3] for x in _BH])[_li]; _ul.data.foreach_set('uv',np.column_stack([_uu,_uu*0]).astype('f').ravel()); COL.objects.link(bpy.data.objects.new('buih_perahu',_mf))
def permukaan(X,Y):      # jumlah gelombang semua perahu di titik-titik dunia
    H=np.zeros(len(X))
    for o,q,lat,v,ph,L in PRH:
        if not L: continue
        g_=o.rotation_euler[2]; c,s_=math.cos(g_),math.sin(g_); dx,dy=X-o.location[0],Y-o.location[1]; x=dx*c+dy*s_; y=-dx*s_+dy*c; PJ,LB=PJLB(v); k=np.where((x<L/2)&(x>L/2-PJ)&(abs(y)<LB))[0]; H[k]+=gelombang(L,v,x[k],y[k])
    return H
def air_bergelombang(t):
    WV[:,2]=AIR+permukaan(WX,WY)*WM; _mw.vertices.foreach_set('co',WV.ravel()); _mw.update(); P=[]
    for (o,q,lat,v,ph,L),V,F,U in _BH: g_=o.rotation_euler[2]; c,s_=math.cos(g_),math.sin(g_); P.append(np.column_stack([o.location[0]+V[:,0]*c-V[:,1]*s_,o.location[1]+V[:,0]*s_+V[:,1]*c]))
    P=np.concatenate(P); _mf.vertices.foreach_set('co',np.column_stack([P,AIR+.03+permukaan(P[:,0],P[:,1])]).astype('f').ravel()); _mf.update()
_rp=np.random.default_rng(8); _NP=420; _pk_=_rp.random((_NP,6)); _PC=[q for q in PRH if abs(q[3])>2]; _mp=bpy.data.meshes.new('percik'); _mp.from_pydata(np.zeros((len(_PC)*_NP*4,3)).tolist(),[],[[i*4+q for q in f] for i in range(len(_PC)*_NP) for f in ((0,1,2),(0,2,3),(0,3,1),(1,3,2))]); _mp.materials.append(MT['butir']); _mp.polygons.foreach_set('use_smooth',[True]*len(_mp.polygons)); COL.objects.link(bpy.data.objects.new('percik',_mp))
def percik(t):      # air terciprat dari haluan dan mesin, jatuh oleh gravitasi, tertinggal di belakang perahu
    V=[]; T4_=np.array([(0,0,1.),(.94,0,-.33),(-.47,.82,-.33),(-.47,-.82,-.33)])
    for o,q,lat,v,ph,jj in _PC:
        kc=abs(v)>6; L=6.6 if kc else 13.2 if abs(v)<2.8 else 7.4; w=_pk_; hl=w[:,0]<(.72 if kc else .8); k=1. if kc else .33; vz=(1.0+1.9*w[:,1])*k; tf=2*vz/9.81+.05; a=((t*.9+w[:,2]*7+ph)/tf%1)*tf; sd=np.where(w[:,3]>.5,1,-1); x0=np.where(hl,L/2-.5-1.5*w[:,4],-L/2-.15); y0=np.where(hl,sd*(.25+.42*w[:,4])*(1 if kc else .55),(w[:,4]-.5)*.5); vy=np.where(hl,sd*(1.3+1.6*w[:,5])*k,(w[:,5]-.5)*1.6*k); x=x0-abs(v)*a*np.where(hl,.55,.85); y=y0+vy*a; z=.03+vz*a-4.905*a*a; r=(.007+.016*w[:,5]**2)*(1 if kc else .7); g_=o.rotation_euler[2]; c,s=math.cos(g_),math.sin(g_)
        P=np.column_stack([o.location[0]+x*c-y*s,o.location[1]+x*s+y*c,AIR+z]); V.append((P[:,None]+T4_[None]*r[:,None,None]).reshape(-1,3))
    _mp.vertices.foreach_set('co',np.concatenate(V).astype('f').ravel()); _mp.update()
# riak & buih di kaki tiang dan kaki tembok sungai
b=Batch()
for x,y in TIANG:
    n=14; V=[]; U=[]
    for r_,p_ in ((.15,.95),(.26,.62),(.50,.0)): V+=[(x+(r_*(1+.25*(r_>.2)*math.sin(k*1.7+x*5)))*math.cos(k*2*math.pi/n),y+r_*math.sin(k*2*math.pi/n),AIR+.02) for k in range(n)]; U+=[(p_,0)]*n
    F=[(j*n+k,(j+1)*n+k,(j+1)*n+(k+1)%n,j*n+(k+1)%n) for j in range(2) for k in range(n)]; b.add('buih2',V,F,[[U[q] for q in f_] for f_ in F])
for q in QS:
    if tk(q,0)[0][0]>=XS: continue
    for d0,d1,p0,p1 in ((.0,.35,.62,.45),(.35,1.3,.45,0.)): b.add('buih2',[(*tk(q,d0)[0],AIR+.02),(*tk(q+STP,d0)[0],AIR+.02),(*tk(q+STP,d1)[0],AIR+.02),(*tk(q,d1)[0],AIR+.02)],[(0,1,2,3)],[[(p0,0),(p0,0),(p1,0),(p1,0)]])
b.build('buih_tepi')
# ---------- mobil Daihatsu: parkir & berjalan ----------
for k,x in enumerate((-54,-46,-43.4,-30,-27.4,-19.6,-14.4,-11.8,6.4)): put_car(x-.7,-22.6,math.pi/2*(1 if k%3 else -1),.11)
for y in (20,25,30.4,38,43,56): put_car(-58.3,y+1.2,0 if y%2 else math.pi,.11)
JP=[]
def jalur(k,s0,v,lat):
    Pj,l=JL[k]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj,axis=0),axis=1))]; JP.append((put_car(0,0,0,.1),Pj,s,s0,v,lat))
def ramai(k,v,lat,jmin,jmax):      # arus mobil satu lajur: laju sama, jarak acak, jadi tidak bertabrakan
    L=np.linalg.norm(np.diff(JL[k][0][:,:2],axis=0),axis=1).sum(); q=10.-v*23
    while q<L-10-v*23: jalur(k,q,v,lat); q+=R.uniform(jmin,jmax)
ramai(0,8.,2.35,10,23); ramai(0,-7.6,-2.35,10,23); ramai(1,6.,2.1,18,48); ramai(1,-6.,-2.1,18,48)
_AN={}
def anak_(o):      # o.children menelusuri seluruh adegan; cukup sekali
    if not _AN:
        for q in bpy.data.objects:
            if q.parent: _AN.setdefault(q.parent.name,[]).append(q)
    return _AN.get(o.name,())
def mobil_jalan(t):
    for o,Pj,s,s0,v,lat in JP:
        q=s0+v*t; u_=not 4<q<s[-1]-4; o.hide_render=u_; [setattr(w_,'hide_render',u_) for w_ in anak_(o)]
        if u_: continue
        p,p2=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]) for e in (-1.5,1.5)]; d=p2-p; d/=np.linalg.norm(d)+1e-9; c=(p+p2)/2+np.array([-d[1],d[0]])*-lat*(1); o.location=(c[0],c[1],.07); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
        for w_ in next(w for q_,w,c_ in CARLIST if q_ is o): w_.rotation_euler[1]=abs(v)*t/.30
def hidup(t): air_mancur(t); perahu_jalan(t); air_bergelombang(t); percik(t); mobil_jalan(t)
