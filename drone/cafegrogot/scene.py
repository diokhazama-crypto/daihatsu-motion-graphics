"""POV Cafe di Grogot (malam). Satu kafe = satu berkas di folder ini (peer.py, knuffa.py, ...).
python drone/cafegrogot/scene.py <kafe> <sudut,sudut> <folder> [skala%] [spp]
Sumbu tiap kafe: muka bangunan di y=0, jalan di arah -y, z=0 permukaan jalan. Satuan meter, ditaksir dari foto (lihat sumber.md)."""
import os, sys, time
T0=time.time()
ar=sys.argv[1:]; HC=os.path.dirname(os.path.abspath(__file__)); D1=os.path.dirname(HC)
# pinjam material, mobil, orang, motor & pohon dari drone/penajam tanpa mengubahnya
__file__=D1+'/penajam/scene.py'; _p=open(__file__).read(); exec(compile(_p[:_p.index('PENUH=os.environ.get("JALUR")')],__file__,'exec'))
print('dasar',round(time.time()-T0,1),flush=True); exec(compile(open(D0+'/penajam/motor.py').read().replace("z=np.load(D0+f'/tex/motor_{n}.npz')","z=dict(np.load(D0+f'/tex/motor_{n}.npz'))"),'motor','exec'))      # dict: berkas motor dibaca sekali saja (muat jauh lebih cepat)
print('motor+orang',round(time.time()-T0,1),flush=True); NIGHT.default_value=0      # lampu ditaruh satu per satu, bukan pola lampu jalan bawaan
pi=math.pi
def pend(n,col,st,rough=.5): MT[n]=mat(n,(1,1,1),rough,ealways=st,ecol=col)
MT.update(hitam=mat('hitam',(.014,.014,.016),.42,spec=.6), kayum=mat('kayum',(.50,.27,.115),.42,coat=.3), kayug=mat('kayug',(.16,.075,.035),.45,coat=.3), putihd=halus_mat('putihd',(.78,.79,.80),(.70,.71,.73),.7,.6), abud=halus_mat('abud',(.36,.38,.42),(.28,.30,.34),.5,.7,.35,60), abug=halus_mat('abug',(.15,.16,.18),(.11,.12,.135),.6,.7,.3,60),
 kuningl=mat('kuningl',(.80,.50,.02),.4), aspalm=aspal2(), semen=halus_mat('semen',(.34,.34,.335),(.25,.25,.25),.8,.55,.3,40), ubinm=mat('ubinm',(.62,.60,.56),.10,spec=.8), oranyek=mat('oranyek',(.72,.30,.035),.42,coat=.2), batur=halus_mat('batur',(.075,.066,.05),(.20,.175,.125),2.2,.55,1.,5), pvk=mat('pvk',(.40,.385,.37),.62,tex='paving',ts=.42,bump='paving',bs=.5),
 kacab=glass_mat('kacab',(.93,.95,.95),.045), kacat=glass_mat('kacat',(.72,.80,.84),.07), kertas=mat('kertas',(.72,.68,.60),.8), kertas2=mat('kertas2',(.20,.19,.18),.8), hijaub=mat('hijaub',(.02,.28,.12),.5), helm=mat('helm',(.45,.58,.70),.2,coat=1), batub=halus_mat('batub',(.56,.43,.29),(.42,.31,.20),3,.7,.5,20))
pend('nyalap',(1,.97,.92),9); pend('nyalah',(1,.66,.32),14); MT['nyalabiru']=mat('nyalabiru',(.02,.04,.35),.3,ealways=.30,ecol=(.03,.08,1.)); pend('garisled',(1,.78,.42),8); pend('hurufputih',(.96,.98,1.),5)
def lampu_(p,en,col=(1,.84,.64),r=.10,ke=None,sud=None,uk=None):      # titik / sorot / panel cahaya
    if uk: d=bpy.data.lights.new('l','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=uk
    elif ke: d=bpy.data.lights.new('l','SPOT'); d.spot_size=math.radians(sud or 80); d.spot_blend=.6; d.shadow_soft_size=r
    else: d=bpy.data.lights.new('l','POINT'); d.shadow_soft_size=r
    d.energy=en; d.color=col; q=bpy.data.objects.new('l',d); q.location=p; q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
    if ke: q.rotation_euler=(Vector(ke)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return q
_F={}
def teks(s,x,y,z,t,m,tebal=.03,tepi=0.,font='InterDisplay-Bold',rata='CENTER',lebar=None):      # huruf timbul menghadap jalan
    f=_F.setdefault(font,bpy.data.fonts.load(f'/usr/share/fonts/opentype/inter/{font}.otf')) if font not in _F else _F[font]
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=f; c.size=t; c.extrude=tebal; c.offset=tepi; c.align_x=rata; c.resolution_u=4; o=bpy.data.objects.new('teks_'+s[:8],c); c.materials.append(MT[m]); o.location=(x,y,z); o.rotation_euler=(pi/2,0,0); COL.objects.link(o)
    if lebar: bpy.context.view_layer.update(); o.scale=(lebar/max(o.dimensions.x,1e-3),)*3
    return o
# ---- perabot: dibuat sekali, dipasang berkali-kali ----
def jadi(fn,n,halus=()): b=Batch(); fn(b); return b.build(n,False,halus)
def _kkayu(b,du='oranyek'):      # kursi kayu bersandaran, hadap -y
    for x in (-.20,.20): cap(b,du,(x,-.20,0),(x*.95,-.18,.44),.018,.021,8); cap(b,du,(x,.22,0),(x*.95,.20,.78),.018,.019,8); cap(b,du,(x*1.12,-.20,.64),(x*1.05,.20,.66),.016,.018,8)
    b.box(du,-.22,.22,-.21,.21,.42,.455); b.box(du,-.20,.20,.185,.215,.62,.78)
def _kbesi(b):       # kursi anyaman hitam berlengan
    for x in (-.24,.24): cap(b,'hitam',(x,-.24,0),(x,-.22,.64),.012,.012,8); cap(b,'hitam',(x,.24,0),(x,.27,.80),.012,.012,8); cap(b,'hitam',(x,-.22,.64),(x,.26,.68),.013,.013,8)
    b.cyl('hitam',0,0,.25,.26,.42,.45,24)
    N=13
    for k in range(N): a=-.25*pi+k/(N-1)*1.5*pi; p=(.26*math.cos(a),.26*math.sin(a)); cap(b,'hitam',(p[0],p[1],.44),(p[0]*1.06,p[1]*1.06,.62+.20*max(0,math.sin(a))),.009,.009,6)
    Q=[(.276*math.cos(a),.276*math.sin(a),.62+.20*max(0,math.sin(a))) for a in [-.25*pi+k/24*1.5*pi for k in range(25)]]; [cap(b,'hitam',Q[i],Q[i+1],.014,.014,6) for i in range(24)]
def _kkafe(b): _kkayu(b,'kayug')
def _mbulat(b): b.cyl('kayum',0,0,.38,.38,.68,.715,36); [cap(b,'hitam',(.10*math.cos(a),.10*math.sin(a),.68),(.27*math.cos(a+s),.27*math.sin(a+s),0),.008,.008,6) for a in [k*pi/2 for k in range(4)] for s in (-.3,.3)]
def _mkotak(b,du='kayum'): b.box(du,-.60,.60,-.36,.36,.71,.745); [b.box('hitam',sx*.54-.02,sx*.54+.02,sy*.30-.02,sy*.30+.02,0,.71) for sx in (-1,1) for sy in (-1,1)]
def _bangku(b):
    b.box('kayum',-.95,.95,-.17,.17,.42,.465)
    for x in (-.75,.75): [cap(b,'kayum',(x,s*.05,.42),(x+(.10 if x>0 else -.10),s*.19,0),.022,.026,8) for s in (-1,1)]; b.box('kayum',x-.02,x+.02,-.12,.12,.20,.24)
def _hidang(b):      # cangkir, gelas es kopi, piring
    for x,y in ((-.16,-.10),(.18,.12)): b.cyl('putihd',x,y,.065,.075,0,.010,20); b.cyl('putihd',x,y,.028,.042,.01,.07,18); b.cyl('kayug',x,y,.037,.037,.062,.064,18)
    b.cyl('kacab',.22,-.14,.030,.038,0,.15,18); b.cyl('kayum',.22,-.14,.029,.035,.004,.12,18); b.cyl('putihd',-.02,.10,.09,.11,0,.014,22); b.obox('kayum',-.02,.10,.09,.07,.014,.05,.4)
P_=dict(kk=jadi(_kkayu,'kk'),kb=jadi(_kbesi,'kb',('hitam',)),kf=jadi(_kkafe,'kf'),mb=jadi(_mbulat,'mb'),mk=jadi(_mkotak,'mk'),bk=jadi(_bangku,'bk'),hd=jadi(_hidang,'hd',('putihd','kacab')))
def pasang(n,x,y,z=0,a=0,s=1): return inst(P_[n],(x,y,z),a,s)
def semeja(x,y,z,a=0,kursi='kf',meja='mk',n=4,orang=()):      # meja + kursi + orang duduk (hadap meja)
    pasang(meja,x,y,z,a); pasang('hd',x,y,z+(.745 if meja=='mk' else .715),a+.3); K=((-.32,.62,0),(.32,.62,0),(-.32,-.62,pi),(.32,-.62,pi)) if meja=='mk' else ((0,.66,0),(0,-.66,pi),(.66,0,-pi/2),(-.66,0,pi/2))
    for i,(dx,dy,r) in enumerate(K[:n]):
        X,Y=x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a); pasang(kursi,X,Y,z,a+r)
        if i<len(orang) and orang[i]: hidup(orang[i],X,Y,z-.06,a+r,'ngopi')
def tropis(seed,n,h,pj,lb):      # tanaman daun lebar
    g=np.random.default_rng(seed); b=Batch()
    for i in range(n):
        a=i*2.4+g.normal(0,.3); e=g.uniform(.75,1.45); L=pj*g.uniform(.7,1.15); q=np.array([.05*math.cos(a),.05*math.sin(a),0.]); tk=h*g.uniform(.3,1.); k=np.array(((.05,.20,.03),(.08,.27,.04),(.03,.14,.025))[g.integers(3)])*g.uniform(.8,1.2); u=q+np.array([math.cos(a)*tk*.25,math.sin(a)*tk*.25,tk]); cap(b,'leaf',tuple(q),tuple(u),.010,.008,5,1,tuple(k*.8)); q=u; pr=None
        for j in range(9):
            w=lb*math.sin(pi*min(1,(j+.35)/8.6))**.7; t=e-j*.19; sd=np.array([-math.sin(a),math.cos(a),0]); l_,r_=q-sd*w+np.array([0,0,w*.3]),q+sd*w+np.array([0,0,w*.3])
            if pr is not None: b.add('leaf',[tuple(pr[0]),tuple(pr[1]),tuple(q),tuple(l_),tuple(pr[2]),tuple(r_)],[(0,1,2,3),(1,4,5,2)],None,tuple(k*(1.1 if j%2 else .95)))
            pr=(l_,q,r_); q=q+np.array([math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)])*L/9
    return b.build(f'tropis{seed}',False)
TR=[tropis(1,16,.45,.55,.10),tropis(2,13,.7,.62,.14),tropis(3,26,.25,.50,.045)]
def kisi(b,x0,x1,y,z0,z1,vx,hz,m='hitam',t=.03,d=.05):      # rangka kaca
    for x in (x0,x1,*vx): b.box(m,x-t,x+t,y-d,y+d,z0,z1)
    for z in (z0,z1,*hz): b.box(m,x0,x1,y-d+.004,y+d-.004,z-t,z+t)
def lipat(b,x0,x1,y,z0,z1,m='hitam',n=8):      # pintu lipat besi yang terbuka
    for k in range(n): a,c=x0+(x1-x0)*k/n,x0+(x1-x0)*(k+1)/n; ya,yc=(y,y-.13) if k%2 else (y-.13,y); b.quad(m,(a,ya,z0),(c,yc,z0),(c,yc,z1),(a,ya,z1)); cap(b,m,(c,yc,z0),(c,yc,z1),.012,.012,6)
def gantung(b,x,y,z,zt): cap(b,'hitam',(x,y,z+.13),(x,y,zt),.005,.005,5); b.cyl('hitam',x,y,.05,.022,z+.06,z+.13,14); [b.cyl('nyalah',x,y,.045*math.sin(pi*k/6),.045*math.sin(pi*(k+1)/6),z+.06-.045*(1-math.cos(pi*(6-k)/6)),z+.06-.045*(1-math.cos(pi*(5-k)/6)),14,cap=False) for k in range(6)]
KAM={}; kafe=ar[0]; exec(compile(open(HC+'/perabot.py').read(),'perabot','exec')); exec(compile(open(f'{HC}/{kafe}.py').read(),kafe,'exec'))
# ---- langit malam biru tua + cahaya bulan tipis ----
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs[0],sx.inputs[0]); cr=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],cr.inputs[0])
cr.color_ramp.elements[0].color=(.050,.060,.105,1); cr.color_ramp.elements[1].color=(.006,.011,.034,1); cr.color_ramp.elements[1].position=.55; bg=t.nodes.new('ShaderNodeBackground'); t.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('LANGIT','1.0')); t.links.new(bg.outputs[0],t.nodes.new('ShaderNodeOutputWorld').inputs[0])
d=bpy.data.lights.new('bulan','SUN'); d.energy=.10; d.color=(.55,.70,1.); d.angle=.03; q=bpy.data.objects.new('bulan',d); q.rotation_euler=(.7,-.35,.3); COL.objects.link(q)
cd=bpy.data.cameras.new('cam'); cd.clip_end=3000; cd.sensor_width=36; cam=bpy.data.objects.new('cam',cd); COL.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'
pct=float(ar[3]) if len(ar)>3 else 40; spp=int(ar[4]) if len(ar)>4 else 32
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100); cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH')
cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=12; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.use_light_tree=True
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','1.45')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=96
orang_bergerak(3.); os.makedirs(ar[2],exist_ok=True); print('MUAT',round(time.time()-T0,1),len(bpy.data.objects),flush=True)
def foto(daftar):
    for nm in daftar.split(','):
        p,tg,lens=KAM[nm]; cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=lens; t0=time.time(); sc.render.filepath=f'{os.path.abspath(ar[2])}/{kafe}_{nm}.jpg'; bpy.ops.render.render(write_still=True); print('FOTO',nm,round(time.time()-t0,1),flush=True)
if ar[1]!='siaga': foto(ar[1])
else:      # adegan tetap dimuat; tulis ke <folder>/minta_<kafe>.txt: nama sudut, 'nama=x,y,z,tx,ty,tz,lensa', 'mutu <skala%> <spp>', 'py <berkas>', atau 'selesai'
    f_=f'{ar[2]}/minta_{kafe}.txt'; print('SIAGA',flush=True)
    while True:
        if os.path.exists(f_):
            q_=open(f_).read().split(); os.remove(f_)
            if q_[:1]==['selesai']: break
            try:
                if q_[0]=='mutu': sc.render.resolution_x,sc.render.resolution_y=round(10.8*float(q_[1])),round(19.2*float(q_[1])); cy.samples=int(q_[2]); q_=q_[3:]
                if q_ and q_[0]=='py': exec(compile(open(q_[1]).read(),q_[1],'exec'),globals()); q_=q_[2:]
                for a_ in q_:
                    if '=' in a_: nm,v=a_.split('='); v=[float(c_) for c_ in v.split(',')]; KAM[nm]=(tuple(v[:3]),tuple(v[3:6]),v[6]); foto(nm)
                    else: foto(a_)
            except Exception as e_: print('GAGAL',repr(e_),flush=True)
            print('BERES',flush=True)
        time.sleep(.3)
