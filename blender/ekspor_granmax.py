"""Simpan Gran Max sebagai berkas .blend dan .glb. python ekspor_granmax.py <folder> <hitam|putih>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_granmax as R
from mobil_granmax import *
d, w = os.path.abspath(sys.argv[1]), sys.argv[2]; os.makedirs(d, exist_ok=True); R.W = w; reset(); R.studio(48); G = granmax(color=R.WARNA[w][0]); G.name = 'GRANMAX'
sc = bpy.context.scene; t, j, az, el, ln = R.V['depan_serong'][:5]; camera(t, j, az, el, ln).name = 'Kamera'
for (W, sg), n in zip(WHEELS['grp'] if 'grp' in WHEELS else next(iter(WHEELS.values())), ('depan_kiri', 'depan_kanan', 'belakang_kiri', 'belakang_kanan')): W.name = 'RODA_'+n; W.parent.name = 'SETIR_'+n if 'depan' in n else 'POROS_'+n
for E, n in zip(next(iter(PINTU.values())), ('belakang', 'kiri', 'kanan')): E.name = 'PINTU_BAK_'+n
K = bpy.data.collections.new('Gran Max'); sc.collection.children.link(K)
for o in [G]+list(G.children_recursive): sc.collection.objects.unlink(o); K.objects.link(o)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 16; sc.render.resolution_x, sc.render.resolution_y = 1600, 1000; sc.view_settings.view_transform = 'Standard'
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f'{d}/granmax_{w}.blend', compress=True)
# GLB: kaca khusus Cycles diganti bahan tembus pandang biasa
for m in bpy.data.materials:
    if m.name.startswith('granmax_'):
        n = m.node_tree; n.nodes.clear(); b = n.nodes.new('ShaderNodeBsdfPrincipled'); o = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(b.outputs[0], o.inputs[0])
        b.inputs['Base Color'].default_value = (*lin('#22303A' if 'kaca' in m.name else '#F6FAFF'), 1); b.inputs['Roughness'].default_value = .05; b.inputs['Alpha'].default_value = .45 if 'kaca' in m.name else .12; m.surface_render_method = 'BLENDED'
bpy.ops.object.select_all(action='DESELECT')
for o in K.objects: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{d}/granmax_{w}.glb', use_selection=True, export_apply=True)
