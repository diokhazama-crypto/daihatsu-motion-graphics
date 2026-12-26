"""Ambil mobil Ayla/Sigra/Gran Max/Rocky (seri Cerita Daihatsu) dan satukan jadi drone/mobil/<nama>.blend siap instansi.
python bake_cars.py <folder blender/ dari branch cerita> <ayla|sigra|granmax|rocky>
Hasil: objek '<nama>_body' + '<nama>_w0..3' (poros roda di origin), warna cat ikut warna objek."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, sys.argv[1]); n = sys.argv[2]
import bpy, lib
from mathutils import Matrix
CAT = '#A1B2C3'; lib.reset(); G = getattr(__import__('mobil_'+n), n)((0,0,0), 0, 1, color=CAT)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); W = [w for w, _ in lib.WHEELS[G.name]]; SG = [s for _, s in lib.WHEELS[G.name]]
def owner(o):
    while o:
        if o in W: return W.index(o)
        o = o.parent
    return -1
C = lib.lin(CAT); grp = {}
for o in list(bpy.data.objects):
    if o.type not in ('MESH','CURVE','FONT','SURFACE') or o.hide_render: continue
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); k = owner(o)
    M = o.matrix_world if k < 0 else Matrix.Translation(-W[k].matrix_world.translation)@o.matrix_world
    me.transform(M)
    if M.determinant() < 0: me.flip_normals()
    grp.setdefault(k, []).append(me)
sc = bpy.context.scene; keep = []; pos = [list(w.matrix_world.translation) for w in W]
for k, ms in grp.items():
    obs = []
    for me in ms: ob = bpy.data.objects.new('p', me); sc.collection.objects.link(ob); obs.append(ob)
    bpy.ops.object.select_all(action='DESELECT')
    for ob in obs: ob.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    a = bpy.context.view_layer.objects.active; tri = sum(len(p.vertices)-2 for p in a.data.polygons); lim = 260000 if k < 0 else 22000
    if tri > lim: d = a.modifiers.new('d', 'DECIMATE'); d.ratio = lim/tri; bpy.ops.object.modifier_apply(modifier='d')
    a.name = a.data.name = f"{n}_body" if k < 0 else f"{n}_w{k}"; keep.append(a); print(a.name, tri, '->', len(a.data.polygons))
nc = 0
for m in bpy.data.materials:
    if not m.use_nodes: continue
    m.name = f"{n}_{m.name}"
    for b in [x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED']:
        i = b.inputs['Base Color']
        if all(abs(i.default_value[j]-C[j]) < .004 for j in range(3)) and not i.is_linked: m.node_tree.links.new(m.node_tree.nodes.new('ShaderNodeObjectInfo').outputs['Color'], i); nc += 1
        elif i.is_linked:   # warna cat dipakai lewat node lain
            for nd in m.node_tree.nodes:
                for s in list(nd.inputs):
                    if s.type == 'RGBA' and not s.is_linked and all(abs(s.default_value[j]-C[j]) < .004 for j in range(3)): m.node_tree.links.new(m.node_tree.nodes.new('ShaderNodeObjectInfo').outputs['Color'], s); nc += 1
print('cat:', nc); os.makedirs(HERE+'/mobil', exist_ok=True)
bpy.data.libraries.write(f"{HERE}/mobil/{n}.blend", set(keep), compress=False); json.dump(dict(wheels=pos, sg=SG, r=pos[0][2]), open(f"{HERE}/mobil/{n}.json", 'w'))
