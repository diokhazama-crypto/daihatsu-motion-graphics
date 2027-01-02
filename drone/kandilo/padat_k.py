# Pemadatan: benda diam yang bentuknya sama (pohon, rumput, orang duduk, motor parkir) disebar per petak 200 m oleh satu objek geometry nodes; puluhan ribu objek -> ribuan, hemat memori & waktu
def padatkan_k(minim=4,petak=200.):
    global COL,_SEBAR; C_=__import__('collections'); t9=time.time(); bpy.context.view_layer.update(); IND={o.parent for o in bpy.data.objects if o.parent}; gerak={x[0].name for x in (*JP,*JMR,*JBT,*KRA,*KRB)}|{c[0].name for c in CARLIST}; G=C_.defaultdict(list); H_=C_.defaultdict(list)
    for o in COL.objects:
        if o.type=='MESH' and not o.parent and o not in IND and not o.modifiers and not o.hide_render and not o.animation_data and o.name not in gerak and not o.name.startswith(_GERAKN_) and tuple(round(v,3) for v in o.color)==(1,1,1,1) and all(s_.link=='DATA' for s_ in o.material_slots): H_[o.data.name].append(o)
    for nm,L in H_.items():
        if len(L)>=minim:
            for o in L: G[nm,int(o.location.x//petak),int(o.location.y//petak)].append(o)
    NG={}; buang=set(); baru=[]; rr={}
    for (nm,i,j),OB in G.items():
        M_=[o.matrix_world.decompose() for o in OB]; P=np.array([tuple(m[0]) for m in M_]); me=bpy.data.meshes.new('titik'); me.from_pydata([tuple(p) for p in P],[],[])
        for at,V in (('putar',[tuple(m[1].to_euler('XYZ')) for m in M_]),('skala',[tuple(m[2]) for m in M_])): me.attributes.new(at,'FLOAT_VECTOR','POINT').data.foreach_set('vector',np.array(V,'f').ravel())
        if nm not in NG:
            src=bpy.data.objects.new('asal_'+nm,OB[0].data); src.use_fake_user=True; rr[nm]=max(Vector(q).length for q in OB[0].bound_box)
            g=bpy.data.node_groups.new('sebar_'+nm,'GeometryNodeTree'); [g.interface.new_socket('Geometry',in_out=q,socket_type='NodeSocketGeometry') for q in ('INPUT','OUTPUT')]; N=g.nodes.new; i_,o_,iop,oi=N('NodeGroupInput'),N('NodeGroupOutput'),N('GeometryNodeInstanceOnPoints'),N('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=src; oi.inputs['As Instance'].default_value=True
            for at,sk in (('putar','Rotation'),('skala','Scale')):
                a=N('GeometryNodeInputNamedAttribute'); a.data_type='FLOAT_VECTOR'; a.inputs['Name'].default_value=at; g.links.new(next(q for q in a.outputs if q.name=='Attribute' and q.enabled),iop.inputs[sk])
            g.links.new(i_.outputs[0],iop.inputs['Points']); g.links.new(oi.outputs['Geometry'],iop.inputs['Instance']); g.links.new(iop.outputs[0],o_.inputs[0]); NG[nm]=g
        ob=bpy.data.objects.new('sebar_'+nm,me); ob.modifiers.new('sebar','NODES').node_group=NG[nm]; c=(P.min(0)+P.max(0))/2; sk=max(max(m[2]) for m in M_); baru.append((ob,tuple(c),float(np.linalg.norm(P-c,axis=1).max())+rr[nm]*sk)); buang|={o.name for o in OB}
    lama=COL; k_=bpy.data.collections.new('aktif'); [k_.objects.link(o) for o in lama.objects if o.name not in buang]; [k_.objects.link(b_[0]) for b_ in baru]; sc.collection.children.link(k_); COL=k_
    [c_.children.unlink(lama) for c_ in [sc.collection,*bpy.data.collections] if lama.name in c_.children]; _SEBAR=baru; print('padat',len(buang),'->',len(baru),'sisa objek',len(sc.objects),round(time.time()-t9,1),flush=True)
