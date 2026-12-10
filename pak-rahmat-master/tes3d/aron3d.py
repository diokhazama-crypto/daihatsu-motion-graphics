"""TES TOKOH 3D: Aron (sales Daihatsu, KIDAL) sebagai figur 3D bergaya chibi/mainan.
<venv-blender>/bin/python tes3d/aron3d.py <keluar.png> [sampel]
Skala sama dengan dunia video (1 m = 100 px): kaki z=0, kepala pusat z=3.5 r=0.66. Sisi kiri tokoh = +X (kidal)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from util3d import mat, mat_gambar
ROOT = os.path.dirname(HERE); TEX = os.path.join(ROOT, 'plate3d', 'tex')
UTAMA = __name__ == '__main__'
OUTP = sys.argv[1] if UTAMA and len(sys.argv) > 1 else os.path.join(ROOT, 'referensi', 'Aron3D.png')
SPL = int(sys.argv[2]) if UTAMA and len(sys.argv) > 2 else 64

if UTAMA: bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

KULIT = mat('kulit', (.93, .74, .6), .5); NAVY = mat('navy', (.07, .12, .38), .45); BIRU_MUDA = mat('birumuda', (.5, .75, .95), .45)
PUTIH = mat('putih', (.96, .96, .97), .35); HITAM = mat('hitam', (.03, .03, .04), .4); RAMBUT = mat('rambut', (.03, .03, .035), .35)
KHAKI = mat('khaki', (.8, .72, .56), .6); LANYARD = mat('lanyard', (.55, .82, .95), .4); PINK = mat('pink', (.95, .45, .65), .4)
ID = mat_gambar('id', os.path.join(TEX, 'id_aron.png'))

def obj_aktif(): return bpy.context.object

def kosong(nama, loc, parent=None):
    e = bpy.data.objects.new(nama, None); sc.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e

def anak(o, parent):
    o.parent = parent; return o

def kubus_bulat(loc, size, m, bev=.2, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = obj_aktif(); o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = 6; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: anak(o, parent)
    return o

def silinder(loc, r, d, m, rot=(0, 0, 0), parent=None, v=24):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=d, rotation=rot, vertices=v); o = obj_aktif()
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: anak(o, parent)
    return o

def bulat(loc, r, m, skala=(1, 1, 1), parent=None, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=seg, ring_count=seg // 2); o = obj_aktif()
    o.scale = skala; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: anak(o, parent)
    return o

def bola_sepak(loc, r=.3, parent=None):
    m = bpy.data.materials.new('bola'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 2.2; vor.feature = 'F1'
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    ramp.color_ramp.elements[0].color = (.02, .02, .02, 1); ramp.color_ramp.elements[1].position = .42; ramp.color_ramp.elements[1].color = (.96, .96, .96, 1)
    nt.links.new(vor.outputs['Distance'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35
    return bulat(loc, r, m, parent=parent)

def aron(x, rotz, pose, wajah, dengan_bola=True):
    """bangun figur; kembalikan rangka {akar, hip-1/1, bahu-1/1, siku-1/1, wajah (material), bola_tangan}."""
    rig = {}
    akar = kosong('aron', (x, 0, 0)); akar.rotation_euler = (0, 0, math.radians(rotz)); rig['akar'] = akar
    if pose == 'siuu': akar.location.z = .45
    # kaki + sepatu (pinggul berporos)
    for sisi in (-1, 1):
        hip = kosong(f'hip{sisi}', (sisi * .26, 0, 1.25), akar); rig[f'hip{sisi}'] = hip
        if pose == 'tendang' and sisi == 1: hip.rotation_euler = (math.radians(70), math.radians(-18), 0)
        if pose == 'siuu': hip.rotation_euler = (0, math.radians(8 * sisi), 0)
        silinder((0, 0, -.55), .2, 1.1, KHAKI, parent=hip)
        sep = kubus_bulat((0, -.14, -1.15), (.46, .78, .3), PUTIH, .12, parent=hip)
        kubus_bulat((0, -.14, -1.27), (.48, .8, .08), HITAM, .03, parent=hip)
        for k in range(2):
            kubus_bulat((0, -.3 + k * .2, -1.07), (.47, .06, .16), HITAM, .02, parent=hip)
    # badan (seragam navy + panel samping + kerah + teks + lanyard + ID)
    badan = kubus_bulat((0, 0, 2.0), (1.15, .72, 1.6), NAVY, .3, parent=akar)
    for sisi in (-1, 1):
        kubus_bulat((sisi * .55, 0, 1.75), (.08, .5, .9), BIRU_MUDA, .03, parent=akar)
        kubus_bulat((sisi * .2, -.32, 2.78), (.34, .1, .18), PUTIH, .04, parent=akar)
    bpy.ops.object.text_add(location=(-.36, -.37, 2.5), rotation=(math.pi / 2, 0, 0)); t = obj_aktif(); t.data.body = 'DAIHATSU'
    t.data.size = .1; t.data.extrude = .01; t.data.align_x = 'CENTER'; t.data.materials.append(PUTIH); anak(t, akar)
    for sisi in (-1, 1):
        silinder((sisi * .08, -.37, 2.35), .025, .85, LANYARD, rot=(0, math.radians(8 * sisi), 0), parent=akar, v=8)
    bpy.ops.mesh.primitive_plane_add(location=(0, -.38, 1.78), rotation=(math.pi / 2, 0, 0)); idc = obj_aktif(); idc.scale = (.17, .22, 1)
    idc.data.materials.append(ID); anak(idc, akar)
    silinder((0, 0, 2.95), .17, .3, KULIT, parent=akar)
    # lengan (bahu & siku berporos) + tangan
    for sisi in (-1, 1):
        bahu = kosong(f'bahu{sisi}', (sisi * .66, 0, 2.62), akar); rig[f'bahu{sisi}'] = bahu
        ay, ax, ex_ = 8 * sisi, 0, 0                                         # rotasi Y (mengangkat ke samping), X (ke depan), siku
        if pose == 'santai' and sisi == 1: ay, ax, ex_ = 22, -25, -75
        if pose == 'tendang': ay, ax, ex_ = (100, 0, -20) if sisi == -1 else (60, -10, -25)
        if pose == 'siuu': ay, ax, ex_ = 48 * sisi, 10, 0
        bahu.rotation_euler = (math.radians(ax), math.radians(-sisi * abs(ay)), 0)      # positif = lengan terangkat ke luar
        silinder((0, 0, -.3), .2, .6, NAVY, parent=bahu)
        silinder((0, 0, -.58), .205, .06, PUTIH, parent=bahu)
        siku = kosong(f'siku{sisi}', (0, 0, -.6), bahu); siku.rotation_euler = (math.radians(ex_), 0, 0); rig[f'siku{sisi}'] = siku
        silinder((0, 0, -.35), .14, .7, KULIT, parent=siku)
        bulat((0, 0, -.76), .19, KULIT, parent=siku)
        if pose == 'santai' and sisi == 1 and dengan_bola:
            rig['bola_tangan'] = bola_sepak((0, -.05, -1.1), .3, parent=siku)
    # kepala: kulit + wajah kartun (tempel melengkung) + rambut + telinga
    kepala = kosong('kepala', (0, 0, 3.55), akar)
    kpl = bulat((0, 0, 0), .68, KULIT, parent=kepala)
    for sisi in (-1, 1): bulat((sisi * .66, .02, -.02), .14, KULIT, (.6, 1, 1.1), parent=kepala)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=28, y_subdivisions=28, size=1.3, location=(0, -.9, -.02), rotation=(math.pi / 2, 0, 0))
    wj = obj_aktif(); mw = mat_gambar('wajah' + wajah, os.path.join(TEX, f'wajah_{wajah}.png')); wj.data.materials.append(mw); rig['wajah'] = mw
    rig['kepala'] = kepala
    anak(wj, kepala)
    sw = wj.modifiers.new('tempel', 'SHRINKWRAP'); sw.target = kpl; sw.offset = .012
    # rambut: tudung + poni lancip
    rb = bulat((0, .1, .2), .72, RAMBUT, (1.02, 1.02, .82), parent=kepala)
    bpy.ops.mesh.primitive_cube_add(location=(0, -.62, -.42)); box = obj_aktif(); box.scale = (1.2, .55, .62); box.hide_render = True; anak(box, kepala)
    bm = rb.modifiers.new('potong', 'BOOLEAN'); bm.operation = 'DIFFERENCE'; bm.object = box
    for k, dx in enumerate((-.44, -.22, 0.0, .22, .44)):
        bulat((dx, -.55, .34 - .04 * (k % 2)), .17, RAMBUT, (1.0, .7, .62), parent=kepala)
    if pose == 'tendang' and dengan_bola:
        bola_sepak((x + 1.9, -.8, 1.1), .3)
    return rig

if UTAMA:
    # studio: lantai-dinding melengkung + cahaya
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); fl = obj_aktif(); fl.data.materials.append(mat('lantai', (.55, .62, .78), .3))
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 6, 10), rotation=(math.pi / 2, 0, 0)); wl = obj_aktif(); wl.data.materials.append(mat('dinding', (.35, .48, .78), .6))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.7, .78, .95, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = .25
    for loc, en, size, col in (((-6, -8, 9), 700, 5, (1, .96, .9)), ((7, -6, 6), 220, 6, (.85, .9, 1)), ((0, 5, 8), 500, 3, (1, .9, .7))):
        bpy.ops.object.light_add(type='AREA', location=loc); L = obj_aktif(); L.data.energy = en; L.data.size = size; L.data.color = col
        tgt = bpy.data.objects.new('t', None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 2)
        c = L.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'

    aron(-4.0, 18, 'santai', 'senyum')
    aron(0.0, 12, 'tendang', 'teriak')
    aron(4.0, -10, 'siuu', 'teriak')

    bpy.ops.object.camera_add(location=(0, -15.5, 2.5), rotation=(math.radians(88), 0, 0)); cam = obj_aktif(); sc.camera = cam; cam.data.lens = 44
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPL; sc.cycles.use_denoising = True
    sc.render.resolution_x = 1800; sc.render.resolution_y = 1000; sc.view_settings.view_transform = 'Standard'
    sc.render.filepath = OUTP; os.makedirs(os.path.dirname(OUTP), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    print('selesai', OUTP)
