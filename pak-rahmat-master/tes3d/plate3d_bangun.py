"""Bangun & render latar 3D (plate) yang sejajar dengan dunia 2D video.
<venv-blender>/bin/python tes3d/plate3d_bangun.py <showroom|lapangan|lapangan_gawang|stadion> [sampel]
Hasil: plate3d/<nama>.png (3500x2600, menutup dunia 2D X -750..2750, Y -150..2450). Tokoh/efek 2D digambar di atasnya."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
import util3d as U
from util3d import X, mat, mat_gambar, kotak, bidang, silinder, bola, teks

NAMA = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].endswith('.py') else 'showroom'
SAMPEL = int(sys.argv[2]) if len(sys.argv) > 2 else 32
ROOT = os.path.dirname(HERE); TEX = os.path.join(ROOT, 'plate3d', 'tex')
def tex(n): return os.path.join(TEX, n)

sc = U.kosongkan()

def dunia_warna(col, kuat=1.0):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*col, 1); bg.inputs['Strength'].default_value = kuat

def dunia_langit(kuat=1.0, elev=35):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    nt = w.node_tree; sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'NISHITA'
    sky.sun_elevation = math.radians(elev); sky.sun_rotation = math.radians(200); sky.altitude = 100
    nt.links.new(sky.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = kuat

def lantai_keramik(col1, col2, skala=0.5, rough=.14):
    m = bpy.data.materials.new('lantai'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Color1'].default_value = (*col1, 1); ck.inputs['Color2'].default_value = (*col2, 1)
    ck.inputs['Scale'].default_value = skala
    nt.links.new(ck.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    return m

def rumput_garis(c1, c2, skala=0.16):
    m = bpy.data.materials.new('rumput'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    wave = nt.nodes.new('ShaderNodeTexWave'); wave.wave_type = 'BANDS'; wave.bands_direction = 'X'; wave.inputs['Scale'].default_value = skala
    wave.wave_profile = 'SAW' if False else 'SIN'
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    ramp.color_ramp.elements[0].color = (*c1, 1); ramp.color_ramp.elements[1].position = .5; ramp.color_ramp.elements[1].color = (*c2, 1)
    noise = nt.nodes.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = 60
    mix = nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs['Fac'].default_value = .12
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], mix.inputs['Color1'])
    nt.links.new(noise.outputs['Color'], mix.inputs['Color2']); nt.links.new(mix.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .85
    return m

def lampu_area(loc, size, kuat, col=(1, .97, .9), rot=(0, 0, 0)):
    bpy.ops.object.light_add(type='AREA', location=loc, rotation=rot); L = bpy.context.object
    L.data.size = size; L.data.energy = kuat; L.data.color = col; return L

def lampu_titik(loc, kuat, col=(1, .95, .8), r=.3):
    bpy.ops.object.light_add(type='POINT', location=loc); L = bpy.context.object; L.data.energy = kuat; L.data.color = col; L.data.shadow_soft_size = r; return L

def lampu_sorot(loc, target, kuat, sudut=35, col=(1, .97, .85)):
    bpy.ops.object.light_add(type='SPOT', location=loc); L = bpy.context.object
    L.data.energy = kuat; L.data.spot_size = math.radians(sudut); L.data.spot_blend = .5; L.data.color = col
    dx, dy, dz = target[0] - loc[0], target[1] - loc[1], target[2] - loc[2]
    L.rotation_euler = (math.atan2(math.hypot(dx, dy), -dz), 0, math.atan2(dy, dx) + math.pi / 2)
    return L

def matahari(kuat, rot, sudut=2):
    bpy.ops.object.light_add(type='SUN'); S = bpy.context.object; S.data.energy = kuat; S.rotation_euler = rot; S.data.angle = math.radians(sudut); return S

def billboard(path, x0, x1, z0, y, alas=True):
    """gambar kartun (mobil dsb) sebagai bidang tegak di dunia 3D."""
    w, h = bpy.data.images.load(path).size
    lebar = x1 - x0; tinggi = lebar * h / w
    o = bidang(((x0 + x1) / 2, y, z0 + tinggi / 2), lebar, tinggi, mat_gambar(os.path.basename(path), path))
    return o

# ============================================================ SHOWROOM
def showroom():
    dunia_warna((.85, .88, .95), .55)
    PUTIH = mat('putih', (.93, .93, .95), .45); MERAH = mat('merah', (.8, .04, .05), .35); MERAHT = mat('merahterang', (.95, .1, .1), .3, emis=(1, .2, .2), kuat=.6)
    PUTIHT = mat('putiht', (1, 1, 1), .3, emis=(1, 1, 1), kuat=1.5); ABU = mat('abu', (.35, .37, .42), .5); KAYU = mat('kayu', (.45, .27, .14), .5)
    KACA = mat('kaca', (.75, .9, 1.0), .02, transmisi=.95); NAVY = mat('navy', (.06, .1, .3), .35); EMAS = mat('emas', (.95, .7, .2), .3, metal=.8)
    DAUN = mat('daun', (.05, .3, .08), .7); POT = mat('pot', (.6, .35, .18), .6)
    # lantai keramik mengilap (pantulan asli) + karpet merah
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -5, 0)); fl = bpy.context.object; fl.scale = (90, 60, 1)
    fl.data.materials.append(lantai_keramik((.86, .88, .91), (.78, .81, .85), .45, .1))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(X(1100), -8, .005)); kp = bpy.context.object; kp.scale = (3.4, 24, 1)
    kp.data.materials.append(mat('karpet', (.5, .03, .05), .9))
    for sx in (X(1100) - 1.72, X(1100) + 1.72):
        kotak((sx, -8, .01), (.08, 24, .01), EMAS)
    # dinding belakang (kedalaman 4 m) dengan lubang kaca di kanan
    DW = 4.0
    kotak((-20, DW + .2, 8), (40, .4, 16), PUTIH)                         # kiri s/d X 1000+
    kotak((X(2700) + 20, DW + .2, 8), (40, .4, 16), PUTIH)
    kotak((X(2170), DW + .2, 12.3), (10, .4, 7.4), PUTIH)               # atas kaca
    for k in range(-12, 20):                                            # pilaster dinding
        kotak((k * 2.6, DW, 8), (.5, .2, 16), mat(f'pil{k}', (.97, .97, .99), .35))
    kotak((0, DW - .1, 10.3), (90, .3, 1.5), MERAH)                     # pita merah
    teks('DAIHATSU', (X(1000), DW - .3, 10.25), 1.25, PUTIHT)
    teks('SHOWROOM & SERVICE', (X(1800), DW - .3, 10.25), .4, PUTIHT)
    teks('DEALER RESMI', (X(250), DW - .3, 10.25), .4, PUTIHT)
    # kaca depan + pemandangan luar
    for k in range(3):
        bidang((X(1870) + k * 3.0, DW + .15, 4.3), 2.9, 8.6, KACA)
        kotak((X(1720) + k * 3.0, DW + .1, 4.3), (.14, .3, 8.6), ABU)
    kotak((X(2620), DW + .1, 4.3), (.14, .3, 8.6), ABU)
    bidang((X(2170), DW + 8, 6), 30, 16, mat('luar', (.45, .68, .92), .9, emis=(.45, .68, .92), kuat=.45))
    for k in range(6):
        bola((X(1760) + k * 1.8, DW + 6, 2.6), 1.1, DAUN, 16)
        silinder((X(1760) + k * 1.8, DW + 6, .8), .12, 1.6, KAYU)
    # poster & papan & spanduk
    bidang((X(970), DW - .12, (1430 - 655) / 100 + .5), 4.2, 4.7, mat_gambar('promo', tex('poster_promo.png'), .25))
    bidang((X(1450), DW - .12, (1430 - 655) / 100 + .5), 4.0, 4.7, mat_gambar('sales', tex('poster_sales.png'), .25))
    bidang((X(10), DW - .12, (1430 - 615) / 100 + .5), 7.0, 4.3, mat_gambar('target', tex('papan_target.png'), .2))
    bidang((X(660), DW - 1.0, 8.0), 1.2, 4.2, mat_gambar('bunga', tex('spanduk_bunga.png'), .2))
    bidang((X(1690), DW - 1.0, 8.0), 1.2, 4.2, mat_gambar('service', tex('spanduk_service.png'), .2))
    # jam dinding
    silinder((X(640), DW - .15, 9.0), .9, .12, PUTIH, rot=(math.pi / 2, 0, 0)); silinder((X(640), DW - .25, 9.0), .08, .1, ABU, rot=(math.pi / 2, 0, 0))
    # plafon + downlight
    kotak((0, -5, 15.6), (90, 40, .4), mat('plafon', (.35, .38, .44), .6))
    for i in range(-6, 8):
        for j in range(-3, 2):
            silinder((i * 3.0, j * 3.0, 15.35), .32, .06, mat(f'dl{i}{j}', (1, 1, 1), emis=(1, .96, .85), kuat=8))
    lampu_area((0, -2, 15), 20, 1800); lampu_area((X(1000), -10, 12), 12, 700, rot=(math.radians(-30), 0, 0))
    # pilar 3D mengilap
    for xd in (470, 1700):
        silinder((X(xd), 1.8, 8), .55, 16, mat(f'pilar{xd}', (.96, .97, .98), .2))
        silinder((X(xd), 1.8, .2), .75, .4, ABU); silinder((X(xd), 1.8, 15.2), .75, .4, ABU)
    # lampu gantung
    for xd, zz in ((760, 9.6), (1300, 9.4)):
        silinder((X(xd), 1.5, (15.4 + zz) / 2 + .3), .02, 15.4 - zz, ABU)
        bpy.ops.mesh.primitive_cone_add(location=(X(xd), 1.5, zz), radius1=.75, depth=.6, vertices=32); o = bpy.context.object; o.data.materials.append(NAVY)
        bola((X(xd), 1.5, zz - .32), .22, mat(f'bohlam{xd}', (1, 1, 1), emis=(1, .9, .6), kuat=25))
        lampu_titik((X(xd), 1.5, zz - .6), 400, (1, .9, .7), .25)
    # Gran Max pajangan besar (kiri) + panggung + sorot
    silinder((X(-260), 1.2, .15), 5.6, .3, mat('panggung', (.9, .92, .95), .15))
    billboard(tex('granmax.png'), X(-720), X(250), .3, 1.2)
    lampu_sorot((X(-260), -2, 13), (X(-260), 1.2, 0), 3500, 40)
    bidang((X(-330), 1.15, 3.6), 3.0, .7, mat('tagpromo', (1, .85, .2), .4, emis=(1, .85, .2), kuat=.4))
    # Gran Max kedua (kanan belakang) + harga
    silinder((X(1830), 3.0, .12), 3.8, .24, mat('panggung2', (.9, .92, .95), .15))
    billboard(tex('granmax.png'), X(1500), X(2160), .24, 3.0)
    lampu_sorot((X(1830), 0, 13), (X(1830), 3, 0), 2200, 35)
    kotak((X(2235), 2.6, 1.0), (.1, .1, 2.0), ABU); kotak((X(2235), 2.55, 2.4), (1.5, .08, 1.1), PUTIH)
    teks('HARGA SPESIAL', (X(2235), 2.45, 2.4), .22, MERAH)
    # meja customer service + monitor
    kotak((X(340), 2.6, 1.1), (5.2, 1.2, 2.2), KAYU); kotak((X(340), 2.6, 2.25), (5.4, 1.4, .12), PUTIH)
    teks('CUSTOMER SERVICE', (X(340), 1.95, 1.1), .38, PUTIHT)
    kotak((X(515), 2.8, 2.9), (1.1, .1, .8), mat('monitor', (.05, .05, .06), .3)); bidang((X(515), 2.74, 2.9), 1.0, .7, mat('layar', (.5, .8, 1), emis=(.5, .8, 1), kuat=2))
    # balon (merah/putih mengilap)
    for k, (xd, zz, merah) in enumerate(((700, 4.3, True), (745, 4.7, False), (690, 5.1, True), (1690, 4.4, False), (1735, 4.8, True), (1700, 5.2, False))):
        bola((X(xd), 1.0, zz), .34, mat(f'balon{k}', (.85, .05, .07) if merah else (.95, .95, .95), .15), 20, (1, 1, 1.15))
    # pot tanaman + sofa + rak brosur (depan)
    for xd in (50, 2380):
        silinder((X(xd), 3.0, .55), .6, 1.1, POT)
        for k in range(7):
            a = k * .9
            bola((X(xd) + .5 * math.cos(a), 3.0 + .5 * math.sin(a), 1.6 + .25 * (k % 2)), .45, DAUN, 12, (.8, .8, 1.5))
    kotak((X(2450), 2.4, .55), (3.4, 1.4, 1.1), mat('sofa', (.15, .27, .65), .6)); kotak((X(2450), 3.0, 1.3), (3.4, .5, 1.4), mat('sofa2', (.13, .23, .58), .6))
    kotak((X(-560), 3.2, 1.5), (2.4, .5, 3.0), ABU)
    for r in range(3):
        for k in range(3):
            kotak((X(-560) - .75 + k * .75, 2.9, .7 + r * .95), (.6, .05, .8), mat(f'brosur{r}{k}', [(.85, .1, .1), (.18, .5, .85), (.95, .75, .2)][(r + k) % 3], .4))
    U.kamera(sc)
    U.render(sc, os.path.join(ROOT, 'plate3d', 'showroom.png'), SAMPEL)

# ============================================================ LAPANGAN
def lapangan(gawang=True):
    dunia_langit(.11, 38)
    PUTIH = mat('putih', (.95, .95, .95), .4); MERAH = mat('merah', (.8, .04, .05), .4); PUTIHT = mat('pt', (1, 1, 1), .3, emis=(1, 1, 1), kuat=1.5)
    DINDING = mat('dinding', (.92, .93, .95), .5); KACA = mat('kaca', (.25, .5, .75), .05, metal=.4); ABU = mat('abu', (.5, .53, .58), .6)
    PAGAR = mat('pagar', (.75, .62, .45), .8); KAYU = mat('kayu', (.35, .22, .12), .8)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 20, 0)); g = bpy.context.object; g.scale = (200, 140, 1)
    g.data.materials.append(rumput_garis((.025, .15, .025), (.05, .27, .045), .05))
    kotak((0, -3.0, .01), (200, .15, .02), PUTIH)                                           # garis lapangan
    bpy.ops.mesh.primitive_torus_add(location=(0, -3.0, .01), major_radius=4.2, minor_radius=.075); o = bpy.context.object; o.scale = (1, 1, .1); o.data.materials.append(PUTIH)
    if gawang:
        GX = X(20); GY = 1.0                                                                 # gawang di X dunia -260..300
        for dx in (-2.8, 2.8):
            silinder((GX + dx, GY, 1.5), .09, 3.0, PUTIH); silinder((GX + dx, GY + 1.4, 1.5), .06, 3.0, PUTIH)
        silinder((GX, GY, 3.0), .09, 5.6, PUTIH, rot=(0, math.pi / 2, 0)); silinder((GX, GY + 1.4, 3.0), .06, 5.6, PUTIH, rot=(0, math.pi / 2, 0))
        JR = mat('jaring', (1, 1, 1), .5)
        for k in range(20): silinder((GX - 2.8 + k * .295, GY + 1.4, 1.5), .012, 3.0, JR, v=6)
        for k in range(11): silinder((GX, GY + 1.4, .3 * k), .012, 5.6, JR, rot=(0, math.pi / 2, 0), v=6)
        for k in range(20): silinder((GX - 2.8 + k * .295, GY + .7, 3.0), .012, 1.4, JR, rot=(math.pi / 2, 0, 0), v=6)
    # pagar (kedalaman 8)
    for k in range(-30, 40):
        kotak((k * 1.4, 8, .6), (1.3, .12, 1.2), PAGAR); silinder((k * 1.4 + .65, 8, .7), .06, 1.4, KAYU)
    # gedung dealer 3D (kedalaman 16)
    GXD = X(1950); GYD = 16
    kotak((GXD, GYD, 3.5), (11, 5, 7), DINDING); kotak((GXD, GYD, 7.2), (11.6, 5.6, .4), ABU)
    kotak((GXD, GYD - 2.55, 6.2), (11, .12, 1.4), MERAH); teks('DAIHATSU', (GXD, GYD - 2.65, 6.2), 1.0, PUTIHT)
    for k in range(4): kotak((GXD - 4 + k * 2.65, GYD - 2.55, 2.6), (2.2, .1, 3.6), KACA)
    for k in range(3):
        silinder((GXD - 7 - k * 1.3, GYD - 3, 2.6), .05, 5.2, ABU); kotak((GXD - 6.8 - k * 1.3, GYD - 3, 4.1), (.42, .04, 2.0), MERAH)
    # pohon berlapis (kedalaman 20-30)
    rnd = random.Random(3)
    DAUN = [mat(f'daun{i}', c, .8) for i, c in enumerate(((.03, .22, .05), (.05, .3, .07), (.07, .36, .1)))]
    for k in range(-26, 30):
        x = k * 2.2 + rnd.uniform(-.6, .6); y = 22 + rnd.uniform(0, 8)
        if abs(x - GXD) < 7 and y < 24: continue
        silinder((x, y, 1.3), .22, 2.6, KAYU); bola((x, y, 3.6 + rnd.uniform(0, .8)), 1.7 + rnd.uniform(0, .7), DAUN[k % 3], 14)
    matahari(2.2, (math.radians(48), math.radians(-18), math.radians(-35)))
    U.kamera(sc)
    U.render(sc, os.path.join(ROOT, 'plate3d', 'lapangan_gawang.png' if gawang else 'lapangan.png'), SAMPEL)

# ============================================================ STADION
def stadion():
    dunia_warna((.01, .02, .08), 1.0)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 20, 0)); g = bpy.context.object; g.scale = (200, 140, 1)
    g.data.materials.append(rumput_garis((.03, .22, .05), (.05, .32, .07), .12))
    TRIB = mat('tribun', (.08, .12, .3), .6)
    rnd = random.Random(5)
    WARNA = [mat(f'penonton{i}', c, .6, emis=c, kuat=.25) for i, c in enumerate(((1, 1, 1), (.95, .75, .15), (.85, .1, .1), (.4, .6, 1), (.95, .4, .6)))]
    for row in range(8):                                                                    # tribun bertingkat + penonton
        y = 12 + row * 1.6; z = 1.2 + row * 1.1
        kotak((0, y, z - .5), (200, 1.6, 1.0), TRIB)
        for i in range(-70, 71):
            bola((i * .7 + (row % 2) * .35, y - .3, z + .35), .26, WARNA[rnd.randint(0, 4)], 6)
    bidang((0, 10.9, .7), 60, 1.0, mat_gambar('iklan', tex('iklan_stadion.png'), 1.5))
    for lx in (X(-700), X(300), X(1700), X(2700)):                                          # menara lampu
        silinder((lx, 26, 9), .3, 18, mat(f'tiang{lx}', (.4, .42, .48), .5))
        kotak((lx, 26, 18.5), (4, .6, 1.6), mat(f'lampu{lx}', (1, 1, .9), emis=(1, 1, .9), kuat=18))
        lampu_sorot((lx, 24, 18), (lx * .4, 0, 0), 9000, 45, (1, .98, .9))
    lampu_area((0, 0, 20), 40, 9000, (.75, .85, 1))
    U.kamera(sc)
    U.render(sc, os.path.join(ROOT, 'plate3d', 'stadion.png'), SAMPEL)

if NAMA == 'showroom': showroom()
elif NAMA == 'lapangan': lapangan(False)
elif NAMA == 'lapangan_gawang': lapangan(True)
elif NAMA == 'stadion': stadion()
print('selesai', NAMA)
