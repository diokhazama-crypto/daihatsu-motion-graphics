"""Dealer Astra Daihatsu Makassar (Jl. Sultan Alauddin) versi Seri Sales: gedung, showroom berisi, halaman, tiang papan nama, jalan.

    from dealer_makassar import *
    D = muka(suasana='siang')                       # 'siang' | 'emas' (senja keemasan) | 'sore' (senja, lampu menyala) | 'malam'
    kamera(*KAM['muka']); gambar('hasil.png', 1080, 1920, 48)

muka(suasana='siang', mobil=True, kabel=True, kota=True, heli=False, panah=True)      # panah=False: tanpa lingkaran merah di lantai
    mobil=False  halaman tanpa mobil dan motor (mobil pajangan di dalam showroom tetap ada)
    nama=False   tanpa tiang papan nama dan tamannya, untuk gambar dekat di sekitar x 2..11, y -10..-4
    kabel=False  tanpa kabel listrik, tiang listrik tetap ada; WAJIB untuk adegan helikopter
    kota=False   tanpa rumah-rumah di kejauhan (lebih ringan, cukup untuk kamera setinggi orang)
    heli=True    mobil di sekitar titik mendarat tidak dipasang dan kabel dimatikan
    Mengembalikan dict: 'titik' (sama dengan TITIK), 'gerak' (fungsi t, menggoyang umbul-umbul), 'mobil' (daftar empty tiap mobil parkir).

UKURAN. Sama dengan Seri Sales: Tokoh skala 1.5 (Dio tinggi 3,4) dan mobil unit(...) skala 1.38 (Ayla panjang 5,2). Lantai halaman z = 0.
    Kamera di -Y, gedung di +Y. Muka kaca di y = 14, x -18..15, tinggi 11,6. Pagar jalan di y = -25; pintu masuk x -5,2..5,2. Jalan raya y -46..-29.
TITIK PASANG (x, y, z, arah derajat; tokoh arah 0 = menghadap jalan/kamera, mobil arah 0 = moncong ke +X):
    tokoh      Dio di tengah halaman, sumbu pintu masuk        pintu      depan pintu utama, di bawah kanopi
    dalam      di dalam showroom, belakang pintu               gerbang    pintu masuk dari jalan
    bengkel    di bawah kanopi sayap kanan                     jalan      tepi jalan raya
    mobil_a, mobil_b     tempat mobil kosong di halaman        lewat      mobil masuk dari gerbang
    heli       titik mendarat helikopter (z = lantai). Lingkaran jari-jari 7,5 di sekitarnya kosong bila heli=True, dan di atasnya
               tidak ada apa pun bila kabel=False. heli_atas = titik menggantung sebelum turun.
KAMERA: KAM['muka'|'malam'|'atas'|'dio'] = (titik kamera, titik lihat, lensa, geser tegak). Tanpa blur. Semua lampu dan warna diatur muka().
Pakai render.use_persistent_data = False bila ada tokoh. Mobil pajangan dan parkir digabung jadi satu benda per model (roda tidak berputar)
dan disimpan sementara di folder temp komputer; mobil yang harus jalan dibuat dengan unit() dari ruang.py.
Render 540x960, 18 sampel, CPU 4 inti: sekitar 14 detik per frame (20 detik dengan Dio dekat), membangun set 4 detik.
Uji: python dealer_makassar.py <folder> muka,malam,atas,dio [lebar] [sampel]"""
import sys, os, re, tempfile, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruang import *
from mathutils import Matrix
rad = math.radians
RED, PANEL, BINGKAI, BIRUABU = '#D40A1E', '#F3F4F5', '#F1F3F4', '#7E93A8'
Y0 = 14.0; XK, XN = -14.2, 15.0; ZL = 9.0; ZT = 11.6; XB = -18.6          # muka kaca; kiri atas, kanan; bawah lis merah; puncak; kaki tiang miring
TITIK = dict(tokoh=(0, 0, 0, 0), pintu=(0, 9.6, 0, 0), dalam=(0, 17.5, .16, 0), gerbang=(0, -23, 0, 0), bengkel=(21, 13, 0, 0), jalan=(-9.5, -29.8, 0, 0),
             mobil_a=(-6.0, 1.5, 0, -38), mobil_b=(5.6, 3.0, 0, -142), lewat=(2.6, -18, 0, 90), heli=(-7.5, -5.5, 0, 0), heli_atas=(-7.5, -5.5, 26, 0))
KAM = dict(muka=((-2.75, -45.5, 5.0), (-2.75, 14, 5.0), 30, .165), malam=((-2.75, -45.5, 5.0), (-2.75, 14, 5.0), 30, .165), atas=((-19, -50, 50), (4.6, .5, 1), 27.5, 0), dio=((1.3, -13.2, 2.5), (-3.9, 14, 2.5), 25, .13))

# ------------------------------------------------------------------ alat
class Tumpuk:
    """banyak kotak jadi satu benda per bahan: ringan dan tepinya tetap membulat"""
    def __init__(s): s.D = {}
    def kotak(s, x0, x1, y0, y1, z0, z1, m, b=.012, rot=None, pusat=None):
        V, F = s.D.setdefault((m, b), ([], [])); k = len(V); P = [Vector((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        if rot:
            from mathutils import Euler
            q = Euler([rad(a) for a in rot]).to_matrix(); c = Vector(pusat or ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)); P = [c+q@(p-c) for p in P]
        V += [tuple(p) for p in P]; F += [tuple(k+i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    def c(s, ukuran, loc, m, b=.012, rot=None):                    # pusat alas, seperti box()
        w, d, h = ukuran; x, y, z = loc; s.kotak(x-w/2, x+w/2, y-d/2, y+d/2, z, z+h, m, b, rot)
    def jadi(s, parent=None):
        O = []
        for (m, b), (V, F) in s.D.items(): o = mesh(V, F, m, parent); bev(o, b, 2); O.append(o)
        s.D = {}; return O

def contoh(nama, bangun):
    """bangun sekali di koleksi tersembunyi, lalu salin dengan salin(nama, ...)"""
    if nama in bpy.data.collections: return
    lama = set(bpy.data.objects); bangun(); k = bpy.data.collections.new(nama)
    for o in set(bpy.data.objects)-lama:
        for c in list(o.users_collection): c.objects.unlink(o)
        k.objects.link(o)
def salin(nama, loc, rot=0, s=1, parent=None):
    o = empty(loc, rot, 1, parent); o.scale = s if isinstance(s, tuple) else (s,)*3; o.instance_type = 'COLLECTION'; o.instance_collection = bpy.data.collections[nama]; o.empty_display_size = .01; return o
def padat(nama):
    """semua isi koleksi jadi satu mesh"""
    k = bpy.data.collections[nama]; bpy.context.view_layer.update(); L = bpy.data.collections.new('x'); bpy.context.scene.collection.children.link(L)
    for o in k.objects: L.objects.link(o)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, F, M, H, mats = [], [], [], [], []; N = []
    for o in k.objects:
        if o.type not in ('MESH', 'CURVE', 'FONT') or o.hide_render: continue
        e = o.evaluated_get(dg); me = e.to_mesh(); q = e.matrix_world; n0 = len(V); V += [tuple(q@v.co) for v in me.vertices]; ms = [s.material for s in o.material_slots] or [None]; Q = q.to_3x3().inverted_safe().transposed(); cn = me.corner_normals
        for p in me.polygons:
            F.append([n0+i for i in p.vertices]); m = ms[min(p.material_index, len(ms)-1)]
            if m not in mats: mats.append(m)
            M.append(mats.index(m)); N += [tuple((Q@cn[i].vector).normalized()) for i in p.loop_indices]
        e.to_mesh_clear()
    me = bpy.data.meshes.new(nama); me.from_pydata(V, [], F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', M); me.polygons.foreach_set('use_smooth', [True]*len(F)); me.normals_split_custom_set(N); me.update()
    for o in list(k.objects): bpy.data.objects.remove(o)
    bpy.data.collections.remove(L); k.objects.link(bpy.data.objects.new(nama, me))

WARNA_MOBIL = dict(sigra_abu=('sigra', '#3C4147'), sigra_putih=('sigra', None), ayla_merah=('ayla', None), rocky_kuning=('rocky', None), rocky_merah=('rocky', '#C80D1C'), van_putih=('granmax', '#EEF0F1'))
def _van():
    """Gran Max putih dengan boks tertutup di atas bak"""
    b = mat('#EEF0F1', .3, 0, .7); k = mat('#1B1E24', .55); box((2.30, 1.60, 1.30), (-.93, 0, .80), b, None, .05)
    for x in (-1.75, -1.25, -.75, -.25): [box((.02, .012, 1.12), (x, sg*.803, .89), mat('#C9CED3', .4), None, 0) for sg in (-1, 1)]
    box((.012, .02, 1.16), (-2.086, 0, .87), k, None, 0); [box((.03, .05, .40), (-2.095, sg*.12, 1.25), mat(PERAK, .3, .8), None, .006) for sg in (-1, 1)]; [box((.02, .10, .22), (-2.09, sg*.72, .84), mat('#B5101B', .3, 0, .6), None, .006) for sg in (-1, 1)]
def siapkan_mobil(nama):
    """ambil mobil dari simpanan sementara; kalau belum ada, bangun lalu simpan"""
    f = os.path.join(tempfile.gettempdir(), 'mobil_dealer'); os.makedirs(f, exist_ok=True); p = f'{f}/{nama}.blend'
    if nama in bpy.data.collections: return
    if not os.path.exists(p):
        j, w = WARNA_MOBIL[nama]; fn = getattr(__import__('mobil_'+j), j)
        contoh(nama, lambda: (fn((0, 0, 0), 0, 1, color=w) if w else fn((0, 0, 0), 0, 1), j == 'granmax' and _van())); padat(nama); bpy.data.libraries.write(p+'.tmp', {bpy.data.collections[nama]}); os.replace(p+'.tmp', p); return
    with bpy.data.libraries.load(p) as (a, b): b.collections = [nama]

# ------------------------------------------------------------------ bahan
class B_:
    """perakit bahan bernode"""
    def __init__(s, nama, col='white', rough=.5, metal=0, coat=0):
        s.m = m = bpy.data.materials.new(nama); m.use_nodes = True; s.t = m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.I = s.b.inputs; s.L = s.t.links.new
        s.I['Base Color'].default_value = (*lin(col), 1); s.I['Roughness'].default_value = rough; s.I['Metallic'].default_value = metal; s.I['Coat Weight'].default_value = coat; s.I['Coat Roughness'].default_value = .04; s.P = s.N('NewGeometry').outputs['Position']
    def N(s, x, **kw):
        o = s.t.nodes.new('ShaderNode'+x); [setattr(o, a, v) for a, v in kw.items()]; return o
    def noise(s, sk, d=4, r=.55, regang=None, vec=None):
        n = s.N('TexNoise'); n.inputs['Scale'].default_value = sk; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; v = vec or s.P
        if regang: q = s.N('Mapping'); q.inputs['Scale'].default_value = regang; s.L(v, q.inputs[0]); v = q.outputs[0]
        s.L(v, n.inputs['Vector']); return n.outputs[0]
    def ramp(s, f, *E):
        r = s.N('ValToRGB'); s.L(f, r.inputs[0]); e = r.color_ramp
        for i, (p, q) in enumerate(E): x = e.elements[i] if i < 2 else e.elements.new(p); x.position = p; x.color = (q, q, q, 1) if isinstance(q, (int, float)) else (*lin(q), 1)
        return r.outputs[0]
    def mix(s, a, b, f=1.0, jenis='MULTIPLY'):
        x = s.N('MixRGB', blend_type=jenis); s.L(f, x.inputs[0]) if not isinstance(f, (int, float)) else setattr(x.inputs[0], 'default_value', f)
        for i, q in ((1, a), (2, b)): setattr(x.inputs[i], 'default_value', (*lin(q), 1)) if isinstance(q, str) else s.L(q, x.inputs[i])
        return x.outputs[0]
    def warna(s, c): s.L(c, s.I['Base Color']); return s
    def kasar(s, c): s.L(c, s.I['Roughness']); return s
    def timbul(s, h, kuat=.3, jarak=.02): u = s.N('Bump'); u.inputs['Strength'].default_value = kuat; u.inputs['Distance'].default_value = jarak; s.L(h, u.inputs['Height']); s.L(u.outputs[0], s.I['Normal']); return s
_BH = {}
def bahan(nama):
    if nama in _BH: return _BH[nama]
    if nama == 'paving':                                              # bata paving abu: warna tiap bata beda, nat gelap, noda ban dan debu
        b = B_(nama, rough=.86); q = b.N('TexBrick'); mp = b.N('Mapping'); mp.inputs['Rotation'].default_value = (0, 0, rad(45)); b.L(b.P, mp.inputs[0]); b.L(mp.outputs[0], q.inputs['Vector'])
        for k, v in dict(Scale=1, **{'Mortar Size': .016, 'Mortar Smooth': .25, 'Brick Width': .62, 'Row Height': .31, 'Bias': 0}).items(): q.inputs[k].default_value = v
        for k, c in (('Color1', '#BFC0C0'), ('Color2', '#9A9C9D'), ('Mortar', '#3F4245')): q.inputs[k].default_value = (*lin(c), 1)
        x = b.mix(q.outputs['Color'], b.ramp(b.noise(.22, 6, .6), (.32, .74), (.66, 1.0))); x = b.mix(x, b.ramp(b.noise(30, 3, .7), (.3, .78), (.7, 1.0))); x = b.mix(x, b.ramp(b.noise(.8, 5, .7, (1, .12, 1)), (.40, .84), (.56, 1.0)))
        h = b.N('Math', operation='MULTIPLY_ADD'); b.L(q.outputs['Fac'], h.inputs[0]); h.inputs[1].default_value = -1.0; b.L(b.ramp(b.noise(26, 3), (0, 0), (1, .35)), h.inputs[2]); b.warna(x).timbul(h.outputs[0], .55, .022); b.kasar(b.ramp(b.noise(.5, 4), (.35, .72), (.7, .95)))
    elif nama == 'aspal':
        b = B_(nama, rough=.9); n = b.noise(34, 3, .75); x = b.mix('#55585C', b.ramp(n, (.32, .55), (.70, 1.0))); x = b.mix(x, b.ramp(b.noise(.3, 6, .62, (.35, 1, 1)), (.34, .66), (.62, 1.0))); b.warna(x).timbul(n, .6, .022); b.kasar(b.ramp(b.noise(.6, 4), (.35, .66), (.6, .92)))
    elif nama == 'beton':
        b = B_(nama, rough=.85); b.warna(b.mix(b.mix('#C4C4BF', b.ramp(b.noise(.9, 6, .65), (.32, .70), (.62, 1.0))), b.ramp(b.noise(1.6, 5, .6, (1.4, 1.4, .10)), (.36, .72), (.56, 1.0)), .8)).timbul(b.noise(22, 4, .7), .35, .012)
    elif nama == 'selokan':
        b = B_(nama, rough=.8); b.warna(b.mix('#7C7D76', b.ramp(b.noise(1.5, 6, .7), (.34, .42), (.62, 1.0)))).timbul(b.noise(12, 4, .7), .4, .02)
    elif nama == 'air': b = B_(nama, '#2B332F', .06); b.timbul(b.noise(3, 3), .12, .02)
    elif nama == 'tanah': b = B_(nama, rough=.95); b.warna(b.mix('#4F6B2D', '#7C8F42', b.ramp(b.noise(1.4, 5), (.35, 0), (.65, 1)), 'MIX')).timbul(b.noise(18, 3, .8), .8, .05)
    elif nama == 'panel':                                             # panel aluminium putih: noda hujan sangat tipis
        b = B_(nama, PANEL, .34, 0, .15); b.warna(b.mix(PANEL, b.ramp(b.noise(1.3, 5, .6, (1.2, 1.2, .10)), (.30, .90), (.56, 1.0)))); b.kasar(b.ramp(b.noise(.7, 3), (.3, .26), (.7, .44)))
    elif nama == 'merah': b = B_(nama, RED, .27, 0, .55)
    elif nama == 'merah_nyala': b = B_(nama, RED, .3); b.I['Emission Color'].default_value = (*lin(RED), 1); b.I['Emission Strength'].default_value = MALAM[0]*.55
    elif nama == 'papan_nyala': b = B_(nama, RED, .24, 0, .6); b.I['Emission Color'].default_value = (*lin(RED), 1); b.I['Emission Strength'].default_value = MALAM[0]*.6
    elif nama == 'putih_nyala': b = B_(nama, 'white', .3); b.I['Base Color'].default_value = (.9, .9, .9, 1); b.I['Emission Color'].default_value = (1, .99, .97, 1); b.I['Emission Strength'].default_value = MALAM[0]*1.5
    elif nama == 'granit':                                            # lantai showroom krem polos mengilap (standar pemilik), nat halus
        b = B_(nama, rough=.12); q = b.N('TexBrick', offset=0); [setattr(q.inputs[k], 'default_value', v) for k, v in (('Scale', 1), ('Mortar Size', .006), ('Brick Width', 1.6), ('Row Height', 1.6))]; [setattr(q.inputs[k], 'default_value', (*lin(c), 1)) for k, c in (('Color1', '#E4DFD4'), ('Color2', '#DDD7CB'), ('Mortar', '#A9A497'))]; b.L(b.P, q.inputs['Vector']); b.warna(q.outputs['Color'])
    elif nama == 'genteng':
        b = B_(nama, rough=.78); w = b.N('TexWave', bands_direction='Y'); w.inputs['Scale'].default_value = 1.1; b.L(b.P, w.inputs['Vector']); o = b.N('ObjectInfo'); x = b.mix(b.ramp(o.outputs['Random'], (0, '#8E3F28'), (.35, '#A8553A'), (.7, '#6E4A3C'), (1, '#5C6670')), b.ramp(b.noise(1.2, 5), (.3, .7), (.7, 1.0))); b.warna(b.mix(x, b.ramp(w.outputs[1], (0, .7), (.5, 1.0)))).timbul(w.outputs[1], .6, .06)
    elif nama == 'dinding_kota': b = B_(nama, rough=.85); o = b.N('ObjectInfo'); b.warna(b.mix(b.ramp(o.outputs['Random'], (0, '#E4E1D8'), (.3, '#C9D6DC'), (.5, '#E6D6BE'), (.72, '#D8DAD8'), (1, '#CFE0D4')), b.ramp(b.noise(.8, 5, .6, (1, 1, .2)), (.3, .76), (.6, 1.0))))
    elif nama == 'jendela_kota':
        b = B_(nama, '#1E2C36', .08); o = b.N('NewGeometry'); f = b.N('VectorMath', operation='FLOOR'); sc = b.N('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .5; b.L(b.P, sc.inputs[0]); b.L(sc.outputs[0], f.inputs[0]); w = b.N('TexWhiteNoise'); b.L(f.outputs[0], w.inputs[0]); b.I['Emission Color'].default_value = (*lin('#FFCB82'), 1); r = b.ramp(w.outputs[0], (.55, 0), (.56, 1)); k = b.N('Math', operation='MULTIPLY'); b.L(r, k.inputs[0]); k.inputs[1].default_value = MALAM[0]*1.6; b.L(k.outputs[0], b.I['Emission Strength'])
    elif nama == 'daun':
        b = B_(nama, rough=.52); a = b.N('Attribute', attribute_name='rona'); x = b.ramp(a.outputs['Fac'], (0, '#2B5420'), (.5, '#4C7E2C'), (1, '#86A83F')); b.warna(x); tr = b.N('BsdfTranslucent'); b.L(b.mix(x, '#D8F060'), tr.inputs[0]); mx = b.N('MixShader'); mx.inputs[0].default_value = .28; b.L(b.b.outputs[0], mx.inputs[1]); b.L(tr.outputs[0], mx.inputs[2]); b.L(mx.outputs[0], b.t.nodes['Material Output'].inputs[0])
    elif nama == 'lahan':                                             # tanah kosong kota: rumput kusam, tanah, jalan kecil beton
        b = B_(nama, rough=.95); x = b.mix('#6F7F4E', '#A79F88', b.ramp(b.noise(.05, 6, .6), (.42, 0), (.56, 1)), 'MIX'); b.warna(b.mix(x, b.ramp(b.noise(1.2, 5), (.3, .75), (.7, 1.0))))
    elif nama == 'cemara':
        b = B_(nama, rough=.6); a = b.N('Attribute', attribute_name='rona'); b.warna(b.ramp(a.outputs['Fac'], (0, '#1F4520'), (.55, '#3B6E2C'), (1, '#6E9A3C')))
    elif nama == 'kaca':                                              # kaca gedung: bening kehijauan pucat, memantulkan langit, tiap lembar sedikit beda miring
        m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode'+x); L = t.links.new; tr, gl, mx, fr, ou, g, w, sb, ad, sc, no, mp = N('BsdfTransparent'), N('BsdfGlossy'), N('MixShader'), N('Fresnel'), N('OutputMaterial'), N('NewGeometry'), N('TexWhiteNoise'), N('VectorMath'), N('VectorMath'), N('VectorMath'), N('VectorMath'), N('MapRange')
        tr.inputs[0].default_value = (.80, .91, .87, 1); gl.inputs['Color'].default_value = (.93, 1, .97, 1); gl.inputs['Roughness'].default_value = .004; fr.inputs[0].default_value = 1.55; L(g.outputs['Random Per Island'], w.inputs[1]); w.noise_dimensions = '1D'; sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = (.5, .5, .5); L(w.outputs['Color'], sb.inputs[0]); sc.operation = 'SCALE'; sc.inputs['Scale'].default_value = .014; L(sb.outputs[0], sc.inputs[0]); ad.operation = 'ADD'; L(sc.outputs[0], ad.inputs[0]); L(g.outputs['Normal'], ad.inputs[1]); no.operation = 'NORMALIZE'; L(ad.outputs[0], no.inputs[0]); L(no.outputs[0], gl.inputs['Normal'])
        mp.inputs['From Max'].default_value = 1; mp.inputs['To Min'].default_value = .15; mp.inputs['To Max'].default_value = 1; L(fr.outputs[0], mp.inputs[0]); L(mp.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(gl.outputs[0], mx.inputs[2]); L(mx.outputs[0], ou.inputs[0]); _BH[nama] = m; return m
    _BH[nama] = b.m; return b.m
MALAM = [0]                                                           # 0 siang .. 1 malam; dibaca bahan yang menyala

# ------------------------------------------------------------------ logo dan tulisan resmi
def _svg(d, n=8):
    """jalur SVG lengkap -> daftar kontur"""
    K, P = [], []; x = y = 0.; c2 = None
    for c, a in re.findall(r'([MmLlHhVvCcSsZz])([^MmLlHhVvCcSsZz]*)', d):
        v = [float(q) for q in re.findall(r'-?(?:\d+\.?\d*|\.\d+)', a)]; r = c.islower(); C_ = c.upper()
        if C_ == 'Z': P and K.append(P); x, y = P[0] if P else (x, y); P = []; continue
        if C_ == 'M' and P: K.append(P); P = []
        if not P and C_ != 'M': P = [(x, y)]
        j = dict(M=2, L=2, H=1, V=1, C=6, S=4)[C_]
        for i in range(0, len(v), j):
            q = v[i:i+j]
            if C_ == 'H': x = x+q[0] if r else q[0]; P.append((x, y))
            elif C_ == 'V': y = y+q[0] if r else q[0]; P.append((x, y))
            else:
                if r: q = [w+(x, y)[k % 2] for k, w in enumerate(q)]
                if C_ in 'ML': x, y = q; P.append((x, y))
                else:
                    if C_ == 'S': q = [2*x-c2[0] if c2 else x, 2*y-c2[1] if c2 else y]+q
                    for k in range(1, n+1): t = k/n; w = ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3); P.append(tuple(sum(f*p[e] for f, p in zip(w, ((x, y), q[:2], q[2:4], q[4:]))) for e in (0, 1)))
                    c2 = q[2:4]; x, y = q[4:]
        if C_ not in 'CS': c2 = None
    if P: K.append(P)
    return K
def _jalur_logo():
    s = open(f'{HERE}/daihatsu-logo.svg').read(); J = re.findall(r'<path class="(\w+)" d="([^"]*)"', s); return [d for c, d in J if c == 'st1'], [d for c, d in J if c == 'st0']
def _bidang_svg(D, m, parent, tebal, bev_=0):
    cu = bpy.data.curves.new('svg', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = tebal; cu.bevel_depth = bev_; cu.bevel_resolution = 1
    for d in D:
        for P in _svg(d):
            if len(P) > 1 and math.dist(P[0], P[-1]) < 1e-3: P = P[:-1]
            P = [p for i, p in enumerate(P) if math.dist(p, P[i-1]) > 1e-3]; sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u = True
            for q, (x, y) in zip(sp.points, P): q.co = (x, -y, 0, 1)
    return link('svg', cu, m, parent)
def huruf_daihatsu(loc, h, m, parent=None, rot=0, tebal=.10):
    """tulisan DAIHATSU resmi, titik = tengah bawah, h = tinggi huruf, menghadap -Y"""
    k = h/36.7; G = empty(loc, rot, k, parent); o = _bidang_svg(_jalur_logo()[1], m, G, tebal/k/2, .25); o.rotation_euler = (pi/2, 0, 0); o.location = (-268.8, -tebal/k/2, 57.3); return G      # huruf 147,9..389,6 x 20,6..57,3
def lambang(loc, lebar, m, parent=None, rot=0, cembung=0, tebal=.05, setengah=None):
    """lambang D resmi, titik = tengah; cembung = tonjolan tengah papan (papan setengah lebar `setengah`)"""
    k = lebar/104.5; G = empty(loc, rot, 1, parent); o = _bidang_svg(_jalur_logo()[0], m, None, 0); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.01); bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(4): E = [e for e in bm.edges if e.calc_length() > 5]; E and bmesh.ops.subdivide_edges(bm, edges=E, cuts=1); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    for v in bm.verts: x, z = (v.co.x-71)*k, (v.co.y+39.4)*k; v.co = (x, -_tonjol(x, z, cembung, setengah), z)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); sum(f.normal.y*f.calc_area() for f in bm.faces) > 0 and bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); me.materials.clear(); q = link('lambang', me, m, G); s = q.modifiers.new('t', 'SOLIDIFY'); s.thickness = tebal; s.offset = 1; return G
def _tonjol(x, z, c, w): return 0 if not c else c*max(0, 1-(x/w[0])**2)**.75*max(0, 1-(z/w[1])**2)**.5

# ------------------------------------------------------------------ tanaman
def _daun_mesh(nama, P, m, ukuran, R, lonjong=.45, n_arah=None):
    """P = [(titik, arah keluar, rona)] -> helai daun kecil"""
    V, F, C_ = [], [], []
    for p, d, ro in P:
        u = Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.7, .7))).normalized(); w = u.cross(d+Vector((R.uniform(-.7, .7), R.uniform(-.7, .7), R.uniform(-.4, .7)))).normalized(); s = ukuran*R.uniform(.7, 1.35); k = len(V); V += [p-u*s, p+w*s*lonjong, p+u*s, p-w*s*lonjong]; F.append((k, k+1, k+2, k+3)); C_ += [ro]*4
    me = bpy.data.meshes.new(nama); me.from_pydata(V, [], F); a = me.attributes.new('rona', 'FLOAT', 'POINT'); a.data.foreach_set('value', C_); return link(nama, me, m)
def _cemara():
    """semak cemara dipangkas: bundar di bawah, lancip di atas (tinggi 1)"""
    R = random.Random(3); r = lambda t: .40*S(pi*min(1, t*1.02)**.62)**.85*(1-.25*t)+.012; P = []
    for i in range(5200):
        t = R.random()**1.15; a = R.uniform(0, 2*pi); q = r(t)*R.uniform(.86, 1.04)*(1+.05*S(7*a+9*t)); d = Vector((Co(a), S(a), .35)).normalized(); P.append((Vector((q*Co(a), q*S(a), .05+.95*t)), d, cl(.25+.55*t+R.uniform(-.25, .3))))
    _daun_mesh('cemara', P, bahan('cemara'), .026, R, .42); vs = [(r(t)*.88*Co(a), r(t)*.88*S(a), .05+.95*t) for t in (i/14 for i in range(15)) for a in (2*pi*j/18 for j in range(18))]; mesh(vs, [(i*18+j, i*18+(j+1) % 18, (i+1)*18+(j+1) % 18, (i+1)*18+j) for i in range(14) for j in range(18)], mat('#1C3A1A', .9), None, 60); cyl(.035, .10, (0, 0, 0), mat('wood', .9), None, 0, n=10)
def _pohon(seed):
    def f():
        R = random.Random(seed); b = mat('#6B5440', .9); L = [Vector((.12*S(i*1.3+seed)*i/5, .10*Co(i+seed)*i/5, 3.0*i/5)) for i in range(6)]; selang(L, [.20-.02*i for i in range(6)], b, None, 10); P = []; G_ = []
        for i in range(7): a = 2.4*i+seed; q = R.uniform(.9, 1.6)*(i > 0); G_.append((Vector((q*Co(a), q*S(a), 4.0+R.uniform(-.7, 1.1)+(.9 if i == 0 else 0))), R.uniform(1.0, 1.45))); selang([L[4], (L[5]+G_[-1][0])/2+Vector((0, 0, .1)), G_[-1][0]], [.11, .08, .03], b, None, 8)
        for c, r in G_:
            for _ in range(1700): z = R.uniform(-.8, 1); a = R.uniform(0, 2*pi); q = math.sqrt(1-z*z); d = Vector((q*Co(a), q*S(a), z)); P.append((c+Vector((d.x, d.y, d.z*.72))*r*R.uniform(.55, 1.08), d, cl(.40+.38*z+R.uniform(-.3, .3))))
        _daun_mesh('pohon', P, bahan('daun'), .15, R, .42)
    return f
def _semak():
    R = random.Random(9); P = []
    for _ in range(1500): z = R.uniform(-.1, 1); a = R.uniform(0, 2*pi); q = math.sqrt(max(0, 1-z*z)); d = Vector((q*Co(a), q*S(a), z)); P.append((Vector((d.x*.5, d.y*.5, .05+d.z*.42))*R.uniform(.8, 1.06), d, cl(.35+.4*z+R.uniform(-.3, .3))))
    _daun_mesh('semak', P, bahan('daun'), .05, R)
def _rumput():
    """petak rumput 1 x 1"""
    R = random.Random(1); V, F, C_ = [], [], []
    for _ in range(620):
        x, y = R.uniform(-.5, .5), R.uniform(-.5, .5); a = R.uniform(0, 2*pi); h = R.uniform(.05, .14); w = .008; dx, dy = Co(a)*w, S(a)*w; bx, by = R.uniform(-.05, .05), R.uniform(-.05, .05); k = len(V); V += [(x-dx, y-dy, 0), (x+dx, y+dy, 0), (x+dx*.6+bx*.4, y+dy*.6+by*.4, h*.6), (x-dx*.6+bx*.4, y-dy*.6+by*.4, h*.6), (x+bx, y+by, h)]; F += [(k, k+1, k+2, k+3), (k+3, k+2, k+4)]; q = R.random(); C_ += [q*.5, q*.5, q*.8+.1, q*.8+.1, q*.8+.2]
    me = bpy.data.meshes.new('rumput'); me.from_pydata(V, [], F); at = me.attributes.new('rona', 'FLOAT', 'POINT'); at.data.foreach_set('value', C_); link('rumput', me, bahan('daun'))
cl = lambda x: max(0, min(1, x))
def taman(x0, x1, y0, y1, semak=(), tepi=True, z=.20):
    """petak rumput bertepi beton; semak = [(x, y, tinggi)]"""
    T = Tumpuk(); b = bahan('beton'); w = .20
    if tepi:
        for a0, a1, c0, c1 in ((x0-w, x1+w, y0-w, y0), (x0-w, x1+w, y1, y1+w)): n = max(1, round((a1-a0)/1.6)); [T.kotak(a0+(a1-a0)*i/n+.006, a0+(a1-a0)*(i+1)/n-.006, c0, c1, -.05, z+.06, b, .025) for i in range(n)]
        for a0, a1 in ((x0-w, x0), (x1, x1+w)): n = max(1, round((y1-y0)/1.6)); [T.kotak(a0, a1, y0+(y1-y0)*i/n+.006, y0+(y1-y0)*(i+1)/n-.006, -.05, z+.06, b, .025) for i in range(n)]
        T.jadi()
    bidang(x0, x1, y0, y1, z, bahan('tanah')); R = random.Random(int(x0*7+y0*13)); nx, ny = max(1, round(x1-x0)), max(1, round(y1-y0))
    for i in range(nx):
        for j in range(ny): sx, sy = (x1-x0)/nx, (y1-y0)/ny; k = R.randrange(2); salin('rumput', (x0+sx*(i+.5), y0+sy*(j+.5), z), 180*k, (sx, sy, 1))
    for x, y, h in semak: salin('cemara', (x, y, z-.02), R.uniform(0, 360), (h*R.uniform(.92, 1.05),)*2+(h,))

# ------------------------------------------------------------------ gedung
def gedung():
    pn, me, bg = bahan('panel'), bahan('merah'), mat(BINGKAI, .32, 0, .25); T = Tumpuk(); YB = 34.0
    kiri = lambda z: XB+(XK-XB)*z/ZL                                  # garis dalam tiang miring
    xs = [XK+(XN-XK)*i/15 for i in range(16)]; zs = (.45, 2.55, 4.55, 5.15, 7.1, ZL); PX = (-2.15, 2.15)                               # pintu utama di antara PX
    # kaki tembok, lantai, pelat lantai dua, plafon, dinding belakang dan samping
    bidang(XB+.2, XN, Y0-.05, YB, .14, bahan('granit')); T.kotak(kiri(.2)+.1, PX[0]-.3, Y0-.12, Y0+.18, 0, .45, mat('#4C5056', .55), .01); T.kotak(PX[1]+.3, XN, Y0-.12, Y0+.18, 0, .45, mat('#4C5056', .55), .01); T.kotak(PX[0]-.4, PX[1]+.4, Y0-2.6, Y0+.2, 0, .14, bahan('beton'), .02)
    put = mat('#EDEBE6', .8); T.kotak(kiri(5)+.3, XN, 19.0, YB, 4.62, 5.08, put, .01); T.kotak(kiri(9)+.05, XN, Y0+.25, YB, ZL-.05, ZL+.25, mat('#F1F0EC', .85), 0); [hull([(x, y+d, z) for x, z in ((XB+.05, 0), (XN, 0), (XN, ZL+.3), (XK+.05, ZL), (XK+.05, ZL+.3)) for d in (0, .2)], k, None, 0) for y, k in ((28.0, put), (YB-.2, pn))]; T.kotak(XN-.2, XN+.05, Y0+.2, YB, 0, ZL+.3, pn, 0)
    # atas: panel putih bersambung kotak, atap datar
    n = 14; X = [XK-1.5+(XN-XK+1.5)*i/n for i in range(n+1)]; T.kotak(X[0]+.05, XN-.03, Y0-.42, YB, ZL+.62, ZT-.10, mat('#8D9298', .7), 0)
    for i in range(n):
        for z0, z1 in ((ZL+.66, 10.62), (10.62, ZT)): T.kotak(X[i]+.012, X[i+1]-.012, Y0-.50, Y0-.40, z0+.012, z1-.012, pn, .010)
    for i in range(10):
        a, b = Y0-.5+(YB-Y0+.5)*i/10, Y0-.5+(YB-Y0+.5)*(i+1)/10
        for z0, z1 in ((ZL+.66, 10.62), (10.62, ZT)): [T.kotak(x-.05, x+.05, a+.012, b-.012, z0+.012, z1-.012, pn, .010) for x in (X[0], XN+.02)]
    for a in ((X[0]-.08, XN+.08, Y0-.56, Y0-.20), (X[0]-.08, XN+.08, YB-.25, YB+.05), (X[0]-.08, X[0]+.28, Y0-.5, YB), (XN-.28, XN+.08, Y0-.5, YB)): T.kotak(*a, ZT-.02, ZT+.14, bg, .02)
    bidang(X[0]+.2, XN-.2, Y0-.3, YB-.2, ZT-.06, mat('#B9BCBE', .9)); [T.kotak(X[0]+.3, XN-.3, y-.02, y+.02, ZT-.06, ZT-.035, mat('#A3A7AA', .8), 0) for y in range(16, 34, 2)]
    # dinding kiri miring (sejajar tiang merah), panel bersambung
    for i in range(9):
        a, b = Y0+.35+(YB-Y0-.35)*i/9, Y0+.35+(YB-Y0-.35)*(i+1)/9
        for j in range(4): z0, z1 = .02+ZL*j/4, .02+ZL*(j+1)/4-.024; hull([(kiri(z)+d, y, z) for z in (z0, z1) for y in (a+.012, b-.012) for d in (-.10, .02)], pn, None, 0)
    # RANGKA MERAH: lis mendatar + tiang miring, satu bentuk menyambung
    def balok(P, y0, y1, m): return bev(mesh([(x, y, z) for y in (y0, y1) for x, z in P], [tuple(range(len(P)))[::-1], tuple(range(len(P), 2*len(P)))]+[(i, (i+1) % len(P), (i+1) % len(P)+len(P), i+len(P)) for i in range(len(P))], m), .03)
    W = .98; balok([(XB-W, 0), (XB+.02, 0), (XK+.02, ZL), (XN+.12, ZL), (XN+.12, ZL+.66), (XK-W*.72, ZL+.66)], Y0-.72, Y0+.42, me); T.kotak(XB-W-.25, XB+.3, Y0-.95, Y0+.6, 0, .22, bahan('beton'), .03)
    # kaca dan bingkai: dua lantai, sampai ke garis miring
    K = []; F = []
    def lembar(P): k = len(K); K.extend(P); F.append(tuple(range(k, k+len(P))))
    for a, b in zip(xs, xs[1:]):
        for z0, z1 in zip(zs, zs[1:]):
            if z0 == 4.55 or (z1 <= 4.6 and b > PX[0]-.3 and a < PX[1]+.3): continue
            lembar([(a, Y0, z0), (b, Y0, z0), (b, Y0, z1), (a, Y0, z1)])
    for z0, z1 in zip(zs, zs[1:]):
        if z0 != 4.55: a, b = kiri(z0)+.02, kiri(z1)+.02; m_ = -16.4; lembar([(a, Y0, z0), (XK, Y0, z0), (XK, Y0, z1), (b, Y0, z1)])
    kc = mesh(K, F, bahan('kaca')); kc.visible_shadow = False
    for x in xs:
        for z0, z1 in ((.45, 4.6), (5.1, ZL)):
            if z0 < 1 and PX[0]-.3 < x < PX[1]+.3: continue
            T.kotak(x-.055, x+.055, Y0-.13, Y0+.10, z0, z1, bg, .010)
    x = -16.4; T.kotak(x-.055, x+.055, Y0-.13, Y0+.10, .45, ZL*(x-XB)/(XK-XB)-.05, bg, .010)
    for z in (.45, 2.55, 7.1):
        for a, b in (((kiri(z)+.05, XN),) if z > 5 else ((kiri(z)+.05, PX[0]-.3), (PX[1]+.3, XN))): T.kotak(a, b, Y0-.11, Y0+.09, z-.045, z+.045, bg, .010)
    T.kotak(kiri(8.9)-.02, XN, Y0-.13, Y0+.1, ZL-.12, ZL+.01, bg, .01)
    X2 = [kiri(4.85)+.10]+xs; [T.kotak(a+.010, b-.010, Y0-.24, Y0+.12, 4.55, 5.15, pn, .012) for a, b in zip(X2, X2[1:])]
    # PINTU MASUK: bingkai merah tebal, kanopi putih, pintu kaca ganda
    x0, x1 = PX; T.kotak(x0-.55, x0+.02, Y0-.75, Y0+.3, .14, 4.20, me, .03); T.kotak(x1-.02, x1+.55, Y0-.75, Y0+.3, .14, 4.20, me, .03); T.kotak(x0-.55, x1+.55, Y0-.76, Y0+.3, 3.66, 4.22, me, .03)
    huruf_daihatsu((0, Y0-.77, 3.80), .27, bahan('putih_nyala'), tebal=.03); V = []
    for a, b in ((x0+.05, -.04), (.04, x1-.05)):
        T.kotak(a, a+.10, Y0-.10, Y0-.02, .16, 3.64, bg, .008); T.kotak(b-.10, b, Y0-.10, Y0-.02, .16, 3.64, bg, .008); T.kotak(a, b, Y0-.10, Y0-.02, .16, .36, bg, .008); T.kotak(a, b, Y0-.10, Y0-.02, 3.5, 3.64, bg, .008); V.append((a, b))
    d = mesh([p for a, b in V for p in ((a+.1, Y0-.06, .36), (b-.1, Y0-.06, .36), (b-.1, Y0-.06, 3.5), (a+.1, Y0-.06, 3.5))], [(0, 1, 2, 3), (4, 5, 6, 7)], bahan('kaca')); d.visible_shadow = False; [cyl(.03, 1.5, (sg*.24, Y0-.20, 1.15), mat(PERAK, .2, .9), None, 0, n=14) for sg in (-1, 1)]; T.kotak(-1.3, 1.3, Y0-2.0, Y0-.8, .14, .165, mat('#2A2D31', .95), .005)
    # kanopi putih mendatar + lampu bulat
    T.kotak(-5.2, 5.2, Y0-3.7, Y0-.10, 4.48, 4.94, pn, .03); T.kotak(-5.24, 5.24, Y0-3.74, Y0-.2, 4.90, 4.98, bg, .01); [T.kotak(x-.008, x+.008, Y0-3.712, Y0-3.69, 4.49, 4.90, mat('#8D9298', .7), 0) for x in (-3.5, -1.75, 0, 1.75, 3.5)]; lampu_bulat([(x, Y0-y) for x in (-4, -1.4, 1.4, 4) for y in (1.1, 2.8)], 4.49, .14, .6+7*MALAM[0]); [cyl(.09, 4.4, (x, Y0-3.2, .0), bg, None, 0, n=20) for x in (-4.7, 4.7)]; [cyl(.2, .10, (x, Y0-3.2, .0), mat(PERAK, .3, .8), None, .01, n=24) for x in (-4.7, 4.7)]
    # tulisan
    huruf_daihatsu((-9.6, Y0-.52, 10.02), 1.06, bahan('merah_nyala'), tebal=.20); G = empty((1.6, Y0-.53, 10.20), 0, 1.25); a = mat('#1F4E9E', .35); A1 = text('ASTRA', .64, (-1.55, 0, 0), a, G, depth=.02, bevel=0); A2 = text('International', .60, (1.35, 0, 0), a, G, depth=.02, bevel=0, w=800); A1.data.space_character = 1.12; A2.data.space_character = 1.08
    m = bahan('merah_nyala'); text('SHOWROOM  HARI  MINGGU  BUKA', .92, (-1.9, Y0-.165, 7.70), m, depth=.012, bevel=0)
    # AC luar ruang, tandon air, tangga dan pipa di atap
    for x, y in ((-9, 26), (-6.4, 26), (-3.8, 26), (4, 28), (6.6, 28), (9.5, 24)): salin('ac_luar', (x, y, ZT-.04))
    [T.kotak(x-1.0, x+1.0, 30.2, 32.2, ZT-.05, ZT+.5, bahan('beton'), .02) for x in (11.5,)]; cyl(.85, 1.7, (11.5, 31.2, ZT+.5), mat('#2E6FB4', .45), None, .06); cyl(.95, .16, (11.5, 31.2, ZT+2.2), mat('#2E6FB4', .45), None, .05); tube([(11.5, 30.3, ZT+.7), (11.5, 28.8, ZT+.1), (4.5, 28.8, ZT+.1)], .05, mat('#D9DCDF', .5), None, False, False)
    T.kotak(-1.5, 2.5, 30.0, 33.6, ZT-.05, ZT+2.4, pn, .02); T.kotak(-1.8, 2.8, 29.7, 33.8, ZT+2.4, ZT+2.55, bg, .02); T.kotak(0, 1.0, 29.95, 30.02, ZT, ZT+2.0, mat('#7C8791', .5), .01); T.jadi()

def isi_showroom():
    """isi yang terlihat dari luar: mobil pajangan, dinding merah, meja terima tamu, sofa, tanaman, lampu; lantai dua: meja, kabinet, orang tidak ada"""
    T = Tumpuk(); me = bahan('merah'); Z = .15; pt = mat('white', .5)
    T.kotak(-6.4, 6.4, 27.8, 28.0, Z, 4.5, me, .01); huruf_daihatsu((0, 27.68, 2.20), .52, bahan('putih_nyala'), tebal=.08); lambang((-12.9, 27.9, 3.1), 3.2, bahan('merah')); T.kotak(-2.4, 2.4, 27.7, 27.8, 2.0, 2.05, pt, 0)
    [T.kotak(x-.35, x+.35, 19.2, 19.9, Z, ZL, mat('#F4F3F0', .7), .02) for x in (-9.0, -3.0, 3.0, 9.0)]; [T.kotak(x-.37, x+.37, 19.18, 19.92, Z, .6, mat('#565B61', .5), .01) for x in (-9.0, -3.0, 3.0, 9.0)]
    R = empty((0, 24.6, Z)); kotak_(4.4, 1.15, .8, mat('white', .3, 0, .4), R, (0, 0, 0)); box((4.6, .95, .08), (0, 0, 1.15), mat('#8A5F3C', .35, 0, .4), R, .02); box((4.42, .03, .22), (0, -.41, .14), me, R, .005); [box((.56, .05, .38), (x, .1, 1.36), mat('#1A1D22', .3), R, .015) for x in (-1.2, 1.2)]
    # panggung mobil + mobil pajangan
    for x, y, r, n, w in ((-11.6, 18.4, -28, 'rocky_merah', 3.4), (-5.7, 17.6, -34, 'sigra_putih', 0), (6.4, 17.6, -146, 'ayla_merah', 0), (11.9, 18.2, -152, 'rocky_kuning', 3.4)):
        if w: cyl(w, .16, (x, y, Z), mat('#F2F2F0', .25, 0, .4), None, .03, n=72); cyl(w+.05, .03, (x, y, Z+.03), mat('#FFF3DA', .5, emit=.8+3*MALAM[0]), None, 0, n=72)
        salin(n, (x, y, Z+(.16 if w else 0)), r, 1.38)
    for x, y, r, n in ((-8.6, 15.7, 10, 'ROCKY'), (-3.0, 15.6, 6, 'SIGRA'), (3.5, 15.6, -8, 'AYLA'), (8.9, 15.7, -10, 'ROCKY')): papan_mobil((x, y, Z), r, n)
    sofa((-13.4, 25.2, Z), 0, 2.4); sofa((-11.0, 23.6, Z), -90, 1.7, MERAH); sofa((12.2, 25.0, Z), 0, 2.4); cyl(.6, .06, (-13.2, 23.4, Z+.45), mat('#A9805A', .4), None, .015); cyl(.05, .45, (-13.2, 23.4, Z), mat('#2A2D31', .4), None, 0)
    for x, y in ((-15.3, 15.6), (13.9, 15.4), (-3.9, 26.6), (3.9, 26.6), (9.2, 26.4)): pot((x, y, Z), 1.55, 'white')
    # lampu plafon: garis cahaya dan sorot; lantai dua
    e = mat('#FFF7EA', .5, emit=1.3+3.2*MALAM[0]); [T.kotak(-15.2 if z > 5 else -16.2, 14.4, y-.07, y+.07, z-.05, z, e, 0) for y, z in ((16.0, ZL-.05), (18.2, ZL-.05), (21.5, 4.62), (24.5, 4.62), (22.0, ZL-.05), (26, ZL-.05))]
    T.kotak(-15.2, XN, 18.9, 19.0, 4.5, 5.12, me, .01); g = bahan('kaca'); q = mesh([(-15.6, 18.95, 5.12), (XN, 18.95, 5.12), (XN, 18.95, 6.35), (-15.6, 18.95, 6.35)], [(0, 1, 2, 3)], g); q.visible_shadow = False; tube([(-15.6, 18.95, 6.38), (XN, 18.95, 6.38)], .05, mat(PERAK, .25, .9), None, False, False)
    for x in (-11.5, -7.5, 7.5, 11.5): meja_sales((x, 24.0, 5.08), 0, 'DIO', int(x) % 5)
    for i in range(9): T.kotak(-15.2+3.35*i, -12.3+3.35*i, 27.8, 27.95, 5.4, 8.3, mat(('#DDE3E7', '#E8E4DA')[i % 2], .6), .01)
    T.jadi()

def sayap():
    """sayap kanan: kanopi lebar, bengkel, motor parkir; papan promo tegak"""
    pn, bg, T = bahan('panel'), mat(BINGKAI, .32, 0, .25), Tumpuk(); x0, x1, y0, y1, h = 15.2, 31, 17.5, 34, 7.4
    bidang(x0, x1, y0-.2, y1, .05, mat('#8F9396', .55, 0, .15)); T.kotak(x0, x1, y1-.3, y1, 0, h, pn, 0); T.kotak(x1-.25, x1, y0, y1, 0, h, pn, 0); T.kotak(x0, x1, y0, y1, h-.35, h-.1, mat('#B9BCBE', .9), 0)
    n = 8; [T.kotak(x0+(x1-x0)*i/n+.012, x0+(x1-x0)*(i+1)/n-.012, y0-.12, y0, 5.1+1.2*j+.012, 5.1+1.2*(j+1)-.012, pn, .01) for i in range(n) for j in range(2)]; T.kotak(x0-.05, x1+.08, y0-.18, y0+.2, h+.02, h+.18, bg, .02); T.kotak(x1-.25, x1+.08, y0, y1, h-.1, h+.18, bg, .02); T.kotak(x0, x1, y1-.3, y1+.05, h-.1, h+.18, bg, .02)
    # muka bengkel: tiga bukaan, satu ruang kaca
    T.kotak(x0, 18.6, y0-.1, y0+.1, 0, 5.1, pn, .01); T.kotak(23.2, 23.8, y0-.1, y0+.2, 0, 5.1, pn, .01); T.kotak(28.4, 29.0, y0-.1, y0+.2, 0, 5.1, pn, .01); T.kotak(29, x1, y0-.1, y0+.1, 0, 5.1, pn, .01)
    for a, b in ((18.6, 23.2), (23.8, 28.4)):
        for i in range(5): T.kotak(a, b, y0-.02+.03*(i % 2), y0+.06+.03*(i % 2), 5.1-.16*(i+1), 5.1-.16*i-.01, mat('#C4CAD0', .4, .4), .01)
    T.kotak(18.7, 28.3, y0-.22, y0-.12, 5.45, 6.05, bahan('merah'), .01); text('SERVICE  &  SPARE PART', .36, (23.5, y0-.23, 5.62), bahan('putih_nyala'), depth=.02, bevel=0)
    # isi bengkel: lift mobil, rak alat, ban
    for x in (20.9, 26.1): [T.kotak(x+sg*1.75-.14, x+sg*1.75+.14, 24.0, 24.4, .05, 4.6, mat('#D8A416', .4, 0, .4), .02) for sg in (-1, 1)]; T.kotak(x-1.75, x+1.75, 24.05, 24.35, 4.4, 4.6, mat('#D8A416', .4, 0, .4), .02)
    salin('sigra_abu', (20.9, 24.0, 1.7), 90, 1.38); [T.kotak(20.9+sg*.9-.12, 20.9+sg*.9+.12, 22.3, 25.8, 1.62, 1.74, mat('#2A2D31', .5), .01) for sg in (-1, 1)]; [T.kotak(min(20.9+sg*.9, 20.9+sg*1.75), max(20.9+sg*.9, 20.9+sg*1.75), y-.07, y+.07, 1.60, 1.72, mat('#D8A416', .4, 0, .4), .01) for sg in (-1, 1) for y in (23.3, 24.2, 25.0)]; salin('van_putih', (26.1, 23.6, .05), 90, 1.38)
    for i in range(4): T.kotak(x0+.3, 18.3, 33.0, 33.6, .5+1.1*i, .58+1.1*i, mat('#A61C2A', .5), .01); [T.kotak(x0+.45+.62*k, x0+.95+.62*k, 33.05, 33.5, .58+1.1*i, 1.0+1.1*i+.1*((k+i) % 3), mat(('#2F6FD0', '#D8DDE2', '#F2C21E', '#3A3F47')[(k+i) % 4], .6), .01) for k in range(4)]
    e = mat('#FFFBF0', .5, emit=1.3+3*MALAM[0]); [T.kotak(18, 29, y-.08, y+.08, 6.6, 6.66, e, 0) for y in (20.5, 25, 29.5)]
    # kanopi lebar bertiang
    T.kotak(16.8, x1+.6, 9.2, y0-.15, 4.62, 5.02, pn, .03); T.kotak(16.76, x1+.64, 9.16, y0-.15, 4.98, 5.06, bg, .01); [T.kotak(16.8+(x1-16.2)*i/8-.008, 16.8+(x1-16.2)*i/8+.008, 9.188, 9.21, 4.63, 4.98, mat('#8D9298', .7), 0) for i in range(1, 8)]
    for x in (17.6, 24.2, 30.8): cyl(.13, 4.62, (x, 9.9, 0), bg, None, 0, n=24); cyl(.26, .5, (x, 9.9, 0), bahan('beton'), None, .02, n=24)
    lampu_bulat([(x, y) for x in (19, 22.5, 26, 29.5) for y in (11.5, 15)], 4.63, .16, .6+7*MALAM[0])
    for i in range(6): salin('motor', (18.9+1.12*i, 12.6, 0), -90+3*((i*7) % 5-2), (1, 1, 1)); 
    for i in range(7): T.kotak(18.3+1.12*i-.03, 18.3+1.12*i+.03, 10.9, 14.2, .003, .012, mat('white', .7), 0)
    for y in (12, 15): salin('ac_luar', (x1+.62, y+9, 0), 90)
    T.jadi()
def papan_promo(loc, rot=0):
    """papan promo mobil tegak besar berbingkai putih; gambar = mobil 3D proyek ini (Rocky) di panggung mini, tanpa harga"""
    G = empty(loc, rot); w, h = 4.6, 7.6; b = mat('white', .35, 0, .3); [cyl(.12, 1.3, (x, .15, 0), b, G, 0, n=20) for x in (-1.5, 1.5)]; box((4.2, 1.0, .28), (0, .15, 0), bahan('beton'), G, .03)
    box((w, .40, h), (0, .15, 1.0), b, G, .04); box((w-.44, .04, h-.44), (0, -.06, 1.22), mat('#1E63B8', .5, emit=.15+.8*MALAM[0]), G, 0); P = empty((0, -.085, 0), 0, 1, G)
    mesh([(-2.08, 0, 1.22), (2.08, 0, 1.22), (2.08, 0, 3.0), (-2.08, 0, 3.9)], [(0, 1, 2, 3)], mat(RED, .5, emit=.1+.7*MALAM[0]), P); mesh([(-2.08, -.004, 3.9), (2.08, -.004, 3.0), (2.08, -.004, 3.14), (-2.08, -.004, 4.04)], [(0, 1, 2, 3)], mat('white', .5, emit=.1+.7*MALAM[0]), P)
    m = mat('white', .5, emit=.1+.8*MALAM[0]); text('SAHABAT', .60, (0, -.01, 7.15), m, P, depth=.006, bevel=0); text('KELUARGA', .60, (0, -.01, 6.50), mat('#FFD23F', .5, emit=.1+.8*MALAM[0]), P, depth=.006, bevel=0); text('TEST DRIVE GRATIS', .30, (0, -.01, 5.98), m, P, depth=.006, bevel=0)
    c = salin('rocky_merah', (.0, -.06, 3.62), 0, 1, P); q = Matrix.Diagonal((1, .035, 1, 1))@Matrix.Rotation(rad(-32), 4, 'Z')@Matrix.Rotation(0, 4, 'X')@Matrix.Scale(.98, 4); c.matrix_local = Matrix.Translation((0, -.08, 3.72))@q
    huruf_daihatsu((0, -.10, 1.75), .42, m, G, tebal=.02); text('HARI MINGGU TETAP BUKA', .235, (0, -.10, 2.45), m, G, depth=.006, bevel=0); return G

def tiang_nama(loc=(5.3, -7.0, 0), rot=-8):
    """penanda utama: dua tiang pipa abu kebiruan, papan merah cembung berlambang D, papan perak DAIHATSU, alas beton merah. Dua muka."""
    G = empty(loc, rot); p = mat(BIRUABU, .34, .35, .3); T = Tumpuk(); T.kotak(-2.6, 2.6, -1.35, 1.35, 0, .85, bahan('merah'), .05); T.kotak(-2.75, 2.75, -1.5, 1.5, 0, .22, bahan('beton'), .03); T.kotak(-1.55, 1.55, -.10, .10, 9.4, 9.58, p, .02); T.kotak(-1.55, 1.55, -.10, .10, 4.6, 4.78, p, .02)
    for x in (-1.55, 1.55):
        cyl(.30, 17.0, (x, 0, .8), p, G, 0, n=40); cyl(.46, .10, (x, 0, .85), p, G, .015, n=40); [cyl(.045, .10, (x+.38*Co(a), .38*S(a), .93), mat(PERAK, .3, .9), G, .01, n=6) for a in (pi*k/3 for k in range(6))]; [cyl(.315, .07, (x, 0, z), p, G, .015, n=40) for z in (6.2, 11.2)]
    w, h, z0, c = 3.65, 2.35, 15.55, .62                               # setengah lebar, setengah tinggi, tengah, cembung
    nx, nz = 40, 26
    def sudut(u, v): q = 6.5; k = (abs(u)**q+abs(v)**q)**(1/q) or 1; f = max(abs(u), abs(v))/k; return u*f, v*f       # persegi bersudut bulat
    for sg in (-1, 1):
        V = []; 
        for i in range(nx+1):
            for j in range(nz+1): u, v = sudut(-1+2*i/nx, -1+2*j/nz); V.append((u*w, sg*(.42+_tonjol(u*w, v*h, c, (w*1.001, h*1.001))), z0+v*h))
        mesh(V, [(i*(nz+1)+j, (i+1)*(nz+1)+j, (i+1)*(nz+1)+j+1, i*(nz+1)+j+1) for i in range(nx) for j in range(nz)], bahan('papan_nyala'), G, 60)
        lambang((0, sg*.43, z0), 5.7, bahan('putih_nyala'), G, 0 if sg < 0 else 180, c, .05, (w*1.001, h*1.001))
    tepi = [sudut(*q) for q in [(-1+2*i/40, -1) for i in range(40)]+[(1, -1+2*i/28) for i in range(28)]+[(1-2*i/40, 1) for i in range(40)]+[(-1, 1-2*i/28) for i in range(28)]]; n = len(tepi); V = []
    for y, s in ((-.45, 1.0), (-.45, 1.035), (.45, 1.035), (.45, 1.0)): V += [(a*(w+(s-1)*w), y, z0+b*(h+(s-1)*w)) for a, b in tepi]
    mesh(V, [(k*n+i, k*n+(i+1) % n, ((k+1) % 4)*n+(i+1) % n, ((k+1) % 4)*n+i) for k in range(4) for i in range(n)], mat('white', .32, 0, .4), G, 40)
    pr = mat('#C6CCD3', .30, .55, .2); T.kotak(-3.3, 3.3, -.40, .40, 11.35, 12.85, pr, .07); [T.kotak(-3.34, 3.34, -.43, .43, z, z+.09, mat('#8C97A3', .35, .6), .02) for z in (11.32, 12.79)]
    for r in (0, 180): Q = empty((0, 0, 0), r, 1, G); huruf_daihatsu((0, -.41, 11.72), .76, bahan('merah_nyala'), Q, tebal=.07)
    T.jadi(G); return G

# ------------------------------------------------------------------ halaman, gerbang, jalan
def panah_lantai(loc, rot, teks):
    """lingkaran merah berpanah putih di paving"""
    G = empty(loc, rot); m = B_('cat_lantai', RED, .6); m.warna(m.mix(RED, m.ramp(m.noise(5, 6, .75), (.34, .55), (.46, 1.0)))); w = mat('#F1F1EE', .65); r = 2.3; mesh([(r*Co(2*pi*i/72), r*S(2*pi*i/72), .006) for i in range(72)], [tuple(range(72))], m.m, G)
    v, f = ring(r-.20, r-.08, 0, 72); mesh([(x, z, .009) for x, y, z in v], f, w, G); mesh([(-.26, -1.35, .010), (.26, -1.35, .010), (.26, .35, .010), (.85, .35, .010), (0, 1.55, .010), (-.85, .35, .010), (-.26, .35, .010)], [tuple(range(7))], w, G); return G
def halaman(panah=True, nama=True):
    T = Tumpuk(); b = bahan('beton'); w = mat('#E9E9E5', .7); bidang(-26.3, 34.2, -25.1, 17.45, 0, bahan('paving')); [bidang(a, c, d, e, -.01, b) for a, c in ((-60, -6.3), (6.3, 70)) for d, e in ((-28.75, -27.2), (-25.85, -25.0))]; panah and (panah_lantai((-2.8, -15.2, 0), 0, 'IN'), panah_lantai((2.8, -15.2, 0), 180, 'OUT'))
    # garis parkir: depan gedung kiri dan kanan, sisi kanan halaman
    for i in range(5): T.kotak(-17.2+2.95*i-.05, -17.2+2.95*i+.05, 4.6, 10.6, .004, .009, w, 0)
    for i in range(3): T.kotak(6.4+2.95*i-.05, 6.4+2.95*i+.05, 4.6, 10.6, .004, .009, w, 0)
    for i in range(6): T.kotak(25.6, 31.8, -19+3.2*i-.05, -19+3.2*i+.05, .004, .009, w, 0)
    for i in range(4): T.c((1.9, .22, .16), (-15.7+2.95*i, 10.9, 0), bahan('beton'), .04)
    # taman
    taman(-17.6, -5.6, 11.6, 13.0, [(-16.8+1.62*i, 12.3, 1.75-.25*(i % 2)) for i in range(7)]); taman(5.7, 14.4, 11.6, 13.0, [(6.5+1.75*i, 12.3, 1.5+.25*(i % 2)) for i in range(5)])
    nama and taman(2.3, 11.4, -10.0, -4.2, [(3.0, -9.4, 1.5), (10.7, -9.2, 2.1), (10.6, -5.0, 1.7), (3.0, -4.9, 1.6), (9.0, -9.3, 1.6), (9.2, -6.6, 1.4)])
    taman(-25.6, -20.2, -23.6, 12.6, [(-23+.9*S(3*i), -22+3.3*i, 2.3+.5*S(5*i)) for i in range(11)]); taman(11.5, 23.6, -23.8, -20.4, [(12.6+1.9*i, -22.1, 1.9+.45*(i % 2)) for i in range(6)]); taman(-18.6, -8.8, -23.8, -20.6, [(-17.7+1.75*i, -22.2, 1.8+.4*((i+1) % 2)) for i in range(5)])
    for x, y, s, k in ((-22.6, -16, 1.15, 0), (-23.4, -4, 1.3, 1), (-22.8, 8, 1.1, 0), (21.6, -22.1, 1.0, 1)): salin('pohon%d' % k, (x, y, .15), 73*x, s)
    for i in range(16): salin('semak', (-24.9+.0*i, -23+2.2*i, .2), 50*i, 1.0); 
    # tembok samping
    for x, y0, y1 in ((-26.2, -25, 34), (34.1, -25, 34)):
        T.kotak(x-.12, x+.12, y0, y1, 0, 2.6, bahan('panel'), .02); T.kotak(x-.18, x+.18, y0, y1, 2.6, 2.72, b, .02)
        for i in range(12): T.kotak(x-.2, x+.2, y0+(y1-y0)*i/11-.2, y0+(y1-y0)*i/11+.2, 0, 2.9, bahan('panel'), .02)
    # pagar besi putih pendek kiri dan kanan pintu masuk
    pg = mat('#F2F3F3', .35, .1, .3)
    for x0, x1 in ((-25.6, -5.6), (5.6, 33.6)):
        T.kotak(x0, x1, -25.15, -24.75, 0, .42, b, .03); n = round((x1-x0)/2.6)
        for i in range(n+1): x = x0+(x1-x0)*i/n; T.kotak(x-.09, x+.09, -25.04, -24.86, .4, 1.95, pg, .015); T.kotak(x-.12, x+.12, -25.07, -24.83, 1.95, 2.02, pg, .015)
        for z in (.62, 1.62, 1.78): T.kotak(x0, x1, -24.98, -24.92, z, z+.06, pg, .008)
        for i in range(round((x1-x0)/.235)): x = x0+.12+.235*i; T.kotak(x-.018, x+.018, -24.968, -24.932, .62, 1.72, pg, 0)
    for x in (-5.6, 5.6): T.kotak(x-.32, x+.32, -25.3, -24.6, 0, 2.5, bahan('panel'), .03); T.kotak(x-.38, x+.38, -25.36, -24.54, 2.5, 2.62, bahan('merah'), .02); ball(.16, (x, -24.95, 2.78), mat('#FFF4DE', .4, emit=.2+5*MALAM[0]), None, 3)
    # kerb hitam putih, selokan beton terbuka, jembatan pintu masuk, rumput tepi
    k1, k2 = mat('#E8E8E4', .7), mat('#24262A', .75); sl = bahan('selokan')
    for i in range(-46, 47):
        x = 1.05*i
        T.kotak(x-.515, x+.515, -28.75, -28.4, -.1, .24 if abs(x) > 6.4 else .07, k1 if i % 2 else k2, .03)
    for x0, x1 in ((-60, -6.4), (6.4, 70)):
        T.kotak(x0, x1, -27.35, -27.10, -1.1, .05, b, .02); T.kotak(x0, x1, -25.95, -25.70, -1.1, .05, b, .02); bidang(x0, x1, -27.2, -25.8, -.95, sl); bidang(x0, x1, -27.2, -25.8, -.86, bahan('air')); taman(x0, x1, -28.38, -27.38, tepi=False, z=.03); taman(x0, x1, -25.68, -25.18, tepi=False, z=.03)
        for i in range(12): x = x0+(x1-x0)*(i+.5)/12; T.kotak(x-.10, x+.10, -27.2, -25.8, -.12, .02, b, .02)
    bidang(-6.4, 6.4, -28.4, -25, .012, b); T.kotak(-6.45, 6.45, -28.4, -25.2, -.9, .008, b, .0); [T.kotak(-6.4, 6.4, y-.012, y+.012, .012, .016, mat('#77776F', .9), 0) for y in (-27.3, -26.2)]
    [T.kotak(sg*6.4-.12, sg*6.4+.12, -28.3, -25.3, 0, .42, k1 if q else k2, .03) for sg in (-1, 1) for q in (1,)]
    # jalan raya, garis, sisi seberang
    bidang(-140, 160, -46, -28.7, -.10, bahan('aspal')); y = mat('#E6E6E0', .7)
    for i in range(-22, 26): T.kotak(5.6*i, 5.6*i+3, -37.5, -37.3, -.099, -.090, y, 0)
    T.kotak(-140, 160, -29.3, -29.15, -.099, -.090, y, 0); T.kotak(-140, 160, -45.4, -45.25, -.099, -.090, y, 0); T.kotak(-140, 160, -46.4, -46, -.1, .12, b, .02); bidang(-140, 160, -52, -46.4, .1, bahan('beton'))
    # umbul-umbul
    O = []
    for i, (x, y_, c) in enumerate(((-18.9, -18.6, RED), (-16.4, -19.4, '#1F5FB8'), (-13.9, -19.4, RED), (12.2, -18.9, RED), (14.7, -19.4, '#1F5FB8'), (17.2, -19.4, RED))):
        cyl(.04, 5.4, (x, y_, 0), mat(PERAK, .3, .8), None, 0, n=12); cyl(.26, .12, (x, y_, 0), bahan('beton'), None, .01); F = empty((x, y_, 1.6)); N = [(.04+(.95-.18*S(pi*u))*q, .10*S(5*u+3*q), 3.7*u) for u in (k/14 for k in range(15)) for q in (0, .33, .66, 1)]
        mesh(N, [(4*k+j, 4*k+j+1, 4*k+j+5, 4*k+j+4) for k in range(14) for j in range(3)], mat(c, .7), F, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012; [lambang((.47, sg*.16, 3.0), .68, mat('white', .6), F, 0 if sg < 0 else 180, tebal=.012) for sg in (-1, 1)]; O.append(F)
    T.jadi(); return O
def papan_petunjuk(loc=(-7.0, -24.1, 0), rot=0, s=.66):
    """papan petunjuk abu tegak berbaris-baris, baris atas IN biru"""
    G = empty(loc, rot, s); T = Tumpuk(); T.kotak(-1.0, 1.0, -.35, .35, 0, .22, bahan('beton'), .03); T.kotak(-.80, .80, -.12, .12, .2, 5.3, mat('#A9B0B7', .35, .5, .2), .03); T.kotak(-.80, .80, -.125, .125, 5.12, 5.3, bahan('merah'), .02); pn = mat('#DDE1E5', .4)
    for i, (t, c, r) in enumerate((('IN', '#1F5FB8', 90), ('SHOWROOM', '#2A2F36', 90), ('SERVICE', '#2A2F36', 0), ('SPARE PART', '#2A2F36', 0), ('PARKIR', '#2A2F36', 180))):
        z = 4.05-.80*i-(.10 if i else 0); T.kotak(-.72, .72, -.15, -.11, z, z+(.86 if i == 0 else .70), pn if i else mat('#F1F4F6', .4), .008); m = mat(c, .5); text(t, .58 if i == 0 else .205, (-.18 if i == 0 else -.60, -.153, z+(.22 if i == 0 else .27)), m, G, depth=.004, bevel=0, align='CENTER' if i == 0 else 'LEFT')
        if t == 'IN' or 1: A = empty((.52 if i == 0 else .60, -.158, z+(.43 if i == 0 else .35)), 0, .30 if i == 0 else .13, G); A.rotation_euler[1] = rad(-r+90); mesh([(-.2, 0, -.8), (.2, 0, -.8), (.2, 0, .1), (.6, 0, .1), (0, 0, .9), (-.6, 0, .1), (-.2, 0, .1)], [tuple(range(7))], m, A)
    T.jadi(G); return G
def lampu_tiang(loc, rot=0):
    G = empty(loc, rot); p = mat('#F2F3F4', .35, .1, .3); cyl(.13, 9.6, (0, 0, .4), p, G, 0, n=24, r2=.075); cyl(.26, .5, (0, 0, 0), bahan('beton'), G, .03, n=24)
    for sg in (-1, 1): tube([(0, 0, 9.7), (sg*.5, 0, 10.15), (sg*1.5, 0, 10.25)], .05, p, G); box((.85, .32, .12), (sg*1.75, 0, 10.18), p, G, .04); box((.66, .24, .02), (sg*1.75, 0, 10.165), mat('#FFF1D2', .4, emit=.25+9*MALAM[0]), G, 0)
    return G

def _ac_luar():
    b = mat('#E4E6E6', .45); box((1.7, .8, 1.5), (0, 0, .15), b, None, .04); [box((.14, .8, .15), (x, 0, 0), mat('#4C5056', .7), None, 0) for x in (-.6, .6)]; cyl(.58, .02, (-.2, -.41, .90), mat('#22262B', .6), None, 0, (90, 0, 0), 40)
    for i in range(5): v, f = ring(.12+.10*i, .135+.10*i, 0, 40); mesh([(x-.2, -.44, z+.90) for x, y, z in v], f, b)
    for i in range(12): a = pi*i/6; box((.012, .01, .5), (-.2, -.436, .9), b, None, 0, (0, 30*i, 0))
    [box((.24, .01, .025), (.63, -.402, .35+.09*i), mat('#9BA1A5', .6), None, 0) for i in range(12)]
def _motor():
    """motor matik kecil: panjang 2,3, moncong ke +X"""
    k, c, p, j = mat('#17191D', .6), mat('#C21222', .28, 0, .8), mat('#C5CAD0', .3, .8), mat('#24272C', .75)
    for x in (.86, -.80): cyl(.36, .17, (x, .085, .36), k, None, .05, (90, 0, 0), 40); cyl(.22, .19, (x, .095, .36), p, None, .02, (90, 0, 0), 32); cyl(.06, .24, (x, .12, .36), k, None, .01, (90, 0, 0), 16)
    hull([(x, y, z) for x, y, z in [(.62, s*.20, .55) for s in (-1, 1)]+[(.80, s*.17, 1.12) for s in (-1, 1)]+[(.50, s*.24, 1.18) for s in (-1, 1)]+[(.45, s*.22, .50) for s in (-1, 1)]], c, None, .05); box((.75, .40, .10), (.18, 0, .42), k, None, .03)
    hull([(x, y, z) for x, y, z in [(-.15, s*.20, .42) for s in (-1, 1)]+[(-.12, s*.17, .92) for s in (-1, 1)]+[(-1.08, s*.13, 1.02) for s in (-1, 1)]+[(-1.05, s*.10, .82) for s in (-1, 1)]+[(-.60, s*.20, .55) for s in (-1, 1)]], c, None, .05); hull([(x, y, z) for x, y, z in [(-.05, s*.15, .93) for s in (-1, 1)]+[(-.12, s*.15, 1.04) for s in (-1, 1)]+[(-.95, s*.13, 1.12) for s in (-1, 1)]+[(-.98, s*.12, 1.03) for s in (-1, 1)]], j, None, .04)
    [selang([Vector((.86, s*.13, .36)), Vector((.66, s*.11, 1.0))], [.03, .03], p, None) for s in (-1, 1)]; hull([(x, y, z) for x, y, z in [(.86, s*.09, .74) for s in (-1, 1)]+[(1.12, s*.08, .66) for s in (-1, 1)]+[(.60, s*.09, .72) for s in (-1, 1)]+[(.86, s*.09, .78) for s in (-1, 1)]], c, None, .02)
    tube([(.42, -.42, 1.30), (.52, -.2, 1.32), (.58, 0, 1.28), (.52, .2, 1.32), (.42, .42, 1.30)], .028, k); hull([(x, y, z) for x in (.45, .72) for y in (-.16, .16) for z in (1.16, 1.36)], c, None, .06); box((.02, .22, .10), (.73, 0, 1.22), mat('#F4FAFF', .1, 0, 1, .5+0), None, .008); box((.03, .16, .06), (-1.09, 0, .90), mat('#A00812', .2, 0, 1), None, .01)
    for s in (-1, 1): tube([(.50, s*.28, 1.32), (.48, s*.33, 1.55)], .012, k); ball(.09, (.47, s*.35, 1.60), k, None, 3, (.35, 1.1, .75))
    tube([(-.3, -.22, .34), (-.6, -.25, .36), (-1.0, -.24, .52)], .055, mat('#4B5056', .35, .7)); tube([(0, .20, .30), (.02, .34, .02)], .02, k)
def _bajaj():
    """bajaj biru: panjang 3,6, moncong ke +X, tinggi 2,45"""
    c, k, h, p = mat('#1C63C4', .28, 0, .8), mat('#17191D', .6), mat('#16181C', .8), mat('#C5CAD0', .3, .8); kc = mat('#10181E', .06, 0, .6); kn = mat('#F2B51C', .35, 0, .5)
    for x, y in ((1.45, 0), (-1.05, .72), (-1.05, -.72)): cyl(.32, .20, (x, y+.10, .32), k, None, .05, (90, 0, 0), 40); cyl(.18, .22, (x, y+.11, .32), p, None, .02, (90, 0, 0), 28)
    U = lambda x, w, z: [(x, s*w, z) for s in (-1, 1)]
    hull(U(1.62, .20, .55)+U(1.72, .24, .85)+U(1.42, .46, 1.18)+U(.85, .70, .38)+U(.85, .74, 1.14)+U(1.35, .32, .42), c, None, .07); box((1.7, 1.42, .16), (.0, 0, .30), c, None, .04); hull(U(-.35, .80, .34)+U(-.35, .82, 1.12)+U(-1.62, .76, 1.14)+U(-1.72, .72, .52)+U(-1.5, .74, .36), c, None, .07)
    hull(U(.98, .66, 2.12)+U(.80, .62, 2.36)+U(-.3, .68, 2.46)+U(-1.5, .66, 2.32)+U(-1.70, .68, 2.02)+U(-1.6, .72, 1.95)+U(.9, .70, 2.02), h, None, .06); hull(U(-1.62, .74, 1.10)+U(-1.72, .70, 1.12)+U(-1.60, .70, 2.05)+U(-1.70, .67, 2.05), h, None, .02)
    mesh([(1.40, -.56, 1.17), (1.40, .56, 1.17), (1.02, .60, 2.06), (1.02, -.60, 2.06)], [(0, 1, 2, 3)], kc, None).modifiers.new('t', 'SOLIDIFY').thickness = .02; mesh([(-1.735, -.38, 1.42), (-1.735, .38, 1.42), (-1.70, .36, 1.88), (-1.70, -.36, 1.88)], [(0, 1, 2, 3)], kc, None).modifiers.new('t', 'SOLIDIFY').thickness = .02
    for s in (-1, 1): selang([Vector((1.42, s*.58, 1.14)), Vector((1.00, s*.64, 2.10))], [.04]*2, h, None); selang([Vector((-.40, s*.78, 1.10)), Vector((-.42, s*.70, 2.06))], [.04]*2, h, None); box((.55, .02, .08), (-1.0, s*.80, .95), kn, None, .005); ball(.11, (1.60, s*.33, .98), mat('#F4FAFF', .1, 0, 1, .4), None, 3, (.7, 1, 1)); box((.02, .16, .12), (-1.735, s*.56, .80), mat('#A00812', .2, 0, 1), None, .01); tube([(1.35, s*.55, 1.25), (1.42, s*.82, 1.35)], .014, k); box((.05, .16, .22), (1.42, s*.88, 1.28), k, None, .02)
    box((.60, 1.30, .22), (-.95, 0, .72), h, None, .06); box((.18, 1.30, .62), (-1.35, 0, .85), h, None, .06); box((.45, .52, .20), (.22, 0, .72), h, None, .05); box((.02, .62, .14), (1.715, 0, .60), mat('white', .5), None, .005)
def _rumah(seed):
    """rumah atau ruko tetangga"""
    def f():
        R = random.Random(seed); T = Tumpuk(); d, j = bahan('dinding_kota'), bahan('jendela_kota'); w, l = R.uniform(8, 11), R.uniform(9, 13); n = (1, 2, 1, 3, 2)[seed % 5]; h = 4.2*n; T.kotak(-w/2, w/2, -l/2, l/2, 0, h, d, .04)
        for q in range(n):
            for sg in (-1, 1):
                for i in range(3): x = -w/3+w/3*i; T.kotak(x-1.05, x+1.05, sg*l/2-.06, sg*l/2+.06, 4.2*q+1.1, 4.2*q+3.1, mat('#F0F0EC', .6), .01); T.kotak(x-.92, x+.92, sg*l/2-.08, sg*l/2+.08, 4.2*q+1.22, 4.2*q+2.98, j, 0)
                for i in range(3): y = -l/3+l/3*i; T.kotak(sg*w/2-.06, sg*w/2+.06, y-.9, y+.9, 4.2*q+1.1, 4.2*q+3.0, j, 0)
            if q: T.kotak(-w/2-.1, w/2+.1, -l/2-.5, l/2+.2, 4.2*q-.15, 4.2*q+.1, mat('#E9E8E3', .7), .02)
        if n < 3: e = .9; mesh([(sx*(w/2+e), sy*(l/2+e), h-.05) for sx in (-1, 1) for sy in (-1, 1)]+[(0, -l/2+w*.28, h+w*.30), (0, l/2-w*.28, h+w*.30)], [(0, 4, 5, 1), (2, 3, 5, 4), (0, 2, 4), (1, 5, 3), (0, 1, 3, 2)], bahan('genteng'))
        else: T.kotak(-w/2, w/2, -l/2, -l/2+.2, h, h+.9, d, .02); T.kotak(-w/2, w/2, l/2-.2, l/2, h, h+.9, d, .02); T.kotak(-w/2, -w/2+.2, -l/2, l/2, h, h+.9, d, .02); T.kotak(w/2-.2, w/2, -l/2, l/2, h, h+.9, d, .02); cyl(.9, 1.7, (w/4, l/4, h+.6), mat('#E07A1C', .5), None, .06); T.kotak(w/4-.9, w/4+.9, l/4-.9, l/4+.9, h, h+.6, mat('#9A9C9C', .8), .02)
        T.jadi()
    return f
def lingkungan(kota=True):
    """tetangga kiri-kanan, seberang jalan, pepohonan, dan (kota) atap-atap di kejauhan untuk pandangan drone"""
    bidang(-420, 420, -420, -51.9, -.02, bahan('lahan')); bidang(-420, -26.2, -25.2, 420, -.02, bahan('lahan')); bidang(34.1, 420, -25.2, 420, -.02, bahan('lahan')); bidang(-26.2, 34.1, 17.4, 420, -.015, bahan('beton')); [bidang(a, b, -28.4, -25, -.02, bahan('lahan')) for a, b in ((-420, -60), (70, 420))]; [bidang(a, b, -46, -28.7, -.11, bahan('aspal')) for a, b in ((-420, -139), (159, 420))]
    R = random.Random(12)
    for i in range(5): contoh('rumah%d' % i, _rumah(i))
    for i in range(11): salin('rumah%d' % ((i*3+1) % 5), (-66+13.2*i, -61.5+R.uniform(-1, 1), 0), 180, 1)
    for x, k, y in ((-36, 3, -8), (-36, 1, 8), (-37, 4, 24), (45, 4, -9), (45, 3, 7), (46, 1, 23)): salin('rumah%d' % k, (x, y, 0), 90 if x < 0 else -90)
    for x, y, s, k in ((-30, -18, 1.4, 0), (-30.5, 16, 1.5, 1), (38, -19, 1.3, 1), (39.5, 15, 1.35, 0), (-22, 39, 1.7, 0), (-12, 41, 1.9, 1), (-2, 40, 1.6, 0), (9, 41, 1.8, 1), (19, 39.5, 1.6, 0), (29, 41, 1.9, 1), (-42, -50, 1.5, 0), (-22, -50.5, 1.4, 1), (4, -50.3, 1.5, 0), (24, -50.5, 1.35, 1), (46, -50, 1.5, 0)): salin('pohon%d' % k, (x, y, 0), 61*x, s)
    if kota:
        for i in range(-13, 14):
            for j in range(3, 17):
                x, y = 14.5*i+R.uniform(-1.2, 1.2), 14.8*j+R.uniform(-1, 1)+6
                if j % 4 == 0 or i % 5 == 0: k = R.random(); k < .8 and salin('pohon%d' % (i % 2), (x, y+R.uniform(-4, 4), 0), 50*i+j, R.uniform(1.1, 1.8)); continue
                salin('rumah%d' % R.randrange(5), (x, y, 0), R.choice((0, 180, 90)), R.uniform(.85, 1.1)); R.random() < .5 and salin('pohon%d' % (j % 2), (x+7.2, y+R.uniform(-5, 5), 0), 80*j, R.uniform(.9, 1.4))
        for i in list(range(-13, -2))+list(range(4, 14)):
            for j in range(3): salin('rumah%d' % R.randrange(5), (14.5*i-(6 if i < 0 else 0)+4, -14+15*j, 0), R.choice((90, -90)), R.uniform(.9, 1.1))
def listrik(kabel=True):
    """tiang listrik tepi jalan dan sedikit kabel melintang di depan (tidak di atas halaman)"""
    b = bahan('beton'); X = (-36, -15.5, 36); h = 15.2
    for x in X: cyl(.20, h, (x, -28.0, 0), b, None, 0, n=20, r2=.13); box((2.4, .14, .14), (x, -28.0, h-1.0), mat('#5B6268', .5, .6), None, .01); [cyl(.06, .22, (x+q, -28.0, h-.86), mat('#7A3B22', .3, 0, .5), None, .01, n=12) for q in (-1, 0, 1)]
    if not kabel: return
    k = mat('#1A1C20', .6)
    for dz, dy, s in ((0, 0, .8), (-.5, .1, .9), (-1.3, -.1, 1.0)):
        for a, b_ in zip((-90,)+X, X+(110,)): tube([(a+(b_-a)*i/12, -28.0+dy, h-.7+dz-4*s*(i/12)*(1-i/12)) for i in range(13)], .022, k, None, False, False)

# ------------------------------------------------------------------ cahaya dan langit
def langit(suasana):
    s = bpy.context.scene; w = bpy.data.worlds.new('langit'); s.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); N = lambda x, **k: (lambda o: ([setattr(o, a, v) for a, v in k.items()], o)[1])(t.nodes.new('ShaderNode'+x)); L = t.links.new
    tc = N('TexCoord'); sx = N('SeparateXYZ'); L(tc.outputs['Generated'], sx.inputs[0]); r = N('ValToRGB'); L(sx.outputs[2], r.inputs[0]); e = r.color_ramp
    E = dict(siang=((0, '#B9DCF5'), (.10, '#8CC6F1'), (.35, '#58A6E6'), (.9, '#2E7ACC')), sore=((0, '#FFB574'), (.06, '#F39A7C'), (.17, '#9C86B4'), (.36, '#4A6DB2'), (.9, '#1C3A80')), emas=((0, '#FFD08A'), (.05, '#FFB46C'), (.15, '#E8A08C'), (.30, '#8E93BE'), (.55, '#4A74B8'), (.9, '#2A509A')), malam=((0, '#33456E'), (.10, '#1E2F5A'), (.35, '#101C40'), (.9, '#070D22')))[suasana]
    for i, (p, c) in enumerate(E): x = e.elements[i] if i < 2 else e.elements.new(p); x.position = p; x.color = (*lin(c), 1)
    # awan tipis bersih, tidak menutupi langit
    d = N('VectorMath', operation='DIVIDE'); cb = N('CombineXYZ'); ad = N('Math', operation='ADD'); ad.inputs[1].default_value = .16; L(sx.outputs[2], ad.inputs[0]); [L(ad.outputs[0], cb.inputs[i]) for i in range(3)]; L(tc.outputs['Generated'], d.inputs[0]); L(cb.outputs[0], d.inputs[1]); mp = N('Mapping'); mp.inputs['Location'].default_value = (3.1, .6, 0); mp.inputs['Scale'].default_value = (.62, 1.0, 1.5); L(d.outputs[0], mp.inputs[0]); n = N('TexNoise'); n.inputs['Scale'].default_value = 1.15; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .52; n.inputs['Distortion'].default_value = .12; L(mp.outputs[0], n.inputs['Vector'])
    f = N('ValToRGB'); L(n.outputs[0], f.inputs[0]); f.color_ramp.elements[0].position = .555; f.color_ramp.elements[0].color = (0, 0, 0, 1); f.color_ramp.elements[1].position = .70; q = dict(siang=.92, sore=.55, emas=.75, malam=.25)[suasana]; f.color_ramp.elements[1].color = (q, q, q, 1); m = N('MixRGB'); L(f.outputs[0], m.inputs[0]); L(r.outputs[0], m.inputs[1]); m.inputs[2].default_value = (*lin(dict(siang='#FFFFFF', sore='#FFB294', emas='#FFC792', malam='#3A4A74')[suasana]), 1)
    lp, b1, b2, mx, ou = N('LightPath'), N('Background'), N('Background'), N('MixShader'), N('OutputWorld'); k = dict(siang=(.98, .95), emas=(1.0, .62), sore=(.95, 1.05), malam=(1.0, 1.0))[suasana]; L(m.outputs[0], b1.inputs[0]); b1.inputs[1].default_value = k[0]
    hs = N('HueSaturation'); hs.inputs['Saturation'].default_value = .30; L(m.outputs[0], hs.inputs['Color']); L(hs.outputs[0], b2.inputs[0]); b2.inputs[1].default_value = k[1]; suasana == 'emas' and (t.links.remove(b2.inputs[0].links[0]), setattr(b2.inputs[0], 'default_value', (*lin('#8FB0F0'), 1)))                     # cahaya isi dibuat lebih netral supaya putih tetap putih
    mxr = N('Math', operation='MAXIMUM'); L(lp.outputs['Is Camera Ray'], mxr.inputs[0]); L(lp.outputs['Is Glossy Ray'], mxr.inputs[1]); L(mxr.outputs[0], mx.inputs[0]); L(b2.outputs[0], mx.inputs[1]); L(b1.outputs[0], mx.inputs[2]); L(mx.outputs[0], ou.inputs[0])
def cahaya_dealer(suasana):
    langit(suasana); M = MALAM[0]
    def mentari(e, col, arah, sudut=.6): l = bpy.data.lights.new('mentari', 'SUN'); l.energy = e; l.color = lin(col); l.angle = rad(sudut); o = bpy.data.objects.new('mentari', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(arah).to_track_quat('-Z', 'Y').to_euler()
    if suasana == 'siang': mentari(4.1, '#FFF3E2', (.62, .80, -.95))
    elif suasana == 'emas': mentari(5.0, '#FFBC7C', (.64, .68, -.42), .9)          # senja keemasan: matahari rendah dari kiri depan, bayangan dingin
    elif suasana == 'sore': mentari(.55, '#FFA06A', (.9, .35, -.28), 3)
    else: mentari(.10, '#9DB6F0', (.5, .8, -1), 2)
    def persegi(loc, sx, sy, e, col='#FFF3E0', ke=None):
        o = lampu_area(loc, sx, e, col, ke); o.data.shape = 'RECTANGLE'; o.data.size_y = sy; o.visible_camera = False; o.visible_glossy = False; return o
    K = .0 if suasana == 'siang' else 1
    persegi((-1.5, 23.5, 4.45), 27, 7, 900 if not K else 1500); persegi((-.5, 16.6, 8.8), 28, 3.6, 1250 if not K else 1900); persegi((-.5, 23.5, 8.8), 26, 7, 900 if not K else 1300); persegi((23.5, 25, 6.5), 11, 13, 700 if not K else 900, '#FFF8EC')
    if not K: persegi((24, 13.3, 4.55), 13, 6, 260, '#FFF8EC')
    if K:
        persegi((0, Y0-1.9, 4.42), 9.6, 3, 420, '#FFEBCB'); persegi((24, 13.3, 4.55), 13, 6, 420, '#FFEBCB')
        for x, y in LAMPU:
            for sg in (-1, 1): persegi((x+sg*1.75, y, 10.1), .7, .3, 1500 if suasana == 'malam' else 350 if suasana == 'emas' else 1200, '#FFE3B4')
        for x in (-12.5, -6.5, 5, 11): persegi((x, Y0-3.4, 8.6), 1.2, .4, 90, '#FFF4E4', (x*1.0, Y0-.4, 10.6))            # sorot ke panel atas
        persegi((5.3, -11.5, .6), 1.5, 1.0, 700, '#FFF4E4', (5.3, -7.4, 14)); [persegi((x, -37, 12), 1.4, .6, 1800, '#FFD9A0') for x in (-22, 14)]
    v = bpy.context.scene.view_settings; bpy.context.scene.display_settings.display_device = 'sRGB'; v.view_transform = 'Khronos PBR Neutral'; v.look = 'None'; v.exposure = dict(siang=0.0, emas=-.05, sore=.35, malam=.5)[suasana]; v.use_curve_mapping = True; c = v.curve_mapping.curves[3]          # lengkung film: hitam pekat, detail bayangan tetap ada
    for x, y in ((.10, .075), (.30, .285), (.72, .775)): c.points.new(x, y)
    v.curve_mapping.update()
LAMPU = ((-19.0, -12), (-19.0, 2.5), (15.8, -12), (23.6, 4.0))

# ------------------------------------------------------------------ rakitan
PARKIR = [('sigra_abu', -15.7, 7.4, 90), ('ayla_merah', -12.75, 7.5, 90), ('sigra_putih', -6.85, 7.4, -90), ('van_putih', 28.7, -17.4, 180), ('sigra_putih', 28.7, -11.0, 180), ('sigra_abu', 28.7, -7.8, 0), ('ayla_merah', 10.8, 7.5, 90)]
def muka(suasana='siang', mobil=True, kabel=True, kota=True, heli=False, panah=True, nama=True):
    reset(); _BH.clear(); MALAM[0] = dict(siang=0, emas=.55, sore=.8, malam=1)[suasana]; kabel = kabel and not heli
    for n in WARNA_MOBIL: siapkan_mobil(n)
    for n, f in (('cemara', _cemara), ('pohon0', _pohon(2)), ('pohon1', _pohon(5)), ('semak', _semak), ('rumput', _rumput), ('ac_luar', _ac_luar), ('motor', _motor), ('bajaj', _bajaj)): contoh(n, f); padat(n) if n in ('ac_luar', 'motor', 'bajaj') else None
    gedung(); isi_showroom(); sayap(); O = halaman(panah, nama); papan_promo((17.0, 6.6, 0), 0); nama and tiang_nama(); papan_petunjuk(); [lampu_tiang((x, y, 0), 90 if x < 0 else 90) for x, y in LAMPU]; lingkungan(kota); listrik(kabel); M = []
    if mobil:
        for n, x, y, r in PARKIR:
            if heli and math.dist((x, y), TITIK['heli'][:2]) < 10.5: continue
            M.append(salin(n, (x, y, 0), r, 1.38))
        salin('bajaj', (7.6, -13.2, 0), 200, 1.38)
    cahaya_dealer(suasana)
    def gerak(t):
        for i, F in enumerate(O): F.rotation_euler[2] = rad(8*S(2.2*t+i))
    gerak(1.); return dict(titik=TITIK, gerak=gerak, mobil=M)
def kamera(dari, ke, lensa=27, geser=0):
    """kamera tegak lurus lantai bila dari.z = ke.z; geser menaikkan bingkai tanpa memiringkan garis gedung"""
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); c.lens = lensa; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_end = 900; c.shift_y = geser; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o; o.location = dari; o.rotation_euler = (Vector(ke)-Vector(dari)).to_track_quat('-Z', 'Y').to_euler(); return o
def gambar(path, w=1080, h=1920, spp=48):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 7; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 6; c.caustics_reflective = c.caustics_refractive = False; s.render.use_persistent_data = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.filepath = os.path.abspath(path); s.render.image_settings.file_format = 'PNG'; t = time.time(); bpy.ops.render.render(write_still=True); print(f'{path}: {time.time()-t:.1f} detik')
def dio_skala():
    """Dio di titik 'tokoh' melambai, ukuran acuan"""
    D = Tokoh('dio', TITIK['tokoh'][:3], -4, 1.5); D.pose(ki=(-.56, -.16, 1.42), siku_ki=(-.4, 0, -1), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), mulut='tawa', kepala_rot=(0, -4, 6), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); return D
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[2]) if len(A) > 2 else 540; spp = int(A[3]) if len(A) > 3 else 18; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','): t = time.time(); muka('sore' if n == 'malam' else 'siang'); n == 'dio' and dio_skala(); print(f'bangun {time.time()-t:.1f} detik'); kamera(*KAM[n]); gambar(f'{A[0]}/{n}.png', w, w*16//9, spp)
