"""POV drone Gapura Tana Paser -> Tugu Jam (Gentung Temiang), skala 1:1 dari citra satelit. Mobil utama: Terios.
python drone/gapurapaser/scene.py <foto,foto|siaga> <folder> [skala%] [spp]      foto: nama di KAM, atau dNN = jalur video detik NN
mode siaga: tulis perintah ke <folder>/minta.txt: nama foto / dNN / nama=x,y,z,tx,ty,tz,lensa / 'cek 0.5' / 'py berkas.py' / 'anim folder skala spp langkah fps' (hanya bila pengguna minta render) / selesai"""
import os,sys,time
D1=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(D1); __file__=D0+'/scene.py'; _T0=time.time()
lap=lambda n:print('TAHAP',n,round(time.time()-_T0,1),flush=True)
_src=open(D0+'/scene.py').read(); exec(compile(_src[:_src.index('# ================= medan (peta asli)')],D0+'/scene.py','exec'))
_pnj=open(D0+'/penajam/scene.py').read(); R=random.Random(5); H0=.55      # material & alat dari proyek Penajam (hanya dibaca)
exec(compile(_pnj[_pnj.index('# ================= material bersih'):_pnj.index('PENUH=os.environ.get("JALUR")')],'bahan','exec'))
exec(compile(open(D0+'/penajam/pohon.py').read(),'pohon','exec')); lap('bahan')
sys.path.insert(0,D1); import peta; from peta import *; import kamera
exec(compile(open(D1+'/landmark.py').read(),'landmark','exec')); lap('landmark')
# ================= Terios (Raysh, CC BY 4.0) =================
with bpy.data.libraries.load(D1+'/terios.blend') as (s_,d_): d_.objects=[n for n in s_.objects if n.startswith('terios_')]
TO={o.name:o for o in d_.objects}; TJ=json.load(open(D1+'/terios.json'))
def setel(nm,**k):
    for m in bpy.data.materials:
        if m.name.startswith(nm+'.') or m.name==nm:
            p=m.node_tree.nodes.get('Principled BSDF')
            for a_,v_ in k.items(): p.inputs[a_.replace('_',' ')].default_value=(*v_,1) if isinstance(v_,tuple) else v_
CAT=dict(merah=(.42,.008,.014),putih=(.82,.83,.84)); setel('body',Base_Color=CAT[os.environ.get('CAT','putih')],Metallic=.05,Roughness=.28,Coat_Weight=1.,Coat_Roughness=.03)
for n_ in ('GLASS','BLACK_GLASS'): setel(n_,Base_Color=(.008,.011,.014),Roughness=.03,Metallic=0.,Specular_IOR_Level=.9,Coat_Weight=1.,Alpha=1.)
setel('wire_1',Base_Color=(.014,.014,.015),Roughness=.75,Metallic=0.)
for n_ in ('back','b_ack','rims_black','None','BLACK_PILAR','KARET','WIPER'): setel(n_,Base_Color=(.018,.019,.021),Roughness=.42,Metallic=0.)
setel('CHROME',Base_Color=(.8,.81,.83),Metallic=1.,Roughness=.12); setel('Color_002',Base_Color=(.40,.41,.43),Metallic=.9,Roughness=.28); setel('MIROR',Metallic=1.,Roughness=.03); setel('lazy_bulp',Emission_Color=(1.,.95,.86),Emission_Strength=5.); setel('red_stop',Base_Color=(.35,.004,.006),Roughness=.15,Coat_Weight=1.)
for o in TO.values(): COL.objects.link(o)
WR=('w_merah','w_kuning','w_hijau','w_biru','w_putih','oranye'); MT.update({k:mat(k,c,.45) for k,c in dict(w_merah=(.55,.03,.03),w_kuning=(.85,.55,.03),w_hijau=(.05,.34,.08),w_biru=(.03,.14,.50),w_putih=(.80,.80,.76),oranye=(.80,.24,.03)).items()}); MT['papan']=kain('papan',(1,1,1),GP+'papan',True,.08); MT.update(tb=kain('tb',(.03,.13,.48),None,True,.05),tr=kain('tr',(.62,.04,.05),None,True,.05),tg=kain('tg',(.06,.36,.16),None,True,.05),ty=kain('ty',(.85,.50,.03),None,True,.05))
MT['hitamk']=mat('hitamk',(.02,.02,.022),.5)
def zj(x,y):      # tinggi permukaan kendaraan: jalan atau pelataran
    d,i=dekat(x,y); i=int(i[0]); f=min(max(i+(x-JX[i])*peta._TX[i]+(y-JY[i])*peta._TY[i],0),len(JZ)-1); u=float(ss(9,20,d[0]))      # harus dihaluskan antar titik jalan: dulu bertangga 12 cm sehingga mobil mengangguk
    return float(np.interp(f,np.arange(len(JZ)),JZ))*(1-u)+(ZP+.055)*u
def terios(t):
    m=kamera.terios_m(t); P=kamera.TP; q=lambda s:np.array([np.interp(s*2,np.arange(len(P)),P[:,j]) for j in (0,1)]); p=q(m); f=q(min(m+1.3,kamera.TL)); b=q(max(m-1.3,0)); f=p+(p-b) if np.hypot(*(f-p))<.6 else f; d=f-b; L=np.hypot(*d); h=math.atan2(d[1],d[0]); k=(zj(*f)-zj(*b))/L
    M_=Matrix.Translation((*p,zj(*p)+.012))@Matrix.Rotation(h,4,'Z')@Matrix.Rotation(-math.atan(k),4,'Y')
    for n,o in TO.items(): o.matrix_world=M_ if 'body' in n else M_@Matrix.Translation(TJ['w'][int(n[-1])])@Matrix.Rotation(m/TJ['r'],4,'Y')
# ================= lalu lintas & orang =================
ORANG_=os.environ.get('ORANG','1')!='0'; LL=[]; PJ=[]
MC=D0+'/mobil/motor_cache.blend'      # bentuk motor disimpan (folder tidak masuk git) supaya mulai lebih cepat
def motor_cache():
    with bpy.data.libraries.load(MC) as (a_,b_): b_.objects=list(a_.objects)
    r={}; [r.setdefault(tuple(o.name.split('|')[:2]),[None,None]).__setitem__(int(o.name.split('|')[2][0]),o) for o in b_.objects]; return r
if ORANG_:
    q=open(D0+'/penajam/motor.py').read(); i=q.index('M3={'); q=q[:i]+'M3=motor_cache()'+q[q.index('\n',i):] if os.path.exists(MC) else q; exec(compile(q,'motor','exec'))
    if not os.path.exists(MC):
        for (n,v),L in M3.items():
            for i,o in enumerate(L): o.name=f'{n}|{v}|{i}'
        bpy.data.libraries.write(MC,{o for L in M3.values() for o in L})
def roda(o): return next((q for k,q,_c in CARLIST if k is o),[])
for s0,o_,v,k,c in ((-40,-4.2,-13,'sigra',(.86,.87,.88)),(75,-5.6,-12,'granmax',(.86,.87,.88)),(150,-2.6,-15,'rocky',(.62,.02,.03)),(260,-4.4,-13,'ayla',(.86,.42,.02)),(400,-4.4,-14,'sigra',(.45,.46,.48)),(560,-4.,-13,'granmax',(.03,.03,.035)),(720,-4.5,-14,'rocky',(.86,.50,.02)),(930,-4.3,-13,'ayla',(.86,.87,.88)),(1120,-4.3,-14,'sigra',(.42,.03,.03)),(1300,-4.3,-13,'sigra',(.86,.87,.88)),(1480,-4.3,-13,'rocky',(.86,.87,.88)),
    (-10,3.2,15.5,'ayla',(.62,.02,.03)),(70,5.9,13,'sigra',(.30,.17,.07)),(205,3.,14.5,'rocky',(.45,.46,.48)),(330,5.6,13,'granmax',(.86,.87,.88)),(470,3.2,14,'sigra',(.86,.87,.88)),(640,5.4,13,'ayla',(.75,.62,.03)),(-170,4.3,14,'granmax',(.50,.51,.53)),(-250,3.,15,'sigra',(.03,.03,.035))):
    LL.append(([put_car(0,0,0,0,k,c)],s0,o_,v,0))
if ORANG_:
    # baju pengendara asalnya krem muda mirip kulit: diberi beberapa warna yang jelas
    def baju(n,k,c):
        nm=f'{n}w{k}'
        if nm in ORG: return nm
        me=ORG[n].data.copy()
        for i,m in enumerate(me.materials):
            if m and 'kain' in m.name:
                m=m.copy(); nt=m.node_tree; b_=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]; L_=b_.inputs['Base Color'].links
                if L_: x_=nt.nodes.new('ShaderNodeMix'); x_.data_type='RGBA'; x_.blend_type='MULTIPLY'; x_.inputs[0].default_value=1; nt.links.new(L_[0].from_socket,x_.inputs[6]); x_.inputs[7].default_value=(*c,1); nt.links.new(x_.outputs[2],b_.inputs['Base Color'])
                else: b_.inputs['Base Color'].default_value=(*c,1)
                me.materials[i]=m
        o=ORG[n].copy(); o.data=me; o.name=nm; ORG[nm]=o; return nm
    _nk=[0]; _naik0=naik; WB=((.10,.22,.50),(.55,.10,.10),(.12,.34,.22),(.22,.22,.25),(.50,.34,.10))
    def naik(n,v,org_,*q): _nk[0]+=1; return _naik0(n,v,baju(org_,_nk[0]%5,WB[_nk[0]%5]),*q)
    print('bahan naik',[m.name for n in ('naik1','naik2') for m in ORG[n].data.materials if m])
    for s0,o_,v,n,w_,p_ in ((-22,6.6,10.5,'vario','','naik1'),(40,6.5,11,'nmax','','naik2'),(130,6.7,11,'scoopy','','naik1'),(20,-6.6,-11,'scoopy','b','naik2'),(110,-6.5,-10.5,'stylo','','naik1'),(215,-6.6,-11,'vario','b','naik2'),(300,6.6,11,'stylo','','naik2'),(520,-6.5,-11,'nmax','b','naik1'),(780,-6.5,-11,'vario','','naik2')): LL.append((naik(n,w_,p_,0,0,0,0),s0,o_,v,1))
def lalin(t):
    w=kamera.W(t)
    for os_,s0,o_,v,mt in LL:
        s=(s0+v*w+380)%1800-380; x,y,z,a=[float(q) for q in jalan(s,math.copysign(2.6,o_)+(o_-math.copysign(2.6,o_))*float(ss(-75,-8,s)))]; dz=float(jalan(s+1.3)[2]-jalan(s-1.3)[2])/2.6; sg=1 if v>0 else -1; h=a if v>0 else a+math.pi
        for j,o in enumerate(os_):
            o.rotation_mode='XYZ'
            if mt and j==len(os_)-1 and 'dx' not in o: o['dx']=o.location.x; o['dz']=o.location.z
            px=o.get('dx',0.); o.location=(x+px*math.cos(h),y+px*math.sin(h),z+o.get('dz',0.)+.012); o.rotation_euler=(0,-sg*math.atan(dz),h) if not (mt and j==len(os_)-1) else (0,0,h+math.pi/2)
            for w_ in (roda(o) if not mt else []): w_.rotation_euler[1]=(w*abs(v)/.31)%6.2832
PARKIR=((226,-838,1.57,'sigra',(.86,.87,.88)),(229.2,-838,1.57,'ayla',(.62,.02,.03)),(232.4,-838.2,1.57,'rocky',(.86,.50,.02)),(238.8,-838,1.57,'granmax',(.86,.87,.88)),(334,-838,-1.57,'sigra',(.45,.46,.48)),(337.2,-838,-1.57,'rocky',(.62,.02,.03)),(343.6,-838,1.57,'ayla',(.86,.87,.88)))
for x,y,a,k,c in PARKIR: put_car(x,y,a,ZP+.045,k,c)
if ORANG_:
    for k,(n,x,y,a) in enumerate((('vario',252,-969,.4),('scoopy',253.2,-969,.45),('nmax',254.6,-969.2,.4),('stylo',270,-969,.5),('vario',271.2,-969.1,.4))): motor(n,x,y,ZP+.045,a,'')
def dunia(t): lalin(t); terios(t); 'warga' in globals() and warga(t)
if os.path.exists(D1+'/warga.py') and ORANG_: exec(compile(open(D1+'/warga.py').read(),'warga','exec'))
lap('kendaraan')
exec(compile(open(D1+'/lingkungan.py').read(),'lingkungan','exec')); lap('lingkungan')
# ================= cahaya, langit, render =================
SUN=Vector((-.80,.34,.52)).normalized(); i0=_src.index('w = bpy.data.worlds.new("w")'); exec(compile(_src[i0:_src.index('NL=[]   # lampu')],'langit','exec'))
i1=_pnj.index("_vm=t.nodes.new('ShaderNodeVectorMath')"); exec(compile(_pnj[i1:_pnj.index('sl.energy=float')],'langit2','exec')); sl.energy=float(os.environ.get('SE','8.4')); sl.color=(1,.92,.80); sl.angle=.012; cd.clip_end=9000
t_=w.node_tree; z_=[n for n in t_.nodes if n.type=='SEPXYZ'][0]; cr=t_.nodes.new('ShaderNodeValToRGB'); t_.links.new(z_.outputs[2],cr.inputs[0]); E_=cr.color_ramp.elements; E_[0].position=0; E_[0].color=(.44,.68,1.,1); E_[1].position=.75; E_[1].color=(.03,.14,.58,1); q=E_.new(.22); q.color=(.13,.36,.90,1)
cm=t_.nodes.new('ShaderNodeMix'); cm.data_type='RGBA'; cm.inputs[0].default_value=.80; t_.links.new(_h.outputs[2],cm.inputs[6]); t_.links.new(cr.outputs[0],cm.inputs[7]); t_.links.new(cm.outputs[2],mx.inputs[6])      # langit biru bersih, awan tipis
b_=[n for n in MT['aspal2'].node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; r_=b_.inputs['Roughness'].links[0].from_node; r_.inputs[3].default_value=.44; r_.inputs[4].default_value=.68; b_.inputs['Coat Weight'].default_value=.10; b_.inputs['Specular IOR Level'].default_value=.5      # aspal siang: mengilap tipis, bukan basah
KAM={}; tt=lambda dx,dy,h:(TUGU[0]+dx,TUGU[1]+dy,ZP+h); g_=lambda u,v,z:(u*math.cos(AG)-v*math.sin(AG),u*math.sin(AG)+v*math.cos(AG),z)
KAM.update(gapura=(g_(5.5,24,1.7),g_(-.4,0,6.3),21),gapura2=(g_(-3,38,17),g_(0,-30,3),22),balik=(g_(-5.5,-26,2.6),g_(.5,0,6.2),21),tugu=(tt(-1.5,38,1.7),tt(0,0,13.2),21),tugu2=(tt(-30,-46,32),tt(8,30,6),20),tugu3=(tt(-40,34,9),tt(0,0,14),21),stadion=((60,-470,24),(-60,-640,ZS+6),20),peta=((80,-430,560),(150,-560,0),18),jalan=(kamera.J(60,-3,9),kamera.J(160,0,1),20))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; ar=sys.argv[1:]; pct=float(ar[2]) if len(ar)>2 else 50; spp=int(ar[3]) if len(ar)>3 else 24
sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=round(1080*pct/100),round(1920*pct/100),100
cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH')
cy.max_bounces=5; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=8; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.use_light_tree=False; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=512
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','.30')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=96
def arah(p,tg,ro,lens): cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(ro,3,'Z').to_quaternion(); cd.lens=lens
def jepret(f): t0=time.time(); sc.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True); print('FRAME',os.path.basename(f),round(time.time()-t0,1),flush=True)
def foto_(L):
    for nm in L:
        if nm[0]=='d' and nm[1:].replace('.','').isdigit(): t=float(nm[1:]); dunia(t); arah(*kamera.cam(t))
        else: nm,_,t=nm.partition('@'); dunia(float(t or 5)); p,tg,le=KAM[nm]; arah(p,tg,0,le)
        jepret(f'{ar[1]}/{nm}.jpg')
_bv={}
def cek_(jd):      # jarak kamera ke permukaan terdekat (BVH per bentuk, hanya benda yang bolanya < 9 m dari kamera)
    from mathutils.bvhtree import BVHTree; bur=[]; gr=set()
    for L in (LL,globals().get('RT',[])): [gr.update(o.name for o in q[0]) for q in L]
    gr.update(o.name for o in TO.values()); gr.update(o.name for o in [*globals().get('GD',[]),*[q[0] for q in globals().get('LY',[])],*[q[0] for q in globals().get('PR_',[])],*[x for x in (globals().get('BLN'),) if x]]); gr.update(o.name for o in COL.all_objects if o.type=='MESH' and o.name.startswith('g_'))
    bm={}
    def bola_(o):
        me=o.data
        if me.name not in bm: b=np.array(o.bound_box); bm[me.name]=((b.min(0)+b.max(0))/2,float(np.linalg.norm(b.max(0)-b.min(0)))/2)
        c,r=bm[me.name]; M_=o.matrix_world; return (*(M_@Vector(c)),r*max(M_.to_scale()))
    bpy.context.view_layer.update(); O=[o for o in COL.all_objects if o.type=='MESH' and len(o.data.polygons)]; D=[o for o in O if o.name not in gr]; G=[o for o in O if o.name in gr]; Sd=np.array([bola_(o) for o in D])
    for t in np.arange(0,kamera.DUR+.01,jd):
        dunia(float(t)); p=Vector(kamera.cam(float(t))[0]); bpy.context.view_layer.update(); best=(9,''); Sg=np.array([bola_(o) for o in G])
        for L,Q in ((D,Sd),(G,Sg)):
            for k in np.nonzero(np.linalg.norm(Q[:,:3]-np.array(p),axis=1)-Q[:,3]<9)[0]:
                o=L[k]
                if o.hide_render: continue
                n=o.data.name
                if n not in _bv: me=o.data; me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',V); F=np.empty(len(me.loop_triangles)*3,'i'); me.loop_triangles.foreach_get('vertices',F); _bv[n]=BVHTree.FromPolygons(V.reshape(-1,3).tolist(),F.reshape(-1,3).tolist(),all_triangles=True)
                h=_bv[n].find_nearest(o.matrix_world.inverted()@p)
                if h[0]: best=min(best,((o.matrix_world@h[0]-p).length,o.name))
        bur.append((round(best[0],2),round(float(t),2),best[1])); print('c',bur[-1],flush=True)
    print('CEK',len(bur),'titik; terdekat:',sorted(bur)[:14],flush=True)
_HM={}
def hemat(t0,lama=1.5):      # sekali per potongan 1,5 detik: orang, pohon, dan benda di luar pandangan kamera tidak dihitung. Jangan tiap frame: setiap perubahan tampil/sembunyi membuat Blender menyusun ulang adegan (+-15 detik)
    if not _HM:      # benda diam: titik tengah & jari-jari di dunia
        bpy.context.view_layer.update(); gr={o.name for L in (LL,globals().get('RT',[])) for q in L for o in q[0]}|{o.name for o in TO.values()}|{o.name for n in ('GD','LY','PR_','JO','PO') for o in [q[0] if isinstance(q,tuple) else q for q in globals().get(n,[])]}|{o.name for n in ('BLN','RD') for o in [globals().get(n)] if o}; bm={}; O=[]; P=[]
        for o in bpy.data.objects:
            if o.type!='MESH' or o.name in gr or o.name.startswith('g_') or o.parent or o.hide_render or not len(o.data.polygons): continue
            me=o.data
            if me.name not in bm: b=np.array(o.bound_box); bm[me.name]=((b.min(0)+b.max(0))/2,float(np.linalg.norm(b.max(0)-b.min(0)))/2)
            c,r=bm[me.name]; M_=o.matrix_world; q=M_@Vector(c); r*=max(M_.to_scale())
            if r<40 and (q.x-TUGU[0])**2+(q.y-TUGU[1])**2>60**2: O.append(o); P.append((q.x,q.y,q.z,r))      # benda besar, tugu & sekitarnya selalu dihitung
        _HM.update(O=O,P=np.array(P),H=np.zeros(len(O),bool),T={rg.name:tuple(rg.get('tampil',(-9.,999.))) for rg,*_ in ORANGG})
    K=[]
    for t in np.linspace(t0,min(t0+lama,kamera.DUR),7): arah(*kamera.cam(float(t))); d=-cam.rotation_quaternion.to_matrix().col[2]; K.append((np.array(cam.location),np.array(d),cd.angle/2))
    def tampak(P,jauh,dekat_):      # sudut mendatar terhadap arah kamera, dengan kelonggaran untuk ukuran benda & bayangannya
        ok=np.zeros(len(P),bool)
        for c,d,v in K: e=P[:,:2]-c[:2]; L=np.hypot(*e.T)+1e-6; h=math.hypot(d[0],d[1]); k=math.atan(math.tan(v)*9/16/max(.25,h))+.14; ok|=(L<max(dekat_,1.3*c[2]))|(np.arccos(np.clip((e@d[:2])/(L*h),-1,1))<k+np.arcsin(np.minimum(.95,(P[:,3]+jauh)/L)))
        return ok
    H=~tampak(_HM['P'],28,70)
    for i in np.nonzero(H!=_HM['H'])[0]: _HM['O'][i].hide_render=bool(H[i])
    _HM['H']=H; G=[rg for rg,*_ in ORANGG]; tm=t0+lama/2; PD={q.name for p_ in globals().get('PR_',[]) for q in p_[1:3]}; V=tampak(np.array([(*[float(np.interp(tm,[q[0] for q in jl],[q[a] for q in jl])) for a in (1,2)],0,1.) if jl else (*rg.location,1.) for rg,_,_,_,jl in ORANGG]),11,20)
    for rg,a in zip(G,V):
        T=_HM['T'][rg.name]; a=(bool(a) or rg.name in PD) and T[0]<=t0+lama and T[1]>=t0; rg['tampil']=T if a else (1e6,1e6)
        if rg.hide_render==a: rg.hide_render=not a; rg.hide_viewport=not a
    print('HEMAT',round(t0,1),'benda',int((~H).sum()),'/',len(H),'orang',sum(1 for rg in G if not rg.hide_render),flush=True)
def anim_(fol,pct,spp,st,fp,ks=None):      # JANGAN dipakai sebelum pengguna bilang kerjakan render
    sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100); cy.samples=spp; cy.denoising_quality='BALANCED'; cy.denoising_prefilter='FAST'; os.makedirs(fol,exist_ok=True); pt=None
    for k in ks or range(0,round(kamera.DUR*fp),st):
        f=f'{fol}/{k+1:05d}.jpg'
        if os.path.exists(f) and os.path.getsize(f)>0: continue
        if int(k/fp/1.5)!=pt: pt=int(k/fp/1.5); hemat(pt*1.5)
        dunia(k/fp); arah(*kamera.cam(k/fp)); jepret(f)
os.makedirs(ar[1],exist_ok=True); lap('siap')
if ar[0]!='siaga': foto_(ar[0].split(','))
else:
    import importlib; f_=ar[1]+'/minta.txt'; print('SIAGA',flush=True)
    while True:
        if os.path.exists(f_):
            time.sleep(.1); q=open(f_).read().split(); os.remove(f_)
            if q==['selesai']: break
            try:
                importlib.reload(kamera)
                if q[0]=='py': exec(compile(open(q[1]).read(),q[1],'exec'),globals())
                elif q[0]=='cek': cek_(float(q[1]))
                elif q[0]=='anim': anim_(q[1],float(q[2]),int(q[3]),int(q[4]),float(q[5]))
                elif q[0]=='mutu': sc.render.resolution_x,sc.render.resolution_y=round(10.8*float(q[1])),round(19.2*float(q[1])); cy.samples=int(q[2])
                else:
                    for a in [a for a in q if '=' in a]: nm,v=a.split('='); v=[float(c) for c in v.split(',')]; KAM[nm]=(tuple(v[:3]),tuple(v[3:6]),v[6])
                    foto_([a for a in q if '=' not in a])
            except Exception as e: import traceback; traceback.print_exc(); print('GAGAL',e,flush=True)
            print('BERES',flush=True)
        time.sleep(.4)
