# medan, jalan kembar, lapangan, danau, bangunan generik, tiang, pohon. Dijalankan di dalam scene.py.
def lahan():      # tanah: kehijauan rumput <-> tanah terbuka menurut citra satelit (Col.r)
    s=M('lahan'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(k,d,a=.34,z=.66): n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=k; n.inputs['Detail'].default_value=d; s.l(g,n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
    sp=s.n("ShaderNodeSeparateColor"); s.l(s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0],sp.inputs[0]); h=s.mixc(nz(9,5),(.030,.085,.012),(.15,.29,.045)); h=s.mixc(s.math('MULTIPLY',nz(.35,4),.5),h,(.19,.22,.06)); t=s.mixc(nz(3.5,6),(.30,.19,.11),(.46,.34,.22))
    f=s.math('SUBTRACT',s.math('ADD',sp.outputs[0],s.math('MULTIPLY',nz(.5,5),.7)),.75); r=s.n("ShaderNodeMapRange"); s.l(f,r.inputs[0]); r.inputs[1].default_value=0; r.inputs[2].default_value=.35; s.l(s.mixc(r.outputs[0],h,t),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.08; s.l(nz(14,5),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def air():
    s=M('air'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=4; s.l(g,n.inputs['Vector']); b.inputs['Base Color'].default_value=(.030,.085,.075,1); b.inputs['Roughness'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.9
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.16; bp.inputs['Distance'].default_value=.05; s.l(n.outputs[0],bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['lahan']=lahan(); MT['lahank']=halus_mat('lahank',(.34,.25,.16),(.16,.20,.07),.36,.60,.5,40); MT['air']=air(); MT['hitamk']=mat('hitamk',(.02,.02,.022),.5)
def jala(nm,X,Y,Z,C,m):
    ny,nx=Z.shape; xx,yy=np.meshgrid(X,Y); V=np.stack([xx,yy,Z],-1).reshape(-1,3); i=np.arange((ny-1)*(nx-1)); a=i//(nx-1)*nx+i%(nx-1); F=np.stack([a,a+1,a+nx+1,a+nx],1)
    me=bpy.data.meshes.new(nm); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype('i')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,'i')); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    c=np.zeros((len(V),4),'f'); c[:,0]=C.ravel(); c[:,3]=1; me.color_attributes.new("Col",'FLOAT_COLOR','POINT').data.foreach_set('color',c.ravel()); me.materials.append(MT[m]); o=bpy.data.objects.new(nm,me); COL.objects.link(o); return o
X=np.arange(-760,961,4.); Y=np.arange(-1900,661,4.); xx,yy=np.meshgrid(X,Y); q=xx.ravel(),yy.ravel(); Z=tinggi(*q); d,i=dekat(*q); RL=8.0; s_=i-S0; lb=np.where(s_>-8,9.5,7.); Z=np.where(d<lb+3,np.minimum(Z,JZ[i]-.35),Z)
pl=np.minimum(kotak(*q,203,424,-994,-828),kotak(*q,185,448,-824,-797)); Z=np.where(pl<2,np.minimum(Z,ZP-.30),Z); k_=kelas(*q); C_=np.where(k_==0,.44,np.where(k_==1,.30,.12)); C_=np.where(d<14,.40,C_); jala('medan',X,Y,Z.reshape(xx.shape),C_.reshape(xx.shape),'lahan')
B=Batch(); R8=np.arange(0,2*math.pi,2*math.pi/96); [B.add('soil',[(r0*math.cos(a)+100,r0*math.sin(a)-600,z0),(r0*math.cos(b)+100,r0*math.sin(b)-600,z0),(r1*math.cos(b)+100,r1*math.sin(b)-600,z1),(r1*math.cos(a)+100,r1*math.sin(a)-600,z1)],[(0,1,2,3)]) for a,b in zip(R8,[*R8[1:],R8[0]]) for r0,z0,r1,z1 in ((800,-22,2600,-22),)]
for P in DANAU: B.add('air',[(x,y,WL) for x,y in P],[tuple(range(len(P)))])
B.build('dasar')
# ---------- jalan ----------
B=Batch(); pj=lambda s,o,z=0.:(lambda q:(float(q[0]),float(q[1]),float(q[2])+z))(jalan(s,o))
def pita(m,s0,s1,o0,o1,z=.0,ds=4.,f0=None,f1=None):
    S_=np.linspace(s0,s1,max(2,int(abs(s1-s0)/ds)+1)); f0=f0 or (lambda s:o0); f1=f1 or (lambda s:o1); [B.quad(m,pj(a,f0(a),z),pj(a,f1(a),z),pj(c,f1(c),z),pj(c,f0(c),z)) for a,c in zip(S_,S_[1:])]
for sg in (-1,1):
    for a,c in zip(np.arange(-380,1400,4.),np.arange(-376,1404,4.)): e=lambda s:(5.0+2.8*float(ss(-32,-8,s)) if s<0 else 8.5)-.05; B.add('lahan',[pj(a,sg*e(a),-.03),pj(c,sg*e(c),-.03),pj(c,sg*(e(c)+3.4),-.5),pj(a,sg*(e(a)+3.4),-.5)],[(0,1,2,3)],None,(.45,.45,.45))
leb=lambda s:5.0+2.8*float(ss(-32,-8,s))      # melebar menjelang gapura
pita('aspal2',-380,-4,0,0,0,3.,lambda s:-leb(s),leb); pita('aspal2',-4,1420,-7.8,7.8,0,3.)
for sg in (-1,1):
    pita('putihcat',-34,-4,0,0,.012,2.,lambda s:sg*(leb(s)-.56+.15*float(ss(-32,-8,s))),lambda s:sg*(leb(s)-.44+.15*float(ss(-32,-8,s))))
    pita('putihcat',-380,-34,sg*4.5-.06,sg*4.5+.06,.012); pita('putihcat',-4,772,sg*7.45-.06,sg*7.45+.06,.012); pita('putihcat',832,1420,sg*7.45-.06,sg*7.45+.06,.012); pita('beton',5,775,sg*7.8,sg*8.5,-.03); pita('beton',836,1420,sg*7.8,sg*8.5,-.03)
    for s in np.arange(4,1400,9.): (790<s<826 or 82<s<92) or pita('putihcat',s,s+3.6,sg*4.15-.06,sg*4.15+.06,.012,4)
for s in np.arange(-378,-40,8.): pita('putihcat',s,s+3.6,-.06,.06,.012,4)
for o in np.arange(-7.1,7.2,1.05): abs(o)>1 and pita('putihcat',84,88,o-.25,o+.25,.014,5); abs(o)>1 and pita('putihcat',884,888,o-.25,o+.25,.014,5)      # penyeberangan
[pita('putihcat',*q,.013,5) for q in ((80,80.4,.9,7.4),(91.6,92,-7.4,-.9))]
def median(s0,s1):
    for k,s in enumerate(np.arange(s0,s1,.5)):      # kanstin kuning-hitam
        m='kuningcat' if k%2 else 'hitamk'
        for a,b in ((-.95,-.75),(.75,.95)): P=[pj(s,a),pj(s,b),pj(s+.5,b),pj(s+.5,a)]; T_=[(x,y,z+.26) for x,y,z in P]; B.add(m,P+T_,[(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)])
    pita('soil',s0,s1,-.75,.75,.20,4.)
median(-5,786); median(834,1400)
for s0 in (-5.2,786,833.8): P=[pj(s0-.0,-.95),pj(s0,.95)]; B.box('kuningcat',min(P[0][0],P[1][0]),max(P[0][0],P[1][0]),P[0][1]-.15,P[0][1]+.15,P[0][2]-.1,P[0][2]+.27)
# simpang gapura, Jl. Pelopor, jalan TPA, Jl. Ulin
def jl(P,w,m='aspal2',z=.0,garis=False):
    P=np.array(P,float); Q=[]
    for a,c in zip(P,P[1:]): n=max(1,int(np.hypot(*(c-a))/5)); Q+= [a+(c-a)*k/n for k in range(n)]
    Q=np.array(Q+[P[-1]]); T=np.gradient(Q,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]; N=np.stack([-T[:,1],T[:,0]],1); H=tinggi(Q[:,0],Q[:,1])+z; d_,i_=dekat(Q[:,0],Q[:,1]); H=np.where(d_<24,JZ[i_]+z-.02,H)
    for k in range(len(Q)-1):
        if min(d_[k],d_[k+1])<(5 if m=='aspal2' else 9.2): continue      # jangan menimpa badan jalan utama
        B.add(m,[(*(Q[k]-N[k]*w/2),H[k]),(*(Q[k]+N[k]*w/2),H[k]),(*(Q[k+1]+N[k+1]*w/2),H[k+1]),(*(Q[k+1]-N[k+1]*w/2),H[k+1])],[(0,1,2,3)])
def cabang(P,w,m,z,lebih=0.):      # jalan samping yang menyatu dengan badan jalan utama: mulai dari sumbu jalan, mulut melebar, tinggi mengikuti tanah
    P=np.array(P,float)
    for _ in range(3): Q=np.empty((2*len(P)-2,2)); Q[0::2]=P[:-1]*.75+P[1:]*.25; Q[1::2]=P[:-1]*.25+P[1:]*.75; P=np.vstack([P[:1],Q,P[-1:]])
    r=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; e=np.arange(0,r[-1],1.5); P=np.stack([np.interp(e,r,P[:,0]),np.interp(e,r,P[:,1])],1); T=np.gradient(P,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]; N=np.stack([-T[:,1],T[:,0]],1); d_,_=dekat(P[:,0],P[:,1]); W9=w/2+lebih+3.2*(1-ss(4.5,13,d_)); n9=9 if lebih else 7; t9=np.r_[-1,np.linspace(-1,1,7),1] if lebih else np.linspace(-1,1,7); L9=W9[:,None]*t9
    if lebih: L9[:,0]-=1.3; L9[:,-1]+=1.3
    X9=P[:,None]+N[:,None]*L9[...,None]; x9,y9=X9[...,0].ravel(),X9[...,1].ravel(); d9,i9=dekat(x9,y9); k9=np.array([np.argmin(np.hypot(JX-a,JY-b)) for a,b in zip(x9,y9)]); f9=np.clip(k9+(x9-JX[k9])*peta._TX[k9]+(y9-JY[k9])*peta._TY[k9],0,len(JZ)-1); jz=np.interp(f9,np.arange(len(JZ)),JZ); g9=np.abs((y9-JY[k9])*peta._TX[k9]-(x9-JX[k9])*peta._TY[k9])
    b9=np.array([leb(a) if a<-4 else 7.8 for a in f9-S0]); z9=tinggi(x9,y9)+(jz-JZ[i9])*(1-ss(10,36,d9))+(z-.0)*ss(9,20,d9)-(.016 if lebih else .008)-.10*(1-ss(-.9,-.1,g9-b9))      # di bawah aspal utama turun 10 cm supaya tidak saling tembus
    if lebih: q9=z9.reshape(-1,n9); q9[:,0]-=.6; q9[:,-1]-=.6; z9=q9.ravel()
    B.add(m,list(zip(x9,y9,z9)),[(a*n9+b,a*n9+b+1,a*n9+b+n9+1,a*n9+b+n9) for a in range(len(P)-1) for b in range(n9-1)]); CAB.append((P,w/2+lebih))
CAB=[]; J_PEL=[(-6,21),(14,24),(40,36),(75,52),(120,72),(190,94),(290,120)]; J_TPA=[(-3,14),(-18,9.5),(-36,4),(-55,-18),(-85,-32),(-130,-42)]
cabang(J_PEL,7.5,'lahank',.10,1.6); cabang(J_PEL,7.5,'aspal2',.16); cabang(J_TPA,5,'lahank',.10,1.3); cabang(J_TPA,5,'pasir',.16)
jl([(178,-814),(150,-820),(100,-836),(50,-850),(0,-862),(-60,-866)],10,'lahank',z=.03); jl([(178,-814),(150,-820),(100,-836),(50,-850),(0,-862),(-60,-866)],7,'betonp',.10)
# ---------- lapangan tugu ----------
zz=ZP; B.add('aspal2',[(x,y,zz+.05) for x,y in ((189,-824),(448,-824),(448,-797),(184,-797))],[(0,1,2,3)]); B.add('aspal2',[(x,y,zz+.05) for x,y in ((426,-1330),(440,-1330),(440,-824),(426,-824))],[(0,1,2,3)])
B.box('betonp',200,446,-797,-796.55,WL-1.5,zz+.30); B.box('gputih',200,446,-797,-796.6,zz+.95,zz+1.05); [B.box('gputih',x-.06,x+.06,-796.85,-796.73,zz+.3,zz+.95) for x in np.arange(201,446,2.5)]      # turap & pagar di tepi danau utara
for x in np.arange(206,420,1.): (290<x<312) or B.box('kuningcat' if int(x)%2 else 'hitamk',x,x+1,-811.9,-811.7,zz,zz+.28); (290<x<312) or B.box('kuningcat' if int(x)%2 else 'hitamk',x,x+1,-809.3,-809.1,zz,zz+.28)
[B.box('soil',a,b,-811.7,-809.3,zz,zz+.22) for a,b in ((206,290),(312,420))]
for x in np.arange(208,420,8.): B.quad('putihcat',(x,-804.1,zz+.06),(x+3.5,-804.1,zz+.06),(x+3.5,-804,zz+.06),(x,-804,zz+.06)); B.quad('putihcat',(x,-817.1,zz+.06),(x+3.5,-817.1,zz+.06),(x+3.5,-817,zz+.06),(x,-817,zz+.06))
GB=np.random.default_rng(3)
MT.update({f'plat{k}':halus_mat(f'plat{k}',c,c2,.32,.88,.22,70,.22) for k,(c,c2) in enumerate((((.36,.29,.20),(.25,.20,.135)),((.30,.275,.205),(.22,.225,.17)),((.40,.325,.235),(.29,.23,.155)),((.275,.28,.225),(.33,.265,.18))))})
for x in np.arange(211,416,7.):      # pelat beton lapangan, warna tiap pelat sedikit beda, bernat
    for y in np.arange(-985,-828,7.): x1,y1=min(x+6.97,417),min(y+6.97,-829); B.quad(f'plat{GB.integers(4)}',(x,y,zz+.04),(x1,y,zz+.04),(x1,y1,zz+.04),(x,y1,zz+.04))
B.quad('celah',(209,-987,zz+.02),(418,-987,zz+.02),(418,-828,zz+.02),(209,-828,zz+.02)); B.quad('aspal2',(292,-830,zz+.055),(310,-830,zz+.055),(310,-822,zz+.055),(292,-822,zz+.055))
for a,b in ((209,291),(311,418)): B.box('gputih',a,b,-829,-828.7,zz,zz+.55); B.box('soil',a,b,-828.7,-824.3,zz,zz+.20)
for k in range(24):      # deret kios rendah di sisi jalan raya
    y=-836-k*6.2
    if -921<y<-905: continue
    B.box('gputih',211.3,211.5,y-6.1,y,zz,zz+2.9); [B.box('marun' if k%2 else 'gputih',211.5,217,y-.10,y,zz,zz+2.9)]; B.box('betonp',210.6,218.6,y-6.2,y,zz+2.9,zz+3.15); B.box('marun',218.45,218.62,y-6.2,y,zz+2.55,zz+3.15); cap(B,'gputih',(218.3,y-.1,zz),(218.3,y-.1,zz+2.9),.10,.10,8); B.box('kayutua',216.2,216.9,y-5.4,y-.9,zz,zz+.95)
def lampu_tinggi(x,y,z,h=14.):
    B.cyl('rangkab',x,y,.16,.08,z,z+h,10); B.box('rangkab',x-1.1,x+1.1,y-.06,y+.06,z+h-.1,z+h); [B.box('gputih',x+d-.22,x+d+.22,y-.20,y+.20,z+h,z+h+.25) for d in (-.9,-.3,.3,.9)]
[lampu_tinggi(x,y,zz) for x,y in ((232,-850),(232,-930),(268,-880),(345,-850),(380,-905),(345,-965),(250,-975))]
for k in range(13):      # tenda angkringan di tepi pohon
    x=228+k*4.3; y=-976.+(k%2)*.5; m=('tb','tb','tr','tr','tg','ty')[k%6]; [cap(B,'rangkab',(x+a,y+b,zz),(x+a,y+b,zz+2.2),.025,.025,6) for a in (-1.5,1.5) for b in (-1.5,1.5)]; P=[(x-1.6,y-1.6,zz+2.2),(x+1.6,y-1.6,zz+2.2),(x+1.6,y+1.6,zz+2.2),(x-1.6,y+1.6,zz+2.2),(x,y,zz+3.2)]; B.add(m,P,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]); [B.quad(m,P[i],P[(i+1)%4],(*P[(i+1)%4][:2],zz+1.95),(*P[i][:2],zz+1.95)) for i in range(4)]; B.box('kayutua',x-.9,x+.9,y-.4,y+.4,zz+.70,zz+.76); [B.box('kursim' if (k+i)%2 else 'kursib',x+dx-.18,x+dx+.18,y+dy-.18,y+dy+.18,zz,zz+.45) for i,(dx,dy) in enumerate(((-.6,.75),(.3,.8),(-.3,-.8),(.6,-.75)))]
B.build('jalan')
# ---------- bangunan: letak, ukuran, arah, warna atap menurut satelit; muka tokonya generik (tidak ada data) ----------
B=Batch(); G9=np.random.default_rng(9); MR,CK,AB,BT=(.42,.13,.10),(.20,.13,.11),(.50,.53,.56),(.16,.28,.50); KEP=[]
MT['rolling']=mat('rolling',(.38,.42,.46),.4,metal=.3)
def toko(cx,cy,w,d,a,atap,h=3.4,n=None,col=None):      # a = arah muka (derajat; 0 = menghadap timur)
    z=float(tinggi(cx,cy)[0]); a=math.radians(a); c,s=math.cos(a),math.sin(a); f=lambda u,v,q:(cx+u*c-v*s,cy+u*s+v*c,z+q); KEP.append((cx,cy,max(w,d)*.72+2)); W=[(.80,.74,.60),(.62,.72,.66),(.82,.82,.80),(.72,.52,.40),(.55,.66,.74),(.84,.72,.42)]; col=col or W[G9.integers(6)]
    def bx(m,u0,u1,v0,v1,z0,z1,cl=(1,1,1)): V=[f(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))]; B.add(m,V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],None,cl)
    bx('wall',-d/2,d/2,-w/2,w/2,-1.2,h,col); n=n or max(1,round(w/4.2)); q=w/n
    for k in range(n):
        v0=-w/2+k*q; bx('wall',d/2,d/2+.12,v0-.10,v0+.10,0,h,(.86,.85,.82)); bx('rolling' if G9.random()<.55 else 'hitamk',d/2,d/2+.05,v0+.35,v0+q-.35,.1,2.5); [bx('celah',d/2+.05,d/2+.07,v0+.35,v0+q-.35,zz_,zz_+.03) for zz_ in np.arange(.4,2.5,.3)]; bx('kayutua',d/2+.3,d/2+1.1,v0+.6,v0+q-1.2,0,.85)
    for k in range(n):
        v0=-w/2+k*q
        if G9.random()<.62: r_=int(G9.integers(10)); B.add('papan',[f(d/2+.16,v0+.3,2.55),f(d/2+.16,v0+q-.3,2.55),f(d/2+.16,v0+q-.3,3.1),f(d/2+.16,v0+.3,3.1)],[(0,1,2,3)],[[(0,1-(r_+1)/10),(1,1-(r_+1)/10),(1,1-r_/10),(0,1-r_/10)]])
        for _ in range(int(G9.integers(4,10))): u,v,t_=G9.uniform(.35,.95),G9.uniform(v0+.7,v0+q-1.3),G9.uniform(.14,.34); bx(WR[G9.integers(len(WR))],d/2+u,d/2+u+.22,v,v+.24,.85,.85+t_)
        for _ in range(int(G9.integers(1,4))): v=G9.uniform(v0+.5,v0+q-.6); bx(WR[G9.integers(len(WR))],d/2+1.25,d/2+1.6,v,v+.45,0,.32)
    for sg in (-1,1):
        for u in np.arange(-d/2+1.5,d/2-1,3.2): bx('winglass',u,u+1.1,min(sg*w/2,sg*(w/2+.03)),max(sg*w/2,sg*(w/2+.03)),1.1,2.3); bx('gputih',u-.08,u+1.18,min(sg*w/2,sg*(w/2+.06)),max(sg*w/2,sg*(w/2+.06)),1.0,1.1)
    if G9.random()<.5: p=f(-d/2-1.,w*.25,0); [cap(B,'rangkab',(p[0]+a_,p[1]+b_,p[2]-.5),(p[0]+a_,p[1]+b_,p[2]+3.2),.05,.05,6) for a_ in (-.5,.5) for b_ in (-.5,.5)]; B.cyl('oranye',p[0],p[1],.62,.62,p[2]+3.2,p[2]+4.5,16); B.cyl('oranye',p[0],p[1],.62,.18,p[2]+4.5,p[2]+4.7,16)
    V=[f(d/2-.1,-w/2-.3,h-.35),f(d/2-.1,w/2+.3,h-.35),f(d/2+2.3,w/2+.3,h-.85),f(d/2+2.3,-w/2-.3,h-.85)]; B.add('roof',V,[(0,1,2,3)],[[(0,0),(w,0),(w,2.4),(0,2.4)]],tuple(v*1.25 for v in atap)); [cap(B,'kayutua',f(d/2+2.2,v,0),f(d/2+2.2,v,h-.85),.05,.05,6) for v in np.linspace(-w/2,w/2,n+1)]
    B.hip(cx,cy,*((d,w) if d>w else (d,w)),z+h,min(w,d)*.24,a,atap,.5) if d>=w else B.hip(cx,cy,w,d,z+h,d*.24,a+math.pi/2,atap,.5)
toko(186,-722,10,9,180+12,MR); [toko(*q,a) for *q,a in ((172,-870,8,7,6,CK),(174,-886,8,7,6,MR),(176,-903,9,7,6,AB),(178,-918,8,7,6,CK),(150,-958,22,26,6,MR),(190,-1030,10,8,6,CK),(192,-1045,9,8,6,MR),(195,-1092,9,8,6,MR),(70,-862,14,34,20,AB),(38,-888,16,44,18,AB),(112,-862,12,16,18,AB))]
# masjid kecil berkubah di tepi danau
z=float(tinggi(332,-752)[0]); B.obox('wall',332,-752,16,16,z-1,z+5,.1,(.84,.84,.78)); B.obox('gputih',332,-752,17,17,z+5,z+5.5,.1); bola(B,'green',332,-752,z+6.2,3.6,32,16,-.3,1.,1.,.2); [B.cyl('gputih',332+a*7.5,-752+b*7.5,.6,.5,z,z+9,12) for a in (-1,1) for b in (-1,1)]; [bola(B,'green',332+a*7.5,-752+b*7.5,z+9.3,.8,14,8,-.3) for a in (-1,1) for b in (-1,1)]; KEP.append((332,-752,16))
# SPBU Km 7 di sudut Jl. Pelopor (foto tempat Google Maps Jun 2025 & satelit): kanopi merah-putih miring ke tengah, tiang putih, totem, toko kecil
z=ZSP+.03; aS=.27; cS,sS=math.cos(aS),math.sin(aS); fS=lambda u,v,q=0.:(17+u*cS-v*sS,67+u*sS+v*cS,z+q)
def bS(m,u0,u1,v0,v1,z0,z1): B.add(m,[fS(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)])
MT['spbu']=kain('spbu',(1,1,1),GP+'spbu',True,.06); MT['mspbu']=mat('mspbu',(.62,.03,.035),.35,coat=.4); MT['hijaul']=mat('hijaul',(.05,.22,.09),.6)
bS('betonp',-25,26,-19,17,-.9,0); [bS('celah',-25,26,v,v+.03,0,.004) for v in range(-14,16,5)]; [bS('celah',u,u+.03,-19,17,0,.004) for u in range(-20,25,5)]
for k in range(12): a,c=k/12,(k+1)/12; B.add('betonp',[pj(-86+40*a,4.95,-.01),pj(-86+40*c,4.95,-.01),fS(-24.9,17-36*c,-.01),fS(-24.9,17-36*a,-.01)],[(0,1,2,3)])      # jalan masuk dari jalan raya
for sg in (-1,1):      # dua bidang atap miring naik ke tepi
    V=[fS(-10.6,0,4.75),fS(10.6,0,4.75),fS(11.5,sg*6.2,5.55),fS(-11.5,sg*6.2,5.55)]; B.add('gputih',V,[(0,1,2,3)]); V=[fS(-10.6,0,5.0),fS(10.6,0,5.0),fS(11.5,sg*6.2,6.0),fS(-11.5,sg*6.2,6.0)]; B.add('sengp',V,[(0,1,2,3)])
    B.add('mspbu',[fS(-11.5,sg*6.2,5.5),fS(11.5,sg*6.2,5.5),fS(11.9,sg*6.5,6.25),fS(-11.9,sg*6.5,6.25)],[(0,1,2,3)]); W_0=[(-3.4,5.62),(3.4,5.62),(3.5,6.12),(-3.5,6.12)]; W_0=W_0 if sg<0 else [(-u,q) for u,q in W_0]
    B.add('spbu',[fS(u,sg*(6.34+(q-5.62)*.4),q) for u,q in W_0],[(0,1,2,3)],[[(0,.75),(1,.75),(1,1),(0,1)]])
for sg in (-1,1): B.add('mspbu',[fS(sg*11.5,-6.2,5.5),fS(sg*10.6,0,4.7),fS(sg*11.5,6.2,5.5),fS(sg*11.9,6.5,6.25),fS(sg*11.1,0,5.5),fS(sg*11.9,-6.5,6.25)],[(0,1,4,5),(1,2,3,4)])
for u in (-7.5,0,7.5):
    for v in (-2.2,2.2): bS('gputih',u-.19,u+.19,v-.19,v+.19,0,5.1)
    bS('kuningcat',u-.75,u+.75,-3.7,3.7,0,.06); bS('betonp',u-.65,u+.65,-3.6,3.6,0,.2); bS('mspbu',u-.35,u+.35,-3.5,3.5,2.7,3.1)
    for v in (-1.0,1.0): bS('mspbu',u-.28,u+.28,v-.5,v+.5,.2,1.15); bS('gputih',u-.28,u+.28,v-.5,v+.5,1.15,1.95); bS('winglass',u-.30,u+.30,v-.32,v+.32,1.35,1.75); [cap(B,'hitamk',fS(u+k*.3,v+.4,1.3),fS(u+k*.42,v+.55,.55),.02,.02,6) for k in (-1,1)]
# toko & kantor kecil beratap merah di utara
bS('gputih',6,24,10.5,16.5,0,3.0); bS('mspbu',5.6,24.4,10.1,16.9,3.0,3.9); [bS('winglass',u,u+2.2,10.42,10.5,.5,2.5) for u in np.arange(7,23,3.)]; bS('mspbu',6,24,10.44,10.5,0,.45)
# totem harga di sudut dekat simpang
tx,ty=-5.2,47.; B.obox('mspbu',tx,ty,2.3,.5,z-.6,z+7.6,1.25); ct,st=math.cos(1.25),math.sin(1.25)
for sg in (-1,1): g_t=lambda u,q:(tx+u*ct-sg*.262*st*-1*-1,ty+u*st+sg*.262*ct,z+q); u_=1.12*sg; B.add('spbu',[g_t(u_,.4),g_t(-u_,.4),g_t(-u_,7.5),g_t(u_,7.5)],[(0,1,2,3)],[[(0,0),(.32,0),(.32,.74),(0,.74)]])
# pulau taman bercat hijau bertepi putih (bak tangki)
for r,m,h in ((1.,'gputih',.30),(.93,'hijaul',.32)): V=[(-1+5.6*r*math.cos(t_)*.95+1.3*r*math.sin(t_)*.3,40.5+2.2*r*math.sin(t_)+5.6*r*math.cos(t_)*.38,z+h) for t_ in np.linspace(0,2*math.pi,28,endpoint=False)]; B.add(m,V+[(x,y,z-.6) for x,y,_ in V],[tuple(range(28))]+[(i,i+28,(i+1)%28+28,(i+1)%28) for i in range(28)])
KEP.extend(((17,68,30),(-2,42,8)))
# tiang listrik + kabel sisi barat, lampu jalan dua lengan di median
def kabel(a,c,sag,r=.012):
    a,c=np.array(a),np.array(c); P=[a+(c-a)*t-np.array([0,0,4*sag*t*(1-t)]) for t in np.linspace(0,1,9)]; tabung(B,'hitamk',[tuple(p) for p in P],r,4)
pr=None
for s in np.arange(-180,780,42.):
    s=-21. if -20<s<-5 else s; p=np.array(pj(s,-12.5 if s>-20 else -9.5)); t=float(jalan(s)[3]); n=np.array([-math.sin(t),math.cos(t),0]); B.cyl('betonp',p[0],p[1],.15,.09,p[2]-.5,p[2]+9.5,10); tp=[p+n*o+np.array([0,0,z_]) for o,z_ in ((-.9,9.25),(0,9.65),(.9,9.25),(0,8.0),(.1,7.6))]; cap(B,'rangkab',tuple(p+n*-1+np.array([0,0,9.05])),tuple(p+n*1+np.array([0,0,9.05])),.05,.05,6)
    [B.cyl('gcokelat',q[0],q[1],.05,.05,q[2]-.2,q[2],8) for q in tp[:3]]
    if pr is not None: [kabel(a,c,.55+.1*i) for i,(a,c) in enumerate(zip(pr,tp))]
    pr=tp
for s in np.arange(14,1380,34.):
    if 780<s<838: continue
    p=np.array(pj(s,0,.2)); t=float(jalan(s)[3]); n=np.array([-math.sin(t),math.cos(t),0]); cap(B,'rangkab',tuple(p),tuple(p+[0,0,7.2]),.09,.06,10)
    for sg in (-1,1): P=[p+n*sg*o+np.array([0,0,h]) for o,h in ((0,7.2),(.12,7.9),(.5,8.45),(1.1,8.75),(2.2,8.95))]; tabung(B,'rangkab',[tuple(q) for q in P],.045,8); e=P[-1]; cap(B,'hitamk',tuple(e),tuple(e+n*sg*.75+np.array([0,0,.10])),.07,.05,8)
# rambu panah biru di ujung median (menghadap kedatangan)
p=pj(-5.6,0,.1); q_=AG; cap(B,'gputih',p,(p[0],p[1],p[2]+2.6),.035,.035,8); c_=np.array([p[0]-.05*math.sin(-q_),p[1]+.06,p[2]+2.5]); ex=np.array([math.cos(AG),math.sin(AG),0]); N=32; rr=lambda r,y:[tuple(c_+ex*r*math.cos(2*math.pi*k/N)+np.array([0,y,r*math.sin(2*math.pi*k/N)])) for k in range(N)]; MT['rambub']=mat('rambub',(.01,.07,.42),.4); B.add('gputih',rr(.38,.0),[tuple(range(N))]); B.add('rambub',rr(.35,.01),[tuple(range(N))])
pn=[(-.05,.22),(.05,.22),(.05,-.02),(.16,.07),(.0,-.24),(-.16,.07),(-.05,-.02)]; kr=math.radians(-45); B.add('gputih',[tuple(c_+ex*(x*math.cos(kr)-z_*math.sin(kr))+np.array([0,.02,x*math.sin(kr)+z_*math.cos(kr)])) for x,z_ in pn],[tuple(range(7))])
B.build('kota')
exec(compile(open(D1+'/kantor.py').read(),'kantor','exec'))
exec(compile(open(D1+'/lapangan.py').read(),'lapangan','exec'))
exec(compile(open(D1+'/terminal.py').read(),'terminal','exec'))
exec(compile(open(D1+'/sekitar.py').read(),'sekitar','exec'))
# ---------- tumbuhan ----------
KP=np.array(KEP); G7=np.random.default_rng(17)
def kosong(x,y,jl_=11.5):
    d,i=dekat(x,y); ok=(d>jl_)&(kotak(x,y,204,452,-994,-795)>2)&(np.hypot(x-TUGU[0],y-TUGU[1])>18)&(kotak(x,y,-170,46,-745,-505)>0)
    for P in DANAU: ok&=~dalam(x,y,P)
    for cx,cy,r in KP: ok&=np.hypot(x-cx,y-cy)>r
    for a,b,w in (((-2,12),(290,120),7),((-8,12),(-130,-42),6),((178,-814),(-60,-870),7)): a,b=np.array(a,float),np.array(b,float); u=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/((b-a)@(b-a)),0,1); ok&=np.hypot(x-a[0]-u*(b[0]-a[0]),y-a[1]-u*(b[1]-a[1]))>w
    kk=kotak(x,y,448,800,-1560,-845)<0; ok&=~kk|((jkantor(x,y)>3)&(kotak(x,y,452,634,-1000,-850)>0)&(kotak(x,y,450,505,-1524,-1318)>0)&(G7.random(len(x))<.55)); ok&=(jkantor(x,y)>3)&jlap(x,y)&jterm(x,y)&jsek(x,y)
    return ok&~((np.abs(y+1080)<280)&(np.abs(x-433)<11))
def sebar(nx0,nx1,ny0,ny1,sp):
    xx,yy=np.meshgrid(np.arange(nx0,nx1,sp),np.arange(ny0,ny1,sp)); return xx.ravel()+G7.uniform(-.45,.45,xx.size)*sp,yy.ravel()+G7.uniform(-.45,.45,xx.size)*sp
nt=0
for a,b,k,v in ((35.2,-220.4,0,.8),(20.3,-230.8,1,.6),(12.9,-240.2,2,.55),(.5,-239,0,.6),(37,-234,1,.45)): inst((MANGGA,KETAPANG,NANGKA)[k],(a,b,ZTM),k*2.1,v)      # pohon halaman terminal
x,y=sebar(-255,555,-1240,125,6.2); k=kelas(x,y); ok=kosong(x,y)&((k==2)|((k==1)&(G7.random(len(x))<.22))|((k==0)&(G7.random(len(x))<.015))); x,y,k=x[ok],y[ok],k[ok]; z=tinggi(x,y); dj=dekat(x,y)[0]
for a,b,c,d in zip(x,y,z,dj):
    u=G7.random(); sawit=(a>60 and b>10) or (a>640 and b>-1300) or (a>150 and b>-130)
    o=PALMS[G7.integers(3)] if sawit else ((MANGGA,KETAPANG,JATI,NANGKA)[G7.integers(4)] if d<60 or u<.25 else TREES[G7.integers(3)]); inst(o,(a,b,c-.25),G7.random()*6.28,G7.uniform(.55,.8) if sawit else G7.uniform(.75,1.35)); nt+=1
x,y=sebar(-740,940,-1850,640,13.); ok=kosong(x,y,16)&(kotak(x,y,-255,555,-1240,125)>0); x,y=x[ok],y[ok]
for a,b,c in zip(x,y,tinggi(x,y)): dk=448<a<800 and -1560<b<-845; inst((MANGGA,KETAPANG,NANGKA)[G7.integers(3)] if dk else PALMS[G7.integers(3)] if 640<a and -1300<b<-780 else TREES[G7.integers(3)],(a,b,c-.3),G7.random()*6.28,G7.uniform(.8,1.2) if dk or 640<a and -1300<b<-780 else G7.uniform(1.5,2.3)); nt+=1
for _ in range(5200): a=G7.random()*6.283; r=G7.uniform(900,2300); inst(TREES[G7.integers(3)],(100+r*math.cos(a),-600+r*math.sin(a),-22),G7.random()*6.28,G7.uniform(2.5,4.)) if not(-740<100+r*math.cos(a)<940 and -1850<-600+r*math.sin(a)<640) else None
def perdu(seed,cols,n=2600):
    g=np.random.default_rng(seed); b=Batch()
    for i in range(n):
        d=g.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2]); p=d*np.array([.5,.5,.6])*g.uniform(.72,1.06); nn=d+g.normal(0,.5,3); nn/=np.linalg.norm(nn); t=np.cross(nn,[.3,.2,1]); t/=np.linalg.norm(t); q=np.cross(nn,t); s=g.uniform(.03,.06); c=np.array(cols[g.integers(len(cols))])*g.uniform(.75,1.25); b.add('leaf',[tuple(p-t*s),tuple(p-q*s*.5),tuple(p+t*s),tuple(p+q*s*.5)],[(0,1,2,3)],None,tuple(c))
    return b.build(f'perdu{seed}',False)
def rumpun(seed,n=150,h=.34,r=.34):
    g=np.random.default_rng(seed); b=Batch()
    for _ in range(n): a=g.random()*6.283; d=r*g.random()**.5; x,y=d*math.cos(a),d*math.sin(a); q=g.random()*6.283; l=h*g.uniform(.5,1.15); c,s=math.cos(q),math.sin(q); w=.007; m=g.uniform(.15,.7)*l; cc=np.array(((.07,.22,.02),(.12,.32,.03),(.18,.38,.05))[g.integers(3)])*g.uniform(.8,1.2); b.add('leaf',[(x+s*w,y-c*w,0),(x-s*w,y+c*w,0),(x+.35*m*c-s*w*.8,y+.35*m*s+c*w*.8,.6*l),(x+.35*m*c+s*w*.8,y+.35*m*s-c*w*.8,.6*l),(x+m*c,y+m*s,l)],[(0,1,2,3),(3,2,4)],None,tuple(cc))
    return b.build(f'rumput{seed}',False)
HJ=[(.06,.20,.02),(.10,.28,.03),(.17,.36,.05)]; PD=[perdu(1,HJ),perdu(2,HJ[:2]+[(.60,.03,.05)]),perdu(3,HJ+[(.40,.42,.03)])]; RP=[rumpun(60+k) for k in range(4)]
for s in np.arange(6,1380,.95):      # median: pagar tanaman + pohon pucuk muda tiap 6 m
    if 782<s<838: continue
    p=pj(s,G7.uniform(-.12,.12),.16); inst(PD[G7.integers(3)],p,G7.random()*6,G7.uniform(.75,1.0))
for s in np.arange(9,1380,6.):
    if 780<s<840 or (s-14)%34<1.2: continue
    inst((KETAPANG,NANGKA,MANGGA)[G7.integers(3)],pj(s,G7.uniform(-.1,.1),.15),G7.random()*6,G7.uniform(.30,.44))
x=np.r_[G7.uniform(-200,420,9000),G7.uniform(-60,160,8000)]; o=np.where(G7.random(len(x))<.5,1,-1)*(8.6+G7.exponential(3.2,len(x))); o=np.where((x<-8),np.sign(o)*(np.abs(o)-2.6),o); a,b,_z,_=jalan(x,o); z=tinggi(a,b); ok=~((x>-46)&(x<-3))&~((x>-90)&(x<-44)&(o>0))&jterm(a,b)&jlap(a,b)&jsek(a,b); nr=0
for q in np.nonzero(ok)[0]:
    if KP.size and (np.hypot(KP[:,0]-a[q],KP[:,1]-b[q])<KP[:,2]-2).any(): continue
    inst(RP[q%4],(a[q],b[q],z[q]-.03),G7.random()*6,G7.uniform(.8,1.5)); nr+=1
x,y=sebar(-60,260,-760,60,3.4); k=kelas(x,y); d=dekat(x,y)[0]; ok=kosong(x,y,10.2)&(d<75)&((k>0)|(G7.random(len(x))<.12)); x,y=x[ok],y[ok]; z=tinggi(x,y)
for a,b,c in zip(x,y,z): [inst(PD[0 if G7.random()<.8 else 2],(a+G7.uniform(-1,1),b+G7.uniform(-1,1),c-.12),G7.random()*6,G7.uniform(.7,1.25)) for _ in range(2)]
# sabuk trembesi antara lapangan & danau, pohon tepi danau dan pembatas lapangan
for x in np.arange(232,372,8.5): (292<x<308) or inst((MANGGA,KETAPANG,JATI)[G7.integers(3)],(x+G7.uniform(-2,2),-992+G7.uniform(-3,3),ZP-.2),G7.random()*6,G7.uniform(1.15,1.5))
for y in np.arange(-1320,-1012,9.): inst((MANGGA,KETAPANG,NANGKA)[G7.integers(3)],(243+G7.uniform(-5,4),y,float(tinggi(243,y)[0])-.2),G7.random()*6,G7.uniform(.9,1.35)); inst((MANGGA,KETAPANG,JATI)[G7.integers(3)],(410+G7.uniform(-4,4),y,float(tinggi(410,y)[0])-.2),G7.random()*6,G7.uniform(.9,1.35))
for x in (*np.arange(213,289,7.),*np.arange(314,416,7.)): inst((KETAPANG,NANGKA)[G7.integers(2)],(x,-826.5,ZP+.1),G7.random()*6,G7.uniform(.45,.65)); inst(PD[1],(x+3,-826.5,ZP+.1),0,.9)
for y in np.arange(-985,-835,8.): inst((KETAPANG,MANGGA)[G7.integers(2)],(421.5,y,ZP-.1),G7.random()*6,G7.uniform(.5,.75))
print('pohon',nt,'rumput',nr,'benda',len(bpy.data.objects),flush=True)
