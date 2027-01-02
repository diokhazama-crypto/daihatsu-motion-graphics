# motor & orang dari drone/penajam; motor disimpan sekali di drone/mobil/motor.blend (tidak masuk git) supaya pemuatan berikutnya cepat
_mb=D0+'/mobil/motor.blend'; _sm=open(D0+'/penajam/motor.py').read(); _i=_sm.index('M3={k:'); _j=_sm.index('def motor(')
exec(compile(_sm[:_i],'motor1','exec'))
if not os.path.exists(_mb):
    exec(compile(_sm[_i:_j],'motor2','exec')); _o=set()
    for k,v in M3.items():
        for n,o in enumerate(v): o.name=o.data.name=f'mtr|{k[0]}|{k[1]}|{n}'; _o.add(o)
    bpy.data.libraries.write(_mb,_o)
else:
    with bpy.data.libraries.load(_mb) as (a_,b_): b_.objects=[n for n in a_.objects if n.startswith('mtr|')]
    M3={}; [M3.setdefault(tuple(o.name.split('|')[1:3]),[]).append(o) for o in sorted(b_.objects,key=lambda o:o.name)]
print('motor',round(time.time()-t0_,1),flush=True)
exec(compile(_sm[_j:],'motor3','exec'))

# rangka orang dibuat di awal (ganti mode Blender lambat bila adegan sudah penuh), ditempatkan kemudian
MIM=None      # mimik wajah tidak perlu dari jarak drone
def _ringan(o):      # buang helai rambut lepas supaya puluhan orang muat di memori
    me=o.data.copy(); i_=[k for k,m in enumerate(me.materials) if m and m.name.startswith('helai')]
    if i_:
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in i_],context='FACES'); bm.to_mesh(me); bm.free()
    o.data=me; md=o.modifiers.new('ringkas','DECIMATE'); md.ratio=min(1,26000/len(me.vertices)); COL.objects.link(o) if o.name not in COL.objects else None; bpy.context.view_layer.update(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()),preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get()); o.modifiers.clear(); COL.objects.unlink(o); o.data=m2; print('ringkas',o.name,len(me.vertices),len(m2.vertices),len(o.vertex_groups),flush=True)
for n_ in ('tamu1','tamu2','tamu3','jual1','jual2','ngopi1','ngopi2','ngopi3'): _ringan(ORG[n_])
BAJU={}; _rb=random.Random(3); CELANA=((.028,.030,.036),(.30,.24,.165),(.12,.12,.125),(.030,.042,.085),(.10,.065,.040),(.05,.05,.052),(.20,.18,.15))      # hitam, krem, abu, navy, cokelat
def ganti_baju(o,k):      # atasan & jilbab bergeser warna secukupnya, celana selalu warna wajar
    for sl in o.material_slots:
        m=sl.material
        if not m or not('kain' in m.name or 'hijab' in m.name): continue
        if (m.name,k) not in BAJU:
            q=m.copy(); t_=q.node_tree; hj='hijab' in m.name; h_=.5 if k==0 else (.5+_rb.uniform(-.5,.5)) if k%2 else .5+_rb.uniform(-.06,.06); sa=_rb.uniform(.20,.55); v_=_rb.uniform(.65,1.30); cl=CELANA[(k*3+len(m.name)+ord(m.name[0]))%7]
            for n in [n for n in t_.nodes if n.type=='TEX_IMAGE' and n.image and 'anyam' not in n.image.name]:
                L=[l.to_socket for l in n.outputs[0].links]
                if not L: continue
                hs=t_.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=h_%1; hs.inputs['Saturation'].default_value=sa; hs.inputs['Value'].default_value=v_; t_.links.new(n.outputs[0],hs.inputs['Color']); out=hs.outputs[0]
                if not hj:      # bagian bawah badan: terang-gelap kain asli dikali warna celana
                    tc=t_.nodes.new('ShaderNodeTexCoord'); sp=t_.nodes.new('ShaderNodeSeparateXYZ'); t_.links.new(tc.outputs['Generated'],sp.inputs[0]); r=t_.nodes.new('ShaderNodeMapRange'); t_.links.new(sp.outputs[2],r.inputs[0]); r.inputs[1].default_value=.512; r.inputs[2].default_value=.518
                    bw=t_.nodes.new('ShaderNodeRGBToBW'); t_.links.new(n.outputs[0],bw.inputs[0]); mr=t_.nodes.new('ShaderNodeMapRange'); t_.links.new(bw.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.5; mr.inputs[3].default_value=.55; mr.inputs[4].default_value=1.5
                    vm=t_.nodes.new('ShaderNodeVectorMath'); vm.operation='SCALE'; vm.inputs[0].default_value=cl; t_.links.new(mr.outputs[0],vm.inputs['Scale']); mx=t_.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t_.links.new(r.outputs[0],mx.inputs[0]); t_.links.new(vm.outputs[0],mx.inputs[6]); t_.links.new(out,mx.inputs[7]); out=mx.outputs[2]
                [t_.links.new(out,d) for d in L]
            BAJU[m.name,k]=q
        q=BAJU[m.name,k]; sl.link='OBJECT'; sl.material=q
def sarung_mat(nm,c0,c1,c2):
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); uv=s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeUVMap").outputs[0],uv.inputs[0]); g=lambda x,f,l: s.math('GREATER_THAN',s.math('FRACT',s.math('MULTIPLY',x,f)),l)
    c=s.mixc(s.math('MULTIPLY',g(uv.outputs[0],9,.55),.6),c0,c1); c=s.mixc(s.math('MULTIPLY',g(uv.outputs[1],6,.55),.6),c,c1); c=s.mixc(s.math('MAXIMUM',g(uv.outputs[0],18,.93),g(uv.outputs[1],12,.93)),c,c2); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8; return s.finish(b.outputs[0])
MT['peci']=mat('peci',(.012,.012,.014),.85); MT['pecip']=mat('pecip',(.72,.71,.68),.8); SRG=[]
for i_,cw in enumerate((((.05,.10,.06),(.02,.04,.03),(.40,.36,.20)),((.10,.045,.03),(.04,.02,.018),(.45,.40,.30)),((.03,.04,.09),(.015,.018,.04),(.40,.40,.42)),((.30,.29,.26),(.16,.17,.18),(.06,.10,.08)))):
    MT[f'sarung{i_}']=sarung_mat(f'sarung{i_}',*cw); b=Batch(); n_=40; V=[]; U=[]
    for j_,(z_,rx,ry) in enumerate(((.06,.235,.185),(.30,.228,.178),(.62,.212,.165),(.86,.200,.160),(1.0,.168,.135))): V+=[((rx+(.010*math.sin(k*1.9)+.012*math.sin(k*.8))*(1-j_/5))*math.cos(k*2*math.pi/n_),.01+(ry+.012*math.sin(k*1.3)*(1-j_/5))*math.sin(k*2*math.pi/n_),z_) for k in range(n_)]; U+=[(k/n_,z_) for k in range(n_)]
    F_=[(j_*n_+k,j_*n_+(k+1)%n_,(j_+1)*n_+(k+1)%n_,(j_+1)*n_+k) for j_ in range(4) for k in range(n_)]; b.add(f'sarung{i_}',V,F_,[[(U[q][0]+(1 if U[q][0]==0 and f_[0]%n_==n_-1 else 0),U[q][1]) for q in f_] for f_ in F_]); SRG.append(b.build(f'sarung{i_}',False,(f'sarung{i_}',)))
PRIA=('tamu1','tamu3','ngopi1','ngopi3','jual1')
def _kepala(n):      # ukuran kepala dari bentuk badannya
    me=ORG[n].data; C=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',C); C=C.reshape(-1,3); zt=C[:,2].max(); K=C[C[:,2]>zt-.075]; return (K[:,0].min()+K[:,0].max())/2,(K[:,1].min()+K[:,1].max())/2,(K[:,0].max()-K[:,0].min())/2,(K[:,1].max()-K[:,1].min())/2,zt
KPL={n:_kepala(n) for n in PRIA}
def peci(rg,n,put):      # kopiah beludru, ikut gerak kepala
    cx,cy,rx,ry,zt=KPL[n]; b=Batch(); k_=28; V=[(cx+(rx+e)*math.cos(a),cy+(ry+e)*math.sin(a),z) for z,e in ((zt-.072,.006),(zt+.018,-.004),(zt+.022,-.012)) for a in np.arange(k_)*2*math.pi/k_]; m_='pecip' if put else 'peci'; b.add(m_,V,[(j*k_+k,j*k_+(k+1)%k_,(j+1)*k_+(k+1)%k_,(j+1)*k_+k) for j in range(2) for k in range(k_)]+[tuple(range(2*k_,3*k_))]); o=b.build('peci',True); pb=rg.pose.bones['head']; o.parent=rg; o.parent_type='BONE'; o.parent_bone='head'; o.matrix_parent_inverse=(pb.bone.matrix_local@Matrix.Translation((0,pb.bone.length,0))).inverted()
orang_hidup=hidup; KOLAM_O={}
for n_,k_ in dict(tamu1=13,tamu2=6,tamu3=14,jual1=17,jual2=29,ngopi1=12,ngopi2=4,ngopi3=16).items():
    for v_ in range(k_): rg_=orang_hidup(n_,0,0,-50,0); rg_ and (KOLAM_O.setdefault(n_,[]).append(len(ORANGG)-1),ganti_baju(bpy.data.objects[rg_['mesh']],v_),n_ in PRIA and v_%5 in(1,3) and peci(rg_,n_,v_%5==3))
KOLAM_X={}      # cadangan untuk sekitar.py (dibuat di sini selagi adegan masih ringan; terpisah supaya orang lain di adegan tidak berubah)
for n_,k_ in dict(tamu1=12,tamu2=10,tamu3=9,jual1=12,jual2=10,ngopi1=6,ngopi2=3,ngopi3=5).items():
    for v_ in range(k_): rg_=orang_hidup(n_,0,0,-50,0); rg_ and (KOLAM_X.setdefault(n_,[]).append(len(ORANGG)-1),ganti_baju(bpy.data.objects[rg_['mesh']],v_+1))
DUDUK={}      # pose duduk untuk penumpang perahu, titik asal = dudukan
for n_ in ('tamu1','tamu2','tamu3','jual1','jual2','ngopi1','ngopi2','ngopi3'):
    rg_=orang_hidup(n_,0,0,0,0); ORANGG.pop(); sd_=json.loads(ORG[n_]['sendi'])
    for b_,k_ in (('L',1),('R',-1)): _rot(rg_,'upperleg01.'+b_,-1.50,0,.07*k_); _rot(rg_,'lowerleg01.'+b_,1.45); _rot(rg_,'upperarm01.'+b_,-.42,0,0); _rot(rg_,'lowerarm01.'+b_,-.75,0,-.25*k_)
    o_=bpy.data.objects[rg_['mesh']]; bpy.context.view_layer.update(); me_=bpy.data.meshes.new_from_object(o_.evaluated_get(bpy.context.evaluated_depsgraph_get())); me_.transform(Matrix.Translation((0,0,.09-sd_['upperleg01.L'][2]))); DUDUK[n_]=bpy.data.objects.new('duduk_'+n_,me_); bpy.data.objects.remove(o_); bpy.data.objects.remove(rg_)
def orang(n,x,y,z,a,j='diam',jalur=None):
    if not KOLAM_O.get(n): return print('habis',n)
    i=KOLAM_O[n].pop(); rg=ORANGG[i][0]; rg.location=(x,y,z); rg.rotation_euler=(0,0,a); 
    if jalur is None and n in PRIA and len(KOLAM_O[n])%3==1: q_=bpy.data.objects.new('sarung',SRG[(len(KOLAM_O[n])+len(n)*ord(n[0]))%4].data); COL.objects.link(q_); q_.parent=rg      # bersarung (yang berdiri)
    ORANGG[i]=(rg,j,x*.37+y*.71,(x,y,z,a),jalur); return rg
print('orang',round(time.time()-t0_,1),flush=True)
