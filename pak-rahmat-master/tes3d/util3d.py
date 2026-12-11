"""Alat bantu latar 3D (Blender bpy) yang SEJAJAR dengan koordinat dunia 2D video.
Skala: 1 meter 3D = 100 px dunia 2D pada bidang tokoh (kedalaman y=0). Tokoh 2D berdiri di Y_dunia = 1430 (YS) = lantai z=0.
Dunia 2D X -> x3D = (X - 1000) / 100 ; kedalaman y3D: 0 = bidang tokoh, positif = menjauh ke belakang.
Plate dirender perspektif lalu digambar di dunia 2D pada (X0, Y0) dengan ukuran RW x RH (1 px plate = 1 px dunia di bidang tokoh)."""
import math, os
import bpy

X0, Y0, RW, RH = -750, -150, 3500, 2600            # persegi dunia 2D yang ditutup plate
YS = 1430                                           # garis kaki tokoh (dunia 2D)
JARAK = 20.0                                        # jarak kamera ke bidang tokoh (m)
TINGGI = 3.4                                        # tinggi kamera (m)

def kosongkan():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene

def mat(nama, col, rough=.6, emis=None, kuat=2.0, metal=0.0, alpha=1.0, transmisi=0.0):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if transmisi: b.inputs['Transmission Weight'].default_value = transmisi
    if emis:
        b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = kuat
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
    return m

def mat_gambar(nama, path, emis=0.0):
    """material dari PNG (poster/mobil billboard) dengan transparansi."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(path)
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color']); nt.links.new(tex.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = .45
    if emis:
        nt.links.new(tex.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emis
    try: m.blend_method = 'HASHED'
    except Exception: pass
    return m

def kotak(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o

def bidang(loc, w, h, m, rot=(math.pi / 2, 0, 0)):
    """bidang tegak menghadap kamera (lebar w, tinggi h)."""
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (w / 2, h / 2, 1); o.data.materials.append(m); return o

def silinder(loc, r, d, m, rot=(0, 0, 0), v=32):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=d, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def bola(loc, r, m, seg=24, skala=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=seg, ring_count=seg // 2); o = bpy.context.object
    o.scale = skala; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

_FONT = {}
def teks(isi, loc, size, m, rot=(math.pi / 2, 0, 0), extrude=.06):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object
    try:
        if 'tebal' not in _FONT: _FONT['tebal'] = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf', check_existing=True)
        o.data.font = _FONT['tebal']
    except Exception: pass
    o.data.body = isi; o.data.size = size; o.data.extrude = extrude; o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
    o.data.materials.append(m); return o

def X(xd): return (xd - 1000) / 100.0             # X dunia 2D -> x 3D (pada bidang tokoh)

def kamera(sc, lens_override=None):
    """kamera perspektif yang memetakan bidang tokoh 1:1 ke plate; cakrawala & lantai sejajar dunia 2D."""
    bpy.ops.object.camera_add(location=(0, -JARAK, TINGGI), rotation=(math.pi / 2, 0, 0)); cam = bpy.context.object
    sc.camera = cam
    cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36.0
    cam.data.lens = 36.0 * 100.0 * JARAK / RW          # 100 px per meter pada jarak JARAK
    # pusat plate (v = RH/2) <-> dunia Y0 + RH/2 ; titik pada tinggi kamera (z = TINGGI, kedalaman 0) jatuh di Y = YS - TINGGI*100
    y_cak = YS - TINGGI * 100 - Y0                     # baris plate untuk z = TINGGI pada bidang tokoh
    cam.data.shift_y = (y_cak - RH / 2) / RW
    x_pusat = 1000 - X0                                # baris kolom plate untuk X = 1000
    cam.data.shift_x = -(x_pusat - RW / 2) / RW
    return cam

def render(sc, path, sampel=24):
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = sampel; sc.cycles.use_denoising = True
    sc.render.resolution_x = RW; sc.render.resolution_y = RH
    tajam = float(os.environ.get('TAJAM', '1'))          # TAJAM=1.5 -> plate 1,5x lebih tajam (file <nama>_hd.png)
    sc.render.resolution_percentage = 25 if os.environ.get('PRATINJAU') else int(round(100 * tajam))
    if os.environ.get('PRATINJAU'): sc.cycles.samples = 8
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'Standard'
    if tajam > 1 and not os.environ.get('PRATINJAU'): path = path.replace('.png', '_hd.png')
    sc.render.filepath = path.replace('.png', '_pratinjau.png') if os.environ.get('PRATINJAU') else path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)
