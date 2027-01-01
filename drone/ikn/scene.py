"""Istana Garuda & Sumbu Kebangsaan, IKN (Blender bpy, Cycles CPU). Ukuran & sumber: SUMBER.md; denah: denah.py.
python drone/ikn/scene.py still <nama,nama> <folder> [skala%] [spp]      (KAMERA="nama=x,y,z,tx,ty,tz,lensa" menambah sudut)"""
import bpy, os, sys, math, time, numpy as np
from mathutils import Vector, Matrix
D=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(D); sys.path.insert(0,D); import denah; from denah import kurva
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; COL=sc.collection; G0=np.random.default_rng(7)
# pustaka kecil milik drone/scene.py (kelas M & Batch), tanpa adegannya
_s=open(D0+'/scene.py').read(); MT={}; KEL={}; TEX=D+'/tex/'
exec(_s[_s.index('class M:'):_s.index('def mat(name')]); exec(_s[_s.index('class Batch:'):_s.index('# ================= aset')])
def finish(s,sh,fog=True):      # udara pagi: kebiruan tipis hanya di kejauhan
    out=s.n("ShaderNodeOutputMaterial")
    if fog:
        lp=s.n("ShaderNodeLightPath"); f=s.math('SUBTRACT',1,s.math('EXPONENT',s.math('MULTIPLY',s.math('POWER',s.math('DIVIDE',lp.outputs['Ray Length'],5200.),1.3),-1))); f=s.math('MULTIPLY',s.math('MULTIPLY',f,.62),lp.outputs['Is Camera Ray'])
        em=s.n("ShaderNodeEmission"); em.inputs[0].default_value=(.62,.74,.90,1); em.inputs[1].default_value=.85; mx=s.n("ShaderNodeMixShader"); s.l(f,mx.inputs[0]); s.l(sh,mx.inputs[1]); s.l(em.outputs[0],mx.inputs[2]); sh=mx.outputs[0]
    s.l(sh,out.inputs[0]); return s.m
M.finish=finish
def noise(s,sk,det=3,a=.35,z=.65,vec=None):
    n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; s.l(vec or s.n("ShaderNodeNewGeometry").outputs[0],n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
def mat(name,col,rough=.5,metal=0,spec=.5,coat=0,vcol=False,var=.12,sk=.8,bump=0,bsk=40):
    s=M(name); b=s.n("ShaderNodeBsdfPrincipled"); c=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0] if vcol else None
    dasar=c or col; gelap=s.mixc(1,dasar,(1-var*2,)*3,'MULTIPLY'); s.l(s.mixc(noise(s,sk,5),dasar,gelap),b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat
    if bump: bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05; s.l(noise(s,bsk,3),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal'])
    return s.finish(b.outputs[0])
def kaca(name,col,rough=.05):
    s=M(name); b=s.n("ShaderNodeBsdfPrincipled"); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=1; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.03; return s.finish(b.outputs[0])
def air():
    s=M('air'); b=s.n("ShaderNodeBsdfPrincipled"); b.inputs['Base Color'].default_value=(.030,.060,.040,1); b.inputs['Roughness'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.8
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.05; s.l(noise(s,.9,4),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def tanah():      # denah buatan sendiri + helai rumput, butir aspal, dan sambungan halus
    s=M('tanah'); b=s.n("ShaderNodeBsdfPrincipled"); uv=s.n("ShaderNodeUVMap").outputs[0]
    def t(n,nc): i=s.n("ShaderNodeTexImage"); i.image=bpy.data.images.load(TEX+n); i.extension='EXTEND'; i.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; s.l(uv,i.inputs[0]); return i.outputs[0]
    x=s.n("ShaderNodeSeparateColor"); s.l(t('ikn_jenis.png',True),x.inputs[0]); a,r,l=x.outputs[:3]; c=t('ikn_denah.png',False)
    besar,sedang,halus=noise(s,.035,5),noise(s,.45,5),noise(s,7,3,.3,.7); v=s.math('ADD',s.math('ADD',s.math('MULTIPLY',besar,.35),s.math('MULTIPLY',sedang,.30)),s.math('MULTIPLY',halus,.35))
    rum=s.mixc(v,s.mixc(1,c,(.50,.56,.42),'MULTIPLY'),s.mixc(1,c,(1.45,1.32,1.05),'MULTIPLY')); ker=s.mixc(v,s.mixc(1,c,(.86,.86,.86),'MULTIPLY'),s.mixc(1,c,(1.06,1.06,1.05),'MULTIPLY')); s.l(s.mixc(r,ker,rum),b.inputs['Base Color'])
    s.l(s.math('SUBTRACT',.92,s.math('ADD',s.math('MULTIPLY',a,.38),s.math('MULTIPLY',l,.42))),b.inputs['Roughness'])
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.12; s.l(s.math('MULTIPLY',s.math('ADD',halus,sedang),r),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT.update(tanah=tanah(),hutan=mat('hutan',(.040,.075,.018),.95,var=.3,sk=.05,bump=.8,bsk=.5),air=air(),bilah=mat('bilah',(1,1,1),.48,.55,vcol=True,var=.22,sk=.35),rangka=mat('rangka',(.085,.040,.028),.55,.3,var=.15),atapg=mat('atapg',(.018,.045,.047),.6,.3,var=.2),
 putih=mat('putih',(.80,.80,.78),.42,var=.035,sk=.25),beton=mat('beton',(.55,.54,.51),.7,var=.10,bump=.15),gelap=mat('gelap',(.030,.034,.038),.4),atap=mat('atap',(.060,.085,.088),.38,.35,var=.10,sk=.2),batu=mat('batu',(.055,.058,.062),.45,var=.25),granit=mat('granit',(.20,.205,.21),.7,var=.35,sk=1.4,bump=.9,bsk=2.2),
 emas=mat('emas',(.72,.45,.10),.28,.9),merah=mat('merah',(.62,.012,.015),.7),kain=mat('kain',(.84,.84,.82),.7),logam=mat('logam',(.72,.73,.74),.25,.8),kayu=mat('kayu',(.15,.065,.032),.6,var=.2),bata=mat('bata',(.17,.055,.035),.6,var=.15),rumputatap=mat('rumputatap',(.050,.100,.018),.95,var=.25,sk=.5,bump=.6,bsk=6),surya=kaca('surya',(.010,.014,.030),.12),
 kacag=kaca('kacag',(.016,.040,.044)),kacab=kaca('kacab',(.030,.042,.048)),bark=mat('bark',(.20,.155,.11),.9,var=.25),leaf=None)
def daun():
    s=M('leaf'); a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; oi=s.n("ShaderNodeObjectInfo"); h=s.n("ShaderNodeHueSaturation"); s.l(a,h.inputs['Color']); s.l(s.math('ADD',s.math('MULTIPLY',oi.outputs['Random'],.05),.472),h.inputs['Hue']); s.l(s.math('ADD',s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',oi.outputs['Random'],7.3)),.55),.70),h.inputs['Value'])
    b=s.n("ShaderNodeBsdfPrincipled"); b.inputs['Roughness'].default_value=.55; s.l(h.outputs[0],b.inputs['Base Color']); t=s.n("ShaderNodeBsdfTranslucent"); s.l(h.outputs[0],t.inputs[0]); m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=.28; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
MT['leaf']=daun()
# ================= medan: data elevasi asli, diratakan di jalan & halaman =================
E_=np.load(D+'/elevasi.npz'); EA=E_['A'].astype(float); EO=E_['o']; EM=float(E_['mp']); AX,AY=.63723,.77068; DATAR=41.7      # 41,7 m dpl = rumput Plaza Seremoni
def blur(A,n):
    for _ in range(n): P=np.pad(A,1,'edge'); A=(P[:-2,1:-1]+P[2:,1:-1]+P[1:-1,:-2]+P[1:-1,2:]+4*P[1:-1,1:-1])/8
    return A
EB=blur(EA,6)
def elev(x,y):
    u=np.clip(EO[0]+(x*AY-y*AX)/EM,0,765.9); v=np.clip(EO[1]+(-x*AX-y*AY)/EM,0,765.9); i,j=u.astype(int),v.astype(int); p,q=u-i,v-j; return (EB[j,i]*(1-p)*(1-q)+EB[j,i+1]*p*(1-q)+EB[j+1,i]*(1-p)*q+EB[j+1,i+1]*p*q)-DATAR
SB=np.array([(-1100,5),(-985,5),(-955,3.5),(-860,-3),(-760,-7),(-700,-5),(-672,-.3),(-575,0),(-520,0),(-455,3),(-416,4),(-397,4),(-394,9.5),(-300,10),(-252,14),(-236,16),(-160,17),(-120,22),(-100,23),(-84,25),(-76,30),(-52,42),(-50,44),(-20,50),(0,56),(62,56),(90,48),(143,36),(175,29)],float)      # ketinggian sepanjang sumbu (y,z)
def hsumbu(y): return np.interp(y,SB[:,0],SB[:,1])
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def jalur_(P,x,y):      # jarak ke garis
    d=np.full(x.shape,1e9); P=P[::3] if len(P)>40 else P
    for a,b in zip(P[:-1],P[1:]):
        v=b-a; L=v@v
        if L<1e-9: continue
        t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1])/L,0,1); d=np.minimum(d,np.hypot(x-a[0]-t*v[0],y-a[1]-t*v[1]))
    return d
def tinggi(x,y):
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float)); ax=np.abs(x); z0=hsumbu(y)
    # bukit istana: puncak di tengah sabit, turun ke kaki sayap (z 24) lalu ke jalan lingkar
    r=np.hypot(ax/112,np.where(y>20,(y-20)/118,(20-y)/112)); bukit=29.5+26.5*(1-sm(.28,.98,r)); bukit=np.where(y>20,np.where(r>.98,29.5+5*sm(20,140,y),bukit+5*sm(20,140,y)*sm(.28,.98,r)),bukit)
    k=sm(-96,-70,y); dekat=z0*(1-k)+np.minimum(bukit,60)*k
    jalan=np.interp(y,[-340,-235,-100,0,143],[9.5,13,20,27,35]); dekat=np.where(ax>90,dekat*(1-sm(96,110,ax))+jalan*sm(96,110,ax),dekat)
    t=np.where(y<-395,sm(62 if False else 90,210,ax)*sm(-1060,-1000,y)*0,0)
    far=elev(x,y); w=sm(128,215,np.where(y>-395,np.maximum(ax,np.where(y>25,np.hypot(x,y-25),ax)),0)); z=dekat*(1-w)+far*w
    w2=np.where(y<=-395,sm(330,460,ax),0); w2=np.maximum(w2,sm(1060,1180,-y)); z=z*(1-w2)+far*w2
    return z
def grid(name,xs,ys,mt,f,uv=None,smooth=True):
    X,Y=np.meshgrid(xs,ys); Z=f(X,Y); n,m=X.shape; V=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange(n*m).reshape(n,m); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); return jala(name,V,F,mt,uv(V) if uv else None,smooth=smooth)
def jala(name,V,F,mt,UV=None,C=None,smooth=False):      # jala cepat dari larik numpy (segi empat)
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,'f').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype('i').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i')); me.update(calc_edges=True)
    if UV is not None: me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.asarray(UV,'f')[F.ravel()].ravel())
    if C is not None: c=np.ones((len(V),4),'f'); c[:,:3]=C; me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',c.ravel())
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    me.materials.append(MT[mt]); o=bpy.data.objects.new(name,me); COL.objects.link(o); return o
LX,LY=denah.X1-denah.X0,denah.Y1-denah.Y0
def lubang(x,y):      # tanah diturunkan di bawah kolam
    z=tinggi(x,y); 
    for P,zk in KOL: 
        from_=poli(P,x,y); z=np.where(from_,np.minimum(z,zk-.8),z)
    return z
def poli(P,x,y):
    c=np.zeros(x.shape,bool); n=len(P)
    for i in range(n):
        (x1,y1),(x2,y2)=P[i],P[i-1]; 
        if y1!=y2: c^=((y1>y)!=(y2>y))&(x<(x2-x1)*(y-y1)/(y2-y1)+x1)
    return c
KOL=[(P,float(np.min(tinggi(P[:,0],P[:,1])))-.35) for P in denah.KOLAM]
grid('dekat',np.arange(denah.X0,denah.X1+.1,2.),np.arange(denah.Y0,denah.Y1+.1,2.),'tanah',lubang,lambda V:np.stack([(V[:,0]-denah.X0)/LX,(V[:,1]-denah.Y0)/LY],1))
def jauh(x,y): z=tinggi(x,y); d=(x>denah.X0+8)&(x<denah.X1-8)&(y>denah.Y0+8)&(y<denah.Y1-8); return np.where(d,-60,z-.25)
grid('jauh',np.arange(-3600,3601,24.),np.arange(-3200,3601,24.),'hutan',jauh)
B=Batch()
for P,zk in KOL: B.add('air',[(float(a),float(b),zk) for a,b in P],[tuple(range(len(P)))[::1]])
B.build('kolam'); B=Batch()
# ================= selubung Garuda: bilah tegak bersambung mengikuti penampang =================
BK=kurva([(0,57),(14,56.5),(28,52.5),(50,40),(68,20),(80,-3),(88.5,-30)],30); FR=kurva([(0,-4),(5,-1),(9,8),(16,14.5),(30,17.5),(45,10),(60,-7),(73,-22),(83,-33)],26)
def arc(P,u):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return np.stack([np.interp(u*s[-1],s,P[:,i]) for i in(0,1)],-1)
PJ=float(np.sum(np.linalg.norm(np.diff(BK,axis=0),axis=1)))
def puncak(ax):      # garis puncak dari foto depan: kepala 85, pinggang 80, lalu empat pucuk bulu 100 / 99 / 89 / 79
    a=np.interp(ax,[0,2,5,10,18,30,40,47,53,58,62,65,67,68.6],[85.5,84.6,83.2,82,80.6,79.8,79.9,81.2,83.2,86.0,89.2,93.2,97.2,100.5])
    b=np.interp(ax,[68.6,71,73.5,75.5,77.0,77.8],[86,87.8,90.6,94,97.2,99.5]); c=np.interp(ax,[77.8,81,84,86.6],[82,83.6,86,89.5]); d=np.interp(ax,[86.6,88.6],[77.5,79.0]); return np.where(ax<=68.6,a,np.where(ax<=77.8,b,np.where(ax<=86.6,c,d)))
def penampang(u,N=72):      # u 0..1 dari tengah ke ujung sayap; balikan titik lingkar: belakang bawah -> puncak -> depan bawah
    b,f=arc(BK,u),arc(FR,u); ax=b[0]; top=float(puncak(ax)); w=sm(.38,.72,u)      # w: 0 badan tebal, 1 sayap pipih
    zb=float(np.interp(u,[0,.3,.5,.7,1],[50.5,50,45,35,23.5])); zf=float(np.interp(u,[0,.12,.34,.5,.7,1],[64,62,54,45,35,23.5]))
    A=np.array([(0,0),(-.035,.16),(-.075,.34),(-.070,.50),(-.01,.66),(.10,.80),(.24,.895),(.42,.955),(.62,.99),(.80,1.),(.93,.985),(1.0,.93),(1.02,.82),(1.0,.55),(1.0,0)]); C=np.array([(0,0),(-.03,.12),(-.05,.30),(-.05,.46),(-.03,.60),(-.01,.72),(.02,.84),(.05,.94),(.09,1.),(.60,.97),(.95,.93),(1.0,.84),(1.0,.66),(1.0,.40),(1.0,0)])
    Q=A*(1-w)+C*w; q=kurva(Q,8); s=np.r_[0,np.cumsum(np.hypot(np.diff(q[:,0])*np.hypot(*(f-b)),np.diff(q[:,1])*(top-zb)))]; t=np.linspace(0,1,N)*s[-1]; c=np.interp(t,s,q[:,0]); v=np.interp(t,s,q[:,1]); iz=np.argmax(v)
    z=np.where(np.arange(N)<=iz,zb+(top-zb)*v,zf+(top-zf)*v); P=np.zeros((N,3)); P[:,0]=b[0]+(f[0]-b[0])*c; P[:,1]=b[1]+(f[1]-b[1])*c; P[:,2]=z; return P
def garuda():
    V=[];F=[];C=[]; nv=0; nb=int(PJ/1.22); U=(np.arange(nb)+.5)/nb; g=G0; L=[penampang(u) for u in U]; nk=0
    for sgn in(1,-1):
        for i,u in enumerate(U):
            P=L[i].copy(); a,b_=L[max(i-1,0)],L[min(i+1,nb-1)]; T=b_-a; T[:,2]=0; T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; S=np.gradient(P,axis=0); S/=np.linalg.norm(S,axis=1)[:,None]+1e-9; Nn=np.cross(S,T); Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9
            if Nn[3]@np.array([P[3,0],max(P[3,1],1),0.])<0: Nn=-Nn
            s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; pot=4.7; n=max(3,int(s[-1]/pot)); off=g.random()*.25; ka=.45+.55*sm(.35,.6,u)
            for k in range(n):      # tiap bilah terdiri dari potongan +-4 m, bertumpuk seperti bulu
                zt_=np.interp((k+.5)*s[-1]/n,s,P[:,2]); hi=P[:,2].max(); dpn=(k+.5)*s[-1]/n>s[int(np.argmax(P[:,2]))]
                cm=np.interp((k+.5)*s[-1]/n,s,np.hypot(P[:,0]-P[0,0],P[:,1]-P[0,1]))/max(1e-6,math.hypot(P[-1,0]-P[0,0],P[-1,1]-P[0,1]))
                if u>.50 and .065<cm<.93 and zt_>hi-12: continue
                s0,s1=(k+off*(k>0))*s[-1]/n,(k+1+.10+off*(k<n-1))*s[-1]/n; t=np.linspace(s0,min(s1,s[-1]),5); W=lambda A_:np.stack([np.interp(t,s,A_[:,j]) for j in range(3)],1); p,tt,nn=W(P),W(T),W(Nn)
                gel=(.05 if dpn else .17)*math.sin(u*46+k*1.35); o=(.30+ka*(gel+g.uniform(-.05,.05)))+np.linspace(0,(.10 if dpn else .30)*ka,5); w_=.17-.035*sm(.4,.6,u); dd=.50
                Z=np.stack([p+nn*(o-dd)[:,None]-tt*w_*.5,p+nn*o[:,None]-tt*w_,p+nn*o[:,None]+tt*w_,p+nn*(o-dd)[:,None]+tt*w_*.5],1)
                if sgn<0: Z=Z.copy(); Z[...,0]*=-1
                zt=p[2]; atas=max(0,nn[2][2]); hij=np.clip(.30+.62*(1-sm(.18,.62,u))+.30*atas+g.normal(0,.10)-.28*sm(.55,.95,u),0,1); gt=np.array((.075,.062,.066)); pt=np.array((.120,.235,.205)); w0=(gt*(1-hij)+pt*hij)*g.uniform(.78,1.24)
                V.append(Z.reshape(-1,3)); C.append(np.repeat(w0[None],20,0))
                for q in range(4):
                    for e in range(4): F.append((nv+q*4+e,nv+q*4+(e+1)%4,nv+q*4+4+(e+1)%4,nv+q*4+4+e))
                F.append((nv,nv+1,nv+2,nv+3)); F.append((nv+19,nv+18,nv+17,nv+16)); nv+=20; nk+=1
    jala('bilah',np.concatenate(V),np.array(F),'bilah',C=np.concatenate(C)); print('bilah',2*nb,'baris;',nk,'potongan; tinggi',round(max(v[:,2].max() for v in V)-min(v[:,2].min() for v in V),1),'bentang',round(2*max(v[:,0].max() for v in V),1),flush=True)
    # kulit dalam gelap (atap & dinding badan) hanya di badan tengah; sayap tembus pandang dengan rangka baja
    Us=np.linspace(0,.47,40); R=np.stack([penampang(u,40) for u in Us]); pus=R.mean(1,keepdims=True); R=R+(pus-R)*np.array([0,.075,.05]); 
    for sgn in(1,-1):
        v=R.copy(); v[...,0]*=sgn; I=np.arange(1600).reshape(40,40); f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1); ip=int(40*.60); jala('kulit',v.reshape(-1,3),f[:,:ip].reshape(-1,4),'atapg',smooth=True); jala('kacadepan',v.reshape(-1,3),f[:,ip:].reshape(-1,4),'kacag',smooth=True)
    fr=Batch(); 
    def bat(a,b,r): a,b=np.array(a),np.array(b); d=b-a; L_=np.linalg.norm(d); d=d/max(L_,1e-6); h=np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.array([1.,0,0]); h/=np.linalg.norm(h); k=np.cross(d,h); c=[h*r+k*r,-h*r+k*r,-h*r-k*r,h*r-k*r]; fr.add('rangka',[tuple(a+q) for q in c]+[tuple(b+q) for q in c],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)])
    def dua(u,z):      # titik dinding luar & dalam sayap pada ketinggian z
        P=penampang(u); m=int(np.argmax(P[:,2])); o=[np.interp(z,P[:m+1,2],P[:m+1,j]) for j in(0,1)]; i=[np.interp(z,P[m:,2][::-1],P[m:,j][::-1]) for j in(0,1)]; c=(np.array(o)+np.array(i))/2; return [tuple(c+(np.array(q)-c)*.86)+(z,) for q in(o,i)]
    US=np.linspace(.44,.992,16)
    for sgn in(1,-1):
        fl=lambda p:(p[0]*sgn,p[1],p[2]); pre=None
        for u in US:
            top=float(puncak(arc(BK,u)[0])); z0=float(np.interp(u,[0,.3,.5,.7,1],[50.5,50,45,35,23.5])); zs=np.arange(26.5,z0+.80*(top-z0),4.6); now={}
            for z in zs:
                if z<z0-1: continue
                a,b=dua(u,z); now[round(float(z),1)]=(a,b); bat(fl(a),fl(b),.13)
            ks=sorted(now)
            for p,q in zip(ks[:-1],ks[1:]): bat(fl(now[p][0]),fl(now[q][0]),.20); bat(fl(now[p][1]),fl(now[q][1]),.20); bat(fl(now[p][0]),fl(now[q][1]),.08)
            if ks: [bat(fl(now[ks[0]][e][:2]+(z0-2,)),fl(now[ks[0]][e]),.24) for e in(0,1)]
            if pre: [bat(fl(pre[k][e]),fl(now[k][e]),.11) for k in now if k in pre for e in(0,1)]; 
            pre=now
    fr.build('rangka')
_n=len(COL.objects); garuda()
for o_ in list(COL.objects)[_n:]: o_.location.z=6
# ================= badan kantor, balkon bundar & dinding teras depan =================
def busur(r0,r1,a0,a1,cx,cy,n=48): return [(cx+r0*math.cos(a),cy+r1*math.sin(a)) for a in np.linspace(math.radians(a0),math.radians(a1),n)]
def dinding(m,P,z0,z1,t=None,atas=None):      # dinding mengikuti garis; z0/z1 boleh fungsi
    f0=z0 if callable(z0) else (lambda p:z0); f1=z1 if callable(z1) else (lambda p:z1)
    for p,q in zip(P[:-1],P[1:]): B.quad(m,(*p,f0(p)),(*q,f0(q)),(*q,f1(q)),(*p,f1(p)))
    if t:
        N=[]; 
        for i,p in enumerate(P): a,b=np.array(P[max(i-1,0)]),np.array(P[min(i+1,len(P)-1)]); d=(b-a)/np.linalg.norm(b-a); N.append((p[0]-d[1]*t,p[1]+d[0]*t))
        for (p,q,a,b) in zip(P[:-1],P[1:],N[:-1],N[1:]): B.quad(atas or m,(*p,f1(p)),(*q,f1(q)),(*b,f1(q)),(*a,f1(p))); B.quad(m,(*b,f0(q)),(*a,f0(p)),(*a,f1(p)),(*b,f1(q)))
def pelat(m,P,z0,z1,sisi=None): B.add(m,[(*p,z1) for p in P],[tuple(range(len(P)))]); dinding(sisi or m,list(P)+[P[0]],z0,z1); B.add(sisi or m,[(*p,z0) for p in P],[tuple(range(len(P)))[::-1]])
ZB=58.5
pelat('putih',[(-29,16)]+busur(17,17,180,360,0,3.5)+[(29,16),(29,20),(-29,20)],ZB-.7,ZB)      # pelat balkon
pelat('kacag',busur(13.5,13.5,178,362,0,3.5)+[(13.5,16),(-13.5,16)],ZB-4.6,ZB-.7)
for a in np.linspace(182,358,58): x,y=14.1*math.cos(math.radians(a)),3.5+14.1*math.sin(math.radians(a)); B.obox('putih',x,y,.16,.55,ZB-4.6,ZB-.7,math.radians(a+90))
dinding('rumputatap',busur(15.6,15.6,180,360,0,3.5),ZB,ZB+.7,.9)
pelat('putih',busur(24,24,180,360,0,0)+[(26,3),(-26,3)],ZB-12,ZB-4.6)      # teras bawah berdinding putih
dinding('rumputatap',busur(22.6,22.6,182,358,0,0),ZB-4.6,ZB-3.8,1.6)
for a in np.arange(200,345,15): x,y=23.2*math.cos(math.radians(a)),23.2*math.sin(math.radians(a)); TANAMAN=None
pelat('beton',[(-12,-50),(12,-50),(17,-30)]+busur(17.5,13,345,195,0,-25,20)+[(-17,-30)],30,38.3)
for s in(-1,1):      # dua dinding miring berumput di kiri-kanan, menyempit ke bawah
    P=[(s*27.5,14),(s*25,0),(s*19,-27),(s*12.5,-51)]; z=lambda p:float(np.interp(p[1],[-51,-27,0,14],[38.8,46.5,56.5,ZB])); Q=[(x+s*3.2,y) for x,y in P]
    for p,q,a,b in zip(P[:-1],P[1:],Q[:-1],Q[1:]): B.quad('rumputatap',(*p,z(p)),(*q,z(q)),(*b,z(q)),(*a,z(p))); B.quad('putih',(*p,28),(*q,28),(*q,z(q)+.35),(*p,z(p)+.35)); B.quad('putih',(*a,24),(*b,24),(*b,z(q)+.35),(*a,z(p)+.35))
    B.quad('putih',(*P[-1],28),(*Q[-1],28),(*Q[-1],39),(*P[-1],39))
B.box('kacag',-27,27,22,40,49,ZB+6); [B.box('putih',-29,29,15.8,21,z-.25,z) for z in(ZB,)]
B.build('balkon').location.z=6; B=Batch()
# ================= gerbang kipas di atas jalan lingkar + jembatan hijau =================
ZK=28.0
def kipas(y): return float(np.interp(y,[-116,-92],[13.2,23.0]))
lis=np.linspace(-1,1,9+8+1); 
for y0,y1 in((-116,-110.5),(-95.5,-92)): pelat('putih',[(-kipas(y0),y0),(kipas(y0),y0),(kipas(y1),y1+.0),(0,y1+1.4 if y1>-100 else y1),(-kipas(y1),y1)],ZK-1.1,ZK)
for k in range(9): c=-1+k*.25; w_=.072; a,b=max(-1,c-w_),min(1,c+w_); pelat('putih',[(a*kipas(-110.5),-110.5),(b*kipas(-110.5),-110.5),(b*kipas(-95.5),-95.5),(a*kipas(-95.5),-95.5)],ZK-1.1,ZK)
for s in(-1,1):
    for y in(-113.5,-94.5): x=s*(kipas(y)-1.3); B.cyl('putih',x,y,.55,.55,15,ZK-1,20)
pelat('rumputatap',[(-10.5,-126),(10.5,-126),(13,-116),(-13,-116)],ZK-2.2,ZK-.6,'putih'); pelat('rumputatap',[(-9.5,-153),(9.5,-153),(9.5,-126),(-9.5,-126)],14,25,'putih')
B.build('kipas'); B=Batch()
# ================= Istana Negara =================
ZL,ZA=15.,24.      # lantai & atap serambi
def sayapn(s):
    lu=[(s*x,y) for x,y in kurva([(21,-148),(33,-155),(44,-170),(52,-190),(57,-228)],10)]; da=[(s*x,y) for x,y in kurva([(47,-228),(43,-214),(33,-203),(20,-197)],10)]; P=lu+da; P=P if s>0 else P[::-1]
    pelat('putih',P,14,27.5); c=np.mean(P,0); P2=[tuple(c+(np.array(p)-c)*.965) for p in P]; B.add('atap',[(*p,27.62) for p in P2],[tuple(range(len(P2)))]); dinding('putih',P+[P[0]],27.5,28.5,.6)
    # jendela gelap tegak di sisi luar
    for p,q in zip(lu[:-1],lu[1:]):
        p,q=np.array(p),np.array(q); n=max(1,int(np.linalg.norm(q-p)/2.1)); d=(q-p)/np.linalg.norm(q-p); nn=np.array([d[1],-d[0]])*(-1 if s>0 else 1); nn=-nn if nn@(p-c)<0 else nn
        for i in range(n): m=p+(q-p)*(i+.5)/n+nn*.05; B.obox('kacab',*m,1.15,.16,16.2,25.6,math.atan2(d[1],d[0])); B.obox('putih',*(m+nn*.45+d*.95),.42,1.0,14,27.5,math.atan2(d[1],d[0]))
    # sirip putih berundak di busur dalam, makin tinggi ke tengah
    L=np.array(kurva([(50,-231),(45,-214),(34.5,-202),(20,-195.5)],30)); sg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; n=19
    for i in range(n):
        u=(i+.5)/n; x,y=[float(np.interp(u*sg[-1],sg,L[:,j])) for j in(0,1)]; xa,ya=[float(np.interp(min(1,u+.02)*sg[-1],sg,L[:,j])) for j in(0,1)]; a=math.atan2(ya-y,xa-x); h=27.0+8.0*u**.75; B.obox('putih',s*x,y,2.35,.5,ZA-.5,h-.9,a if s>0 else math.pi-a); B.obox('putih',s*x,y-.2,.8,1.3,ZA-.5,h,a if s>0 else math.pi-a)
    B.box('putih',*sorted((s*20.2,s*21.2)),-197,-148,14,33.5)
    B.box('putih',*sorted((s*57,s*69)),-229,-200,14,20.5); B.box('beton',*sorted((s*58,s*68)),-228,-201,20.5,20.6)
[sayapn(s) for s in(-1,1)]
FAS=kurva([(-62,-250.5),(-40,-243),(-20,-238),(0,-236.5),(20,-238),(40,-243),(62,-250.5)],12); BEL=[(60,-229),(47,-228)]+[tuple(p) for p in kurva([(43,-214),(33,-203),(20,-197),(0,-196)],8)]; BEL=BEL+[(-x,y) for x,y in BEL[::-1][1:]]
ATP=[tuple(p) for p in FAS]+BEL; pelat('putih',ATP,ZA-1.5,ZA); c=np.array([0,-225.]); B.add('rumputatap',[(*(c+(np.array(p)-c)*.965),ZA+.05) for p in ATP],[tuple(range(len(ATP)))]); dinding('putih',[tuple(p) for p in FAS],ZA,ZA+.55,.5)
mun=[(x*.93,y+7.5) for x,y in FAS]; dinding('putih',mun,ZL,ZA-1.5)      # dinding dalam serambi
sg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(FAS,axis=0),axis=1))]; nt=34
for i in range(nt+1):      # tiang persegi pipih berjajar + pintu gelap di belakangnya
    u=(i+.0)/nt*.985+.0075; x,y=[float(np.interp(u*sg[-1],sg,FAS[:,j])) for j in(0,1)]; xa,ya=[float(np.interp(min(1,u+.01)*sg[-1],sg,FAS[:,j])) for j in(0,1)]; a=math.atan2(ya-y,xa-x); B.obox('putih',x-math.sin(a)*1.3,y+math.cos(a)*1.3,.95,1.25,ZL,ZA-1.5,a)
    if i<nt: u2=u+.5/nt; x,y=[float(np.interp(u2*sg[-1],sg,np.array(mun)[:,j])) for j in(0,1)]; B.obox('kacab',x,y-.10,2.1,.16,ZL,ZL+5.2,a); B.obox('emas' if i%4==1 else 'kacab',x,y-.14,.10,.14,ZL,ZL+5.2,a)
pelat('beton',[(-62,-252),(0,-240),(62,-252),(60,-228),(-60,-228)],12.5,ZL)
for k in range(9): P=[(x*(.70+.004*k),y-1.0-.55*k) for x,y in FAS]; pelat('beton',P+[(P[-1][0],-236),(P[0][0],-236)],11,ZL-.17*(k+1))      # anak tangga melengkung
# balkon tengah & halaman atap
pelat('putih',[(-16,-153),(-16,-172),(-10.8,-180),(-10.8,-197)]+busur(10.8,10.8,180,360,0,-198)+[(10.8,-180),(16,-172),(16,-153)],ZA-9,ZA+3); pelat('beton',[(-15,-154),(-15,-171),(-9,-180),(-9,-197)]+busur(9,9,180,360,0,-198)+[(9,-180),(15,-171),(15,-154)],ZA+2.9,ZA+3.05)
B.build('negara').location.z=2; B=Batch()
# tiang bendera lapangan upacara + bendera
def bendera(x,y,z0,h,r,w,ht,sx=1,fase=0.):
    B.cyl('logam',x,y,r,r*.45,z0,z0+h,16); B.cyl('emas',x,y,r*.9,.02,z0+h,z0+h+r*2.5,10); n=22
    for m,a,b in(('merah',.5,1.),('kain',0,.5)):
        P=[]
        for i in range(n+1): u=i/n; o=math.sin(u*9+fase)*.10*w*u; P+=[(x+sx*u*w*.93,y+o,z0+h-ht+ht*a-u*u*ht*.22),(x+sx*u*w*.93,y+o,z0+h-ht+ht*b-u*u*ht*.22)]
        B.add(m,P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)])
bendera(0,-358,10,17,.17,4.5,3.0)
# dinding batu & bongkah granit di depan lapangan, menghadap jalan raya
W_=[(-46,-398.2),(46,-398.2)]; dinding('batu',W_,3.,10.,1.4); 
g=np.random.default_rng(3)
for i in range(13):
    x=-41+i*6.8+g.normal(0,.8); w=g.uniform(2.2,4.2); h=g.uniform(2.,4.4); n=14; V=[(x+w*g.uniform(.75,1.1)*math.cos(a),-400-g.uniform(0,.5)+1.3*math.sin(a),3.6) for a in np.linspace(0,6.283,n,endpoint=False)]; V+=[(x+(p[0]-x)*g.uniform(.45,.8),p[1]*1.+(-400-p[1])*.3,3.6+h*g.uniform(.45,.8)) for p in V]; V+=[(x+g.normal(0,.5),-400.,3.6+h)]; B.add('granit',V,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[(n+j,n+(j+1)%n,2*n) for j in range(n)])
# tribun rumput bertingkat di kiri-kanan plaza
for s in(-1,1):
    for k in range(4): B.box('rumputatap' if k%2 else 'beton',*sorted((s*19,s*40)),-271-k*3,-268-k*3,10,12.4-k*.5)
# ================= Plaza Seremoni: kanopi putih melengkung =================
zk=lambda x:8.2*(1-(abs(x)/66)**2.6)
A1=kurva([(-62,-556),(-44,-561),(-26,-573),(0,-579),(26,-573),(44,-561),(62,-556)],14); A2=kurva([(-62,-548),(-40,-540),(-20,-548),(0,-553),(20,-548),(40,-540),(62,-548)],14)
n=len(A1); zt=[max(.5,zk(p[0])*1.*(1-sm(44,62,abs(p[0])))+.5*sm(44,62,abs(p[0]))) for p in A1]
V=[(*p,z) for p,z in zip(A1,zt)]+[(*q,z+.3) for q,z in zip(A2,zt)]+[(*p,z-1.0) for p,z in zip(A1,zt)]; B.add('putih',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(2*n+i,2*n+i+1,i+1,i) for i in range(n-1)]+[(2*n+i,i+n,i+n+1,2*n+i+1) for i in range(n-1)])
for x in np.arange(-39,40,13): i=int(np.argmin(abs(A1[:,0]-x))); B.cyl('putih',A1[i][0],A1[i][1]+1.6,.55,.55,0,zt[i]-.9,18)
GL=[(x*.9,y+11) for x,y in A1]; dinding('putih',GL,0,lambda p:max(.3,(zk(p[0]/.9)-1.1)*(1-sm(44,62,abs(p[0]/.9)))))
bus=lambda x:3.9*max(0,1-(abs(x)/25)**2); GA=[(x,float(np.interp(x,[p[0] for p in GL],[p[1] for p in GL]))-.25) for x in np.linspace(-25,25,51)]; dinding('kacab',GA,0,lambda p:bus(p[0])); [B.obox('gelap',p[0],p[1]-.1,.10,.16,0,bus(p[0])) for p in GA[::2]]; dinding('gelap',GA,lambda p:bus(p[0])*.5,lambda p:bus(p[0])*.5+.08)
# bangunan bundar beratap rumput (galeri) & jalur kayu
for cx,cy,a,b,z,h in((-82,-722,17,26,-6,7.5),(185,-845,17,18,-2,7.)):
    z=float(tinggi(cx,cy)); P=[(cx+a*math.cos(t),cy+b*math.sin(t)) for t in np.linspace(0,6.283,56,endpoint=False)]; I=[(cx+.80*a*math.cos(t),cy+.84*b*math.sin(t)) for t in np.linspace(0,6.283,56,endpoint=False)]; pelat('kacab',I,z-3,z+h-1); pelat('putih',P,z+h-1,z+h); B.add('rumputatap',[(*p,z+h+.06) for p in I],[tuple(range(56))]); [B.cyl('putih',*(np.array(p)*.06+np.array(q)*.94),.25,.25,z-2,z+h-1,8) for p,q in zip(I[::4],P[::4])]
# ================= gedung Kemenko: pelat bergelombang bertingkat, kaca mundur, taman di tiap teras =================
def kemenko(i,cx,cy,w,d,sud,kl):
    g=np.random.default_rng(100+i); a=math.radians(sud); ca,sa=math.cos(a),math.sin(a); z0=float(tinggi(cx,cy))-2.4; lt=7; m='putih' if kl=='p' else 'bata'; N=72      # 6 lantai + semi-basement (detik, rumah123)
    def cin(k,e): 
        th=np.linspace(0,2*math.pi,N,endpoint=False); c,s=np.cos(th),np.sin(th); r=1/(np.abs(c)**5+np.abs(s)**5)**.2; u=k/lt; sus=(1-.16*u) ; gl=e+(1.1*np.sin(3*th+k*.55+i)+.8*np.sin(5*th-k*.4+i*2))*(1-.25*u); X=c*r*(w/2*sus)+np.cos(th)*gl; Y=s*r*(d/2*sus)+np.sin(th)*gl; return [(float(cx+x*ca-y*sa),float(cy+x*sa+y*ca)) for x,y in zip(X,Y)]
    for k in range(lt):
        z=z0+k*4.6; pelat('kacab',cin(k,-3.0),z,z+4.6); P=cin(k,0); pelat(m,P,z+4.0,z+5.0); Q=cin(k,-.9)
        for j in range(0,N,2):
            if g.random()<.62: p=Q[j]; B.obox('rumputatap',*p,g.uniform(1.2,2.4),.8,z+5.,z+5.+g.uniform(.5,1.2),g.random()*3)
        for j in range(0,N,3): p=cin(k,-2.9)[j]; B.cyl('gelap',*p,.12,.12,z,z+4.,6,cap=False)
    zt=z0+lt*4.6+.45; T_=cin(lt,-2.5); B.add('beton',[(*p,zt) for p in T_],[tuple(range(N))]); f=lambda x,y:(cx+x*ca-y*sa,cy+x*sa+y*ca)
    L_,S_=(w,d) if w>d else (d,w); rot=a if w>d else a+math.pi/2; B.obox(m,cx,cy,L_*.52,S_*.42,zt,zt+3.2,rot); 
    for j in range(6): t=(j-2.5)*L_*.082; x,y=cx+t*math.cos(rot),cy+t*math.sin(rot); B.obox('surya',x,y,L_*.072,S_*.36,zt+3.25,zt+3.5,rot)
[kemenko(i,*k) for i,k in enumerate(denah.KEMENKO)]
# lampu jalan & median
for y in np.arange(-1040,160,34):
    x=float(np.interp(y,[-1060,-985,-800,-620,-430,170],[262,250,226,216,214,214])); z=float(tinggi(x,y)); B.cyl('gelap',x,y,.13,.08,z,z+10,8); [B.box('gelap',*sorted((x,x+s*2.6)),y-.07,y+.07,z+9.9,z+10.05) for s in(-1,1)]
B.build('bangunan',smooth=())
# ================= pohon =================
def cap(b,m,p,q,r0,r1,n=7):
    p,q=np.array(p,float),np.array(q,float); d=q-p; d/=np.linalg.norm(d)+1e-9; h=np.cross(d,[.3,.9,.1]); h/=np.linalg.norm(h); k=np.cross(d,h); V=[tuple(c+(h*math.cos(t)+k*math.sin(t))*r) for c,r in((p,r0),(q,r1)) for t in np.linspace(0,6.283,n,endpoint=False)]; b.add(m,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def pohonk(seed,H,rb,lr,cols,nk=34,nl=46,ld=.30,bawah=.35):      # batang, ranting, gerombol daun berbutir
    g=np.random.default_rng(seed); b=Batch(); cap(b,'bark',(0,0,0),(g.normal(0,.2),g.normal(0,.2),H*.9),rb,rb*.35)
    for i in range(nk):
        u=g.random()**.8; z=H*(bawah+(1-bawah)*u); r=lr*math.sin(math.pi*min(1,.22+.74*u))*g.uniform(.45,1.05); a=i*2.4+g.normal(0,.4); c=np.array([r*math.cos(a),r*math.sin(a),z]); cap(b,'bark',(0,0,z-H*.10),tuple(c),rb*.28,rb*.08,5); k0=np.array(cols[g.integers(len(cols))]); R=lr*g.uniform(.26,.44)
        O=g.normal(size=(nl,3)); O/=np.linalg.norm(O,axis=1)[:,None]; O*=(g.random(nl)**.4)[:,None]*R
        for o in O:
            n_=o/R+g.normal(0,.6,3); n_/=np.linalg.norm(n_); t=np.cross(n_,[.2,.3,1]); t/=np.linalg.norm(t); q=np.cross(n_,t); s=ld*g.uniform(.6,1.25); p=c+o*np.array([1,1,.75]); kk=k0*g.uniform(.7,1.3)*(.55+.45*(o[2]/R*.5+.5)); b.add('leaf',[tuple(p-t*s),tuple(p-q*s*.45),tuple(p+t*s),tuple(p+q*s*.45)],[(0,1,2,3)],None,tuple(kk))
    return b.build(f'pk{seed}',False)
HJ=[(.045,.105,.020),(.065,.140,.025),(.095,.175,.032),(.030,.080,.018)]; EK=[(.055,.110,.040),(.080,.145,.050),(.040,.085,.032)]
EKAL=[pohonk(k,17+k,.17,2.3,EK,46,70,.30,.40) for k in(1,2,3)]; RIMB=[pohonk(k,9+k*.3,.20,3.2,HJ,46,120,.215,.34) for k in(11,12,13)]; SEMAK=[pohonk(k,1.3,.03,.9,HJ+[(.14,.20,.03)],14,40,.13,.1) for k in(21,22)]
JN=np.array(__import__('PIL.Image',fromlist=['x']).open(TEX+'ikn_jenis.png')); ks=[(c[0],c[1],max(c[2],c[3])*.66) for c in denah.KEMENKO]
def rumput_(x,y,m=2.):      # benar bila titik (dan sekitarnya) rumput di denah
    for a,b in((0,0),(m,0),(-m,0),(0,m),(0,-m)):
        u,v=int((x+a-denah.X0)*denah.PX),int((denah.Y1-y-b)*denah.PX)
        if 0<=v<JN.shape[0] and 0<=u<JN.shape[1] and JN[v,u,1]<200: return False
    return True
def taruh(src,x,y,s=1.): o=bpy.data.objects.new('ph',src.data); o.location=(x,y,float(tinggi(x,y))-.15); o.rotation_euler=(0,0,G0.random()*6.28); o.scale=(s,s,s*G0.uniform(.85,1.15)); COL.objects.link(o)
def kosong(x,y):
    ax=abs(x)
    if any(math.hypot(x-c[0],y-c[1])<c[2] for c in ks): return False
    if any(poli(P,np.array([x]),np.array([y]))[0] for P in denah.KOLAM): return False
    if -62<x<62 and -690<y<-450: return False
    if ax<42 and -800<y<-680: return False
    if ax<68 and y>-400 and y<-90: return False
    if ax<30 and -92<y<66: return False
    u=min(1,ax/88.5)      # di dalam/depan sabit istana
    if ax<92 and y<62 and y>-36 and abs(x)>0 and (y>np.interp(ax,FR[:,0],FR[:,1])-3 and y<np.interp(ax,BK[:,0],BK[:,1])+4): return False
    return True
nph=0
for _ in range(15000):      # lereng istana: semak & pohon muda; sisi luar: pohon rindang
    x,y=G0.uniform(-335,335),G0.uniform(-1055,165)
    if not rumput_(x,y) or not kosong(x,y): continue
    lereng=abs(x)<108 and y>-90
    if lereng: 
        if G0.random()<.62: taruh(SEMAK[nph%2],x,y,G0.uniform(.7,1.7))
        elif G0.random()<.30: taruh(RIMB[nph%3],x,y,G0.uniform(.28,.5))
        else: continue
    elif G0.random()<(.62 if abs(x)>120 or y<-690 else .25): taruh(EKAL[nph%3] if (abs(x)>240 or y<-860) and G0.random()<.7 else RIMB[nph%3],x,y,G0.uniform(.6,1.15))
    else: continue
    nph+=1
for _ in range(5200):      # lereng istana ditanami rapat berkelompok (2.509 pohon & 82.948 semak menurut Wikipedia)
    x,y=G0.uniform(-108,108),G0.uniform(-90,70)
    if math.sin(x*.13+1.3*math.sin(y*.09))+math.cos(y*.16+x*.05)+G0.normal(0,.45)<.15 or not rumput_(x,y,1.) or not kosong(x,y): continue
    taruh(SEMAK[nph%2],x,y,G0.uniform(.6,1.5)) if G0.random()<.9 else taruh(RIMB[nph%3],x,y,G0.uniform(.26,.42)); nph+=1
for x in np.arange(-44,45,1.7):
    for y in(-403.2,-405.5): taruh(SEMAK[int(x)%2],x,y,G0.uniform(.7,1.0))
for x in(61.5,72,84):      # deretan pohon promenade
    for y in np.arange(-950,-456,11.5): taruh(RIMB[int(y)%3],x+G0.normal(0,.4),y,G0.uniform(.55,.78)); nph+=1
for y in np.arange(-690,-456,11.5): taruh(RIMB[int(y)%3],-94,y,G0.uniform(.55,.78)); nph+=1
def rumpun(seed):
    g=np.random.default_rng(seed); V=[];F=[];C=[];nv=0; src=[o.data for o in EKAL+RIMB[:1]]
    for i in range(20):
        m=src[g.integers(len(src))]; k=sum(1 for p in m.polygons); v=np.empty(len(m.vertices)*3,'f'); m.vertices.foreach_get('co',v); v=v.reshape(-1,3); L=np.empty(len(m.loops),'i'); m.loops.foreach_get('vertex_index',L); st=np.empty(k,'i'); m.polygons.foreach_get('loop_start',st); mi=np.empty(k,'i'); m.polygons.foreach_get('material_index',mi); iv=[a.name for a in m.materials].index('leaf'); st=st[mi==iv][::2]; f=L[st[:,None]+np.arange(4)]; c=np.empty(len(m.loops)*4,'f'); m.color_attributes['Col'].data.foreach_get('color',c); c=c.reshape(-1,4)[st,:3]
        u,q=np.unique(f,return_inverse=True); q=q.reshape(f.shape); a=g.random()*6.28; sk=g.uniform(.8,1.2); w=v[u]; cen=w[q].mean(1); w2=w.copy(); pn=np.zeros((len(u),3)); pn[q.ravel()]=np.repeat(cen,4,0); w2=pn+(w-pn)*1.45; w2=w2*sk; w2=np.stack([w2[:,0]*math.cos(a)-w2[:,1]*math.sin(a),w2[:,0]*math.sin(a)+w2[:,1]*math.cos(a),w2[:,2]],1)+np.array([(i%5-2)*6.2+g.normal(0,1.6),(i//5-1.5)*6.2+g.normal(0,1.6),0]); cv=np.zeros((len(u),3)); cv[q.ravel()]=np.repeat(c,4,0); V.append(w2);F.append(q+nv);C.append(cv);nv+=len(u)
    o=jala(f'rumpun{seed}',np.concatenate(V),np.concatenate(F),'leaf',C=np.concatenate(C)); COL.objects.unlink(o); return o
RP=[rumpun(k) for k in(41,42,43)]
JH=int(os.environ.get('HUTAN','9000')); gg=np.random.default_rng(5); k=0
while k<JH:      # hutan eukaliptus di perbukitan sekitar (jarak makin jauh, makin renggang)
    r=gg.uniform(.02,1)**.60*2600; a=gg.uniform(0,6.283); x,y=r*math.cos(a),-300+r*math.sin(a)
    if denah.X0-14<x<denah.X1+14 and denah.Y0-14<y<denah.Y1+14: k+=.1; continue
    taruh(RP[int(k)%3],x,y,gg.uniform(.85,1.25)*(1+r/3200)); k+=1
print('pohon',nph,'+ hutan',JH,flush=True)
# ================= langit pagi cerah & matahari dari timur (azimut +-105) =================
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); cr=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.50,.68,.92,1); e[1].position=.75; e[1].color=(.055,.17,.47,1); q=e.new(.10); q.color=(.25,.47,.84,1); q=e.new(.32); q.color=(.085,.25,.64,1)
def nd(op,a,b): m=t.nodes.new('ShaderNodeMath'); m.operation=op; [t.links.new(v,m.inputs[i]) if hasattr(v,'links') else setattr(m.inputs[i],'default_value',v) for i,v in enumerate((a,b))]; return m.outputs[0]
zz=nd('MAXIMUM',sx.outputs[2],.03); cb=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(nd('DIVIDE',sx.outputs[0],nd('ADD',zz,.12)),cb.inputs[0]); t.links.new(nd('DIVIDE',sx.outputs[1],nd('ADD',zz,.12)),cb.inputs[1]); nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.15; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.56; t.links.new(cb.outputs[0],nz.inputs['Vector']); mr=t.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; t.links.new(nz.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.52; mr.inputs[2].default_value=.74; mr.inputs[4].default_value=.88
mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(nd('MULTIPLY',mr.outputs[0],nd('MINIMUM',nd('MULTIPLY',nd('MAXIMUM',sx.outputs[2],0),9),1)),mx.inputs[0]); t.links.new(cr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1.02,1.0,.97,1); bg=t.nodes.new('ShaderNodeBackground'); t.links.new(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('LANGIT','.95')); t.links.new(bg.outputs[0],t.nodes.new('ShaderNodeOutputWorld').inputs[0])
az,el=math.radians(float(os.environ.get('AZ','104'))-50),math.radians(float(os.environ.get('EL','30'))); S=Vector((math.cos(az)*math.cos(el),-math.sin(az)*math.cos(el),math.sin(el))); l=bpy.data.lights.new('m','SUN'); l.energy=float(os.environ.get('SE','5.4')); l.color=(1,.90,.76); l.angle=.01; o=bpy.data.objects.new('m',l); o.rotation_euler=S.to_track_quat('Z','Y').to_euler(); COL.objects.link(o)
# ================= kamera & render =================
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); COL.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_end=9000; cd.clip_start=.3
KAM=dict(depan=((2,-765,2.0),(2,-120,37.5),94),udara=((-75,-330,105),(0,0,58),34),belakang=((-165,205,128),(-5,20,62),40),samping=((-210,-20,75),(0,-20,60),34),sumbu=((0,-1000,75),(0,-200,30),30),negara=((0,-440,9),(0,-200,30),30),dekat=((-52,-118,84),(30,8,76),27),t1=((0,-905,58),(0,-150,40),34),t2=((-58,-312,92),(4,0,62),30),t3=((-118,166,140),(4,-40,58),27))
for a in os.environ.get('KAMERA','').split(';'):
    if a: n_,v=a.split('='); v=[float(c) for c in v.split(',')]; KAM[n_]=(tuple(v[:3]),tuple(v[3:6]),v[6])
ar=sys.argv[1:]; pct=float(ar[3]) if len(ar)>3 else 50; spp=int(ar[4]) if len(ar)>4 else 16; RX,RY=[int(v) for v in os.environ.get('UK','1080x1920').split('x')]
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=round(RX*pct/100),round(RY*pct/100),100
cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','1.05')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; cd.sensor_fit='HORIZONTAL' if RX>RY else 'VERTICAL'
def foto(n_):
    p,g_,f=KAM[n_]; cam.location=p; cam.rotation_quaternion=(Vector(g_)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=f; t0=time.time(); sc.render.filepath=f'{os.path.abspath(ar[2])}/{n_}.jpg'; bpy.ops.render.render(write_still=True); print('FRAME',n_,round(time.time()-t0,1),flush=True)
os.makedirs(ar[2],exist_ok=True)
from kamera import cam as jalur, DUR
def siap(t): p,g_,f=jalur(t); cam.location=p; cam.rotation_quaternion=(Vector(g_)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=f
if ar[0]=='still':      # nama 'd<detik>' = bingkai di jalur kamera
    for n_ in ar[1].split(','):
        if n_[0]=='d' and n_[1].isdigit(): p,g_,f=jalur(float(n_[1:])); KAM[n_]=(tuple(p),tuple(g_),f)
        foto(n_)
if ar[0]=='cek':      # jarak kosong di sekeliling kamera sepanjang jalur (tanpa render)
    dg=bpy.context.evaluated_depsgraph_get(); R=[Vector(v).normalized() for v in np.random.default_rng(1).normal(size=(60,3))]; H=[]
    for t in np.arange(0,DUR+.01,.5):
        p=Vector(jalur(t)[0]); m=(1e9,'-')
        for d in R:
            ok,lo,_,_,ob,_=sc.ray_cast(dg,p,d,distance=14)
            if ok: m=min(m,((lo-p).length,ob.name))
        H.append((m[0],float(t),m[1]))
    print('CEK jarak terdekat:',[(round(a,1),t,b) for a,t,b in sorted(H)[:8]],flush=True)
