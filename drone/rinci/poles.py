# Polesan akhir: lantai ubin showroom, laut, tangki & gubuk di dak ruko. Dijalankan setelah semua benda jadi.
def lantai2():      # porselen krem polos mengilap 1,2 m; nat rambut, tiap ubin sedikit beda
    s=M('floor'); b=s.n("ShaderNodeBsdfPrincipled"); X,Y,_=_xyz(s); n,r=_ubin(s,X,Y,1.2,1.2,.005); c=s.mixc(r,(.50,.475,.435),(.545,.52,.48)); c=s.mixc(n,c,(.25,.235,.21)); s.l(c,b.inputs['Base Color'])
    _rough(s,b,.045,.11,_nz(s,1.1,4)); b.inputs['Specular IOR Level'].default_value=.6; _bump(s,b,(s.math('SUBTRACT',1,n),.5,.002)); return s.finish(b.outputs[0])
def laut2():      # Selat Makassar siang: biru-hijau tua, riak berlapis, buih hanya di puncak ombak
    s=M('sea'); b=s.n("ShaderNodeBsdfPrincipled"); T=waktu(s); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def omb(k,det,vx,vy,st,w):
        cb=s.n("ShaderNodeCombineXYZ"); s.l(s.math('MULTIPLY',T,-vx),cb.inputs[0]); s.l(s.math('MULTIPLY',T,-vy),cb.inputs[1]); ad=s.n("ShaderNodeVectorMath",operation='ADD'); s.l(g,ad.inputs[0]); s.l(cb.outputs[0],ad.inputs[1]); mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=(st,1,1); s.l(ad.outputs[0],mp.inputs[0])
        n=s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=k; n.inputs['Detail'].default_value=det; s.l(mp.outputs[0],n.inputs['Vector']); s.l(s.math('MULTIPLY',T,w),n.inputs['W']); return n.outputs[0]
    def rmp(x,a,c): r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(x,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=c; return r.outputs[0]
    A=omb(.10,3,1,2.6,.30,.18); B=omb(.45,5,-.5,1.8,.5,.4); C=omb(2.2,4,.3,.9,.7,.9); D=omb(.012,3,.1,.2,1,.01)
    yy=s.n("ShaderNodeSeparateXYZ"); s.l(g,yy.inputs[0]); dangkal=rmp(s.math('ADD',yy.outputs[1],s.math('MULTIPLY',D,40)),-165,-95)
    H0=s.math('ADD',s.math('MULTIPLY',A,.5),s.math('MULTIPLY',B,.5)); c=s.mixc(rmp(D,.35,.65),(.004,.045,.080),(.006,.062,.092)); c=s.mixc(s.math('MULTIPLY',dangkal,.75),c,(.030,.170,.165)); c=s.mixc(s.math('MULTIPLY',rmp(H0,.42,.62),.55),c,(.022,.155,.175))
    H=s.math('ADD',s.math('MULTIPLY',A,.55),s.math('MULTIPLY',B,.45)); bu=s.math('MULTIPLY',rmp(H,.60,.67),rmp(C,.50,.64)); c=s.mixc(s.math('MULTIPLY',bu,.7),c,(.75,.80,.80)); s.l(c,b.inputs['Base Color']); s.l(s.math('ADD',.09,s.math('MULTIPLY',bu,.5)),b.inputs['Roughness']); b.inputs['IOR'].default_value=1.33
    _bump(s,b,(A,1.,5.5),(B,1.,2.2),(C,.9,.35)); return s.finish(b.outputs[0])
def _tukar(n,baru):
    for o in bpy.data.objects:
        if o.type=='MESH':
            for k,m in enumerate(o.data.materials):
                if m and m.name.split('.')[0]==n and m is not baru: o.data.materials[k]=baru
    MT[n]=baru
MT['oranyet']=mat('oranyet',(.62,.20,.025),.42); MT['birut']=mat('birut',(.025,.10,.26),.42); MT['pintuk']=mat('pintuk',(.16,.20,.22),.45)
_tukar('floor',lantai2()); _tukar('sea',laut2()); _tukar('tank',MT['oranyet']); _tukar('tankr',MT['birut'])
import bmesh
def _dak():
    o=bpy.data.objects.get('atap'); Q_=Batch()
    if o:
        nm=[m.name.split('.')[0] for m in o.data.materials]; g_={}; pin=[]; top=[]
        for p in o.data.polygons:
            c=p.center; n=nm[p.material_index]
            if n=='oranyet':
                k=next((k for k in g_ if abs(k[0]-c.x)<1.6 and abs(k[1]-c.y)<1.6),None) or (c.x,c.y); g_.setdefault(k,[]).append(p.index)
            if n=='kayu0' and p.normal.y<-.9: pin.append((c.copy(),p.area))
            if n=='concrete' and p.normal.z>.9 and 3<p.area<16: v=[o.data.vertices[i].co for i in p.vertices]; top.append((min(a.x for a in v),max(a.x for a in v),min(a.y for a in v),max(a.y for a in v),c.z))
        for k,idx in g_.items():      # tangki air plastik berusuk dengan kubah & tutup ulir
            V=[o.data.vertices[i].co for j in idx for i in o.data.polygons[j].vertices]; cx=(min(v.x for v in V)+max(v.x for v in V))/2; cy=(min(v.y for v in V)+max(v.y for v in V))/2; z0=min(v.z for v in V)+.05; z1=max(v.z for v in V); R=(max(v.x for v in V)-min(v.x for v in V))/2*1.12; h=(z1-z0)*.80
            pr=[(R*.96,0),(R,.05)]
            for i in range(6): a=.08+(h-.1)*i/6; d=(h-.1)/6; pr+=[(R,a),(R,a+d*.62),(R*.955,a+d*.72),(R*.955,a+d*.92)]
            pr+=[(R,h),(R*.97,h+.07),(R*.82,h+.19),(R*.55,h+.29),(R*.33,h+.33),(R*.33,h+.40),(R*.30,h+.42)]
            for (r0,a),(r1,c_) in zip(pr,pr[1:]): Q_.cyl('oranyet',cx,cy,r0,r1,z0+a,z0+c_,40,cap=False)
            Q_.cyl('birut',cx,cy,R*.36,R*.36,z0+h+.36,z0+h+.45,28); cap(Q_,'white',(cx+R*1.0,cy,z0+.12),(cx+R*1.3,cy,z0+.12),.03,.03,10); cap(Q_,'white',(cx+R*1.3,cy,z0+.12),(cx+R*1.3,cy,7.82),.03,.03,10)
        for a,b_,c_,d,z in top: Q_.box('wall',a-.16,b_+.16,c_-.16,d+.16,z-.02,z+.12,(.62,.61,.58),top='concrete'); Q_.box('wall',a-.01,b_+.01,c_-.01,d+.01,z-2.5,z-2.3,(.30,.29,.28))
        for c,a in pin:      # pintu besi berkisi + kusen + lampu
            w_=.52; z=c.z; y=c.y; q=1.0
            Q_.box('pintuk',c.x-w_,c.x+w_,y-.05,y-.005,z-q,z+q); [Q_.box('alumg',c.x+e*w_-.05,c.x+e*w_+.05,y-.09,y+.05,z-q,z+q+.05) for e in (-1,1)]; Q_.box('alumg',c.x-w_-.05,c.x+w_+.05,y-.09,y+.05,z+q,z+q+.08)
            for i in range(8): Q_.box('alumg',c.x-.34,c.x+.34,y-.066,y-.045,z+.30+i*.075,z+.335+i*.075)
            Q_.box('baja',c.x+.36,c.x+.42,y-.11,y-.05,z-.16,z+.02); Q_.box('white',c.x-.13,c.x+.13,y-.16,y+.04,z+q+.14,z+q+.26); cap(Q_,'alumg',(c.x+.9,y+.02,z-q),(c.x+.9,y+.02,z+1.4),.028,.028,8)
        bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); hp=[bm.faces[i] for v in g_.values() for i in v]; bmesh.ops.delete(bm,geom=hp,context='FACES'); bm.to_mesh(o.data); bm.free()
        Q_.build('poles',True,('oranyet',))
        for p in bpy.data.objects['poles'].data.polygons: p.use_smooth=False if p.normal.z>.95 else p.use_smooth
def _semen():
    # dak beton: abu-abu semen, bukan cokelat
    m=MT['concrete'].node_tree
    for n in m.nodes:
        if n.type=='MIX' and n.blend_type=='MULTIPLY':
            for i in n.inputs:
                if i.type=='RGBA' and not i.is_linked and abs(i.default_value[0]-1.25)<.02: i.default_value=(1.45,1.55,1.62,1)
_dak(); _semen()
def _baju():      # pejalan kaki: warna baju tiap orang berbeda (celana tetap), supaya tidak terlihat kembar
    for n in _TAM:
        for m in ORG[n].data.materials:
            if not m or not m.name.startswith(n+'kain') or m.get('acak'): continue
            m['acak']=1; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); s0=b.inputs['Base Color'].links[0].from_socket; N=t.nodes.new; L=t.links.new
            oi=N('ShaderNodeObjectInfo'); tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0]); g=N('ShaderNodeMath'); g.operation='GREATER_THAN'; L(sp.outputs[2],g.inputs[0]); g.inputs[1].default_value=.80
            def acak(k,a,c): x=N('ShaderNodeMath'); x.operation='MULTIPLY'; L(oi.outputs['Random'],x.inputs[0]); x.inputs[1].default_value=k; f=N('ShaderNodeMath'); f.operation='FRACT'; L(x.outputs[0],f.inputs[0]); r=N('ShaderNodeMapRange'); L(f.outputs[0],r.inputs[0]); r.inputs[3].default_value=a; r.inputs[4].default_value=c; return r.outputs[0]
            h=N('ShaderNodeHueSaturation'); L(s0,h.inputs['Color']); L(g.outputs[0],h.inputs['Fac']); L(acak(1,0,1),h.inputs['Hue']); L(acak(7.3,.25,.85),h.inputs['Saturation']); L(acak(3.7,.55,1.5),h.inputs['Value']); L(h.outputs[0],b.inputs['Base Color'])
_baju()
