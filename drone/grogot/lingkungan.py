# Halaman, siring, Sungai Kandilo, jembatan, seberang sungai, kota Tanah Grogot (tata letak: kota.json)
from mathutils.geometry import delaunay_2d_cdt
K_=json.load(open(HG+'/kota.json')); S1=np.array(K_['sungai'][0]); S2=np.array(K_['sungai'][1]); AIR=-2.5; R=random.Random(8); g5=np.random.default_rng(8)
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
b=Batch(); b.quad('sungai',(-4000,-4000,AIR),(4000,-4000,AIR),(4000,4000,AIR),(-4000,4000,AIR)); b.build('air')
b=Batch()      # tebing: turap beton sisi kota dekat masjid, tanah miring di tempat lain
def tebing(L,mdl):
    t=np.gradient(L,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.column_stack([-t[:,1],t[:,0]]); m=L[len(L)//2]+n[len(L)//2]*3; n=n if dsungai(m[0],m[1])[0]<0 else -n
    for i in range(len(L)-1):
        btn=mdl and abs(L[i][0])<330; w=.5 if btn else 3.4; p,q=L[i],L[i+1]; pa,qa=p+n[i]*w,q+n[i+1]*w; m_='turap' if btn else 'tanaht'; Q=((*p,.0),(*pa,AIR-.6),(*qa,AIR-.6),(*q,.0)); b.add(m_,list(Q),[(0,1,2,3),(3,2,1,0)][:1],[[(i*12,0),(i*12,3.2),(i*12+12,3.2),(i*12+12,0)]])
    return n
NK=tebing(TK,True); NS_=tebing(TS,False); [tebing(l,False) for l in T2]; b.build('tebing')
# ---------- jalan ----------
JL=[(np.array(p),l) for p,l in K_['jalan']]; b=Batch()
def pita(b,m,P,l0,l1,z,uvs=1,lo=0,hi=None):
    P=P[:,:2]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.column_stack([-t[:,1],t[:,0]]); hi=hi or len(P)-1; A,C=P+n*l0,P+n*l1; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(lo,hi): b.add(m,[(*A[i],z),(*A[i+1],z),(*C[i+1],z),(*C[i],z)],[(0,3,2,1)] if l1<l0 else [(0,1,2,3)],[[(s[i],0),(s[i+1],0),(s[i+1],l1-l0),(s[i],l1-l0)]])
for k,(Pj,l) in enumerate(JL):
    z=.03+.004*k; pita(b,'aspalj',Pj,-l/2,l/2,z); D=np.hypot(Pj[:,0],Pj[:,1]).min()
    for s_ in (-1,1): pita(b,'putihcat',Pj,*sorted((s_*(l/2-.35),s_*(l/2-.47))),.075+.002*k) if l>=9 else 0; pita(b,'trotoar',Pj,*sorted((s_*l/2,s_*(l/2+1.3))),z-.01)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj,axis=0),axis=1))]
    if l>=9:
        for q in np.arange(0,s[-1]-3,6.): a=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]) for e in (0,2.6)]; t=(a[1]-a[0]); t/=np.linalg.norm(t)+1e-9; n=np.array([-t[1],t[0]])*.06; np.hypot(*a[0])<900 and b.quad('putihcat',(*(a[0]-n),.095),(*(a[1]-n),.095),(*(a[1]+n),.095),(*(a[0]+n),.095))
b.build('jalan')
# ---------- pelataran, halaman aspal, parkir ----------
b=Batch()
def poligon(m,P,z0,z1,ms='putih'): b.add(m,[(x,y,z1) for x,y in P],[tuple(range(len(P)))],[[(x,y) for x,y in P]]); [b.quad(ms,(*p,z0),(*q,z0),(*q,z1),(*p,z1)) for p,q in zip(P,P[1:]+P[:1])]
poligon('ubin',[(-62,-19),(25.5,-19),(25.5,-9.5),(36.5,-9.5),(38,-6),(52,45),(28,47),(28,62),(-31,62),(-34,16),(-41,-14),(-62,-14)],0,ZP,'putih')
poligon('aspalh',[(-62,-100.5),(44,-100.5),(40,-40),(36,-19),(-62,-19)],0,.10,'trotoar'); poligon('aspalp',[(-62,-14),(-41,-14),(-34,16),(-31,66),(-62,66)],0,.10,'trotoar'); poligon('aspalp',[(28,47),(52,45),(60,66),(28,62)],0,.11,'trotoar')
for k in range(34): x=-56+k*2.6; x<20 and b.quad('putihcat',(x,-25.2,.112),(x+.10,-25.2,.112),(x+.10,-20,.112),(x,-20,.112))
for k in range(28): y=-10+k*2.6; [b.quad('putihcat',(x,y,.112),(x+5,y,.112),(x+5,y+.10,.112),(x,y+.10,.112)) for x in (-61,-41) if x<-50 or y>18]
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
# ---------- siring: pagar hijau, dermaga beton bertiang, payung & tenda pedagang, lampu ----------
b=Batch(); i0=np.argmin(abs(TK[:,0]+150)+1e3*(TK[:,1]<-400)); i1=np.argmin(abs(TK[:,0]-220)); i0,i1=sorted((i0,i1)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TK[i0:i1+1],axis=0),axis=1))]
def tk(q,d): x,y=[np.interp(q,s,TK[i0:i1+1,k]) for k in (0,1)]; n=np.array([np.interp(q,s,NK[i0:i1+1,k]) for k in (0,1)]); n/=np.linalg.norm(n); return np.array([x,y])+n*d,math.atan2(n[1],n[0])
for k,q in enumerate(np.arange(0,s[-1]-2.5,2.5)):
    p,_a=tk(q,-.3); r,_=tk(q+2.5,-.3); b.obox('hijaut',*p,.22,.22,0,1.12,_a); b.obox('putih',*p,.28,.28,1.12,1.2,_a); [cap(b,'hijau' if z>1 else 'putih',(*p,z),(*r,z),.045,.045,6) for z in (.45,.75,1.02)]
DQ=[q for q in np.arange(0,s[-1],3.) if -75<tk(q,0)[0][0]<75]; DL=6.5
for k,q in enumerate(DQ[:-1]):
    A,a0=tk(q,.1); B_,_=tk(q+3,.1); C_,_=tk(q+3,DL); D__,_=tk(q,DL); b.add('dermaga',[(*p,z) for z in (-.12,-.45) for p in (A,B_,C_,D__)],[(0,3,2,1),(4,5,6,7),(3,7,6,2)],[[(q,0),(q,DL),(q+3,DL),(q+3,0)]]*3)
    for d in (1.2,DL-.5): p,_=tk(q,d); b.cyl('turap',*p,.20,.20,AIR-1.5,-.44,12)
    p,_=tk(q,DL-.15); r,_=tk(q+3,DL-.15); b.obox('hijaut',*p,.14,.14,-.12,.95,a0); [cap(b,'perak',(*p,z),(*r,z),.03,.03,6) for z in (.2,.55,.92)]
WP=('payungm','payungk','payungb','payungh','payungo'); PAY=[]
for k,q in enumerate(DQ[1:-1:2]):
    p,a=tk(q+R.uniform(-.5,.5),R.uniform(2.6,4.4)); z=-.12; w=WP[k%5]
    if k%3==2:      # tenda pedagang
        b.obox('tendap2',*p,2.9,2.5,z+2.25,z+2.33,a); n=4; c_=[(math.cos(a)*u-math.sin(a)*v+p[0],math.sin(a)*u+math.cos(a)*v+p[1]) for u,v in ((-1.5,-1.3),(1.5,-1.3),(1.5,1.3),(-1.5,1.3))]; b.add(w,[(*c,z+2.3) for c in c_]+[(*p,z+3.15)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]); [b.add(w,[(*c_[i],z+2.3),(*c_[(i+1)%4],z+2.3),(*c_[(i+1)%4],z+2.02),(*c_[i],z+2.02)],[(0,3,2,1)]) for i in range(4)]; [b.cyl('perak',*c,.03,.03,z,z+2.3,6) for c in c_]; b.obox('kayutua',*p,1.9,.75,z+.78,z+.84,a); b.obox(w,*p,1.85,.7,z,z+.78,a); [b.cyl(R.choice(WP),p[0]+R.uniform(-.6,.6)*math.cos(a),p[1]+R.uniform(-.6,.6)*math.sin(a),.07,.06,z+.84,z+1.1,8) for _ in range(7)]
    else:
        b.cyl('perak',*p,.03,.03,z,z+2.5,8); n=16; V=[(p[0]+1.45*math.cos(i*2*math.pi/n),p[1]+1.45*math.sin(i*2*math.pi/n),z+2.02-(.07 if i%2 else 0)) for i in range(n)]
        for i in range(n): b.add(w if (i//2)%2 else 'putih',[V[i],V[(i+1)%n],(*p,z+2.56)],[(0,1,2),(2,1,0)][:1])
        b.cyl('putih',*p,.42,.42,z+.68,z+.72,16); b.cyl('putih',*p,.05,.05,z,z+.7,8); [(b.cyl(w,p[0]+.85*math.cos(e),p[1]+.85*math.sin(e),.17,.14,z,z+.44,10)) for e in (a+.5,a+2.1,a+3.7,a+5.2)]
for q in np.arange(8,s[-1],26.):
    p,a=tk(q,-1.1); b.cyl('abu',*p,.13,.08,0,8.2,10); [(cap(b,'abu',(*p,8.1),(p[0]+1.5*math.cos(a+e),p[1]+1.5*math.sin(a+e),8.55),.04,.04,6),b.obox('putih',p[0]+1.7*math.cos(a+e),p[1]+1.7*math.sin(a+e),.55,.22,8.5,8.6,a+e)) for e in (0,math.pi)]
b.build('siring',True,('perak',))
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
RM=np.array(K_['rumah'],float); x,y=RM[:,0],RM[:,1]; C=RM[:,4:]; ds=dsungai(x,y); sel=y<np.interp(x,S1[:,0][np.argsort(S1[:,0])],S1[:,1][np.argsort(S1[:,0])]); dj=np.min([np.abs(jseg(x,y,np.column_stack([p[:,:2],np.full(len(p),l)]))) for p,l in JL],0)
hij=C[:,1]-C[:,0]>2; gelap=C.sum(1)<255; buang=hij|gelap|(ds<7)|((x>-25)&(x<95)&(y<-205)&(y>-285))|((x>-172)&(x<-15)&(y<-222)&(y>-300))|((x>-376)&(x<-200)&(y>-3)&(y<52))|(sel&(dj>24)&(np.hypot(x,y)<2000)&(abs(x)<1400))
RM=RM[~buang]; RM=RM[(np.hypot(RM[:,0],RM[:,1])<1750)]; print('rumah',len(RM),flush=True)
ATM=((.42,.075,.035),(.50,.13,.06),(.36,.05,.03),(.48,.17,.08)); ATC=((.20,.065,.045),(.15,.06,.045),(.26,.10,.06),(.30,.045,.035),(.17,.10,.075),(.34,.16,.09)); ATB=((.10,.22,.42),(.24,.33,.42),(.07,.16,.33)); ATH=((.10,.28,.17),(.20,.34,.25),(.07,.20,.13)); ATP=((.58,.58,.56),(.50,.51,.53),(.62,.58,.50))
WD=((.60,.56,.47),(.52,.56,.57),(.62,.50,.33),(.38,.52,.42),(.60,.44,.37),(.48,.48,.46),(.34,.47,.56),(.68,.66,.61)); BT={}
for x,y,w_,d_,*c in RM:
    D=math.hypot(x,y); b=BT.setdefault(0 if D<330 else 1,Batch()); q_=np.array(c)-(104,103,112); r=R.random(); tr=sum(c); rb=q_[0]-q_[2]; c=R.choice(ATM) if rb>22 else R.choice(ATP) if tr>520 else R.choice(ATB) if rb<-4 and tr>330 else R.choice(ATH) if q_[1]-q_[0]>-2 and tr>330 else R.choice(ATC); c=tuple(np.clip(np.array(c)*R.uniform(.8,1.2),.01,.85)); a=R.gauss(0,.035); h=R.choice((3.0,3.2,3.5,6.2)) if min(w_,d_)>6.5 else 3.; 
    if w_*d_>170: h=R.choice((5,7,9.5))
    wl=R.choice(WD); w1,d1=w_-.5,d_-.5; ca_,sa=math.cos(a),math.sin(a); f=lambda u,v,z: (x+u*ca_-v*sa,y+u*sa+v*ca_,z); b.obox('tembok',x,y,w1,d1,0,h,a,wl)
    if h>=6.2 and r<.35: b.obox('atapbeton',x,y,w1+.3,d1+.3,h,h+.5,a)
    else:
        W,Dd=w_/2+.35,d_/2+.35; pj=W>=Dd; A_,B_=(W,Dd) if pj else (Dd,W); H_=B_*R.uniform(.38,.62); g=(lambda u,v,z:f(u,v,z)) if pj else (lambda u,v,z:f(-v,u,z)); i_=B_ if r>.55 else 0; i_=min(i_,A_*.8); V=[g(-A_,-B_,h),g(A_,-B_,h),g(A_,B_,h),g(-A_,B_,h),g(-A_+i_,0,h+H_),g(A_-i_,0,h+H_)]; sl=math.hypot(B_,H_)
        b.add('seng_r',V,[(0,1,5,4),(2,3,4,5)],[[(0,0),(2*A_,0),(2*A_-i_,sl),(i_,sl)]]*2,c); b.add('seng_r' if i_ else 'tembok',V,[(1,2,5),(3,0,4)],[[(0,0),(2*B_,0),(B_,sl)]]*2,c if i_ else wl)
    if D<330 and (y<330):      # pintu, jendela, teras
        for s_ in (-1,1):
            for q in range(max(1,int(w1/3.2))):
                u=-w1/2+(q+.5)*w1/max(1,int(w1/3.2)); v=s_*(d1/2+.03); [b.quad('kacag' if (q+z_)%3 or z_ else 'kayutua',*[f(u+s_*-e[0],v,e[1]) for e in ((-.55,z0),(.55,z0),(.55,z1),(-.55,z1))][::1]) for z_,(z0,z1) in enumerate([(.9 if q%3 else .1,2.2)]+([(4.0,5.2)] if h>6 else []))]
        if R.random()<.5: v=-d1/2; b.add('seng_r',[f(-w1/2,v,2.7),f(w1/2,v,2.7),f(w1/2,v-1.5,2.35),f(-w1/2,v-1.5,2.35)],[(0,3,2,1)],[[(0,0),(0,1.5),(w1,1.5),(w1,0)]],c); [b.cyl('putih',*f(u,v-1.4,0)[:2],.06,.06,0,2.4,6) for u in (-w1/2+.2,w1/2-.2)]
for k,b in BT.items(): b.build(f'rumah{k}')
# ---------- pohon ----------
def tanam(o,x,y,s,z=0): inst(o,(x,y,z),R.random()*6.28,(s*R.uniform(.88,1.12),s*R.uniform(.88,1.12),s*R.uniform(.9,1.15)))
RB=[MANGGA,KETAPANG,NANGKA,JATI,*RINDANG]; PH=K_['pohon']; XP=np.array([p[:2] for p in PH]); dp_=dsungai(XP[:,0],XP[:,1]); np_=0
for (x,y,k),d in zip(PH,dp_):
    if -14<x<84 and -272<y<-216 or d<4: continue
    sl=y<-200 and abs(x)<1300; u=R.random(); D=math.hypot(x,y); s=1 if D<700 else 1.45
    tanam(R.choice(PALMS) if u<(.45 if sl else .22) else PISANG[0] if u<.50 and D<500 and not sl else R.choice(RB),x,y,s*R.uniform(.75,1.15)); np_+=1
for L,nn,sd in ((TK,NK,0),(TS,NS_,1)):      # semak & nipah di tebing
    for i in range(len(L)-1):
        if math.hypot(*L[i])>1500: continue
        for q in range(5 if sd else 3):
            p=L[i]+(L[i+1]-L[i])*R.random(); d_=R.uniform(-5,1.2)
            if (not sd and -125<p[0]<330) or (-30<p[0]<95 and sd and R.random()<.8): continue
            p=p+nn[i]*d_; u=R.random(); tanam(PISANG[1] if u<.25 else R.choice(RB) if u<.85 else R.choice(PALMS),*p,R.uniform(.35,.75) if u<.85 else R.uniform(.7,1),-.4 if d_>0 else 0)
for i in range(7000):      # hutan & kebun di luar kota
    a,r=R.random()*6.283,1750*(1+R.random()*1.6)**1.0; x,y=r*math.cos(a),r*math.sin(a); d=dsungai(x,y)[0] if 0 else 50; tanam(R.choice(RB),x,y,R.uniform(1.8,3.4))
for x,y in [(-58+k*9.5,-96.5) for k in range(11)]: abs(x+25)>7 and tanam(PALMS[int(abs(x))%3],x,y,.78,.1)
for x,y in [(41,2),(45.5,18),(49.5,33),(43,-3)]: tanam(PALMS[0],x,y,.62)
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
def lambung(b,m,L,w,h,n=18,k=10):
    V=[]; F=[]
    for i in range(n+1):
        u=i/n; x=(u-.5)*L; f_=max(.03,math.sin(math.pi*min(1,max(0,u*.96+.02)))**.55); zk=h*1.15*abs(2*u-1)**3.2
        for j in range(k+1): a=math.pi*j/k; V.append((x,-math.cos(a)*w/2*f_,zk*.9+h*(1-math.sin(a)**.8)*(1)))
    F=[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(n) for j in range(k)]; b.add(m,V,F+[f[::-1] for f in F][:0])
def perahu(jn):
    b=Batch(); L,w_,h=(8.5,1.15,.62) if jn=='k' else (13.5,2.6,1.25); lambung(b,'kayup',L,w_,h); lambung(b,'kayutua',L*.97,w_*.90,h*.94)
    for i in range(2,17):
        u=i/18; x=(u-.5)*L; f_=math.sin(math.pi*u)**.55; z=h*(1.15*abs(2*u-1)**3.2*.9+.45); jn=='k' and i%3==0 and b.box('kayup',x-.13,x+.13,-w_/2*f_,w_/2*f_,z,z+.04)
    for s_ in (-1,1):
        for i in range(18): a=[((u-.5)*L,s_*w_/2*max(.03,math.sin(math.pi*min(1,max(0,u*.96+.02)))**.55),h*(1+1.15*.9*abs(2*u-1)**3.2)) for u in (i/18,(i+1)/18)]; cap(b,'merahb' if jn!='k' else 'hijau',*a,.045,.045,6)
    if jn!='k':
        b.box('kayup',-4,3.4,-1.0,1.0,.75,.82); b.box('biru',-3.6,2.8,-1.05,1.05,1.0,1.45); [b.cyl('putih',x,y,.04,.04,1.4,2.75,8) for x in np.arange(-3.5,2.9,1.25) for y in (-1,1)]; n=10; V=[(x,1.25*math.sin(a),2.72+.34*math.cos(a)) for x in (-4,3.2) for a in np.linspace(-1.5,1.5,n)]; b.add('hijaut',V,[(j,j+1,n+j+1,n+j) for j in range(n-1)]+[(j+1,j,n+j,n+j+1) for j in range(n-1)][:0]); b.box('putih',2.9,3.0,-1.0,1.0,1.4,2.6)
    else: b.box('abu',-3.5,-3.0,-.2,.2,.55,.95); cap(b,'perak',(-3.4,0,.8),(-5.6,0,-.05),.03,.03,6)
    return b.build('perahu_'+jn,False,('kayup','kayutua','perak','merahb'))
PK,PB_=perahu('k'),perahu('b'); SP=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S1[:,:2],axis=0),axis=1))]; i_=np.argmin(np.hypot(S1[:,0],S1[:,1]+165)); S0=SP[i_]
PRH=[]
for jn,q,lat,v in (('b',-70,14,2.6),('k',25,-8,3.6),('k',70,22,-3.2),('b',190,-16,-2.3),('k',-210,-5,3.4),('k',-20,30,0),('k',9,31.5,0),('k',330,10,-3.)):
    o=inst(PB_ if jn=='b' else PK,(0,0,0)); w_=None
    if v: b=Batch(); n=24; l=16 if jn=='b' else 11; [b.add('jejak',[(-l/2*.55-u0*l,s_*(.30+u0*2.2)-.2*s_,.03),(-l/2*.55-u1*l,s_*(.30+u1*2.2)-.2*s_,.03),(-l/2*.55-u1*l,s_*(.42+u1*2.5),.03),(-l/2*.55-u0*l,s_*(.42+u0*2.5),.03)],[(0,1,2,3)[::s_]],[[(.5,u0),(.5,u1),(.5,u1),(.5,u0)][::s_]]) for s_ in (-1,1) for u0,u1 in zip(np.arange(n)/n,(np.arange(n)+1)/n)]; w_=b.build('jejak_'+jn); w_.parent=o; w_.location=(0,0,.22)
    PRH.append((o,S0+q,lat,v,R.random()*6))
def perahu_jalan(t):
    for o,q,lat,v,ph in PRH:
        s_=q+v*(t-10); p,p2=[np.array([np.interp(s_+e,SP,S1[:,k]) for k in (0,1)]) for e in (-3,3)]; d=p2-p; d/=np.linalg.norm(d); c=(p+p2)/2+np.array([-d[1],d[0]])*lat; o.location=(c[0],c[1],AIR-.22+.035*math.sin(1.3*t+ph)); o.rotation_euler=(.03*math.sin(1.1*t+ph),.012*math.sin(.9*t+ph),math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
# ---------- mobil Daihatsu: parkir & berjalan ----------
for k,x in enumerate((-54,-46,-43.4,-30,-27.4,-19.6,-14.4,-11.8,-4.,-1.4,3.8,6.4)): put_car(x-.7,-22.6,math.pi/2*(1 if k%3 else -1),.11)
for y in (20,25,30.4,38,43,56): put_car(-58.3,y+1.2,0 if y%2 else math.pi,.11)
JP=[]
def jalur(k,s0,v,lat):
    Pj,l=JL[k]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pj,axis=0),axis=1))]; JP.append((put_car(0,0,0,.1),Pj,s,s0,v,lat))
for k,(s0,v,lat) in enumerate(((330,8,2.6),(395,7,2.6),(520,-8,-2.6),(600,-7.5,-2.6),(760,-8,-2.6),(210,8,2.6))): jalur(0,s0,v,lat)
for s0,v,lat in ((60,-6,-2.2),(150,6,2.2),(260,-6,-2.2)): jalur(1,s0,v,lat)
def mobil_jalan(t):
    for o,Pj,s,s0,v,lat in JP:
        q=s0+v*t; p,p2=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]) for e in (-1.5,1.5)]; d=p2-p; d/=np.linalg.norm(d)+1e-9; c=(p+p2)/2+np.array([-d[1],d[0]])*-lat*(1); o.location=(c[0],c[1],.07); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
        for w_ in next(w for q_,w,c_ in CARLIST if q_ is o): w_.rotation_euler[1]=abs(v)*t/.30
def hidup(t): air_mancur(t); perahu_jalan(t); mobil_jalan(t)
