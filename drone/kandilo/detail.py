# Alat detail bangunan: genteng metal, rolling door, pintu lipat, jendela, AC, papan nama, kanopi, balkon, tandon, tulisan timbul
def genteng_():      # genteng metal bergelombang & bertingkat, warna pudar, lumut di sela
    s=M('genteng'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; uv=s.n("ShaderNodeUVMap").outputs[0]; sp=s.n("ShaderNodeSeparateXYZ"); s.l(uv,sp.inputs[0]); U,V=sp.outputs[0],sp.outputs[1]
    fr=s.math('FRACT',s.math('DIVIDE',V,.37),0); wv=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',U,math.pi/.24)),0); c=s.mixc(1,a,s.mixc(_nz(s,g,.5,5,.25,.75),(.66,.64,.64),(1.22,1.16,1.10)),'MULTIPLY')
    sela=s.math('GREATER_THAN',fr,.90); lk=s.math('SUBTRACT',1,s.math('MINIMUM',1,s.math('MULTIPLY',wv,2.2))); c=s.mixc(s.math('MULTIPLY',s.math('MAXIMUM',sela,s.math('MULTIPLY',lk,.55)),.72),c,(.055,.020,.016)); lu=_nz(s,g,.9,6,.56,.74,rg=.7); c=s.mixc(s.math('MULTIPLY',lu,.55),c,(.070,.062,.040)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.52; b.inputs['Specular IOR Level'].default_value=.4
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.045; s.l(s.math('SUBTRACT',s.math('MULTIPLY',wv,.55),s.math('MULTIPLY',fr,1.)),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['genteng']=genteng_(); MT['catv']=mat('catv',(1,1,1),.42,vcol=True); kotori('catv',.45,.35,0,(.10,.085,.065),0,.10)
tekst('papant','papan_toko',1,.45,ealways=.05); kotori('papant',.35,.2,0,tumpul=0); tekst('balihom','baliho',1,.4); tekst('perisaim','perisai',1,.4); tekst('ukirm','ukir_marun',1,.55); MT['karatb']=halus_mat('karatb',(.46,.43,.40),(.25,.115,.065),3.2,.75,.4,26); MT['cokelatt']=halus_mat('cokelatt',(.115,.066,.045),(.075,.046,.034),2.2,.5,.3,30); MT['rolk']=halus_mat('rolk',(.66,.56,.36),(.56,.47,.30),1.1,.5,.2,30); kotori('rolk',.5,.4,.3); MT['rolh']=halus_mat('rolh',(.018,.17,.085),(.012,.12,.062),1.1,.45,.2,30); kotori('rolh',.4,.4,.3)
def K(f,m,u0,u1,d0,d1,z0,z1,c=(1,1,1)):      # balok di bidang Muka dengan warna titik
    P=f.P; V=[P(u0,d1,z0),P(u1,d1,z0),P(u1,d1,z1),P(u0,d1,z1),P(u0,d0,z0),P(u1,d0,z0),P(u1,d0,z1),P(u0,d0,z1)]; w,h,t=u1-u0,z1-z0,d1-d0; A=[(0,0),(w,0),(w,h),(0,h)]; S_=[(0,0),(t,0),(t,h),(0,h)]; T=[(0,0),(w,0),(w,t),(0,t)]; f.b.add(m,V,[(0,1,2,3),(1,5,6,2),(4,0,3,7),(3,2,6,7),(4,5,1,0)],[A,S_,S_,T,T],c)
def rol(f,u0,u1,z0,z1,d=0,m='rolk',c=(1,1,1)):      # rolling door: bilah mendatar, rel samping, kotak gulungan
    f.q(m,u0,u1,z0,z1,d+.012); [K(f,m,u0,u1,d,d+.034,z,z+.055,c) for z in np.arange(z0+.03,z1-.3,.115)]; [K(f,'alum',u-.035,u+.035,d,d+.07,z0,z1) for u in (u0,u1)]; K(f,m,u0-.03,u1+.03,d,d+.20,z1-.28,z1,c); K(f,'alum',(u0+u1)/2-.10,(u0+u1)/2+.10,d+.03,d+.075,z0+.55,z0+.60)
def lipat(f,u0,u1,z0,z1,d=0,m='rolh',c=(1,1,1)):      # pintu lipat besi: lipatan tegak
    n=max(4,int((u1-u0)/.15)); w=(u1-u0)/n; V=[f.P(u0+k*w,d+(.075 if k%2 else .015),z) for k in range(n+1) for z in (z0,z1)]; f.b.add(m,V,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(n)],[[(k*w,0),(k*w+w,0),(k*w+w,z1-z0),(k*w,z1-z0)] for k in range(n)],c); K(f,'alum',u0,u1,d,d+.12,z1,z1+.09); K(f,'alum',u0,u1,d,d+.06,z0-.02,z0+.02); K(f,'hitamk',(u0+u1)/2-.03,(u0+u1)/2+.03,d+.07,d+.10,z0+.9,z0+1.25)
def jendela(f,u,z,w,h,n=2,d=0,kus=(.86,.86,.82),atas=True,teralis=False,kaca='kacag'):      # kusen timbul, daun kaca, ambang, lubang angin
    a,c=u-w/2,u+w/2; f.q(kaca,a,c,z,z+h,d+.02); K(f,'catv',a-.07,c+.07,d,d+.10,z-.07,z,kus); K(f,'catv',a-.07,c+.07,d,d+.10,z+h,z+h+.07,kus); [K(f,'catv',a+w*k/n-(.07 if k==0 else .03),a+w*k/n+(.07 if k==n else .03),d,d+.085,z,z+h,kus) for k in range(n+1)]; atas and K(f,'catv',a,c,d,d+.07,z+h*.72,z+h*.72+.05,kus); K(f,'putih',a-.16,c+.16,d,d+.20,z-.15,z-.07)
    teralis and [cap(f.b,'hitamk',f.P(q,d+.11,z),f.P(q,d+.11,z+h),.009,.009,4) for q in np.arange(a+.1,c,.13)]
def ac(f,u,z,d=0):      # mesin AC luar di siku besi
    K(f,'putih',u-.40,u+.40,d+.10,d+.40,z,z+.56); o=[(u-.10+.21*math.cos(k*.524),z+.28+.21*math.sin(k*.524)) for k in range(12)]; f.poli('hitamk',o,d+.404); [f.q('putih',u-.10-.2,u-.10+.2,z+.28+e-.008,z+.28+e+.008,d+.41) for e in (-.14,-.07,0,.07,.14)]; [K(f,'hitamk',u+e-.02,u+e+.02,d,d+.42,z-.05,z) for e in (-.3,.3)]; cap(f.b,'putih',f.P(u+.34,d+.06,z+.1),f.P(u+.36,d+.04,z-1.3),.018,.018,5)
_ip=[0]
def papan(f,u0,u1,z0,z1,d=.1,k=None):      # papan nama berangka (atlas 4x6)
    k=_ip[0]%24 if k is None else k; _ip[0]+=7; x,y=k%4/4,1-(k//4+1)/6; K(f,'hitamk',u0-.04,u1+.04,d,d+.08,z0-.04,z1+.04); f.q('papant',u0,u1,z0,z1,d+.085,[(x+.002,y+.002),(x+.248,y+.002),(x+.248,y+.1646),(x+.002,y+.1646)])
def kanopi(f,u0,u1,z,dp,c,m='seng_r',d=0,tiang=True,turun=.42):      # atap tempel + rangka + tiang
    P=f.P; f.b.add(m,[P(u0,d+dp,z-turun),P(u1,d+dp,z-turun),P(u1,d,z),P(u0,d,z)],[(0,1,2,3)],[[(0,0),(u1-u0,0),(u1-u0,dp),(0,dp)]],c); f.b.add('kayup',[P(u0,d+dp,z-turun-.03),P(u1,d+dp,z-turun-.03),P(u1,d,z-.03),P(u0,d,z-.03)],[(3,2,1,0)]); K(f,'catv',u0,u1,d+dp-.03,d+dp+.03,z-turun-.16,z-turun+.02,tuple(v*.8 for v in c)); n=max(1,round((u1-u0)/2.8))
    for k in range(n+1): u=u0+.06+(u1-u0-.12)*k/n; balok(f.b,'galv',P(u,d,z-.10),P(u,d+dp,z-turun-.10),.05,.08); tiang and f.b.cyl('galv',*P(u,d+dp-.12,0)[:2],.04,.04,0,z-turun-.1,8)
def balkon(f,u0,u1,z,dp,c=(.82,.82,.80),gaya=0,d=0):      # pelat, langkan roster/kayu, rel
    K(f,'putih',u0,u1,d,d+dp,z-.16,z); S_=[((u0,d+dp-.06),(u1,d+dp-.06)),((u0+.06,d),(u0+.06,d+dp)),((u1-.06,d),(u1-.06,d+dp))]
    for (a,e),(q,g_) in S_:
        L=math.hypot(q-a,g_-e); n=max(2,round(L/(.17 if gaya else .24))); balok(f.b,'putih',f.P(a,e,z+.92),f.P(q,g_,z+.92),.13,.09); balok(f.b,'putih',f.P(a,e,z+.10),f.P(q,g_,z+.10),.11,.07)
        for k in range(n+1):
            x,y_=a+(q-a)*k/n,e+(g_-e)*k/n
            if gaya: cap(f.b,'hitamk',f.P(x,y_,z+.1),f.P(x,y_,z+.9),.013,.013,4)
            else: bubut(f.b,'putih',*f.P(x,y_,0)[:2],[(.05,z+.13),(.035,z+.24),(.075,z+.45),(.035,z+.72),(.05,z+.88)],7)
def tandon(x,y,z,m='oranye'): b_=AK[0]; [cap(b_,'galv',(x+p*.5,y+q*.5,z),(x+p*.42,y+q*.42,z+1.3),.035,.035,5) for p in (-1,1) for q in (-1,1)]; b_.cyl(m,x,y,.56,.56,z+1.3,z+2.5,16); b_.cyl(m,x,y,.56,.16,z+2.5,z+2.75,16); [b_.cyl(m,x,y,.585,.585,z+1.3+e,z+1.36+e,16) for e in (.2,.55,.9)]
def parabola(x,y,z,a): b_=AK[0]; cap(b_,'galv',(x,y,z),(x,y,z+.7),.035,.035,6); c,s_=math.cos(a),math.sin(a); N=np.array((c*.6,s_*.6,.53)); A_=np.array((-s_,c,0)); B_=np.cross(N,A_); O=np.array((x,y,z+.8)); R_=[[tuple(O+N*(r*r*.35)+(A_*math.cos(t)+B_*math.sin(t))*r) for t in np.linspace(0,6.283,15)[:-1]] for r in (.02,.35,.65,.85)]; b_.add('kawatp' if 'kawatp' in MT else 'galv',sum(R_,[]),[(i*14+j,i*14+(j+1)%14,i*14+14+(j+1)%14,i*14+14+j) for i in range(3) for j in range(14)]); cap(b_,'galv',tuple(O),tuple(O+N*.6),.012,.012,4)
AK=[None]
def atapg(f,W,D,z,h,ov,c,m='genteng',lim=0.,dv=(.8,.77,.7),serong=False):      # atap pelana/limas: bubungan sejajar muka, lisplang, talang, bubungan
    b=f.b; P=f.P; o=ov*.7; t=h*ov/(D/2); R0,R1=(-o+lim,W+o-lim); sl=math.hypot(D/2+ov,h+t); A=[P(-o,ov,z-t),P(W+o,ov,z-t),P(W+o,-D-ov,z-t),P(-o,-D-ov,z-t),P(R0,-D/2,z+h),P(R1,-D/2,z+h)]; Lg=W+2*o; b.add(m,A,[(0,1,5,4),(2,3,4,5)],[[(0,0),(Lg,0),(Lg-lim,sl),(lim,sl)]]*2,c); b.add('kayup',[(x,y,q-.05) for x,y,q in A],[(4,5,1,0),(5,4,3,2)])
    if lim: b.add(m,A,[(1,2,5),(3,0,4)],[[(0,0),(D+2*ov,0),(D/2+ov,sl)]]*2,c)
    else:
        for u in (0,W): b.add('tembok',[P(u,0,z-.05),P(u,-D,z-.05),P(u,-D/2,z+h-.05)],[(0,1,2)],[[(0,0),(D,0),(D/2,h)]],dv)
        for u in (-o,W+o): [balok(b,'catputih',P(u,q,z-t-.02),P(u,-D/2,z+h-.02),.04,.22) for q in (ov,-D-ov)]
    balok(b,m,A[4],A[5],.26,.12); [balok(b,m,A[i],A[j],.20,.10) for i,j in ((0,4),(3,4),(1,5),(2,5))] if lim else 0
    for i,j in ((0,1),(2,3)): balok(b,'catputih',(*A[i][:2],A[i][2]-.06),(*A[j][:2],A[j][2]-.06),.04,.2)
    [cap(b,'putih',(*P(u,ov-.1,0)[:2],.1),(*P(u,ov-.1,0)[:2],z-t),.035,.035,6) for u in (.1,)] if False else None
_ft2={k:bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/Liberation'+v) for k,v in (('s','Sans-Bold.ttf'),('i','Serif-BoldItalic.ttf'),('r','Serif-Bold.ttf'))}
def tulis(t,m,f,u,z,tg,d=.0,tebal=.12,font='i',gemuk=.01):      # tulisan timbul di dinding, u = tepi kiri; mengembalikan lebar
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=_ft2[font]; cu.size=tg/.7; cu.offset=gemuk; cu.extrude=tebal/2; cu.resolution_u=5; o=bpy.data.objects.new('t',cu); COL.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); me.vertices.foreach_set('co',np.array([f.P(u+p[0]-V[:,0].min(),d+tebal/2+p[2],z+p[1]) for p in V]).ravel()); me.materials.clear(); me.materials.append(MT[m]); me.update(); COL.objects.link(bpy.data.objects.new('tulis',me)); return float(np.ptp(V[:,0]))
def bendera(b,x,y,h=5.5,a=.6):      # tiang bendera merah putih, kain bergelombang
    cap(b,'putihj',(x,y,.1),(x,y,h),.03,.025,7); c,s_=math.cos(a),math.sin(a)
    for m,z1,z0 in (('merahb',h-.1,h-.55),('putihj',h-.55,h-1.0)): V=[(x+c*q*1.45-s_*.10*math.sin(q*7),y+s_*q*1.45+c*.10*math.sin(q*7),z-.16*q) for q in np.linspace(0,1,9) for z in (z0,z1)]; b.add(m,V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(8)])
def menara_besi(b,x,y,h=10.5,s0=1.35,a=0.):      # menara rangka besi berkarat
    k4=[(math.cos(a+math.pi/4+k*math.pi/2),math.sin(a+math.pi/4+k*math.pi/2)) for k in range(4)]; r=lambda z:s0*(1-z/h*.97) if z<h*.0 else s0*max(.03,1-(z/h)**1.25); Z=[0,1.5,2.9,4.2,5.4,6.5,7.5,h]
    for z0,z1 in zip(Z[:-1],Z[1:]):
        for k in range(4):
            p,q=k4[k],k4[(k+1)%4]; A=(x+p[0]*r(z0),y+p[1]*r(z0),.1+z0); B=(x+p[0]*r(z1),y+p[1]*r(z1),.1+z1); C=(x+q[0]*r(z0),y+q[1]*r(z0),.1+z0); E=(x+q[0]*r(z1),y+q[1]*r(z1),.1+z1); balok(b,'karatb',A,B,.07,.07)
            if z1<h: balok(b,'karatb',B,E,.045,.045); balok(b,'karatb',A,E,.035,.035); balok(b,'karatb',C,B,.035,.035)
# ---- nama & isi toko asli
tekst('namat','papan_asli',1,.42,ealways=.04); MT['lampt']=mat('lampt',(.95,.93,.86),.3,ealways=7.,ecol=(1,.94,.82))
from importlib import util as _u; _sp=_u.spec_from_file_location('tekstur_toko',HK+'/tekstur_toko.py'); TT=_u.module_from_spec(_sp); _sp.loader.exec_module(TT); _NB=-(-len(TT.K)//4)
def nama(f,k,uc,w,zt,d=.1,h=None,rangka=True):      # papan/spanduk nama asli; zt = tepi atas, perbandingan 4:1 dijaga
    h=h or w/4; i=TT.K.index(k); x,y=i%4/4,1-(i//4+1)/_NB; u0,u1=uc-w/2,uc+w/2; rangka and K(f,'hitamk',u0-.04,u1+.04,d-.05,d-.006,zt-h-.04,zt+.04); f.q('namat',u0,u1,zt-h,zt,d,[(x+.001,y+.001),(x+.249,y+.001),(x+.249,y+1/_NB-.001),(x+.001,y+1/_NB-.001)])
RT=random.Random(31); tekst('rakm','rak',1,.45); RKT=('sembako','salon','kain','elektronik','makan','cat','motor','kosmetik')
def rak(f,u0,u1,d,z,tema,h=.40):      # muka deretan barang di rak (tekstur rak.png)
    w=u1-u0; i=RKT.index(tema); a=RT.uniform(0,max(.01,.98-w/9)); f.q('rakm',u0,u1,z,z+h,d,[(a,1-(i+.995)/8),(a+w/9,1-(i+.995)/8),(a+w/9,1-(i+.02)/8),(a,1-(i+.02)/8)]); K(f,'kayutua',u0,u1,d-.25,d-.004,z,z+h*.55)
PAL_=dict(sembako=((.6,.08,.06),(.75,.55,.1),(.08,.25,.5),(.75,.74,.7),(.1,.4,.2),(.55,.35,.2)),salon=((.75,.45,.55),(.8,.8,.78),(.25,.15,.3),(.7,.6,.35)),kain=((.5,.05,.08),(.1,.2,.45),(.62,.5,.28),(.08,.33,.24),(.45,.16,.4),(.72,.68,.6)),elektronik=((.03,.03,.035),(.12,.13,.14),(.7,.7,.7),(.45,.30,.17),(.5,.36,.22)),makan=((.7,.1,.06),(.78,.55,.12),(.75,.74,.7),(.2,.4,.15)),cat=((.75,.74,.72),(.08,.28,.6),(.7,.07,.06),(.85,.62,.08),(.1,.42,.25),(.8,.35,.08)),motor=((.02,.02,.02),(.6,.05,.05),(.75,.6,.08),(.3,.3,.32),(.05,.2,.5)),kosmetik=((.8,.35,.5),(.85,.7,.75),(.8,.8,.8),(.45,.1,.25),(.8,.62,.4)))
PAL={k:((.42,.31,.20),(.50,.39,.27),(.60,.58,.53),(.36,.27,.18),tuple(a*.45+.10 for a in v[0]),tuple(a*.45+.10 for a in v[1])) for k,v in PAL_.items()}      # kardus & barang bertumpuk, warna kalem
def barang(f,u0,u1,d0,d1,z,h,pl,w=(.10,.34)):      # sederet barang di rak; u atau d yang lebih panjang jadi arah deretan
    sm=(d1-d0)>(u1-u0); q,e=(d0,d1) if sm else (u0,u1)
    while q<e-.1: x=min(e-q,RT.uniform(*w)); g=h*RT.uniform(.5,.95); c=RT.choice(pl); ab=sum(c)/3; l=RT.uniform(.7,1.05); c=tuple((v*.58+ab*.30+.03)*l for v in c); RT.random()<.93 and K(f,'catv',*((u0,u1,q,q+x*.93) if sm else (q,q+x*.93,d0,d1)),z,z+g,c); q+=x
def ruang(f,u0,u1,z1,R,tema='sembako',z0=.17,din=(.74,.71,.62),kotak=True):      # isi toko sungguhan di dalam lubang sedalam R: lantai ubin, rak penuh barang, etalase kaca, lampu, rolling door tergulung
    pl=PAL[tema]; w=u1-u0; K(f,'ubinkr',u0,u1,-R,.02,z0-.05,z0); K(f,'catv',u0,u1,-R,-R+.05,z0,z1,din); [K(f,'catv',u,u+.05,-R,0,z0,z1,din) for u in (u0,u1-.05)]; K(f,'putih',u0,u1,-R,0,z1,z1+.04)
    for d in ((-.9,-2.2) if R>2 else (-.6,)): K(f,'lampt',u0+w*.25,u1-w*.25,d-.05,d+.05,z1-.09,z1-.04)
    kotak and (K(f,'alum',u0,u1,-.30,-.02,z1-.30,z1),[K(f,'alum',u,u+.05,-.08,.03,z0,z1) for u in (u0,u1-.05)])
    mk=tema=='makan'; Z=np.arange(z0+(.9 if tema in('makan','salon') else .12),z1-.5,.44)
    for z in Z:
        K(f,'kayup',u0+.1,u1-.1,-R+.05,-R+.42,z-.03,z); rak(f,u0+.12,u1-.12,-R+.36,z,tema)
        if not mk and R>1.5: [(K(f,'kayup',a,a+.32,-R+.45,-.55,z-.03,z),rak(Muka(f.b,*(f.P(a+.28,-.57,0) if s_ else f.P(a+.04,-R+.47,0))[:2],math.atan2(f.u[1],f.u[0])+(math.pi/2 if s_ else -math.pi/2)),0,R-1.04,0,z,tema)) for a,s_ in ((u0+.06,1),(u1-.38,0))]
    if mk:
        for k in range(max(1,int(w/1.7))): u=u0+.85+k*1.7; u<u1-.5 and (K(f,'kayup',u-.38,u+.38,-R+.9,-R+1.9,z0+.70,z0+.75),[K(f,'kayutua',u+a-.03,u+a+.03,-R+e-.03,-R+e+.03,z0,z0+.7) for a in (-.32,.32) for e in (.97,1.83)],[b_.cyl(('biru','merahp')[k%2],*f.P(u+a,-R+e,0)[:2],.15,.13,z0,z0+.44,8) for b_ in (f.b,) for a in (-.6,.6) for e in (1.1,1.65)],barang(f,u-.25,u+.25,-R+1.3,-R+1.45,z0+.75,.18,pl,(.06,.1)))
    if tema=='salon': [(f.q('kacag',u-.3,u+.3,z0+1.0,z0+1.75,-R+.5),K(f,'catv',u-.24,u+.24,-R+.95,-R+1.4,z0+.35,z0+.5,(.45,.03,.05)),K(f,'catv',u-.24,u+.24,-R+1.36,-R+1.46,z0+.5,z0+1.05,(.45,.03,.05)),K(f,'alum',u-.04,u+.04,-R+1.14,-R+1.22,z0,z0+.35)) for u in np.arange(u0+.7,u1-.4,1.15)]
    a,c=u0+.45,u0+.45+min(1.9,w*.48); K(f,'catv',a,c,-.62,-.14,z0,z0+.34,(.62,.63,.62)); f.q('kacag',a,c,z0+.34,z0+.95,-.15); barang(f,a+.05,c-.05,-.5,-.25,z0+.36,.24,pl,(.07,.16)); barang(f,a+.05,c-.05,-.5,-.25,z0+.66,.2,pl,(.07,.16)); K(f,'alum',a,c,-.62,-.13,z0+.95,z0+.99); barang(f,a+.1,c-.5,-.5,-.25,z0+.99,.22,pl,(.1,.2))
    if tema in('sembako','cat','elektronik','motor'): barang(f,u1-min(1.2,w*.28)-.1,u1-.1,-.45,.30,z0,.75,pl,(.22,.42))
    if tema=='kain': [f.b.cyl('catv',*f.P(u1-.25-k*.17,-.25,0)[:2],.07,.07,z0,z0+1.7+.1*(k%3),8) for k in range(5)]
