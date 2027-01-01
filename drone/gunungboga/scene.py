"""Drone POV Gunung Boga / Gunung Embun (Saing Boga), Paser. python scene.py still <nama,nama> <folder> [skala%] [spp]  |  python scene.py siaga - <folder> [skala%] [spp]
Material & pembangun mesh dari drone/scene.py; bentuk tanah dari medan.py (data ketinggian asli)."""
import os, sys, time
D1=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(D1); __file__=D0+'/scene.py'; ar=sys.argv
_s=open(D0+'/scene.py').read(); _s=_s[:_s.index('# ================= medan (peta asli)')].replace("lp.outputs['Ray Length'], 2300.)","lp.outputs['Ray Length'], 15000.)").replace("s.math('MULTIPLY', f, .50)","s.math('MULTIPLY', f, .80)").replace("(.80, .87, .96), (.60, .36, .32)","(.56, .66, .86), (.60, .36, .32)")
_s=_s.replace('exec(compile(open(HERE+"/hidup_aset.py").read(),"hidup_aset.py","exec"))','')      # aset kota (Rocky dkk.) tidak dipakai di sini
exec(compile(_s,D0+'/scene.py','exec'))
sys.path.insert(0,D1); import medan as md
from medan import tinggi, awan, xy, uv, derau, ss
from scipy.spatial import Delaunay, cKDTree
g5=np.random.default_rng(9); T0=time.time(); lap=lambda s:print(s,round(time.time()-T0,1),flush=True)
AZ,EL=[math.radians(float(v)) for v in os.environ.get('MTR','104,20').split(',')]; SUN=Vector((math.sin(AZ)*math.cos(EL),math.cos(AZ)*math.cos(EL),math.sin(EL)))
def nz(s,sk,det,a,z,vec=None,dim=None):
    n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; s.l(vec or s.n("ShaderNodeNewGeometry").outputs[0],n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
def timbul(s,b,h,k,d): bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=k; bp.inputs['Distance'].default_value=d; s.l(h,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal'])
# ================= material =================
def m_tanah():      # attr Col: r = tanah merah terbuka, g = hutan jauh, b = rumput pendek
    s=M('bumi'); b=s.n("ShaderNodeBsdfPrincipled"); x=s.n("ShaderNodeSeparateColor"); s.l(s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0],x.inputs[0])
    hal=nz(s,3.2,6,.35,.65); c=s.mixc(hal,(.045,.075,.018),(.115,.165,.040)); c=s.mixc(s.math('MULTIPLY',nz(s,.07,5,.45,.62),.6),c,(.085,.135,.030)); ru=s.mixc(nz(s,14,4,.32,.68),(.045,.085,.014),(.17,.22,.055)); c=s.mixc(x.outputs[2],c,ru)
    hu=s.mixc(nz(s,.055,8,.38,.62),(.010,.026,.010),(.036,.075,.020)); c=s.mixc(x.outputs[1],c,hu); tn=s.mixc(nz(s,2.6,7,.35,.65),(.20,.085,.040),(.40,.215,.115)); c=s.mixc(s.math('MULTIPLY',x.outputs[0],nz(s,.9,6,.25,.55)),c,tn)
    s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.15; timbul(s,b,s.math('ADD',hal,nz(s,22,4,.3,.7)),.7,.10); return s.finish(b.outputs[0])
def m_daun(nama,v=.38,sat=.80):
    s=M(nama); a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; r=s.n("ShaderNodeObjectInfo").outputs['Random']; h=s.n("ShaderNodeHueSaturation"); s.l(a,h.inputs['Color']); s.l(s.math('ADD',s.math('MULTIPLY',r,.05),.458),h.inputs['Hue']); s.l(s.math('ADD',s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',r,7.3)),.55),.72),h.inputs['Value']); h.inputs['Saturation'].default_value=sat
    b=s.n("ShaderNodeBsdfPrincipled"); s.l(h.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45; b.inputs['Specular IOR Level'].default_value=.35; t=s.n("ShaderNodeBsdfTranslucent"); s.l(s.mixc(1,h.outputs[0],(1.5,1.45,.55),'MULTIPLY'),t.inputs[0]); m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=v; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
def m_paving(nama,c1,c2,kusam=.55):      # paving blok cat, aus menurut pemakaian. UV = meter
    s=M(nama); b=s.n("ShaderNodeBsdfPrincipled"); u=s.n("ShaderNodeUVMap").outputs[0]; k=s.n("ShaderNodeTexBrick"); s.l(u,k.inputs['Vector']); k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=.21; k.inputs['Row Height'].default_value=.105; k.inputs['Mortar Size'].default_value=.006; k.inputs['Mortar Smooth'].default_value=.3; k.inputs['Color1'].default_value=(*c1,1); k.inputs['Color2'].default_value=(*c2,1); k.inputs['Mortar'].default_value=(.045,.048,.038,1)
    w=s.math('MULTIPLY',s.math('MULTIPLY',nz(s,.30,6,.44,.60),nz(s,9,5,.28,.60)),kusam); c=s.mixc(w,k.outputs[0],s.mixc(k.outputs[1],(.40,.385,.35),(.05,.05,.04))); c=s.mixc(s.math('MULTIPLY',nz(s,.9,6,.5,.8),.35),c,(.16,.12,.08)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.80; b.inputs['Specular IOR Level'].default_value=.22; timbul(s,b,s.math('SUBTRACT',nz(s,60,3,.2,.8),s.math('MULTIPLY',k.outputs[1],3)),.5,.006); return s.finish(b.outputs[0])
def m_jalan(nama,a,c,l):
    s=M(nama); b=s.n("ShaderNodeBsdfPrincipled"); k=s.mixc(nz(s,.35,7,.3,.7),a,c); k=s.mixc(s.math('MULTIPLY',nz(s,7,6,.45,.70),.45),k,l); s.l(k,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.85; timbul(s,b,s.math('ADD',nz(s,9,6,.25,.75),nz(s,45,3,.3,.7)),.6,.02); return s.finish(b.outputs[0])
def m_rabat():
    s=M('cor'); b=s.n("ShaderNodeBsdfPrincipled"); u=s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeUVMap").outputs[0],u.inputs[0]); sb=s.math('LESS_THAN',s.math('PINGPONG',u.outputs[1],2.5),.022); c=s.mixc(nz(s,.45,7,.3,.7),(.40,.37,.32),(.55,.52,.46)); c=s.mixc(s.math('MULTIPLY',nz(s,1.7,7,.50,.72),.55),c,(.33,.22,.14)); jejak=s.math('LESS_THAN',s.math('ABSOLUTE',s.math('SUBTRACT',s.math('ABSOLUTE',u.outputs[0]),.78)),.24); c=s.mixc(s.math('MULTIPLY',jejak,s.math('MULTIPLY',nz(s,.8,5,.3,.7),.35)),c,(.25,.22,.18)); c=s.mixc(sb,c,(.06,.05,.04)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.86; b.inputs['Specular IOR Level'].default_value=.25; timbul(s,b,s.math('SUBTRACT',s.math('ADD',nz(s,30,5,.25,.75),nz(s,110,3,.3,.7)),s.math('MULTIPLY',sb,4)),.45,.008); return s.finish(b.outputs[0])
def m_kain(nama,v=.3):
    s=M(nama); a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; b=s.n("ShaderNodeBsdfPrincipled"); s.l(a,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.5; t=s.n("ShaderNodeBsdfTranslucent"); s.l(a,t.inputs[0]); m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=v; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
MT.update(bumi=m_tanah(),sawit=m_daun('sawit',.30),hutan=m_daun('hutan',.25),rambat=m_daun('rambat',.38),ilalang=m_daun('ilalang',.45),phijau=m_paving('phijau',(.090,.165,.088),(.115,.20,.105),.62),pterang=m_paving('pterang',(.095,.30,.07),(.12,.34,.09),.75),pmerah=m_paving('pmerah',(.42,.085,.055),(.50,.12,.075),.45),pabu=m_paving('pabu',(.36,.25,.21),(.42,.32,.28),.7),
 cor=m_rabat(),kerikil=m_jalan('kerikil',(.27,.15,.085),(.42,.27,.17),(.50,.42,.34)),kain=m_kain('kain'),parasut=m_kain('parasut',.45),kayu=m_jalan('kayu',(.20,.125,.07),(.33,.22,.13),(.10,.06,.035)),putih=mat('putih',(.86,.87,.88),.4),krem=mat('krem',(.74,.66,.44),.65),seng=mat('seng',(.50,.53,.55),.35,metal=.6),sengm=mat('sengm',(.42,.07,.05),.45),toska=mat('toska',(.10,.42,.38),.45),hijautong=mat('hijautong',(.03,.17,.06),.45),kuningp=mat('kuningp',(.78,.50,.02),.5),perak=mat('perak',(.86,.88,.90),.45),kayutua=m_jalan('kayutua',(.17,.145,.12),(.32,.285,.24),(.09,.08,.07)),kuning=mat('kuning',(.80,.50,.05),.5),besi=mat('besi',(.10,.105,.11),.4,metal=.6),cata=mat('cata',(1,1,1),.55,vcol=True),hitam=mat('hitam',(.02,.02,.022),.6),sel=mat('sel',(.012,.02,.05),.15,spec=.8))
# ================= tanah =================
def kisi(nama,m,X,Y,Z,C=None,buang=None,halus=True):
    ny,nx=X.shape; i=np.arange(ny*nx).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    if buang is not None: F=F[~buang.ravel()[F].all(1)]
    pk=np.zeros(ny*nx,bool); pk[F]=1; no=np.cumsum(pk)-1; F=no[F]; V=np.stack([X,Y,Z],-1).reshape(-1,3)[pk]; me=bpy.data.meshes.new(nama); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f4').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'))
    if C is not None: me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([C.reshape(-1,3)[pk],np.ones((len(V),1))],1).astype('f4').ravel())
    me.materials.append(MT[m]); me.update(calc_edges=True); [me.shade_smooth() if halus else None]; o=bpy.data.objects.new(nama,me); COL.objects.link(o); return o
def warna(x,y,z):      # jenis tutupan lahan
    r=np.hypot(x,y); u,v=uv(x,y); lp=md.LB+(md.VP-md.LB)*ss(-md.UP-3,-md.UP,u); d=np.maximum(np.abs(v)-lp,np.maximum(u,-118-u)); q=md.JK.query(np.stack([x.ravel(),y.ravel()],1),distance_upper_bound=14)[0].reshape(x.shape); n=derau(x,y,11,4,2)
    tn=np.maximum((1-ss(1.2,4.8,d+n*1.3))*.95,(1-ss(md.LJ+.2,md.LJ+2.3,np.minimum(q,99)+n*.7))*.9); tn=np.maximum(tn,ss(.9,1.5,derau(x,y,120,4,4))*.6*(r<2600)); ru=np.maximum(1-ss(3,11,d+n*2.5),1-ss(md.LJ+1.5,md.LJ+5,np.minimum(q,99)+n)); hu=np.maximum(ss(1500,2600,r),0); return np.stack([tn,hu,ru],-1)
def cincin(nama,R,ds,lubang):
    a=np.arange(-R,R+ds*.5,ds); X,Y=np.meshgrid(a,a); Z=tinggi(X,Y); k=None
    if lubang: k=(np.abs(X)<lubang-ds)&(np.abs(Y)<lubang-ds); tp=(np.abs(X)<lubang+ds)&(np.abs(Y)<lubang+ds); Z=Z-tp*ds*.05
    if lubang==0: pass
    return kisi(nama,'bumi',X,Y,Z,warna(X,Y,Z),k)
cincin('tanah0',150,.6,0); cincin('tanah1',720,3.,150); cincin('tanah2',4400,20.,720); cincin('tanah3',60000,300.,4400); lap('tanah')
# ================= jalan & pelataran =================
def pita(m,P,Z,w0,w1,uvs=1.):      # pita mengikuti garis, menempel pada tinggi
    t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.stack([-t[:,1],t[:,0]],1); b=Batch(); L=P+n*w0; R=P+n*w1
    for i in range(len(P)-1): b.quad(m,(*R[i],Z[i]),(*R[i+1],Z[i+1]),(*L[i+1],Z[i+1]),(*L[i],Z[i]),[(w1,i),(w1,i+1),(w0,i+1),(w0,i)])
    return b.build(m+'_pita')
JL,JZ=md.JL,md.JZ; ia=int(md.JK.query((170,165))[1]); ib=int(md.JK.query((-7,-103))[1]); pita('kerikil',JL[:ia+1],JZ[:ia+1]+.02,md.LJ,-md.LJ); pita('cor',JL[ia:ib+1],JZ[ia:ib+1]+.05,md.LJ-.3,-md.LJ+.3); pita('kerikil',JL[ib:],JZ[ib:]+.02,md.LJ,-md.LJ)
b=Batch(); UP,VP,LB=md.UP,md.VP,md.LB
def ubin(m,u0,u1,v0,v1,dz=0.,n=None):
    n=n or max(1,int((u1-u0)/2))
    for i in range(n): a,c=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n; za,zc=md.zjalur(a)+dz,md.zjalur(c)+dz; b.quad(m,(*xy(a,v0),za),(*xy(a,v1),za),(*xy(c,v1),zc),(*xy(c,v0),zc),[(v0,a),(v1,a),(v1,c),(v0,c)])
ubin('phijau',-UP,0,-VP,VP,.05); ubin('pterang',-7.2,-.35,-3.4,VP-.35,.054); [ubin('pmerah',*q,.058) for q in ((-7.5,-7.2,-3.7,VP),(-.35,0,-VP,VP),(-7.2,-.35,-3.7,-3.4),(-UP,-.35,VP-.35,VP),(-UP,-.35,-VP,-VP+.3))]
ubin('phijau',-UP-16,-UP,-LB,LB,.05); ubin('pabu',-UP-46,-UP-16,-LB,LB,.05); ubin('cor',-118,-UP-46,-LB,LB,.05); [ubin('cor',-118 if 0 else -UP-46,-UP,s_*(LB+.06)-.06,s_*(LB+.06)+.06,.10) for s_ in (-1,1)]
def kayubulat(m,p,q,r=.05,n=8):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); a=d.orthogonal().normalized(); c=d.cross(a); V=[tuple(o+(a*math.cos(i*6.2832/n)+c*math.sin(i*6.2832/n))*r) for o in (p,q) for i in range(n)]; b.add(m,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))])
def zt(x,y): return float(tinggi(np.array([x]),np.array([y]))[0])
def tt(u,v): x,y=xy(u,v); return x,y,zt(x,y)
sud=math.atan2(md.AU[1],md.AU[0])      # arah u di dunia
# tong sampah hijau tutup kuning (kiri), tiang putih kembar (kanan), tiang bendera
for k in range(3): x,y,z=tt(-UP-2.2,-LB-1.3-k*.75); b.cyl('hijautong',x,y,.24,.27,z,z+.85,14); b.cyl('kuning',x,y,.29,.25,z+.85,z+.95,14)
for u_ in (-UP-8.5,-UP-9.3): x,y,z=tt(u_,LB+.9); b.cyl('putih',x,y,.05,.035,z,z+6.2,10)
bx,by,bz=tt(-UP+6,-VP-1.0); b.cyl('putih',bx,by,.045,.03,bz,bz+6.5,10); 
def bendera(x,y,z,a,L=1.5,H=1.,pola=((.72,.01,.02),(.88,.88,.88))):
    n=16; c,s=math.cos(a),math.sin(a)
    for j,k_ in enumerate(pola):
        h=H/len(pola)
        for i in range(n): P=[(x+c*L*i_/n-s*.10*math.sin(i_*.8)*i_/n,y+s*L*i_/n+c*.10*math.sin(i_*.8)*i_/n,z-j*h-dz-.10*(i_/n)**2) for i_,dz in ((i,0),(i+1,0),(i+1,h),(i,h))]; b.add('kain',P,[(0,1,2,3)],None,k_)
bendera(bx,by,bz+6.4,math.radians(215))
# lampu surya sepanjang jalur (tampak juga di video Juni 2025 & Desember 2026)
for u_ in (-UP-20,-UP-44,-UP-68): x,y,z=tt(u_,LB+1.0); b.cyl('besi',x,y,.06,.045,z,z+6.4,10); px,py=xy(u_,LB+.1); kayubulat('besi',(x,y,z+6.2),(px,py,z+6.5),.03); b.obox('hitam',*xy(u_,LB-.2),.25,.6,z+6.45,z+6.52,sud); qx,qy=xy(u_,LB+1.5); b.add('sel',[(*xy(u_-.35,LB+.5),z+6.9),(*xy(u_+.35,LB+.5),z+6.9),(*xy(u_+.35,LB+1.5),z+6.45),(*xy(u_-.35,LB+1.5),z+6.45)],[(0,1,2,3)])
# umbul-umbul pastel (tampak di video Juni & Juli 2026)
for i,(u_,k) in enumerate(((-UP-24,(.75,.35,.45)),(-UP-28,(.55,.78,.70)),(-UP-32,(.80,.45,.55)),(-UP-36,(.45,.70,.72)),(-UP-40,(.82,.76,.70)))):
    x,y,z=tt(u_,LB+.7); b.cyl('putih',x,y,.02,.015,z,z+3.9,6); n=12; V=[]
    for j in range(n+1): h=.5+3.3*j/n; w=.62*math.sin(math.pi*min(1,(j/n*.86+.14)))**.6; V+=[(x,y,z+h),(x+math.cos(sud+1.25)*w,y+math.sin(sud+1.25)*w,z+h+.05*math.sin(j))]
    b.add('kain',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)],None,k)
# kantong angin merah-putih di tepi pelataran (video April 2026)
x,y,z=tt(-UP+1.5,VP+.9); b.cyl('putih',x,y,.04,.03,z,z+5.2,8)
for i in range(5):
    r0,r1=.24-.028*i,.24-.028*(i+1); V=[(x-.06*(i+j)-.05,y+r*math.cos(t),z+5.0-.36*(i+j)+r*math.sin(t)*.35) for j,r in ((0,r0),(1,r1)) for t in (q*6.2832/12 for q in range(12))]; b.add('kain',V,[(q,(q+1)%12,12+(q+1)%12,12+q) for q in range(12)],None,(.75,.03,.03) if i%2==0 else (.85,.85,.83))
# pagar beton kuning-hitam di sisi lereng jalan (video Desember 2026)
def jalan(i): p=JL[i]; t=JL[i+6]-JL[i-6]; t=t/np.linalg.norm(t); return p,t,np.array([-t[1],t[0]]),JZ[i]
for i in range(606,690,2):
    p,t,n,z=jalan(i); q=p-n*(md.LJ+.35); a_=math.atan2(t[1],t[0]); [b.obox('kuningp' if (k+i//2)%2 else 'hitam',*q,.20,.20,z-.3 if k==0 else z+k*.21,z+(k+1)*.21,a_) for k in range(4)]; q2=q+t; b.obox('kuningp' if i//2%2 else 'hitam',*q2,1.8,.12,z+.50,z+.72,a_)
# gapura kayu "Selamat Datang di Negeri Atas Awan GUNUNG BOGA" (video Desember 2026; letak persis di jalan = taksiran)
IG=808; p,t,n,zg=jalan(IG); t=-t; n=-n      # arah menanjak = indeks mengecil
GP=lambda a_,b_,z_:(p[0]+t[0]*a_+n[0]*b_,p[1]+t[1]*a_+n[1]*b_,zg+z_)
def balok(a,c,r=.06): kayubulat('kayutua',GP(*a),GP(*c),r,4)
for s_ in (-.75,.75):
    A,B_,C_,D_=(s_,5.3,-.8),(s_,3.7,5.9),(s_,4.3,-.8),(s_,2.9,5.1); balok(A,B_,.085); balok(C_,D_,.07); L_0=lambda f,P,Q:tuple(P[i]+(Q[i]-P[i])*f for i in range(3))
    for k in range(9): balok(L_0(k/9,A,B_),L_0((k+1)/9,C_,D_),.04); balok(L_0((k+.5)/9,A,B_),L_0((k+.5)/9,C_,D_),.035)
    E_,F_=(s_,-3.9,5.0),(s_,-3.5,4.25); balok(B_,E_,.085); balok(D_,F_,.07)
    for k in range(8): balok(L_0(k/8,B_,E_),L_0((k+1)/8,D_,F_),.04); balok(L_0((k+1)/8,B_,E_),L_0((k+1)/8,D_,F_),.035)
for k in range(11): balok((-.75,5.3-1.6*k/10,-.8+6.7*k/10),(.75,5.3-1.6*k/10,-.8+6.7*k/10),.035)
for k in range(26): f=k/25; balok((-.85,3.7-7.6*f,5.97-.9*f),(.85,3.7-7.6*f,5.97-.9*f),.045)
GA,GB,GC=(-2.75,-.6),(-6.5,-.6),(-4.4,5.3)      # pondok segitiga di kanan: (b,z)
for s_ in (-1.25,1.25):
    for k in range(24):
        f0,f1=k/24,(k+.96)/24; q=lambda f,G:(G[0]+(GC[0]-G[0])*f,G[1]+(GC[1]-G[1])*f); a0,a1,c0,c1=q(f0,GA),q(f1,GA),q(f0,GB),q(f1,GB); g_=s_*1.03; b.add('kayutua',[GP(g_,*a0),GP(g_,*c0),GP(s_,*c1),GP(s_,*a1)],[(0,1,2,3)])
    balok((s_*1.08,*GA),(s_*1.08,*GC),.09); balok((s_*1.08,*GB),(s_*1.08,*GC),.09)
b.add('hitam',[GP(-1.31,-3.35,.9),GP(-1.31,-3.95,.9),GP(-1.31,-3.95,2.1),GP(-1.31,-3.35,2.1)],[(0,1,2,3)])
for G in (GA,GB):
    for k in range(20): f0,f1=k/20,(k+1.12)/20; o_=.03 if G is GA else -.03; b.add('kayutua',[GP(-1.45,G[0]+(GC[0]-G[0])*f0+o_*2,G[1]+(GC[1]-G[1])*f0),GP(1.45,G[0]+(GC[0]-G[0])*f0+o_*2,G[1]+(GC[1]-G[1])*f0),GP(1.45,G[0]+(GC[0]-G[0])*f1,G[1]+(GC[1]-G[1])*f1),GP(-1.45,G[0]+(GC[0]-G[0])*f1,G[1]+(GC[1]-G[1])*f1)],[(0,1,2,3)])
def huruf(isi,b_,z_,h):
    c=bpy.data.curves.new('huruf','FONT'); c.body=isi; c.size=h; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.03; f_='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; c.font=bpy.data.fonts.load(f_,check_existing=True) if os.path.exists(f_) else c.font; o=bpy.data.objects.new('huruf',c); COL.objects.link(o); c.materials.append(MT['perak']); o.location=GP(-.95,b_,z_); o.rotation_euler=(math.pi/2,0,math.atan2(t[1],t[0])-math.pi/2); return o
huruf('Selamat Datang',1.55,5.05,.42); huruf('di Negeri Atas Awan',.75,4.52,.46); huruf('GUNUNG BOGA',.15,3.98,.50)
for z_ in (4.80,4.27,3.73): balok((-.9,2.9,z_),(-.9,-1.9,z_),.022)
# pondok kayu beratap curam di lereng kanan (tampak juga di video September 2025 & Desember 2026)
x,y=xy(-UP-50,LB+9); z=zt(x,y); z0=z+.9
for dx in (-1.1,1.1):
    for dy in (-1.1,1.1): kayubulat('kayu',(x+dx,y+dy,z-1.2),(x+dx,y+dy,z0),.07)
b.box('kayu',x-1.25,x+1.25,y-1.25,y+1.25,z0,z0+.1); [b.box('kayu',x-1.1,x+1.1,y+s_*1.1-.04,y+s_*1.1+.04,z0+.1,z0+1.0) for s_ in (-1,1)]; b.add('kayu',[(x-1.5,y-1.5,z0+1.0),(x+1.5,y-1.5,z0+1.0),(x+1.5,y,z0+3.9),(x-1.5,y,z0+3.9),(x-1.5,y+1.5,z0+1.0),(x+1.5,y+1.5,z0+1.0)],[(0,1,2,3),(3,2,5,4)]); b.add('kayu',[(x-1.2,y-1.2,z0+1),(x-1.2,y+1.2,z0+1),(x-1.2,y,z0+3.6)],[(0,1,2)])
# bangunan di pangkal jalur: warung & Mushola Jabal Nur (papan kayu krem, atap seng landai)
def rumah(u,v,w,d,h,din,atp,ket=1.5,pel=True):
    x,y=xy(u,v); z=zt(x,y)-.1; c,s=math.cos(sud),math.sin(sud); P=lambda a_,b_,z_:(x+a_*c-b_*s,y+a_*s+b_*c,z_); b.obox('cor',x,y,w+.5,d+.5,z-1.5,z+.28,sud); b.obox(din,x,y,w,d,z+.28,z+h,sud)
    n=int(w/.18)
    for i in range(n): a_=-w/2+(i+.5)*w/n; [b.obox(din,*P(a_,s_*(d/2+.006),0)[:2],.012,.02,z+.3,z+h-.02,sud) for s_ in (-1,1)]
    o=.7; b.add(atp,[P(-w/2-o,-d/2-o,z+h-.12),P(w/2+o,-d/2-o,z+h-.12),P(w/2+o,0,z+h+ket),P(-w/2-o,0,z+h+ket),P(-w/2-o,d/2+o,z+h-.12),P(w/2+o,d/2+o,z+h-.12)],[(0,1,2,3),(3,2,5,4)]); [b.add(din,[P(s_*w/2,-d/2,z+h),P(s_*w/2,d/2,z+h),P(s_*w/2,0,z+h+ket-.12)],[(0,1,2)]) for s_ in (-1,1)]
    for i in range(int((w+2*o)/.25)): a_=-w/2-o+i*.25; [kayubulat(atp,P(a_,s_*(d/2+o),z+h-.10),P(a_,0,z+h+ket+.02),.022,4) for s_ in (-1,1)]
    for s_ in (-1,1): b.obox('kayu',*P(-w*.2,s_*(d/2+.02),0)[:2],.9,.05,z+.28,z+2.25,sud); [b.obox('kaca' if 'kaca' in MT else 'sel',*P(a_,s_*(d/2+.02),0)[:2],1.0,.05,z+1.15,z+2.05,sud) for a_ in (w*.12,w*.34)]
rumah(-UP-66,-LB-7.5,11,6,2.9,'krem','toska'); rumah(-UP-41,-LB-10.5,8,5,2.8,'krem','sengm'); rumah(-UP-52,-LB-6.5,5,4,2.8,'krem','seng',.5)
# tenda dome
def tenda(u,v,k,k2=None,R=1.15,H=1.25,a=None):
    x,y,z=tt(u,v); a=g5.random()*6.28 if a is None else a; n,m_=32,10; k2=k2 or tuple(c*.55 for c in k); V=[]; F=[]; W=[]
    for j in range(m_+1):
        f=j/m_*math.pi/2
        for i in range(n): t=i*6.2832/n; kk=(abs(math.cos(t))**7+abs(math.sin(t))**7)**(-1/7); r=R*math.cos(f)**.62*(kk*(1-.35*j/m_)+.35*j/m_); V.append((x+r*math.cos(t+a),y+r*math.sin(t+a),z+.02+H*math.sin(f)))
    for j in range(m_):
        for i in range(n): i2=(i+16)%32-16; w=k2 if (abs(i2)<4 or abs(abs(i2)-16)<4) and 0<j<8 else k; w=tuple(c*.6 for c in k) if i%8==4 or j==0 else w; w=(.03,.03,.035) if abs(i2+.5)<2 and j<5 else w; b.add('kain',[V[j*n+i],V[j*n+(i+1)%n],V[(j+1)*n+(i+1)%n],V[(j+1)*n+i]],[(0,1,2,3)],None,w)
TW=[((.75,.03,.05),(.80,.55,.50)),((.02,.13,.55),(.50,.55,.62)),((.85,.62,.03),(.20,.20,.22)),((.82,.20,.03),(.75,.70,.60)),((.05,.38,.10),(.65,.70,.50)),((.80,.08,.22),(.85,.60,.65)),((.10,.40,.50),(.80,.80,.75)),((.45,.45,.50),(.75,.35,.05))]
for i in range(15): tenda(-UP-1-i*1.9+g5.normal(0,.3),-LB-5.2-(i%2)*2.5+g5.normal(0,.3),*TW[(i*3)%8])
for u_,v_,i in ((-UP-3.5,LB+2.2,0),(-UP-10.5,LB+3.3,1),(-UP-15,LB+2.6,6),(-UP-20,LB+3.1,2),(-1.5,VP+2.4,4),(1.3,VP+.9,0)): tenda(u_,v_,*TW[i])
b.build('bangunan'); lap('bangunan')
import kamera as km
KUB=(-2462,230,360); _k=[km.kamera(t) for t in np.arange(0,km.TOT,.05)]; DKAM=cKDTree(np.array([k[1][:2] for k in _k if k[0]!='kabut' and k[0]!='penutup'])); KAMUV=[tuple(float(q) for q in uv(*k[1][:2])) for k in _k[::4] if k[1][2]<md.ZP+6]
# ================= tumbuhan =================
def sawit(seed):
    g=np.random.default_rng(seed); q=Batch(); H=g.uniform(4.2,6.5)
    for i in range(9): q.cyl('bark',0,0,.36-.06*(i%2),.33,H*i/9,H*(i+1)/9,9,cap=False)
    for k in range(38):
        a=k*2.39996; e=1.35-1.75*(k/37)**.9+g.normal(0,.06); L=g.uniform(3.9,5.0); n=22; p=np.array([.25*math.cos(a),.25*math.sin(a),H-.25*(k/37)]); kol=np.array(((.030,.095,.012),(.045,.125,.018),(.070,.160,.026))[g.integers(3)])*(1.25-.6*k/37); sd=np.array([-math.sin(a),math.cos(a),0])
        for j in range(1,n+1):
            v=j/n; t=e-1.45*v**1.4; d=np.array([math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)]); p2=p+d*L/n; w=sd*.05*(1-v*.8); q.add('sawit',[tuple(p-w),tuple(p+w),tuple(p2+w),tuple(p2-w)],[(0,1,2,3)],None,tuple(kol*1.3+np.array([.03,.03,0])))
            if v>.16:
                l=(.35+.75*math.sin(math.pi*min(1,v*.86+.1)))*g.uniform(.9,1.1)
                for s_ in (-1,1): o=sd*s_*.85+d*.5; o[2]+=g.normal(.0,.28)-.28; o/=np.linalg.norm(o); u_=d*.045; m_=p2+o*l*.55; z_=p2+o*l-np.array([0,0,l*.22]); q.add('sawit',[tuple(p2-u_),tuple(p2+u_),tuple(m_+u_),tuple(z_),tuple(m_-u_)],[(0,1,2,3,4)],None,tuple(kol*g.uniform(.75,1.3)))
            p=p2
    return q.build(f'sawit{seed}',False)
def rimba(seed,h,r,n,cols):      # pohon hutan: tajuk bergumpal
    g=np.random.default_rng(seed); q=Batch(); q.cyl('bark',0,0,.30,.16,0,h*.75,7); cl=[(*(g.normal(0,r*.46,2)),h*.78+g.normal(0,h*.10),r*g.uniform(.38,.62)) for _ in range(11)]
    for i in range(n):
        c=cl[i%11]; d=g.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2])if g.random()<.8 else d[2]; p=np.array(c[:3])+d*c[3]*g.uniform(.72,1.06)*np.array([1,1,.70]); nn=d+g.normal(0,.5,3); nn/=np.linalg.norm(nn); t=np.cross(nn,[.3,.2,1]); t/=np.linalg.norm(t); o=np.cross(nn,t); s_=g.uniform(.13,.27)*r/3; k=np.array(cols[g.integers(len(cols))])*g.uniform(.7,1.3)*(.45+.55*(d[2]*.5+.5)); q.add('hutan',[tuple(p-t*s_),tuple(p-o*s_*.55),tuple(p+t*s_),tuple(p+o*s_*.55)],[(0,1,2,3)],None,tuple(k))
    return q.build(f'rimba{seed}',False)
def rumpun(seed):      # tanaman rambat penutup lereng (kacangan berdaun tiga)
    g=np.random.default_rng(seed); q=Batch()
    for i in range(330):
        r=1.15*g.random()**.5; a=g.random()*6.28; h=.42*(1-(r/1.2)**2)+.10*g.random()+.10*math.sin(a*3+seed); c=np.array([r*math.cos(a),r*math.sin(a),h]); n=np.array([c[0]*.5,c[1]*.5,1])+g.normal(0,.42,3); n/=np.linalg.norm(n); k=np.array(((.050,.155,.022),(.075,.20,.028),(.105,.25,.036),(.035,.11,.018))[g.integers(4)])*g.uniform(.8,1.25); a0=g.random()*6.28; t=np.cross(n,[math.cos(a0),math.sin(a0),.1]); t/=np.linalg.norm(t); o=np.cross(n,t); s_=g.uniform(.075,.13)
        for f in (0,2.1,-2.1): d=t*math.cos(f)+o*math.sin(f); e=np.cross(n,d); q.add('rambat',[tuple(c),tuple(c+d*s_*.55-e*s_*.45),tuple(c+d*s_*1.25-n*s_*.2),tuple(c+d*s_*.55+e*s_*.45)],[(0,1,2,3)],None,tuple(k))
    return q.build(f'rumpun{seed}',False)
def ilalang(seed):
    g=np.random.default_rng(seed); q=Batch()
    for i in range(150): x,y=g.normal(0,.17,2); a=g.random()*6.28; L=g.uniform(.10,.36)*(1.7 if g.random()<.06 else 1); d=np.array([math.cos(a),math.sin(a)])*g.uniform(.1,.5)*L; w=np.array([-math.sin(a),math.cos(a)])*.0038; k=np.array((.13,.19,.045) if g.random()<.7 else (.34,.29,.12))*g.uniform(.7,1.2); q.add('ilalang',[(x-w[0],y-w[1],0),(x+w[0],y+w[1],0),(x+d[0]*.4+w[0],y+d[1]*.4+w[1],L*.65),(x+d[0],y+d[1],L),(x+d[0]*.4-w[0],y+d[1]*.4-w[1],L*.65)],[(0,1,2,3,4)],None,tuple(k))
    return q.build(f'ilalang{seed}',False)
def tebar(nama,src,P,skl,rot=None,tenggelam=0.):      # ribuan salinan lewat Geometry Nodes
    if len(P)==0: return
    c=bpy.data.collections.new('src_'+nama); [c.objects.link(o) for o in src]; me=bpy.data.meshes.new(nama); me.vertices.add(len(P)); me.vertices.foreach_set('co',(P-np.array([0,0,tenggelam])).astype('f4').ravel()); me.attributes.new('skl','FLOAT','POINT').data.foreach_set('value',np.asarray(skl,'f4')); me.attributes.new('putar','FLOAT_VECTOR','POINT').data.foreach_set('vector',(rot if rot is not None else np.stack([g5.normal(0,.05,len(P)),g5.normal(0,.05,len(P)),g5.random(len(P))*6.28],1)).astype('f4').ravel()); me.attributes.new('jn','INT','POINT').data.foreach_set('value',g5.integers(len(src),size=len(P)).astype('i4'))
    o=bpy.data.objects.new(nama,me); COL.objects.link(o); ng=bpy.data.node_groups.new('tebar_'+nama,'GeometryNodeTree'); ng.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=ng.nodes.new; l=ng.links.new; i=N('NodeGroupInput'); u=N('NodeGroupOutput'); p=N('GeometryNodeInstanceOnPoints'); ci=N('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value=c; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    def at(n_,t): a=N('GeometryNodeInputNamedAttribute'); a.data_type=t; a.inputs[0].default_value=n_; return a.outputs[0]
    e=N('FunctionNodeEulerToRotation'); l(at('putar','FLOAT_VECTOR'),e.inputs[0]); l(i.outputs[0],p.inputs['Points']); l(ci.outputs[0],p.inputs['Instance']); p.inputs['Pick Instance'].default_value=True; l(at('jn','INT'),p.inputs['Instance Index']); l(e.outputs[0],p.inputs['Rotation']); l(at('skl','FLOAT'),p.inputs['Scale']); l(p.outputs[0],u.inputs[0]); m=o.modifiers.new('g','NODES'); m.node_group=ng; m.show_viewport=False; print(nama,len(P)); return o
def titik(R,jarak,acak=.28,r0=0):      # kisi segitiga seperti barisan tanam
    a=np.arange(-R,R,jarak); X,Y=np.meshgrid(a,np.arange(-R,R,jarak*.866)); X=X+(np.arange(X.shape[0])%2)[:,None]*jarak/2; X=(X+g5.normal(0,acak,X.shape)).ravel(); Y=(Y+g5.normal(0,acak,Y.shape)).ravel(); r=np.hypot(X,Y); k=(r<R)&(r>=r0); return X[k],Y[k]
def saring(X,Y,f): Z=tinggi(X,Y); u,v=uv(X,Y); d=np.maximum(np.abs(v)-LB-(VP-LB)*ss(-UP-3,-UP,u),np.maximum(u,-118-u)); q=np.minimum(md.JK.query(np.stack([X,Y],1),distance_upper_bound=60)[0],60); k=f(X,Y,Z,u,v,d,q)&~((u>md.PK[0]-.4)&(u<md.PK[1]+.4)&(v>md.PK[2]-.4)&(v<md.PK[3]+.4))&(Z>awan(X,Y)-np.where(np.hypot(X,Y)<1000,140,48)); return np.stack([X,Y,Z],1)[k]
lereng=lambda u,v:(v>0)&(u>-150)|(u>-2)            # sisi barat laut & ujung: tanaman rambat
bersih=lambda X,Y:(derau(X,Y,120,4,4)<.95)&~(np.hypot(X-6,Y+74)<16)&~((X>4)&(X<75)&(np.abs(Y+72+.25*(X-6))<11))      # sekitar gapura terbuka, kena matahari
X,Y=titik(1500,8.6,.5); rmb=derau(X,Y,420,3,3)>.75
P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(d>8.5)&(q>5.5)&bersih(X,Y)&~rmb&~(lereng(u,v)&(np.hypot(X,Y)<190))&~((v<0)&(v>-16)&(u<-UP-46)&(u>-125))&~((v<0)&(v>-36)&(u<-84)&(u>-136))&~((np.hypot(X,Y)<330)&(DKAM.query(np.stack([X,Y],1))[0]<7.5)&(Z>md.ZP-60))); PKB=P; tebar('kebun',[sawit(k) for k in range(5)],P,g5.uniform(.8,1.2,len(P)))
RC=[(.022,.065,.014),(.035,.090,.018),(.055,.115,.022),(.075,.120,.028)]; RB=[rimba(20+k,g5.uniform(9,14),g5.uniform(2.6,3.9),3600,RC) for k in range(5)]
X,Y=titik(4300,7.5,1.8,300); rd=np.hypot(X+2462,Y-230); hut=(rd<900)|(np.hypot(X,Y)<1500)&(derau(X,Y,420,3,3)>.75)|(np.hypot(X,Y)>=1500); X,Y=X[hut],Y[hut]; P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(q>7)&(d>40)); tebar('hutan',RB,P,g5.uniform(.7,1.3,len(P))*(1+.55*(g5.random(len(P))<.07)),None,.5)
X,Y=titik(200,.92,.25); P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(d+derau(X,Y,9,3,1)*1.2>4.2)&(q>3.6)&lereng(u,v)); RP=[rumpun(k) for k in range(5)]; tebar('rambat',RP,P,g5.uniform(.7,1.3,len(P))*(1+.45*ss(.3,1.4,derau(P[:,0],P[:,1],17,3,4))),None,.12)
X,Y=titik(470,2.1,.6,188); P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(q>16)&(((v>0)&(u>-420))|(u>-2))); tebar('rambat2',RP,P,g5.uniform(1.7,2.8,len(P)),None,.2)
X,Y=titik(470,6.,2.2); P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(q>5)&(d>9)&lereng(u,v)&(derau(X,Y,40,3,1)>.15)); tebar('semak',RB,P,g5.uniform(.10,.30,len(P))*(1+.9*(g5.random(len(P))<.06)),None,.5)
X,Y=titik(130,.62,.3); P=saring(X,Y,lambda X,Y,Z,u,v,d,q:(d>.35)&(q>2.5)&((d+derau(X,Y,5,3,2)*2>1.6))&((d<9)|(q<8)|~lereng(u,v)&(d<40))); q=g5.integers(int(ib)-20,int(ib)+20) if 0 else None; n=26000; i=g5.integers(0,len(JL)-1,n); t=np.stack([-(JL[i+1]-JL[i])[:,1],(JL[i+1]-JL[i])[:,0]],1); o=(md.LJ+.15+g5.exponential(1.5,n))*np.where(g5.random(n)<.5,-1,1); Q=JL[i]+t*o[:,None]; P2=saring(Q[:,0],Q[:,1],lambda X,Y,Z,u,v,d,q:(d>.4)&(q>md.LJ+.1)); P=np.concatenate([P,P2]); tebar('ilalang',[ilalang(k) for k in range(5)],P,g5.uniform(.5,1.2,len(P))); lap('tumbuhan')
# ================= Terios =================
with bpy.data.libraries.load(D1+'/terios.blend') as (s_,d_): d_.objects=[n for n in s_.objects if n.startswith('terios_')]
TO={o.name:o for o in d_.objects}; TJ=json.load(open(D1+'/terios.json'))
def setel(nm,**k):
    for m in bpy.data.materials:
        if m.name.startswith(nm+'.') or m.name==nm:
            p=m.node_tree.nodes.get('Principled BSDF')
            for a_,v_ in k.items(): p.inputs[a_.replace('_',' ')].default_value=(*v_,1) if isinstance(v_,tuple) else v_
CAT=dict(merah=(.42,.008,.014),putih=(.82,.83,.84)); setel('body',Base_Color=CAT[os.environ.get('CAT','merah')],Metallic=.25,Roughness=.28,Coat_Weight=1.,Coat_Roughness=.03)
for n_ in ('GLASS','BLACK_GLASS'): setel(n_,Base_Color=(.008,.011,.014),Roughness=.03,Metallic=0.,Specular_IOR_Level=.9,Coat_Weight=1.,Alpha=1.)
for n_ in ('wire_1',): setel(n_,Base_Color=(.014,.014,.015),Roughness=.75,Metallic=0.)
for n_ in ('back','b_ack','rims_black','None','BLACK_PILAR','KARET','WIPER'): setel(n_,Base_Color=(.018,.019,.021),Roughness=.42,Metallic=0.)
setel('CHROME',Base_Color=(.8,.81,.83),Metallic=1.,Roughness=.12); setel('Color_002',Base_Color=(.40,.41,.43),Metallic=.9,Roughness=.28); setel('MIROR',Metallic=1.,Roughness=.03); setel('lazy_bulp',Emission_Color=(1.,.95,.86),Emission_Strength=9.); setel('red_stop',Base_Color=(.35,.004,.006),Roughness=.15,Coat_Weight=1.)
def terios(s_m,jalur=0.,arah=1):      # s_m = meter sepanjang jalan JL; menempel & miring mengikuti tanjakan
    i=int(s_m); f=s_m-i; p=JL[i]*(1-f)+JL[i+1]*f; t=(JL[min(i+6,len(JL)-1)]-JL[i-6])*arah; t/=np.linalg.norm(t); n=np.array([-t[1],t[0]]); z=(JZ[i]*(1-f)+JZ[i+1]*f)+.05; kem=(JZ[i+2]-JZ[i-2])/4*arah; M_=Matrix.Translation((p[0]+n[0]*jalur,p[1]+n[1]*jalur,z))@Matrix.Rotation(math.atan2(t[1],t[0]),4,'Z')@Matrix.Rotation(-math.atan(kem),4,'Y')
    for k,o in TO.items():
        if o.name not in COL.objects: COL.objects.link(o)
        o.matrix_world=M_ if 'body' in k else M_@Matrix.Translation(TJ['w'][int(k[-1])])@Matrix.Rotation(s_m*arah/TJ['r'],4,'Y')
    return M_
def teduh(i):      # berapa banyak tajuk sawit yang menutup matahari di titik jalan i
    d=np.array([SUN.x,SUN.y]); d/=np.linalg.norm(d); q=PKB[:,:2]-JL[i]; a_=q@d; l_=np.abs(q[:,0]*d[1]-q[:,1]*d[0]); h=JZ[i]+1+a_*math.tan(EL)-PKB[:,2]; return int(((a_>0)&(a_<120)&(l_<4.5)&(h>1)&(h<8.5)).sum())
TD_=np.array([teduh(i) if ia<i<ib else 99 for i in range(len(JL))]); TD_=np.convolve(TD_,np.ones(9)/9,'same'); S_T=float(os.environ.get('ST',np.argmin(TD_))); print('terios di',S_T,JL[int(S_T)],TD_[int(S_T)])
terios(S_T,.9)
# ================= paralayang =================
def paralayang(x,y,z,a,k1=(.80,.10,.03),k2=(.88,.88,.86)):
    q=Batch(); n,m_=44,12; V=[]; B_=9.6; prof=[]      # kanopi melengkung, sel menggembung, profil sayap
    for i in range(n+1):
        s=i/n*2-1; th=s*.98; c=2.75*(1-.72*abs(s)**2.6); gb=.05 if i%2 else 0.
        for j in range(2*m_): w=j/m_ if j<m_ else 2-j/m_; w=w**1.5 if w<1 else w; tb=.155*c*(1.9*(w**.5)*(1-w)+.02)*(1 if j<m_ else -.25); R=5.4+tb+gb*(1-w)*(1 if j<m_ else -1)+.0; V.append((c*(.35-w)+.1,R*math.sin(th)*B_/9.,R*math.cos(th)+1.6-.55*abs(s)**2))
    for i in range(n):
        for j in range(2*m_-1): w=(j if j<m_ else 2*m_-j)/m_; k=k1 if (abs(i-n/2+.5)<7 or abs(i-n/2+.5)>17) else k2; k=(.03,.05,.16) if w<.10 else k; q.add('parasut',[V[i*2*m_+j],V[(i+1)*2*m_+j],V[(i+1)*2*m_+j+1],V[i*2*m_+j+1]],[(0,1,2,3)],None,k)
    for i in range(2,n-1,4):
        for j in (3,8): p=Vector(V[i*2*m_+2*m_-1-j]); e=Vector((0,.24 if i>n/2 else -.24,.55)); d=(p-e).normalized(); a_=d.orthogonal().normalized()*.006; c_=d.cross(a_); q.add('hitam',[tuple(o+w) for o in (e,p) for w in (a_,c_,-a_,-c_)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    for s_,z0,z1,r in () and ((0,-.32,.22,.19),(0,.22,.34,.07)): q.cyl('hitam',-.08,0,r*1.1,r,z0,z1,14)      # badan duduk di harness
    HN=[(-.02,-.50,.16,.15),(-.10,-.47,.25,.21),(-.22,-.38,.27,.25),(-.33,-.18,.26,.24),(-.37,.05,.23,.20),(-.35,.25,.17,.13),(-.30,.33,.06,.05)]; nh=18; V2=[]      # harness: kantong punggung membulat + dudukan + tali bahu
    for x_,z_,ry,rx in HN: V2+=[(x_+rx*.9*math.cos(t),ry*math.sin(t),z_+.02*math.cos(t)) for t in (i*6.2832/nh for i in range(nh))]
    for i in range(len(HN)-1):
        for j in range(nh): q.add('kain',[V2[i*nh+j],V2[i*nh+(j+1)%nh],V2[(i+1)*nh+(j+1)%nh],V2[(i+1)*nh+j]],[(0,1,2,3)],None,(.05,.06,.08) if i in(0,3) else (.60,.07,.03))
    for s_ in (-1,1): q.add('hitam',[(-.16,s_*.13,.34),(-.16,s_*.19,.34),(.02,s_*.26,.56),(.02,s_*.22,.56)],[(0,1,2,3)])
    o=q.build('paralayang',True,('parasut',)); o.location=(x,y,z); o.rotation_euler=(0,0,a); return o
# ================= orang (pengunjung berbaju biasa dari orang.blend) =================
ORG={}
for f_ in ('orang','orang2'):
    with bpy.data.libraries.load(D0+f'/penajam/{f_}.blend') as (s_,d_): d_.objects=[n for n in s_.objects if n.startswith(('tamu','ngopi','jual','naik'))]
    ORG.update({o.name:o for o in d_.objects if o and o.type=='MESH'})
WG=[n for n in sorted(ORG) if not n.startswith('naik')]
def orang(u,v,hadap,i): x,y=xy(u,v); z=max(zt(x,y),float(md.zjalur(u))+.05 if (-UP<u<0 and abs(v)<VP) or abs(v)<LB else -9); return inst(ORG[WG[i%len(WG)]],(x,y,z),hadap,1)
ORANGG=[]; exec(compile(open(D0+'/penajam/gerak.py').read(),'gerak','exec'))
def pilot(induk):
    n=os.environ.get('PILOT','tamu1'); sd=json.loads(ORG[n]['sendi']); rg=hidup(n,-.10,0,-.30-sd['upperleg01.L'][2],math.pi/2,'diam'); ORANGG.clear()
    for b_,k_ in (('L',1),('R',-1)): _rot(rg,'upperleg01.'+b_,-1.38,0,.05*k_); _rot(rg,'lowerleg01.'+b_,.75+.12*k_); _capai(rg,sd,b_,(.08,.27*k_,.46))
    _rot(rg,'spine03',-.10); _rot(rg,'neck01',.08); bpy.context.view_layer.update(); puncak=max(v.co.z for v in ORG[n].data.vertices); pb=rg.pose.bones['head']; K=rg.matrix_world@pb.matrix@pb.bone.matrix_local.inverted()@Vector((sd['head'][0],sd['head'][1]-.005,puncak-.118)); rg.parent=induk
    H_=Batch(); n_,m=20,10; V=[]      # helm
    for i in range(m+1):
        f=i/m*1.75; V+=[(K.x+.140*math.sin(f)*math.cos(t),K.y+.122*math.sin(f)*math.sin(t),K.z+.138*math.cos(f)) for t in (j*6.2832/n_ for j in range(n_))]
    H_.add('putih',V,[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(m) for j in range(n_) if not(i>5 and (j<4 or j>15))]); o=H_.build('helm',True,('putih',)); o.parent=induk; return rg
px,py=xy(46,16); PL=paralayang(px,py,ZL:=md.ZP+7.5,sud-.25); PIL=pilot(PL)
lap('orang'); KBT=None
exec(compile(open(D1+'/ramai.py').read(),'ramai.py','exec'))
# ================= langit, matahari, kamera, render =================
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes.clear()
class L_(M):
    def __init__(s): s.m=w; s.t=w.node_tree
s=L_(); d=s.n("ShaderNodeTexCoord").outputs[0]; x=s.n("ShaderNodeSeparateXYZ"); s.l(d,x.inputs[0]); Z=s.math('MAXIMUM',x.outputs[2],0); dt=s.n("ShaderNodeVectorMath",operation='DOT_PRODUCT'); s.l(d,dt.inputs[0]); dt.inputs[1].default_value=SUN; C=s.math('MAXIMUM',dt.outputs['Value'],0)
def rmp(v,a,z_): r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(v,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z_; return r.outputs[0]
hz=s.math('ADD',s.math('MULTIPLY',dt.outputs['Value'],.5),.5); hor=s.mixc(s.math('POWER',hz,2.2),(.50,.62,.84),(1.0,.60,.30)); c=s.mixc(rmp(Z,0,.20),hor,(.27,.48,.82)); c=s.mixc(rmp(Z,.10,.75),c,(.055,.19,.52))
pr=s.n("ShaderNodeCombineXYZ"); dv=s.math('ADD',Z,.10); s.l(s.math('DIVIDE',x.outputs[0],dv),pr.inputs[0]); s.l(s.math('MULTIPLY',s.math('DIVIDE',x.outputs[1],dv),2.1),pr.inputs[1]); kp=s.math('MULTIPLY',nz(s,.75,9,.50,.78,pr.outputs[0]),rmp(Z,.015,.16)); c=s.mixc(s.math('MULTIPLY',kp,.72),c,s.mixc(s.math('POWER',hz,1.6),(.80,.84,.92),(1.25,.86,.60)))
gl=s.n("ShaderNodeEmission"); gw=s.math('ADD',s.math('MULTIPLY',s.math('POWER',C,2600),26.),s.math('ADD',s.math('MULTIPLY',s.math('POWER',C,160),.9),s.math('MULTIPLY',s.math('POWER',C,9),.16))); lp=s.n("ShaderNodeLightPath"); bg=s.n("ShaderNodeBackground"); s.l(c,bg.inputs[0]); s.l(s.math('SUBTRACT',float(os.environ.get('LGT','2.05')),s.math('MULTIPLY',lp.outputs['Is Camera Ray'],.80)),bg.inputs[1]); b2=s.n("ShaderNodeBackground"); b2.inputs[0].default_value=(1,.66,.34,1); s.l(s.math('MULTIPLY',gw,lp.outputs['Is Camera Ray']),b2.inputs[1]); ad=s.n("ShaderNodeAddShader"); s.l(bg.outputs[0],ad.inputs[0]); s.l(b2.outputs[0],ad.inputs[1]); s.l(ad.outputs[0],s.n("ShaderNodeOutputWorld").inputs[0])
sl=bpy.data.lights.new("sun",'SUN'); sl.angle=.012; sl.energy=float(os.environ.get('SE','11.5')); sl.color=(1,.74,.46); sun=bpy.data.objects.new("sun",sl); sun.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); COL.objects.link(sun)
cd=bpy.data.cameras.new("cam"); cd.clip_end=90000; cd.clip_start=.1; cd.sensor_width=36; cam=bpy.data.objects.new("cam",cd); COL.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; pct=float(ar[4]) if len(ar)>4 else 50; spp=int(ar[5]) if len(ar)>5 else 16
def ukur(pct,spp): sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100); sc.render.resolution_percentage=100; cy.samples=spp
ukur(pct,spp); cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH'); cy.max_bounces=5; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=3; cy.transparent_max_bounces=24; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.use_light_tree=False; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=512
import kabut; KBT=kabut.pasang(SUN,w) if os.environ.get('AWAN')!='0' else None
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','.80')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
KUB=(-2462,230,360)
def sudut():
    K={}; p=lambda u,v,h:(*xy(u,v),md.ZP+h); K['puncak']=(p(-UP-30,-15,17),(-900,20,205),22); K['pelataran']=(p(-UP-17,-3.5,5.2),p(6,9,-1.0),20)
    i=int(S_T); q=JL[i]; t=JL[i+10]-JL[i]; t/=np.linalg.norm(t); n=np.array([-t[1],t[0]]); c=q+t*9.+n*5.; K['terios']=((*c,JZ[i]+2.6),(*(q+t*.5),JZ[i]+.9),24); c=q-t*26+n*10; K['tanjak']=((*c,JZ[i]+13),(*(q+t*26),JZ[i]),22)
    g=JL[IG+15]; t=JL[IG]-g; t/=np.linalg.norm(t); n=np.array([-t[1],t[0]]); K['gapura']=((*(g+t*-1.5-n*.9),JZ[IG+15]+2.1),(*(g+t*15-n*.6),JZ[IG]+2.9),22); K['fajar']=((-62,2,258.5),(60,-28.6,263.),19); K['pangkal']=(p(-UP-66,.9,2.6),p(-UP-30,.6,1.5),20); K['warung']=(p(-UP-42,2.2,3.2),p(-UP-70,-7,1.6),21); K['dekat']=((px-6.5,py-1.4,ZL+.9),(px,py,ZL+.25),38); K['layang']=((px+18,py-4.5,ZL+3.6),(px-30,py+1.5,ZL+3.2),21); K['jauh']=((420,-60,330),(-900,80,190),22); return K
KAM=sudut()
def pasang_kamera(t):
    n,p,tg,l=km.kamera(t); gerakkan(t); cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=l; return n
def foto(daftar,fol):      # nama sudut atau detik video, mis. 9.5
    for nm in daftar:
        t0=time.time()
        if nm.replace('.','').isdigit(): pasang_kamera(float(nm)); nm=f'{float(nm):05.1f}'
        else: p,tg,l=KAM[nm]; gerakkan(30.); cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=l
        sc.render.filepath=f"{os.path.abspath(fol)}/{nm}.jpg"; bpy.ops.render.render(write_still=True); print('FOTO',nm,round(time.time()-t0,1),flush=True)
os.makedirs(ar[3],exist_ok=True); lap('siap')
if ar[1]=='still': foto(ar[2].split(','),ar[3])
elif ar[1]=='cek':      # jarak kamera ke benda terdekat tiap 0,1 detik
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get(); BV=[]
    for o in COL.objects:
        if o.type=='MESH' and len(o.data.polygons) and not o.parent and not o.name.startswith(('tanah','jauh','src','brg','kebun','hutan','rambat','semak','ilalang')) and len(o.data.polygons)<600000:
            V=[o.matrix_world@v.co for v in o.data.vertices]; BV.append((o.name,BVHTree.FromPolygons(V,[tuple(p.vertices) for p in o.data.polygons])))
    mn={}
    for t in np.arange(0,km.TOT,.1):
        n,p,_,_=km.kamera(float(t)); gerakkan(float(t)); c=[('tanah',p[2]-zt(p[0],p[1]))]; q=Vector(p); c+=[(k,r[3]) for k,bv in BV for r in (bv.find_nearest(q,6),) if r[3] is not None]
        c+=[('sawit',max(0,math.hypot(*(PKB[i,:2]-p[:2]))-(4.2 if p[2]-PKB[i,2]<9 else -99))) for i in np.where(np.hypot(*(PKB[:,:2]-p[:2]).T)<9)[0]]
        for rg in OG: l_=rg.location; d_=math.hypot(l_.x-p[0],l_.y-p[1]); dz_=max(0,p[2]-(l_.z+1.75)); c.append((rg.name,math.hypot(max(0,d_-.35),dz_)))
        for e,*_ in PGD: c.append(('motor',(e.matrix_world.translation-q).length-1))
        c.append(('terios',(next(iter(TO.values())).matrix_world.translation-q).length-2.2)); k=min(c,key=lambda a:a[1])
        if n not in mn or k[1]<mn[n][1]: mn[n]=(k[0],round(float(k[1]),2),round(float(t),1))
    [print('CEK',n,v,flush=True) for n,v in mn.items()]
elif ar[1]=='siaga':      # tulis nama sudut / 'py berkas' ke <folder>/minta.txt
    print('SIAGA',flush=True)
    while True:
        f_=ar[3]+'/minta.txt'
        if os.path.exists(f_):
            q_=open(f_).read().split(); os.remove(f_)
            if q_[:1]==['selesai']: break
            try:
                if q_[0]=='py': exec(compile(open(q_[1]).read(),q_[1],'exec'),globals()); q_=q_[2:]
                if q_: foto(q_,ar[3])
            except Exception as e_: import traceback; traceback.print_exc()
            print('BERES',flush=True)
        time.sleep(.4)
