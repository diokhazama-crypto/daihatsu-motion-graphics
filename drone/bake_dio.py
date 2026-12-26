"""Karakter Dio (Cerita Daihatsu) melambai -> drone/mobil/dio.blend: dio_body (diam) + dio_a0..15 (bagian bergerak, setengah ayunan).
python bake_dio.py <folder blender/ dari branch cerita>"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, sys.argv[1])
import bpy, lib; lib.reset(); from tokoh import *
HERE = os.path.dirname(os.path.abspath(__file__)); T = Tokoh('dio', (0,0,0), 0); sc = bpy.context.scene; keep = []; N = 16
def gabung(obs, name, lim):
    dg = bpy.context.evaluated_depsgraph_get(); new = []
    for o in obs:
        if o.type not in ('MESH','CURVE','FONT') or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        if not len(me.polygons): continue
        me.transform(o.matrix_world); o.matrix_world.determinant() < 0 and me.flip_normals(); q = bpy.data.objects.new('p', me); sc.collection.objects.link(q); new.append(q)
    bpy.ops.object.select_all(action='DESELECT')
    for q in new: q.select_set(True)
    bpy.context.view_layer.objects.active = new[0]; len(new) > 1 and bpy.ops.object.join(); a = bpy.context.view_layer.objects.active; tri = sum(len(p.vertices)-2 for p in a.data.polygons)
    if tri > lim: d = a.modifiers.new('d','DECIMATE'); d.ratio = lim/tri; bpy.ops.object.modifier_apply(modifier='d')
    a.name = a.data.name = name; print(name, tri, len(a.data.polygons)); a.hide_render = True; keep.append(a)
for i in range(N):
    a = math.cos(math.pi*i/(N-1)); an = math.radians(12+17*a)         # lengan bawah berayun
    T.pose(ka=(.43+.27*math.sin(an), -.17, 1.27+.27*math.cos(an)), siku_ka=(1, .1, -.55), bentuk_ka='buka', jempol_ka=(-1, 0, 0), ki=(-.31, -.08, .70), siku_ki=(-1, .3, -.2), mata='buka', mulut='tawa', naik=1, kepala_rot=(-4, 0, -5), condong=(-1, 2, 0), kaki_ki=(-.12,0,0), kaki_ka=(.12,0,0))
    bpy.context.view_layer.update(); tmp = set()
    for o in T.sementara:
        tmp.add(o); tmp.update(o.children_recursive)
    if i == 0: gabung([o for o in list(sc.objects) if o not in tmp], 'dio_body', 200000)
    gabung(list(tmp), f'dio_a{i}', 70000)
for m in bpy.data.materials: m.name = 'dio_'+m.name
bpy.data.libraries.write(f"{HERE}/mobil/dio.blend", set(keep))
