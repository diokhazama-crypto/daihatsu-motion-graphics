# Kolam bintang segi delapan di halaman depan: air memancar sungguhan, tiap butir mengikuti gerak parabola. air_mancur(t) dipanggil tiap frame.
KX,KY=-20.5,-74.; b=Batch()
def cincin(m,r0,r1,z,n=96): b.add(m,[(KX+r*math.cos(k*2*math.pi/n),KY+r*math.sin(k*2*math.pi/n),z) for r in (r0,r1) for k in range(n)],[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)],[[(k*.5,0),(k*.5,r1-r0),(k*.5+.5,r1-r0),(k*.5+.5,0)] for k in range(n)])
def tembok(m,P,z0,z1): [b.quad(m,(*p,z0),(*q,z0),(*q,z1),(*p,z1)) for p,q in zip(P,P[1:]+P[:1])]
def btg(r,k=.765): return [(KX+u,KY+v) for u,v in bintang(0,0,r,k,8,math.pi/8*2)]
bubut(b,'hijau',KX,KY,[(16.6,.05),(16.6,.24),(16.2,.24)],96); cincin('ubinm',0,16.2,.24); bubut(b,'putih',KX,KY,[(13.9,.24),(13.9,.40),(13.6,.40)],96); cincin('ubinm2',0,13.6,.40)
P0,P1,P2=btg(12.3),btg(11.8),btg(11.75); tembok('hijaut',P0,.40,.98); n=16
b.add('putih',[(*p,1.0) for p in btg(12.42)]+[(*p,1.0) for p in P2],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]); tembok('putih',btg(12.42),.9,1.0); tembok('kolamb',P1[::-1],.1,1.0)
b.add('kolamb',[(KX,KY,.42)]+[(*p,.42) for p in P1],[(0,k+1,(k+1)%n+1) for k in range(n)],[[(KX,KY),P1[k],P1[(k+1)%n]] for k in range(n)])
for r,m in ((4.6,'putih'),(4.5,'kolamb')): bubut(b,m,KX,KY,[(r,.42),(r,.86),(r-.25,.86),(r-.25,.42)] if m=='putih' else [(r-.3,.80),(r-.3,.79)],64)
for q,(x,y) in enumerate(btg(15.6,1.)): pass
nr=48      # pagar keliling: tiang hijau, pipa baja
for k in range(nr):
    a,c=k*2*math.pi/nr,(k+1)*2*math.pi/nr; p,q=(KX+15.9*math.cos(a),KY+15.9*math.sin(a)),(KX+15.9*math.cos(c),KY+15.9*math.sin(c)); b.cyl('hijaut',*p,.07,.07,.24,1.25,8); b.cyl('emas',*p,.10,.02,1.25,1.38,8)
    if k%12: [cap(b,'perak',(*p,z),(*q,z),.022,.022,5) for z in (.45,1.12)]; [cap(b,'perak',(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,.45),(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,1.12),.011,.011,4) for u in np.arange(.1,1,.1)]
# pancaran: (titik, kecepatan, butir)
G_=9.81; JET=[]; AW=.92
def jet(x,y,z,vx,vy,vz,n,sb): JET.append((x,y,z,vx,vy,vz,int(n*2.3),sb))
jet(KX,KY,1.5,0,0,11.6,900,.34)
for k in range(8): a=k*math.pi/4; jet(KX+.55*math.cos(a),KY+.55*math.sin(a),1.35,.42*math.cos(a),.42*math.sin(a),8.9,330,.20)
for k in range(24): a=k*math.pi/12; jet(KX+4.1*math.cos(a),KY+4.1*math.sin(a),.95,-1.25*math.cos(a),-1.25*math.sin(a),6.1,230,.10)
for k in range(8):
    for d_ in (-.16,0,.16): a=k*math.pi/4; jet(KX+10.6*math.cos(a+d_*.6),KY+10.6*math.sin(a+d_*.6),.95,-3.9*math.cos(a+d_),-3.9*math.sin(a+d_),6.6,260,.10)
for x,y,z,*_ in JET: b.cyl('perak',x,y,.06,.035,.42,z,10)
bubut(b,'putih',KX,KY,[(1.3,.42),(1.05,.7),(.75,.95),(.95,1.15),(1.05,1.25),(.9,1.25),(.1,1.2)],40)
for x,y,z,*_ in JET[9:]: b.cyl('lampub',x+.18,y,.09,.09,.45,.52,10)      # lampu rendam
b.build('kolam',True,('perak','putih','emas'))
b=Batch(); b.add('airk',[(*p,AW) for p in P2],[(*range(16),)]); air_k=b.build('air_kolam',True)
_r=np.random.default_rng(17); _P=[]; 
for x,y,z,vx,vy,vz,n,sb in JET:
    tf=(vz+math.sqrt(vz*vz+2*G_*(z-AW)))/G_; J=_r.normal(0,1,(n,3)); ph=_r.random(n)*tf; _P.append(np.column_stack([np.tile([x,y,z],(n,1)),vx+J[:,0]*sb*.7,vy+J[:,1]*sb*.7,vz*(1+J[:,2]*.022),ph,np.full(n,tf),_r.uniform(.6,1.5,n),_r.random(n)]))
_P=np.concatenate(_P); _N=len(_P); _OKT=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); _OF=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
_NS=14; _NJ=len(JET); _KS=6      # batang air menyatu dekat lubang pancar
_me=bpy.data.meshes.new('butir'); _me.from_pydata(np.zeros((_N*6+_N*4,3)).tolist(),[],[[i*6+q for q in f] for i in range(_N) for f in _OF]+[[_N*6+i*4+q for q in f] for i in range(_N) for f in ((0,1,2),(0,2,3),(0,3,1),(1,3,2))]); _me.materials.append(MT['butir']); _me.polygons.foreach_set('use_smooth',[True]*len(_me.polygons)); butir=bpy.data.objects.new('butir',_me); COL.objects.link(butir)
_V=[]; _F=[]
for j in range(_NJ): o=j*_NS*_KS; _F+=[(o+i*_KS+k,o+i*_KS+(k+1)%_KS,o+(i+1)*_KS+(k+1)%_KS,o+(i+1)*_KS+k) for i in range(_NS-1) for k in range(_KS)]
_mb=bpy.data.meshes.new('batang'); _mb.from_pydata(np.zeros((_NJ*_NS*_KS,3)).tolist(),[],_F); _mb.materials.append(MT['butir']); _mb.polygons.foreach_set('use_smooth',[True]*len(_mb.polygons)); COL.objects.link(bpy.data.objects.new('batang',_mb))
def air_mancur(t):
    p0,v0,ph,tf,sz=_P[:,:3],_P[:,3:6],_P[:,6],_P[:,7],_P[:,8]; a=(t+ph)%tf; d=1+.05*np.sin(1.7*t+p0[:,0]*1.3); v=v0.copy(); v[:,2]*=d; X_=p0+v*a[:,None]; X_[:,2]-=.5*G_*a*a; vt=v.copy(); vt[:,2]-=G_*a; sp=np.linalg.norm(vt,axis=1)[:,None]; u=vt/sp
    s=np.cross(u,[.31,.95,.05]); s/=np.linalg.norm(s,axis=1)[:,None]; w=np.cross(u,s); r=(.0095+.0125*np.minimum(1,a/tf*1.6))*sz**1.6; L=r*(1.2+sp[:,0]*.30); X_[:,2]=np.maximum(X_[:,2],AW-.05)
    V=(X_[:,None]+u[:,None]*(_OKT[None,:,0,None]*L[:,None,None])+s[:,None]*(_OKT[None,:,1,None]*r[:,None,None])+w[:,None]*(_OKT[None,:,2,None]*r[:,None,None])).reshape(-1,3)
    # percik di permukaan: butir yang baru jatuh memantul pendek
    q=(t+ph*1.37)%.42; h=_P[:,9]*6.283; e=p0+v0*tf[:,None]; c=np.column_stack([e[:,0]+np.cos(h)*(.10+1.0*q),e[:,1]+np.sin(h)*(.10+1.0*q),AW+np.maximum(0,(1.0+1.1*_P[:,9])*q-.5*G_*q*q)]); k=.014*sz; T4=np.array([(0,0,1.2),(1,0,-.5),(-.5,.87,-.5),(-.5,-.87,-.5)]); V2=(c[:,None]+T4[None]*k[:,None,None]).reshape(-1,3)
    _me.vertices.foreach_set('co',np.concatenate([V,V2]).astype('f').ravel()); _me.update()
    O=[]
    for j,(x,y,z,vx,vy,vz,n,sb) in enumerate(JET):
        tf_=2*vz/G_*.36; A_t=np.linspace(0,tf_,_NS); dd=1+.05*math.sin(1.7*t+x*1.3)
        for i,a_ in enumerate(A_t): rr=(.022+.034*i/_NS*(1+.5*math.sin(9*t+i*2.1+j)))*(1-(i/(_NS-1))**4); cx,cy,cz=x+vx*a_,y+vy*a_,z+vz*dd*a_-.5*G_*a_*a_; O+=[(cx+rr*math.cos(k*6.283/_KS),cy+rr*math.sin(k*6.283/_KS),cz) for k in range(_KS)]
    _mb.vertices.foreach_set('co',np.array(O,'f').ravel()); _mb.update()
