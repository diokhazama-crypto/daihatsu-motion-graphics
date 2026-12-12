"""POHON RINDANG LEBAT (gaya DIO SERIES): batang meruncing + dahan bercabang, tajuk = gerombolan tak beraturan
di ujung dahan (siluet bergerigi, ada celah), ditutup ribuan RANTING DAUN runcing (partikel instance) yang warnanya acak
dan sedikit tembus cahaya. Dipakai plate baru (kota_martapura dsb):
    import pohon_lebat as PL
    PL.pohon(x, y, z, tinggi, rnd, BATANG, jenis='rindang'|'ketapang'|'tinggi')    # satuan dunia x2 (ui)
    ... setelah semua pohon (dan setelah perbesar x2):  PL.bangun(rnd)
Tes: <venv-blender>/bin/python tes3d/pohon_lebat.py   -> plate3d/tes_pohon_lebat.png"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import jalan_kalimantan as JK
import bpy, bmesh
import util3d as U
import plate3d_bangun as PB
from util3d import mat
from mathutils import Matrix, Vector

L = PB.L
GEROMBOL = []                       # (pusat, jari2, kz)

def _dahan(a, b, r0, r1, M):
    """silinder meruncing dari titik a ke b."""
    a, b = Vector(a), Vector(b); d = b - a; n = 8
    me = bpy.data.meshes.new('dahan'); bm = bmesh.new()
    z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
    ring = []
    for p, r in ((a, r0), (b, r1)):
        ring.append([bm.verts.new(p + (x * math.cos(2 * math.pi * k / n) + y * math.sin(2 * math.pi * k / n)) * r) for k in range(n)])
    for k in range(n): bm.faces.new((ring[0][k], ring[0][(k + 1) % n], ring[1][(k + 1) % n], ring[1][k]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(M); o = bpy.data.objects.new('dahan', me); bpy.context.collection.objects.link(o)

def _gerombol(c, r, rnd, kz=.75, n=7):
    for k in range(n):
        GEROMBOL.append(((c[0] + rnd.uniform(-1, 1) * r * .75, c[1] + rnd.uniform(-1, 1) * r * .55, c[2] + rnd.uniform(-.4, .7) * r * kz),
                         r * rnd.uniform(.38, .6), kz))

def pohon(x, y, z, tinggi, rnd, BATANG, jenis='rindang'):
    h = tinggi
    zc = z + h * (.42 if jenis != 'tinggi' else .5)
    _dahan((x, y, z - .3), (x + rnd.uniform(-.3, .3), y, zc), h * .035, h * .022, BATANG)            # batang
    nd = {'rindang': 6, 'ketapang': 8, 'tinggi': 5}[jenis]
    for k in range(nd):
        a = k / nd * 6.283 + rnd.uniform(-.3, .3)
        if jenis == 'ketapang':                                                                      # tingkat mendatar
            tk = k % 3; z0 = zc + tk * h * .16; pj = h * (.42 - tk * .1)
            ujung = (x + math.cos(a) * pj, y + math.sin(a) * pj * .6, z0 + h * .05)
            _dahan((x, y, z0), ujung, h * .016, h * .006, BATANG); _gerombol(ujung, h * .16, rnd, .35, 6)
        else:
            sebar = .34 if jenis == 'rindang' else .2
            z0 = zc + rnd.uniform(-.04, .12) * h; pj = h * sebar * rnd.uniform(.8, 1.1)
            ujung = (x + math.cos(a) * pj, y + math.sin(a) * pj * .6, z0 + h * rnd.uniform(.18, .32))
            _dahan((x, y, z0), ujung, h * .018, h * .007, BATANG)
            tengah = tuple(p + (q - p) * .55 for p, q in zip((x, y, z0), ujung))
            _gerombol(ujung, h * (.17 if jenis == 'rindang' else .13), rnd, .75, 7)
            _gerombol(tengah, h * .11, rnd, .75, 3)
    if jenis == 'ketapang': _dahan((x, y, zc), (x, y, zc + h * .55), h * .02, h * .006, BATANG); _gerombol((x, y, zc + h * .58), h * .12, rnd, .4, 5)
    else: _gerombol((x, y, zc + h * (.52 if jenis == 'rindang' else .62)), h * .18, rnd, .8, 8)

def _mat_daun():
    m = bpy.data.materials.new('daun_lebat'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    oi = nt.nodes.new('ShaderNodeObjectInfo'); r = nt.nodes.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
    el[0].color = (*L('#1C4814'), 1); el[1].color = (*L('#6A9E34'), 1); el.new(.4).color = (*L('#2C6119'), 1); el.new(.75).color = (*L('#4A8526'), 1)
    nt.links.new(oi.outputs['Random'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .5
    tl = nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(r.outputs['Color'], tl.inputs['Color'])
    mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = .22
    out = nt.nodes['Material Output']; nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(tl.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface']); return m

def _ranting():
    """ranting: 11 daun runcing (bukan bola) berselang-seling di tangkai, sedikit melengkung."""
    me = bpy.data.meshes.new('ranting_lebat'); bm = bmesh.new(); rr = random.Random(3)
    for k in range(11):
        t = k / 10; base = Vector((0, 0, t * .9)); sg = 1 if k % 2 else -1
        rot = Matrix.Rotation(sg * rr.uniform(.7, 1.1), 4, 'Y') @ Matrix.Rotation(k * 2.4, 4, 'Z')
        pj = .55 * (1 - .4 * t); vs = []
        for i in range(7):                                                                           # bentuk daun lonjong runcing
            u = i / 6; w = .16 * math.sin(math.pi * u) ** .8 * pj / .55
            for s_ in (1, -1):
                p = Vector((s_ * w, -.03 * math.sin(math.pi * u), u * pj)); vs.append((i, s_, (rot @ p.to_4d()).to_3d() + base))
        left = [bm.verts.new(v) for i, s_, v in vs if s_ == 1]; right = [bm.verts.new(v) for i, s_, v in vs if s_ == -1]
        for i in range(6): bm.faces.new((left[i], left[i + 1], right[i + 1], right[i]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(_mat_daun())
    o = bpy.data.objects.new('ranting_lebat', me); bpy.context.collection.objects.link(o); o.location = (0, -700, -700); o.hide_render = True
    return o

def bangun(rnd, ukuran=1.6, padat=3.2, maks=1200000):
    """semua gerombol -> mesh tajuk bergelombang (warna dalam gelap) + ranting daun menutup rapat."""
    if not GEROMBOL: return
    me = bpy.data.meshes.new('tajuk_lebat'); bm = bmesh.new(); luas = 0.0
    for (cx, cy, cz), r, kz in GEROMBOL:
        res = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        for v in res['verts']:
            n = v.co.normalized(); j = r * (1 + rnd.uniform(-.22, .22))
            v.co.x, v.co.y, v.co.z = cx + n.x * j, cy + n.y * j, cz + n.z * j * kz
        luas += 4 * math.pi * r * r * (.5 + .5 * kz)
    bm.to_mesh(me); bm.free(); me.materials.append(mat('tajuk_dalam_lebat', L('#2A561C'), .9))
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('tajuk_lebat', me); bpy.context.collection.objects.link(o)
    leaf = _ranting()
    o.modifiers.new('daun', 'PARTICLE_SYSTEM'); ps = o.particle_systems[0].settings
    ps.type = 'HAIR'; ps.count = int(min(maks, luas * padat / (ukuran * ukuran * .45))); ps.hair_length = 1.0
    ps.emit_from = 'FACE'; ps.distribution = 'RAND'; ps.use_advanced_hair = True
    ps.render_type = 'OBJECT'; ps.instance_object = leaf; ps.particle_size = ukuran; ps.size_random = .45
    ps.use_rotations = True; ps.rotation_mode = 'NOR'; ps.rotation_factor_random = .6; ps.phase_factor_random = 2.0
    o.show_instancer_for_render = True
    GEROMBOL.clear()

if __name__ == '__main__':
    sc = U.kosongkan(); PB.sc = sc; JK._C.clear(); JK.G = 0.0
    PB.dunia_langit(.07, 38); PB.matahari(1.0, (math.radians(44), math.radians(-14), math.radians(-35)))
    rnd = random.Random(4); BATANG = JK.mat_noise('batang_pohon', L('#5E4B3A'), L('#7A6650'), 3.0, .85, 6, .5)
    JK.kotak((0, 40, -.05), (400, 120, .1), JK.mat_noise('rumput_t', L('#2E5419'), L('#426A20'), .5, .9))
    JK.kotak((0, 0, -.1), (400, 7.0, .2), JK.mat_noise('aspal', L('#45484D'), L('#53565C'), 1.5, .9))
    pohon(-11, 14, 0, 19, rnd, BATANG, 'rindang'); pohon(1, 16, 0, 17, rnd, BATANG, 'ketapang'); pohon(12, 14, 0, 17, rnd, BATANG, 'tinggi')
    bangun(rnd)
    JK.tanah_rumput(-30, 30, 4, 40, .02, mat('tanah_t', L('#3A5F20'), .9), JK.mat_rumput_helai('#2B4A14', '#8FB040'), 70, .5)
    U.kamera(sc); sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 16
    U.render(sc, os.path.join(os.path.dirname(HERE), 'plate3d', 'tes_pohon_lebat.png'), 16); print('selesai')
