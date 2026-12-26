# Dijalankan di dalam scene.py (exec): mobil Cerita Daihatsu, orang bersendi, motor, bendera, burung, pembantu animasi.
FIX=__import__('random').Random(77)
def fcurves(act):
    try: return list(act.fcurves)
    except AttributeError: return [f for ly in act.layers for st in ly.strips for cb in st.channelbags for f in cb.fcurves]
_act={}
def cyc(o, path, idx, fn, T, ph=0, key=None):
    """gerak berulang: fn(0..1), periode T detik, fase ph; aksi dipakai bersama lewat key"""
    if key is not None and key in _act:
        a=_act[key]; ad=o.animation_data_create(); ad.action=a
        if hasattr(ad,'action_slot') and ad.action_slot is None and len(a.slots): ad.action_slot=a.slots[0]
        return
    for k in range(9):
        v=getattr(o,path); v[idx]=fn((k/8+ph)%1); o.keyframe_insert(path,index=idx,frame=1+k/8*T*FPS)
    for f in fcurves(o.animation_data.action):
        if f.data_path==path and f.array_index==idx and not f.modifiers: f.modifiers.new('CYCLES')
    if key is not None: _act[key]=o.animation_data.action
def child(me, par, loc=(0,0,0), rot=(0,0,0), color=None):
    o=bpy.data.objects.new(me.name,me); COL.objects.link(o); o.parent=par; o.location=loc; o.rotation_euler=rot
    if color: o.color=(*color,1)
    return o
def pt(par,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new('p',None); COL.objects.link(o); o.parent=par; o.location=loc; o.rotation_euler=rot; return o

# ---------- mobil asli ----------
NM=dict(suv='rocky',mpv='sigra',hatch='ayla',pickup='granmax'); WARNA=dict(
 rocky=[(.86,.50,.02),(.62,.02,.03),(.86,.87,.88),(.03,.03,.035),(.45,.46,.48)], sigra=[(.86,.87,.88),(.86,.87,.88),(.50,.51,.53),(.03,.03,.035),(.42,.03,.03),(.30,.17,.07)],
 ayla=[(.62,.02,.03),(.86,.87,.88),(.86,.42,.02),(.45,.46,.48),(.03,.03,.035),(.75,.62,.03)], granmax=[(.86,.87,.88),(.03,.03,.035),(.50,.51,.53),(.86,.87,.88)])
def fogify(m):
    t=m.node_tree; out=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL'),None)
    if not out or not out.inputs[0].links: return
    src=out.inputs[0].links[0].from_socket; s=M.__new__(M); s.m=m; s.t=t; s.finish(src); t.nodes.remove(out)
    for n in t.nodes:
        if n.type=='OUTPUT_MATERIAL': n.is_active_output=True
RC_={}
for n in NM.values():
    with bpy.data.libraries.load(f"{HERE}/mobil/{n}.blend") as (a,b_): b_.objects=[x for x in a.objects]; b_.materials=list(a.materials)
    for m in b_.materials:
        if not m.node_tree: continue
        if any(x.type=='OBJECT_INFO' for x in m.node_tree.nodes):      # cat mobil: lapisan pernis mengilap
            for x in m.node_tree.nodes:
                if x.type=='BSDF_PRINCIPLED': x.inputs['Coat Weight'].default_value=1; x.inputs['Coat Roughness'].default_value=.02; x.inputs['Coat IOR'].default_value=1.7
        fogify(m)
    ob={o.name.split('.')[0]:o for o in b_.objects}; j=json.load(open(f"{HERE}/mobil/{n}.json")); bd=ob[n+'_body'].data
    co=np.empty(len(bd.vertices)*3,'f'); bd.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    RC_[n]=dict(body=bd,w=[ob[f'{n}_w{k}'].data for k in range(4)],pos=j['wheels'],r=j['r'],sg=j['sg'],x0=float(co[:,0].min()),x1=float(co[:,0].max()))
def glow_mat(name,col,st):   # cahaya lampu: muncul saat senja
    s=M(name); e=s.n("ShaderNodeEmission"); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=st; tr=s.n("ShaderNodeBsdfTransparent"); m=s.n("ShaderNodeMixShader"); s.l(s.night(),m.inputs[0]); s.l(tr.outputs[0],m.inputs[1]); s.l(e.outputs[0],m.inputs[2]); return s.finish(m.outputs[0],False)
MT['gh']=glow_mat('gh',(1,.93,.78),13); MT['gt']=glow_mat('gt',(1,.05,.03),5)
def glow(n):
    b=Batch(); c=RC_[n]; hz,tz=dict(rocky=(.78,.95),sigra=(.72,.92),ayla=(.70,.88),granmax=(.80,.72))[n]; hy=.60; ty=.66
    for sy in (-1,1):
        for m,x,y,z,ry,rz in (('gh',c['x1']-.10,sy*hy,hz,.13,.06),('gt',c['x0']+.03,sy*ty,tz,.08,.11)):
            V=[(x+(.02 if m=='gh' else -.03),y+ry*math.cos(k*math.pi/6),z+rz*math.sin(k*math.pi/6)) for k in range(12)]; b.add(m,V,[tuple(range(12))])
    return b.build('glow_'+n,False).data
for n in RC_: RC_[n]['g']=glow(n)
CARLIST=[]
def put_car(x,y,a,z=0,kind=None,col=None,lampu=False):
    n=NM.get(kind,kind) or rnd.choice(['rocky','sigra','sigra','ayla','ayla','granmax']); c=RC_[n]; col=col or rnd.choice(WARNA[n])
    o=bpy.data.objects.new('mob_'+n,c['body']); COL.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,a); o.color=(*col,1)
    o['w']=[]; ws=[child(c['w'][k],o,c['pos'][k],color=col) for k in range(4)]; CARLIST.append((o,ws,c))
    if lampu: child(c['g'],o)
    return o
def spin(o,dist_keys):
    """putar roda: [(frame, jarak)]"""
    ws,c=next((w,c) for q,w,c in CARLIST if q is o)
    for w_ in ws:
        for f,d in dist_keys: w_.rotation_euler[1]=d/c['r']; w_.keyframe_insert('rotation_euler',index=1,frame=f)

# ---------- bentuk membulat ----------
def cap(b,m,p0,p1,r0,r1,n=10,sx=1,col=(1,1,1),ring=3):
    """kapsul: tabung berujung bulat; sx = pipih/lebar arah y"""
    p0,p1=Vector(p0),Vector(p1); d=(p1-p0); L=d.length; d=d.normalized() if L>1e-6 else Vector((0,0,1)); u=d.cross(Vector((1,0,0)) if abs(d.x)<.9 else Vector((0,1,0))).normalized(); v=d.cross(u)
    P=[]
    for i in range(ring+1): a=math.pi/2*(i/ring-1); P.append((p0+d*(r0*math.sin(a)),r0*math.cos(a)))
    for i in range(ring+1): a=math.pi/2*(i/ring); P.append((p1+d*(r1*math.sin(a)),r1*math.cos(a)))
    V=[]
    for c,r in P:
        r=max(r,.002)
        for k in range(n): a=2*math.pi*k/n; q=u*math.cos(a)*r+v*math.sin(a)*r; q.y*=sx; V.append(tuple(c+q))
    b.add(m,V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]+[tuple(range(n))[::-1],tuple(range(len(V)-n,len(V)))],None,col)
SMO=('red','rim','cloth','skin','hair','pants','shoe','carpaint','black','tyre','helm','leaf2','logam')
MT['hair']=mat('hair',(.02,.016,.014),.5); MT['shoe']=mat('shoe',(.03,.03,.035),.4); MT['helm']=mat('helm',rough=.2,objcol=True,coat=1); MT['logam']=mat('logam',(.55,.56,.58),.3,metal=.9); MT['kremm']=mat('kremm',(.80,.72,.60),.6)
def bld(fn,name): b=Batch(); fn(b); return b.build(name,False,SMO).data
def cakram(b,m,x,y,z,r,t,n=20):   # piringan tegak (roda), poros sumbu y
    V=[(x+q*math.cos(k*2*math.pi/n),y+yy,z+q*math.sin(k*2*math.pi/n)) for yy,q in ((-t,r*.94),(-t*.7,r),(t*.7,r),(t,r*.94)) for k in range(n)]
    b.add(m,V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(3) for k in range(n)]+[tuple(range(n))[::-1],tuple(range(3*n,4*n))])
# orang tinggi 1.68 m, menghadap +x, poros di panggul/lutut/bahu/siku
def _tor(b,hd):
    cap(b,'cloth',(0,0,.02),(0,0,.40),.125,.155,12,1.28); cap(b,'cloth',(0,-.10,.45),(0,.10,.45),.075,.075,10); cap(b,'skin',(0,0,.5),(0,0,.58),.05,.05,8)
    cap(b,'skin',(.01,0,.66),(.012,0,.73),.085,.098,12)
    for s in (-.036,.036): cap(b,'hair',(.099,s,.705),(.100,s,.712),.0115,.0115,6); cap(b,'hair',(.098,s*1.35,.738),(.101,s*.65,.741),.006,.006,5)
    cap(b,'skin',(.105,0,.675),(.100,0,.70),.014,.009,6)
    if hd==0: cap(b,'hair',(-.022,0,.70),(-.012,0,.76),.092,.098,12)
    elif hd==1: cap(b,'helm',(-.028,0,.62),(-.018,0,.75),.108,.112,12); cap(b,'helm',(-.01,0,.44),(-.02,0,.58),.15,.10,12)     # hijab
    else: cap(b,'hair',(-.022,0,.68),(-.012,0,.75),.094,.098,12); cap(b,'black',(.0,0,.775),(.12,0,.765),.075,.05,10)
TORSO=[bld(lambda b,h=h:_tor(b,h),f'torso{h}') for h in range(3)]
THIGH=bld(lambda b:cap(b,'cloth',(0,0,0),(0,0,-.42),.088,.062),'thigh'); SHIN=bld(lambda b:(cap(b,'cloth',(0,0,0),(0,0,-.38),.062,.05),cap(b,'shoe',(-.02,0,-.445),(.13,0,-.455),.052,.042)),'shin')
UARM=bld(lambda b:cap(b,'cloth',(0,0,0),(0,0,-.26),.056,.045),'uarm'); FARM=bld(lambda b:(cap(b,'skin',(0,0,0),(0,0,-.23),.037,.03),cap(b,'skin',(0,0,-.26),(.01,0,-.31),.035,.03)),'farm')
BAJU=[(.80,.80,.78),(.06,.12,.32),(.55,.04,.05),(.10,.28,.20),(.70,.45,.12),(.32,.34,.37),(.45,.22,.35),(.12,.12,.14),(.55,.70,.80)]; CEL=[(.035,.045,.09),(.05,.05,.055),(.35,.27,.18),(.16,.17,.19)]
MERAH=(.62,.02,.04)
def orang(x,y,z=.2,a=0,baju=None,cel=None,kepala=None,pose='diam',ph=None,sk=1):
    """pose: jalan, diam, sapa, bicara, duduk"""
    r=FIX; root=pt(None,(x,y,z),(0,0,a)); root.scale=(sk*r.uniform(.96,1.05),)*3 if True else 1; ph=r.randrange(6)/6 if ph is None else ph
    baju=baju or r.choice(BAJU); cel=cel or r.choice(CEL); kepala=r.choice((0,0,1,2)) if kepala is None else kepala
    hz=.92 if pose!='duduk' else .50; hip=pt(root,(0,0,hz)); T=child(TORSO[kepala],hip,color=baju); s=2*math.pi
    for sg in (-1,1):
        th=child(THIGH,hip,(0,sg*.085,0),color=cel); sh=child(SHIN,th,(0,0,-.43),color=cel); ua=child(UARM,T,(0,sg*.205,.43),(sg*.10,0,0),color=baju); fa=child(FARM,ua,(0,0,-.29),color=baju); q=.5 if sg>0 else 0
        if pose=='jalan':
            k=(ph,sg); W_=1.04
            cyc(th,'rotation_euler',1,lambda u:-.46*math.sin(s*(u+q)),W_,ph,('th',*k)); cyc(sh,'rotation_euler',1,lambda u:.12+.85*max(0,math.cos(s*(u+q)))**1.5,W_,ph,('sh',*k))
            cyc(ua,'rotation_euler',1,lambda u:.42*math.sin(s*(u+q)),W_,ph,('ua',*k)); fa.rotation_euler[1]=-.42
        elif pose=='duduk': th.rotation_euler[1]=-1.52; sh.rotation_euler[1]=1.5; ua.rotation_euler[1]=-.5; cyc(fa,'rotation_euler',1,lambda u:-1.05-.22*math.sin(s*(u+q)),2.6,ph,('fd',ph,sg))
        else:
            th.rotation_euler[0]=-sg*.05
            if pose=='sapa' and sg>0: ua.rotation_euler=(2.45,0,0); cyc(fa,'rotation_euler',0,lambda u:.35*math.sin(s*u),.8,ph,('sp',ph))
            elif pose=='bicara' and sg>0: cyc(ua,'rotation_euler',1,lambda u:-.55-.28*math.sin(s*u),1.9,ph,('bu',ph)); cyc(fa,'rotation_euler',1,lambda u:-1.0-.5*math.sin(s*u+.8),1.9,ph,('bf',ph))
            else: cyc(ua,'rotation_euler',1,lambda u:.06*math.sin(s*u),3.2,ph,('di',ph)); fa.rotation_euler[1]=-.25
    if pose=='jalan': cyc(hip,'location',2,lambda u:.92-.028*abs(math.cos(s*u)),1.04,ph,('hp',ph)); cyc(T,'rotation_euler',2,lambda u:.10*math.sin(s*u),1.04,ph,('tr',ph)); T.rotation_euler[1]=.05
    else: cyc(T,'rotation_euler',2,lambda u:.16*math.sin(s*u),4.2,ph,('to',ph))
    return root
def rute(o,P,v=1.25,z=.2,t0=0.,bolak=True):
    """jalan menyusuri titik P bolak-balik dengan kecepatan tetap"""
    t=-t0; k=0; Q=list(P); seq=Q+(Q[-2::-1] if bolak else []); pa=None; f=1
    while t<DUR+1:
        for a,c in zip(seq,seq[1:]):
            d=math.dist(a,c); 
            if d<.01: continue
            an=math.atan2(c[1]-a[1],c[0]-a[0])
            if pa is not None:
                while an-pa>math.pi: an-=2*math.pi
                while an-pa<-math.pi: an+=2*math.pi
            tt=d/v; o.location=(*a,z); o.keyframe_insert('location',frame=1+t*FPS); o.rotation_euler[2]=an; o.keyframe_insert('rotation_euler',index=2,frame=1+(t+.35)*FPS); o.keyframe_insert('rotation_euler',index=2,frame=1+(t+tt-.01)*FPS); pa=an; t+=tt; o.location=(*c,z)
        o.keyframe_insert('location',frame=1+t*FPS)
        if not bolak: break

# ---------- motor + pengendara ----------
def _motor(b,rider=True):
    for wx in (-.60,.62):
        cakram(b,'tyre',wx,0,.28,.28,.055); cakram(b,'logam',wx,0,.28,.17,.062)
    cap(b,'carpaint',(-.72,0,.62),(-.12,0,.56),.10,.15,12,1.05); cap(b,'black',(-.62,0,.76),(.02,0,.74),.09,.11,12,1.15); cap(b,'black',(-.12,0,.34),(.36,0,.32),.09,.08,10,1.5)
    cap(b,'carpaint',(.38,0,.42),(.50,0,.88),.10,.09,12,1.9); cap(b,'carpaint',(.50,0,.92),(.60,0,.90),.10,.07,12,1.4); cap(b,'carpaint',(.52,0,.55),(.80,0,.52),.07,.05,10,1.2); cap(b,'logam',(.50,0,.85),(.62,0,.30),.03,.03,6)
    cap(b,'black',(.42,-.32,1.0),(.42,.32,1.0),.022,.022,6); b.box('head' if rider else 'rim',.66,.69,-.07,.07,.86,.95); b.box('tail' if rider else 'red',-.84,-.81,-.07,.07,.60,.68); cap(b,'logam',(-.72,-.15,.34),(-.30,-.15,.30),.05,.04,8)
    for s in (-.36,.36): cap(b,'black',(.40,s,1.12),(.40,s,1.16),.045,.045,8,1.4)
    if rider:
        cap(b,'cloth',(-.22,0,.92),(-.12,0,1.32),.135,.16,12,1.25); cap(b,'cloth',(-.12,-.1,1.38),(-.12,.1,1.38),.08,.08,8); cap(b,'skin',(-.10,0,1.5),(-.08,0,1.56),.07,.08,8); cap(b,'helm',(-.09,0,1.62),(-.07,0,1.66),.135,.14,14); cap(b,'black',(.02,0,1.60),(.035,0,1.63),.095,.09,10)
        for s in (-1,1):
            cap(b,'pants',(-.18,s*.10,.86),(.22,s*.14,.80),.085,.07,8); cap(b,'pants',(.22,s*.14,.80),(.14,s*.15,.42),.065,.05,8); cap(b,'shoe',(.12,s*.15,.40),(.26,s*.15,.39),.05,.04,8)
            cap(b,'cloth',(-.12,s*.20,1.36),(.10,s*.27,1.12),.055,.045,8); cap(b,'skin',(.10,s*.27,1.12),(.40,s*.27,1.03),.04,.035,8)
b=Batch(); _motor(b); MOTOR=b.build('motor',False,SMO); b=Batch(); _motor(b,False); PARKIR=b.build('motorp',False,SMO)

# ---------- bendera ----------
def bendera(x,y,z,w,h,mat_,uv,a=0,amp=.16,T=1.3,ph=0,nx=10,nz=6,waves=1.1):
    """kain menempel di tiang (u=0), gelombang berjalan ke ujung lewat 2 shape key"""
    V=[(w*i/nx,0,h*(j/nz)) for j in range(nz+1) for i in range(nx+1)]; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    b=Batch(); u0,v0,u1,v1=uv; b.add(mat_,V,F,[[(u0+(u1-u0)*V[k][0]/w,v0+(v1-v0)*V[k][2]/h) for k in f] for f in F]); o=b.build('flag',True,(mat_,)); o.data.polygons.foreach_set('use_smooth',[True]*len(F))
    o.location=(x,y,z); o.rotation_euler=(0,0,a); o.shape_key_add(name='B')
    for nm,fn in (('S',math.sin),('C',math.cos)):
        k=o.shape_key_add(name=nm); k.slider_min=-1; k.slider_max=1
        for i,p in enumerate(V): u=p[0]/w; q=2*math.pi*(waves*u-.25*p[2]/h); k.data[i].co=(p[0]-.06*w*u,amp*(u**.8)*fn(q),p[2]-.05*h*u*u)
    for j,nm in enumerate(('S','C')):
        k=o.data.shape_keys.key_blocks[nm]
        for i in range(17): q=2*math.pi*(i/8+ph); k.value=math.cos(q) if j==0 else -math.sin(q); k.keyframe_insert('value',frame=1+i/8*T*FPS)
    for f in fcurves(o.data.shape_keys.animation_data.action): f.modifiers.new('CYCLES')
    return o
MT['spanduk']=mat('spanduk',(1,1,1),.65,tex='spanduk',etex='spanduk',em=.35); MT['layar']=mat('layar',(1,1,1),.3,tex='layar',etex='layar',ealways=.9,em=.5)
# ---------- burung ----------
b=Batch(); cap(b,'black',(-.18,0,0),(.16,0,.02),.03,.045,6); BB=b.build('burung',False).data
b=Batch(); b.add('black',[(.09,0,0),(-.09,0,0),(-.10,.26,.05),(.06,.28,.05),(-.12,.55,.0)],[(0,1,2,3),(3,2,4)]); BWL=b.build('sayap',False).data
def burung(P0,P1,t0,t1,n,seed):
    g=np.random.default_rng(seed)
    for i in range(n):
        q=g.normal(0,1,3)*np.array([3.2,3.2,1.2]); r=pt(None); a,c=np.array(P0)+q,np.array(P1)+q+g.normal(0,1,3); r.rotation_euler[2]=math.atan2(c[1]-a[1],c[0]-a[0]); r.scale=(1.5,)*3
        for t,p in ((t0,a),(t1,c)): r.location=p; r.keyframe_insert('location',frame=1+t*FPS)
        child(BB,r); ph=int(g.integers(6))/6
        for s in (1,-1): w_=child(BWL,r); w_.scale=(1,s,1); cyc(w_,'rotation_euler',0,lambda u,s=s:s*(.15+.75*math.sin(2*math.pi*u)),.42,ph,('by',ph,s))
