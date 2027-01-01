"""Peta 3D rute Tanah Grogot -> Gunung Embun (pembuka video). 1 satuan = 1 km, tinggi dilebihkan. python peta.py still <detik,..> <folder> [skala%] [spp]
Garis jalan & jarak: Google Maps (1 Jan 2027), disalin sebagai titik; relief: data ketinggian terbuka (medan.npz). Gambar peta Google tidak dipakai."""
import bpy, os, sys, math, json, time, numpy as np
from mathutils import Vector, Matrix
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import gaussian_filter, gaussian_filter1d
D1=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D1); import medan as md; ar=sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; COL=sc.collection; TZ=5.2; TOT=9.
# piksel (gambar potong) -> km; asal = Tanah Grogot (651,447), tujuan = puncak (96,555)
KM=.0381665*1.0   # 1 piksel = .0003433 derajat = 38,2 m
U_=[(651,447),(643,432),(630,418),(628,408),(617,392),(614,377),(606,370),(606,330),(598,290),(584,288),(575,293),(556,288),(541,275),(526,273),(520,262),(492,273),(463,282),(424,299),(391,306),(358,322),(334,325),(282,326),(262,344),(240,372),(220,398),(197,423),(172,430),(152,439),(127,441),(125,455),(152,455),(136,471),(112,491),(112,502),(109,540),(96,555)]
S_=[(651,447),(650,497),(615,516),(600,532),(540,478),(514,484),(503,491),(486,493),(469,504),(459,505),(443,494),(425,507),(409,508),(394,518),(371,511),(350,517),(342,530),(318,545),(290,560),(262,575),(250,580),(232,578),(216,580),(203,593),(187,606),(166,587),(155,597),(134,594),(129,583),(114,588),(106,572),(96,555)]
LL=lambda lat,lon:((lon-116.0030787)*111.2,(lat+1.9469154)*111.)
def jalur(P,sg=5): Q=np.array([((x-96)*KM,(555-y)*KM) for x,y in P]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; t=np.linspace(0,d[-1],900); Q=np.stack([np.interp(t,d,Q[:,i]) for i in(0,1)],1); return gaussian_filter1d(Q,sg,axis=0,mode='nearest')
def H(x,y): x=np.atleast_1d(np.asarray(x,float))*1000; y=np.atleast_1d(np.asarray(y,float))*1000; return np.maximum(md.asli(x,y),0)/1000*TZ
# ---------- bahan ----------
def M(n): m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; return m,t,next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED')
def polos(n,c,r=.5,em=0,ec=None): m,t,b=M(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Emission Color'].default_value=(*(ec or c),1); b.inputs['Emission Strength'].default_value=em; return m
bm,t,b=M('relief'); N=t.nodes.new; l=t.links.new; g=N('ShaderNodeNewGeometry'); sx=N('ShaderNodeSeparateXYZ'); l(g.outputs[0],sx.inputs[0])
def nz(sk,det,a,z): n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; l(g.outputs[0],n.inputs['Vector']); r=N('ShaderNodeMapRange'); l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
def mix(f,a,c,md_='MIX'):
    x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=md_
    for k,v in ((0,f),(6,a),(7,c)):
        if isinstance(v,tuple): x.inputs[k].default_value=(*v,1)
        elif isinstance(v,(int,float)): x.inputs[k].default_value=v
        else: l(v,x.inputs[k])
    return x.outputs[2]
def rg(v,a,z): r=N('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; l(v,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
vc=N('ShaderNodeVertexColor'); vc.layer_name='Col'; cs=N('ShaderNodeSeparateColor'); l(vc.outputs[0],cs.inputs[0])
c=mix(nz(1.7,8,.36,.64),(.070,.125,.028),(.150,.205,.050)); c=mix(rg(sx.outputs[2],.25,1.3),c,mix(nz(6,8,.35,.65),(.014,.048,.014),(.050,.110,.026))); c=mix(nz(.55,6,.56,.70),c,(.21,.17,.075)); c=mix(cs.outputs[0],c,(.030,.135,.185)); hz=N('ShaderNodeVectorMath'); hz.operation='DISTANCE'; l(g.outputs[0],hz.inputs[0]); hz.inputs[1].default_value=(9,4,0); hf=rg(hz.outputs['Value'],14,30); l(c,b.inputs['Base Color']); eh=N('ShaderNodeEmission'); eh.inputs[0].default_value=(.42,.66,.98,1); eh.inputs[1].default_value=.8; mh=N('ShaderNodeMixShader'); l(hf,mh.inputs[0]); l(b.outputs[0],mh.inputs[1]); l(eh.outputs[0],mh.inputs[2]); l(mh.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0])
rr=N('ShaderNodeMapRange'); l(cs.outputs[0],rr.inputs[0]); rr.inputs[3].default_value=.9; rr.inputs[4].default_value=.12; l(rr.outputs[0],b.inputs['Roughness']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.05; l(nz(26,6,.3,.7),bp.inputs['Height']); l(bp.outputs[0],b.inputs['Normal'])
def kisi(x0,x1,y0,y1,ds,nm,dz=0,lb=None):
    X,Y=np.meshgrid(np.arange(x0,x1,ds),np.arange(y0,y1,ds)); Z=H(X,Y); air=gaussian_filter((md._s(md.B,md.Bp,X*1000,Y*1000)<.6).astype('f4'),1.2); air=np.clip((air-.35)*3,0,1); Z=Z*(1-air)+dz; ny,nx=X.shape; i=np.arange(ny*nx).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1)
    F=F.reshape(-1,4) if lb is None else F[~((X[:-1,:-1]>lb[0])&(X[1:,1:]<lb[1])&(Y[:-1,:-1]>lb[2])&(Y[1:,1:]<lb[3]))]
    me=bpy.data.meshes.new(nm); me.vertices.add(nx*ny); me.vertices.foreach_set('co',np.stack([X,Y,Z],-1).astype('f4').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4')); me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.stack([air,air,air,np.ones_like(air)],-1).astype('f4').ravel()); me.materials.append(bm); me.update(calc_edges=True); me.shade_smooth(); o=bpy.data.objects.new(nm,me); COL.objects.link(o)
kisi(-6,27,-7,17,.028,'dekat'); kisi(-45,55,-45,55,.25,'jauh',-.03,(-5.5,26.5,-6.5,16.5))
# ---------- garis rute ----------
RUTE=[('utara',jalur(U_),polos('emas',(1,.36,.0),.45,1.0,(1,.30,.0))),('selatan',jalur(S_),polos('sian',(.0,.36,1),.45,.9,(.0,.30,1)))]; KRV={}
def sudah(nm): return KRV[nm]
for nm,Q,m in RUTE:
    Z=gaussian_filter1d(np.maximum.reduce([H(Q[:,0]+a,Q[:,1]+b_) for a in(-.06,0,.06) for b_ in(-.06,0,.06)]),2)+.07; P=np.c_[Q,Z]
    for tb,mt,dz in ((.115,m,0.),(.165,polos('tepi_'+nm,(.02,.025,.03),.7),-.10)):
        cu=bpy.data.curves.new(nm,'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.points.foreach_set('co',np.c_[P+[0,0,dz],np.ones(len(P))].astype('f4').ravel()); cu.bevel_depth=tb; cu.bevel_resolution=3; cu.use_fill_caps=True; cu.materials.append(mt); o=bpy.data.objects.new(nm,cu); COL.objects.link(o); KRV.setdefault(nm,dict(P=P,c=[]))['c'].append(cu)
# ---------- penanda & tulisan (menghadap kamera) ----------
F_='/usr/share/fonts/opentype/inter/'; 
def font(n):
    import glob
    for p in (F_+n+'.otf',)+tuple(glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True)):
        if os.path.exists(p): return bpy.data.fonts.load(p,check_existing=True)
PTH=polos('tul',(1,1,1),.5,1.7); HTM=polos('plat',(.012,.022,.030),.6); EMT=polos('tulemas',(1,.55,.06),.5,1.5,(1,.50,.05)); MRH=polos('pinm',(.85,.03,.03),.35,.25); SNT=polos('tulsian',(.15,.65,1),.5,1.5,(.12,.60,1)); LBL=[]
def plat(w,h,r=.35):
    V=[];r=min(r,h/2)
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)): V+=[(cx+r*math.cos(math.radians(a0+k*15)),cy+r*math.sin(math.radians(a0+k*15)),0) for k in range(7)]
    me=bpy.data.meshes.new('plat'); me.from_pydata(V,[],[tuple(range(len(V)))]); me.materials.append(HTM); return me
def label(x,y,isi,t0,uk=1.,tg=1.5,mt=None,pin=True,t1=99):      # isi: [(teks, ukuran, bahan)]
    z=float(H(x,y)[0]); e=bpy.data.objects.new('lb',None); COL.objects.link(e); e.location=(x,y,z+tg); hh=sum(u*1.28 for _,u,_ in isi); yy=hh/2; ww=0; O=[]
    for s_,u,m in isi:
        c=bpy.data.curves.new('t','FONT'); c.body=s_; c.size=u; c.font=font('Inter-Bold'); c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m); o=bpy.data.objects.new('t',c); COL.objects.link(o); o.parent=e; o.location=(0,yy-u*.64,.20); yy-=u*1.28; bpy.context.view_layer.update(); ww=max(ww,o.dimensions.x); O.append(o)
    p=bpy.data.objects.new('p',plat(ww+.55,hh+.30)); COL.objects.link(p); p.parent=e; p.location=(0,0,.17); O.append(p)
    if pin:
        for r0,r1,z0,z1,m in ((.035,.035,z,z+tg,PTH),(.0,.16,z+.02,z+.34,mt or MRH)):
            me=bpy.data.meshes.new('pin'); n=20; V=[(x+r*math.cos(k*6.2832/n),y+r*math.sin(k*6.2832/n),h) for r,h in ((r0,z0),(r1,z1)) for k in range(n)]; me.from_pydata(V,[],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))]); me.materials.append(m); o=bpy.data.objects.new('pin',me); COL.objects.link(o); O.append(o)
    for o in O: o.visible_shadow=False
    LBL.append((e,O,t0,t1,uk,hh)); return e
GE=(0.,0.); G_=LL(-1.9097,116.1936)
label(*G_,[('TANAH GROGOT',.78,PTH)],.2,tg=1.1); label(*GE,[('GUNUNG EMBUN',.84,EMT),('Desa Luan, Muara Samu',.60,PTH)],.6,tg=1.9)
JU=np.array(KRV['utara']['P']); JS=np.array(KRV['selatan']['P'])
def dekat(P,lat,lon): q=LL(lat,lon); i=int(np.argmin(np.hypot(P[:,0]-q[0],P[:,1]-q[1]))); return i,P[i]
T0,T1=1.0,6.3; kapan=lambda i:T0+(T1-T0)*i/899
for nm,lat,lon,P in (('Janju',-1.8415,116.1773,JU),('Lolo',-1.8827,116.0768,JU),('Olong Pinang',-1.9308,116.1238,JS),('Lempesu',-1.9537,116.0532,JS)):
    i,p=dekat(P,lat,lon); label(p[0],p[1],[(nm,.64,PTH)],kapan(i)-.1,tg=.95,mt=RUTE[0 if P is JU else 1][2])
i=520; label(17.2,6.4,[('JALUR UTARA',.50,EMT),('\u00b141 km \u2022 \u00b11 jam 5 menit',.60,PTH)],3.2,tg=1.0,pin=False); i=560; label(10.2,-1.6,[('JALUR SELATAN',.50,SNT),('\u00b131 km \u2022 \u00b11 jam',.60,PTH)],3.6,tg=1.7,pin=False)
for nm,pt in (('U',[(0,.9),(.34,-.5),(0,-.2),(-.34,-.5)]),):
    me=bpy.data.meshes.new('kompas'); me.from_pydata([(-y+16.2,x-1.6,float(H(16.2,-1.6)[0])+.3) for y,x in [(a_,b_) for a_,b_ in pt]],[],[(0,3,2),(0,2,1)]); me.materials.append(PTH); o=bpy.data.objects.new('kompas',me); COL.objects.link(o)
label(17.3,-1.4,[('UTARA',.42,PTH)],1.2,tg=.9,pin=False,t1=7.)
# ---------- Terios kecil di jalur utara & selatan ----------
TJ=json.load(open(D1+'/terios.json')); TR=[]
with bpy.data.libraries.load(D1+'/terios.blend') as (s_,d_): d_.objects=[n for n in s_.objects if n.startswith('terios_')]
for m in {m for o in d_.objects for m in o.data.materials if m}:
    p=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
    if p and m.name.split('.')[0]=='body': p.inputs['Base Color'].default_value=(.50,.008,.014,1); p.inputs['Coat Weight'].default_value=1
    if p and m.name.split('.')[0] in('GLASS','BLACK_GLASS'): p.inputs['Base Color'].default_value=(.01,.012,.015,1); p.inputs['Roughness'].default_value=.05
for nm in ('utara','selatan'):
    e=bpy.data.objects.new('mob',None); COL.objects.link(e); e.scale=(.30,)*3
    for o in d_.objects: q=o.copy(); COL.objects.link(q); q.parent=e; k=o.name.split('.')[0]; q.location=(0,0,0) if 'body' in k else TJ['w'][int(k[-1])]
    TR.append((e,KRV[nm]['P']))
# ---------- kabut pagi di lembah sekitar tujuan ----------
km_,t,b=M('kabutpeta'); N=t.nodes.new; l=t.links.new; g=N('ShaderNodeNewGeometry'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeBsdfDiffuse'); em.inputs[0].default_value=(.95,.95,.97,1); mx=N('ShaderNodeMixShader'); ob=N('ShaderNodeTexCoord'); ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; l(ob.outputs['Object'],ln.inputs[0]); f=rg(ln.outputs['Value'],6.5,1.0); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; l(f,mu.inputs[0]); l(nz(.8,7,.40,.66),mu.inputs[1]); m2=N('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.26; l(mu.outputs[0],m2.inputs[0]); l(m2.outputs[0],mx.inputs[0]); l(tr.outputs[0],mx.inputs[1]); l(em.outputs[0],mx.inputs[2]); l(mx.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0])
for k in range(6): me=bpy.data.meshes.new('kb'); z=.62+.055*k; me.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); me.materials.append(km_); o=bpy.data.objects.new('kb',me); o.location=(-1,0,z); COL.objects.link(o)
# ---------- cahaya, langit, kamera ----------
SUN=Vector((.62,-.62,.52)).normalized(); sl=bpy.data.lights.new('s','SUN'); sl.energy=4.6; sl.angle=.03; sl.color=(1,.86,.68); so=bpy.data.objects.new('s',sl); so.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); COL.objects.link(so)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs[0],sx.inputs[0]); cr=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],cr.inputs[0]); cr.color_ramp.elements[0].color=(.42,.66,.98,1); cr.color_ramp.elements[1].color=(.10,.28,.66,1); cr.color_ramp.elements[1].position=.45; t.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.8
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); COL.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'; cd.clip_end=400; cd.sensor_width=36; cd.clip_start=.02
KT=[(0,(31,9.5,9),(19.5,4.6,.4),25),(2.0,(30,5.6,15.5),(12.5,4.5,.2),25),(4.5,(28.3,4.4,17.6),(9.3,4.3,0),25),(6.6,(28.2,4.5,17.6),(9.0,4.4,.1),25),(8.0,(10.5,1.6,7.6),(1.6,.9,.9),25),(9.,(4.3,.5,3.0),(0,.1,1.3),25)]      # Grogot di bawah, Gunung Embun di atas (menghadap barat)
_t=np.arange(-1,TOT+1.001,.02); _p=PchipInterpolator([q[0] for q in KT],np.array([[*q[1],*q[2],q[3]] for q in KT],float))(np.clip(_t,0,TOT)); SPL=CubicSpline(_t,gaussian_filter1d(_p,20,axis=0,mode='nearest'));      # halus tanpa mundur balik
hl=lambda a,b_,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b_-a))))
def gerakkan(t):
    r=SPL(t); p=Vector(r[:3]); q=(Vector(r[3:6])-p).to_track_quat('-Z','Y'); cam.location=p; cam.rotation_quaternion=q; cd.lens=float(r[6]); f=min(1,max(0,(t-T0)/(T1-T0))); 
    for nm in KRV:
        for c in KRV[nm]['c']: c.bevel_factor_end=max(f,.0005)
    for e,P in TR:
        i=f*898; k=int(i); a=i-k; pt=P[k]*(1-a)+P[min(k+1,899)]*a; d=P[min(k+9,899)]-P[max(k-9,0)]; e.location=(*pt[:2],pt[2]+.05); e.rotation_euler=(0,-math.atan2(d[2],math.hypot(*d[:2])),math.atan2(d[1],d[0])); [setattr(c,'hide_render',not(T0-.6<t<T1+.5)) for c in e.children]
    for e,O,t0,t1,uk,hh in LBL:
        a=hl(t0,t0+.45,t)*(1-hl(t1,t1+.3,t)); [setattr(o,'hide_render',a<.02) for o in O]; d=(e.location-p).length; s_=uk*a*max(.02,d/(17.+9*hl(7,8.8,t))); e.rotation_mode='QUATERNION'; e.rotation_quaternion=q; e.scale=(s_,)*3
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; pct=float(ar[4]) if len(ar)>4 else 40; cy.samples=int(ar[5]) if len(ar)>5 else 8; sc.render.resolution_x=round(1080*pct/100); sc.render.resolution_y=round(1920*pct/100); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.transparent_max_bounces=16; cy.use_adaptive_sampling=False
sc.render.threads_mode='FIXED'; sc.render.threads=4; sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=.95; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
if __name__=='__main__' and ar[1]=='still':
    os.makedirs(ar[3],exist_ok=True)
    for x in ar[2].split(','): t0=time.time(); gerakkan(float(x)); sc.render.filepath=os.path.abspath(ar[3])+f'/peta{float(x):04.1f}.jpg'; bpy.ops.render.render(write_still=True); print('FOTO',x,round(time.time()-t0,1),flush=True)
