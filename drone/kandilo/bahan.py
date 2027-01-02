# bahan kawasan Kandilo; warna diukur dari footage & Street View 2023-2025
TK_='../kandilo/tex/'
def poles(nm,col,rough=.42,**kw): cat_(nm,col,rough,None,**kw)
poles('hijauj',(.012,.300,.130),.40,noda=.30,sela=.35,kd=(.06,.085,.05),warna=.10,tumpul=.012); poles('merahj',(.560,.050,.020),.48,noda=.42,sela=.35,kd=(.13,.05,.035),warna=.14); poles('merahp',(.30,.035,.022),.5,noda=.4); poles('putihj',(.70,.71,.69),.5,noda=.55)
poles('hijaum',(.120,.330,.040),.55,noda=.42,sela=.42,kaki=.4); poles('hijaumt',(.010,.215,.105),.5,noda=.35,sela=.35,kaki=.3); poles('kremp',(.72,.67,.56),.6,noda=.55,sela=.45,kaki=.45,kd=(.15,.13,.10)); poles('marunp',(.27,.045,.038),.5,noda=.35); poles('batub',(.19,.20,.205),.5,noda=.5)
MT['galv']=mat('galv',(.50,.52,.53),.38,metal=.65); MT['tongkang']=halus_mat('tongkang',(.20,.13,.085),(.11,.08,.06),2,.85,.5,20); kotori('tongkang',.9,.5,0); MT['manik']=mat('manik',(.9,.92,.95),.12,spec=1,ealways=.25,ecol=(1,1,1)); MT['kuningr']=mat('kuningr',(.86,.50,.02),.4)
def tekst(nm,tx,ts,rough,**kw): MT[nm]=mat(nm,(1,1,1),rough,tex=TK_+tx,ts=ts,**kw)
tekst('kubahm','kubah_mtq',1,.28,coat=.35); kotori('kubahm',.35,.2,0,(.06,.08,.05),0,.08); tekst('kubahe','kubah_emas',1,.25,coat=.4); tekst('motifk','motif_kaki',1,.4); tekst('anyam','anyam',1,.45); kotori('anyam',.25,.2,0); tekst('pitam','pita_menara',1,.4); tekst('namap','nama_plaza',1,.5)
def huruf_mat(nm,c,mot):      # cat mobil mengilap + motif bunga di separuh bawah
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); t=s.tex(TK_+'motif_huruf',(.17,1),True); k=s.mixc(t.outputs[0],c,mot) if mot else None; (s.l(k,b.inputs['Base Color']) if mot else setattr(b.inputs['Base Color'],'default_value',(*c,1))); b.inputs['Roughness'].default_value=.30; b.inputs['Coat Weight'].default_value=.45; b.inputs['Coat Roughness'].default_value=.08; MT[nm]=s.finish(b.outputs[0]); kotori(nm,.16,.22,0,tumpul=.02,warna=.05)
for nm,c,mot in (('hI',(.47,.60,.035),(.75,.42,.02)),('hO',(.58,.008,.018),None),('hL',(.84,.155,.012),None),('hP',(.010,.265,.060),(.84,.40,.02)),('hA',(.86,.56,.010),(.80,.11,.02)),('hS',(.010,.085,.46),(.80,.55,.05)),('hE',(.60,.010,.025),(.86,.50,.02)),('hR',(.46,.62,.030),(.84,.20,.02))): huruf_mat(nm,c,mot)
def ubin_(nm,c0,c1,uk,nat,rough,nb=.5,geser=False,kotor_=.3):      # ubin besar: tiap ubin beda warna sedikit, nat gelap, bekas genangan
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); uv=s.n("ShaderNodeUVMap").outputs[0]; br=s.n("ShaderNodeTexBrick"); br.offset=.5 if geser else 0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=uk[0]; br.inputs['Row Height'].default_value=uk[1]; br.inputs['Mortar Size'].default_value=nat; br.inputs['Mortar Smooth'].default_value=.1; br.inputs['Color1'].default_value=(*c0,1); br.inputs['Color2'].default_value=(*c1,1); br.inputs['Mortar'].default_value=(*[v*.34 for v in c0],1); s.l(uv,br.inputs[0]); s.l(br.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; bp=s.n("ShaderNodeBump",invert=True); bp.inputs['Strength'].default_value=nb; bp.inputs['Distance'].default_value=.006; s.l(br.outputs[1],bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); MT[nm]=s.finish(b.outputs[0]); kotori(nm,kotor_,.3,0,(.13,.125,.11),0,.10,kasar=.14)
ubin_('andesit',(.235,.232,.225),(.165,.166,.168),(.60,.30),.006,.62,.5,True,.55); ubin_('betonk',(.40,.385,.35),(.33,.32,.295),(3.,3.),.010,.8,.5,False,.9); ubin_('ubinp',(.80,.80,.78),(.73,.735,.73),(.80,.80),.005,.16,.4,False,.35); ubin_('ubinmt',(.84,.825,.78),(.79,.775,.73),(.60,.60),.006,.22,.3,False,.45); ubin_('terakota',(.62,.33,.19),(.54,.285,.165),(.40,.40),.007,.42,.4,False,.55); ubin_('ubinkr',(.70,.55,.36),(.64,.49,.315),(.50,.50),.006,.35,.4,False,.4); ubin_('pemandu',(.74,.50,.055),(.62,.42,.07),(.35,.35),.012,.55,.6,False,.5); ubin_('pavingb',(.25,.245,.235),(.19,.187,.182),(.9,.45),.010,.75,.6,True,.8)
s=M('medali'); b=s.n("ShaderNodeBsdfPrincipled"); t=s.tex(TK_+'medali',1,True); s.l(s.mixc(t.outputs[0],(.82,.805,.76),(.055,.27,.215)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.22; MT['medali']=s.finish(b.outputs[0]); kotori('medali',.4,0,0,(.13,.125,.11),0,.1)
def rumput_():      # lapangan bola: rumput belang, sedikit tanah gundul di tempat ramai
    s=M('rumputl'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; c=s.mixc(_nz(s,g,.10,6,.28,.72,rg=.65),(.046,.098,.020),(.100,.150,.034)); c=s.mixc(1,c,s.mixc(_nz(s,g,7,6,.25,.75,rg=.75),(.50,.55,.45),(1.45,1.4,1.25)),'MULTIPLY'); c=s.mixc(s.math('MULTIPLY',_nz(s,g,.055,6,.50,.72,rg=.7),.8),c,(.20,.15,.085)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.15; bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.05; s.l(_nz(s,g,16,5,.2,.8,rg=.8),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['rumputl']=rumput_(); MT['aspalk']=aspal_('aspalk',(.070,.069,.070),(.098,.096,.093))
def jala_(nm,uk,tb,kol=(.5,.52,.53)):      # anyaman kawat tembus pandang
    s=M(nm); uv=s.n("ShaderNodeUVMap").outputs[0]; sp=s.n("ShaderNodeSeparateXYZ"); s.l(uv,sp.inputs[0]); a=s.math('MAXIMUM',*[s.math('LESS_THAN',s.math('FRACT',s.math('DIVIDE',sp.outputs[k],uk)),tb) for k in (0,1)]); b=s.n("ShaderNodeBsdfPrincipled"); b.inputs['Base Color'].default_value=(*kol,1); b.inputs['Metallic'].default_value=.6; b.inputs['Roughness'].default_value=.4; t=s.n("ShaderNodeBsdfTransparent"); m=s.n("ShaderNodeMixShader"); s.l(a,m.inputs[0]); s.l(t.outputs[0],m.inputs[1]); s.l(b.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
MT['jalak']=jala_('jalak',.10,.07); MT['jalah']=jala_('jalah',.14,.06,(.05,.24,.12))
def balok(b,m,P,Q,w,h,atas=(0,0,1)):      # batang persegi dari P ke Q: w = lebar mendatar, h = tinggi penampang
    P,Q=np.array(P,float),np.array(Q,float); d=Q-P; L=np.linalg.norm(d); d/=L+1e-9; s_=np.cross(d,atas); n_=np.linalg.norm(s_); s_=np.array((1.,0,0)) if n_<1e-4 else s_/n_; t_=np.cross(s_,d); s_,t_=s_*w/2,t_*h/2
    V=[tuple(p+a*s_+c*t_) for p in (P,Q) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))]; U=[(0,0),(L,0),(L,h),(0,h)]; b.add(m,V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)],[U]*6)
def datar(b,m,P,z,sudut=0.,asal=(0,0)):      # lantai poligon dengan UV meter searah bangunan
    c,s_=math.cos(sudut),math.sin(sudut); A=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])); P=P if A>0 else P[::-1]; b.add(m,[(x,y,z) for x,y in P],[tuple(range(len(P)))],[[((x-asal[0])*c+(y-asal[1])*s_,-(x-asal[0])*s_+(y-asal[1])*c) for x,y in P]])
def tepi_p(b,m,P,z0,z1): A=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])); P=P if A>0 else P[::-1]; [b.quad(m,(*p,z0),(*q,z0),(*q,z1),(*p,z1)) for p,q in zip(P,P[1:]+P[:1])]
KB_=[]      # semua garis kanstin, untuk memeriksa kendaraan lewat hitungan
def kanstin_bw(b,P,z,tg=.20,lb=.24,pj=.62,hp=True):      # kanstin hitam-putih menyusuri garis P
    P=np.asarray(P,float)[:,:2]; KB_.append(P); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(1,int(s_[-1]/pj)); X=np.column_stack([np.interp(np.linspace(0,s_[-1],n+1),s_,P[:,k]) for k in (0,1)])
    for i,(p,q) in enumerate(zip(X[:-1],X[1:])): c=(p+q)/2; a=math.atan2(*(q-p)[::-1]); b.obox(('kanstin','hitamc')[i%2] if hp else 'kanstin',*c,np.linalg.norm(q-p)-.012,lb,z-.1,z+tg*R.uniform(.96,1.03),a)
def jejer(P,st):      # titik & arah tiap st meter sepanjang garis
    P=np.asarray(P,float)[:,:2]; s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; o=[]
    for q in np.arange(st/2,s_[-1],st): p,r=[np.array([np.interp(q+e,s_,P[:,k]) for k in (0,1)]) for e in (-.3,.3)]; t=(r-p)/np.linalg.norm(r-p); o.append(((p+r)/2,t))
    return o
def geser(P,d):      # garis sejajar, d ke kiri arah garis
    P=np.asarray(P,float)[:,:2]; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return P+np.column_stack([-t[:,1],t[:,0]])*d
def pju(b,x,y,a,ganda=True,h=9.,z=0):      # lampu jalan galvanis berlengan lengkung
    b.obox('kanstin',x,y,.42,.42,z,z+.25,a); b.cyl('galv',x,y,.10,.055,z+.2,z+h-1.1,12)
    for s_ in ((-1,1) if ganda else (1,)):
        E=[(x+s_*2.0*math.sin(q)*math.cos(a),y+s_*2.0*math.sin(q)*math.sin(a),z+h-1.2+1.25*(1-math.cos(q*1.0))*1.0+.55*math.sin(q)) for q in np.linspace(0,1.35,8)]; [cap(b,'galv',p,q,.045,.04,7) for p,q in zip(E[:-1],E[1:])]; e=E[-1]; b.obox('batub',e[0]+s_*.34*math.cos(a),e[1]+s_*.34*math.sin(a),.78,.27,e[2]-.04,e[2]+.07,a); b.obox('lampup',e[0]+s_*.36*math.cos(a),e[1]+s_*.36*math.sin(a),.5,.18,e[2]-.055,e[2]-.03,a)
def semak_kotak():      # perdu dipangkas kotak: ribuan daun kecil di kulit balok
    g=np.random.default_rng(3); b=Batch(); b.box('hijaumt' if 0 else 'tanaht',-.62,.62,-.34,.34,0,.50)
    for i in range(3600):
        q=g.uniform(-1,1,3); k=g.choice(3,p=(.22,.38,.40)); q[k]=np.sign(q[k]) if k<2 else 1; p=np.array((q[0]*.72,q[1]*.44,.34+q[2]*.33))+g.normal(0,.03,3); d=g.normal(0,1,3); d/=np.linalg.norm(d); e=np.cross(d,g.normal(0,1,3)); e/=np.linalg.norm(e)+1e-6; l=g.uniform(.04,.07); c=np.array((.085,.23,.03))*g.uniform(.5,1.5); b.add('leaf',[tuple(p-d*l),tuple(p+e*l*.45),tuple(p+d*l),tuple(p-e*l*.45)],[(0,1,2,3)],None,tuple(c))
    return b.build('semak_kotak',False)
SEMAK_K=semak_kotak()
