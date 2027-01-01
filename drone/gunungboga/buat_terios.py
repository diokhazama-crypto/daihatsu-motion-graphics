"""terios.glb (Raysh, CC BY 4.0, cabang ccr-5de8fd36-vwlyfy:blender/models) -> terios.blend: 'terios_body' + 'terios_w0..3' (poros roda di origin).
Moncong ke +X, tanah z=0, ukuran asli (sumbu roda 2,685 m). python buat_terios.py <terios.glb>"""
import bpy, sys, os, json, math
from mathutils import Matrix, Vector
H=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[1]); sc=bpy.context.scene
ob=[o for o in bpy.data.objects if o.type=='MESH']
for o in ob:
    if o.data.users>1: o.data=o.data.copy()
    o.data.transform(Matrix.Rotation(math.pi/2,4,'Z')@o.matrix_world); o.parent=None; o.matrix_world=Matrix()
RODA=('wire_1','Color_002','BBK'); rd=[o for o in ob if any(k in m.name for k in RODA for m in o.data.materials)]; bd=[o for o in ob if o not in rd]; ban=[o for o in rd if 'wire_1' in o.data.materials[0].name]
def kotak():
    q={}
    for o in ban:
        for v in o.data.vertices: a=q.setdefault((v.co.x>0,v.co.y>0),[Vector((1e9,)*3),Vector((-1e9,)*3)]); a[0]=Vector(map(min,a[0],v.co)); a[1]=Vector(map(max,a[1],v.co))
    return {k:((a[0]+a[1])/2,(a[1].z-a[0].z)/2) for k,a in q.items()}
q=kotak(); wb=q[(True,True)][0].x-q[(False,True)][0].x; T=Matrix.Scale(2.685/wb,4); [o.data.transform(T) for o in ob]; q=kotak(); g=min(c.z-r for c,r in q.values()); mx=sum(c.x for c,_ in q.values())/4; T=Matrix.Translation((-mx,0,-g)); [o.data.transform(T) for o in ob]; q=kotak()
def gabung(L,nm):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); a=bpy.context.view_layer.objects.active; a.name=a.data.name=nm; return a
W=gabung(rd,'roda'); B=gabung(bd,'terios_body'); KEEP=[B]; pos=[]
import bmesh
for i,(k,(c,r)) in enumerate(sorted(q.items(),reverse=True)):
    me=W.data.copy(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.x>0)!=k[0] or (v.co.y>0)!=k[1]],context='VERTS'); bm.to_mesh(me); me.transform(Matrix.Translation(-c)); o=bpy.data.objects.new(f'terios_w{i}',me); sc.collection.objects.link(o); KEEP.append(o); pos.append([*c]); print(k,[round(x,3) for x in c],round(r,3),len(me.polygons))
d=B.dimensions; print('ukuran',[round(x,2) for x in d],len(B.data.polygons)); [print(m.name,[round(x,3) for x in m.node_tree.nodes['Principled BSDF'].inputs[0].default_value],bool(m.node_tree.nodes['Principled BSDF'].inputs[0].is_linked)) for m in {m for o in KEEP for m in o.data.materials}]
bpy.data.libraries.write(H+'/terios.blend',set(KEEP),compress=True); json.dump(dict(w=pos,r=q[(True,True)][1]),open(H+'/terios.json','w'))
