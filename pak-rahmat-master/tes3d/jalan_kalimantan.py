"""JALAN TANJAKAN GUNUNG KALIMANTAN (plate samping, gaya DIO SERIES / dunia x2).
Jalan aspal 2 lajur menanjak (kemiringan G), bahu tanah merah laterit, guardrail, lembah hutan hujan tropis,
punggung gunung berlapis kabut + jalan berkelok di lereng jauh.
<venv-blender>/bin/python tes3d/jalan_kalimantan.py [kal_jalan|kal_jalan_sore] [sampel]   (PRATINJAU=1 cek cepat)
Satuan: 1 unit = 1 m dunia x2 (= 100 px plate; mobil/tokoh s .816/.72). Bidang tokoh y=0 = tengah lajur dekat.
Kaki tokoh/roda di layar: Y = 1430 - G*(X-1000)  (lihat aset_efek.kal_y). Mobil miring atan(G) naik ke kanan."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
sys.argv = [sys.argv[0], 'tidak_ada']
import bpy, bmesh
import util3d as U
import plate3d_bangun as PB
from util3d import mat

NAMA = ARG[0] if ARG else 'kal_jalan'; SAMPEL = int(ARG[1]) if len(ARG) > 1 else 24
OUT = os.path.join(os.path.dirname(HERE), 'plate3d')
L = PB.L
G = 0.09                                   # kemiringan jalan (9 %)
A = math.atan(G)
def zr(x): return G * x                    # tinggi permukaan jalan

_C = {}
def _mesh(kind, v=16):
    if (kind, v) in _C: return _C[(kind, v)]
    me = bpy.data.meshes.new(kind); bm = bmesh.new()
    if kind == 'kubus': bmesh.ops.create_cube(bm, size=1.0)
    elif kind == 'silinder': bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=1, radius2=1, depth=1)
    elif kind == 'kerucut': bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=1, radius2=.55, depth=1)
    else: bmesh.ops.create_uvsphere(bm, u_segments=v, v_segments=max(v // 2, 4), radius=1)
    bm.to_mesh(me); bm.free(); me.materials.append(None)
    if kind != 'kubus':
        for p in me.polygons: p.use_smooth = True
    _C[(kind, v)] = me; return me
def _obj(me, loc, sc_, rot, m):
    o = bpy.data.objects.new('o', me); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = sc_; o.rotation_euler = rot
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m; return o
def kotak(loc, size, m, rot=(0, 0, 0)): return _obj(_mesh('kubus'), loc, size, rot, m)
def silinder(loc, r, d, m, rot=(0, 0, 0), v=16): return _obj(_mesh('silinder', v), loc, (r, r, d), rot, m)
def kerucut(loc, r, d, m, rot=(0, 0, 0), v=12): return _obj(_mesh('kerucut', v), loc, (r, r, d), rot, m)
def bola(loc, r, m, seg=14, sk=(1, 1, 1), rot=(0, 0, 0)): return _obj(_mesh('bola', seg), loc, (r * sk[0], r * sk[1], r * sk[2]), rot, m)
for _m in (U, PB): _m.kotak, _m.silinder, _m.bola = kotak, silinder, (lambda loc, r, m, seg=24, skala=(1, 1, 1): bola(loc, r, m, seg, skala))

def mat_noise(nama, c1, c2, skala=.5, rough=.85, detail=6, benjol=0.0):
    m = bpy.data.materials.new(nama); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = skala; n.inputs['Detail'].default_value = detail
    geo = nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(geo.outputs['Position'], n.inputs['Vector'])   # skala per unit dunia
    if benjol:
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = benjol
        nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; return m

def mat_kabut(nama, kuat=.5, warna=(.86, .9, .94)):
    """bidang kabut: alfa memudar ke tepi (pita mendatar)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sub = nt.nodes.new('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'
    sub.inputs[1].default_value = (.5, .5, .5); mul = nt.nodes.new('ShaderNodeVectorMath'); mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = (1.1, 2.6, 1.0); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'QUADRATIC_SPHERE'
    mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; mt.inputs[1].default_value = kuat
    nt.links.new(tc.outputs['Generated'], sub.inputs[0]); nt.links.new(sub.outputs[0], mul.inputs[0])
    nt.links.new(mul.outputs[0], gr.inputs['Vector']); nt.links.new(gr.outputs['Fac'], mt.inputs[0]); nt.links.new(mt.outputs[0], b.inputs['Alpha'])
    b.inputs['Base Color'].default_value = (*warna, 1); b.inputs['Roughness'].default_value = 1
    try: m.blend_method = 'HASHED'
    except Exception: pass
    return m

def hutan_lereng(o, jumlah, ukuran, i):
    """lereng gunung ditumbuhi ribuan tajuk pohon (instance) -> tekstur hutan hujan sungguhan dari jauh."""
    me = bpy.data.meshes.new('tajuk_jauh'); bm = bmesh.new(); rr = random.Random(5 + i)
    for k in range(4):
        res = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        cx, cy, cz = rr.uniform(-.5, .5), rr.uniform(-.5, .5), rr.uniform(0, .4)
        for v in res['verts']:
            n = v.co.normalized(); j = rr.uniform(.45, .62)
            v.co.x, v.co.y, v.co.z = cx + n.x * j, cy + n.y * j, cz + n.z * j * .7
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    m = bpy.data.materials.new('tajuk_jauh'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    oi = nt.nodes.new('ShaderNodeObjectInfo'); r = nt.nodes.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
    el[0].color = (*L(('#163A15', '#2A4F33')[i]), 1); el[1].color = (*L(('#4F8030', '#5E8462')[i]), 1)
    nt.links.new(oi.outputs['Random'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .9; me.materials.append(m)
    inst = bpy.data.objects.new('tajuk_jauh', me); bpy.context.collection.objects.link(inst); inst.location = (0, -900, -900); inst.hide_render = True
    o.modifiers.new('hutan', 'PARTICLE_SYSTEM'); ps = o.particle_systems[-1].settings
    ps.type = 'HAIR'; ps.count = jumlah; ps.hair_length = 1.0; ps.emit_from = 'FACE'; ps.distribution = 'RAND'; ps.use_advanced_hair = True
    ps.render_type = 'OBJECT'; ps.instance_object = inst; ps.particle_size = ukuran; ps.size_random = .5
    ps.use_rotations = True; ps.rotation_mode = 'GLOB_Z'; ps.phase_factor_random = 2.0; o.show_instancer_for_render = True

def mat_hutan_jauh(nama, c1, c2, skala, benjol):
    """lereng gunung berhutan: sel Voronoi = tajuk-tajuk pohon (benjolan + warna acak), bukan permukaan licin."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = skala
    vo2 = nt.nodes.new('ShaderNodeTexVoronoi'); vo2.inputs['Scale'].default_value = skala * 3.1
    nt.links.new(geo.outputs['Position'], vo.inputs['Vector']); nt.links.new(geo.outputs['Position'], vo2.inputs['Vector'])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'ADD'
    nt.links.new(vo.outputs['Distance'], ad.inputs[0]); nt.links.new(vo2.outputs['Distance'], ad.inputs[1])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = benjol; bp.invert = True
    nt.links.new(ad.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = .6
    nt.links.new(vo.outputs['Color'], mx.inputs[0]); nt.links.new(vo2.outputs['Distance'], mx.inputs[2])
    nt.links.new(mx.outputs[0], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .95; return m

def medan(nama, x0, x1, y0, y1, nx, ny, h, m, rnd, dasar=-40.0, puncak=None):
    """punggung gunung (heightfield): naik dari tepi depan, puncak bergelombang + benjolan kanopi."""
    me = bpy.data.meshes.new(nama); bm = bmesh.new()
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    def hz(x, y):
        u = (y - y0) / (y1 - y0)
        ridge = h * (.58 + .26 * math.sin(x / (h * 1.3) + ph[0]) + .14 * abs(math.sin(x / (h * .55) + ph[1])) + .05 * math.sin(x / (h * .19) + ph[2]))
        prof = math.sin(min(1, u * 1.25) * math.pi / 2) ** 1.4
        kan = .006 * h * (math.sin(x * .31 + ph[3]) * math.sin(y * .37 + ph[4]) + math.sin(x * .73 + y * .51 + ph[5]))
        return dasar + ridge * prof + kan
    vs = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, 0)) for i in range(nx + 1)] for j in range(ny + 1)]
    for row in vs:
        for v in row: v.co.z = hz(v.co.x, v.co.y)
    for j in range(ny):
        for i in range(nx): bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m); o = bpy.data.objects.new(nama, me); bpy.context.collection.objects.link(o)
    return hz

TAJUK = []                                 # (pusat, jari-jari, sk_z) semua tajuk -> satu mesh + partikel daun
def pohon_hutan(x, y, z, tinggi, rnd, DAUN, BATANG):
    """pohon hutan hujan: batang + dahan, tajuk = gumpalan tak beraturan yang nanti ditutup ribuan ranting daun."""
    silinder((x, y, z + tinggi * .4), tinggi * .012 + .16, tinggi * .8, BATANG, v=10)
    lebar = tinggi * rnd.uniform(.2, .3); zt = z + tinggi * .8
    for k in range(3):                                                                   # dahan
        a = rnd.uniform(0, 6.28); d = lebar * .7
        silinder((x + math.cos(a) * d / 2, y + math.sin(a) * d / 2 * .5, zt - .4), .1 + tinggi * .004, d * 1.15, BATANG,
                 (0, math.radians(60) * (1 if math.cos(a) > 0 else -1), 0), 6)
    for k in range(rnd.randint(7, 12)):
        TAJUK.append(((x + rnd.uniform(-1, 1) * lebar * .85, y + rnd.uniform(-.6, .6) * lebar, zt + tinggi * rnd.uniform(-.04, .16)),
                      lebar * rnd.uniform(.32, .55), rnd.uniform(.55, .8)))

def bangun_tajuk(rnd, DAUN_DALAM, jumlah=520000):
    """semua tajuk -> mesh icosphere bergelombang + partikel 'ranting daun' (instance) supaya rimbun seperti asli."""
    from mathutils import Matrix
    me = bpy.data.meshes.new('tajuk'); bm = bmesh.new()
    for (cx, cy, cz), r, kz in TAJUK:
        res = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        for v in res['verts']:
            n = v.co.normalized(); j = r * (1 + rnd.uniform(-.18, .18))
            v.co.x, v.co.y, v.co.z = cx + n.x * j, cy + n.y * j, cz + n.z * j * kz
    bm.to_mesh(me); bm.free(); me.materials.append(DAUN_DALAM)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('tajuk', me); bpy.context.collection.objects.link(o)
    # ranting daun: 7 helai daun lonjong menyebar
    lm = bpy.data.meshes.new('ranting'); bm = bmesh.new()
    for k in range(7):
        a = k / 7 * 6.283
        res = bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=5, radius=1.0)
        M = (Matrix.Translation((math.cos(a) * .28, math.sin(a) * .28, .05 * (k % 3))) @ Matrix.Rotation(a, 4, 'Z')
             @ Matrix.Rotation(.35, 4, 'Y') @ Matrix.Diagonal((.34, .12, .025, 1)))
        bmesh.ops.transform(bm, matrix=M, verts=res['verts'])
    bm.to_mesh(lm); bm.free()
    for p in lm.polygons: p.use_smooth = True
    lm.materials.append(mat_daun())
    leaf = bpy.data.objects.new('ranting', lm); bpy.context.collection.objects.link(leaf); leaf.location = (0, -500, -500); leaf.hide_render = True
    o.modifiers.new('daun', 'PARTICLE_SYSTEM'); ps = o.particle_systems[0].settings
    ps.type = 'HAIR'; ps.count = jumlah; ps.hair_length = 1.0; ps.emit_from = 'FACE'; ps.distribution = 'RAND'; ps.use_advanced_hair = True
    ps.render_type = 'OBJECT'; ps.instance_object = leaf; ps.particle_size = 2.4; ps.size_random = .4
    ps.use_rotations = True; ps.rotation_mode = 'NOR'; ps.rotation_factor_random = .55; ps.phase_factor_random = 2.0
    ps.use_rotation_instance = False; o.show_instancer_for_render = True

def mat_daun():
    """daun: warna acak per ranting (Object Info Random) + sedikit tembus cahaya."""
    m = bpy.data.materials.new('daun_ranting'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    oi = nt.nodes.new('ShaderNodeObjectInfo'); r = nt.nodes.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
    el[0].color = (*L('#1E4D16'), 1); el[1].color = (*L('#5E9632'), 1); el.new(.45).color = (*L('#2F6A1E'), 1); el.new(.8).color = (*L('#44812A'), 1)
    nt.links.new(oi.outputs['Random'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .55
    try: b.inputs['Subsurface Weight'].default_value = .08
    except Exception: pass
    return m

def mat_rumput_helai(akar, ujung):
    m = bpy.data.materials.new('helai'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    hi = nt.nodes.new('ShaderNodeHairInfo'); r = nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (*L(akar), 1); r.color_ramp.elements[1].color = (*L(ujung), 1)
    oi = nt.nodes.new('ShaderNodeHairInfo')
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = .75
    nt.links.new(hi.outputs['Intercept'], mx.inputs[0]); nt.links.new(oi.outputs['Random'], mx.inputs[2])
    rnd_ = nt.nodes.new('ShaderNodeMath'); rnd_.operation = 'MULTIPLY'; rnd_.inputs[1].default_value = .35
    nt.links.new(oi.outputs['Random'], rnd_.inputs[0]); nt.links.new(rnd_.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .6
    return m

def tanah_rumput(x0, x1, y0, y1, dz, M, M_helai, padat=60, panjang=.55, acak=.6):
    """bidang tanah mengikuti tanjakan (skala asli) + rumput helai sungguhan (partikel hair)."""
    me = bpy.data.meshes.new('tanah'); bm = bmesh.new(); nx = 40
    vs = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y, zr(x0 + (x1 - x0) * i / nx) + dz)) for i in range(nx + 1)] for y in (y0, y1)]
    for i in range(nx): bm.faces.new((vs[0][i], vs[0][i + 1], vs[1][i + 1], vs[1][i]))
    bm.to_mesh(me); bm.free(); me.materials.append(M); me.materials.append(M_helai)
    o = bpy.data.objects.new('tanah', me); bpy.context.collection.objects.link(o)
    luas = (x1 - x0) * abs(y1 - y0)
    o.modifiers.new('rumput', 'PARTICLE_SYSTEM'); ps = o.particle_systems[0].settings
    ps.type = 'HAIR'; ps.count = int(luas * padat / 12); ps.hair_length = panjang; ps.emit_from = 'FACE'; ps.distribution = 'RAND'
    ps.material = 2; ps.use_advanced_hair = True; ps.normal_factor = 1.0; ps.factor_random = .55; ps.brownian_factor = 0
    ps.length_random = acak; ps.child_type = 'INTERPOLATED'; ps.child_percent = 6; ps.rendered_child_count = 12; ps.child_radius = .35
    ps.child_length = 1.0; ps.child_length_threshold = .3; ps.clump_factor = .25; ps.roughness_endpoint = .12; ps.roughness_2 = .1
    ps.root_radius = 1.0; ps.tip_radius = 0.0; ps.radius_scale = .018; ps.display_step = 3; ps.render_step = 3
    ps.kink = 'NO'
    return o

def palem(x, y, z, tinggi, rnd, DAUN, BATANG):
    miring = rnd.uniform(-.12, .12)
    silinder((x + tinggi * miring / 2, y, z + tinggi / 2), .22, tinggi, BATANG, (0, miring, 0), 8)
    tx = x + tinggi * miring
    for k in range(9):
        a = k / 9 * 6.283 + rnd.uniform(-.2, .2)
        bola((tx + math.cos(a) * 1.9, y + math.sin(a) * 1.9, z + tinggi - .5), 2.3, DAUN[k % len(DAUN)], 10, (1, .22, .07), (0, .55, a))

def pisang(x, y, z, rnd, DAUN, BATANG):
    silinder((x, y, z + 1.6), .3, 3.2, BATANG, v=8)
    for k in range(6):
        a = k / 6 * 6.283 + rnd.uniform(-.3, .3)
        bola((x + math.cos(a) * 1.6, y + math.sin(a) * 1.6, z + 3.3), 2.0, DAUN[k % len(DAUN)], 10, (1, .38, .05), (0, .7, a))

def pakis(x, y, z, s, rnd, DAUN):
    for k in range(8):
        a = k / 8 * 6.283 + rnd.uniform(-.2, .2)
        bola((x + math.cos(a) * 1.1 * s, y + math.sin(a) * 1.1 * s, z + .7 * s), 1.3 * s, DAUN[k % len(DAUN)], 10, (1, .2, .06), (0, .9, a))

def ilalang(x, y, z, rnd, M):
    for k in range(9):
        kerucut((x + rnd.uniform(-.5, .5), y + rnd.uniform(-.3, .3), z + .35), .05, .7 + rnd.uniform(0, .5), M,
                (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0), 5)

def bangun(waktu='siang'):
    sc = U.kosongkan(); PB.sc = sc; _C.clear(); TAJUK.clear()
    sore = waktu == 'sore'
    PB.dunia_langit(.06 if sore else .075, 10 if sore else 38)
    if sore: PB.matahari(2.2, (math.radians(77), 0, math.radians(-58)), 3).data.color = (1, .66, .42)
    else: PB.matahari(1.1, (math.radians(42), math.radians(-12), math.radians(-38)))
    rnd = random.Random(23)
    ASPAL = mat_noise('aspal', L('#3E4146'), L('#4D5056'), 3.0, .9); PUTIH = mat('marka', (.85, .85, .83), .55)
    LATERIT = mat_noise('laterit', L('#7E3A1E'), L('#9A522E'), .8, .95, 6, .4); LATERIT2 = mat_noise('laterit2', L('#7A361A'), L('#97502A'), .6, .95, 6, .4)
    RUMPUT = mat_noise('rumput', L('#2A4C17'), L('#3F6420'), 1.6, .9, 8, .6); RUMPUT2 = mat_noise('rumput2', L('#244A18'), L('#3A6222'), .4, .9, 8, .6)
    BESI = mat('guardrail', L('#C5CBD2'), .3, metal=.8); TIANG = mat('tiang', L('#9AA1A9'), .4, metal=.6)
    MERAH = mat('merah', L('#D4262B'), .45); KUNING = mat('kuning', L('#F2C31A'), .45); HITAM = mat('hitam', L('#1B1C1F'), .5)
    BATANG = mat_noise('batang', L('#8F8A80'), L('#6B665D'), 2.0, .8); BATANG2 = mat('batang2', L('#6E5A44'), .85)
    DAUN = [mat(f'daun{i}', L(h), .8) for i, h in enumerate(('#1A4A1A', '#24601F', '#336F24', '#143F1B', '#407A26'))]
    DAUN_M = [mat(f'daunm{i}', L(h), .75) for i, h in enumerate(('#3C8A2A', '#5AA233', '#2F7424'))]
    ILALANG = mat('ilalang', L('#5E7A2C'), .85)

    # ---------------- jalan menanjak (lajur dekat y=0, garis tengah y=3.5, tepi jauh y=10.5)
    rotj = (0, -A, 0)
    kotak((0, 3.5, -.12), (400, 14.0, .24), ASPAL, rotj)
    for k in range(-60, 61):
        x = k * 6.0; kotak((x, 3.5, zr(x) + .01), (3.0, .26, .02), PUTIH, rotj)          # marka putus-putus tengah
    for yy in (-3.1, 10.1): kotak((0, yy, .0), (400, .24, .02), PUTIH, rotj)          # marka tepi
    # bahu laterit + selokan sisi dekat
    kotak((0, -4.4, -.2), (400, 1.8, .3), LATERIT, rotj)
    kotak((0, -6.0, -.4), (400, 1.6, .3), LATERIT2, rotj)
    kotak((0, -20, -.5), (400, 21.0, .3), RUMPUT, rotj)
    HELAI = mat_rumput_helai('#2B4A14', '#9DB34A'); HELAI2 = mat_rumput_helai('#3A5418', '#C2B65C')
    tanah_rumput(-40, 40, -6.6, -17, -.34, RUMPUT, HELAI, 90, .75)                       # rumput sisi dekat
    tanah_rumput(-40, 40, -4.9, -6.8, -.26, LATERIT2, HELAI2, 25, 1.1, .8)              # ilalang jarang di bahu
    # bahu laterit sisi jauh
    kotak((0, 12.0, -.15), (400, 3.0, .3), LATERIT, rotj)

    # ---------------- guardrail W-beam (sisi lembah)
    for k in range(-40, 41):
        x = k * 4.0
        kotak((x, 12.4, zr(x) + .75), (.28, .2, 1.5), TIANG)
        kotak((x, 12.22, zr(x) + 1.22), (.1, .06, .16), MERAH if k % 2 else PUTIH)       # reflektor
    for dz, tb in ((1.32, .32), (1.0, .14)):
        kotak((0, 12.25, dz), (400, .12, tb), BESI, rotj)
    kotak((0, 12.2, 1.17), (400, .05, .06), mat('bayang_rail', L('#6E747B'), .5, metal=.5), rotj)

    # ---------------- rambu tanjakan & patok km
    def rambu(x, y):
        z = zr(x)
        silinder((x, y, z + 2.2), .09, 4.4, TIANG, v=8)
        kotak((x, y - .12, z + 4.6), (1.55, .06, 1.55), KUNING, (0, math.radians(45), 0))
        kotak((x, y - .13, z + 4.6), (1.75, .04, 1.75), HITAM, (0, math.radians(45), 0))
        PB.prisma([(x - .55, z + 4.2), (x + .5, z + 4.2), (x + .5, z + 4.85)], y - .2, y - .16, HITAM)
        U.teks('10%', (x - .45, y - .2, z + 4.95), .38, HITAM)
    rambu(-12.5, 13.6)
    def patok(x, y, isi):
        z = zr(x)
        kotak((x, y, z + .55), (.7, .3, 1.1), PUTIH); kotak((x, y, z + 1.18), (.7, .3, .26), MERAH)
        U.teks(isi, (x - .3, y - .17, z + .75), .2, HITAM)
    patok(9.0, 13.8, 'SMD 47')

    # ---------------- vegetasi tepi jalan sisi jauh (di atas / di balik guardrail)
    tanah_rumput(-80, 80, 13.0, 16.5, -.05, RUMPUT, HELAI2, 40, 1.4, .7)                  # ilalang tinggi di balik guardrail
    # pohon besar pembingkai (dekat guardrail, menjulang keluar bingkai)
    pohon_hutan(-22.0, 19.0, zr(-22) - 3, 44, rnd, DAUN, BATANG)

    # ---------------- tanah urug di bawah jalan (supaya tidak tembus pandang)
    kotak((0, 4.75, -15.3), (400, 16.3, 30.0), LATERIT2, rotj)
    # ---------------- lereng turun ke lembah + hutan hujan (tajuk hanya sedikit di atas guardrail)
    kotak((0, 45, -19.4), (500, 72, .5), RUMPUT2, (math.radians(-32), 0, 0))
    for k in range(420):
        y = rnd.uniform(17, 130); x = rnd.uniform(-30 - y * 1.1, 30 + y * 1.1)
        zj = zr(min(max(x, -45), 45)); zb = zj - (y - 14) * .62
        puncak = zj + rnd.uniform(1.5, 7.5) - max(0, y - 40) * .05
        t_ = max(6.0, (puncak - zb) / .95)
        pohon_hutan(x, y, zb, t_, rnd, DAUN, BATANG)
    for x, y in ((-60, 70), (75, 85), (-150, 120)):                                   # pohon raksasa (emergent)
        zb = zr(max(min(x, 45), -45)) - (y - 14) * .62; pohon_hutan(x, y, zb, 62, rnd, DAUN, BATANG)

    # ---------------- punggung gunung berlapis (warna memudar = kabut udara) + jalan berkelok di lereng jauh
    LAPIS = [(240, 400, 140, ('#1A3F17', '#3E6C2B'), 420), (450, 680, 330, ('#284F30', '#476F48'), 800),
             (800, 1150, 560, ('#5F8282', '#6F9090'), 1300), (1300, 1750, 820, ('#9DB2BE', '#AABDC8'), 2000)]
    hz0 = None
    for i, (y0, y1, h, (c1, c2), lebar) in enumerate(LAPIS):
        hz = medan(f'gunung{i}', -lebar, lebar, y0, y1, 160, 30, h, mat_hutan_jauh(f'gn{i}', L(c1), L(c2), .22 / (1 + i * .9), 1.6 - i * .3), rnd)
        if i == 0: hz0 = (hz, y0, y1)
        if i < 2: hutan_lereng(bpy.data.objects[f'gunung{i}'], (140000, 90000)[i], (3.2, 5.5)[i], i)
    hz, y0, y1 = hz0
    for k in range(30):                                                                 # pohon di punggung terdekat
        x = rnd.uniform(-300, 300); y = rnd.uniform(y0 + 8, y0 + 60)
        pohon_hutan(x, y, hz(x, y) - 2, rnd.uniform(14, 22), rnd, DAUN, BATANG)
    # jalan berkelok (pita aspal + tepi laterit) di lereng gunung terdekat
    def pita(pts, lebar, m, dz):
        me = bpy.data.meshes.new('pita'); bm = bmesh.new(); prev = None
        for j, (x, y) in enumerate(pts):
            if j + 1 < len(pts): dx, dy = pts[j + 1][0] - x, pts[j + 1][1] - y
            n = math.hypot(dx, dy) or 1; nx_, ny_ = -dy / n * lebar / 2, dx / n * lebar / 2
            a = bm.verts.new((x + nx_, y + ny_, hz(x + nx_, y + ny_) + dz)); b = bm.verts.new((x - nx_, y - ny_, hz(x - nx_, y - ny_) + dz))
            if prev: bm.faces.new((prev[0], prev[1], b, a))
            prev = (a, b)
        bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new('pita', me); bpy.context.collection.objects.link(o)
    jalur = []
    for j in range(240):
        u = j / 239; x = -330 + 660 * u
        y = y0 + 15 + 70 * (.5 + .5 * math.sin(u * 6.283 * 2.2 + .6)) * (1 - .5 * u)
        jalur.append((x, y))

    # ---------------- kabut lembah
    for (y, z, w, hh, k_) in ((200, -30, 900, 60, .35), (430, -10, 1600, 110, .4), (760, 30, 2600, 180, .4), (1250, 90, 4000, 280, .35)):
        U.bidang((0, y, z), w, hh, mat_kabut(f'kabut{y}', k_, (1, .9, .82) if sore else (.88, .92, .95)))
    # ---------------- awan
    AWAN = mat('awan', (1, 1, 1) if not sore else (1, .86, .74), 1.0)
    for cx, cz, cy in ((-1500, 1500, 3000), (300, 1750, 3200), (1700, 1350, 3000), (-400, 1250, 2800)):
        for k in range(9):
            bola((cx + rnd.uniform(-260, 260), cy + rnd.uniform(-40, 40), cz + rnd.uniform(-60, 70)), rnd.uniform(110, 210), AWAN, 16, (1.3, .7, .6))
    bangun_tajuk(rnd, mat('tajuk_dalam', L('#24501C'), .9))
    return sc

if __name__ == '__main__':
    sc = bangun('sore' if NAMA.endswith('_sore') else 'siang')
    U.kamera(sc); sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 16
    U.render(sc, os.path.join(OUT, NAMA + '.png'), SAMPEL); print('plate', NAMA)
