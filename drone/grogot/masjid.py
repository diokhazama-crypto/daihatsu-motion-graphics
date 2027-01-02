# Masjid Agung Nurul Falah, ukuran dari Street View Okt 2025 & satelit. Dijalankan di dalam scene.py (exec).
# x = ke kanan bila menghadap masjid, y = masuk ke masjid, depan tangga utama = (0,0)
ZP=.45        # tinggi pelataran keramik
class Muka:
    """bidang tegak: u sepanjang dinding, d = maju keluar dari dinding, z tinggi"""
    def __init__(s,b,ox,oy,ang=0): s.b=b; s.o=(ox,oy); s.u=(math.cos(ang),math.sin(ang)); s.n=(math.sin(ang),-math.cos(ang))
    def P(s,u,d,z): return (s.o[0]+s.u[0]*u+s.n[0]*d,s.o[1]+s.u[1]*u+s.n[1]*d,z)
    def q(s,m,u0,u1,z0,z1,d=0,uv=None): s.b.quad(m,s.P(u0,d,z0),s.P(u1,d,z0),s.P(u1,d,z1),s.P(u0,d,z1),uv)
    def kotak(s,m,u0,u1,d0,d1,z0,z1,atas=None):
        s.q(m,u0,u1,z0,z1,d1); b=s.b; P=s.P
        b.quad(m,P(u1,d1,z0),P(u1,d0,z0),P(u1,d0,z1),P(u1,d1,z1)); b.quad(m,P(u0,d0,z0),P(u0,d1,z0),P(u0,d1,z1),P(u0,d0,z1)); b.quad(atas or m,P(u0,d1,z1),P(u1,d1,z1),P(u1,d0,z1),P(u0,d0,z1)); b.quad(m,P(u0,d0,z0),P(u1,d0,z0),P(u1,d1,z0),P(u0,d1,z0)); b.quad(m,P(u1,d0,z0),P(u0,d0,z0),P(u0,d0,z1),P(u1,d0,z1))
    def poli(s,m,pts,d): s.b.add(m,[s.P(u,d,z) for u,z in pts],[tuple(range(len(pts)))],[[(u,z) for u,z in pts]])
    def bingkai(s,m,dlm,lr,d0,d1,tutup=True):      # bingkai antara garis dalam & garis luar (jumlah titik sama, urutan berlawanan jarum jam)
        n=len(dlm); V=[s.P(u,d,z) for L,d in ((dlm,d1),(lr,d1),(dlm,d0),(lr,d0)) for u,z in L]; F=[]
        for i in range(n if tutup else n-1): j=(i+1)%n; F+=[(i,n+i,n+j,j),(n+i,3*n+i,3*n+j,n+j),(2*n+i,i,j,2*n+j)]
        s.b.add(m,V,F)
    def lubang(s,m,u0,u1,z0,z1,garis,d,dalam=0,mr=None):      # dinding dengan bukaan lengkung; garis = dari kaki kanan ke kaki kiri
        L=garis[::-1]; P=s.P; a,c=L[0][0],L[-1][0]
        if a>u0: s.q(m,u0,a,z0,z1,d)
        if c<u1: s.q(m,c,u1,z0,z1,d)
        if L[0][1]>z0+1e-3: pass
        for p,q in zip(L[:-1],L[1:]):
            if q[0]-p[0]>1e-4: s.b.add(m,[P(p[0],d,p[1]),P(q[0],d,q[1]),P(q[0],d,z1),P(p[0],d,z1)],[(0,1,2,3)],[[(p[0],p[1]),(q[0],q[1]),(q[0],z1),(p[0],z1)]])
        if dalam:
            for p,q in zip([(a,z0)]+L,L+[(c,z0)]): s.b.quad(mr or m,P(p[0],d,p[1]),P(p[0],d-dalam,p[1]),P(q[0],d-dalam,q[1]),P(q[0],d,q[1]))
def lancip(cu,a,zs,h,n=9):      # lengkung lancip (kanan -> puncak -> kiri)
    R_=(h*h+a*a)/(2*a); c=R_-a; r=[]
    for i in range(n+1): z=h*math.sin(i/n*math.pi/2)**.9 if i<n else h; r.append((max(0,math.sqrt(max(0,R_*R_-z*z))-c),z))
    r[-1]=(0,h); return [(cu+x,zs+z) for x,z in r]+[(cu-x,zs+z) for x,z in r[-2::-1]]
def bulat(cu,a,zs,h,n=20): return [(cu+a*math.cos(k*math.pi/n),zs+h*math.sin(k*math.pi/n)) for k in range(n+1)]
def jendela(f,cu,a,z0,zs,h,d=0,t=.16,kisi=True,bul=False):
    g=bulat if bul else lancip; k=(10,) if bul else (6,); i=g(cu,a,zs,h,*k)+[(cu-a,z0),(cu+a,z0)]; o=g(cu,a+t,zs,h+t*1.25,*k)+[(cu-a-t,z0-t),(cu+a+t,z0-t)]
    f.bingkai('putih',i,o,d,d+.12); f.poli('kacag',i,d+.03); zt=zs
    f.kotak('putih',cu-.03,cu+.03,d+.03,d+.08,z0,zs); f.kotak('putih',cu-a,cu+a,d+.03,d+.08,zs-.04,zs+.04)
    if kisi:
        zm=z0+(zs-z0)*.38; f.kotak('putih',cu-a,cu+a,d+.03,d+.085,zm-.04,zm+.04); ca,cz=cu,(z0+zm)/2
        for q in (0,45,90,135): r=min(a,(zm-z0)/2)*1.02; x,y=r*math.cos(math.radians(q)),r*math.sin(math.radians(q)); cap(f.b,'putih',f.P(ca-x,d+.06,cz-y),f.P(ca+x,d+.06,cz+y),.022,.022,5)
        V=[(ca+a*.45*math.cos(k*math.pi/6),cz+a*.45*math.sin(k*math.pi/6)) for k in range(12)]; f.bingkai('putih',V,[(ca+(u-ca)*1.18,cz+(z-cz)*1.18) for u,z in V],d+.03,d+.08)
def bintang(cu,cz,r,k=.765,n=8,rot=math.pi/8*0): return [(cu+(r if i%2==0 else r*k)*math.cos(rot+i*math.pi/n),cz+(r if i%2==0 else r*k)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]
def jbintang(f,cu,cz,r): f.bingkai('putih',bintang(cu,cz,r),bintang(cu,cz,r*1.28),0,.16); f.poli('kacag',bintang(cu,cz,r),.03); [cap(f.b,'putih',f.P(cu-r*.9*math.cos(a),.05,cz-r*.9*math.sin(a)),f.P(cu+r*.9*math.cos(a),.05,cz+r*.9*math.sin(a)),.02,.02,5) for a in (0,math.pi/4,math.pi/2,-math.pi/4)]
def bubut(b,m,cx,cy,prof,n=48,uv=None,u0=0):      # benda putar; prof=[(r,z)], uv=(ulang keliling, v awal, v akhir)
    L=[0]; [L.append(L[-1]+math.dist(p,q)) for p,q in zip(prof[:-1],prof[1:])]; V=[(cx+r*math.cos(u0+k*2*math.pi/n),cy+r*math.sin(u0+k*2*math.pi/n),z) for r,z in prof for k in range(n)]; F=[];U=[]
    for i in range(len(prof)-1):
        for k in range(n):
            F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
            if uv: a,c=k/n*uv[0],(k+1)/n*uv[0]; e,g=[uv[1]+(uv[2]-uv[1])*L[q]/L[-1] for q in (i,i+1)]; U.append([(a,e),(c,e),(c,g),(a,g)])
    b.add(m,V,F,U or None)
_kz=np.array([.10,.13,.20,.30,.42,.56,.72,.88,1.02,1.14,1.25]); _kr=np.array([.81,.845,.92,.975,1.0,.985,.915,.80,.665,.515,.375])
def kubah(b,cx,cy,z,R_,n=72,finial=1.):
    zz=np.linspace(.10,1.25,30); rr=np.interp(zz,_kz,_kr); rr[1:-1]=(rr[:-2]+2*rr[1:-1]+rr[2:])/4
    bubut(b,'hijaub',cx,cy,[(R_*.81,z),(R_*.815,z+.10*R_)],n); bubut(b,'kubah',cx,cy,[(R_*r,z+R_*q) for r,q in zip(rr,zz)],n,(1,.03,.97))
    bubut(b,'hijaub',cx,cy,[(R_*.37,z+1.235*R_),(R_*.425,z+1.235*R_),(R_*.425,z+1.262*R_),(R_*.38,z+1.275*R_)],n)
    bubut(b,'mahkota',cx,cy,[(R_*.39,z+1.272*R_),(R_*.315,z+1.315*R_),(R_*.245,z+1.375*R_),(R_*.19,z+1.44*R_),(R_*.145,z+1.51*R_),(R_*.11,z+1.58*R_)],n,(1,0,1))
    bubut(b,'hijaub',cx,cy,[(R_*.11,z+1.58*R_),(R_*.13,z+1.59*R_),(R_*.10,z+1.625*R_),(R_*.045,z+1.68*R_),(.03,z+1.73*R_)],24)
    f=finial*R_/8; cap(b,'perak',(cx,cy,z+1.70*R_),(cx,cy,z+1.70*R_+3.0*f),.05*f+.012,.02*f+.008,8)
    for q,r in ((.55,.26),(1.15,.34),(1.75,.20)): cap(b,'perak',(cx,cy,z+1.70*R_+q*f),(cx,cy,z+1.70*R_+q*f+.02),r*f,r*f,14)
    zc=z+1.70*R_+2.9*f; [cap(b,'perak',(cx,cy+.42*f*math.cos(a),zc+.42*f*math.sin(a)),(cx,cy+.42*f*math.cos(a+.45),zc+.42*f*math.sin(a+.45)),.05*f,.05*f,6) for a in np.arange(2.1,6.9,.45)]
def tambur(b,cx,cy,z0,z1,R_,nj):      # leher kubah: dinding limau, jendela lengkung, tiang putih, lis bertingkat
    bubut(b,'limau',cx,cy,[(R_*.84,z0),(R_*.84,z1)],64); bubut(b,'putih',cx,cy,[(R_*.84,z1-.5),(R_*.90,z1-.45),(R_*.92,z1-.18),(R_*.98,z1-.12),(R_*.98,z1+.12),(R_*.90,z1+.2),(R_*.80,z1+.32)],64)
    if z0>0: bubut(b,'putih',cx,cy,[(R_*.84,z0),(R_*.89,z0),(R_*.89,z0+.22),(R_*.84,z0+.28)],64)
    for k in range(nj):
        a=(k+.5)*2*math.pi/nj; f=Muka(b,cx+R_*.845*math.sin(a),cy-R_*.845*math.cos(a),a); h=z1-z0-.9; w_=min(.62,R_*.095); jendela(f,0,w_,z0+.7,z0+.7+h*.42,w_*1.2,0,.13,False,True)
        a+=math.pi/nj; cx_,cy_=cx+R_*.86*math.sin(a),cy-R_*.86*math.cos(a); b.cyl('putih',cx_,cy_,.17,.17,z0+.2,z1-.4,12)
def menara(b,cx,cy):
    # kaki: bangunan kecil 7.6 m, tiang & lis putih, dua jendela hijau tiap sisi
    z=ZP; b.box('limau',cx-3.5,cx+3.5,cy-3.5,cy+3.5,z,5.7); b.box('putih',cx-4.1,cx+4.1,cy-4.1,cy+4.1,5.35,5.95); b.box('putih',cx-3.8,cx+3.8,cy-3.8,cy+3.8,4.95,5.36); b.box('hijau',cx-3.56,cx+3.56,cy-3.56,cy+3.56,z,z+.55)
    for k in range(4):
        f=Muka(b,cx+3.5*math.sin(k*math.pi/2),cy-3.5*math.cos(k*math.pi/2),k*math.pi/2)
        for u in (-3.55,-.0,3.55): f.kotak('putih',u-.26,u+.26,-.1,.32,z,5.0)
        for u in (-1.75,1.75):
            f.kotak('hijaub',u-.98,u+.98,0,.10,1.45,3.55); f.kotak('kacag',u-.84,u+.84,0,.12,1.6,3.4); [f.kotak('hijaub',u+q-.035,u+q+.035,.1,.16,1.6,3.4) for q in (-.42,0,.42)]; f.kotak('hijaub',u-.84,u+.84,.1,.16,2.45,2.53); f.kotak('putih',u-1.25,u+1.25,0,.42,3.72,3.9); f.kotak('hijaut',u-1.1,u+1.1,0,.26,1.15,1.42)
    def tingkat(ap,z0,z1,jz0,jz1,wj):
        w=ap*math.tan(math.pi/8)
        for k in range(8):
            a=k*math.pi/4; f=Muka(b,cx+ap*math.sin(a),cy-ap*math.cos(a),a); f.q('limau',-w,w,z0,z1)
            for s_ in (-1,1): f.kotak('putih',*sorted((s_*w,s_*(w-.13))),-.05,.07,z0,z1)
            if jz1: jendela(f,0,wj,jz0,jz1,wj*1.15,0,.13,False,True); [f.kotak('putih',-wj,wj,.03,.075,q-.025,q+.025) for q in np.linspace(jz0,jz1,5)[1:-1]]
    def lis(ap0,ap1,z0,h,m='putih'): c=1/math.cos(math.pi/8); bubut(b,m,cx,cy,[(ap0*c,z0),(ap1*c,z0+h*.45),(ap1*c,z0+h*.8),(ap0*c*.9,z0+h)],8,None,math.pi/8)
    tingkat(3.05,5.95,16.4,7.9,13.6,.46); lis(3.05,3.38,16.2,1.0); lis(3.1,2.7,17.1,.5)
    tingkat(2.68,17.3,27.0,19.0,24.3,.38); lis(2.68,2.95,26.6,.6)
    w=2.72*math.tan(math.pi/8); c=1/math.cos(math.pi/8)
    for k in range(8): a=k*math.pi/4; f=Muka(b,cx+2.72*math.sin(a),cy-2.72*math.cos(a),a); f.q('kaligrafi_m',-w,w,27.15,28.25,0,[(k/8,0),((k+1)/8,0),((k+1)/8,1),(k/8,1)])
    lis(2.68,2.95,28.2,.55); tingkat(2.28,28.6,34.9,29.7,33.3,.34); lis(2.28,2.95,34.3,1.0); tingkat(2.85,35.1,35.9,0,0,0); lis(2.85,3.0,35.7,.35)
    bubut(b,'putih',cx,cy,[(2.9*c,36.0),(0.1,36.02)],8,None,math.pi/8)
    for k in range(8):      # pagar balkon & serambi lampu
        a=k*math.pi/4; f=Muka(b,cx+1.72*math.sin(a),cy-1.72*math.cos(a),a); w=1.72*math.tan(math.pi/8); g=bulat(0,.40,37.35,.42,10); f.lubang('limau',-w,w,36.0,38.7,g,0,.22,'putih'); f.bingkai('putih',g,[(u*1.25,37.35+(z_-37.35)*1.25) for u,z_ in g],0,.06,False); f.kotak('putih',-w,-w+.12,-.1,.06,36,38.7)
        x_,y_=cx+2.62*math.sin(a+math.pi/8),cy-2.62*math.cos(a+math.pi/8); cap(b,'perak',(x_,y_,36.0),(x_,y_,36.9),.035,.035,6)
        for q in (36.45,36.88): x2,y2=cx+2.62*math.sin(a-math.pi/8),cy-2.62*math.cos(a-math.pi/8); cap(b,'perak',(x_,y_,q),(x2,y2,q),.022,.022,5)
        if k%2==0: hx,hy=cx+2.75*math.sin(a),cy-2.75*math.cos(a); cap(b,'perak',(hx,hy,37.0),(hx+.34*math.sin(a),hy-.34*math.cos(a),37.0),.06,.24,12)      # pengeras suara
    b.cyl('kacag',cx,cy,.9,.9,36,38.6,12); bubut(b,'putih',cx,cy,[(1.85,38.5),(2.15,38.75),(2.15,39.0),(1.75,39.25),(1.62,39.6)],32); kubah(b,cx,cy,39.5,2.02,48,1.6)
def gerbang(f,a,z0,zs,h,w,zt,besar):      # lengkung lancip berbingkai tebal di atas bidang ukiran
    o=lancip(0,a+.62,zs,h+.72,12); i=lancip(0,a,zs,h,12); f.bingkai('putih',i,o,.02,.34,False); f.bingkai('putih',[(u*.94,zs+(z-zs)*.94) for u,z in i],i,-.05,.16,False)
    for s_ in (-1,1): f.kotak('putih',*sorted((s_*(a-.03),s_*(a+.66))),.02,.42,zs-.35,zs+.05)
M_=Batch()
# ---------- badan utama ----------
for x0,x1,y0,y1,z1 in ((-23.5,23.5,8,52,14.0),(-25.5,25.5,34,52.08,13.2)): M_.box('limau',x0,x1,y0,y1,0,z1,top='atapbeton')
def parapet(x0,x1,y0,y1,z,h=.5,t=.28):
    for a in ((x0,x1,y0,y0+t,0),(x0,x1,y1-t,y1,0),(x0,x0+t,y0+t,y1-t,1),(x1-t,x1,y0+t,y1-t,1)): k=-.06 if a[4] else .06; M_.box('limau',*a[:4],z,z+h); M_.box('putih',a[0]-.06,a[1]+.06,a[2]-k,a[3]+k,z+h,z+h+.12)
parapet(-23.5,23.5,8,52,14.0); M_.box('atapbeton',-16,16,14,48,14,14.06)
D_=Muka(M_,0,8)
for z in (4.0,7.6,10.9): 
    for a,c in ((-23.5,-18.3),(-9.7,-5.5),(5.5,9.7),(18.3,23.5)): D_.kotak('limau2',a,c,-.01,.012,z,z+.045)
D_.kotak('hijau',-23.5,23.5,0,.10,ZP,ZP+.6)
for s_ in (-1,1):
    for c_,js in ((7.6,(-1.45,0,1.45)),(20.9,(-1.6,0,1.6))):
        for q in js: jendela(D_,s_*c_+q*.98,.47,4.9,6.75,.62); jendela(D_,s_*c_+q*.98,.47,1.55,2.55,.55,0,.15,False)
        D_.kotak('limau2',s_*c_-2.0,s_*c_+2.0,0,.35,4.05,4.25)
    jbintang(D_,s_*7.6,11.6,.78); jbintang(D_,s_*20.9,11.6,.78)
# ---------- gerbang tengah ----------
W_,A_=5.5,3.15; f=Muka(M_,0,-1.5)
M_.box('limau',-W_,-A_,-1.5,9,0,9.3); M_.box('limau',A_,W_,-1.5,9,0,9.3); M_.box('limau',-W_,W_,-1.1,16,9.3,17.2,top='atapbeton'); parapet(-W_,W_,-1.5,16,17.2,.3)
g=lancip(0,2.62,10.9,3.15,12); f.q('limau',-W_,W_,9.3,10.9); f.lubang('limau',-W_,W_,10.9,17.2,g,0,.4); f.poli('kacab',g,-.34)
f.lubang('ukir_l',-A_-.12,A_+.12,10.9,15.9,lancip(0,2.7,10.9,3.2,12),.04); gerbang(f,2.62,0,10.9,3.15,0,0,1); f.bingkai('hijau',[(A_+.12,10.9),(A_+.12,15.9),(-A_-.12,15.9),(-A_-.12,10.9)],[(A_+.24,10.8),(A_+.24,16.02),(-A_-.24,16.02),(-A_-.24,10.8)],0,.07)
for k in range(1,4):      # rusuk kaca berbentuk busur bersilang
    for s_ in (-1,1): P=[(s_*(2.5-k*.62-2.9*(1-math.cos(q))),10.9+2.9*math.sin(q)) for q in np.linspace(0,1.25-.2*k,9)]; [cap(M_,'putih',f.P(p[0],-.28,p[1]),f.P(q[0],-.28,q[1]),.035,.035,5) for p,q in zip(P[:-1],P[1:])]
f.kotak('putih',-.04,.04,-.34,-.24,10.9,13.9)
f.kotak('putih',-A_-.25,A_+.25,0,.36,9.35,10.95); f.q('kaligrafi',-A_-.02,A_+.02,9.6,10.7,.37,[(0,0),(1,0),(1,1),(0,1)])
for s_ in (-1,1):
    u0,u1=sorted((s_*3.72,s_*4.78))
    for z0,z1 in ((2.75,9.1),(10.9,15.9)):
        f.q('ukir_p',u0,u1,z0,z1,.05,[(0,0),(1,0),(1,(z1-z0)/6.3),(0,(z1-z0)/6.3)]); f.bingkai('hijau',[(u1,z0),(u1,z1),(u0,z1),(u0,z0)],[(u1+.1,z0-.1),(u1+.1,z1+.1),(u0-.1,z1+.1),(u0-.1,z0-.1)],0,.09)
    f.kotak('hijaut',*sorted((s_*A_,s_*W_)),0,.06,ZP,2.55); M_.box('hijaut',*sorted((s_*W_,s_*(W_+.06))),-1.5,8,ZP,1.1)
    f.kotak('putih',*sorted((s_*(A_-.5),s_*(A_+.02))),-9.5,.04,0,9.35); f.kotak('putih',*sorted((s_*(A_-1.15),s_*(A_-.45))),-.9,.02,8.3,9.35); f.kotak('putih',*sorted((s_*(A_-.8),s_*(A_-.45))),-.9,.0,7.6,8.35)      # umpak bertingkat di pojok bukaan
M_.quad('putih',(-A_,8.0,9.3),(A_,8.0,9.3),(A_,-1.5,9.3),(-A_,-1.5,9.3))
NT=22
for k in range(NT): M_.box('ubint',-A_+.5,A_-.5,-1.6+k*.34,7.9,ZP+k*.168,ZP+(k+1)*.168)
zt=ZP+NT*.168; fd=Muka(M_,0,7.9); fd.q('limau2',-A_,A_,zt,9.3); g=lancip(0,1.5,zt+3.1,1.2,8); fd.poli('gelapm',g+[(-1.5,zt),(1.5,zt)],.03); fd.bingkai('putih',g+[(-1.5,zt),(1.5,zt)],lancip(0,1.7,zt+3.1,1.4,8)+[(-1.7,zt),(1.7,zt)],0,.12); [fd.kotak('kayutua',u-.06,u+.06,.03,.10,zt,zt+3.9) for u in (-.75,0,.75)]
for u in (-.95,.95): [cap(M_,'perak',(u,-1.5+q*1.0,ZP+q*.5),(u,-1.5+q*1.0,ZP+.95+q*.5),.025,.025,6) for q in range(8)]; cap(M_,'perak',(u,-1.5,ZP+.95),(u,5.5,ZP+4.45),.032,.032,8)
cap(M_,'emas',(0,2.6,9.3),(0,2.6,8.1),.03,.03,6); [bubut(M_,'emas',0,2.6,[(r,z),(r*1.08,z+.14),(r*.9,z+.24)],20) for r,z in ((.75,7.7),(.5,7.4),(.25,7.15))]
# ---------- dua gerbang samping depan + tangga menjorok ----------
for s_ in (-1,1):
    c=s_*14.; f=Muka(M_,c,2.4); a=2.1; zd=4.15; gi=lancip(0,a,6.45,2.55,12)
    M_.box('limau',c-4.3,c-a,2.4,9,0,6.45); M_.box('limau',c+a,c+4.3,2.4,9,0,6.45); M_.box('limau',c-4.3,c+4.3,2.9,13,9.3,11.0,top='atapbeton')
    for q in (-1,1): M_.box('limau',*sorted((c+q*a,c+q*4.3)),2.9,8.2,6.4,9.35)
    f.lubang('limau',-4.3,4.3,6.45,11.0,gi,0,5.4,'limau'); f.q('limau2',-a,a,zd,9.1,-5.35); M_.box('ubint',c-a,c+a,2.4,8,0,zd)
    for x0,x1,y0,y1 in ((c-4.3,c+4.3,2.4,2.68),(c-4.3,c-4.02,2.80,13),(c+4.02,c+4.3,2.80,13)): M_.box('putih',x0-.06,x1+.06,y0-.06,y1+.06,11.0,11.18)
    f.lubang('ukir_l',-2.85,2.85,6.45,9.95,lancip(0,a+.1,6.45,2.65,12),.04); gerbang(f,a,0,6.45,2.55,0,0,0)
    for q in (-1,1):
        u0,u1=sorted((q*3.05,q*4.0)); f.q('ukir_p',u0,u1,2.5,9.95,.05,[(0,0),(1,0),(1,1.15),(0,1.15)]); f.bingkai('hijau',[(u1,2.5),(u1,9.95),(u0,9.95),(u0,2.5)],[(u1+.08,2.4),(u1+.08,10.05),(u0-.08,10.05),(u0-.08,2.4)],0,.09)
    fk=Muka(M_,c,7.72); fk.poli('gelapm',lancip(0,1.05,zd+2.1,.95,8)+[(-1.05,zd),(1.05,zd)],.03); fk.bingkai('putih',lancip(0,1.05,zd+2.1,.95,8)+[(-1.05,zd),(1.05,zd)],lancip(0,1.22,zd+2.1,1.15,8)+[(-1.22,zd),(1.22,zd)],0,.1)
    n=22
    for k in range(n): M_.box('ubint',c-a+.15,c+a-.15,-3.3+k*.26,2.5,ZP+k*.168,ZP+(k+1)*.168)
    for q in (-1,1):      # dinding tangga miring, punggung putih
        x0,x1=sorted((c+q*(a-.15),c+q*(a+.25))); S_=[(-3.5,ZP),(2.4,ZP),(2.4,zd+1.0),(-3.5,ZP+.9)]; M_.add('limau',[(x,y,z) for x in (x0,x1) for y,z in S_],[(0,3,2,1),(4,5,6,7),(0,4,7,3)]); M_.add('putih',[(x,y,z+.02+h) for h in (0,.12) for x,y,z in ((x0-.05,-3.6,ZP+.87),(x1+.05,-3.6,ZP+.87),(x1+.05,2.4,zd+1.0),(x0-.05,2.4,zd+1.0))],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(3,0,4,7)])
    [cap(M_,'perak',(c+u,-3.2+j*1.1,ZP+j*.72),(c+u,-3.2+j*1.1,ZP+.95+j*.72),.022,.022,6) for u in (-.02,) for j in range(6)]; cap(M_,'perak',(c-.02,-3.2,ZP+.95),(c-.02,2.3,ZP+4.55),.03,.03,8)
# ---------- sisi kiri, kanan, belakang ----------
for s_ in (-1,1):
    ang=s_*math.pi/2; X=s_*23.5; f=Muka(M_,X,0,ang); U=lambda y: s_*y
    for y in (10.5,13.2,15.9,18.2): jendela(f,U(y),.47,7.4,9.3,.62)
    for y in (17.0,18.5): jendela(f,U(y),.47,3.2,4.7,.6)
    f2=Muka(M_,s_*25.5,0,ang)
    for y in (37.5,40.3,43.1,46.5,49.3): jendela(f2,U(y),.47,7.4,9.3,.62); jendela(f2,U(y),.52,1.6,2.7,.6,0,.15,False)
    M_.box('limau',*sorted((X,s_*26.0)),20.5,34,0,11.8,top='atapbeton'); g_=Muka(M_,s_*26.0,0,ang); c=U(27.2); gz=Muka(M_,s_*26.0,27.2,ang)
    gi=lancip(0,2.1,6.4,2.6,12); gz.poli('kacab',gi,.06); gz.poli('gelapm',[(-2.1,3.4),(2.1,3.4),(2.1,6.4),(-2.1,6.4)],.05); gz.lubang('ukir_l',-3.0,3.0,6.4,10.1,lancip(0,2.2,6.4,2.7,12),.07); gerbang(gz,2.1,0,6.4,2.6,0,0,0)
    for q in (-1,1): u0,u1=sorted((q*3.2,q*4.4)); gz.q('ukir_p',u0,u1,3.0,10.1,.06,[(0,0),(1,0),(1,1.1),(0,1.1)]); gz.bingkai('hijau',[(u1,3.0),(u1,10.1),(u0,10.1),(u0,3.0)],[(u1+.1,2.9),(u1+.1,10.2),(u0-.1,10.2),(u0-.1,2.9)],0,.1); gz.kotak('putih',*sorted((q*2.1,q*2.45)),0,.2,3.4,6.4)
    for k in range(16): M_.box('ubint',*sorted((s_*26.0,s_*(31.5-k*.3))),24.8,29.6,ZP+k*.19,ZP+(k+1)*.19)
    for y in (24.5,29.6): V=[(s_*26.0,y,ZP),(s_*31.6,y,ZP),(s_*31.6,y,ZP+.9),(s_*26.0,y,4.4)]; M_.add('limau',V+[(x,y+.32,z) for x,_,z in V],[(0,1,2,3),(7,6,5,4),(1,5,6,2)]); M_.add('putih',[(s_*26.0,y-.05,4.42),(s_*31.7,y-.05,ZP+.92),(s_*31.7,y+.37,ZP+.92),(s_*26.0,y+.37,4.42)],[(0,1,2,3)])
    # selasar beratap datar dari menara ke sisi masjid, lengkung putih
    x0,x1=sorted((s_*24.2,s_*28.2)); M_.box('limau',x0,x1,3.5,19,3.55,3.95,top='atapbeton'); M_.box('putih',x0-.15,x1+.15,3.4,19.15,3.95,4.1); fs=Muka(M_,s_*28.1,0,ang)
    for k in range(5): c=U(5.3+k*3.05); g=bulat(c,1.28,2.15,.95,14); fs.bingkai('putih',g,[(c+(u-c)*1.13,2.15+(z-2.15)*1.17) for u,z in g],-.16,.10,False); [fs.kotak('putih',c+q*1.40-.11,c+q*1.40+.11,-.14,.12,ZP,2.2) for q in (-1,1)]; fs.lubang('limau',c-1.525,c+1.525,2.15,3.55,bulat(c,1.34,2.15,1.02,14),0)
fb=Muka(M_,0,52.08,math.pi)
for u in range(-21,22,6): jendela(fb,u,.55,7.0,9.4,.7); jendela(fb,u,.55,1.6,3.2,.6)
M_.box('limau',-4,4,52,57,0,11,top='atapbeton'); tambur(M_,0,54.5,11,12.3,2.7,8); kubah(M_,0,54.5,12.4,2.6,48)      # mihrab
# ---------- lima kubah & dua menara ----------
tambur(M_,0,30,14,20.6,8.6,16); kubah(M_,0,30,20.8,8.5,96)
for x in (-13.5,13.5):
    for y in (17.5,44.5): tambur(M_,x,y,14,18.6,6.35,12); kubah(M_,x,y,18.8,6.25,80)
for x in (-27.5,27.5): menara(M_,x,0)
for x,y in ((-20,12),(20,12),(-9,40),(9,40)): M_.box('putih',x-.6,x+.6,y-.35,y+.35,14.1,15); M_.cyl('abu',x,y-.36,.3,.3,14.5,14.52,12)      # unit AC atap
masjid=M_.build('masjid',True,('kubah','mahkota','hijaub','perak','emas'))
# ================= dua gapura besar =================
def gapura(cx,cy):
    b=Batch(); L=16.; T=4.2
    for ang,cap_ in ((math.pi/2,1),(-math.pi/2,0)):
        f=Muka(b,cx+(T if cap_ else -T),cy,ang); pr=((-16,-12.9),(-1.75,1.75),(12.9,16))
        for a,c in pr: f.q('batuh',a,c,0,5.1); f.kotak('hijau',a-.06,c+.06,0,.22,5.1,5.35); f.kotak('hijaub',a-.14,c+.14,0,.34,5.35,5.75); f.kotak('hijau',a-.05,c+.05,0,.18,5.75,6.0)
        for s_ in (-1,1):
            c=s_*7.325; g=bulat(c,5.575,6.0,3.3,28); lo,hi=sorted((s_*1.75,s_*12.9)); f.lubang('limau',lo,hi,6.0,11.2,g,0,T*2 if cap_ else 0,'putih'); f.bingkai('putih',g,[(c+(u-c)*1.14,6.0+(z-6)*1.24) for u,z in g],0,.20,False)
        for a,c in pr: f.q('limau',a,c,6.0,11.2)
        f.q('limau',-16,16,11.2,16)
        for z in (9.75,10.5): f.kotak('hijau',-16.1,16.1,0,.10,z+.35,z+1.0)
        f.kotak('putih',-16.45,16.45,0,.45,11.35,11.6); f.kotak('putih',-16.75,16.75,0,.75,11.95,12.2)
        for k in range(54): u=-16+k*32/53; f.kotak('putih',u-.14,u+.14,0,.62,11.6,11.95)
        for c,w in ((-11.9,2.9),(-7.3,1.2),(-3.9,1.5),(3.9,1.5),(7.3,1.2),(11.9,2.9)): pass
        for c in (-10.6,-4.4,4.4,10.6): f.kotak('krawangm',c-2.4,c+2.4,0,.08,12.55,14.1); f.bingkai('emas',[(c+2.4,12.55),(c+2.4,14.1),(c-2.4,14.1),(c-2.4,12.55)],[(c+2.52,12.43),(c+2.52,14.22),(c-2.52,14.22),(c-2.52,12.43)],0,.16)
        for z0,z1,d in ((14.35,14.7,.35),(14.7,15.05,.65),(15.05,15.35,.95)): f.kotak('putih',-16-d,16+d,-.2,d,z0,z1)
        f.kotak('hijau',-17.15,17.15,-.2,1.15,15.35,15.6); f.kotak('limau',-17.35,17.35,-.2,1.35,15.6,16.0)
        for u in (-15.5,-13.9,0,13.9,15.5):      # tiang putih, kaki & mahkota emas
            p=f.P(u,1.35,0); f.kotak('hitamk',u-.75,u+.75,.55,2.15,0,.45); f.kotak('putih',u-.68,u+.68,.62,2.08,.45,2.5); f.kotak('putih',u-.76,u+.76,.54,2.16,2.5,2.68)
            f.q('emasu',u-.5,u+.5,.65,2.3,2.10,[(0,0),(1,0),(1,1),(0,1)])
            for sg in (-1,1): fs=Muka(b,*f.P(u+sg*.69,1.35,0)[:2],ang+sg*math.pi/2); fs.q('emasu',-.5,.5,.65,2.3,.02,[(0,0),(1,0),(1,1),(0,1)])
            bubut(b,'emas',*p[:2],[(.66,2.68),(.70,2.85),(.60,3.0),(.64,3.15),(.56,3.35),(.50,3.45)],24); bubut(b,'putih',*p[:2],[(.49,3.4),(.47,6),(.43,8.6)],24); bubut(b,'emas',*p[:2],[(.44,8.55),(.50,8.65),(.46,8.78),(.50,9.1),(.62,9.5),(.72,9.75)],24)
            for k in range(8): a=k*math.pi/4; x_,y_=p[0]+.56*math.cos(a),p[1]+.56*math.sin(a); cap(b,'emas',(x_,y_,8.85),(x_+.14*math.cos(a),y_+.14*math.sin(a),9.3),.10,.13,7)
            for s1 in (-1,1):
                for s2 in (-1,1): cap(b,'emas',(p[0]+s1*.55,p[1]+s2*.55-.07,9.6),(p[0]+s1*.55,p[1]+s2*.55+.07,9.6),.17,.17,10)
            f.kotak('emas',u-.78,u+.78,.57,2.13,9.75,9.92); f.kotak('limau',u-.62,u+.62,0,1.97,9.92,10.2); f.kotak('hijau',u-.66,u+.66,0,2.01,10.2,10.75); f.kotak('hijau',u-.66,u+.66,0,2.01,10.9,11.35); f.kotak('limau',u-.62,u+.62,0,1.97,10.7,11.0); f.kotak('putih',u-.85,u+.85,0,2.2,11.35,11.6); [f.kotak('putih',u+q-.09,u+q+.09,0,2.2,11.6,11.95) for q in (-.7,-.35,0,.35,.7)]; f.kotak('putih',u-.98,u+.98,0,2.35,11.95,12.2)
            f.kotak('hijau',u-.5,u+.5,.85,1.85,12.2,13.1); f.kotak('putih',u-.6,u+.6,.75,1.95,13.1,13.25); f.kotak('hijaub',u-.42,u+.42,.93,1.77,13.25,13.5); bubut(b,'emas',*p[:2],[(.20,13.5),(.34,13.75),(.36,13.95),(.22,14.15),(.09,14.3),(.14,14.45),(.05,14.6),(.02,15.0)],16)
    for s_ in (-1,1):
        f=Muka(b,cx,cy+s_*16,0 if s_<0 else math.pi); f.q('batuh',-T,T,0,5.1); f.kotak('hijau',-T,T,0,.22,5.1,6.0); f.q('limau3',-T,T,6.0,16); [f.kotak('hijau',-T,T,0,.1,z+.35,z+1.0) for z in (9.75,10.5)]; f.kotak('putih',-T,T,0,.75,11.95,12.2); f.kotak('putih',-T,T,0,.45,11.35,11.6); [f.kotak('putih',-T+k*.6-.14,-T+k*.6+.14,0,.62,11.6,11.95) for k in range(15)]
        f.kotak('krawangm',-2.3,2.3,0,.08,12.55,14.1); f.bingkai('emas',[(2.3,12.55),(2.3,14.1),(-2.3,14.1),(-2.3,12.55)],[(2.42,12.43),(2.42,14.22),(-2.42,14.22),(-2.42,12.43)],0,.16); [f.kotak(m,-T,T,-.2,d,z0,z1) for m,z0,z1,d in (('putih',14.35,14.7,.35),('putih',14.7,15.05,.65),('putih',15.05,15.35,.95),('hijau',15.35,15.6,1.15),('limau',15.6,16.0,1.35))]
    for c in (-7.325,7.325): pass
    b.box('batuh',cx-T+.02,cx+T-.02,cy-1.74,cy+1.74,0,6); [b.box('batuh',cx-T+.02,cx+T-.02,*sorted((cy+s_*12.9,cy+s_*15.98)),0,6) for s_ in (-1,1)]
    b.box('atapbeton',cx-T-.9,cx+T+.9,cy-16.9,cy+16.9,15.7,16.02); return b.build('gapura',True,('emas',))
gapura(30.5,-27); gapura(-68.5,-27)
