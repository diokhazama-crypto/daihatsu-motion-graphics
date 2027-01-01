# Pemadatan adegan untuk video: benda diam yang bentuknya sama (pohon, rumput, motor parkir) disebar oleh satu objek geometry nodes, bukan puluhan ribu objek
def padatkan(minim=6):
    global COL; import collections; t9=time.time(); IND={o.parent for o in bpy.data.objects if o.parent}; hidup(0.); bpy.context.view_layer.update(); L=[o for o in COL.objects if o.type=='MESH' and not o.parent and o not in IND and not o.modifiers and not o.hide_render and not o.animation_data and all(s_.link=='DATA' for s_ in o.material_slots)]
    A={o.name:o.matrix_world.copy() for o in L}; hidup(21.3); bpy.context.view_layer.update(); G=collections.defaultdict(list)
    print('calon',len(L),round(time.time()-t9,1),flush=True)
    for o in L:
        if all(abs(p-q)<1e-6 for r,r2 in zip(A[o.name],o.matrix_world) for p,q in zip(r,r2)): G[o.data.name].append(o)
    buang=[]; ng=bpy.data.node_groups
    for nm,OB in G.items():
        if len(OB)<minim: continue
        me=bpy.data.meshes.new('titik_'+nm); P,Ro,Sk=[],[],[]
        for o in OB: p,q,s_=o.matrix_world.decompose(); P.append(p); Ro.append(q.to_euler('XYZ')); Sk.append(s_)
        me.from_pydata([tuple(p) for p in P],[],[])
        for at,V in (('putar',Ro),('skala',Sk)): me.attributes.new(at,'FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array([tuple(v) for v in V],'f').ravel())
        src=bpy.data.objects.new('asal_'+nm,OB[0].data); src.use_fake_user=True
        g=ng.new('sebar_'+nm,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes.new; i_,o_,iop,oi=N('NodeGroupInput'),N('NodeGroupOutput'),N('GeometryNodeInstanceOnPoints'),N('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=src; oi.inputs['As Instance'].default_value=True
        for at,sk in (('putar','Rotation'),('skala','Scale')):
            a=N('GeometryNodeInputNamedAttribute'); a.data_type='FLOAT_VECTOR'; a.inputs['Name'].default_value=at; out=next(q for q in a.outputs if q.name=='Attribute' and q.enabled); g.links.new(out,iop.inputs[sk])
        g.links.new(i_.outputs[0],iop.inputs['Points']); g.links.new(oi.outputs['Geometry'],iop.inputs['Instance']); g.links.new(iop.outputs[0],o_.inputs[0]); ob=bpy.data.objects.new('sebar_'+nm,me); COL.objects.link(ob); ob.modifiers.new('sebar','NODES').node_group=g; buang+=OB
    lama=COL; B_={o.name for o in buang}; baru=bpy.data.collections.new('aktif'); [baru.objects.link(o) for o in lama.objects if o.name not in B_]; sc.collection.children.link(baru); COL=baru      # menghapus puluhan ribu objek lambat; koleksi lama cukup dilepas dari adegan
    [c_.children.unlink(lama) for c_ in [sc.collection,*bpy.data.collections] if lama.name in c_.children]; print('padat',len(buang),'->',len(G),'sisa objek',len(sc.objects),round(time.time()-t9,1),flush=True)
def saring_orang(p,tg):      # orang di luar pandangan kamera tidak dihitung
    d=(Vector(tg)-Vector(p)); d=Vector((d.x,d.y)).normalized()
    for rg,m in _RG:
        v=Vector((rg.location.x-p[0],rg.location.y-p[1])); r=v.length; h=r>9 and v.dot(d)<r*.74      # kerucut 42 derajat + sekitar kamera (bayangan)
        if m.hide_render!=h: m.hide_render=h; m.hide_viewport=h
_RG=[(x[0],bpy.data.objects[x[0]['mesh']]) for x in ORANGG]
