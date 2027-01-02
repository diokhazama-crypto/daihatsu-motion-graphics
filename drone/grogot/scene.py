"""Masjid Agung Nurul Falah, Tanah Grogot, Paser - drone POV 45 detik (Blender bpy, Cycles CPU).
python drone/grogot/scene.py still <nama,nama|d12.5> <folder> [skala%] [spp]
Sumbu: x = ke kanan bila menghadap masjid, y = masuk ke masjid (sungai di y negatif). Material & alat dari drone/scene.py dan drone/penajam."""
import os,sys,time
HG=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(HG); __file__=D0+'/penajam/scene.py'
if not os.path.exists(D0+'/mobil/motor.blend') or not os.path.exists(D0+'/mobil/ayla.blend'):      # salinan baru dari repo: mobil & motor diambil dari aset tersimpan
    import shutil; os.makedirs(D0+'/mobil',exist_ok=True); [os.path.exists(D0+'/mobil/'+n_) or shutil.copy(HG+'/aset/mobil/'+n_,D0+'/mobil/') for n_ in os.listdir(HG+'/aset/mobil')]
_p=open(__file__).read(); _p=_p[:_p.index('PENUH=os.environ.get')]; exec(compile(_p,'material','exec')); _l=[l for l in open(D0+'/penajam/pohon.py')]; exec(compile(''.join(_l),'pohon','exec'))
COL=bpy.data.collections.new('utama'); sc.collection.children.link(COL)
T_='../grogot/tex/'; t0_=time.time()
def timbul(nm,tx,ts,rough=.5,bs=.5,metal=0,coat=0,jarak_=.03,spec=.5):
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); s.l(s.tex(T_+tx,ts).outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.06; b.inputs['Specular IOR Level'].default_value=spec
    h=s.tex(T_+tx+'_h',ts,True); bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=bs; bp.inputs['Distance'].default_value=jarak_; s.l(h.outputs[0],bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def air_mat(nm,dangkal,dalam,skala,kuat,arus,rough=.035,jernih=0.):      # air: riak berlapis yang hanyut mengikuti arus, pantulan langit & masjid
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); T=waktu(s); g=s.n("ShaderNodeNewGeometry").outputs[0]; H=None
    for sc_,st,w_,v in ((.055,(1,2.2,1),.34,.5),(.23,(1,1.9,1),.34,.8),(.9,(1,1.5,1),.22,1.1),(3.1,(1,1.2,1),.10,1.4)):
        cb=s.n("ShaderNodeCombineXYZ"); s.l(s.math('MULTIPLY',T,-arus*v),cb.inputs[0]); ad=s.n("ShaderNodeVectorMath",operation='ADD'); s.l(g,ad.inputs[0]); s.l(cb.outputs[0],ad.inputs[1]); mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=st; s.l(ad.outputs[0],mp.inputs[0])
        n=s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=sc_*skala; n.inputs['Detail'].default_value=2; s.l(mp.outputs[0],n.inputs['Vector']); s.l(s.math('MULTIPLY',T,.25*v*(1 if skala<2 else 4)),n.inputs['W']); q=s.math('MULTIPLY',n.outputs[0],w_); H=q if H is None else s.math('ADD',H,q)
    n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=.014*skala; n.inputs['Detail'].default_value=3; s.l(g,n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=.35; r.inputs[2].default_value=.65; s.l(s.mixc(r.outputs[0],dalam,dangkal),b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['IOR'].default_value=1.333; b.inputs['Specular IOR Level'].default_value=.62; b.inputs['Transmission Weight'].default_value=jernih
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=kuat; bp.inputs['Distance'].default_value=.32/skala; s.l(H,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def butir_mat():
    s=M('butir'); g=s.n("ShaderNodeBsdfGlossy"); g.inputs[0].default_value=(1,1,1,1); g.inputs[1].default_value=.08; d=s.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.90,.95,1,1); t=s.n("ShaderNodeBsdfTranslucent"); t.inputs[0].default_value=(.92,.97,1,1); tr=s.n("ShaderNodeBsdfTransparent"); x=None
    for a,f in ((t,.5),(g,.25),(tr,.28)):
        m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=f; s.l((x or d).outputs[0],m.inputs[1]); s.l(a.outputs[0],m.inputs[2]); x=m
    return s.finish(x.outputs[0],False)
H_=halus_mat
MT.update(limau=H_('limau',(.335,.565,.055),(.295,.515,.045),.35,.48,.18,120), limau2=H_('limau2',(.215,.40,.035),(.19,.36,.03),.5,.5), limau3=H_('limau3',(.50,.66,.20),(.46,.62,.17),.4,.5), hijau=H_('hijau',(.008,.27,.105),(.006,.235,.09),.5,.42), hijaut=H_('hijaut',(.010,.33,.10),(.008,.29,.085),.5,.35), hijaub=mat('hijaub',(.004,.105,.055),.22,coat=.6), putih=H_('putih',(.86,.865,.85),(.81,.82,.81),.5,.42,.12,140), perak=mat('perak',(.66,.67,.68),.22,metal=.9), emas=mat('emas',(.80,.43,.075),.28,metal=.55,coat=.3), hitamk=mat('hitamk',(.018,.019,.021),.35,coat=.3),
 kacag=mat('kacag',(.030,.042,.050),.05,spec=1,coat=1), kacab=mat('kacab',(.075,.17,.14),.05,spec=1,coat=1), gelapm=mat('gelapm',(.012,.012,.013),.5), atapbeton=H_('atapbeton',(.50,.50,.48),(.43,.43,.42),.3,.7), abu=mat('abu',(.32,.33,.34),.5), ubint=mat('ubint',(.80,.80,.78),.16,spec=.7), merahb=mat('merahb',(.62,.012,.02),.5),
 kubah=mat('kubah',(1,1,1),.16,tex=T_+'kubah',coat=.9,spec=.8), mahkota=mat('mahkota',(.9,1,.85),.2,tex=T_+'kubah',ts=(1,.28),coat=.8), krawangm=mat('krawangm',(1,1,1),.4,tex=T_+'krawang',ts=.62), kaligrafi=mat('kaligrafi',(1,1,1),.4,tex=T_+'kaligrafi'), kaligrafi_m=mat('kaligrafi_m',(1,1,1),.4,tex=T_+'kaligrafi_m',ts=(3,1)),
 ukir_p=timbul('ukir_p','ukir_p',1), ukir_l=timbul('ukir_l','ukir_l',.19), emasu=timbul('emasu','emas',1,.3,.8,.5,.3), batuh=timbul('batuh','batu',.19,.55,.8,0,0,.05), ubin=mat('ubin',(.93,.86,.74),.10,tex=T_+'ubin',ts=1/2.4,spec=.75), ubinm=mat('ubinm',(.80,.62,.50),.3,tex=T_+'ubin',ts=1/2.4), ubinm2=mat('ubinm2',(.92,.84,.74),.25,tex=T_+'ubin',ts=1/2.4), kolamb=mat('kolamb',(.030,.36,.50),.2,tex=T_+'ubin',ts=1.2),
 aspalh=H_('aspalh',(.060,.061,.065),(.046,.047,.051),.25,.62,.5,42), aspalp=H_('aspalp',(.085,.084,.084),(.065,.065,.067),.3,.7,.5,42), aspalj=H_('aspalj',(.075,.074,.074),(.055,.055,.057),.2,.65,.5,42), trotoar=H_('trotoar',(.42,.40,.37),(.35,.34,.32),.6,.75), turap=H_('turap',(.44,.43,.40),(.33,.33,.30),.4,.8,.4,20), dermaga=H_('dermaga',(.50,.48,.45),(.42,.41,.38),.7,.6,.3,30), betonm=H_('betonm',(.56,.55,.52),(.47,.46,.44),.3,.7), betonw=H_('betonw',(.38,.37,.35),(.28,.275,.26),.25,.85,.4,18), tanaht=H_('tanaht',(.17,.12,.065),(.11,.10,.045),.5,.95,.8,5), tanahk=mat('tanahk',(1,1,1),.95,vcol=True), gunung=H_('gunung',(.035,.075,.03),(.05,.095,.035),.004,.95), lintas=mat('lintas',(.16,.30,.62),.5),
 tembok=mat('tembok',(1,1,1),.75,vcol=True), seng_r=mat('seng_r',(1,1,1),.5,tex='roof',ts=.5,vcol=True,bump='roof',bs=.5), kayup=H_('kayup',(.30,.17,.08),(.22,.12,.055),1.5,.5,.3,30), lampup=mat('lampup',(.9,.88,.8),.2,ealways=.6,ecol=(1,.95,.8)), lampub=mat('lampub',(.5,.9,1),.2,ealways=1.5,ecol=(.5,.9,1)), tendap2=mat('tendap2',(.85,.85,.85),.7),
 payungm=mat('payungm',(.72,.03,.03),.6), payungk=mat('payungk',(.88,.56,.03),.6), payungb=mat('payungb',(.03,.20,.62),.6), payungh=mat('payungh',(.03,.42,.16),.6), payungo=mat('payungo',(.86,.25,.03),.6), sungai=air_mat('sungai',(.115,.098,.050),(.080,.076,.040),1.,.34,.55), airk=air_mat('airk',(.05,.42,.52),(.02,.30,.42),6.,.55,.1,.02,.82), butir=butir_mat())
b=Batch(); g=np.random.default_rng(6)      # palem pot kecil
for k in range(16):
    a=k*2.4; L=g.uniform(.75,1.15); e=g.uniform(.5,1.35); q=np.array([0,0,0.]); 
    for j in range(8): t=e-j*.20; d=np.array([math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)]); n=q+d*L/8; sd=np.array([-math.sin(a),math.cos(a),0]); [b.add('leaf',[tuple(q),tuple(n),tuple(n+sd*s_*.17*math.sin(.5+j*.33)+d*.10-np.array([0,0,.05]))],[(0,1,2)],None,(.07,.24,.03)) for s_ in (-1,1)]; q=n
PALMPOT=b.build('palempot',False)
exec(compile(open(HG+'/muat_orang.py').read(),'muat_orang','exec')); hidup=None; print('motor & orang',round(time.time()-t0_,1),flush=True)
exec(compile(open(HG+'/nyata.py').read(),'nyata','exec'))
for f_ in ('masjid','lingkungan','kolam','hidup_kota','halaman','kompleks','sekitar'): exec(compile(open(f'{HG}/{f_}.py').read(),f_,'exec')); print(f_,round(time.time()-t0_,1),flush=True)
# ================= cahaya, langit =================
_src=open(D0+'/scene.py').read(); SUN=Vector((.70,-.60,.36)).normalized(); i0=_src.index('w = bpy.data.worlds.new("w")'); exec(compile(_src[i0:_src.index('NL=[]   # lampu')],'langit','exec'))
# langit: awan 3D hasil hitungan langit_awan.py (tex/langit.hdr), hanyut pelan
if not os.path.exists(HG+'/tex/langit.hdr'): import subprocess; subprocess.run(['python3',HG+'/langit_awan.py'],check=True)
_W=M.__new__(M); _W.t=t; _W.m=type('o',(),{'name':'langit'})(); t.nodes.clear(); s=_W; tc=s.n("ShaderNodeTexCoord"); mp=s.n("ShaderNodeMapping"); s.l(tc.outputs[0],mp.inputs[0]); mp.inputs[2].default_value=(0,0,math.radians(float(os.environ.get('PUTAR','0')))); en=s.n("ShaderNodeTexEnvironment"); en.image=bpy.data.images.load(HG+'/tex/langit.hdr'); s.l(mp.outputs[0],en.inputs[0]); mp.inputs[2].driver_add('default_value',2).driver.expression=f"{math.radians(float(os.environ.get('PUTAR','0')))}+(frame-1)/30*.0006"
lp=s.n("ShaderNodeLightPath"); bg=s.n("ShaderNodeBackground"); s.l(en.outputs[0],bg.inputs[0]); s.l(s.math('ADD',float(os.environ.get('LK','.72')),s.math('MULTIPLY',lp.outputs['Is Camera Ray'],.10)),bg.inputs[1]); o=s.n("ShaderNodeOutputWorld"); s.l(bg.outputs[0],o.inputs[0])
sl.energy=float(os.environ.get('SE','7.0')); sl.color=(1,.84,.64); sl.angle=.010; cd.clip_end=40000
L2=bpy.data.lights.new('pantul','SUN'); L2.energy=float(os.environ.get('PT','1.1')); L2.color=(.80,.90,1.); L2.angle=1.6; L2.specular_factor=.2; o2=bpy.data.objects.new('pantul',L2); o2.rotation_euler=Vector((-.45,.62,.64)).to_track_quat('Z','Y').to_euler(); COL.objects.link(o2)      # cahaya langit lembut dari arah berlawanan supaya sisi teduh tetap terbaca
KAM=dict(belakang=((-52,104,30),(-8,20,3),24), kiri=((-44,-8,5),(-73,16,2),24), trotoar=((-14,-108,3.2),(24,-103,0),22), jamaah=((-10,-33,2.6),(-7.5,-49,1),30), taman=((12,-88,5),(33,-58,0),22), bola=((2,-50,5.5),(19,-38,0),24), cepat=((-52,-176,2.6),(-26,-160,.3),26), halaman=((-52,-97,15),(0,-38,1),20), depan=((6,-64,5),(0,10,22),20), sungai=((-62,-186,1.6),(-8,0,15),25), atas=((-120,-215,75),(0,5,8),22), kolam=((-34,-92,6),(-16,-60,3.5),18), gapura=((4,-62,3.2),(31,-24,9),19), kubah=((34,-20,34),(-4,30,22),20), gmap=((15.6,-123,2.4),(1.6,0,15),16), satelit=((0,-60,330),(0,-59.9,0),24), klotok=((-98,-176,3.4),(0,8,14),24), pintu=((1,-22,3.2),(0,5,9),19), siring=((-91,-119.2,2.7),(-50,-122.5,3.4),22), geladak=((26,-127.5,3.0),(-30,-119,4.5),22), perahu=((-26,-184,3.4),(-52,-120,8),24), tepi=((40,-150,7),(-10,-100,8),22), kota=((70,-60,26),(10,60,6),22), jalan=((-46,-121.5,6.5),(-4,-98,9),20))
for a in os.environ.get('KAMERA','').split(';'):
    if a: nm,v=a.split('='); v=[float(q) for q in v.split(',')]; KAM[nm]=(tuple(v[:3]),tuple(v[3:6]),v[6])
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; ar=sys.argv[1:]; pct=float(ar[3]) if len(ar)>3 else 50; spp=int(ar[4]) if len(ar)>4 else 16
sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=round(1080*pct/100),round(1920*pct/100),100
cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH')
cy.max_bounces=5; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=12; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.use_light_tree=False; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=512
for m in bpy.data.materials:
    m.cycles.emission_sampling='NONE'
    for n_ in (m.node_tree.nodes if m.node_tree else ()):      # udara jauh kebiruan, bukan krem
        if n_.type=='MIX' and n_.data_type=='RGBA' and abs(n_.inputs[6].default_value[0]-.80)+abs(n_.inputs[6].default_value[2]-.96)<.002: n_.inputs[6].default_value=(.56,.73,.98,1)
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look=os.environ.get('LOOK','AgX - Medium High Contrast'); sc.view_settings.exposure=float(os.environ.get('EX','.52')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
def foto_(daftar):
    for nm in daftar.split(','):
        t_=float(nm[1:]) if nm[0]=='d' and nm[1:].replace('.','').isdigit() else float(os.environ.get('TD','6.2'))
        if nm[0]=='d' and nm[1:].replace('.','').isdigit(): sys.path.insert(0,HG); from jalur import kamera; KAM[nm]=kamera(t_)
        F_=1+t_*30; sc.frame_set(math.floor(F_),subframe=F_-math.floor(F_)); hidup(t_)
        if nm=='cepat': o_=min((q for q in PRH if q[3]>6),key=lambda q:math.hypot(q[0].location[0]+30,q[0].location[1]+160))[0]; g_=o_.rotation_euler[2]; q_=lambda x,y,z:(o_.location[0]+x*math.cos(g_)-y*math.sin(g_),o_.location[1]+x*math.sin(g_)+y*math.cos(g_),z); KAM[nm]=(q_(-15,-9,4.2),q_(6,5,1.5),24)      # mengejar speedboat dari buritan
        p,tg,lens=KAM[nm]; cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=lens; t0=time.time(); sc.render.filepath=f"{os.path.abspath(ar[1+1])}/{nm}.jpg"; bpy.ops.render.render(write_still=True); print('FRAME',nm,round(time.time()-t0,1),flush=True)
exec(compile(open(HG+'/padat.py').read(),'padat','exec')); padatkan(); print('siap',round(time.time()-t0_,1),flush=True)
def atur(t_):      # adegan & kamera pada detik t_
    sys.path.insert(0,HG); from jalur import kamera; F_=1+t_*30; sc.frame_set(math.floor(F_),subframe=F_-math.floor(F_)); p,tg,lens=kamera(t_); saring_orang(p,tg); hidup(t_); cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=lens; return Vector(p)
def cek():      # hitung jarak kamera ke benda terdekat sepanjang jalur
    g_=np.random.default_rng(1).normal(size=(160,3)); g_/=np.linalg.norm(g_,axis=1)[:,None]; w_=w.cycles_visibility if 0 else None
    for t_ in np.arange(0,45.01,float(os.environ.get('DT','.5'))):
        p=atur(float(t_)); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); B_=(99,'')
        for v in g_:
            h,lo,_,_,ob,_=sc.ray_cast(dg,p,Vector(v),distance=14.)
            if h and (lo-p).length<B_[0]: B_=((lo-p).length,ob.name)
        print('CEK %.1f %.2f %s'%(t_,*B_),flush=True)
import ctypes as CT
def rss(k='VmRSS'): return int([l for l in open('/proc/self/status') if l.startswith(k)][0].split()[1])/1048576
def tambal(out,daftar,lama=None):      # render ulang sebagian: daftar 'no:y0:y1,..' (no hitungan 60 fps, y dari atas 0..1); bagian lain diambil dari bingkai lama, tepi dibaurkan halus
    import cv2; os.makedirs(out,exist_ok=True); sc.render.image_settings.quality=97; rn=sc.render; W,H=rn.resolution_x,rn.resolution_y
    for q_ in daftar.split(','):
        n,y0,y1=q_.split(':'); n,y0,y1=int(n),float(y0),float(y1); f_=f'{out}/f{n:05d}.jpg'
        if os.path.exists(f_): continue
        t0=time.time(); atur(n/60.); pn=y1-y0>.97; rn.use_border=not pn; rn.use_crop_to_border=False; rn.border_min_x,rn.border_max_x,rn.border_min_y,rn.border_max_y=0,1,1-y1,1-y0; t_=f'{out}/.tmp{n:05d}.jpg'; rn.filepath=t_; bpy.ops.render.render(write_still=True)
        if not pn:
            a=cv2.imread(t_).astype('f4'); c=cv2.imread(f'{lama}/f{n:05d}.jpg').astype('f4'); y=np.arange(H)+.5; m=np.ones(H,'f4')
            if y0>0: m*=np.clip((y-y0*H-14)/40,0,1)      # 14 px tepi dibuang, 40 px pembauran
            if y1<1: m*=np.clip((y1*H-14-y)/40,0,1)
            m=m[:,None,None]; cv2.imwrite(t_,np.clip(c*(1-m)+a*m+.5,0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,97])
        os.replace(t_,f_); r0=rss(); CT.CDLL('libc.so.6').malloc_trim(0); r1=rss(); print('FRAME',n,round(time.time()-t0,1),'mem %.1f->%.1f puncak %.1f'%(r0,r1,rss('VmHWM')),flush=True)
        if r1>float(os.environ.get('MEMMAKS','99')): print('ULANG memori',flush=True); os._exit(3)      # muat ulang sebelum dimatikan sistem
def video(out,fps,a,z,langkah=1):      # bingkai bernomor pada hitungan 60 fps, yang sudah ada dilewati
    os.makedirs(out,exist_ok=True); sc.render.image_settings.quality=97
    for k in range(a,z,langkah):
        n=k*60//fps; f_=f'{out}/f{n:05d}.jpg'
        if os.path.exists(f_): continue
        t0=time.time(); atur(n/60.); t1=time.time(); sc.render.filepath=f'{out}/.tmp{n:05d}.jpg'; bpy.ops.render.render(write_still=True); os.replace(f'{out}/.tmp{n:05d}.jpg',f_); print('FRAME',n,round(t1-t0,1),round(time.time()-t1,1),flush=True)
if ar[0]=='cek': foto_(ar[1]); cek()
elif ar[0]=='tambal': tambal(os.path.abspath(ar[2]),open(ar[1][1:]).read().strip() if ar[1][0]=='@' else ar[1],os.environ.get('LAMA'))      # tambal <daftar|@berkas> <dir> 160 3, LAMA=<dir bingkai lama>
elif ar[0]=='video': video(os.path.abspath(ar[2]),*[int(q) for q in ar[1].split(',')])
elif ar[0]=='kilat':      # uji gerakan: bingkai berurutan kecil di beberapa bagian
    for a in ar[1].split(','): a=float(a)*60; video(os.path.abspath(ar[2]),30,int(a/2),int(a/2)+6)
else: foto_(ar[1])
