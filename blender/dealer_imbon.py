"""Set 3D dealer Astra Daihatsu Pontianak Imam Bonjol ("Daihatsu Imbon") untuk Seri Sales: muka gedung melengkung, halaman lapang tempat helikopter mendarat.
Semua dibuat dari kode; acuan bentuk dari foto pemilik. Poster dan spanduk buatan sendiri (dealer_imbon_aset.py).

    from dealer_imbon import *
    S = muka('siang')                         # 'siang' | 'sore' (senja, lampu menyala) | 'malam'
    D = Tokoh('dio', S['titik']['dio'], 0, 1.5)
    kamera_set('siang'); gambar('a.png', 540, 960, 18)
    python dealer_imbon.py <folder> siang,malam,atas,dio[,lebar] [lebar_px] [sampel]

SKALA    1 meter set = 1,38 satuan dunia (SK). Mobil mobil_*.py dipasang dengan scale=1.38, tokoh skala 1.5, sama seperti Seri Sales.
SUMBU    muka gedung menghadap -Y (kamera dari -Y), lantai halaman z = 0. (0, 0, 0) = tengah halaman = tengah area pendaratan.
TITIK    (satuan dunia, ada di S['titik']):
  heli          (0, 0, 0)       TITIK PENDARATAN, moncong ke arah mana saja. Jari-jari bebas 15 satuan (HELI['jari'] = 10,9 m), jadi muat helikopter
                                2,5 x panjang Sigra (14,2 satuan ujung ke ujung baling-baling) dengan sisa 7,9 satuan di tiap sisi.
                                Tinggi bebas: tidak terbatas; di dalam tabung itu tidak ada kabel, tembok, tiang, atau spanduk.
                                Jalur turun aman: tegak lurus dari atas, atau dari jalan raya (arah -Y). Bibir atap gedung 14,4 (lampu sorot 15,1); dinding tetangga 17,6.
  dio           (0, -2.8, 0)    tokoh utama di halaman; sekitarnya kosong
  pintu         (0, 16.9, .19)  depan pintu masuk, di bawah kanopi        dalam   (0, 21.5, .18)  di dalam showroom
  bengkel       (-20.3, 19, 0)  mulut bengkel                             pinggir (13.1, 12.4, 0) tempat aman menonton helikopter turun
  mobil_datang  (-3, -15.5, 0)  mobil masuk dari jalan (rot 90 = menghadap gedung)       jalan  (0, -30, 0)  lajur jalan raya
BENDA RINGAN (objek terpisah, boleh dianimasikan): S['umbul'] = kain umbul-umbul (titik putar di tiang, kain ke arah +X lokal), S['spanduk'] = kain spanduk
  besar (kisi rapat, bisa digelombangkan), S['daun'] = daun kering di lantai, S['semak'] = rumpun semak. Semua tiang dan rangka tetap diam."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruang import *
from dealer_imbon_aset import logo_poligon
from collections import defaultdict
SK = 1.38; TEX_ = HERE+'/tex_imbon/'; ME_ = '#D60A1E'
HELI = dict(tengah=(0, 0, 0), jari=15.0, tinggi=None)
TITIK = dict(heli=(0, 0, 0), dio=(0, -2.8, 0), pintu=(0, 16.9, .19), dalam=(0, 21.5, .18), bengkel=(-20.3, 19, 0), pinggir=(13.1, 12.4, 0), mobil_datang=(-3, -15.5, 0), jalan=(0, -30, 0))
RL, Y0 = 26.0, 13.0                                                       # jari-jari lengkung muka (m), y titik paling depan
def L_(s, d=0, z=0): a = s/RL; return ((RL+d)*S(a), Y0+RL-(RL+d)*Co(a), z)   # s = jarak sepanjang lengkung, d = maju ke depan
# ================================================================ bahan
class B_:
    """penyusun node singkat"""
    def __init__(s, nama): s.m = bpy.data.materials.new(nama); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.I = s.b.inputs; s._p = None
    def n(s, t, **k): x = s.t.nodes.new('ShaderNode'+t); [setattr(x, a, v) for a, v in k.items()]; return x
    def l(s, a, b): s.t.links.new(a, b)
    def pos(s, sk=(1, 1, 1)):
        s._p = s._p or s.n('NewGeometry').outputs['Position']; q = s.n('Mapping'); q.inputs['Scale'].default_value = sk; s.l(s._p, q.inputs[0]); return q.outputs[0]
    def noise(s, sk, det=4, r=.55, mul=(1, 1, 1)): x = s.n('TexNoise'); s.l(s.pos(mul), x.inputs['Vector']); x.inputs['Scale'].default_value = sk; x.inputs['Detail'].default_value = det; x.inputs['Roughness'].default_value = r; return x.outputs[0]
    def peta(s, f, a, b, c, d): x = s.n('MapRange'); s.l(f, x.inputs[0]); [setattr(x.inputs[i+1], 'default_value', v) for i, v in enumerate((a, b, c, d))]; return x.outputs[0]
    def _isi(s, v, i): s.l(v, i) if hasattr(v, 'links') else setattr(i, 'default_value', (*lin(v), 1) if isinstance(v, str) else (v, v, v, 1) if i.type == 'RGBA' and isinstance(v, (int, float)) else v)
    def campur(s, f, a, b, mode='MIX'): x = s.n('Mix', data_type='RGBA', blend_type=mode); s._isi(f, x.inputs[0]); s._isi(a, x.inputs[6]); s._isi(b, x.inputs[7]); return x.outputs[2]
    def kali(s, a, b): return s.campur(1.0, a, b, 'MULTIPLY')
    def timbul(s, h, kuat, jarak=.02): u = s.n('Bump'); u.inputs['Strength'].default_value = kuat; u.inputs['Distance'].default_value = jarak; s.l(h, u.inputs['Height']); s.l(u.outputs[0], s.I['Normal'])
    def mat(s, op, a, b): x = s.n('Math', operation=op); s._isi(a, x.inputs[0]); s._isi(b, x.inputs[1]); return x.outputs[0]
_B = {}
def bh(nama, col='#FFFFFF', rough=.5, metal=0, coat=0, emit=0, ecol=None, noda=0, tetes=0, kaki=0, bump=None, tint=False, tex=None, spec=None, rv=0):
    """bahan: noda = bercak besar, tetes = bekas air hujan, kaki = kusam di dekat tanah, tint = warna per bagian, tex = gambar (UV)"""
    if nama in _B: return _B[nama]
    q = B_('imb_'+nama); I = q.I; c = col
    if tex: t = q.n('TexImage'); t.image = bpy.data.images.load(TEX_+tex, check_existing=True); q.l(q.n('UVMap').outputs[0], t.inputs[0]); c = t.outputs[0]
    if tint: c = q.kali(c, q.n('VertexColor', layer_name='Col').outputs[0])
    if noda: c = q.kali(c, q.peta(q.noise(.34, 5, .6), .32, .68, 1-noda, 1+noda*.15))
    if tetes: c = q.kali(c, q.peta(q.noise(1.5, 4, .6, (1, 1, .07)), .45, .72, 1, 1-tetes))
    if kaki: z = q.n('SeparateXYZ'); q.l(q.pos(), z.inputs[0]); c = q.kali(c, q.peta(q.mat('ADD', z.outputs[2], q.noise(1.1, 3)), .35, 1.7, 1-kaki, 1))
    q._isi(c, I['Base Color']); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .04
    if rv: q.l(q.peta(q.noise(.8, 4), .3, .7, rough-rv, rough+rv), I['Roughness'])
    if spec is not None: I['Specular IOR Level'].default_value = spec
    if bump: q.timbul(q.noise(bump[0], 3, .6), bump[1], .02)
    if emit: q._isi(c if tex else (ecol or col), I['Emission Color']); I['Emission Strength'].default_value = emit
    _B[nama] = q.m; return q.m
def siapkan_bahan(N):
    """N = kekuatan lampu 0..1"""
    _B.clear(); K = {}; K['acp'] = bh('acp', '#D6DADF', .36, .35, .15, tint=True, tetes=.10, rv=.06); K['celah'] = bh('celah', '#15181C', .6); K['perak'] = bh('perak', '#C9CED4', .28, .8); K['abu'] = bh('abu', '#A9B0B8', .38, .35, .1, tetes=.12); K['soffit'] = bh('soffit', '#E9ECEE', .55)
    K['putih'] = bh('putih', '#EDEFF0', .6, noda=.07, tetes=.12, kaki=.18); K['kusam'] = bh('kusam', '#CFCDC4', .85, noda=.32, tetes=.38, kaki=.42, bump=(9, .35)); K['tetangga'] = bh('tetangga', '#C3C8CC', .75, noda=.12, tetes=.22, kaki=.2, bump=(12, .12)); K['tetangga2'] = bh('tetangga2', '#E6E8E8', .7, noda=.08, tetes=.2)
    K['merah'] = bh('merah', ME_, .30, 0, .5, .35*N, ME_); K['huruf'] = bh('huruf', ME_, .32, 0, .4, .12+.55*N, '#E00A1E'); K['hurufp'] = bh('hurufp', '#23282F', .4); K['kotakp'] = bh('kotakp', '#F6F7F8', .4, 0, .2, .42*N, '#FFFFFF'); K['papan'] = bh('papan', '#E4E8EC', .30, .35, .3, .36*N, '#F4F8FF')
    K['biru'] = bh('biru', '#0B4FA8', .4, 0, .3, .7*N, '#0B4FA8'); K['tulis'] = bh('tulis', '#FFFFFF', .4, 0, 0, 1.4*N+.05); K['hitam'] = bh('hitam', '#0E1013', .5); K['karet'] = bh('karet', '#17181A', .85)
    K['lampu'] = bh('lampu', '#FFF6E6', .4, emit=2.5+14*N, ecol='#FFEBCB'); K['led'] = bh('led', '#FFFFFF', .4, emit=.15+9*N, ecol='#FFF3E0'); K['lampuin'] = bh('lampuin', '#FFF6E6', .4, emit=7+3*N, ecol='#FFF1DA')
    K['lantaiin'] = bh('lantaiin', '#DCD2C2', .07, spec=.7); K['dindingin'] = bh('dindingin', '#F1EFEA', .7); K['bengkelin'] = bh('bengkelin', '#8C9298', .8, noda=.2); K['lantaibk'] = bh('lantaibk', '#5B6066', .45, noda=.3); K['trotoar'] = bh('trotoar', '#B7B1A6', .85, noda=.2, tint=True, bump=(14, .3))
    K['marka'] = bh('marka', '#E9E7DF', .7, noda=.25); K['kuning'] = bh('kuning', '#E9B21E', .6, noda=.2); K['tanah'] = bh('tanah', '#6F6A4A', .95, noda=.35); K['batang'] = bh('batang', '#5B4636', .9, bump=(9, .6)); K['ac'] = bh('ac', '#E3E3DC', .5, noda=.12); K['kisi'] = bh('kisi', '#4A4F55', .5, .4); K['pipa'] = bh('pipa', '#E8E9E6', .4, tetes=.15); K['atapdak'] = bh('atapdak', '#A9ABA8', .9, noda=.3, bump=(6, .3)); K['kabinet'] = bh('kabinet', '#C41C22', .35, .1, .4); K['dongkrak'] = bh('dongkrak', '#1D5FAE', .4, .1, .3); K['toren'] = bh('toren', '#E0702A', .45, noda=.1)
    # beton halaman: krem tua, bercak, butiran, noda oli
    q = B_('imb_beton'); c = q.kali('#D2C2A2', q.n('VertexColor', layer_name='Col').outputs[0]); c = q.kali(c, q.peta(q.noise(.20, 5, .62), .33, .67, .70, 1.10)); c = q.kali(c, q.peta(q.noise(1.7, 5, .65), .35, .72, 1.06, .78)); c = q.kali(c, q.peta(q.noise(34, 2, .7), .3, .7, .84, 1.12)); c = q.campur(q.peta(q.noise(.62, 3, .5, (1, 1.2, 1)), .655, .73, 0, .55), c, '#4A443A'); q._isi(c, q.I['Base Color']); q.l(q.peta(q.noise(1.1, 4), .3, .7, .62, .9), q.I['Roughness']); q.timbul(q.noise(26, 4, .7), .32, .02); K['beton'] = q.m
    q = B_('imb_aspal'); c = q.kali('#4B4E52', q.peta(q.noise(.3, 5, .6), .35, .68, .72, 1.15)); c = q.kali(c, q.peta(q.noise(30, 2, .7), .3, .7, .7, 1.3)); q._isi(c, q.I['Base Color']); q.I['Roughness'].default_value = .85; q.timbul(q.noise(30, 2, .7), .5, .02); K['aspal'] = q.m
    # daun: tembus cahaya sedikit, warna beda per rumpun
    for nm, a, b in (('daun', '#2C5A1C', '#6E9A34'), ('daun2', '#264E22', '#4F8436'), ('rumput', '#55702A', '#9AA046')):
        q = B_('imb_'+nm); o = q.n('ObjectInfo').outputs['Random']; c = q.campur(q.peta(q.noise(3, 2), .35, .65, 0, 1), a, b); c = q.kali(c, q.peta(o, 0, 1, .72, 1.2)); q._isi(c, q.I['Base Color']); q.I['Roughness'].default_value = .5; tr = q.n('BsdfTranslucent'); q.l(q.kali(c, '#FFF7A0'), tr.inputs[0]); mx = q.n('MixShader'); mx.inputs[0].default_value = .30; q.l(q.b.outputs[0], mx.inputs[1]); q.l(tr.outputs[0], mx.inputs[2]); q.l(mx.outputs[0], q.t.nodes['Material Output'].inputs[0]); K[nm] = q.m
    # atap seng gelombang rumah sekitar
    q = B_('imb_seng'); c = q.kali(q.n('VertexColor', layer_name='Col').outputs[0], q.peta(q.noise(.5, 5, .65), .35, .7, 1.1, .62)); q._isi(c, q.I['Base Color']); q.I['Roughness'].default_value = .55; w = q.n('TexWave', bands_direction='X'); q.l(q.n('UVMap').outputs[0], w.inputs['Vector']); w.inputs['Scale'].default_value = 1.6; q.timbul(w.outputs[1], .28, .02); K['seng'] = q.m
    # kaca bening lantai dasar: tembus, pantulan naik di sudut miring, tidak menggelapkan matahari
    q = B_('imb_kaca'); t = q.n('BsdfTransparent'); t.inputs[0].default_value = (.80, .90, .91, 1); g = q.n('BsdfGlossy'); g.inputs['Color'].default_value = (.96, .98, 1, 1); g.inputs['Roughness'].default_value = .015; w = q.n('LayerWeight'); w.inputs[0].default_value = .30; f = q.mat('ADD', q.mat('MULTIPLY', w.outputs[0], .75), .07 if N < .5 else .03); lp = q.n('LightPath'); f = q.mat('MULTIPLY', f, q.mat('SUBTRACT', 1.0, lp.outputs['Is Shadow Ray'])); mx = q.n('MixShader'); q.l(f, mx.inputs[0]); q.l(t.outputs[0], mx.inputs[1]); q.l(g.outputs[0], mx.inputs[2]); q.l(mx.outputs[0], q.t.nodes['Material Output'].inputs[0]); K['kaca'] = q.m
    # kaca biru lantai dua: memantulkan langit; malam sebagian ruang menyala
    q = B_('imb_kacabiru'); q._isi('#0A2E5E', q.I['Base Color']); q.I['Roughness'].default_value = .05; q.I['Coat Weight'].default_value = .6; v = q.n('VertexColor', layer_name='Col').outputs[0]; q._isi(q.kali(v, '#FFD79A'), q.I['Emission Color']); q.I['Emission Strength'].default_value = 1.5*N; g = q.n('BsdfGlossy'); g.inputs['Color'].default_value = (*lin('#8CC0F2'), 1); g.inputs['Roughness'].default_value = .012; mx = q.n('MixShader'); mx.inputs[0].default_value = .66 if N < .5 else .45; q.l(q.b.outputs[0], mx.inputs[1]); q.l(g.outputs[0], mx.inputs[2]); q.l(mx.outputs[0], q.t.nodes['Material Output'].inputs[0]); K['kacabiru'] = q.m
    return K
# ================================================================ perakit geometri: semua yang diam digabung per bahan
_t = None
def _pola():
    """segitiga kotak bertepi miring, dihitung sekali"""
    global _t
    if _t is None:
        P = [(sx*(1-.1*(a != 0)), sy*(1-.1*(a != 1)), sz*(1-.1*(a != 2))) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1) for a in range(3)]; bm = bmesh.new(); vs = [bm.verts.new(p) for p in P]; bm.verts.index_update(); bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.dissolve_limit(bm, angle_limit=.01, verts=bm.verts, edges=bm.edges); _t = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free()
    return _t
class Rakit:
    def __init__(s, G, K): s.G, s.K, s.D = G, K, defaultdict(lambda: ([], [], [], []))
    def muka(s, V, F, m, warna=(1, 1, 1), uv=None):
        """V titik, F bidang; warna satu untuk semua atau satu per titik; uv satu per titik"""
        v, f, c, u = s.D[m]; k = len(v); v += [tuple(p) for p in V]; f += [tuple(k+i for i in q) for q in F]; c += list(warna) if isinstance(warna, list) else [warna]*len(V); u += uv or [(0, 0)]*len(V)
    def kotak(s, uk, loc, m, rot=0, c=.012, warna=(1, 1, 1), M=None):
        """uk = ukuran, loc = tengah alas, c = lebar tepi miring"""
        x, y, z = uk[0]/2, uk[1]/2, uk[2]/2; c = min(c, .4*min(x, y, z)*2); M = M or Matrix.Translation(loc)@Matrix.Rotation(math.radians(rot), 4, 'Z')
        if c <= 0: P = [(a*x, b*y, d*z+z) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        else: P = [(sx*(x-c*(a != 0)), sy*(y-c*(a != 1)), sz*(z-c*(a != 2))+z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1) for a in range(3)]; F = _pola()
        s.muka([M@Vector(p) for p in P], F, m, warna)
    def busur(s, s0, s1, d0, d1, z0, z1, m, warna=(1, 1, 1), lg=.45):
        """kotak yang mengikuti lengkung muka gedung"""
        n = max(1, math.ceil((s1-s0)/lg)); V = []
        for i in range(n+1): q = s0+(s1-s0)*i/n; V += [L_(q, d0, z0), L_(q, d1, z0), L_(q, d1, z1), L_(q, d0, z1)]
        s.muka(V, [(4*i+a, 4*i+(a+1) % 4, 4*i+4+(a+1) % 4, 4*i+4+a) for i in range(n) for a in range(4)]+[(0, 3, 2, 1), (4*n, 4*n+1, 4*n+2, 4*n+3)], m, warna)
    def pipa(s, P, r, m, n=10, r2=None):
        P = [Vector(p) for p in P]; V = []
        for i, p in enumerate(P):
            t = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1))) if abs(t.z) < .95 else t.cross(Vector((1, 0, 0))); u.normalize(); w = t.cross(u); q = r if r2 is None else r+(r2-r)*i/(len(P)-1); V += [p+u*q*Co(2*pi*k/n)+w*q*S(2*pi*k/n) for k in range(n)]
        s.muka(V, [(j*n+k, j*n+(k+1) % n, (j+1)*n+(k+1) % n, (j+1)*n+k) for j in range(len(P)-1) for k in range(n)]+[tuple(range(n))[::-1], tuple((len(P)-1)*n+k for k in range(n))], m)
    def jadi(s):
        for m, (V, F, C_, U) in s.D.items():
            me = bpy.data.meshes.new('imb_'+m); me.from_pydata(V, [], F); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [x for c in C_ for x in (*c, 1)]); uv = me.uv_layers.new(name='UVMap'); ix = [l.vertex_index for l in me.loops]; uv.data.foreach_set('uv', [x for i in ix for x in U[i]])
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); link('imb_'+m, me, s.K[m], s.G, 28)
        s.D.clear()
# ================================================================ bagian lepas
def taruh(G, loc, rot=0): G.location = loc; G.rotation_euler[2] = math.radians(rot); return G
def wordmark(tinggi, m, G, kata=True, tebal=.03):
    """logo resmi: kata DAIHATSU (atau lambang D), titik tengah di (0,0,0), menghadap -Y; tinggi = tinggi huruf/lambang"""
    cu = bpy.data.curves.new('logo', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = tebal; R = [P for c, Q in logo_poligon(6) if c == ('st0' if kata else 'st1') for P in Q]; xs, ys = [x for P in R for x, y in P], [y for P in R for x, y in P]; k = tinggi/(max(ys)-min(ys)); cx, cy = (max(xs)+min(xs))/2, (max(ys)+min(ys))/2
    for P in R:
        sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u = True
        for q, (x, y) in zip(sp.points, P): q.co = ((x-cx)*k, (cy-y)*k, 0, 1)
    o = link('logo', cu, m, G); o.rotation_euler = (pi/2, 0, 0); return o
def di_busur(o, s, d, z, tegak_=True): x, y, _ = L_(s, d); o.location = (x, y, z); o.rotation_euler = (pi/2 if tegak_ else 0, 0, s/RL); return o
def koleksi(buat, nama):
    """benda berat dibuat sekali di koleksi tersembunyi, lalu dipasang berulang"""
    a = set(bpy.data.objects); buat(); bpy.context.view_layer.update(); C_ = bpy.data.collections.new(nama)
    for o in set(bpy.data.objects)-a: [c.objects.unlink(o) for c in list(o.users_collection)]; C_.objects.link(o)
    return C_
def pasang(C_, loc, rot, G, s=1, nama=None): e = bpy.data.objects.new(nama or C_.name, None); bpy.context.scene.collection.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = C_; e.location = loc; e.rotation_euler = (0, 0, math.radians(rot)); e.scale = (s,)*3 if isinstance(s, (int, float)) else s; e.parent = G; return e
def rumpun(n, r, uk, m, seed, gepeng=.8, tegak_=0):
    """gumpalan daun kecil -> mesh"""
    R = random.Random(seed); V, F = [], []
    for i in range(n):
        z = R.uniform(-.55, 1); a = R.uniform(0, 2*pi); q = math.sqrt(max(0, 1-z*z)); d = Vector((q*Co(a), q*S(a), z)); p = Vector((d.x, d.y, d.z*gepeng))*r*R.uniform(.55, 1.05); u = (Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.5, .6)))+d*.6+Vector((0, 0, tegak_))).normalized(); w = u.cross(d+Vector((R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(-.3, .6)))).normalized(); s = uk*R.uniform(.65, 1.3); k = len(V); nn = u.cross(w)*s*.12
        V += [p-u*s, p-u*s*.1+w*s*.42+nn, p+u*s, p-u*s*.1-w*s*.42+nn]; F += [(k, k+1, k+2), (k, k+2, k+3)]
    me = bpy.data.meshes.new('rumpun'); me.from_pydata(V, [], F); me.materials.append(m); return me
def helai(n, t, m, seed):
    """rumput liar kecil"""
    R = random.Random(seed); V, F = [], []
    for i in range(n): a = R.uniform(0, 2*pi); h = t*R.uniform(.5, 1.1); r = .05*R.random(); x, y = r*Co(a), r*S(a); w = .010; l = h*R.uniform(.2, .7); k = len(V); V += [(x-S(a)*w, y+Co(a)*w, 0), (x+S(a)*w, y-Co(a)*w, 0), (x+Co(a)*l*.4-S(a)*w*.7, y+S(a)*l*.4+Co(a)*w*.7, h*.6), (x+Co(a)*l*.4+S(a)*w*.7, y+S(a)*l*.4-Co(a)*w*.7, h*.6), (x+Co(a)*l, y+S(a)*l, h)]; F += [(k, k+1, k+3, k+2), (k+2, k+3, k+4)]
    me = bpy.data.meshes.new('helai'); me.from_pydata(V, [], F); me.materials.append(m); return me
def tebar(me, loc, rot, s, G, nama): o = bpy.data.objects.new(nama, me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot if isinstance(rot, tuple) else (0, 0, rot); o.scale = (s,)*3; o.parent = G; return o
def kain_(w, h, nx, nz, m, G, nama, gelombang, x0=0):
    """lembar kain berkisi rapat dengan UV, menghadap -Y; x mulai dari x0, z 0 = bawah"""
    V = [(x0+w*i/nx, gelombang(i/nx, j/nz), h*j/nz) for j in range(nz+1) for i in range(nx+1)]; F = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
    me = bpy.data.meshes.new(nama); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='UVMap'); [setattr(uv.data[l.index], 'uv', ((l.vertex_index % (nx+1))/nx, (l.vertex_index//(nx+1))/nz)) for l in me.loops]; return link(nama, me, m, G, 180)
def sorot(loc, ke, e, G, warna='#FFF0D8', sudut=70, jari=.08, halus_=.6):
    l = bpy.data.lights.new('sorot', 'SPOT'); l.energy = e; l.color = lin(warna); l.spot_size = math.radians(sudut); l.spot_blend = halus_; l.shadow_soft_size = jari; o = bpy.data.objects.new('sorot', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(ke)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.parent = G; return o
def area(loc, uk, e, G, warna='#FFF1DC', ke=None): o = lampu_area(loc, uk, e, warna, ke); o.parent = G; o.visible_camera = False; o.visible_glossy = False; return o
# ================================================================ langit dan matahari
LANGIT = dict(siang=([(0, '#CFE6F6'), (.12, '#9DCDF3'), (.36, '#5AA3E6'), (.72, '#2B76CC'), (1, '#1C5AAC')], '#FFFFFF', .85, 1.0), sore=([(0, '#FFC27E'), (.08, '#F79E72'), (.20, '#B690AC'), (.42, '#4C66B2'), (1, '#1D377E')], '#FFC2A4', .75, .62), malam=([(0, '#51659C'), (.10, '#30437F'), (.35, '#18285C'), (1, '#0C1536')], '#5A6A9C', .55, .75))
def suasana_(suas):
    s = bpy.context.scene; w = bpy.data.worlds.new('langit'); s.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; n = lambda k, **a: (lambda x: ([setattr(x, p, v) for p, v in a.items()], x)[1])(t.nodes.new('ShaderNode'+k)); l = t.links.new; E, ca, ck, ku = LANGIT[suas]
    g = n('TexCoord').outputs['Generated']; z = n('SeparateXYZ'); l(g, z.inputs[0]); r = n('ValToRGB'); l(z.outputs[2], r.inputs[0])
    for i, (p, c) in enumerate(E): e = r.color_ramp.elements[i] if i < 2 else r.color_ramp.elements.new(p); e.position = p; e.color = (*lin(c), 1)
    M = lambda op, a, b: (lambda x: ([l(v, x.inputs[i]) if hasattr(v, 'links') else setattr(x.inputs[i], 'default_value', v) for i, v in enumerate((a, b))], x.outputs[0])[1])(n('Math', operation=op))
    h = M('ADD', M('MAXIMUM', z.outputs[2], 0.0), .16); c = n('CombineXYZ'); l(M('DIVIDE', z.outputs[0], h), c.inputs[0]); l(M('DIVIDE', z.outputs[1], h), c.inputs[1]); mp = n('Mapping'); mp.inputs['Scale'].default_value = (.55, 1.0, 1); mp.inputs['Location'].default_value = (3.1, 1.7, 0); mp.inputs['Rotation'].default_value = (0, 0, .35); l(c.outputs[0], mp.inputs[0]); q = n('TexNoise'); l(mp.outputs[0], q.inputs['Vector']); q.inputs['Scale'].default_value = 1.05; q.inputs['Detail'].default_value = 7; q.inputs['Roughness'].default_value = .56; q.inputs['Distortion'].default_value = .25
    a = n('MapRange', interpolation_type='SMOOTHSTEP'); l(q.outputs[0], a.inputs[0]); [setattr(a.inputs[i], 'default_value', v) for i, v in ((1, .43), (2, .74), (3, 0), (4, ck))]; u = n('MapRange', interpolation_type='SMOOTHSTEP'); l(z.outputs[2], u.inputs[0]); [setattr(u.inputs[i], 'default_value', v) for i, v in ((1, .0), (2, .12))]; mx = n('Mix', data_type='RGBA'); l(M('MULTIPLY', a.outputs[0], u.outputs[0]), mx.inputs[0]); l(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*lin(ca), 1); l(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = ku
    e, wr, dr = dict(siang=(4.4, '#FFF4E3', (-.50, -.62, .74)), sore=(.55, '#FF9A5C', (-.90, -.35, .16)), malam=(.16, '#A9BEFF', (-.5, -.5, .7)))[suas]; li = bpy.data.lights.new('matahari', 'SUN'); li.energy = e; li.color = lin(wr); li.angle = math.radians(.8 if suas == 'siang' else 5); o = bpy.data.objects.new('matahari', li); s.collection.objects.link(o); o.rotation_euler = Vector(dr).to_track_quat('Z', 'Y').to_euler(); return o
def warna_akhir(suas='siang'):
    """hitam pekat dengan detail bayangan, sorotan digulung halus, merah dan putih tetap murni"""
    s = bpy.context.scene; v = s.view_settings; v.view_transform = 'Khronos PBR Neutral'; v.look = 'None'; v.exposure = dict(siang=0, sore=.35, malam=.45)[suas]; v.gamma = 1; v.use_curve_mapping = True; c = v.curve_mapping.curves[3]; [c.points.new(*p) for p in ((.06, .045), (.25, .235), (.62, .645))]; v.curve_mapping.update()
# ================================================================ set
def muka(suas='siang', bersih=True, mobil=True, sekitar=True):
    """bangun set; bersih = kosongkan adegan lebih dulu. Hasil: dict akar, titik, umbul, spanduk, daun, semak, matahari"""
    if bersih: reset()
    N = dict(siang=0, sore=.75, malam=1)[suas]; K = siapkan_bahan(N); A = empty(); A.name = 'dealer_imbon'; A.scale = (SK,)*3; R = Rakit(A, K); rn = random.Random(5); H = dict(akar=A, titik=TITIK, umbul=[], daun=[], semak=[])
    gedung(R, rn, N); sayap(R, rn, N); tetangga(R, rn, N, H); halaman(R, rn, N, H, sekitar); isi_showroom(R, N, mobil)
    if mobil:
        s1 = koleksi(lambda: __import__('mobil_sigra').sigra((0, 0, 0), 0, 1, color='#4B5057', plate='SIGRA'), 'mpv_abu'); pasang(s1, (-13.6, 8.6, .02), -82, A)
        for m in bpy.data.materials:
            if m.name.startswith('sigra_jok'): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin('#17181C' if 'jokm' in m.name else '#2C2F36'), 1)
        import kafe
        for i, (x, y, r, c) in enumerate(((6.7, 11.75, 78, '#17191E'), (7.75, 11.85, 82, '#B4101E'), (8.8, 11.8, 76, '#E9ECEF'), (9.9, 11.95, 80, '#1C4E9C'))): pasang(koleksi(lambda: kafe.skuter((0, 0, 0), 0, c, .80), f'motor_{i}'), (x, y, 0), r, A)
    R.jadi(); H['matahari'] = suasana_(suas); warna_akhir(suas); bpy.context.view_layer.update(); return H
def gedung(R, rn, N):
    """muka melengkung dua lantai"""
    A, K = R.G, R.K; SA = 11.5; ZC = (3.62, 3.94, 4.86)                                                         # setengah panjang lengkung; tinggi lis merah bawah, atas, bibir kanopi
    # --- lapisan belakang gelap + panel aluminium satu per satu
    R.busur(-SA, SA, -.30, -.09, 4.4, 10.34, 'celah'); JZ = [4.86, 5.50, 6.42, 7.34, 8.42, 9.50]; W = 9.72; nk = 11; KX = [-SA]+[-W+2*W*i/nk for i in range(nk+1)]+[SA]
    for z0, z1 in list(zip(JZ, JZ[1:]))+[(9.68, 10.34)]:
        for a, b in zip(KX, KX[1:]):
            if 5.4 < z0 < 7.3 and a > -W-.01 and b < W+.01: continue
            t = rn.uniform(.94, 1.03); R.busur(a+.012, b-.012, -.04, 0, z0+.012, z1-.012, 'acp', (t, t, t*1.005))
    R.busur(-SA-.03, SA+.03, -.36, .07, 10.34, 10.46, 'abu'); R.busur(-SA, SA, -.045, -.02, 9.50, 9.68, 'led' if N else 'celah')                      # tutup atas; celah gelap (malam: garis cahaya)
    # --- pita jendela biru 11 petak, garis tengah mendatar
    for i in range(nk):
        a, b = -W+2*W*i/nk, -W+2*W*(i+1)/nk
        for z0, z1 in ((5.56, 6.42), (6.42, 7.28)):
            ny = rn.uniform(.1, .85) if (i*7+3) % 11 < 6 else .05; e = [rn.uniform(-.006, .006) for _ in range(4)]; P = [L_(a, -.05+e[0], z0), L_(b, -.05+e[1], z0), L_(b, -.05+e[2], z1), L_(a, -.05+e[3], z1)]; R.muka(P, [(0, 1, 2, 3)], 'kacabiru', (ny,)*3)
        R.busur(a-.028, a+.028, -.06, .035, 5.5, 7.34, 'perak')
    R.busur(W-.028, W+.028, -.06, .035, 5.5, 7.34, 'perak'); [R.busur(-W, W, -.06, .04+.05*(z < 5.6), z, z+.06, 'perak') for z in (5.5, 6.395, 7.28)]
    # --- kanopi abu-abu, plafon kanopi, lampu, lis merah
    R.busur(-SA-.15, SA+.05, .0, 1.30, ZC[1]+.02, ZC[2]-.06, 'abu'); R.busur(-SA-.2, SA+.1, -.0, 1.38, ZC[2]-.06, ZC[2]+.02, 'perak'); R.busur(-SA, SA, -.3, 1.06, ZC[1]-.14, ZC[1]+.03, 'soffit'); [R.busur(q-.008, q+.008, 1.30, 1.304, ZC[1]+.03, ZC[2]-.07, 'celah') for q in [-SA+2.3*i for i in range(1, 10)]]
    R.busur(-10.75, SA+.02, 1.04, 1.36, ZC[0], ZC[1]+.03, 'merah'); R.busur(-SA, SA, 1.0, 1.035, ZC[1]-.16, ZC[1]-.13, 'led')
    for i in range(12): x, y, _ = L_(-10.4+1.9*i, .55); R.pipa([(x, y, ZC[1]-.175), (x, y, ZC[1]-.13)], .115, 'perak', 18); R.pipa([(x, y, ZC[1]-.185), (x, y, ZC[1]-.17)], .085, 'lampu', 18)
    if N: [sorot((*L_(-10.4+3.8*i, .55)[:2], 3.70), (*L_(-10.4+3.8*i, .75)[:2], 0), 260*N, A, '#FFE6BE', 105) for i in range(6)]
    for s_ in (-8.6, -2.9, 2.9, 8.6):                                                                               # lampu sorot halaman di bibir atap
        x, y, _ = L_(s_, .30); R.kotak((.08, .5, .08), (x, y+.15, 10.46), 'kisi', math.degrees(s_/RL)); R.kotak((.62, .24, .40), (x, y, 10.50), 'kisi', math.degrees(s_/RL), .03); x2, y2, _ = L_(s_, .43); R.kotak((.52, .02, .30), (x2, y2, 10.55), 'lampu', math.degrees(s_/RL), 0)
        if N: sorot((*L_(s_, .6)[:2], 10.7), (s_*.85, -1.5, 0), 3400*N, A, '#FFF0D6', 100, .2, .9)
    if N: [sorot((*L_(s_, 1.0)[:2], 4.95), (*L_(s_, .0)[:2], 8.6), 150*N, A, '#FFF3E2', 125, .1, 1) for s_ in (-9.6, -5.8, -1.9, 1.9, 5.8, 9.6)]    # cahaya naik di panel aluminium
    # --- tiang merah miring di ujung kiri, dua tiang merah pintu
    p0, p1 = Vector(L_(-10.62, 1.20, ZC[1]+.03)), Vector(L_(-12.55, 1.20, 0)); t = Vector(L_(-10.6, 0))-Vector(L_(-10.7, 0)); t.z = 0; t.normalize(); n = Vector((-t.y, t.x, 0))*.16; V = [p0+t*.30-n, p0+t*.30+n, p0-t*.14+n, p0-t*.14-n, p1+t*.24-n, p1+t*.24+n, p1-t*.20+n, p1-t*.20-n]; V = [Vector(v) for v in V]; R.muka(V, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'merah'); R.kotak((.72, .56, .10), (p1.x+.02, p1.y, 0), 'kisi', math.degrees(-10.7/RL))
    for sg in (-1, 1): R.busur(sg*2.02-.15, sg*2.02+.15, 1.05, 1.35, .10, ZC[0]+.02, 'merah'); R.busur(sg*2.02-.2, sg*2.02+.2, 1.0, 1.40, .0, .22, 'perak')
    # --- lantai teras dan kaca showroom
    R.busur(-10.9, 11.4, -.3, 1.62, -.05, .12, 'soffit'); R.busur(-10.9, 11.4, 1.56, 1.66, .0, .125, 'kisi'); R.busur(-10.6, 11.2, -.10, .10, .12, .30, 'kisi')
    TK = [-10.6+1.72*i for i in range(6)]+[-1.72, 1.72]+[2.6+1.72*i for i in range(6)]
    for a in TK: R.busur(a-.035, a+.035, -.07, .07, .3, 3.82, 'perak')
    for a, b in zip(TK, TK[1:]):
        pt_ = a == -1.72
        for z0, z1 in ([(3.02, 3.8)] if pt_ else [(.3, 3.02), (3.02, 3.8)]): R.muka([L_(a, 0, z0), L_(b, 0, z0), L_(b, 0, z1), L_(a, 0, z1)], [(0, 1, 2, 3)], 'kaca')
        R.busur(a, b, -.05, .05, 2.99, 3.05, 'perak')
    R.busur(-10.6, 11.2, -.06, .06, 3.76, 3.84, 'perak'); R.busur(-10.6, 11.2, -.06, .06, .28, .34, 'perak')
    for sg in (-1, 1):                                                                                              # daun pintu kaca geser, setengah terbuka
        a, b = sorted((sg*.62, sg*1.75)); R.muka([L_(a, -.08, .18), L_(b, -.08, .18), L_(b, -.08, 2.96), L_(a, -.08, 2.96)], [(0, 1, 2, 3)], 'kaca'); [R.busur(q-.03, q+.03, -.11, -.05, .15, 2.98, 'perak') for q in (a+.03, b-.03)]; [R.busur(a, b, -.11, -.05, z, z+.09, 'perak') for z in (.15, 2.90)]; R.busur(sg*.80-.02, sg*.80+.02, -.02, .02, .95, 1.75, 'perak'); R.busur(a, b, -.076, -.072, 1.28, 1.36, 'merah')
    R.busur(-1.6, 1.6, .15, 1.5, .12, .14, 'kisi')                                                                  # keset
    # --- papan nama
    o = empty(parent=A); di_busur(o, -7.05, 1.36, 0, False); box((5.1, .16, .98), (0, 0, 3.98), K['kotakp'], o, .02); w = wordmark(.60, K['huruf'], o, True, .045); w.location = (0, -.12, 4.47)
    R.busur(.72, 10.7, 1.30, 1.44, 4.02, 4.90, 'papan')
    for t_, q in (('ASTRA', 1.98), ('IMAM', 7.20), ('BONJOL', 9.14)): di_busur(text(t_, .66, (0, 0, 0), K['hurufp'], A, depth=.012, bevel=.002), q, 1.455, 4.225)
    di_busur(wordmark(.50, K['huruf'], A, True, .015), 4.55, 1.455, 4.465)
    [di_busur(text(t_, .36, (0, 0, 0), K['huruf'], A, depth=.004, bevel=0), 8.62, .026, z) for t_, z in (('MINGGU', 2.54), ('BUKA', 2.17))]; R.busur(7.86, 9.38, .010, .016, 2.08, 2.92, 'kotakp')
    # --- badan gedung, atap datar dan perlengkapannya
    F = [L_(-SA+2*SA*i/24, -.3) for i in range(25)]; n = len(F); B = [(11.2, 29), (-17.2, 29), (-17.2, 15.75), (-11.0, 15.75)]
    for z, m in ((9.72, 'atapdak'),): P = [(x, y, z) for x, y, _ in F]+[(x, y, z) for x, y in B]; R.muka(P, [tuple(range(len(P)))], m)
    for (x0, y0), (x1, y1) in zip([(11.2, 15.9)]+B, B): d = Vector((x1-x0, y1-y0, 0)); R.kotak((d.length+.2, .25, 10.3), ((x0+x1)/2, (y0+y1)/2, 0), 'putih', math.degrees(math.atan2(d.y, d.x))) if (x1, y1) not in ((-11.0, 15.75),) else None
    R.kotak((3.4, 3.0, 2.3), (-3.5, 25.4, 9.72), 'putih'); R.kotak((3.7, 3.3, .14), (-3.5, 25.4, 12.02), 'abu'); R.kotak((.95, .05, 2.0), (-3.5, 23.88, 9.72), 'kisi')
    for x, y in ((3.2, 20.0), (4.9, 20.0), (6.6, 20.0), (3.2, 22.2), (-11.6, 20.5), (-13.3, 20.5)): unit_ac(R, (x, y, 9.84), 0)
    for x in (7.4, ): [R.kotak((.12, .12, 1.3), (x+a, 26+b, 9.72), 'kisi') for a in (-.7, .7) for b in (-.7, .7)]; R.kotak((1.8, 1.8, .1), (x, 26, 11.0), 'kisi'); R.pipa([(x, 26, 11.1), (x, 26, 12.7), (x, 26, 12.95), (x, 26, 13.05)], .80, 'toren', 28); R.pipa([(x, 26, 13.0), (x, 26, 13.2)], .3, 'toren', 20)
    R.pipa([(3.2, 23.2, 9.85), (3.2, 24.6, 9.85), (-1.7, 24.6, 9.85)], .05, 'pipa'); R.pipa([(-1.5, 20, 9.72), (-1.5, 20, 10.3)], .22, 'perak', 16); R.pipa([(-1.5, 20, 10.3), (-1.5, 20, 10.5)], .34, 'perak', 16)
def unit_ac(R, loc, rot):
    """unit luar AC, kipas menghadap -Y lokal"""
    M = Matrix.Translation(loc)@Matrix.Rotation(math.radians(rot), 4, 'Z'); q = lambda u, l, m, c=.02: R.kotak(u, None, m, c=c, M=M@Matrix.Translation(l)); q((1.02, .36, .72), (0, 0, .06), 'ac', .03); [q((.10, .42, .06), (x, 0, 0), 'kisi') for x in (-.35, .35)]; P = lambda a, b, r, m, n=24: R.pipa([M@Vector(a), M@Vector(b)], r, m, n)
    P((-.16, -.17, .42), (-.16, -.186, .42), .30, 'hitam', 28); [R.pipa([M@Vector((-.16+r*Co(2*pi*k/24), -.192, .42+r*S(2*pi*k/24))) for k in range(25)], .007, 'ac', 5) for r in (.08, .15, .22, .29)]; [R.pipa([M@Vector((-.16, -.193, .42)), M@Vector((-.16+.3*Co(a), -.193, .42+.3*S(a)))], .006, 'ac', 4) for a in (pi*k/4 for k in range(8))]; q((.012, .37, .60), (.22, 0, .12), 'kisi', 0)
def sayap(R, rn, N):
    """sayap kiri: dinding putih, poster tegak, pintu bengkel; lalu pagar kiri"""
    A, K = R.G, R.K; x0, x1, y = -17.2, -10.9, 15.6; a, b, h = -16.75, -13.0, 3.35
    for u, l in (((a-x0, .3, 10.3), ((x0+a)/2, y, 0)), ((x1-b, .3, 10.3), ((b+x1)/2, y, 0)), ((b-a, .3, 10.3-h), ((a+b)/2, y, h))): R.kotak(u, l, 'putih', c=0)
    R.kotak((x1-x0+.1, .44, .12), ((x0+x1)/2, y, 10.3), 'abu'); R.kotak((x1-x0, .04, .03), ((x0+x1)/2, y-.155, 9.6), 'celah', c=0)
    for u, l in (((.12, .42, h), (a, y-.04, 0)), ((.12, .42, h), (b, y-.04, 0)), ((b-a+.12, .42, .12), ((a+b)/2, y-.04, h))): R.kotak(u, l, 'kisi')
    # poster berbingkai
    R.kotak((3.70, .16, 4.86), (-14.55, y-.20, 4.72), 'kisi', c=.03); R.muka([(-16.28, y-.29, 4.84), (-12.82, y-.29, 4.84), (-12.82, y-.29, 9.46), (-16.28, y-.29, 9.46)], [(0, 1, 2, 3)], 'poster', uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); K['poster'] = bh('poster', tex='poster_rocky.png', rough=.35, coat=.3, emit=.02+.75*N)
    for x in (-15.8, -13.3): R.pipa([(x, y-.1, 9.72), (x, y-.75, 9.86), (x, y-.9, 9.80)], .022, 'kisi'); R.kotak((.42, .16, .10), (x, y-.92, 9.72), 'kisi'); R.kotak((.36, .10, .02), (x, y-.92, 9.705), 'lampu', c=0)
    if N: [sorot((x, y-1.1, 9.7), (x, y, 6.6), 170*N, A, '#FFF2DC', 80) for x in (-15.8, -13.3)]
    # papan BENGKEL
    R.kotak((3.1, .14, .78), (-14.85, y-.24, 3.66), 'biru', c=.03); R.kotak((3.0, .02, .68), (-14.85, y-.315, 3.71), 'biru', c=0); text('BENGKEL', .46, (-15.16, y-.33, 3.89), K['tulis'], A, depth=.012, bevel=0); X, Z = -13.68, 4.06; mesh([(X+u, y-.345, Z+v) for u, v in ((-.07, .24), (.07, .24), (.07, -.02), (.20, -.02), (0, -.27), (-.20, -.02), (-.07, -.02))], [tuple(range(7))], K['tulis'], A)
    # talang air
    for x in (-17.0, -11.75): R.pipa([(x, y-.24, 10.0), (x, y-.24, .25), (x, y-.42, .08)], .065, 'pipa', 12); [R.kotak((.2, .10, .05), (x, y-.21, z), 'kisi') for z in (1.2, 3.6, 6.0, 8.6)]; R.kotak((.32, .26, .30), (x, y-.26, 9.9), 'pipa')
    # isi bengkel: gelap, lampu neon redup, dongkrak dua tiang, lemari alat, tumpukan ban
    R.muka([(x0, y, .03), (x1, y, .03), (x1, 25, .03), (x0, 25, .03)], [(0, 1, 2, 3)], 'lantaibk'); R.muka([(x0, 25, 0), (x1, 25, 0), (x1, 25, 4), (x0, 25, 4)], [(0, 1, 2, 3)], 'bengkelin'); R.muka([(x1+.05, y, 0), (x1+.05, 25, 0), (x1+.05, 25, 4), (x1+.05, y, 4)], [(0, 1, 2, 3)], 'bengkelin'); R.muka([(x0+.2, y, 0), (x0+.2, 25, 0), (x0+.2, 25, 4), (x0+.2, y, 4)], [(0, 1, 2, 3)], 'bengkelin'); R.muka([(x0, y, 4), (x1, y, 4), (x1, 25, 4), (x0, 25, 4)], [(0, 1, 2, 3)], 'bengkelin')
    for x in (-16.1, -13.2): R.kotak((.32, .40, 3.0), (x, 20, .03), 'dongkrak', c=.03); R.kotak((.7, .9, .06), (x, 20, .03), 'dongkrak'); R.kotak((1.0, .14, .12), (x+(.5 if x < -15 else -.5), 20, .35), 'dongkrak')
    R.kotak((1.5, .55, 1.25), (-14.6, 24.5, .03), 'kabinet', c=.03); [R.kotak((1.4, .02, .03), (-14.6, 24.215, .22+.2*j), 'perak') for j in range(5)]; [R.pipa([(-12.0, 23.9, .05+.24*j), (-12.0, 23.9, .27+.24*j)], .36, 'karet', 24) for j in range(5)]
    for yy in (18.6, 22.4): R.kotak((2.6, .16, .06), (-14.7, yy, 3.90), 'lampuin', c=0)
    area((-14.7, 21, 3.8), 3, 150+60*N, A, '#EAF2FF')
    # pagar tembok kiri dan unit AC
    xp = -17.65; R.kotak((.24, 28.6, 3.3), (xp, 1.3, 0), 'kusam', c=.02); R.kotak((.36, 28.7, .12), (xp, 1.3, 3.3), 'kusam', c=.03); [R.kotak((.34, .34, 3.42), (xp, -12.9+4.75*i, 0), 'kusam', c=.02) for i in range(7)]
    for yy, z in ((13.1, 1.75), (11.5, 1.75), (9.2, 1.95), (3.4, 1.8)): unit_ac(R, (xp+.42, yy, z), 90); [R.kotak((.55, .05, .05), (xp+.40, yy+q, z-.05), 'kisi') for q in (-.35, .35)]; R.pipa([(xp+.2, yy+.52, z+.3), (xp+.17, yy+.62, z+.1), (xp+.17, yy+.62, 3.42), (xp-.1, yy+.62, 3.5)], .028, 'hitam', 8)
def tetangga(R, rn, N, H):
    """dinding gedung tetangga di kanan, menempel serong, dengan lampu sorot dan spanduk"""
    A, K = R.G, R.K; P0, P1, h = Vector((11.0, 16.6, 0)), Vector((16.4, 2.2, 0)), 12.5; d = P1-P0; l = d.length; t = d/l; rot = math.degrees(math.atan2(t.y, t.x)); M = Matrix.Translation(P0)@Matrix.Rotation(math.atan2(t.y, t.x), 4, 'Z'); PT = lambda u, o, z: M@Vector((u, -o, z))                  # u sepanjang dinding, o = keluar ke halaman
    V = [P0, P1, Vector((31, 2.2, 0)), Vector((31, 29, 0)), Vector((11.0, 29, 0))]; n = len(V); R.muka(V+[v+Vector((0, 0, h)) for v in V], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'tetangga'); R.muka([v+Vector((0, 0, h-.45)) for v in V], [tuple(range(n))], 'atapdak')
    kt = lambda u, uk, z, m, o=0, c=.012: R.kotak(uk, None, m, c=c, M=M@Matrix.Translation((u, -o, z)))
    kt(l/2, (l+.2, .34, .2), h, 'tetangga2'); kt(l/2, (l, .10, .16), 3.95, 'tetangga2', .05); kt(l/2, (l, .10, .16), 10.75, 'tetangga2', .05); R.kotak((14.7, .34, .2), (23.7, 2.2, h), 'tetangga2'); [kt(u, (.42, .16, h), 0, 'tetangga2', .06) for u in (.25, 5.1, 10.2, l-.2)]
    [R.kotak((2.4, .12, 1.5), (19+3.4*i, 2.14, z), 'kisi') for i in range(4) for z in (1.2, 5.2, 8.6)]; [R.kotak((2.2, .14, 1.36), (19+3.4*i, 2.12, z+.07), 'kacabiru', warna=(.35*((i+int(z)) % 2),)*3, c=0) for i in range(4) for z in (1.2, 5.2, 8.6)]
    # spanduk: rangka tetap, kain terpisah
    w, hh = 7.8, 5.2; u0, z0 = 6.9, 4.75; [kt(u0, (w+.16, .08, .08), z, 'kisi', .16) for z in (z0-.1, z0+hh+.02)]; [kt(u0+q, (.08, .08, hh+.2), z0-.1, 'kisi', .16) for q in (-w/2-.05, 0, w/2+.05)]; K['spanduk'] = bh('spanduk', tex='spanduk_promo.png', rough=.5, emit=.02+.35*N); e = empty(parent=A); e.location = PT(u0, .24, z0); e.rotation_euler = (0, 0, math.atan2(t.y, t.x)); H['spanduk'] = kain_(w, hh, 60, 40, K['spanduk'], e, 'spanduk_promo', lambda u, v: -.035*S(9*u+2*v)*S(pi*u)*S(pi*v)-.02*S(17*u-5*v)*S(pi*v), -w/2)
    for q in (-w/2-.05, w/2+.05): [R.pipa([PT(u0+q*(1-.012), .24, z0+hh*j/6), PT(u0+q, .20, z0+hh*j/6+.05)], .012, 'pipa', 5) for j in range(7)]
    # lampu sorot dinding
    for u in (4.4, 6.9, 9.4): R.pipa([PT(u, .05, 11.1), PT(u, .8, 11.35), PT(u, 1.25, 11.2)], .03, 'kisi', 8); kt(u, (.52, .20, .34), 10.95, 'kisi', 1.32, .03); kt(u, (.44, .16, .02), 10.935, 'lampu', 1.32, 0)
    if N: [sorot(PT(u, 1.55, 10.9), PT(u, .1, 6.6), 330*N, A, '#FFF1DA', 85) for u in (4.4, 6.9, 9.4)]
    kt(2.2, (.7, .22, 1.0), 1.2, 'kisi', .12); R.pipa([PT(2.2, .1, 2.2), PT(2.2, .1, 9.5)], .03, 'pipa', 8); R.pipa([PT(12.9, .16, 12.2), PT(12.9, .16, .2), PT(12.9, .32, .06)], .07, 'pipa', 12)
def halaman(R, rn, N, H, sekitar):
    """pelat beton, rumput sela, semak, umbul-umbul, daun kering, jalan raya dan rumah sekitar"""
    A, K = R.G, R.K; X0, X1, Y_, Y1, p, g = -17.5, 17.5, -14.0, 16.8, 2.8, .011
    R.muka([(X0, Y_, -.06), (31, Y_, -.06), (31, 30, -.06), (X0, 30, -.06)], [(0, 1, 2, 3)], 'tanah'); nx, ny = round((X1-X0)/p), 11
    for i in range(nx+1):
        for j in range(ny):
            a, b = X0+p*i, Y_+p*j; q = min(a+p, X1+2.8); t = rn.uniform(.90, 1.06); wr = (t, t*rn.uniform(.985, 1.01), t*rn.uniform(.96, 1.01)); gl = tuple(c*.66 for c in wr); z = rn.uniform(-.006, .004); P = [(a+g, b+g), (q-g, b+g), (q-g, b+p-g), (a+g, b+p-g)]; r = .13; Q = [(a+r, b+r), (q-r, b+r), (q-r, b+p-r), (a+r, b+p-r)]
            R.muka([(x, y, z-.05) for x, y in P]+[(x, y, z-.006) for x, y in P]+[(x, y, z) for x, y in Q], [(8, 9, 10, 11)]+[(4+k, 4+(k+1) % 4, 8+(k+1) % 4, 8+k) for k in range(4)]+[(k, (k+1) % 4, 4+(k+1) % 4, 4+k) for k in range(4)], 'beton', [gl]*8+[wr]*4)
    # rumput di sela: jarang di area pendaratan, lebih rapat di tepi
    ru = [helai(16, .13, K['rumput'], s) for s in range(4)]; n = 0
    while n < 230:
        x, y = rn.uniform(X0+.3, 16), rn.uniform(Y_, 12)
        if rn.random() < .5: x = X0+p*round((x-X0)/p)
        else: y = Y_+p*round((y-Y_)/p)
        if x > 16.2-(y-2.2)*.375 or (math.hypot(x, y) < 9 and rn.random() < .72): n += .2; continue
        tebar(ru[int(n) % 4], (x+rn.uniform(-.02, .02), y+rn.uniform(-.02, .02), -.03), rn.uniform(0, 6), rn.uniform(.5, 1.25), A, 'rumput'); n += 1
    for i in range(90): tebar(ru[i % 4], (X0+.03+rn.uniform(0, .10), rn.uniform(Y_, 15), -.02), rn.uniform(0, 6), rn.uniform(.9, 2.2), A, 'rumput')
    # bak semak rendah di kaki kaca
    se = [rumpun(420, .42, .075, K['daun' if s % 2 else 'daun2'], s, .82, .5) for s in range(4)]
    for s0, s1 in ((-10.3, -2.5), (2.5, 10.9)):
        R.busur(s0, s1, .22, .98, .10, .30, 'soffit'); R.busur(s0+.07, s1-.07, .29, .91, .29, .31, 'tanah'); s = s0+.38
        while s < s1-.3: x, y, _ = L_(s, .60); H['semak'].append(tebar(se[rn.randrange(4)], (x, y, .50), rn.uniform(0, 6), rn.uniform(.82, 1.05), A, 'semak')); s += .50
    # umbul-umbul di tepi, di luar area pendaratan
    TT = [(-16.6, y, 0) for y in (-11.5, -8.0, -4.5)]+[(16.7, y, 180) for y in (-11.5, -8.0, -4.5, -1.0)]+[(-13.2, -13.3, 0), (13.2, -13.3, 180)]
    for i, (x, y, r) in enumerate(TT):
        nm = ('merah', 'putih')[i % 2]; K['umbul_'+nm] = m = bh('umbul_'+nm, tex=f'umbul_{nm}.png', rough=.7); R.pipa([(x, y, 0), (x, y, 4.9)], .032, 'perak', 10); R.pipa([(x, y, 0), (x, y, .10)], .24, 'kisi', 20); f = 1 if r == 0 else -1; e = empty((x, y, 1.55), 0, 1, A); e.name = 'tiang_umbul'; R.pipa([(x, y, 4.80), (x+f*.88, y, 4.80)], .014, 'perak', 6); R.pipa([(x, y, 1.56), (x+f*.88, y, 1.56)], .014, 'perak', 6); ph = rn.uniform(0, 6)
        o = kain_(.86, 3.22, 10, 40, m, e, f'umbul_{i}', lambda u, v: .07*S(5*v+ph+2*u)*S(pi*v)*(.3+u), .02 if f > 0 else -.88); H['umbul'].append(o)
    # daun kering
    dk = []
    for c in ('#9C6B2E', '#B98A3A', '#6F7A34'): me = bpy.data.meshes.new('daun_kering'); me.from_pydata([(-.09, 0, .012), (0, .035, .0), (.09, 0, .018), (0, -.035, .004)], [], [(0, 3, 2), (0, 2, 1)]); me.materials.append(bh('dk'+c, c, .8)); dk.append(me)
    while len(H['daun']) < 70:
        x, y = rn.uniform(-16.8, 15.5), rn.uniform(-13, 11)
        if x < 16-(y-2.2)*.375: H['daun'].append(tebar(dk[len(H['daun']) % 3], (x, y, .012), (rn.uniform(-.2, .2), rn.uniform(-.2, .2), rn.uniform(0, 6)), rn.uniform(.55, 1.05), A, f"daun_{len(H['daun'])}"))
    # selokan bertutup, trotoar, jalan
    for i in range(50): R.kotak((.66, .56, .06), (-17+.7*i, -14.35, -.05), 'karet' if i % 5 == 2 else 'trotoar', c=.01, warna=(.8,)*3)
    if not sekitar: return
    XL, XR = -75, 75; 
    for i in range(125): 
        for j in range(3): a = rn.uniform(.86, 1.05); x = -50+.8*i; R.kotak((.785, .72, .10), (x, -15.05-.735*j, -.08), 'trotoar', c=.008, warna=(a, a*.98, a*.95))
    for i in range(84): R.kotak((1.17, .24, .26), (-50+1.2*i, -17.1, -.16), 'marka' if i % 2 else 'hitam', c=.02)
    R.muka([(XL, -28.5, -.14), (XR, -28.5, -.14), (XR, -16.9, -.14), (XL, -16.9, -.14)], [(0, 1, 2, 3)], 'aspal'); [R.muka([(XL, y-.07, -.135), (XR, y-.07, -.135), (XR, y+.07, -.135), (XL, y+.07, -.135)], [(0, 1, 2, 3)], 'marka') for y in (-17.6, -27.9)]; [R.muka([(x, -22.82, -.134), (x+2, -22.82, -.134), (x+2, -22.66, -.134), (x, -22.66, -.134)], [(0, 1, 2, 3)], 'marka') for x in range(-72, 72, 5)]
    R.kotak((150, 2.4, .14), (0, -29.7, -.14), 'trotoar', c=0); R.muka([(XL, -75, -.15), (XR, -75, -.15), (XR, -28, -.15), (XL, -28, -.15)], [(0, 1, 2, 3)], 'tanah'); R.muka([(XL, -16.9, -.16), (XR, -16.9, -.16), (XR, 90, -.16), (XL, 90, -.16)], [(0, 1, 2, 3)], 'tanah')
    # ruko di seberang (terpantul di kaca) dan rumah beratap seng di sekeliling
    for i in range(15): x = -52+7.4*i; hr = 6.5+rn.choice((0, 0, 3.2)); a = rn.uniform(.85, 1); R.kotak((7.2, 10, hr), (x, -37, 0), ('tetangga2', 'kusam', 'putih')[i % 3]); R.kotak((7.0, .9, .14), (x, -31.6, 3.2), ('merah', 'biru', 'kuning', 'abu')[i % 4]); R.kotak((6.4, .1, 2.8), (x, -31.98, 0), 'kisi'); [R.kotak((1.7, .1, 1.5), (x-2+2*k, -31.98, 4.2+3.2*f), 'kacabiru', warna=(.5*((i+k) % 2),)*3) for k in range(3) for f in range(2 if hr > 7 else 1)]
    AT = ('#8E3B2A', '#6E7F88', '#2F5E7E', '#9A8F80', '#3F6E54', '#A9632F', '#7B4A3A')
    def rumah(x, y, w, d, hd, r=0, c=0):
        M = Matrix.Translation((x, y, 0))@Matrix.Rotation(math.radians(r), 4, 'Z'); R.kotak((w, d, hd), None, ('kusam', 'putih', 'tetangga2')[c % 3], M=M, c=0); o = .6; t = d*.27; q = [(-w/2-o, -d/2-o, hd-.1), (w/2+o, -d/2-o, hd-.1), (w/2+o, 0, hd+t), (-w/2-o, 0, hd+t), (-w/2-o, d/2+o, hd-.1), (w/2+o, d/2+o, hd-.1)]; col = lin(AT[c % 7]); ub = lambda a, b: (a, b)
        R.muka([M@Vector(v) for v in q[:4]], [(0, 1, 2, 3)], 'seng', col, [(0, 0), (w, 0), (w, d/2), (0, d/2)]); R.muka([M@Vector(v) for v in (q[4], q[5], q[2], q[3])], [(0, 1, 2, 3)], 'seng', col, [(0, 0), (w, 0), (w, d/2), (0, d/2)]); [R.muka([M@Vector((sx*w/2, -d/2, hd-.1)), M@Vector((sx*w/2, d/2, hd-.1)), M@Vector((sx*w/2, 0, hd+t-.1))], [(0, 1, 2)], 'kusam') for sx in (-1, 1)]; R.kotak((w+2*o, .34, .08), None, 'abu', M=M@Matrix.Translation((0, 0, hd+t-.02)))
    for i, a in enumerate(((-25, -8, 11, 9, 4.6, 90), (-24.5, 5, 10, 10, 6.2, 90), (-25.5, 18, 12, 10, 4.4, 90), (-37, -6, 10, 9, 4.2, 0), (-37, 8, 11, 10, 5.0, 0), (-38, 22, 12, 9, 4.4, 90), (-13, 38, 12, 10, 5, 0), (1, 38.5, 11, 9, 4.4, 90), (14, 38, 12, 10, 6, 0), (28, 38, 11, 10, 4.6, 0), (-28, 34, 11, 9, 4.6, 0), (24.5, -7.5, 11, 10, 4.6, 0), (39, -6, 11, 12, 5.4, 90), (40, 10, 11, 11, 4.6, 0), (40, 25, 12, 10, 5, 90), (-14, 52, 12, 10, 5, 90), (2, 53, 12, 10, 4.6, 0), (18, 52, 12, 10, 5, 90), (-32, 50, 12, 10, 5, 0), (34, 52, 12, 10, 5, 0))): rumah(*a, i)
    # pohon: batang + rumpun daun yang sama dipakai berulang
    rp = [rumpun(620, 1.0, .125, K['daun' if s % 2 else 'daun2'], 20+s, .8) for s in range(3)]
    for i, (x, y, s) in enumerate(((-20.4, 12.6, 1.0), (-20.6, -1.6, .85), (-31, 1, 1.1), (-19.6, 31.5, 1.2), (-6, 32, 1.0), (8, 31.8, 1.15), (21, 31.5, .95), (-31.5, 27, 1.2), (20.2, -.6, .8), (31.5, -2.5, 1.1), (33.6, 17, 1.1), (-6, 46, 1.2), (10, 46, 1.1), (-46, 0, 1.4), (-46, 16, 1.4), (48, 4, 1.4), (-24, -13, .9), (32, -13, .9), (-44, -30, 1.1), (-21, -30, 1.0), (22, -30, 1.0), (45, -30, 1.1), (-55, 35, 1.8), (55, 35, 1.8), (-25, 62, 1.8), (10, 64, 1.8), (45, 60, 1.8))):
        z = 3.6*s; R.pipa([(x, y, -.1), (x+.08*s, y, z*.5), (x-.05*s, y+.05, z), (x, y, z+1.0*s)], .19*s, 'batang', 9, .07*s)
        for k in range(8): a = 2.4*k; r = (.35+1.25*(k/8)**.6)*s; tebar(rp[(i+k) % 3], (x+r*Co(a), y+r*S(a), z+(1.5-.13*k+rn.uniform(-.2, .2))*s), rn.uniform(0, 6), rn.uniform(1.0, 1.35)*s, A, 'daun_pohon')
def isi_showroom(R, N, mobil):
    A, K = R.G, R.K; x0, x1, yb, zp = -10.8, 10.62, 26.0, 3.80; F = [L_(-10.9+21.84*i/20, -.05) for i in range(21)]
    for z, m in ((.125, 'lantaiin'), (zp, 'soffit')): P = [(x, y, z) for x, y, _ in F]+[(x1, yb, z), (x0, yb, z)]; R.muka(P, [tuple(range(len(P)))], m)
    for a, b in (((x0, yb), (x1, yb)), ((x0, 15.4), (x0, yb)), ((x1, 15.35), (x1, yb))): R.muka([(*a, 0), (*b, 0), (*b, zp), (*a, zp)], [(0, 1, 2, 3)], 'dindingin')
    R.kotak((.30, .22, zp), (x1+.16, 15.40, 0), 'putih')
    # dinding belakang: panel merah berlogo, garis lampu
    R.kotak((8.2, .12, 2.5), (0, yb-.08, .75), 'merah'); o = wordmark(.62, K['tulis'], A, True, .03); o.location = (.95, yb-.20, 2.0); o = wordmark(.95, K['tulis'], A, False, .03); o.location = (-2.75, yb-.20, 2.0); R.kotak((8.6, .10, .05), (0, yb-.22, 3.36), 'lampuin', c=0); [R.kotak((.02, .02, 3.6), (x, yb-.02, .12), 'perak', c=0) for x in (-9, -7.2, -5.4, 5.4, 7.2, 9)]
    # lampu plafon bulat + dua lekuk cahaya
    for i in range(7):
        for yy in (16.4, 18.6, 20.8, 23.0, 25.0):
            x = -9+3*i
            if yy > 13+x*x/52+.8: R.pipa([(x, yy, zp-.03), (x, yy, zp-.004)], .16, 'lampuin', 20)
    [R.kotak((5.6, .10, .03), (x, y, zp-.032), 'lampuin', c=0) for x in (-5.4, 5.4) for y in (17.5, 21.9)]; [area((x, 19.8, 3.66), 7, 560+160*N, A) for x in (-5.5, 5.5)]; area((0, 15.6, 3.55), 3, 130, A)
    # meja layanan, komputer, kursi, sofa, papan nama mobil, tanaman
    R.kotak((3.8, .8, 1.02), (0, 23.6, .125), 'dindingin', c=.03); R.kotak((4.0, .95, .06), (0, 23.6, 1.145), 'kisi'); R.kotak((3.7, .03, .22), (0, 23.18, .55), 'merah'); [(R.kotak((.62, .04, .40), (x, 23.75, 1.35), 'hitam'), R.kotak((.08, .08, .18), (x, 23.78, 1.2), 'hitam')) for x in (-1.0, 1.0)]
    def q(f, *a):
        n0 = set(bpy.data.objects); f(*a); [setattr(o, 'parent', A) for o in set(bpy.data.objects)-n0 if not o.parent]
    q(sofa, (-9.0, 24.6, .125), 0, 2.4, '#4E545C'); q(sofa, (8.8, 24.6, .125), 0, 2.4, '#4E545C'); q(papan_mobil, (-3.3, 15.4, .125), -12, 'ROCKY'); q(papan_mobil, (3.2, 15.4, .125), 12, 'AYLA'); [q(pot, (x, y, .125), 1.1) for x, y in ((-3.6, 24.6), (3.6, 24.6), (-10.1, 16.9), (10.2, 17.2))]
    if mobil:
        a = koleksi(lambda: __import__('mobil_rocky').rocky((0, 0, 0), 0, 1, lights=.4), 'rocky_kuning'); pasang(a, (-6.0, 17.9, .125), -52, A); b = koleksi(lambda: __import__('mobil_ayla').ayla((0, 0, 0), 0, 1, lights=.4), 'ayla_merah'); pasang(b, (6.3, 17.9, .125), -128, A)
# ================================================================ kamera dan render
KAM = dict(siang=((.1, 19, 8.0), (10.8, -24.2, 3.6), 24), malam=((.1, 19, 8.0), (10.8, -24.2, 3.6), 24), sore=((.1, 19, 8.0), (10.8, -24.2, 3.6), 24), lebar=((-1.0, 18, 5.6), (-3.5, -24, 3.2), 0), atas=((0, 2.5, 0), (3, -19, 56), 28), dio=((.35, -2.8, 3.55), (-1.6, -19.0, 4.3), 50))
def kamera_set(nama):
    """KAM: (sasaran, letak kamera, lensa pada sensor tegak 36)"""
    t, l, f = KAM[nama]; s = bpy.context.scene; c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL' if not f else 'VERTICAL'; c.sensor_height = c.sensor_width = 36; c.lens = f or 27; c.clip_end = 900; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o; o.location = l; o.rotation_euler = (Vector(t)-Vector(l)).to_track_quat('-Z', 'Y').to_euler(); return o
def gambar(path, w, h, spp):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 16; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 5; s.render.use_persistent_data = False
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.render.filepath = os.path.abspath(path); s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    import time; d, w, spp = sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 540, int(sys.argv[4]) if len(sys.argv) > 4 else 18; os.makedirs(d, exist_ok=True)
    for nm in sys.argv[2].split(','):
        t0 = time.time(); H = muka(nm if nm in ('sore', 'malam') else 'siang'); t1 = time.time()
        if nm == 'dio': D = Tokoh('dio', TITIK['dio'], 4, 1.5); D.pose(ki=(-.36, -.06, .70), siku_ki=(-1, .35, .1), ka=(.36, -.40, 1.02), siku_ka=(1, .1, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='senyum', alis=.05)
        if os.environ.get('SIMPAN'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SIMPAN'])
        kamera_set(nm); gambar(f'{d}/{nm}.png', *((w, w*16//9) if nm != 'lebar' else (w, w*9//16)), spp); print(f'WAKTU {nm}: bangun {t1-t0:.1f} dtk, render {time.time()-t1:.1f} dtk', flush=True)
