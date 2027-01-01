# keramaian tempat wisata: parkiran mobil & motor, warung, tenda, dan pengunjung dengan kegiatan masing-masing (di-exec dari scene.py)
_h=open(D0+'/hidup_aset.py').read(); i0=_h.index('def cap('); exec(compile(_h[i0:_h.index('\ndef ',i0+5)],'cap','exec'))
MT['putihcat']=mat('putihcat',(.85,.86,.87),.4); MT['tikar']=m_jalan('tikar',(.10,.28,.22),(.30,.46,.34),(.55,.55,.45)); MT['kursi']=m_kain('kursi',.15)
# ---------- motor asli (drone/penajam/motor.py) & mobil Daihatsu (drone/mobil, hasil bake_cars.py) ----------
_h=open(D0+'/penajam/motor.py').read(); exec(compile(_h[:_h.index('# manusia')].replace("z=np.load(D0+f'/tex/motor_{n}.npz')","z={k:v for k,v in np.load(D0+f'/tex/motor_{n}.npz').items()}"),'motor','exec'))
JMB=[]; WARNA=dict(rocky=[(.86,.50,.02),(.62,.02,.03),(.86,.87,.88)],sigra=[(.86,.87,.88),(.45,.46,.48),(.03,.03,.035),(.42,.03,.03)],ayla=[(.62,.02,.03),(.86,.87,.88),(.86,.42,.02)],granmax=[(.86,.87,.88),(.03,.03,.035)]); RC_={}
for n in WARNA:
    if not os.path.exists(D0+f'/mobil/{n}.json'): print('mobil belum ada:',n); continue
    with bpy.data.libraries.load(D0+f'/mobil/{n}.blend') as (a_,b_): b_.objects=list(a_.objects)
    for m in {m for o in b_.objects for m in o.data.materials if m}:
        for q_ in (m.node_tree.nodes if m.node_tree and any(x.type=='OBJECT_INFO' for x in m.node_tree.nodes) else ()):
            if q_.type=='BSDF_PRINCIPLED': q_.inputs['Coat Weight'].default_value=1; q_.inputs['Coat Roughness'].default_value=.02
    ob={o.name.split('.')[0]:o for o in b_.objects}; j_=json.load(open(D0+f'/mobil/{n}.json')); RC_[n]=dict(body=ob[n+'_body'],w=[ob[f'{n}_w{k}'] for k in range(4)],pos=j_['wheels'],r=j_['r'])
def mobil(n,M_,k=0,put=0.):
    if n not in RC_: return
    c=RC_[n]; kol=WARNA[n][k%len(WARNA[n])]; r=[]
    for o_,p_ in [(c['body'],(0,0,0))]+list(zip(c['w'],c['pos'])): o=bpy.data.objects.new('mob',o_.data); COL.objects.link(o); o.color=(*kol,1); o.matrix_world=M_@Matrix.Translation(p_)@Matrix.Rotation(put,4,'Y'); r.append(o)
    return r
def dudukan(u,v,a,z=None): x,y=xy(u,v); return Matrix.Translation((x,y,zt(x,y) if z is None else z))@Matrix.Rotation(a,4,'Z')
AHU=sud; AHV=sud-math.pi/2 if md.AV@np.array([math.cos(sud-math.pi/2),math.sin(sud-math.pi/2)])>0 else sud+math.pi/2      # arah u dan v di dunia
zp=md.ZPK+.06; pb_=Batch(); LP=md.PK
pb_.quad('cor',*[(*xy(u_,v_),zp) for u_,v_ in ((LP[0],LP[2]),(LP[1],LP[2]),(LP[1],LP[3]),(LP[0],LP[3]))],[(0,0),(LP[1]-LP[0],0),(LP[1]-LP[0],LP[3]-LP[2]),(0,LP[3]-LP[2])])
for k in range(9): u_=LP[0]+.4+k*2.55; pb_.quad('putihcat',*[(*xy(a_,b_),zp+.006) for a_,b_ in ((u_-.04,-19.8),(u_+.04,-19.8),(u_+.04,-15.4),(u_-.04,-15.4))],[(0,0)]*4)
pb_.build('lantai_parkir'); DRT=[('sigra',0),('rocky',0),('ayla',0),('sigra',3),None,('granmax',0),('rocky',2),('ayla',2)]
for k,q in enumerate(DRT):
    if q: mobil(q[0],dudukan(LP[0]+1.7+k*2.55+g5.normal(0,.07),-17.6+g5.normal(0,.15),(AHV if k%3 else AHV+math.pi)+g5.normal(0,.02),zp),q[1])
MTN=[('nmax',''),('scoopy','b'),('vario',''),('stylo',''),('scoopy',''),('vario','b'),('nmax','b')]
MOTORP=[(LP[0]+.9+k*.86,-8.4) for k in range(22) if k not in (7,15)]
for k,(u_,v_) in enumerate(MOTORP): x,y=xy(u_,v_+g5.normal(0,.08)); motor(*[MTN[(k*3+k//5)%7][0]],x,y,zp,(AHV+math.pi if k%4 else AHV)+.30+g5.normal(0,.05),MTN[(k*3+k//5)%7][1])
def jalanM(s,jalur=0.,arah=-1):
    s=min(max(s,8),len(JL)-9); i=int(s); f=s-i; p=JL[i]*(1-f)+JL[i+1]*f; t=(JL[i+6]-JL[i-6])*(1-f)+(JL[i+7]-JL[i-5])*f; t=t*arah/np.linalg.norm(t); n=np.array([-t[1],t[0]]); z=JZ[i]*(1-f)+JZ[i+1]*f+.05; return Matrix.Translation((p[0]+n[0]*jalur,p[1]+n[1]*jalur,z))@Matrix.Rotation(math.atan2(t[1],t[0]),4,'Z')@Matrix.Rotation(-math.atan((JZ[i+2]-JZ[i-2])/4*arah),4,'Y')
for s_,j_,n_,k_,ar_ in ((650,-2.5,'sigra',1,1),(643,-2.5,'ayla',1,1),(636,-2.5,'rocky',1,1)): mobil(n_,jalanM(s_,j_,ar_),k_)      # parkir di bahu jalan
for k in range(6): x,y=xy(-99.3+k*.85,3.5); motor(MTN[k][0],x,y,zt(x,y)+.02,AHV+.25+g5.normal(0,.05),MTN[k][1])
# ---------- baju beda-beda: warna atasan diatur warna objek (h,s,v) ----------
for m in list(bpy.data.materials):
    if m.name.split('.')[0].endswith(('kain','hijab')) and m.name[:4] in('tamu','ngop','jual','naik') and m.node_tree:
        t_=m.node_tree; bs=next(q for q in t_.nodes if q.type=='BSDF_PRINCIPLED'); i_=bs.inputs['Base Color']
        if not i_.links: continue
        src=i_.links[0].from_socket; h=t_.nodes.new('ShaderNodeHueSaturation'); oi=t_.nodes.new('ShaderNodeObjectInfo'); sp=t_.nodes.new('ShaderNodeSeparateColor'); tc=t_.nodes.new('ShaderNodeTexCoord'); sz=t_.nodes.new('ShaderNodeSeparateXYZ'); gt=t_.nodes.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.53; l_=t_.links.new
        if 'hijab' in m.name:      # warna jilbab berbeda dari baju
            a_=t_.nodes.new('ShaderNodeMath'); a_.operation='MULTIPLY_ADD'; a_.inputs[1].default_value=3.7; a_.inputs[2].default_value=.31; b2_=t_.nodes.new('ShaderNodeMath'); b2_.operation='FRACT'; l_(sp.outputs[0],a_.inputs[0]); l_(a_.outputs[0],b2_.inputs[0]); hv=b2_.outputs[0]
        else: hv=sp.outputs[0]
        l_(oi.outputs['Color'],sp.inputs[0]); l_(src,h.inputs['Color']); [l_(sp.outputs[a],h.inputs[b_]) for a,b_ in ((0,'Hue'),(1,'Saturation'),(2,'Value'))]; l_(hv,h.inputs['Hue']); l_(tc.outputs['Generated'],sz.inputs[0]); l_(sz.outputs[2],gt.inputs[0]); l_(gt.outputs[0],h.inputs['Fac']); l_(h.outputs[0],i_)
# ---------- orang ----------
for n in list(ORG):      # versi ringan untuk yang jauh dari kamera
    o=ORG[n].copy(); o.data=o.data.copy(); COL.objects.link(o); d_=o.modifiers.new('d','DECIMATE'); d_.ratio=.16; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); o.modifiers.clear(); o.data=me; COL.objects.unlink(o); ORG[n+'~']=o
lap('mobil motor'); OG=[]; PRI=('tamu1','ngopi1','ngopi3','jual1','tamu3'); WAN=('jual2','tamu2','jual2','ngopi2','jual2')
def zl(u,v): x,y=xy(u,v); return max(zt(x,y),float(md.zjalur(u))+.05 if (-UP<u<0 and abs(v)<VP) or (abs(v)<LB and u<0) else -9)
def alat(nama,isi):
    q=Batch(); isi(q); o=q.build(nama,False); return o
HP_=alat('hp',lambda q:(q.box('hitam',-.038,.038,-.006,.004,-.078,.078),q.box('sel',-.034,.034,.004,.006,-.072,.072)))
GLS=alat('gelas',lambda q:(q.cyl('putih',0,0,.034,.028,0,.085,14),))
TAS=alat('tas',lambda q:(cap(q,'parasut',(0,.17,1.06),(0,.19,1.33),.15,.125,14,1.15,(.04,.10,.22)),cap(q,'parasut',(0,.30,1.04),(0,.30,1.14),.07,.07,10,1.5,(.50,.10,.03))))
def tempel(rg,src,lok,rot=(0,0,0)): o=bpy.data.objects.new(src.name,src.data); COL.objects.link(o); o.parent=rg; o.location=lok; o.rotation_euler=rot; return o
TJS=json.loads(ORG['tamu1']['sendi'])
def org(n,jenis,u,v,ke=None,skala=1.,jalur=None,tas=False,dz=0.):      # ke = titik (u,v) yang dihadapi
    if os.environ.get('ORANG')=='0': return
    x,y=xy(u,v); q=xy(*ke) if ke is not None else (KUB[0],KUB[1]); a=math.atan2(q[1]-y,q[0]-x)+math.pi/2; z=zl(u,v)+dz; r_=min([math.hypot(u-c[0],v-c[1]) for c in KAMUV] or [0]) if jalur is None else 0
    n=n if r_<11 else n+'~'; J=None if not jalur else [(t,*xy(*p)) for t,p in jalur]; rg=hidup(n,x,y,z,a,jenis if jenis in('ngopi','makan','bicara','dengar','masak','meracik') else 'diam',J); g=bpy.data.objects[rg['mesh']]; g.color=(g5.random(),g5.uniform(.35,1.25),g5.uniform(.65,1.45),1); rg['jj']=jenis; rg['x']=(u,v); OG.append(rg)
    if skala!=1: rg.scale=(skala,)*3
    if jenis=='foto': tempel(rg,HP_,(0,-.43,sen(rg)['head'][2]+.05),(math.pi/2*0,0,0))
    if jenis=='selfie': tempel(rg,HP_,(-.30,-.55,sen(rg)['head'][2]+.16),(.15,0,-.35))
    if jenis=='ngopi': c_=bpy.data.objects.new('cup',GLS.data); COL.objects.link(c_); rg['cup']=c_.name; rg['mj']=.66
    if tas: tempel(rg,TAS,(0,0,sen(rg)['spine03'][2]-1.10 if 0 else -.02))
    return rg
_SD={}
def sen(rg): n=rg.name.split('.')[0][2:]; return _SD.setdefault(n,json.loads(ORG[n]['sendi']))
def _cl(rg,b,p): _capai(rg,sen(rg),b,rg.location+Matrix.Rotation(rg.rotation_euler[2],3,'Z')@Vector(p))      # tangan ke titik menurut badan
def pose(t):
    s=math.sin; orang_bergerak(t)
    for rg,j0,f,(x,y,z,a),jl in ORANGG:
        j=rg.get('jj')
        if j is None: continue
        H=sen(rg)['head'][2]
        if jl: xx,yy,_=rg.location; u,v=uv(xx,yy); rg.location[2]=zl(float(u),float(v))+rg.location[2]-z
        elif j=='foto': k=.012*s(t*.8+f); _cl(rg,'L',(.045,-.40,H+.01+k)); _cl(rg,'R',(-.045,-.40,H+.01+k)); _rot(rg,'head',.02,0,.03*s(t*.5+f)); _rot(rg,'neck01')
        elif j=='selfie': _cl(rg,'R',(-.30,-.53,H+.08+.015*s(t*.9+f))); _rot(rg,'head',-.08,.06,-.22); _rot(rg,'neck01')
        elif j=='tunjuk': g=max(0,min(1,1.5+2*s(t*.45+f))); _rot(rg,'upperarm01.R',-1.35*g,0,-.12*g); _rot(rg,'lowerarm01.R',-.15*g)
        elif j=='rentang': k=.03*s(t*.9+f); _cl(rg,'L',(.72,-.10,H-.12+k)); _cl(rg,'R',(-.72,-.10,H-.12+k)); _rot(rg,'head',-.14)
        elif j=='lambai': _cl(rg,'R',(-.34+.09*s(t*6+f),-.16,H+.20)); _rot(rg,'head',-.03,0,.05*s(t*.7+f))
        elif j=='pasang': k=s(t*1.3+f); _rot(rg,'spine03',.55+.05*k); _rot(rg,'head',-.15); _cl(rg,'L',(.20,-.52,.92+.05*k)); _cl(rg,'R',(-.20,-.52,.88-.05*k))
        elif j=='angkat': _rot(rg,'spine03',.06); _cl(rg,'L',(.19,-.33,1.02)); _cl(rg,'R',(-.19,-.33,1.02))
        elif j=='lesehan':
            rg.location[2]=z+.13-sen(rg)['upperleg01.L'][2]*rg.scale[2]; _rot(rg,'spine03',.10+.01*s(t*1.6+f)); i=int(f*10)%2
            for b_,k_ in (('L',1),('R',-1)): _rot(rg,'upperleg01.'+b_,-1.50 if (b_=='L')==bool(i) else -2.05,0,.16*k_); _rot(rg,'lowerleg01.'+b_,.10 if (b_=='L')==bool(i) else 1.45); _rot(rg,'foot.'+b_,.10)
            h_=sen(rg)['upperleg01.L'][2]; _cl(rg,'L',(.17,-.36,h_+.20)); _cl(rg,'R',(-.15,-.34,h_+.18+.05*max(0,s(t*.9+f))))
# ---------- perlengkapan ----------
def titikM(M_,p): return tuple(M_@Vector(p))
def kursi(q,u,v,ke,k,z=None):
    x,y=xy(u,v); g_=xy(*ke); a=math.atan2(g_[1]-y,g_[0]-x)+math.pi/2; M_=Matrix.Translation((x,y,zl(u,v) if z is None else z))@Matrix.Rotation(a,4,'Z'); T=lambda *p:titikM(M_,p)
    q.add('kursi',[T(-.25,-.24,.47),T(.25,-.24,.47),T(.25,.20,.43),T(-.25,.20,.43),T(-.25,.32,.92),T(.25,.32,.92),T(0,-.02,.415)],[(0,1,6),(1,2,6),(2,3,6),(3,0,6),(3,2,5,4)],None,k)
    for s_ in (-1,1): cap(q,'hitam',T(s_*.27,-.26,.02),T(s_*.27,.22,.45),.011,.011,6); cap(q,'hitam',T(s_*.27,.24,.02),T(s_*.27,-.24,.48),.011,.011,6); cap(q,'hitam',T(s_*.27,.20,.40),T(s_*.27,.34,.95),.011,.011,6); cap(q,'hitam',T(s_*.27,-.24,.48),T(s_*.27,-.24,.64),.010,.010,6); q.add('kursi',[T(s_*.30,-.27,.65),T(s_*.24,-.27,.65),T(s_*.24,.26,.66),T(s_*.30,.26,.66)],[(0,1,2,3)],None,tuple(c*.6 for c in k))
    cap(q,'hitam',T(-.27,-.26,.02),T(.27,-.24,.46),.009,.009,6); cap(q,'hitam',T(.27,-.26,.02),T(-.27,-.24,.46),.009,.009,6)
def meja(q,u,v,h=.44,w=.62,d=.42,isi=True):
    x,y=xy(u,v); z=zl(u,v); q.obox('kayu',x,y,w,d,z+h-.025,z+h,sud); [cap(q,'hitam',(*xy(u+a_*w*.42,v+b_*d*.4),z),(*xy(u+a_*w*.3,v+b_*d*.3),z+h-.02),.010,.010,6) for a_ in(-1,1) for b_ in(-1,1)]
    if isi:
        k=xy(u-.18,v+.05); q.cyl('perak',*k,.05,.05,z+h,z+h+.22,14); q.cyl('hitam',*k,.045,.03,z+h+.22,z+h+.27,14)
        for a_,b_ in ((.05,.10),(.16,-.08),(-.02,-.12)): q.cyl('putih',*xy(u+a_,v+b_),.030,.036,z+h,z+h+.075,12); q.cyl('kopi',*xy(u+a_,v+b_),.030,.030,z+h+.060,z+h+.066,12)
        k=xy(u+.22,v+.10); q.cyl('kuning',*k,.045,.055,z+h,z+h+.10,14); q.cyl('merahm',*k,.056,.056,z+h+.10,z+h+.106,14)
MT['kopi']=mat('kopi',(.05,.022,.010),.25); MT['merahm']=mat('merahm',(.60,.03,.02),.5); MT['biru']=mat('biru',(.03,.16,.45),.5)
q=Batch()
# 1) kelompok berkursi kemah menghadap gunung kubah (dekat kamera babak 5)
KEMAH=[(-3.6,1.6,(.02,.16,.13)),(-3.9,2.75,(.60,.07,.03)),(-4.1,4.6,(.03,.10,.30)),(-3.7,5.7,(.02,.16,.13))]; hd=lambda u,v:(u+14,v+6.5)
for i,(u_,v_,k) in enumerate(KEMAH): kursi(q,u_,v_,hd(u_,v_),k); org(('ngopi1','ngopi2','ngopi3','jual2')[i],'ngopi',u_,v_,hd(u_,v_))
meja(q,-3.1,3.65); q.obox('biru',*xy(-5.1,3.6),.55,.34,zl(-5,3.6),zl(-5,3.6)+.33,sud); q.obox('putih',*xy(-5.1,3.6),.57,.36,zl(-5,3.6)+.33,zl(-5,3.6)+.38,sud)
# 2) tikar piknik keluarga
def tikar(u,v,w=2.6,d=1.9,r=0.):
    z=zl(u,v)+.012; c,s=math.cos(r),math.sin(r); q.quad('tikar',*[(*xy(u+a_*c-b_*s,v+a_*s+b_*c),z) for a_,b_ in ((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))],[(0,0),(1,0),(1,1),(0,1)])
    for k in range(5): a_,b_=g5.uniform(-.35,.35,2); z_=z+.004; q.cyl(('putih','kuning','merahm','hijautong','biru')[k],*xy(u+a_,v+b_),.045+.03*(k%2),.05+.03*(k%2),z_,z_+(.10 if k%2 else .05),12)
def piknik(u,v,nm,r=0.,ts=None):
    tikar(u,v,r=r)
    for k,n in enumerate(nm): a_=k*6.2832/len(nm)+.5+r; du,dv=math.cos(a_)*1.0,math.sin(a_)*.72; org(n,'lesehan',u+du,v+dv,(u,v) if k%3 else (u+20,v+9),1 if n!='anak' else .62)
piknik(-15.5,-5.4,('jual2','tamu1','tamu2','ngopi1')); piknik(-20.5,6.9,('jual2','tamu3','ngopi2')); piknik(-9.3,-6.3,('ngopi3','jual2','jual1','tamu2')); piknik(-33,7.6,('tamu1','jual2','ngopi1'))
# 3) kelompok berdiri
def grup(u,v,isi): [org(n,j,u+du,v+dv,ke if ke is None or ke=='x' else (u+ke[0],v+ke[1]),sk) for n,j,du,dv,ke,sk in isi]
K_=None
grup(-1.2,-1.4,[('tamu1','foto',0,0,K_,1),('jual2','diam',.1,.75,K_,1)]); grup(-1.0,7.3,[('jual1','rentang',0,0,K_,1),('tamu2','foto',-2.4,-.7,(0,.2),1)])
grup(-7.6,8.3,[('ngopi1','selfie',0,0,(-9,-5),1),('jual2','diam',-.55,.38,(-9,-4),1),('tamu2','diam',.50,.30,(-9,-6),1)])
grup(-8.6,1.2,[('tamu3','bicara',0,0,(1.2,.3),1),('jual2','dengar',1.15,.35,(-.1,0),1),('ngopi3','dengar',.6,1.15,(.1,0),1)])
grup(-12.2,5.2,[('tamu1','tunjuk',0,0,K_,1),('jual2','dengar',.3,-.75,K_,1),('jual1','diam',.45,.55,K_,.64)])
grup(-13.4,-1.7,[('jual2','bicara',0,0,(.9,-.5),1),('tamu2','dengar',.95,-.55,(0,0),1)]); grup(-5.3,-3.2,[('ngopi2','foto',0,0,(3.2,1.2),1),('jual2','lambai',3.2,1.1,(-.3,0),1),('tamu1','rentang',3.5,-.2,(-.3,0),1),('jual1','lambai',2.9,.45,(-.3,0),.62)])
grup(-18.5,1.9,[('ngopi1','bicara',0,0,(.9,.7),1),('tamu3','dengar',.95,.7,(0,0),1)]); grup(-22.6,-3.4,[('jual2','diam',0,0,(1,1),1),('ngopi3','tunjuk',-.6,.35,K_,1),('tamu2','dengar',.4,-.7,(0,.3),1)])
grup(-23.6,2.6,[('tamu2','selfie',0,0,(-5,-3),1),('jual2','diam',.45,.42,(-5,-2.6),1)]); grup(-17.2,8.6,[('jual1','foto',0,0,K_,1),('ngopi2','diam',.7,-.1,K_,1)]); grup(-1.6,-7.2,[('tamu3','tunjuk',0,0,K_,1),('jual2','foto',-.2,.9,K_,1),('ngopi1','diam',-.1,-.8,K_,1)])
grup(-11.0,8.9,[('ngopi3','diam',0,0,K_,1),('jual2','foto',.75,.1,K_,1)]); grup(-25.4,-7.6,[('tamu1','bicara',0,0,(.9,.4),1),('jual1','dengar',1.0,.4,(0,0),1)]); grup(-6.8,-8.7,[('jual2','foto',0,0,K_,1),('tamu2','diam',-.7,.1,K_,1)])
# 3b) pengunjung lain mengisi pelataran & tepi (versi ringan), tidak menutup jalur kamera
SDH=[tuple(rg['x']) for rg in OG]+[(u_,v_) for u_,v_,_ in KEMAH]; km_=0; cb=0
while km_<34 and cb<4000:
    cb+=1; u_,v_=g5.uniform(-26.5,-.7),g5.uniform(-9.4,9.5)
    if g5.random()<.45: u_=g5.uniform(-2.2,-.6) if g5.random()<.5 else u_; v_=v_ if u_>-2.3 else (8.9+g5.random()*.7)*(1 if g5.random()<.6 else -1)
    if min(math.hypot(u_-a,v_-b_) for a,b_ in SDH)<1.15 or min(math.hypot(u_-a,v_-b_) for a,b_ in KAMUV)<2.3: continue
    km_+=1; SDH.append((u_,v_)); org((PRI+WAN)[g5.integers(10)],('diam','foto','diam','tunjuk','rentang','lambai','diam','bicara')[km_%8],u_,v_,None if g5.random()<.7 else (u_+g5.normal(),v_+g5.normal()),.64 if km_%9==0 else 1)
# 4) warung tenda di kanan jalur: penjual memasak, pembeli makan
def warung(u,v,kt,kn,pj):
    z=zl(u,v); [cap(q,'kayutua',(*xy(u+a_*1.25,v+b_*.9),z-.2),(*xy(u+a_*1.25,v+b_*.9),z+(2.35 if b_<0 else 2.05)),.035,.03,8) for a_ in(-1,1) for b_ in(-1,1)]
    n=8; G=[(*xy(u-1.55+3.1*i/n,v+b_),z+h_-.07*math.sin(math.pi*i/n)) for b_,h_ in ((-1.35,2.42),(0,2.22),(1.25,2.02)) for i in range(n+1)]; [q.add('kain',[G[j*(n+1)+i],G[j*(n+1)+i+1],G[(j+1)*(n+1)+i+1],G[(j+1)*(n+1)+i]],[(0,1,2,3)],None,kt if i%2 else kn) for j in range(2) for i in range(n)]
    for i in range(n): a_,b_=G[i],G[i+1]; q.add('kain',[a_,b_,(b_[0],b_[1],b_[2]-.22),(a_[0],a_[1],a_[2]-.22)],[(0,1,2,3)],None,kn if i%2 else kt)
    q.obox('kayu',*xy(u,v-.35),2.3,.62,z+.80,z+.85,sud); q.obox('kayutua',*xy(u,v-.63),2.3,.03,z+.15,z+.80,sud); [q.obox('kayutua',*xy(u+a_*1.1,v-.35),.06,.55,z,z+.80,sud) for a_ in(-1,1)]
    for i in range(34):      # dagangan: mi cup, kopi saset, air botol, gorengan
        a_=-1.05+2.1*((i*.381966)%1); b_=-.58+.42*((i*.7548)%1); h_=g5.uniform(.07,.20); x,y=xy(u+a_,v+b_); m_=('kuning','merahm','biru','putih','hijautong','krem')[i%6]
        if i%3==0: q.cyl('putih' if i%2 else 'biru',x,y,.030,.026,z+.85,z+.85+.17,10); q.cyl('biru',x,y,.013,.013,z+1.02,z+1.05,8)
        elif i%3==1: q.cyl(m_,x,y,.036,.046,z+.85,z+.95,12)
        else: q.obox(m_,x,y,.11,.05,z+.85,z+.85+h_,sud+g5.normal(0,.2))
    for i in range(9): a_=-1.1+i*.27; x,y=xy(u+a_,v-.95); [q.obox(('merahm','kuning','biru','putih')[(i+k)%4],x,y,.085,.008,z+2.05-.13*(k+1),z+2.05-.13*k-.015,sud) for k in range(4)]
    k=xy(u+.75,v-.30); q.cyl('perak',*k,.15,.13,z+.90,z+1.08,16); q.cyl('hitam',*k,.16,.16,z+.85,z+.90,16)
    org(pj,'masak',u+.55,v+.22,(u+.55,v-3)); q.obox('kayu',*xy(u-.1,v-1.35),1.9,.28,z+.42,z+.46,sud); [q.obox('kayutua',*xy(u-.1+a_*.8,v-1.35),.06,.24,z,z+.42,sud) for a_ in(-1,1)]
    for i,n_ in enumerate(('tamu1','jual2')): org(n_,'makan',u-.55+i*.95,v-1.32,(u-.55+i*.95,v+2))['mj']=.90
warung(-60.5,6.6,(.62,.05,.04),(.85,.83,.78),'jual1'); warung(-64.6,6.6,(.03,.16,.42),(.85,.83,.78),'jual2'); warung(-56.4,6.6,(.05,.30,.12),(.85,.72,.20),'jual1')
# 5) mendirikan tenda, menurunkan barang, pejalan di jalur
org('tamu1','pasang',-36.3,-5.0,(-36.3,-9)); org('ngopi3','pasang',-41.2,-4.9,(-41,-9)); org('jual2','angkat',-44.5,-4.3,(-40,-7),tas=True)
org('ngopi1','angkat',LP[0]+2.9,-14.9,(LP[0]+3,-10)); org('jual2','bicara',LP[0]+5.6,-14.6,(LP[0]+6.4,-13)); org('tamu3','dengar',LP[0]+6.5,-13.4,(LP[0]+5.6,-14.6)); org('jual1','diam',LP[0]+10.2,-9.6,(LP[0]+10,-7),tas=True); org('tamu2','bicara',LP[0]+14.2,-9.7,(LP[0]+15.3,-10)); org('ngopi3','dengar',LP[0]+15.3,-10.2,(LP[0]+14.2,-9.7),tas=True); org('tamu1','lambai',LP[0]+1.2,-11.5,(-126,-26))
JPJ=[]; 
for i in range(16):
    naik_=i%4!=3; n=(WAN if i%2 else PRI)[(i*2)%5]; v_=(1.25 if i%2 else -1.25)+(.45 if i%3==0 else -.35 if i%3==1 else 0)*(1 if i%2 else -1); u0=(-112+i*2.3) if naik_ else (-32-i*1.1); vj=1.16+.04*(i%3); u1=min(-29.5,u0+vj*45) if naik_ else u0-vj*45; org(n,'jalan',u0,v_,jalur=[(0,(u0,v_)),(abs(u1-u0)/vj,(u1,v_)),(60,(u1,v_))],skala=.66 if i in(5,10) else 1,tas=i%3==0)
q.build('perlengkapan',True,('kain',)); 
for u_,v_,i in ((-84,6.6,2),(-87.5,7.4,0),(-90.8,6.3,4),(-44,7.2,5),(-48,7.9,3),(-40.5,6.6,1)): b=Batch(); tenda(u_,v_,*TW[i]); b.build('tenda2')
lap('orang banyak')
# ---------- lalu lintas bergerak & burung ----------
def pengendara(n,v,o_): r=motor(n,0,0,0,0,v); e=bpy.data.objects.new('mtr_induk',None); COL.objects.link(e); dx,dz=MTR[n][2]; r.append(inst(ORG[o_],(dx,0,dz+.09),math.pi/2)); r[-1].color=(g5.random(),.9,1.1,1); [setattr(k,'parent',e) for k in r]; return e
PGD=[(pengendara('nmax','','naik1'),824.,-8.6,.95,-1),(pengendara('scoopy','b','naik2'),816.,-8.7,1.25,-1),(pengendara('vario','','naik1'),768.,7.4,1.05,1),(pengendara('stylo','','naik2'),752.,7.0,1.15,1)]      # (benda, posisi detik 7, laju, lajur, arah)
BRG=[]; 
for i in range(15):
    for s_ in(-1,1): q=Batch(); q.add('hitam',[(.10,0,0),(-.14,0,0),(-.20,s_*.42,.02),(.04,s_*.40,.02),(-.16,s_*.86,-.02)],[(0,1,2,3),(3,2,4)]); o=q.build('brg',True); BRG.append((o,i,s_))
def gerakkan(t):
    pose(t)
    for e,s0,vj,jl_,ar_ in PGD: e.matrix_world=jalanM(s0+vj*(t-7),jl_,ar_)
    if t<14: terios(838-8.5*(t-7),.95,-1)
    elif t<20: terios(716-4.6*(t-14),.95,-1)
    else:
        M_=dudukan(LP[0]+1.7+4*2.55,-17.6,AHV,zp)
        for k,o in TO.items(): o.matrix_world=M_ if 'body' in k else M_@Matrix.Translation(TJ['w'][int(k[-1])])
    for o,i,s_ in BRG: r_=(i+1)//2; x=-60-r_*2.1+6.5*(t-3.5); y=-60+(r_*1.9 if i%2 else -r_*1.9)-.1*t; o.location=(x,y,272+.5*math.sin(t*.6+i)); o.rotation_euler=(s_*.55*math.sin(t*9+i*1.3),0,.05)
    if KBT: KBT.nodes['waktu'].outputs[0].default_value=t*2.2
    pl=(t-32.2); PL.location=(*xy(4+5.2*max(pl,-.6)+.25*max(pl,0)**2,5.0+.35*max(pl,0)),md.ZP+.9+1.0*max(pl,0)+.10*max(pl,0)**2) if 33<=t<39 else (*xy(64+6*(t-39),30),md.ZP+18+.4*(t-39)) if t>=39 else (*xy(75+3.5*(t-28),17),md.ZP+13-.15*(t-28)); PL.rotation_euler=(.05*math.sin(t*.8),0,sud+.03*math.sin(t*.5))
lap('ramai')
