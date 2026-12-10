"""TES LATAR 3D SUNGGUHAN (Blender bpy): lapangan bola di samping dealer Daihatsu, kamera mengitari bola.
Jalankan:  <venv-blender>/bin/python tes3d/lapangan_3d.py <folder_keluar> <jumlah_frame> [lebar] [tinggi] [sampel]
Hasil: PNG per frame (latar saja). Tokoh 2D ditempel di atasnya oleh kode video biasa."""
import sys, math, os
import bpy

out = sys.argv[1] if len(sys.argv) > 1 else 'out3d'
NFR = int(sys.argv[2]) if len(sys.argv) > 2 else 3
RW = int(sys.argv[3]) if len(sys.argv) > 3 else 540
RH = int(sys.argv[4]) if len(sys.argv) > 4 else 960
SPL = int(sys.argv[5]) if len(sys.argv) > 5 else 24
os.makedirs(out, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(nama, col, rough=.6, emis=None, metal=0.0):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis:
        b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = 2.0
    return m

def kotak(nama, loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.name = nama
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o

def silinder(loc, r, d, m, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=d, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def bola_(loc, r, m, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=seg, ring_count=seg // 2); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def teks(isi, loc, size, m, rot=(math.pi / 2, 0, 0), extrude=.05):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object
    o.data.body = isi; o.data.size = size; o.data.extrude = extrude; o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
    o.data.materials.append(m); return o

# ---------- material (gaya kartun: warna cerah, sedikit kilap)
M_RUMPUT1 = mat('rumput1', (.035, .22, .04), .9); M_RUMPUT2 = mat('rumput2', (.06, .32, .06), .9)
M_PUTIH = mat('putih', (.95, .95, .95), .35); M_MERAH = mat('merah', (.85, .05, .06), .4)
M_DINDING = mat('dinding', (.93, .93, .95), .5); M_KACA = mat('kaca', (.35, .62, .85), .05, metal=.3)
M_PAGAR = mat('pagar', (.7, .55, .38), .8); M_TIANG = mat('tiang', (.45, .3, .2), .8)
M_DAUN = mat('daun', (.04, .2, .05), .9); M_BATANG = mat('batang', (.4, .27, .16), .9)
M_HITAM = mat('hitam', (.05, .05, .06), .5); M_JARING = mat('jaring', (1, 1, 1), .5)
M_ATAP = mat('atap', (.75, .78, .82), .6)

# ---------- lapangan bergaris
for i in range(-10, 11):
    kotak(f'strip{i}', (i * 3.0, 8, -0.05), (3.0, 60, .1), M_RUMPUT1 if i % 2 else M_RUMPUT2)
kotak('garis_tengah', (0, 4, 0.01), (60, .15, .02), M_PUTIH)
bpy.ops.mesh.primitive_torus_add(location=(0, 4, .01), major_radius=4, minor_radius=.08); o = bpy.context.object; o.scale = (1, 1, .1); o.data.materials.append(M_PUTIH)

# ---------- gawang + jaring
GX, GY = -9.0, 12.0
for dx in (-3.6, 3.6):
    silinder((GX + dx, GY, 1.2), .09, 2.4, M_PUTIH)
    silinder((GX + dx, GY + 1.6, 1.2), .06, 2.4, M_PUTIH)
silinder((GX, GY, 2.4), .09, 7.2, M_PUTIH, rot=(0, math.pi / 2, 0))
silinder((GX, GY + 1.6, 2.4), .06, 7.2, M_PUTIH, rot=(0, math.pi / 2, 0))
for k in range(25):
    silinder((GX - 3.6 + k * .3, GY + 1.6, 1.2), .012, 2.4, M_JARING, v=6)
for k in range(9):
    silinder((GX, GY + 1.6, .3 * k), .012, 7.2, M_JARING, rot=(0, math.pi / 2, 0), v=6)

# ---------- gedung dealer Daihatsu (3D) + kaca + papan nama
kotak('gedung', (9, 22, 3.5), (16, 6, 7), M_DINDING)
kotak('atap', (9, 22, 7.15), (16.6, 6.6, .3), M_ATAP)
kotak('pita', (9, 18.95, 6.2), (16, .12, 1.4), M_MERAH)
teks('DAIHATSU', (9, 18.85, 6.2), 1.1, M_PUTIH)
for k in range(5):
    kotak(f'kaca{k}', (3 + k * 3.0, 18.94, 2.6), (2.5, .1, 3.6), M_KACA)
for k in range(3):                                                      # umbul-umbul
    silinder((-1.5 - k * 1.4, 18.5, 2.5), .05, 5, M_TIANG)
    kotak(f'bendera{k}', (-1.25 - k * 1.4, 18.5, 3.9), (.45, .04, 2.2), M_MERAH)

# ---------- pagar + pohon
for k in range(-20, 21):
    kotak(f'pagar{k}', (k * 1.5, 17.0, .6), (1.4, .1, 1.2), M_PAGAR)
    silinder((k * 1.5 + .7, 17.0, .7), .06, 1.4, M_TIANG)
for k in range(-12, 13):
    if -1 <= k <= 6: continue
    x = k * 2.6; y = 25 + (k % 3)
    silinder((x, y, 1.2), .2, 2.4, M_BATANG)
    bola_((x, y, 3.2), 1.6 + .3 * (k % 2), M_DAUN, 16)

# ---------- bola sepak
BOLA = bola_((-4.0, 8.0, 1.3), .22, M_PUTIH)

# ---------- langit, matahari, kamera
w = bpy.data.worlds.new('langit'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.18, .42, .95, 1); bg.inputs['Strength'].default_value = .8
bpy.ops.object.light_add(type='SUN', location=(10, -10, 20)); sun = bpy.context.object
sun.data.energy = 3.2; sun.rotation_euler = (math.radians(50), math.radians(15), math.radians(35)); sun.data.angle = math.radians(3)

bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 28
tgt = bpy.data.objects.new('target', None); sc.collection.objects.link(tgt); tgt.location = (-2.0, 13.0, 2.0)
con = cam.constraints.new('TRACK_TO'); con.target = tgt; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPL; sc.cycles.use_denoising = True
sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'
try:
    sc.view_settings.look = 'AgX - Punchy'
except Exception:
    pass

for f in range(NFR):
    u = f / max(1, NFR - 1)
    ang = math.radians(-125 + 70 * u)                                   # kamera mengitari (orbit) dari arah lapangan
    R_ = 14.0
    cam.location = (tgt.location.x + R_ * math.cos(ang), tgt.location.y + R_ * math.sin(ang), 1.6 + .8 * math.sin(u * math.pi))
    BOLA.location = (-4.0 - 4.5 * u, 8.0 + 3.8 * u, 1.3 + 1.4 * math.sin(u * math.pi))
    BOLA.rotation_euler = (u * 12, u * 7, 0)
    sc.render.filepath = os.path.join(out, f'f{f:04d}.png')
    bpy.ops.render.render(write_still=True)
print('selesai', NFR)
