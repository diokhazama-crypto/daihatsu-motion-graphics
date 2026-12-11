"""Bangun & render latar 3D (plate) yang sejajar dengan dunia 2D video.
<venv-blender>/bin/python tes3d/plate3d_bangun.py <showroom|lapangan|lapangan_gawang|stadion|kampung|kampung_sore> [sampel]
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
DIO = NAMA == 'showroom_dio'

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
    if DIO:       # Dio series: poster lightbox timbul (bingkai aluminium tebal, bayangan ke dinding)
        BINGKAI = mat('bingkai', (.78, .8, .84), .25, metal=.8)
        for xd, w, nm in ((970, 4.2, 'poster_promo_dio.png'), (1450, 4.0, 'poster_sales_dio.png')):
            zc = 6.95                       # di bawah pita merah DAIHATSU
            kotak((X(xd), DW - .3, zc), (w + .36, .4, 4.7 + .36), BINGKAI)
            bidang((X(xd), DW - .52, zc), w, 4.7, mat_gambar(nm, tex(nm), .18))
    else:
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
    U.render(sc, os.path.join(ROOT, 'plate3d', 'showroom_dio.png' if DIO else 'showroom.png'), SAMPEL)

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

# ============================================================ KAMPUNG PAK RAHMAT (toko sembako + rumah Bu Julit + jalan)
def L(h):
    """warna hex sRGB -> linear (untuk material Blender)."""
    h = h.lstrip('#'); return tuple((int(h[i:i + 2], 16) / 255.0) ** 2.2 for i in (0, 2, 4))

def prisma(pts, y0, y1, m):
    """penampang poligon (x, z) diekstrusi sepanjang kedalaman y0..y1 (atap pelana dsb)."""
    n = len(pts)
    v = [(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts]
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new('prisma'); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new('prisma', me); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o

def genteng_3d(x0, x1, z0, apex_x, z1, y0, y1, m, m2):
    """atap pelana menghadap kamera + garis-garis genteng."""
    prisma([(x0, z0), (x1, z0), (apex_x, z1)], y0, y1, m)
    for k in range(1, 9):                                                       # baris genteng (lekuk)
        u = k / 9.0
        for sisi in (-1, 1):
            xa = x0 if sisi < 0 else x1
            xs, zs = xa + (apex_x - xa) * u, z0 + (z1 - z0) * u
            kotak(((xs + xa) / 2 if False else xs, y0 - .03, zs), (.08, .06, .08), m2)
    for k in range(14):                                                         # lis depan
        u = k / 13.0
        kotak((x0 + (apex_x - x0) * u, y0 - .05, z0 + (z1 - z0) * u), (.95 * (apex_x - x0) / 13, .1, .16), m2)
        kotak((x1 + (apex_x - x1) * u, y0 - .05, z0 + (z1 - z0) * u), (.95 * (x1 - apex_x) / 13, .1, .16), m2)

def tiang_listrik_3d(x, y, M):
    silinder((x, y, 6.2), .16, 12.4, M, v=12)
    kotak((x, y, 11.6), (2.4, .14, .14), M)
    for dx in (-1.0, 0, 1.0): silinder((x + dx, y, 11.78), .05, .22, mat('isolator', (.9, .9, .85), .3), v=8)
    return [(x + dx, y, 11.85) for dx in (-1.0, 0, 1.0)]

def kabel(a, b, m, kendur=.9, n=10):
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        p0 = [a[i] + (b[i] - a[i]) * u0 for i in range(3)]; p1 = [a[i] + (b[i] - a[i]) * u1 for i in range(3)]
        p0[2] -= kendur * 4 * u0 * (1 - u0); p1[2] -= kendur * 4 * u1 * (1 - u1)
        d = math.dist(p0, p1); mid = [(p0[i] + p1[i]) / 2 for i in range(3)]
        ang_y = math.atan2(p1[2] - p0[2], p1[0] - p0[0])
        silinder(tuple(mid), .025, d, m, rot=(0, math.pi / 2 - ang_y, math.atan2(p1[1] - p0[1], p1[0] - p0[0])), v=6)

def pohon_3d(x, y, s, KAYU, DAUN, rnd):
    silinder((x, y, 1.6 * s), .3 * s, 3.2 * s, KAYU, v=12)
    for k in range(5):
        bola((x + rnd.uniform(-1.1, 1.1) * s, y + rnd.uniform(-.6, .6) * s, (4.2 + rnd.uniform(-.4, 1.4)) * s), (1.5 + rnd.uniform(0, .6)) * s, DAUN[k % len(DAUN)], 14)

def kampung(waktu='siang'):
    sore = waktu == 'sore'
    dunia_langit(.06 if sore else .065, 9 if sore else 40)
    rnd = random.Random(7)
    KREM = mat('krem', L('#F3E5C8'), .7); KREM2 = mat('krem2', L('#E9DABA'), .7); MERAH = mat('merah', L('#D8312B'), .45)
    KUNING = mat('kuning', L('#FFE14D'), .4, emis=L('#FFE14D'), kuat=.25); PUTIH = mat('putih', (.92, .92, .92), .5)
    BIRU = mat('biru_kanopi', L('#5C88B5'), .5); SENG = mat('seng', L('#B9C0C8'), .35, metal=.6); ABU = mat('abu', L('#8D8F93'), .5, metal=.3)
    BATA = mat('bata', L('#C0703A'), .85); BATA2 = mat('bata2', L('#A85E2E'), .85); COKLAT = mat('interior', L('#7A4E2E'), .8)
    KAYU = mat('kayu', L('#A8763E'), .6); KAYU2 = mat('kayu2', L('#8A5A30'), .7); KACA = mat('kaca', (.35, .5, .55), .08, metal=.2, alpha=.55)
    HIJAU = mat('hijau_julit', L('#BFE3B4'), .75); GENTENG = mat('genteng', L('#B5532A'), .7); GENTENG2 = mat('genteng2', L('#8E3D1E'), .7)
    BIRU_RUMAH = mat('biru_rumah', L('#7EC8E3'), .75); KACA_GELAP = mat('kaca_gelap', L('#3C5468'), .08, metal=.3)
    GORDEN = mat('gorden', L('#F28AA8'), .8); BESI = mat('besi', L('#2B2B30'), .4, metal=.5); TOREN = mat('toren', L('#F07D2B'), .35)
    TROTOAR = lantai_keramik(L('#8E887B'), L('#827C70'), 1.2, .9); ASPAL = mat('aspal', L('#4E5157'), .9); BETON = mat('beton', L('#9A9DA3'), .8)
    RUMPUT = rumput_garis((.04, .2, .04), (.06, .28, .05), .08); TANAH = mat('tanah', L('#B8A88C'), .9)
    DAUN = [mat(f'daun{i}', c, .8) for i, c in enumerate(((.03, .2, .04), (.05, .28, .06), (.08, .34, .08)))]
    LAMPU = mat('lampu_tl', (1, 1, 1), .2, emis=(1, .97, .9), kuat=6)
    PRODUK = [mat(f'produk{i}', L(h), .45) for i, h in enumerate(('#E5473B', '#2E86DE', '#F2C230', '#2EAD6B', '#F07D2B', '#FFFFFF', '#8E44AD', '#E84393', '#1E1E1E'))]
    # ---- tanah: trotoar, kanstin, jalan aspal + marka, rumput depan
    kotak((0, .7, -.05), (200, 3.0, .1), TROTOAR)                                  # trotoar y -0.8..2.2
    kotak((0, -.95, -.12), (200, .35, .3), BETON)                                  # kanstin
    kotak((0, -5.5, -.2), (200, 9.0, .1), ASPAL)
    for k in range(-30, 30): kotak((k * 2.4, -5.4, -.14), (1.3, .14, .02), PUTIH)  # marka putus-putus
    kotak((0, -10.35, -.12), (200, .7, .3), BETON)                                 # kanstin seberang
    kotak((0, -10.9, -.35), (200, .5, .5), mat('selokan', L('#3E4B45'), .3))       # selokan
    kotak((0, -15, -.05), (200, 8.0, .1), lantai_keramik(L('#8F897D'), L('#857F73'), 1.0, .85))   # trotoar seberang (latar depan)
    for k in range(-9, 10):                                                         # pot & semak latar depan (pinggir saja)
        x = k * 2.6 + rnd.uniform(-.5, .5)
        if abs(x - 2.5) < 7: continue
        silinder((x, -12.2, .3), .35, .6, mat(f'pot{k}', L(rnd.choice(['#B5532A', '#2E4A66', '#E8E2D4'])), .7), v=16)
        bola((x, -12.2, .85), .55, DAUN[k % 3], 12, (1, 1, .8))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 40, 0)); g = bpy.context.object; g.scale = (300, 70, 1); g.data.materials.append(TANAH)
    # ---- TOKO SEMBAKO RAHMAT (X dunia 620..1720)
    xa, xb = X(620), X(1720); xm = (xa + xb) / 2; F = 2.2; DL = 7.0                 # fasad di kedalaman 2.2, dalam 7 m
    kotak((xm, F + .2, 0.12), (xb - xa + .6, .9, .24), mat('teras', L('#9C9384'), .8))  # teras/undakan
    kotak((xm, F + DL / 2, 9.0), (xb - xa, DL, 3.2), KREM)                         # dinding atas
    for x in (xa + .3, xb - .3):                                                    # pilar + bata
        kotak((x, F + .1, 3.7), (.6, .6, 7.4), KREM2)
        for r in range(9):
            for k in range(2):
                kotak((x - .15 + k * .3 + (.15 if r % 2 else 0) * (1 if k == 0 else -1), F - .22, .1 + r * .21), (.27, .06, .18), BATA if (r + k) % 3 else BATA2)
    kotak((xm, F + DL, 3.7), (xb - xa, .2, 7.4), COKLAT)                           # dinding belakang interior
    kotak((xm, F + DL / 2, .05), (xb - xa, DL, .1), mat('lantai_toko', L('#9A8D74'), .8))
    kotak((xa + .6, F + DL / 2, 3.7), (.2, DL, 7.4), COKLAT); kotak((xb - .6, F + DL / 2, 3.7), (.2, DL, 7.4), COKLAT)
    kotak((xm, F + DL / 2, 7.35), (xb - xa, DL, .1), mat('plafon', L('#EDE3CC'), .8))
    for k in range(10):                                                             # roster ventilasi
        x = xa + .55 + k * (xb - xa - 1.1) / 9
        kotak((x, F - .02, 10.05), (.62, .1, .62), KREM2); kotak((x, F - .06, 10.05), (.36, .1, .36), COKLAT)
    kotak((xm, F - .25, 8.7), (xb - xa - .6, .25, 1.7), MERAH)                     # papan nama
    kotak((xm, F - .4, 8.7), (xb - xa - .9, .05, 1.45), mat('bingkai_papan', L('#E8605A'), .4))
    teks('TOKO SEMBAKO RAHMAT', (xm, F - .47, 9.0), .78, KUNING, extrude=.05)
    teks('Sedia: Beras - Minyak - Gula - Telur - Gas LPG', (xm, F - .47, 8.35), .3, PUTIH, extrude=.02)
    for x in (xa + .55, xb - .55): bola((x, F - .45, 9.35), .09, ABU, 10)
    # kanopi biru miring + talang + pipa
    prisma([(xa - .5, 7.75), (xb + .5, 7.75), (xb + .5, 7.6), (xa - .5, 7.6)], F - .2, F, BIRU)
    kanopi = prisma([(-.5, 0), (.5, 0), (.5, .12), (-.5, .12)], 0, 1, BIRU); kanopi.scale = (xb - xa + 1.0, 1.6, 1); kanopi.location = (xm, F - 1.6, 6.95)
    kanopi.rotation_euler = (math.radians(-28), 0, 0)
    for k in range(16):
        x = xa - .4 + k * (xb - xa + .8) / 15
        kotak((x, F - .8, 7.35), (.05, 1.5, .03), mat('lekuk', L('#4C78A5'), .5), rot=(math.radians(-28), 0, 0))
    silinder((xm, F - 1.65, 6.9), .1, xb - xa + 1.2, ABU, rot=(0, math.pi / 2, 0), v=12)   # talang
    silinder((xa - .5, F - 1.6, 3.45), .07, 6.9, ABU, v=10)
    # rolling door tergulung
    silinder((xm, F + .25, 7.0), .35, xb - xa - 1.2, SENG, rot=(0, math.pi / 2, 0), v=24)
    # lampu TL
    silinder((xm, F + 2.5, 7.2), .07, 3.0, LAMPU, rot=(0, math.pi / 2, 0), v=10)
    lampu_area((xm, F + 2.5, 7.1), 3.0, 450, (1, .96, .85), rot=(0, 0, 0))
    # rak 3 tingkat + produk
    for z in (3.0, 4.1, 5.2):
        kotak((xm - 1.3, F + DL - .5, z), (7.6, .9, .12), KAYU)
        x = xm - 5.0
        while x < xm + 2.4:
            jenis = rnd.random(); m = PRODUK[rnd.randint(0, 8)]
            if jenis < .4:
                w, h = rnd.uniform(.3, .5), rnd.uniform(.4, .7); kotak((x + w / 2, F + DL - .55, z + .06 + h / 2), (w, .4, h), m); x += w + .05
            elif jenis < .75:
                h = rnd.uniform(.5, .8); silinder((x + .14, F + DL - .55, z + .06 + h / 2), .13, h, m, v=12)
                silinder((x + .14, F + DL - .55, z + .06 + h + .05), .06, .1, PUTIH, v=8); x += .32
            else:
                w = rnd.uniform(.5, .8); bola((x + w / 2, F + DL - .55, z + .25), w / 2, m, 12, (1, .7, .55)); x += w + .05
    for k in range(4):                                                              # kresek & renteng sachet
        bola((xa + 1.4 + k * .4, F + 1.2, 6.5), .2, PRODUK[[0, 8, 5, 1][k]], 10, (1, .8, 1.3))
    for k in range(3):
        for j in range(5): kotak((xm + 2.4 + k * .3, F + 1.2, 6.6 - j * .3), (.22, .03, .27), PRODUK[(k * 5 + j) % 9])
    # karung beras & galon di lantai
    for k in range(3): bola((xa + 1.6 + k * .9, F + 3.0, .5), .5, mat(f'karung{k}', L('#C9BFA8'), .9), 12, (1, .8, 1.1))
    for k in range(2): silinder((xb - 3.1 + k * .55, F + 2.5, .55), .25, 1.0, mat('galon', (.5, .75, .95), .05, transmisi=.7), v=16)
    # kulkas
    kotak((xb - 1.7, F + 3.2, 2.35), (1.5, 1.2, 4.7), PUTIH); kotak((xb - 1.7, F + 2.58, 2.6), (1.3, .05, 3.6), KACA)
    for j in range(4):
        for i in range(4): silinder((xb - 2.2 + i * .33, F + 2.9, 1.2 + j * .9), .11, .6, PRODUK[(i + j) % 9], v=10)
    kotak((xb - 1.7, F + 2.6, 4.45), (1.5, .08, .4), MERAH)
    # etalase kaca + meja kasir
    kotak((xm - .3, F + 1.0, 1.4), (6.0, 1.2, 2.6), KACA)
    kotak((xm - .3, F + 1.0, 2.8), (6.2, 1.4, .18), KAYU)
    for k in range(12): kotak((xm - 3.0 + k * .5, F + 1.1, .9 + (k % 3) * .55), (.35, .5, .35), PRODUK[k % 9])
    kotak((xm + 2.0, F + .9, 3.05), (.6, .35, .3), mat('kalkulator', L('#3A3A44'), .4))
    kotak((xa + 1.8, F + .8, 3.2), (.8, .6, .6), mat('timbangan', L('#2E86DE'), .4))
    # papan BUKA + rak telur di teras
    kotak((xb + .1, F - .3, 5.9), (.8, .06, .36), mat('buka', L('#2EAD6B'), .4)); teks('BUKA', (xb + .1, F - .35, 5.9), .2, PUTIH, extrude=.01)
    # ---- RUMAH BU JULIT (X dunia 1850..2710), hijau, atap genteng, pagar besi, toren oranye
    ra, rb = X(1850), X(2710); rm = (ra + rb) / 2; FJ = 2.6; DJ = 8.0
    kotak((rm, FJ + DJ / 2, 3.45), (rb - ra, DJ, 6.9), HIJAU)
    genteng_3d(ra - .4, rb + .4, 6.9, X(2280), 9.2, FJ - .4, FJ + DJ + .4, GENTENG, GENTENG2)
    kotak((rm, FJ - .1, .35), (rb - ra + .2, .3, .7), mat('plin', L('#9DBF94'), .7))
    for wx in (ra + 1.6, rb - 1.6):                                                 # jendela + gorden pink
        kotak((wx, FJ - .05, 3.6), (2.2, .2, 2.0), KAYU2); kotak((wx, FJ - .12, 3.6), (1.9, .1, 1.7), KACA_GELAP)
        for sx in (-1, 1): kotak((wx + sx * .62, FJ - .2, 3.65), (.6, .06, 1.6), GORDEN)
        kotak((wx, FJ - .25, 2.55), (2.4, .4, .12), KAYU2)
        for k in range(3): bola((wx - .7 + k * .7, FJ - .5, 2.8), .32, DAUN[k % 3], 10)
        for k in range(3): bola((wx - .7 + k * .7, FJ - .62, 3.05), .09, mat('bunga', L('#E5473B'), .5), 8)
    kotak((rm, FJ - .05, 2.0), (1.5, .2, 4.0), KAYU2); kotak((rm, FJ - .12, 2.05), (1.2, .1, 3.7), mat('pintu', L('#A0522D'), .6))
    bola((rm + .4, FJ - .22, 1.9), .07, mat('gagang', L('#F2C230'), .3, metal=.8), 8)
    kotak((rm, FJ - .2, 4.4), (.7, .05, .3), PUTIH); teks('No. 12', (rm, FJ - .24, 4.4), .18, mat('nomor', L('#3A3A44'), .4), extrude=.01)
    for k in range(int((rb - ra) / .22)):                                           # pagar besi
        x = ra + .2 + k * .22
        if abs(x - rm) < .9: continue
        silinder((x, .9, 1.0), .03, 2.0, BESI, v=6)
    for z in (.3, 1.2, 1.95): kotak((rm, .9, z), (rb - ra - .2, .05, .06), BESI)
    for x in (ra + .1, rb - .1): kotak((x, .9, 1.1), (.25, .25, 2.2), mat('tiang_pagar', L('#E8E2D4'), .7))
    # toren oranye + parabola di atap
    silinder((X(2550), FJ + 4, 9.2), .1, 1.2, ABU, v=8); silinder((X(2550), FJ + 4, 10.4), .55, 1.3, TOREN, v=24)
    for k in range(3): silinder((X(2550), FJ + 4, 9.95 + k * .3), .56, .04, mat('garis_toren', L('#C9621E'), .4), v=24)
    bpy.ops.mesh.primitive_uv_sphere_add(location=(X(2000), FJ + 3, 8.6), radius=.6, segments=20, ring_count=10)
    o = bpy.context.object; o.scale = (1, .35, 1); o.rotation_euler = (math.radians(25), 0, math.radians(-20)); o.data.materials.append(mat('parabola', L('#C9CED4'), .3, metal=.4))
    # ---- RUMAH KIRI (biru muda) X dunia -560..580
    la, lb = X(-560), X(580); lm = (la + lb) / 2; FL = 3.0
    kotak((lm, FL + 4, 2.85), (lb - la, 8, 5.7), BIRU_RUMAH)
    genteng_3d(la - .4, lb + .4, 5.7, X(30), 9.1, FL - .4, FL + 8.4, GENTENG, GENTENG2)
    for wx in (la + 2.5, lb - 2.5):
        kotak((wx, FL - .05, 3.2), (2.2, .2, 2.0), KAYU2); kotak((wx, FL - .12, 3.2), (1.9, .1, 1.7), KACA_GELAP)
    kotak((lm, FL - .05, 1.8), (1.4, .2, 3.6), KAYU2)
    # ---- rumah & pohon jauh, tiang listrik + kabel
    for k in range(-6, 8):
        x = k * 6.5 + rnd.uniform(-1, 1); y = 18 + rnd.uniform(0, 6); h = rnd.uniform(4, 7)
        if -13 < x < 18 and y < 20: continue
        kotak((x, y, h / 2), (5.5, 5, h), mat(f'rumah_jauh{k}', L(rnd.choice(['#F3E5C8', '#E8D9F0', '#FFE0B3', '#CDE8F6', '#F6D5D5'])), .8))
        genteng_3d(x - 3, x + 3, h, x, h + 2.2, y - 2.7, y + 2.7, GENTENG, GENTENG2)
    for k in range(-8, 10):
        pohon_3d(k * 5.2 + rnd.uniform(-1.5, 1.5), 28 + rnd.uniform(0, 8), rnd.uniform(1.0, 1.5), KAYU2, DAUN, rnd)
    pohon_3d(X(3000) + .5, 3.5, 1.2, KAYU2, DAUN, rnd); pohon_3d(X(-700), 4.0, 1.25, KAYU2, DAUN, rnd)
    TIANG = mat('tiang', L('#9AA1A9'), .6); KB = mat('kabel', (.03, .03, .03), .5)
    p1 = tiang_listrik_3d(X(540), -.6, TIANG); p2 = tiang_listrik_3d(X(2780), -.6, TIANG)
    p0 = [(x - 22, y, z) for x, y, z in p1]; p3 = [(x + 22, y, z) for x, y, z in p2]
    for a, b in zip(p0, p1): kabel(a, b, KB, 1.0)
    for a, b in zip(p1, p2): kabel(a, b, KB, 1.1)
    for a, b in zip(p2, p3): kabel(a, b, KB, 1.0)
    kabel((X(540) + 1.0, -.6, 11.85), (xa + 1.0, F, 9.6), KB, .3)                # kabel ke toko
    # ---- cahaya
    if sore:
        matahari(2.2, (math.radians(76), math.radians(-12), math.radians(-60)), 3).data.color = (1, .62, .35)
    else:
        matahari(1.15, (math.radians(46), math.radians(-16), math.radians(-38)))
    U.kamera(sc)
    U.render(sc, os.path.join(ROOT, 'plate3d', 'kampung_sore.png' if sore else 'kampung.png'), SAMPEL)

if NAMA in ('showroom', 'showroom_dio'): showroom()
elif NAMA == 'lapangan': lapangan(False)
elif NAMA == 'lapangan_gawang': lapangan(True)
elif NAMA == 'stadion': stadion()
elif NAMA == 'kampung': kampung('siang')
elif NAMA == 'kampung_sore': kampung('sore')
print('selesai', NAMA)
