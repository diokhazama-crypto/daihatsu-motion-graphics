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
    o.data=me
for n_ in ('tamu1','tamu2','tamu3','jual1','jual2','ngopi1','ngopi2','ngopi3'): _ringan(ORG[n_])
BAJU={}; _rb=random.Random(3)
def ganti_baju(o,k):      # warna baju & jilbab berbeda untuk tiap orang
    for sl in o.material_slots:
        m=sl.material
        if not m or not('kain' in m.name or 'hijab' in m.name) or k==0: continue
        if (m.name,k) not in BAJU:
            q=m.copy(); t_=q.node_tree; h_,sa,v_=_rb.random(),_rb.uniform(.25,1.05),_rb.uniform(.55,1.35)
            for n in [n for n in t_.nodes if n.type=='TEX_IMAGE' and n.image and 'anyam' not in n.image.name]:
                L=[l.to_socket for l in n.outputs[0].links]
                if L: hs=t_.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=h_; hs.inputs['Saturation'].default_value=sa; hs.inputs['Value'].default_value=v_; t_.links.new(n.outputs[0],hs.inputs['Color']); [t_.links.new(hs.outputs[0],d) for d in L]
            BAJU[m.name,k]=q
        q=BAJU[m.name,k]; sl.link='OBJECT'; sl.material=q
orang_hidup=hidup; KOLAM_O={}
for n_,k_ in dict(tamu1=13,tamu2=6,tamu3=14,jual1=17,jual2=29,ngopi1=12,ngopi2=4,ngopi3=16).items():
    for v_ in range(k_): rg_=orang_hidup(n_,0,0,-50,0); rg_ and (KOLAM_O.setdefault(n_,[]).append(len(ORANGG)-1),ganti_baju(bpy.data.objects[rg_['mesh']],v_))
DUDUK={}      # pose duduk untuk penumpang perahu, titik asal = dudukan
for n_ in ('tamu1','tamu2','tamu3','jual1','jual2','ngopi1','ngopi2','ngopi3'):
    rg_=orang_hidup(n_,0,0,0,0); ORANGG.pop(); sd_=json.loads(ORG[n_]['sendi'])
    for b_,k_ in (('L',1),('R',-1)): _rot(rg_,'upperleg01.'+b_,-1.50,0,.07*k_); _rot(rg_,'lowerleg01.'+b_,1.45); _rot(rg_,'upperarm01.'+b_,-.42,0,0); _rot(rg_,'lowerarm01.'+b_,-.75,0,-.25*k_)
    o_=bpy.data.objects[rg_['mesh']]; bpy.context.view_layer.update(); me_=bpy.data.meshes.new_from_object(o_.evaluated_get(bpy.context.evaluated_depsgraph_get())); me_.transform(Matrix.Translation((0,0,.09-sd_['upperleg01.L'][2]))); DUDUK[n_]=bpy.data.objects.new('duduk_'+n_,me_); bpy.data.objects.remove(o_); bpy.data.objects.remove(rg_)
def orang(n,x,y,z,a,j='diam',jalur=None):
    if not KOLAM_O.get(n): return print('habis',n)
    i=KOLAM_O[n].pop(); rg=ORANGG[i][0]; rg.location=(x,y,z); rg.rotation_euler=(0,0,a); ORANGG[i]=(rg,j,x*.37+y*.71,(x,y,z,a),jalur); return rg
print('orang',round(time.time()-t0_,1),flush=True)
