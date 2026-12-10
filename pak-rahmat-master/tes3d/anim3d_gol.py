"""ANIMASI 3D: Aron (figur 3D) menggiring bola kaki kiri, menendang ke gawang, lalu lompat SIUUU. Kamera mengitari.
<venv-blender>/bin/python tes3d/anim3d_gol.py <folder_frame> [frame_awal] [frame_akhir] [lebar] [tinggi] [sampel]
Frame PNG -> gabung dengan ffmpeg. 30 fps, 8 detik (240 frame)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
import util3d as U
from util3d import mat, kotak, silinder, bola, teks
import aron3d as A

OUT = sys.argv[1]; F0 = int(sys.argv[2]); F1 = int(sys.argv[3])
RW = int(sys.argv[4]) if len(sys.argv) > 4 else 540; RH = int(sys.argv[5]) if len(sys.argv) > 5 else 960
SPL = int(sys.argv[6]) if len(sys.argv) > 6 else 16
FPS = 30
sc = bpy.context.scene; os.makedirs(OUT, exist_ok=True)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def kunci(t, keys):
    """interpolasi halus antar key (t, nilai...)."""
    if t <= keys[0][0]: return keys[0][1:]
    for (ta, *va), (tb, *vb) in zip(keys, keys[1:]):
        if t <= tb:
            k = ease((t - ta) / (tb - ta)); return tuple(lerp(a, b, k) for a, b in zip(va, vb))
    return keys[-1][1:]

# ---------------- lingkungan: lapangan 3D di samping dealer
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree
sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'NISHITA'; sky.sun_elevation = math.radians(38); sky.sun_rotation = math.radians(200)
nt.links.new(sky.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = .11
m = bpy.data.materials.new('rumput'); m.use_nodes = True; n2 = m.node_tree; b = n2.nodes['Principled BSDF']
wave = n2.nodes.new('ShaderNodeTexWave'); wave.wave_type = 'BANDS'; wave.bands_direction = 'X'; wave.inputs['Scale'].default_value = .05
ramp = n2.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
ramp.color_ramp.elements[0].color = (.025, .15, .025, 1); ramp.color_ramp.elements[1].position = .5; ramp.color_ramp.elements[1].color = (.05, .27, .045, 1)
n2.links.new(wave.outputs['Fac'], ramp.inputs['Fac']); n2.links.new(ramp.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 20, 0)); g = bpy.context.object; g.scale = (200, 140, 1); g.data.materials.append(m)
PUTIH = mat('putihL', (.95, .95, .95), .4); MERAH = mat('merahL', (.8, .04, .05), .4); PUTIHT = mat('ptL', (1, 1, 1), .3, emis=(1, 1, 1), kuat=1.5)
DIND = mat('dind', (.92, .93, .95), .5); KACA = mat('kacaL', (.25, .5, .75), .05, metal=.4); ABU = mat('abuL', (.5, .53, .58), .6)
PAGAR = mat('pagarL', (.75, .62, .45), .8); KAYU = mat('kayuL', (.35, .22, .12), .8)
kotak((0, -3.0, .01), (200, .15, .02), PUTIH)
GX, GY = -10.0, 1.0                                                              # gawang
for dx in (-2.8, 2.8):
    silinder((GX + dx, GY, 1.5), .09, 3.0, PUTIH); silinder((GX + dx, GY + 1.4, 1.5), .06, 3.0, PUTIH)
silinder((GX, GY, 3.0), .09, 5.6, PUTIH, rot=(0, math.pi / 2, 0)); silinder((GX, GY + 1.4, 3.0), .06, 5.6, PUTIH, rot=(0, math.pi / 2, 0))
JR = mat('jaringL', (1, 1, 1), .5)
for k in range(20): silinder((GX - 2.8 + k * .295, GY + 1.4, 1.5), .012, 3.0, JR, v=6)
for k in range(11): silinder((GX, GY + 1.4, .3 * k), .012, 5.6, JR, rot=(0, math.pi / 2, 0), v=6)
for k in range(-30, 40):
    kotak((k * 1.4, 8, .6), (1.3, .12, 1.2), PAGAR); silinder((k * 1.4 + .65, 8, .7), .06, 1.4, KAYU)
GXD, GYD = 9.5, 16
kotak((GXD, GYD, 3.5), (11, 5, 7), DIND); kotak((GXD, GYD, 7.2), (11.6, 5.6, .4), ABU)
kotak((GXD, GYD - 2.55, 6.2), (11, .12, 1.4), MERAH); teks('DAIHATSU', (GXD, GYD - 2.65, 6.2), 1.0, PUTIHT)
for k in range(4): kotak((GXD - 4 + k * 2.65, GYD - 2.55, 2.6), (2.2, .1, 3.6), KACA)
import random
rnd = random.Random(3); DAUN = [mat(f'daunL{i}', c, .8) for i, c in enumerate(((.03, .22, .05), (.05, .3, .07), (.07, .36, .1)))]
for k in range(-26, 30):
    x = k * 2.2 + rnd.uniform(-.6, .6); y = 22 + rnd.uniform(0, 8)
    if abs(x - GXD) < 7 and y < 24: continue
    silinder((x, y, 1.3), .22, 2.6, KAYU); bola((x, y, 3.6 + rnd.uniform(0, .8)), 1.7 + rnd.uniform(0, .7), DAUN[k % 3], 14)
bpy.ops.object.light_add(type='SUN'); S = bpy.context.object; S.data.energy = 2.6; S.rotation_euler = (math.radians(48), math.radians(-18), math.radians(-35)); S.data.angle = math.radians(2)

# ---------------- Aron 3D + bola
rig = A.aron(0, 0, 'lari', 'senyum', dengan_bola=False)
BOLA = A.bola_sepak((0, 0, .3), .3)
IMG = {n: bpy.data.images.load(os.path.join(A.TEX, f'wajah_{n}.png')) for n in ('senyum', 'senang', 'teriak')}
def wajah(n):
    for nd in rig['wajah'].node_tree.nodes:
        if nd.type == 'TEX_IMAGE': nd.image = IMG[n]

# ---------------- kamera mengikuti
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 30
tgt = bpy.data.objects.new('tgt', None); sc.collection.objects.link(tgt)
con = cam.constraints.new('TRACK_TO'); con.target = tgt; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPL; sc.cycles.use_denoising = True
sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.view_settings.view_transform = 'Standard'

def lokal(akar, x, y, z):
    a = akar.rotation_euler.z; c_, s_ = math.cos(a), math.sin(a)
    return (akar.location.x + c_ * x - s_ * y, akar.location.y + s_ * x + c_ * y, akar.location.z + z)

def atur(t):
    akar = rig['akar']
    lari = 0.0
    # ----- posisi & arah tubuh
    if t < 3.0:                                                               # menggiring ke gawang (menghadap -X)
        x = lerp(6.0, -2.4, t / 3.0); akar.location = (x, -.5, 0); akar.rotation_euler = (0, 0, math.radians(-90)); lari = 1.0
    elif t < 3.9:                                                             # ancang-ancang & tendang
        akar.location = (-2.4, -.5, 0); akar.rotation_euler = (0, 0, math.radians(-90))
    elif t < 5.0:                                                             # berbalik ke kamera
        akar.location = (-2.4, -.5, 0); akar.rotation_euler = (0, 0, math.radians(lerp(-90, 0, ease((t - 4.2) / .7))))
    elif t < 6.1:                                                             # lari kecil ke kamera
        akar.location = (-2.4, lerp(-.5, -3.0, ease((t - 5.0) / 1.1)), 0); akar.rotation_euler = (0, 0, 0); lari = .8
    else:                                                                     # SIUUU
        u = (t - 6.15) / .55
        akar.location = (-2.4, -3.0, .9 * math.sin(math.pi * u) if 0 <= u < 1 else 0); akar.rotation_euler = (0, 0, 0)
    # ----- siklus lari (kaki & tangan berayun berlawanan)
    ph = t * 2 * math.pi * 2.4
    for sisi in (-1, 1):
        sw = math.sin(ph + (0 if sisi == 1 else math.pi)) * 38 * lari
        rig[f'hip{sisi}'].rotation_euler = (math.radians(sw), 0, 0)
        rig[f'bahu{sisi}'].rotation_euler = (math.radians(-sw * .8), math.radians(-sisi * 10), 0)
        rig[f'siku{sisi}'].rotation_euler = (math.radians(-40 * lari), 0, 0)
    akar.location.z += abs(math.sin(ph)) * .12 * lari
    # ----- tendangan kaki KIRI (+X lokal)
    if 3.0 <= t < 4.2:
        kk = kunci(t, [(3.0, 0), (3.45, 1), (3.62, -1.2), (3.9, -.6), (4.2, 0)])[0]
        rig['hip1'].rotation_euler = (math.radians(-70 * kk), 0, 0)
        rig['bahu-1'].rotation_euler = (0, math.radians(95), 0); rig['bahu1'].rotation_euler = (math.radians(-30 * kk), math.radians(-55), 0)
    # ----- SIUUU: tangan terbuka ke bawah, kaki rapat
    if t >= 6.1:
        for sisi in (-1, 1):
            rig[f'bahu{sisi}'].rotation_euler = (0, math.radians(-sisi * 50), 0); rig[f'siku{sisi}'].rotation_euler = (0, 0, 0)
            rig[f'hip{sisi}'].rotation_euler = (0, math.radians(sisi * 6), 0)
    # ----- wajah
    wajah('senyum' if t < 3.0 else ('teriak' if t < 4.6 or t >= 6.1 else 'senang'))
    # ----- bola
    if t < 3.55:
        bx, by, bz = lokal(akar, .3, -.9, 0); BOLA.location = (bx, by, .3 + .08 * abs(math.sin(ph)) * (t < 3.0))
        BOLA.rotation_euler = (0, -t * 9, 0)
    else:
        u = min(1, (t - 3.55) / .9)
        BOLA.location = (lerp(-3.3, GX + .3, ease(u)), lerp(-.8, GY + .9, u), .3 + 2.0 * math.sin(math.pi * min(u, 1)) * (1 - .4 * u))
        BOLA.rotation_euler = (u * 14, u * 6, 0)
    # ----- kamera (mengikuti, mengitari saat tendangan, dolly ke depan saat SIUUU)
    if t < 3.0:
        cam.location = (akar.location.x + 2.5, -9.5, 2.6); tgt.location = (akar.location.x - 1.0, 0, 1.6)
    elif t < 4.6:
        a = math.radians(lerp(-80, -150, ease((t - 3.0) / 1.6)))
        cam.location = (-3.5 + 8.5 * math.cos(a), -.5 + 8.5 * math.sin(a), lerp(2.6, 1.8, ease((t - 3.0) / 1.6)))
        tgt.location = (lerp(-2.6, -7.5, ease((t - 3.5) / 1.1)), lerp(-.3, .8, ease((t - 3.5) / 1.1)), 1.6)
    else:
        k = ease((t - 4.6) / 1.4)
        cam.location = (lerp(-3.5 + 8.5 * math.cos(math.radians(-150)), -2.4, k), lerp(-.5 + 8.5 * math.sin(math.radians(-150)), -11.5, k), lerp(1.8, 1.4, k))
        tgt.location = (lerp(-7.5, -2.4, k), lerp(.8, -3.0, k), lerp(1.6, 2.3, k))

for f in range(F0, F1 + 1):
    t = f / FPS
    atur(t)
    sc.render.filepath = os.path.join(OUT, f'f{f:04d}.png')
    bpy.ops.render.render(write_still=True)
print('selesai', F0, F1)
