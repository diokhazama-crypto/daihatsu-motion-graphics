# membuat manusia realistis dari data MakeHuman (keluaran CC0): bentuk tubuh, kulit foto, baju, rambut, pose
# pakai: python buat_orang.py <folder data makehuman> <folder tekstur olahan> <keluaran.blend>
import bpy,numpy as np,json,math,sys,os,re
D,TX,OUT=sys.argv[1:4]
z=np.load(D+'/3dobjs/base.npz'); BC=z['coord'].astype(float); BF,BU,BT,BG=z['fvert'],z['fuvs'],z['texco'],z['group']
nm=z['fgstr'].tobytes().decode(); GN=[]; ix=list(z['fgidx'])+[len(nm)]; GN=[nm[a:b_].strip('\0 ') for a,b_ in zip(ix,ix[1:])]
T=np.load(D+'/targets.npz'); KEY=set(T.files); SK=json.load(open(D+'/rigs/default.mhskel')); WJ=json.load(open(D+'/rigs/default_weights.mhw'))['weights']
BN=list(SK['bones']); BI={b:i for i,b in enumerate(BN)}
WM=np.zeros((len(BC),len(BN)))
for b,l in WJ.items():
    if b in BI and len(l):
        a=np.array(l); WM[a[:,0].astype(int),BI[b]]=a[:,1]
no=WM.sum(1)==0; WM[no,BI['root']]=1; WM/=WM.sum(1)[:,None]
def tambah(C,nama,w):
    k='targets/'+nama
    if k+'.index' not in KEY: print('tidak ada',nama); return
    v=T[k+'.vector']; v=v*1e-3 if v.dtype.kind in 'iu' else v.astype(float)
    if len(v): C[T[k+'.index']]+=w*v
def bvh(f):
    L=open(f).read().split('\n'); st=[];J=[];i=0
    while not L[i].startswith('MOTION'):
        w=L[i].split(); i+=1
        if not w: continue
        if w[0] in('ROOT','JOINT'): cur=w[1]
        elif w[0]=='End': cur=None
        elif w[0]=='CHANNELS' and cur: J.append((cur,w[2:]))
    v=list(map(float,' '.join(L[i+3:]).split())); R={}; k=0; Cv=np.array([[1,0,0],[0,0,1],[0,-1,0.]])
    for n,ch in J:
        M=np.eye(3)
        for c in ch:
            a=v[k]; k+=1
            if 'rot' in c:
                t=math.radians(a); c_,s_=math.cos(t),math.sin(t); M=M@{'X':np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]]),'Y':np.array([[c_,0,s_],[0,1,0],[-s_,0,c_]]),'Z':np.array([[c_,-s_,0],[s_,c_,0],[0,0,1.]])}[c[0]]
        R[n]=Cv@M@Cv.T
    return R
def lurus(a,b):                       # rotasi terkecil dari arah a ke arah b
    a=a/np.linalg.norm(a); b=np.array(b,float); b/=np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def pose_kerja(n):                    # pose khusus: tulang -> (tulang ujung, arah)  x kiri badan, y atas, z depan
    R={}; tg=lambda s,a,b: R.update({f'upperarm01.{s}':(f'lowerarm01.{s}',a),f'lowerarm01.{s}':(f'wrist.{s}',b)}); kk=lambda s,a,b,c: R.update({f'upperleg01.{s}':(f'lowerleg01.{s}',a),f'lowerleg01.{s}':(f'foot.{s}',b),f'foot.{s}':(f'toe3-1.{s}',c)})
    pg=lambda d,h=None: R.update({'spine05':('spine01',d),**({'neck01':('head',h)} if h else {})}); sg=(('L',1),('R',-1))
    if n=='motor':
        pg((0,1,.10),(0,1,.16))
        for s,k in sg: kk(s,(k*.20,-.22,1),(-k*.06,-1,.12),(k*.12,-.25,1)); tg(s,(k*.35,-.93,.10),(k*.05,-.40,.92))
    if n in('jongkok','jongkok2'):
        pg((0,1,.42) if n=='jongkok' else (.12,1,.55),(0,1,.25)); kk('L',(.42,.12,1),(-.06,-1,-.42),(.2,-.36,1)); kk('R',(-.36,-.42,1),(0,-1,-.78),(-.1,-.62,.8)) if n=='jongkok2' else kk('R',(-.42,.12,1),(.06,-1,-.42),(-.2,-.36,1))
        tg('L',(.22,-.55,.85),(-.18,.12,1)); tg('R',(-.22,-.75,.62),(.10,.22,1) if n=='jongkok' else (.30,-.35,.9))
    if n=='bungkuk': pg((0,.72,.82),(0,.55,.9)); kk('L',(.10,-1,.22),(0,-1,-.16),(.12,-.36,1)); kk('R',(-.16,-1,-.02),(0,-1,-.10),(-.2,-.36,1)); tg('L',(.2,-.9,.55),(-.12,-.35,1)); tg('R',(-.2,-.85,.62),(.15,-.10,1))
    if n=='papan': tg('L',(.22,-1,.28),(-.55,.12,1)); tg('R',(-.25,-.95,.35),(.42,.38,1)); R['neck01']=('head',(.05,1,.34))
    if n=='bicara': tg('R',(-.30,-1,.22),(-.12,.35,1)); tg('L',(.20,-1,.02),(.02,-1,.22))
    if n=='bicara2': tg('R',(-.26,-1,.30),(.15,.12,1)); tg('L',(.28,-1,.25),(.18,.30,1))
    if n=='tunjuk': tg('L',(.75,-.62,.45),(.85,.05,.55)); tg('R',(-.16,-1,.03),(-.03,-1,.18))
    if n=='santai': tg('L',(.17,-1,.0),(.0,-1,.20)); tg('R',(-.17,-1,.03),(0,-1,.26))
    if n=='depan': tg('L',(.24,-1,.12),(-.72,-.38,.72)); tg('R',(-.24,-1,.12),(.72,-.36,.74))
    if n=='sambut': tg('R',(-.28,-1,.20),(-.70,.10,.85)); tg('L',(.20,-1,.04),(-.35,-.55,.75))
    return R
def rig(C,R):
    J=lambda n:C[SK['joints'][n]].mean(0); H={b:J(SK['bones'][b]['head']) for b in BN}; G={};P={}
    def go(b):
        if b in G: return
        p=SK['bones'][b]['parent']; r=R.get(b,np.eye(3))
        if isinstance(r,tuple): go(p); G[b]=lurus(G[p]@(H[r[0]]-H[b]),r[1])@G[p]; P[b]=G[p]@(H[b]-H[p])+P[p]; return
        if p: go(p); G[b]=G[p]@r; P[b]=G[p]@(H[b]-H[p])+P[p]
        else: G[b]=r; P[b]=H[b]
    for b in BN: go(b)
    return np.stack([G[b] for b in BN]),np.stack([P[b]-G[b]@H[b] for b in BN])
def kulit(V,W,A): G,t=A; o=np.zeros_like(V); 
def pose(V,W,A):
    G,t=A; o=np.zeros_like(V)
    for i in range(len(BN)):
        m=W[:,i]>0
        if m.any(): o[m]+=W[m,i][:,None]*(V[m]@G[i].T+t[i])
    return o
_rx=lambda g:np.array([[1,0,0],[0,math.cos(math.radians(g)),-math.sin(math.radians(g))],[0,math.sin(math.radians(g)),math.cos(math.radians(g))]]); _ry=lambda g:np.array([[math.cos(math.radians(g)),0,math.sin(math.radians(g))],[0,1,0],[-math.sin(math.radians(g)),0,math.cos(math.radians(g))]])
EKSP=dict(kedip={**{f'orbicularis03.{q}':_rx(30) for q in 'LR'},**{f'orbicularis04.{q}':_rx(-6) for q in 'LR'}},lirik={f'eye.{q}':_ry(16) for q in 'LR'},mulut={'jaw':_rx(5)})
def mhclo(f):
    V=[];sc={};dl=[];mode=0
    for l in open(f):
        w=l.split()
        if not w or w[0][0]=='#': continue
        if w[0] in('x_scale','y_scale','z_scale'): sc[w[0][0]]=(int(w[1]),int(w[2]),float(w[3])); continue
        if w[0]=='verts': mode=1; continue
        if w[0]=='delete_verts': mode=2; continue
        if mode==1 and re.match(r'^\d',w[0]): V.append([float(q) for q in w]); continue
        if mode==2:
            q=l.replace('-',' - ').split(); i=0
            while i<len(q):
                if i+2<len(q) and q[i+1]=='-': dl+=range(int(q[i]),int(q[i+2])+1); i+=3
                else: dl.append(int(q[i])); i+=1
            continue
    return V,sc,dl
def pasang(C,f):
    V,sc,dl=mhclo(f); s=np.array([abs(C[sc[a][0]][k]-C[sc[a][1]][k])/sc[a][2] if a in sc else .1 for k,a in enumerate('xyz')]); P=np.zeros((len(V),3)); W=np.zeros((len(V),len(BN)))
    for i,v in enumerate(V):
        if len(v)==1: P[i]=C[int(v[0])]; W[i]=WM[int(v[0])]
        else: ii=[int(q) for q in v[:3]]; w=np.array(v[3:6]); P[i]=w@C[ii]+np.array(v[6:9])*s; ww=np.clip(w,0,None); W[i]=(ww/ww.sum())@WM[ii]
    n=np.load(f.replace('.mhclo','.npz')); return P,W/W.sum(1)[:,None],n['fvert'],n['fuvs'],n['texco'],dl
MC={}
def halusin(P,F,U,TC,H=None,amp=.18):  # kain dihaluskan (subdivisi) lalu lipatan benar-benar ditimbulkan
    me=bpy.data.meshes.new('t'); FF=[];UU=[]
    for f,u in zip(F,U):
        q=[(int(a),int(c)) for a,c in zip(f,u)]; q=q[:3] if q[3]==q[0] else q; FF.append([a for a,_ in q]); UU+=[tuple(TC[c]) for _,c in q]
    me.from_pydata([tuple(v) for v in P],[],FF); me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.array(UU,'f').ravel()); ob=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(ob); m=ob.modifiers.new('s','SUBSURF'); m.levels=1; m.render_levels=1; m.boundary_smooth='PRESERVE_CORNERS'
    e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); m2=e.to_mesh(); nv,nl=len(m2.vertices),len(m2.loops); V=np.empty(nv*3,'f'); m2.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); N_=np.empty(nv*3,'f'); m2.vertices.foreach_get('normal',N_); N_=N_.reshape(-1,3); L=np.empty(nl,'i'); m2.loops.foreach_get('vertex_index',L); T=np.empty(nl*2,'f'); m2.uv_layers[0].data.foreach_get('uv',T); T=T.reshape(-1,2)
    if H is not None:
        n=H.shape[0]; h=H[np.clip(((1-T[:,1])*n).astype(int),0,n-1),np.clip((T[:,0]*n).astype(int),0,n-1)]; hv=np.bincount(L,h,nv)/np.maximum(np.bincount(L,minlength=nv),1); V+=N_*(hv*amp)[:,None]
    e.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return V,L.reshape(-1,4),np.arange(nl).reshape(-1,4),T
def helai(P,F,U,TC,tex,gaya,sd,C):    # helai rambut satu per satu di atas rambut dasar: arah sisir, tepi dahi lembut, siluet tidak licin
    r=np.random.default_rng(sd); im=bpy.data.images.load(tex,check_existing=True); w,h=im.size; al=np.empty(w*h*4,'f'); im.pixels.foreach_get(al); al=al.reshape(h,w,4)[...,3]
    T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]); TU=np.concatenate([U[:,[0,1,2]],U[:,[0,2,3]]]); a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; n=np.cross(b-a,c-a); ar=np.linalg.norm(n,axis=1); ok=ar>1e-7; T,TU,n,ar=T[ok],TU[ok],n[ok],ar[ok]
    n_=dict(cowok=6500,ikat=9000,urai=20000)[gaya]; k=r.choice(len(T),n_*2,p=ar/ar.sum()); q=r.random((n_*2,2)); s_=q.sum(1)>1; q[s_]=1-q[s_]; B=np.stack([1-q.sum(1),q[:,0],q[:,1]],1); p=(P[T[k]]*B[...,None]).sum(1); uv=(TC[TU[k]]*B[...,None]).sum(1); A_=al[np.clip((uv[:,1]*h).astype(int),0,h-1),np.clip((uv[:,0]*w).astype(int),0,w-1)]
    lo,hi=C.min(0),C.max(0); ct=(lo+hi)/2; nn=n[k]/ar[k][:,None]; nn*=np.sign(((p-ct)*nn).sum(1))[:,None]+1e-9
    j=A_>(.12 if gaya=='cowok' else .45)
    j=np.where(j)[0][:n_]; p,nn,A_=p[j],nn[j],A_[j]; m=len(p); hh=(p[:,1]-lo[1])/(hi[1]-lo[1])
    if gaya=='cowok': pu=np.array([ct[0]+.12,hi[1],ct[2]-.42]); d=p-pu; d[:,1]-=.25; l=r.uniform(.16,.34,m)*(.55+.8*np.clip(hh*1.6-.6,0,1)); lf=r.uniform(.03,.20,m)
    elif gaya=='ikat': d=np.array([ct[0],ct[1]+.15,lo[2]-.25])-p; l=r.uniform(.45,.95,m); lf=np.where(r.random(m)<.05,.12,.015)
    else: d=np.stack([(p[:,0]-ct[0])*.7*np.clip(hh*2,0,1),-np.ones(m),np.where(p[:,2]>ct[2],-.45,-.1)],1); l=r.uniform(.6,1.2,m); lf=np.where(r.random(m)<.05,.08,.012)
    d=d/np.linalg.norm(d,axis=1)[:,None]+r.normal(0,.16 if gaya=='cowok' else .05,(m,3)); d-=nn*(d*nn).sum(1)[:,None]; d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; sd_=np.cross(d,nn); tepi=(A_<.8)[:,None]; p=p-d*l[:,None]*np.where(tepi,.30 if gaya=='cowok' else .07,.05 if gaya=='cowok' else .02)+nn*.012; wd=r.uniform(.006,.011,m)[:,None]; blk=r.normal(0,.10,m)[:,None]
    V=[];ns=4; rl=r.normal(0,.75 if gaya!='cowok' else .35,m)[:,None]; mir=sd_*np.cos(rl)+nn*np.sin(rl)      # tiap helai miring berbeda supaya kilapnya pecah alami
    for i in range(ns):
        t=i/(ns-1); c_=p+d*l[:,None]*t+nn*(l*lf*np.sin(t*2.3)/.75)[:,None]*1.+sd_*l[:,None]*blk*t*t; e=wd*(1-.85*t**1.5); V+=[c_-mir*e,c_+mir*e]
    if gaya!='cowok':                 # ikuti lengkung kepala supaya helai tidak melayang
        from mathutils.bvhtree import BVHTree
        bv=BVHTree.FromPolygons([tuple(v) for v in P],[[int(x) for x in f] if f[3]!=f[0] else [int(x) for x in f[:3]] for f in F])
        for i in range(1,ns):
            for z_ in range(m):
                mid=(V[2*i][z_]+V[2*i+1][z_])/2; h_=bv.find_nearest(tuple(mid),.6)
                if h_[0] is not None: g_=np.array(h_[0])+nn[z_]*(.012+lf[z_]*l[z_]*i/ns)-mid; V[2*i][z_]+=g_; V[2*i+1][z_]+=g_
    if gaya=='urai':                  # buang helai yang menutupi wajah atau mencuat
        Q=np.stack(V); wj=((np.abs(Q[...,0]-ct[0])<.60)&(Q[...,2]>ct[2]+.40*(hi[2]-ct[2]))&(Q[...,1]<lo[1]+.74*(hi[1]-lo[1]))).any(0); jr=np.array([max((bv.find_nearest(tuple(Q[k_,z_]),9)[3] or 0) for k_ in (3,5,7)) for z_ in range(m)]); sm=~wj&(jr<.10); V=list(Q[:,sm]); m=int(sm.sum())
    V=np.concatenate(V); I=np.arange(m); FF=np.concatenate([np.stack([I+2*i*m,I+(2*i+1)*m,I+(2*i+3)*m,I+(2*i+2)*m],1) for i in range(ns-1)]); cu=r.random(m); TT=np.concatenate([np.stack([cu,np.full(m,.06+.88*i/(ns-1))],1) for i in range(ns) for _ in (0,1)]); return V,FF,FF,TT
def tex_helai():
    f=TX+'/helai.png'; im=bpy.data.images.new('helai',64,64); r=np.random.default_rng(3); a=np.ones((64,64,4),'f'); k=np.exp(r.normal(0,.35,64))[None,:,None]; v=np.linspace(.75,1.35,64)[:,None,None]; a[...,:3]=np.clip(np.array((.036,.027,.022))*k*v,0,.5); im.pixels.foreach_set(a.ravel()); im.filepath_raw=f; im.file_format='PNG'; im.save(); return f
def tali_putih():                     # tali ID card putih
    f=TX+'/tali_putih.png'
    if not os.path.exists(f): i_=bpy.data.images.new('tali_putih',8,8); i_.pixels.foreach_set(np.tile(np.array((.93,.93,.92,1),'f'),64)); i_.filepath_raw=f; i_.file_format='PNG'; i_.save()
    return f
def mat(name,tex,kind):
    k=(tex,kind)
    if k in MC: return MC[k]
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(tex); 
    LB=1536 if kind in('kain','kulit') else 1024
    if max(im.image.size)>LB: q=LB/max(im.image.size); im.image.scale(int(im.image.size[0]*q),int(im.image.size[1]*q))
    im.image.pack(); t.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=dict(kulit=.46,kain=.88,rambut=.72,helai=.50,mata=.08,sepatu=.45,helm=.18,visor=.03)[kind]
    if kind=='rambut': g_=t.nodes.new('ShaderNodeMixRGB'); g_.blend_type='MULTIPLY'; g_.inputs[0].default_value=1; g_.inputs[2].default_value=(.32,.27,.24,1); t.links.new(im.outputs[0],g_.inputs[1]); e_=t.nodes.new('ShaderNodeMixRGB'); e_.inputs[0].default_value=.8; e_.inputs[2].default_value=(.020,.015,.012,1); t.links.new(g_.outputs[0],e_.inputs[1]); t.links.new(e_.outputs[0],b.inputs['Base Color'])
    if kind in('rambut','helai'): b.inputs['Specular IOR Level'].default_value=.10 if kind=='rambut' else .22
    if kind in('rambut','mata'): t.links.new(im.outputs[1],b.inputs['Alpha'])
    if kind=='kulit':                 # pori, kerut halus, kilap minyak yang tidak rata
        gm=t.nodes.new('ShaderNodeTexCoord'); vo=t.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=620; n1=t.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=170; n1.inputs['Detail'].default_value=5; n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=26; n2.inputs['Detail'].default_value=3
        for q_ in (vo,n1,n2): t.links.new(gm.outputs['Object'],q_.inputs['Vector'])
        b1=t.nodes.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=.30; b1.inputs['Distance'].default_value=.0009; t.links.new(vo.outputs[0],b1.inputs['Height']); b3=t.nodes.new('ShaderNodeBump'); b3.inputs['Strength'].default_value=.22; b3.inputs['Distance'].default_value=.0016; t.links.new(n1.outputs[0],b3.inputs['Height']); t.links.new(b1.outputs[0],b3.inputs['Normal']); t.links.new(b3.outputs[0],b.inputs['Normal'])
        rm=t.nodes.new('ShaderNodeMapRange'); rm.inputs[1].default_value=.3; rm.inputs[2].default_value=.7; rm.inputs[3].default_value=.40; rm.inputs[4].default_value=.62; t.links.new(n2.outputs[0],rm.inputs[0]); t.links.new(rm.outputs[0],b.inputs['Roughness'])
        cm=t.nodes.new('ShaderNodeMapRange'); cm.inputs[1].default_value=.3; cm.inputs[2].default_value=.7; cm.inputs[3].default_value=.90; cm.inputs[4].default_value=1.07; t.links.new(n2.outputs[0],cm.inputs[0]); cx=t.nodes.new('ShaderNodeMixRGB'); cx.blend_type='MULTIPLY'; cx.inputs[0].default_value=1; t.links.new(im.outputs[0],cx.inputs[1]); t.links.new(cm.outputs[0],cx.inputs[2]); t.links.new(cx.outputs[0],b.inputs['Base Color'])
        b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(.012,.005,.002); b.inputs['Subsurface Scale'].default_value=1; b.inputs['Specular IOR Level'].default_value=.4
    if kind=='kain': b.inputs['Specular IOR Level'].default_value=.2; b.inputs['Sheen Weight'].default_value=.15
    if kind=='visor': b.inputs['Alpha'].default_value=.22
    tg={'s1':'01','s2':'01','mek':'01','s3':'03','s4':'03','s5':'03','s6':'03'}.get(os.path.basename(tex)[:-4])
    if kind=='kain' and tg: hi=t.nodes.new('ShaderNodeTexImage'); hi.image=bpy.data.images.load(f'{TX}/tinggi{tg}.png',check_existing=True); hi.image.colorspace_settings.name='Non-Color'; hi.image.pack(); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1.0; bp.inputs['Distance'].default_value=.012; t.links.new(hi.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.80
    if kind=='kain' and tg:           # anyaman kain halus, terlihat saat dekat
        g=bpy.data.images.get('anyam')
        if not g:
            g=bpy.data.images.new('anyam',64,64); Y_,X_=np.mgrid[0:64,0:64]/64.; a1=np.abs(np.sin(X_*8*np.pi)); a2=np.abs(np.sin(Y_*8*np.pi)); ck=((X_*8).astype(int)+(Y_*8).astype(int))%2; h_=np.where(ck==0,a1**.6*(.55+.45*a2),a2**.6*(.55+.45*a1)); q_=np.ones((64,64,4),'f'); q_[...,:3]=h_[...,None]; g.colorspace_settings.name='Non-Color'; g.pixels.foreach_set(q_.ravel()); g.filepath_raw=TX+'/anyam.png'; g.file_format='PNG'; g.save(); g.pack()
        uv=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(70,70,70); an=t.nodes.new('ShaderNodeTexImage'); an.image=g; t.links.new(uv.outputs['UV'],mp.inputs[0]); t.links.new(mp.outputs[0],an.inputs[0])
        b2=t.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.55; b2.inputs['Distance'].default_value=.0012; t.links.new(an.outputs[0],b2.inputs['Height']); t.links.new(bp.outputs[0],b2.inputs['Normal']); t.links.new(b2.outputs[0],b.inputs['Normal'])
        mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.80; mr.inputs[4].default_value=1.10; t.links.new(an.outputs[0],mr.inputs[0]); mk=t.nodes.new('ShaderNodeMixRGB'); mk.blend_type='MULTIPLY'; mk.inputs[0].default_value=1; t.links.new(im.outputs[0],mk.inputs[1]); t.links.new(mr.outputs[0],mk.inputs[2]); t.links.new(mk.outputs[0],b.inputs['Base Color'])
    MC[k]=m; return m
def bungkus_hijab(C,masuk=False):                 # hijab: selubung dari kepala turun ke bahu & dada, lubang wajah, lipatan halus
    from mathutils.kdtree import KDTree
    ii=[i for i in range(13380) if C[i,1]>3.1 and abs(C[i,0])<2.9]; Q=C[ii]; hj=C[SK['joints']['head____head']].mean(0); yt=Q[:,1].max(); cz=hj[2]+.12; na,ny=96,64; Y=np.linspace(yt+.10,3.3,ny); A_=np.arange(na)*2*np.pi/na
    ra=np.hypot(Q[:,0],Q[:,2]-cz); an=np.arctan2(Q[:,0],Q[:,2]-cz); r=np.zeros((ny,na))
    for j,y in enumerate(Y):
        d=np.exp(-((Q[:,1]-y)/.16)**2); s_=d>.05
        for i,a in enumerate(A_): w=np.exp(-((np.angle(np.exp(1j*(an-a))))/.16)**2)*d; w[~s_]=0; r[j,i]=(ra*(w>.25)).max()
    r=np.where(r>0,r,0.02); yh=hj[1]+.35; T_m=[i for i in range(13380) if abs(C[i,0])<.12 and hj[1]-1.7<C[i,1]<hj[1] and C[i,2]>cz]; ys=np.arange(hj[1]-1.6,hj[1]-.1,.04); zf=np.array([max([C[k,2] for k in T_m if abs(C[k,1]-y)<.07] or [-9]) for y in ys]); zd=zf[(ys<hj[1]-.55)].max(); dg=ys[np.argmax(zf>zd-.16)]; print('dagu',round(dg-hj[1],2))     # titik bawah dagu
    for i in range(na):                # leher ditutup: garis lurus dari rahang ke bahu
        a=abs(np.angle(np.exp(1j*A_[i]))); j0=np.argmin(abs(Y-(dg+.02 if a<1.0 else dg+.02+(hj[1]-.25-dg)*min(1,(a-1.0)/.7)))); cap_=2.05 if a<.9 or a>2.3 else 1.75; j1=next((j for j in range(j0+3,ny) if r[j,i]>=cap_*.86),ny-1); t=(np.arange(j0,j1+1)-j0)/(j1-j0); r[j0:j1+1,i]=np.maximum(r[j0:j1+1,i]*0+r[j0,i]*(1-t)+max(r[j1,i],.9)*t,np.minimum(r[j0:j1+1,i],cap_)); r[j1:,i]=np.maximum(r[j1,i],np.minimum(r[j1:,i],cap_))
    if masuk:                         # ujung jilbab masuk ke kerah kemeja
        for i in range(na): a=abs(np.angle(np.exp(1j*A_[i]))); y0=dg+.02 if a<1.0 else dg+.02+(hj[1]-.25-dg)*min(1,(a-1.0)/.7); t=np.clip((y0-Y)/(y0-4.0),0,1); lh=.80+.10*np.cos(A_[i]); r[:,i]=np.where(Y<y0,np.interp(-y0,-Y,r[:,i])*(1-t**.55)+lh*t**.55,r[:,i])
    for _ in range(9 if masuk else 16): r=.5*r+.125*(np.roll(r,1,1)+np.roll(r,-1,1))+.25*np.vstack([r[:1],(r[:-2]+r[2:])/2,r[-1:]])
    r+=.065 if masuk else .10; lp=np.clip((dg-.2-Y)/1.8,0,1)[:,None]
    if masuk: lp2=np.clip((dg+.5-Y)/.5,0,1)[:,None]*np.clip((Y-4.9)/.3,0,1)[:,None]; r+=lp2*(.035*np.sin(Y[:,None]*17+2.2*np.cos(A_))+.02*np.sin(Y[:,None]*29-3*np.sin(A_)))     # lilitan di leher
    r+=(0 if masuk else 1)*lp*(.05*np.sin(A_*9+Y[:,None]*1.7)+.035*np.sin(A_*17-Y[:,None]*2.3))
    r=np.minimum(r,np.sqrt(np.clip(1-((Y-(yt-.95))/1.10).clip(0,1)**2,0,1))[:,None]*r[np.argmin(abs(Y-(yt-.95)))]+(Y<yt-.95)[:,None]*9)      # puncak kepala membulat
    aa=abs(np.angle(np.exp(1j*A_))); ujung=3.45+.95*np.clip(1-abs(aa-1.57)/.85,0,1)**.8+.10*np.sin(A_*5+1); ujung=np.convolve(np.r_[ujung[-5:],ujung,ujung[:5]],np.ones(11)/11,'valid'); ujung=ujung*0+4.05-.25*np.cos(A_) if masuk else ujung; P=[];F=[]
    for j in range(ny):
        for i in range(na): t=j/(ny-1); y=yt+.15+(ujung[i]-yt-.15)*t; q=np.interp(-y,-Y,r[:,i]) if y<Y[0] else 0.; q=q*(1-.05*np.clip((t-.85)/.15,0,1)); P.append((q*np.sin(A_[i]),y,cz+q*np.cos(A_[i])))
    P=np.array(P); bw,at=dg+.05,yt-.42; ym=(bw+at)/2; hm=(at-bw)/2
    Aa=np.angle(np.exp(1j*np.tile(A_,ny))); lb=.84; e=(Aa/lb)**2+((P[:,1]-ym)/hm)**2; R0=np.hypot(P[:,0],P[:,2]-cz)
    e=np.maximum(e,1e-6); d_=e<1; Aa=np.where(d_,Aa/np.sqrt(e),Aa); P[:,1]=np.where(d_,ym+(P[:,1]-ym)/np.sqrt(e),P[:,1]); 
    from mathutils.bvhtree import BVHTree
    bv=BVHTree.FromPolygons([tuple(q) for q in C],[[int(k) for k in q] for q,g_ in zip(BF,BG) if g_==GN.index('body')])
    for i in range(len(P)):           # tepi jilbab menempel di kulit wajah, bagian lain tidak boleh ditembus kepala
        if P[i,1]<dg-.05 and not (masuk and abs(Aa[i])<1.1): continue
        d=np.array([np.sin(Aa[i]),0,np.cos(Aa[i])]); h_=bv.ray_cast(tuple(np.array([0,P[i,1],cz])+d*4),tuple(-d),4)
        if h_[0] is None: continue
        rb=np.hypot(h_[0][0],h_[0][2]-cz)
        if P[i,1]<dg-.05: R0[i]=max(R0[i],rb+.045); continue
        w=np.clip((1.75-e[i])/.75,0,1)**1.3; R0[i]=max(max(R0[i],rb+.07)*(1-w)+(max(rb,R0[i]-.45)+.025)*w,rb+.02)
    P[:,0],P[:,2]=R0*np.sin(Aa),cz+R0*np.cos(Aa)
    if masuk:                         # di bawah dagu kain membalut leher lalu masuk ke kerah
        n0,n1=C[SK['joints'][SK['bones']['neck01']['head']]].mean(0),hj
        for i in range(len(P)):
            y=P[i,1]; f=np.clip((dg+.10-y)/.38,0,1); f=f*f*(3-2*f)
            if f<=0 or e[i]<1.0001: continue
            u=(y-n0[1])/(n1[1]-n0[1]); zc=n0[2]+(n1[2]-n0[2])*np.clip(u,-.3,1); d=np.array([np.sin(Aa[i]),0,np.cos(Aa[i])]); h_=bv.ray_cast((0,y,zc),tuple(d),3)
            if h_[0] is None: continue
            rb=min(np.hypot(h_[0][0],h_[0][2]-zc),.80)+.075+.022*np.sin(y*21+2.4*np.cos(Aa[i]))+.014*np.sin(y*37-3*np.sin(Aa[i]))
            q=np.array([rb*d[0],y,zc+rb*d[2]]); P[i]=P[i]*(1-f)+q*f
    for j in range(ny-1):
        for i in range(na):
            k=[j*na+i,(j+1)*na+i,(j+1)*na+(i+1)%na,j*na+(i+1)%na]
            if not d_[k].all(): F.append(k)
    kd=KDTree(len(C[:13380])); [kd.insert(v,i) for i,v in enumerate(C[:13380])]; kd.balance(); W=np.zeros((len(P),len(BN)))
    for i,v in enumerate(P):
        for _,k,d in kd.find_n(v,12): W[i]+=WM[k]/(d+.05)
    ar=[b for b in range(len(BN)) if any(q in BN[b] for q in('upperarm','lowerarm','wrist','finger','metac'))]; W[:,ar]=0; W+=1e-9; return P,W/W.sum(1)[:,None],np.array(F),na,ny
def orang(nama,jk,usia,berat,bentuk,kulit_t,baju,sepatu,rambut,gaya,alis='eyebrow006',hijab=None,kartu=False,bekal=None,pendek=False):
    C=BC.copy()
    for g,w in (('asian',.85),('caucasian',.15)): tambah(C,f'macrodetails/{g}-{jk}-{usia}',w)
    for q,w in berat.items(): tambah(C,f'macrodetails/universal-{jk}-{usia}-{q}',w)
    for q,w in bentuk.items(): tambah(C,q,w)
    g1,g2=(gaya+'+').split('+')[:2]; naik=gaya=='motor'; RD={**(bvh(f'{D}/poses/{g1}.bvh') if g1 and not naik else {}),**pose_kerja(g2 or g1)}; A=rig(C,RD); AX={k:rig(C,{**RD,**{b_:np.eye(3)@RD.get(b_,np.eye(3))@m_ for b_,m_ in q.items()}}) for k,q in EKSP.items()}; AP={}; sem=set(); PR=[]
    IT=[(f'{D}/clothes/{baju[0]}/{baju[0]}.mhclo',baju[1],'kain'),(f'{D}/clothes/{sepatu}/{sepatu}.mhclo',None,'sepatu'),(f"{D}/hair/{'short04' if gaya=='motor' else rambut}/{'short04' if gaya=='motor' else rambut}.mhclo",None,'rambut'),(f'{D}/eyes/high-poly/high-poly.mhclo',D+'/eyes/materials/brown_eye.png','mata'),(f'{D}/eyebrows/{alis}/{alis}.mhclo',None,'rambut'),(f'{D}/eyelashes/eyelashes02/eyelashes02.mhclo',None,'rambut')]
    AV=[];AF=[];AU=[];AM=[];MS=[]; o=0
    for f,tx,kd in IT:
        P,W,F,U,TC,dl=pasang(C,f); sem|=set(dl)
        if kd=='kain' and jk=='female' and 'male_casualsuit03' in f:       # tunik: ujung kemeja dipanjangkan
            p_=np.arange(len(P))
            def r_(i):
                while p_[i]!=i: p_[i]=p_[p_[i]]; i=p_[i]
                return i
            for q in F:
                for a in q[1:]: p_[r_(q[0])]=r_(a)
            gg=np.array([r_(i) for i in range(len(P))]); q=np.array([P[gg==u][:,1].max()>4 for u in gg]); i=np.where(q&(P[:,1]<2.4)&(abs(P[:,0])<2.45))[0]; t_=2.4-P[i,1]; P[i,1]-=t_*.28; P[i,0]*=1+.09*np.clip(t_,0,1.3); P[i,2]=.2+(P[i,2]-.2)*(1+.17*np.clip(t_,0,1.3))
        if kd=='kain' and pendek:     # lengan pendek: dipotong rata di atas siku, lengan asli dimunculkan lagi
            for sd,k in (('L',1),('R',-1)):
                h0,h1=[C[SK['joints'][SK['bones'][q+sd]['head']]].mean(0) for q in ('upperarm01.','lowerarm01.')]; ax=h1-h0; h2=C[SK['joints'][SK['bones']['wrist.'+sd]['head']]].mean(0); js=lambda V,a,b:np.linalg.norm(V-(a+np.clip((V-a)@(b-a)/((b-a)@(b-a)),0,1.4)[:,None]*(b-a)),axis=1); T2=lambda V:np.where((V[:,0]*k>h0[0]*k-.15)&(np.minimum(js(V,h0,h1),js(V,h1,h2))<1.0),(V-h0)@ax/(ax@ax),-9); tv=T2(P); F_=~(tv[F]>.74).all(1); F,U=F[F_],U[F_]; i=np.where(tv>.66)[0]; c_=h0+tv[i][:,None]*ax; P[i]=h0+.74*ax+(P[i]-c_)*np.where(tv[i]>.74,1.10,1.06)[:,None]-np.where(tv[i]>.74,0,(.74-tv[i]))[:,None]*ax; tb=T2(C); sem-={int(q) for q in np.where(tb>.42)[0]}
        if kd=='kain': ST=(P.copy(),W)
        if kd=='sepatu' and 'elegant' not in baju[0]: F_=P[F][:,:,1].max(1)<P[:,1].min()+1.05; F,U=F[F_],U[F_]       # buang kaus kaki di dalam celana
        PQ=P; P=pose(P,W,A)
        if kd=='mata' or 'eyelash' in f: AP[id(P)]=(P,{k:pose(PQ,W,a_) for k,a_ in AX.items()})
        if kd=='kain' and jk=='female' and 'male_casualsuit03' in f:
            G_,t_=A; J2=lambda b:C[SK['joints'][SK['bones'][b]['head']]].mean(0)@G_[BI[b]].T+t_[BI[b]]; ih=np.array([k for k in range(len(P)) if q[k]])
            for sd in 'LR':
                h0,h1=J2('upperleg01.'+sd),J2('lowerleg01.'+sd); t2=((h0[1]-P[ih,1])/(h0[1]-h1[1])); ok=(t2>.02)&(t2<1.05); k=ih[ok]; c=h0+t2[ok][:,None]*(h1-h0); d=P[k]-c; d[:,1]=0; l=np.linalg.norm(d,axis=1); rr=(1.12+.26*np.clip(d[:,2]/np.maximum(l,.05),0,1))*(1-.18*t2[ok])*np.clip(.72+t2[ok],0,1); g=np.where(l<rr,rr/np.maximum(l,.05),1); P[k]+=d*(g-1)[:,None]
        if tx is None:
            mm=open(f.replace('.mhclo','.mhmat')).read(); tx=os.path.join(os.path.dirname(f),re.search(r'diffuseTexture (\S+)',mm)[1])
        P0_,W0_,T0_=P,W,(F,U,TC)
        if kd=='kain': tg={'01':'01','03':'03'}.get(baju[0][-2:]) if re.match(r'(s\d|mek|m3)$',os.path.basename(tx)[:-4]) else None; hh=np.load(f'{TX}/tinggi{tg}.npy') if tg else None; P,F,U,TC=halusin(P,F,U,TC,hh); PA_=halusin(PQ,*T0_,None)[0]
        if len(P)!=len(P0_):
            from mathutils.kdtree import KDTree
            Q0_,Q1_=(PQ,PA_) if kd=='kain' and len(PA_)==len(P) else (P0_,P); kd_=KDTree(len(Q0_)); [kd_.insert(v,i) for i,v in enumerate(Q0_)]; kd_.balance(); W=np.array([sum(W0_[k]/(d+.02) for _,k,d in kd_.find_n(v,3)) for v in Q1_])
        if kd=='rambut' and 'long' in rambut and '/hair/' in f:      # rambut panjang: ikal lembut & bergumpal, makin ke ujung makin kentara
            P=P.copy(); yh=P[:,1].max(); q_=np.clip((yh-1.3-P[:,1])/3.,0,1)**1.2; an_=np.arctan2(P[:,0],P[:,2]-P[:,2].mean()); fa=P[:,1]*2.6+np.sin(an_*5)*1.4; rn=np.stack([np.sin(an_),np.zeros(len(P)),np.cos(an_)],1); tn=np.stack([np.cos(an_),np.zeros(len(P)),-np.sin(an_)],1)
            P+=rn*(q_*(.10*np.sin(fa)+.07*np.sin(an_*11+P[:,1]*.7)))[:,None]+tn*(q_*.13*np.cos(fa))[:,None]; P[:,1]+=q_*.35*(np.sin(an_*7)*.5+np.sin(an_*13+1)*.5)
        PR.append((P,F,U,TC,mat(nama+kd,tx,kd),W))
        if kd=='rambut' and '/hair/' in f and not hijab and not naik: RB=(P,F,U,TC,tx)
    if hijab:
        PR.pop(2); Ph,Wh,Fh,na,ny=bungkus_hijab(C,hijab!='hijab2.png'); PR.append((pose(Ph,Wh,A),Fh,Fh,np.array([(i%na/na*6,1-i//na/ny*4) for i in range(na*ny)]),mat(nama+'hijab',TX+'/'+hijab,'kain'),Wh))
    if not hijab and not naik:
        hC=pose(C,WM,A)[[i for i in range(13380) if WM[i,BI['head']]>.9 and C[i,1]>C[SK['joints']['head____head']].mean(0)[1]-.2]]; hl=helai(*RB,'cowok' if jk=='male' else 'ikat' if 'pony' in rambut else 'urai',sum(map(ord,nama)),hC); PR.append((*hl,mat('helai',HL,'helai'),'head'))
    if kartu:                         # tanda pengenal bertali menempel di baju
        Ps,Ws=ST; fr=Ps[:,2]>0
        def titik(x,y,m=.13): d=(Ps[:,0]-x)**2+(Ps[:,1]-y)**2+(~fr)*99; k=np.argsort(d)[:6]; return np.array([x,y,Ps[k,2].max()+m]),Ws[k].mean(0)
        L=[];WL=[];FL=[]
        def pita(Q_,lb):
            o=len(L)
            for x,y in Q_:
                for d in (-lb,lb): a,b=titik(x+d,y,.13 if hijab!='hijab2.png' else .22); L.append(a); WL.append(b)
            FL.extend([(o+2*i,o+2*i+1,o+2*i+3,o+2*i+2) for i in range(len(Q_)-1)])
        for k in (-1,1): pita([(k*((.46 if nama=='cs' else .62)-(.44 if nama=='cs' else .60)*t),(5.05 if nama=='cs' else 5.35)-(2.45 if nama=='cs' else 2.75)*t) for t in np.linspace(0 if not hijab else .12 if hijab!='hijab2.png' else .45,1,14)],.045)
        n0=len(FL); L=np.array(L); L=list(L); a,b=titik(0,2.3,.17)
        ok_=len(L); L+= [a+np.array(q) for q in ((-.27,-.36,0),(.27,-.36,0),(.27,.36,0),(-.27,.36,0))]; WL+=[b]*4; WL=np.array(WL); Lp=pose(np.array(L),WL/WL.sum(1)[:,None],A); PR.append((Lp,np.array(FL),np.zeros((len(FL),4),int),np.array([(.5,.5)]),mat(nama+'tali',tali_putih(),'kain'))); PR.append((Lp,np.array([(ok_,ok_+1,ok_+2,ok_+3)]),np.array([(0,1,2,3)]),np.array([(0,0),(1,0),(1,1),(0,1)]),mat(nama+'kartu',TX+'/kartu.png','sepatu')))
    PR=[q if len(q)>5 else (*q,'spine03') for q in PR]
    if bekal:                         # papan jalan / brosur di antara kedua tangan
        w1,w2=[pose(C,WM,A)[SK['joints'][SK['bones']['finger3-1.'+q]['head']]].mean(0) for q in 'LR']; c=(w1+w2)/2 if bekal=='papan' else w2+np.array([.1,.1,.25]); u=np.array([1.,0,0]) if bekal!='papan' else (w1-w2)/np.linalg.norm(w1-w2); v=np.array([0,.72,.62]); v/=np.linalg.norm(v); h_,l_=(1.5,1.1) if bekal=='papan' else (1.45,1.02); nn=np.cross(u,v); B4=np.array([c+a*u*l_+b*v*h_+k*nn*.03 for k in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]); B4[:]=B4+v*.7
        PR.append((B4,np.array([(0,1,2,3),(4,5,6,7)]),np.array([(0,1,2,3),(0,1,2,3)]),np.array([(0,0),(1,0),(1,1),(0,1)]),mat(nama+'bekal',TX+'/'+bekal+'.png','sepatu')))
    if naik:                          # helm: batok, visor, dagu mengikuti kepala; rambut tidak dipakai
        PR.pop(2); n_h=len(PR); hd=C[[i for i in range(len(C)) if WM[i,BI['head']]>.9 and i<13380]]; hd=hd[hd[:,1]>C[SK['joints']['head____head']].mean(0)[1]-.2]; lo_,up_=hd.min(0),hd.max(0); ra=(up_-lo_)/2; rr=np.array([ra[0]*1.24,ra[0]*1.36,ra[2]*1.17]); c0=np.array([0,up_[1]-rr[1]*.90,(lo_[2]+up_[2])/2-.10])
        bx=lambda a,b,k=1.:c0+k*rr*np.array([np.sin(b)*np.sin(a),np.cos(b),np.sin(b)*np.cos(a)]); bk=lambda b:.94+.13*np.sin(np.clip((b-1.10)/.75,0,1)*np.pi)-.46*np.clip((b-1.60)/.70,0,1)**1.3   # half face: wajah terbuka, pelindung pipi maju ke bawah
        def kisi(f,nu,nv,m,tutup=False):
            Pk=np.array([f(u/(nu if tutup else nu-1),v/(nv-1)) for v in range(nv) for u in range(nu)]); Fk=[(v*nu+u,v*nu+(u+1)%nu,(v+1)*nu+(u+1)%nu,(v+1)*nu+u) for v in range(nv-1) for u in range(nu if tutup else nu-1)]; PR.append((Pk,np.array(Fk),np.zeros((len(Fk),4),int),np.array([(.5,.5)]),mat(nama+m[0],TX+m[1]+'.png',m[2])))
        def tabung(Q_,r,m):
            Q_=np.array(Q_); V=[]
            for k in range(len(Q_)): t=Q_[min(k+1,len(Q_)-1)]-Q_[max(k-1,0)]; t/=np.linalg.norm(t); u=np.cross(t,(.3,.9,.2)); u/=np.linalg.norm(u); w=np.cross(t,u); V+=[Q_[k]+r*(np.cos(h)*u+np.sin(h)*w) for h in np.arange(8)*np.pi/4]
            Fk=[(k*8+h,k*8+(h+1)%8,k*8+8+(h+1)%8,k*8+8+h) for k in range(len(Q_)-1) for h in range(8)]; PR.append((np.array(V),np.array(Fk),np.zeros((len(Fk),4),int),np.array([(.5,.5)]),mat(nama+m[0],TX+m[1]+'.png',m[2])))
        bt,hi,vs=('batok',rambut,'helm'),('hitam','/visor','kain'),('visor','/visor','visor'); b0,b9=1.17,2.33; kb=lambda a,b:1+.05*np.exp(-((abs(a-np.pi)-.55)/.22)**2-((b-.98)/.16)**2)     # sirip belakang
        kisi(lambda u,v:bx(u*2*np.pi,v*b0,kb(u*2*np.pi,v*b0)),56,20,bt,True); low=lambda u,v:(lambda b:(lambda a:bx(a,b,kb(a,b)))(bk(b)+u*(2*np.pi-2*bk(b))))(b0+v*(b9-b0)); kisi(low,56,22,bt); kisi(lambda u,v:c0+(low(u,v)-c0)*.93,56,22,hi); kisi(lambda u,v:bx(u*2*np.pi,v*b0,.90),40,12,hi,True)
        tepi_=[low(0,v) for v in np.linspace(0,1,24)]+[low(u,1) for u in np.linspace(.02,.98,44)]+[low(1,v) for v in np.linspace(1,0,24)]+[bx(a,b0) for a in np.linspace(-bk(b0),bk(b0),24)]; tabung(tepi_,.075,hi)
        ang=np.radians(-44); cv_,sv_=np.cos(ang),np.sin(ang); piv=c0+np.array([0,-.12,0]); RX=np.array([[1,0,0],[0,cv_,-sv_],[0,sv_,cv_]]); kaca=lambda u,v:piv+RX@(bx((u-.5)*2.7,1.02+v*(.86-.55*abs(2*u-1)**2.2),1.055)-piv)
        kisi(kaca,40,14,vs); tabung([kaca(u,1) for u in np.linspace(0,1,40)],.018,hi); kisi(lambda u,v:bx((u-.5)*1.9,1.08+v*.20,.965),24,5,hi)       # visor bening terangkat, pelindung matahari tersimpan
        for k in (-1,1):
            q0=bx(k*1.50,1.40,1.02); kisi(lambda u,v:q0+np.array([k*(.07 if v<.8 else .10*(1-v)*5*.9),.25*min(1,v*1.3)*np.cos(u*6.2832),.25*min(1,v*1.3)*np.sin(u*6.2832)])*np.array([1-.9*(v>.95),1,1]),20,7,hi,True)
        Gh,th=A[0][BI['head']],A[1][BI['head']]; PR[n_h:]=[(q[0]@Gh.T+th,*q[1:]) for q in PR[n_h:]]     # helm ikut miring dengan kepala
    PR=[q if len(q)>5 else (*q,'wrist.R' if bekal else 'head') for q in PR]
    Cb=C.copy()
    if 'elegant' in baju[0]:          # paha sedikit dirampingkan supaya tidak menembus rok
        for sd in 'LR':
            i=WM[:,BI['upperleg01.'+sd]]+WM[:,BI['upperleg02.'+sd]]*.5; g_=i>.05; J=lambda b:C[SK['joints'][SK['bones'][b]['head']]].mean(0); h0,h1=J('upperleg01.'+sd),J('lowerleg01.'+sd); t_=((C[g_]-h0)@(h1-h0)/((h1-h0)@(h1-h0)))[:,None]; Cb[g_]-=(C[g_]-(h0+t_*(h1-h0)))*.13*np.clip(i[g_],0,1)[:,None]
    B=pose(Cb,WM,A); AP[id(B)]=(B,{k:pose(Cb,WM,a_) for k,a_ in AX.items()}); gi=GN.index('body'); ok=np.array([g==gi and sum(int(v) in sem for v in f)<3 for g,f in zip(BG,BF)]); PR.insert(0,(B,BF[ok],BU[ok],BT,mat(nama+'kulit',kulit_t,'kulit'),WM))
    AW=[]
    for k,(P,F,U,TC,m,W) in enumerate(PR):
        AV.append(P); MS.append(m)
        if isinstance(W,str): W_=np.zeros((len(P),len(UT)),'f'); W_[:,UT.index(W)]=1
        else: W_=(W/np.maximum(W.sum(1),1e-9)[:,None])@KU
        AW.append(W_)
        for f,u in zip(F,U):
            q=[(int(a),int(c)) for a,c in zip(f,u)]; q=q[:3] if q[3]==q[0] or f[3]==f[0] else q; AF.append([a+o for a,_ in q]); AU+= [tuple(TC[c]) for _,c in q]; AM.append(k)
        o+=len(P)
    DX={k:np.concatenate([AP[id(P)][1][k]-P if id(P) in AP else np.zeros_like(P) for P in AV]) for k in EKSP}; Vp=np.concatenate(AV); V=np.stack([Vp[:,0],-Vp[:,2],Vp[:,1]],1)*.1; us=np.unique(np.concatenate([np.array(f) for f in AF])); V0_=V.copy(); V[:,2]-=V[us,2].min(); V[:,0]-=V[us,0].mean(); V[:,1]-=V[us,1].mean(); CP=pose(C,WM,A); pv=CP[SK['joints'][SK['bones']['upperleg01.L']['head']]].mean(0) if naik else None
    if naik: V=V0_-np.array([0,-pv[2],pv[1]])*.1
    gs=(V-V0_)[0]; SD={}
    for b_ in UT: q=CP[SK['joints'][SK['bones'][b_]['head']]].mean(0); SD[b_]=[float(x) for x in np.array([q[0],-q[2],q[1]])*.1+gs]
    print(nama,'tinggi',round(V[us,2].max(),2),'muka',len(AF))
    me=bpy.data.meshes.new(nama); me.from_pydata([tuple(v) for v in V],[],AF); me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.array(AU,'f').ravel()); [me.materials.append(m) for m in MS]; me.polygons.foreach_set('material_index',AM); me.polygons.foreach_set('use_smooth',[True]*len(AF)); me.update(); ob=bpy.data.objects.new(nama,me); bpy.context.scene.collection.objects.link(ob); AW=np.concatenate(AW); ob['sendi']=json.dumps(SD)
    for k,d_ in DX.items(): d_=np.stack([d_[:,0],-d_[:,2],d_[:,1]],1)*.1; i_=np.where(np.abs(d_).max(1)>2e-5)[0]; MIMIK[f'{nama}.{k}.i']=i_.astype('i4'); MIMIK[f'{nama}.{k}.d']=d_[i_].astype('f2')      # kedip, lirik, mulut
    for b_ in UT: ob.vertex_groups.new(name=b_)
    for n_ in range(len(UT)):         # bobot tulang dibulatkan 1/20 supaya berkas ringan
        w_=np.round(AW[:,n_]*20).astype(int)
        for lv in range(1,21):
            i_=np.where(w_==lv)[0]
            if len(i_): ob.vertex_groups[n_].add(i_.tolist(),lv/20,'REPLACE')
    return ob
UT=['root','spine03','neck01','head']+[f'{a}.{b}' for b in 'LR' for a in ('upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot')]
def induk(b):
    while b not in UT and SK['bones'][b]['parent']: b=SK['bones'][b]['parent']
    return b if b in UT else 'root'
KU=np.zeros((len(BN),len(UT)),'f')
for i_,b_ in enumerate(BN): KU[i_,UT.index(induk(b_))]=1
bpy.ops.wm.read_factory_settings(use_empty=True)
HL=tex_helai(); MIMIK={}
tk=lambda n:f'{D}/textures/{n}'
ku=lambda n:f'{TX}/k_{n}.jpg'
av={'averagemuscle-averageweight':1.}
import random
def wajah(sd):                        # tiap orang beda: bentuk hidung, pipi, dagu, kepala
    r=random.Random(sd); K=[k[:-6] for k in sorted(KEY) if k.endswith('.index') and re.match(r'targets/(nose/nose-(width|scale-h|scale-v|point|volume|hump|base)|chin/chin-(width|height|jaw|prom|bones)|head/head-(round|oval|square|rectangular|triangular|fat|scale-h|scale-v))',k)]; Q={k[8:]:r.uniform(.15,.5) for k in r.sample(K,7)}
    for a in ('cheek-volume-','cheek-bones-'): u=r.choice(('incr','decr')); w=r.uniform(.1,.5); Q.update({f'cheek/{q}-{a}{u}':w for q in 'lr'})
    Q['mouth/mouth-angles-up']=r.uniform(.2,.45); Q['expression/units/asian/mouth-corner-puller']=r.uniform(.35,.65); return Q
mm=lambda a,b=0.,c=0.:{'averagemuscle-averageweight':1-a-b-c,'averagemuscle-maxweight':a,'averagemuscle-minweight':b,'maxmuscle-averageweight':c}
S1,S3='male_casualsuit01','male_casualsuit03'; J=lambda n:TX+f'/{n}.jpg'; T_=lambda n:TX+f'/k_{n}.jpg'; O=[]
KEL=os.environ.get('KEL'); orang_=orang      # KEL=warung: hanya penjual & pengunjung kedai (orang2.blend, mimik2.npz)
if KEL: orang=lambda *a,**k: None
for a in (('p1','young',mm(.15),'young_asian_male',(S3,J('s3')),'shoes05','short04','standing01+tunjuk','eyebrow006',1),('p2','young',mm(0,.35),'terang',(S3,J('s3')),'shoes06','short02','standing04+bicara','eyebrow005',0),('p3','young',mm(.45),'gelap',(S3,J('s3')),'shoes02','short01','standing02+bicara2','eyebrow009',1),
    ('p4','young',mm(.05,.2),'terang',(S3,J('s3')),'shoes05','short02','standing03+sambut','eyebrow008',1),('p6','young',mm(.25,0,.2),'terang',(S3,J('s3')),'shoes06','short01','standing01+depan','eyebrow009',1)):
    O.append(orang(a[0],'male',a[1],a[2],wajah(a[0]),T_(a[3]),a[4],a[5],a[6],a[7],a[8],pendek=True,kartu=bool(a[9]),bekal='brosur' if a[0]=='p4' else None))
for a in (('w1',mm(.05),'young_asian_female','s4','hijab1.png','standing04+bicara'),('w2',mm(.3),'putih2','s5',None,'standing01+depan'),('w4',mm(.15),'putih2','s4','hijab2.png','standing02+depan'),('w5',mm(0,.35),'young_asian_female','s6',None,'standing04+bicara2'),('w3',mm(0,.3),'young_asian_female','s6','hijab3.png','standing03+sambut'),('cs',mm(0,.2),'putih2','s5',None,'standing02')):
    O.append(orang(a[0],'female','young',a[1],{**wajah(a[0]),**({'expression/units/asian/mouth-corner-puller':.85,'mouth/mouth-angles-up':.55} if a[0]=='cs' else {})},T_(a[2]),(S3,J(a[3])),dict(w4='shoes06',w5='shoes05',w1='shoes05',w2='shoes06',w3='shoes02',cs='shoes06')[a[0]],{'w2':'ponytail01','w5':'long01','cs':'long01'}[a[0]] if a[4] is None else 'bob01',a[5],'eyebrow010',hijab=a[4],kartu=a[0]!='w3',bekal='brosur' if a[0]=='w3' else None))
for a in (('m1',mm(.1,0,.3),'gelap','short04','+jongkok'),('m2',mm(.35),'middleage_asian_male','short01','+jongkok2'),('m3',mm(0,.2),'young_asian_male','short02','+bungkuk'),('m4',mm(.1),'terang','short04','standing04+papan')):
    O.append(orang(a[0],'male','young',a[1],wajah(a[0]),T_(a[2]),(S1,J('mek')),'shoes03',a[3],a[4],bekal='papan' if a[0]=='m4' else None))
O+=[orang('tamu1','male','young',mm(.45),wajah(1),T_('middleage_asian_male'),('male_casualsuit06',J('m2')),'shoes02','short02','standing02'),
   orang('tamu2','female','young',mm(0),wajah(2),T_('middleage_asian_female'),('female_casualsuit01',J('f2')),'shoes05','long01','standing02','eyebrow010'),
   orang('tamu3','male','old',mm(.4),wajah(3),T_('old_asian_male'),(S3,J('m3')),'shoes01','short01','standing01+santai'),
   orang('naik1','male','young',mm(.1),wajah(4),T_('young_asian_male'),('male_casualsuit05',J('m5')),'shoes02','/helm1','motor'),
   orang('naik2','female','young',mm(.1),wajah(5),T_('middleage_asian_female'),('female_casualsuit01',J('f2')),'shoes05','/helm2','motor')]
if KEL: O=[orang_('jual1','male','young',mm(.2),wajah(11),T_('young_asian_male'),('male_casualsuit04',J('v1')),'shoes05','short02','standing02'),
   orang_('jual2','female','young',mm(.35),wajah(12),T_('young_asian_female'),(S3,J('v5')),'shoes05','bob01','standing02','eyebrow010',hijab='hijab1.png'),
   orang_('ngopi1','male','young',mm(.3),wajah(13),T_('terang'),('male_casualsuit04',J('v2')),'shoes02','short04','standing02'),
   orang_('ngopi2','female','young',mm(.05),wajah(14),T_('putih2'),('female_casualsuit01',J('v4')),'shoes06','long01','standing02','eyebrow010'),
   orang_('ngopi3','male','young',mm(.1),wajah(15),T_('middleage_asian_male'),('male_casualsuit04',J('v3')),'shoes06','short01','standing02','eyebrow009')]
np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(OUT)),'mimik2.npz' if KEL else 'mimik.npz'),**MIMIK)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT),compress=True)
if len(sys.argv)>4:
    DK=len(sys.argv)>5
    from mathutils import Vector
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=1900,1150; sc.view_settings.view_transform='AgX'
    for i,o in enumerate(O): o.location=((i%10-4.5)*.82,-(i//10)*1.9,(.75 if o.name[:4]=='naik' else 0)); o.rotation_euler[2]=(.6 if i>9 else 0)-(i%10-4.5)*.08
    if DK and sys.argv[5]=='sales':
        for o in O[10:]: o.hide_render=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
    l=bpy.data.lights.new('s','SUN'); l.energy=3; l.angle=.03; q=bpy.data.objects.new('s',l); q.rotation_euler=(.8,.2,.5); sc.collection.objects.link(q); bpy.ops.mesh.primitive_plane_add(size=30)
    c=bpy.data.cameras.new('c'); c.lens=dict(helm=260,sales=105).get(sys.argv[5],78) if DK else 40; q=bpy.data.objects.new('c',c); q.location=((2.3,-9.6,2.2) if DK else (0,-9.6,3.1)); q.rotation_euler=(Vector((3.55,0,1.32) if DK and sys.argv[5]=='helm' else (.45,0,1.0) if DK and sys.argv[5]=='sales' else (2.35,0,1.02) if DK else (0,-1.1,.72))-q.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); sc.camera=q; sc.render.filepath=sys.argv[4]; bpy.ops.render.render(write_still=True)
