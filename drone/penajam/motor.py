# motor nyata (Honda Scoopy, Yamaha NMAX, Honda Vario 160) dibentuk dari foto samping resmi; hadap +x, roda di z=0
#      setang (px potongan foto)  kotak spion yang diganti 3D   posisi jok (m dari tengah, tinggi)
MTR=dict(scoopy=((508,190),(455,0,545,122),(-.22,.80)),nmax=((1040,215),(1030,0,1125,172),(-.20,.80)),stylo=((802,187),(770,0,870,140),(-.20,.80)),vario=((545,212),(425,0,520,126),(-.24,.80)))
def buat_motor3(n,var=''):
    z=dict(np.load(D0+f'/tex/motor_{n}.npz')); w=z['w'].astype(float); px=float(z['px']); h,l=w.shape; kn=bool(z['kanan']); H_,W_=z['size']; sg=1 if kn else -1; st=px; G_=4
    X=lambda c:sg*(c*st-float(z['cx'])); Z=lambda r:float(z['base'])-r*st; (gx,gy),(sx0,sy0,sx1,sy1),_j=MTR[n]
    b=Batch(); r_,c_=np.mgrid[:h,:l]; isi=np.zeros_like(w,bool); isi[:-1,:-1]=(w[:-1,:-1]+w[1:,:-1]+w[:-1,1:]+w[1:,1:])>1e-4; isi&=~((c_*G_>sx0)&(c_*G_<sx1)&(r_*G_>sy0)&(r_*G_<sy1)); V=[];F=[];U=[]
    for s in (-1,1):                 # sisi yang difoto = tekstur asli, sisi seberang = tekstur dengan tulisan dibalik
        o=len(V); V+=[(X(c),s*w[r,c],Z(r)) for r in range(h) for c in range(l)]
        for r,c in zip(*np.where(isi)):
            q=[r*l+c,(r+1)*l+c,(r+1)*l+c+1,r*l+c+1]; q=q if (s*sg<0) else q[::-1]; F.append([o+i for i in q]); foto=(s<0)==kn
            U+=[(((i%l)*G_/W_)*.5+(0 if foto else .5),1-(i//l)*G_/H_) for i in q]
    me=bpy.data.meshes.new('mtr_'+n+var); me.from_pydata(V,[],F); me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.array(U,'f').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(F))
    m=bpy.data.materials.new('mtr_'+n+var); m.use_nodes=True; t=m.node_tree; bs=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(D0+f'/tex/motor_{n}{var}2.png',check_existing=True); t.links.new(im.outputs[0],bs.inputs['Base Color'])
    cl=t.nodes.new('ShaderNodeMath'); cl.operation='GREATER_THAN'; cl.inputs[1].default_value=.5; t.links.new(im.outputs[1],cl.inputs[0]); t.links.new(cl.outputs[0],bs.inputs['Alpha']); bs.inputs['Roughness'].default_value=.38; bs.inputs['Coat Weight'].default_value=.35; bs.inputs['Coat Roughness'].default_value=.08
    me.materials.append(m); me.update(); _ii=me
    # setang, handgrip, tuas rem, spion, pelat nomor
    q=Batch(); hx,hz=X(gx/G_),Z(gy/G_)
    for s in (-1,1):
        cap(q,'hitamk2',(hx+.02,s*.05,hz-.01),(hx,s*.22,hz),.013,.013,8); cap(q,'hitamk2',(hx,s*.21,hz),(hx-.03,s*.34,hz-.005),.018,.018,12); cap(q,'besi',(hx-.03,s*.34,hz-.005),(hx-.032,s*.352,hz-.005),.020,.020,12); cap(q,'besi',(hx+.035,s*.20,hz-.005),(hx+.02,s*.33,hz-.015),.006,.005,6); q.box('hitamk2',hx-.03,hx+.035,s*.205-.03,s*.205+.03,hz-.022,hz+.026)
        p=(hx-.01,s*.33,hz+.21); cap(q,'hitamk2',(hx+.02,s*.20,hz+.02),(hx+.03,s*.25,hz+.10),.006,.006,6); cap(q,'hitamk2',(hx+.03,s*.25,hz+.10),p,.006,.006,6)
        N=18; ring=lambda dx,k:[(p[0]+dx,p[1]+k*.072*math.copysign(abs(math.cos(a_))**.75,math.cos(a_)),p[2]+k*.046*math.copysign(abs(math.sin(a_))**.75,math.sin(a_))) for a_ in [i*2*math.pi/N for i in range(N)]]
        for a_,b_ in ((ring(.0,1),ring(.018,.92)),(ring(.018,.92),ring(.032,.55))): q.add('hitamk2',a_+b_,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)])
        q.add('hitamk2',ring(.032,.55),[tuple(range(N))]); q.add('cermin',ring(-.001,.93),[tuple(range(N))[::-1]]); q.add('hitamk2',ring(0,1),[tuple(range(N))[::-1]])
    xb=min(X(0),X(l-1)); q.box('hitamk2',xb+.075,xb+.082,-.135,.135,.50,.60); q.box('putihcat',xb+.070,xb+.075,-.128,.128,.507,.593); [q.box('hitamk2',xb+.068,xb+.070,y_,y_+.018,.535,.572) for y_ in (-.10,-.06,-.035,-.01,.015,.06,.085)]
    e=q.build('mtrb_'+n+var,False,('hitamk2','cermin','besi')); return bpy.data.objects.new('m',me),e
MT.setdefault('hitamk2',mat('hitamk2',(.022,.022,.026),.6))
if 'besi' not in MT: MT['besi']=mat('besi',(.55,.56,.58),.3,1)
if 'cermin' not in MT: MT['cermin']=mat('cermin',(.92,.93,.94),.02,1)
M3={k:buat_motor3(*k) for k in ((('stylo',''),('scoopy',''),('scoopy','b'),('nmax',''),('nmax','b'),('vario',''),('vario','b')))}
def motor(n,x,y,z,a,v=''): return [inst(o,(x,y,z),a) for o in M3[n,v]]
# manusia (buat_orang.py)
with bpy.data.libraries.load(D0+'/penajam/orang.blend') as (a_,b_): b_.objects=list(a_.objects)
ORG={o.name:o for o in b_.objects if o.type=='MESH'}
with bpy.data.libraries.load(D0+'/penajam/orang2.blend') as (a_,b_): b_.objects=list(a_.objects)      # penjual & pengunjung kedai
ORG.update({o.name:o for o in b_.objects if o.type=='MESH'})
def manusia(n,x,y,z,a,s=1): return inst(ORG[n],(x,y,z),a,s) if os.environ.get('ORANG')!='0' else None
exec(compile(open(D0+'/penajam/gerak.py').read(),'gerak','exec'))
def naik(n,v,org,x,y,z,a):
    o=motor(n,x,y,z,a,v); dx,dz=MTR[n][2]; o.append(inst(ORG[org],(x+dx*math.cos(a),y+dx*math.sin(a),z+dz+.09),a+math.pi/2)); return o
