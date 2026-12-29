"""Helikopter eksekutif Seri Sales (rancangan sendiri): putih mutiara, lis merah menyapu, aksen abu gelap. Seluruhnya dari kode.

    from helikopter import Helikopter
    H = Helikopter((0, 0, 0), rot=0)                     # satu kali saja; sesudah itu hanya digerakkan
    H.letak((x, y, z), arah=30, angguk=-6, miring=4)     # posisi (z = tapak kaki luncur) dan kemiringan badan, derajat
    H.baling(t, putar=1)                                 # t detik; putar 0 = diam, 0..0.5 = bilah terlihat, 0.5..1 = cakram tembus pandang
    H.pintu(u, sisi='kiri')                              # pintu geser belakang, 0 tertutup .. 1 terbuka; sisi 'kiri' (+Y) | 'kanan' (-Y)
    H.lampu(t, nyala=1, sorot=0, kabin=1)                # navigasi merah/hijau/putih, suar atas berkedip, lampu sorot 0..1, terang kabin
    H.duduk(W, 'bos_ki', **EKS)                          # tokoh (Dio/Wisnu/Muhajir/...) duduk; kata kunci lain diteruskan ke pose()
    H.turunkan(W, 'tanah', arah=0)                       # lepaskan dari kursi, berdiri di titik pijak (koordinat dunia)

INDUK    H.G adalah satu Empty induk (menghadap +X): boleh dipindah, diputar, diskalakan (skala=... saat dibuat atau H.G.scale), dan dijadikan anak benda lain.
         Helikopter() tidak menghapus isi adegan, jadi aman dipanggil di set yang sudah jadi. Jangan panggil reset() sesudahnya.
         Untuk helikopter kecil di peta: Helikopter(skala=.3, pilot=True), lalu H.lampu(t, kabin=0) supaya lebih ringan.
UKURAN   satuan dunia Seri Sales, tokoh skala 1.5. Panjang badan 12,4; baling 13,2 (ujung ke ujung 14,5); tinggi 6,1; lebar badan 3,5.
         Titik asal = tanah, tepat di bawah poros baling. Moncong +X, kiri helikopter +Y (sama seperti mobil). Bebaskan jari-jari 8 satuan.
ANGGUK   negatif = moncong turun (maju), positif = moncong naik (mengerem sebelum mendarat). miring positif = rebah ke kanan (-Y).
BALING   H.baling(t, putar) memakai kecepatan tetap. Untuk menyalakan/mematikan mesin, beri sudut sendiri: H.baling(0, putar, sudut=derajat).
         Bilah berputar berlawanan jarum jam dari atas. Pada putar > 0.5 bilah diganti cakram, jadi tidak perlu motion blur.
KURSI    'pilot' (kanan depan, sudah berisi pilot bila pilot=True), 'depan' (kiri depan), 'bos_ki' (kiri belakang, +Y), 'bos_ka' (kanan belakang).
         H.kursi[nama] = titik lantai di bawah pinggul (koordinat badan). Semua penumpang menghadap moncong. DUDUK = pose bawaan.
PIJAK    H.titik(nama, sisi) koordinat dunia: 'ambang' (lantai kabin di mulut pintu), 'pijakan' (anak tangga), 'tanah' (berdiri di luar, di samping pintu),
         'jauh' (tiga langkah dari pintu, di luar lingkar pintu). H.arah_keluar(sisi) = rot tokoh supaya menghadap ke luar.
         Tinggi ambang 0,95, pijakan 0,52. Tinggi mulut pintu 2,9, jadi tokoh berdiri (3,4) harus menunduk: condong=(18..25, 0, 0).
         Jalur: ambang -> pijakan -> tanah -> jauh. Bilah ada di ketinggian 5,6 ke atas, jauh di atas kepala.
PERIKSA  H.periksa(T) -> jarak terdekat (satuan dunia) badan tokoh ke dinding, atap, dan pintu kabin; harus > 0.
Animasi  pakai render.use_persistent_data = False bila ada tokoh. Badan, pintu, baling: benda tetap, hanya digerakkan.
Uji      python helikopter.py <folder> <depan,samping,belakang,atas,kabin> [lebar] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, contextlib
import mobil_sigra as ms, lib
from lib import *
from mathutils import Matrix
from tokoh import kapsul
import tokoh
def selang(P, R, m, G=None, seg=6): return tokoh.selang(P, [R[min(i, len(R)-1)] for i in range(len(P))], m, G, seg)
A_, S, Co, pi = np.array, math.sin, math.cos, math.pi
SK = 2.0                                                   # 1 satuan model = 2 satuan dunia
TOKOH = 1.5                                                # skala tokoh Seri Sales
PUTIH, MERAH, ABU = '#F0F1F3', '#D20A18', '#23262C'
LANTAI = .475                                              # tinggi lantai kabin (satuan model)
HX, HZ_ = 0.0, 2.90                                        # poros dan tinggi kepala rotor
RB = 3.30                                                  # jari-jari baling utama
TX, TY, TZ, TR = -3.52, .235, 2.03, .50                    # baling ekor
XA, XB, XC = .965, .075, -.875                             # tiang depan, tiang tengah, tiang belakang (batas pintu)
ZP, ZQ = .520, 1.985                                       # tepi bawah dan atas pintu
KURSI = dict(pilot=(.70, -.375), depan=(.70, .375), bos_ki=(-.47, .385), bos_ka=(-.47, -.385))
DUDUK = dict(pinggul=(0, 0, -.335), kaki_ki=(-.12, -.40, 0), kaki_ka=(.12, -.40, 0), arah_ki=(0, 0, -4), arah_ka=(0, 0, 4), lutut=(0, -.3, 1),
             ki=(-.135, -.30, .765), ka=(.135, -.30, .765), siku_ki=(-1, .55, -.5), siku_ka=(1, .55, -.5), bentuk_ki='santai', bentuk_ka='santai', jempol_ki=(1, -.2, .3), jempol_ka=(-1, -.2, .3), condong=(-3, 0, 0))

# ------------------------------------------------------------------ permukaan badan: F(p) = 0
def T(P, sig=.05): return ms.Tabel(P, sig)
LB = T([(-4.4, .085), (-3.6, .095), (-2.6, .135), (-2.05, .175), (-1.75, .29), (-1.4, .56), (-1.10, .77), (-.85, .855), (-.5, .872), (.5, .872), (3, .872)], .10)
AT = T([(-4.4, 1.99), (-3.6, 1.975), (-2.6, 1.985), (-2.05, 2.00), (-1.7, 2.05), (-1.3, 2.115), (-.9, 2.15), (0, 2.16), (3, 2.16)], .12)
BW = T([(-4.4, 1.82), (-3.6, 1.785), (-2.6, 1.715), (-2.1, 1.64), (-1.75, 1.42), (-1.4, 1.05), (-1.05, .63), (-.75, .41), (-.4, .335), (0, .32), (3, .32)], .10)
PK = T([(-4.4, 2), (-2.2, 2), (-1.2, 2.6), (-.6, 2.95), (.6, 2.9), (1.4, 2.35), (2.3, 2.1)], .12)
X0, XN = .55, 2.28                                          # mulai menutup, ujung moncong
def badan_(p):
    x, y, z = p[..., 0], np.abs(p[..., 1]), p[..., 2]; t = np.clip((x-X0)/(XN-X0), 0, 1.6); u = np.clip((x-X0)/(XN-X0), 0, 1); u = u*u*(3-2*u)
    zc = (AT(x)+BW(x))/2-.30*u; ha = AT(x)-zc; hb = zc-BW(x); n = PK(x); t2 = t**2.05+1e-9; h = np.where(z > zc, ha, hb)
    a = np.where(z > zc, 1.0, 1.0); g = ((y/LB(x))**n+(np.abs(z-zc)/h)**n+1e-12)**(2.0/n)
    r = np.sqrt(g+t2*a)                                     # moncong menutup membulat
    return (r-1)*np.minimum(LB(x), .8)
CL = T([(-2.3, .02), (-1.85, .10), (-1.5, .25), (-1.0, .36), (-.3, .43), (.2, .43), (.5, .36), (.72, .22), (.88, .02)], .07)     # rumah mesin: setengah lebar
CA = T([(-2.3, 1.90), (-1.85, 2.10), (-1.45, 2.36), (-1.0, 2.52), (-.3, 2.62), (.15, 2.60), (.45, 2.46), (.72, 2.26), (.95, 2.0)], .09)
def rumah_(p):
    x, y, z = p[..., 0], np.abs(p[..., 1]), p[..., 2]; h = np.maximum(CA(x)-1.75, .03); n = 3.2
    return ((np.maximum(y/np.maximum(CL(x), .02), 0)**n+(np.where(z > 1.75, (z-1.75)/h, (1.75-z)/.08))**n+1e-12)**(1/n)-1)*.38+np.maximum(-2.05-x, 0)*2+np.maximum(x-.86, 0)*4
def smin(a, b, k): h = np.maximum(k-np.abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def F(p): return smin(badan_(p), rumah_(p), .13)

def dalam_(q, P):
    """titik di dalam segi banyak, disapu per tepi (jauh lebih cepat dari versi semua lawan semua)"""
    i = np.argsort(q[:, 1]); x, y = q[i].T; r = np.zeros(len(q), bool); a, b = P, np.roll(P, -1, 0); lo, hi = np.searchsorted(y, np.minimum(a[:, 1], b[:, 1])), np.searchsorted(y, np.maximum(a[:, 1], b[:, 1]))
    for (ax, ay), (bx, by), l, h in zip(a, b, lo, hi):
        if h > l and ay != by: r[l:h] ^= x[l:h] < ax+(y[l:h]-ay)/(by-ay)*(bx-ax)
    o = np.zeros(len(q), bool); o[i] = r; return o
def jarak_(q, P):
    from mathutils.kdtree import KDTree
    k = KDTree(len(P)); [k.insert((a, b, 0), i) for i, (a, b) in enumerate(P.tolist())]; k.balance(); return A_([k.find((a, b, 0))[2] for a, b in q.tolist()]) if len(q) else np.zeros(0)
@contextlib.contextmanager
def permukaan():
    """alat panel milik mobil_sigra dipinjam dengan permukaan helikopter"""
    lama = ms.F, ms.dalam, ms.jarak; ms.F, ms.dalam, ms.jarak = F, dalam_, jarak_
    try: yield
    finally: ms.F, ms.dalam, ms.jarak = lama

def simpan_panel(M, tepi, m, G, hol, k):
    """hitungan panel disimpan di folder sementara komputer; pemakaian berikutnya tinggal dibaca"""
    import hashlib, tempfile
    h = hashlib.md5(open(os.path.abspath(__file__), 'rb').read().split(b'# --- kulit')[0]); [h.update(np.round(np.asarray(q, float), 6).tobytes()) for q in [tepi, *hol]]; h.update(repr((type(M).__name__, sorted(k.items()))).encode()); d = os.path.join(tempfile.gettempdir(), 'heli_panel'); os.makedirs(d, exist_ok=True); f = f'{d}/{h.hexdigest()}.npz'
    if not os.path.exists(f):
        o = ms.panel(M, tepi, m, G, hol, **k); me = o.data; V = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', V); N = np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector', N); I = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', I); vn = np.zeros((len(me.vertices), 3)); vn[I] = N.reshape(-1, 3)
        np.savez(f+f'.{os.getpid()}.npz', V=V.reshape(-1, 3), F=I.reshape(-1, 3), N=vn); os.replace(f+f'.{os.getpid()}.npz', f); return o
    q = np.load(f); me = bpy.data.meshes.new('panel'); me.from_pydata(q['V'].tolist(), [], q['F'].tolist()); o = link('panel', me, m, G); me.polygons.foreach_set('use_smooth', [True]*len(q['F'])); me.normals_split_custom_set_from_vertices(q['N'].tolist()); return o

def sumbu(x): return np.where(x > .2, 1.2, 1.2+(np.interp(-x, [-.2, .9, 1.4, 2.05, 3.6, 4.4], [0, .0, .30, .62, .68, .70])))
class Tabung:
    """(x, phi*R): badan dibuka seperti gulungan, phi 0 = atas, + ke kiri helikopter (+Y)"""
    R = .95
    def ke3(k, q): x, f = q[:, 0], q[:, 1]/k.R; return ms.tembak(np.stack([x, 0*x, sumbu(x)], -1), np.stack([0*x, np.sin(f), np.cos(f)], -1))
    def ke2(k, p): x, y, z = p.T; return np.stack([x, k.R*np.arctan2(y, z-sumbu(x))], -1)
class Moncong:
    """proyeksi jarak-sama dari titik di dalam kabin ke arah +X"""
    C, R = A_([.90, 0, 1.15]), 1.05
    def ke3(k, q):
        w = np.hypot(q[:, 0], q[:, 1])+1e-9; a = w/k.R; d = np.stack([np.cos(a), np.sin(a)*q[:, 0]/w, np.sin(a)*q[:, 1]/w], -1); return ms.tembak(np.tile(k.C, (len(q), 1)), d)
    def ke2(k, p): d = p-k.C; d = d/np.linalg.norm(d, axis=1, keepdims=True); a = np.arccos(np.clip(d[:, 0], -1, 1)); w = np.hypot(d[:, 1], d[:, 2])+1e-9; return np.stack([k.R*a*d[:, 1]/w, k.R*a*d[:, 2]/w], -1)
TB, MC = Tabung(), Moncong()

def garis(v, pts, halus=False, n=14):
    """garis di permukaan; 's' = (x, z) dari samping kiri, 'f' = (y, z) dari depan, 't' = (x, y) dari atas"""
    if halus: pts = [(p.x, p.y) for p in catmull([(a, b, 0) for a, b in pts], n)]
    q = ms.rapat(pts, .008) if len(pts) > 1 else A_(pts, float); a, b = q.T; o = 0*a; e = lambda d: np.tile(A_(d, float), (len(a), 1))
    if v == 's': return ms.tembak(np.stack([a, o, b], -1), e((0, 1, 0)))
    if v == 'f': return ms.tembak(np.stack([o+.9, a, b], -1), e((1, 0, 0)))
    if v == 't': return ms.tembak(np.stack([a, b, o+1.75], -1), e((0, 0, 1)))
def tumpul(P, r=.09, n=9):
    """segi banyak 2D dengan sudut dibulatkan"""
    out = []; N = len(P)
    for i in range(N):
        a, b, c = [A_(P[(i+k) % N][:2], float) for k in (-1, 0, 1)]; q = P[i][2] if len(P[i]) > 2 else r; u, v = a-b, c-b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); q1, q2 = min(q, lu*.48), min(q, lv*.48); s, e = b+u/lu*q1, b+v/lv*q2
        out += [tuple(s*(1-t)**2+2*b*t*(1-t)+e*t*t) for t in np.linspace(0, 1, n)]
    return out
def cermin(P): return (P*A_([1, -1, 1]))[::-1]
def tutup(P): return np.vstack([P, P[:1]])

# ------------------------------------------------------------------ bahan
def cat_livery(lapis='#8E8A84'):
    """cat mutiara; lis merah dan perut abu dihitung dari koordinat asal (UV = x, z), jadi tepinya tajam dan ikut pintu"""
    k = 'heli_cat'
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new(k); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; I = b.inputs; L = t.links.new
    N = lambda q, **a: (lambda o: ([setattr(o, p, v) for p, v in a.items()], o)[1])(t.nodes.new('ShaderNode'+q))
    s = N('SeparateXYZ'); L(N('UVMap', uv_map='asal').outputs[0], s.inputs[0]); x01 = N('MapRange'); L(s.outputs[0], x01.inputs[0]); [setattr(x01.inputs[i], 'default_value', v) for i, v in ((1, -4.2), (2, 2.4), (3, 0), (4, 1))]
    def lengkung(P):
        """z(x) sebagai kurva, dikembalikan sebagai z - kurva"""
        c = N('FloatCurve'); L(x01.outputs[0], c.inputs[1]); cv = c.mapping.curves[0]; P = [((x+4.2)/6.6, z/3) for x, z in P]
        while len(cv.points) < len(P): cv.points.new(.5, .5)
        for q, (x, z) in zip(cv.points, P): q.location = (x, z)
        c.mapping.update(); a = N('Math', operation='MULTIPLY_ADD'); L(c.outputs[0], a.inputs[0]); a.inputs[1].default_value = -3; L(s.outputs[1], a.inputs[2]); return a.outputs[0]
    def tajam(v, a=.0014): r = N('MapRange'); L(v, r.inputs[0]); r.inputs[1].default_value = -a; r.inputs[2].default_value = a; return r.outputs[0]
    def kali(a, c, op='MULTIPLY'): q = N('Math', operation=op); L(a, q.inputs[0]); L(c, q.inputs[1]) if hasattr(c, 'links') else setattr(q.inputs[1], 'default_value', c); return q.outputs[0]
    def balik(a): q = N('Math', operation='SUBTRACT'); q.inputs[0].default_value = 1; L(a, q.inputs[1]); return q.outputs[0]
    pita = lambda bw, at: kali(tajam(lengkung(bw)), balik(tajam(lengkung(at))))
    merah = pita(LIS[0], LIS[1]); garis2 = pita(LIS[2], LIS[3]); perut = balik(tajam(lengkung(PERUT)))
    def warna(f, a, c): q = N('Mix', data_type='RGBA'); L(f, q.inputs[0]); L(a, q.inputs[6]) if hasattr(a, 'links') else setattr(q.inputs[6], 'default_value', (*lin(a), 1)); q.inputs[7].default_value = (*lin(c), 1); return q.outputs[2]
    c = warna(garis2, PUTIH, '#565B64'); c = warna(merah, c, MERAH); c = warna(perut, c, ABU); L(c, I['Base Color'])
    I['Roughness'].default_value = .26; I['Coat Weight'].default_value = 1; I['Coat Roughness'].default_value = .02; I['Coat IOR'].default_value = 1.6; I['Sheen Weight'].default_value = 0
    g = N('NewGeometry'); d = N('BsdfDiffuse'); d.inputs[0].default_value = (*lin(lapis), 1); x = N('MixShader'); L(g.outputs['Backfacing'], x.inputs[0]); L(b.outputs[0], x.inputs[1]); L(d.outputs[0], x.inputs[2]); L(x.outputs[0], t.nodes['Material Output'].inputs[0])
    lib._m[k] = m; return m
# lis merah menyapu: tipis di moncong, melebar lewat pintu, naik ke sirip ekor
LIS = ([(-4.2, 1.84), (-3.0, 1.795), (-2.2, 1.69), (-1.5, 1.38), (-.8, 1.04), (0, .855), (1.0, .795), (1.9, .855), (2.4, .90)],
       [(-4.2, 1.945), (-3.0, 1.915), (-2.2, 1.865), (-1.5, 1.66), (-.8, 1.265), (0, 1.00), (1.0, .885), (1.9, .885), (2.4, .905)],
       [(-4.2, 1.80), (-3.0, 1.762), (-2.2, 1.64), (-1.5, 1.315), (-.8, .985), (0, .815), (1.0, .765), (1.9, .835), (2.4, .89)],
       [(-4.2, 1.82), (-3.0, 1.780), (-2.2, 1.665), (-1.5, 1.345), (-.8, 1.012), (0, .835), (1.0, .780), (1.9, .844), (2.4, .895)])
PERUT = [(-4.2, 1.40), (-3.0, 1.55), (-2.2, 1.46), (-1.5, 1.12), (-.8, .74), (0, .60), (1.0, .57), (1.9, .66), (2.4, .76)]

def cakram_bahan(nama, bilah, warna_ujung, r0):
    """cakram baling: tembus pandang, 4 bayang bilah lembut memudar ke belakang, cincin ujung merah tipis"""
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links.new; N = lambda q, **a: (lambda o: ([setattr(o, p, v) for p, v in a.items()], o)[1])(t.nodes.new('ShaderNode'+q))
    M = lambda op, a, b=0.0: (lambda q: ([L(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b))], q.outputs[0])[1])(N('Math', operation=op))
    p = N('SeparateXYZ'); L(N('UVMap', uv_map='polar').outputs[0], p.inputs[0]); r, a = p.outputs[0], p.outputs[1]                        # r 0..1, a = putaran 0..1
    f = M('FRACT', M('MULTIPLY', a, float(bilah))); bayang = M('POWER', M('SUBTRACT', 1.0, M('MULTIPLY', M('ABSOLUTE', M('SUBTRACT', f, .5)), 2.0)), 3.0)
    tepi = M('SMOOTH_MIN', M('MULTIPLY', M('SUBTRACT', 1.0, r), 60.0), 1.0); dalam = M('MINIMUM', M('MAXIMUM', M('MULTIPLY', M('SUBTRACT', r, r0), 8.0), 0.0), 1.0)
    al = M('MULTIPLY', M('MULTIPLY', M('ADD', .085, M('MULTIPLY', bayang, .17)), dalam), M('MAXIMUM', tepi, 0.0)); uj = M('GREATER_THAN', r, .945); al = M('ADD', al, M('MULTIPLY', M('MULTIPLY', uj, .10), M('MAXIMUM', tepi, 0.0)))
    k = N('Math', operation='MULTIPLY'); k.name = 'kuat'; L(al, k.inputs[0]); k.inputs[1].default_value = 1
    c = N('Mix', data_type='RGBA'); L(uj, c.inputs[0]); c.inputs[6].default_value = (*lin('#3A3F47'), 1); c.inputs[7].default_value = (*lin(warna_ujung), 1)
    d = N('BsdfDiffuse'); L(c.outputs[2], d.inputs[0]); x = N('MixShader'); L(k.outputs[0], x.inputs[0]); L(N('BsdfTransparent').outputs[0], x.inputs[1]); L(d.outputs[0], x.inputs[2]); L(x.outputs[0], N('OutputMaterial').inputs[0]); return m

def bahan_():
    b = ms.bahan
    return dict(cat=cat_livery(), abu=b('heli_abu', ABU, .28, 0, 1), hitam=b('heli_hitam', '#0B0C0E', .5), satin=b('heli_satin', '#1A1C20', .38, .2, .2), karet=b('heli_karet', '#141518', .75), krom=b('heli_krom', '#E9EDF1', .12, .95), baja=b('heli_baja', '#8F959D', .28, .95), titan=b('heli_titan', '#5B544E', .36, .95),
                putih=b('heli_putih', PUTIH, .24, 0, 1), merah=b('heli_merah', MERAH, .25, 0, 1), kulit=b('heli_kulit', '#C9A27C', .46, 0, .15), kulit2=b('heli_kulit2', '#8C6242', .48, 0, .15), jahit=b('heli_jahit', '#F3E7D3', .7), karpet=b('heli_karpet', '#3A3532', .95), lapis=b('heli_lapis', '#CFC8BD', .7), lapis2=b('heli_lapis2', '#5A4A3E', .55), kayu=b('heli_kayu', '#4A2A18', .18, 0, 1), emas=b('heli_emas', '#D2A85A', .22, .95),
                layar=b('heli_layar', '#07090C', .12, 0, .6), biru=b('heli_biru', '#2C7BC8', .4, 0, 0, 1.1), coklat=b('heli_tanah', '#7A4E25', .5, 0, 0, .7), hijau=b('heli_hijau', '#46D07A', .4, 0, 0, 1.2), garisl=b('heli_garisl', '#F4F7FA', .4, 0, 0, 1.3),
                kaca=ms.kaca('heli_depan', '#E9F1F3', 1.5), kacas=ms.kaca('heli_samping', '#D3DEE1', 1.5), mika=ms.kaca('heli_mika', '#F2F6FA', 1.45), bilah=b('heli_bilah', '#24272C', .42, .1, .25), kuning=b('heli_kuning', '#F2B51C', .4, 0, .4))

def gabung_(objs, G, nama):
    """satukan banyak benda kecil (bahan boleh berbeda) menjadi satu mesh; ringan di adegan"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, Fc, Mi, Sm, mats = [], [], [], [], []; inv = G.matrix_world.inverted()
    for o in objs:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); W = inv@o.matrix_world; k = len(V); V += [(W@v.co)[:] for v in me.vertices]; neg = W.determinant() < 0; ml = [s.material for s in o.material_slots] or [None]
        for p in me.polygons:
            f = [k+i for i in p.vertices]; Fc.append(f[::-1] if neg else f); q = ml[min(p.material_index, len(ml)-1)]
            if q not in mats: mats.append(q)
            Mi.append(mats.index(q)); Sm.append(p.use_smooth)
        e.to_mesh_clear()
    me = bpy.data.meshes.new(nama); me.from_pydata(V, [], Fc); [me.materials.append(q) for q in mats]; me.polygons.foreach_set('material_index', Mi); me.polygons.foreach_set('use_smooth', Sm); me.update(); me.set_sharp_from_angle(angle=math.radians(38))
    for o in objs: d = o.data; bpy.data.objects.remove(o); d and d.users == 0 and (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.curves).remove(d)
    n = bpy.data.objects.new(nama, me); bpy.context.scene.collection.objects.link(n); n.parent = G; return n

class Kumpul_:
    """semua benda yang dibuat di dalam blok 'with' disatukan"""
    def __init__(s, G, nama): s.G, s.nama = G, nama
    def __enter__(s): s.ada = set(bpy.data.objects); return s
    def __exit__(s, *a):
        if a[0]: return
        baru = [o for o in bpy.data.objects if o not in s.ada]; kos = [o for o in baru if o.type == 'EMPTY']; s.o = gabung_([o for o in baru if o.type != 'EMPTY'], s.G, s.nama); [bpy.data.objects.remove(o) for o in kos]

# ------------------------------------------------------------------ helikopter
class Helikopter:
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, pilot=True, parent=None):
        s.G = empty(loc, rot, SK*skala, parent); s.G.name = 'helikopter'; s.G.rotation_mode = 'XYZ'; s.B = bahan_(); s.kursi = {k: Vector((x, y, LANTAI)) for k, (x, y) in KURSI.items()}; s._buka = dict(kiri=0, kanan=0)
        with permukaan(): s.bodi(); s.rinci()
        s.kabin(); s.ekor(); s.kaki(); s.rotor(); s.lampu_()
        if pilot: s.pilot()
        s.baling(0, 0); s.pintu(0); s.pintu(0, 'kanan'); s.lampu(0, 1, 0); bpy.context.view_layer.update()

    # --- kulit --------------------------------------------------------
    def panel(s, M, tepi, m, G, hol=(), **k):
        o = simpan_panel(M, tepi, m, G, hol, k); o.name = 'heli_panel'; uv = o.data.uv_layers.new(name='asal'); co = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vi = np.empty(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', vi)
        uv.data.foreach_set('uv', co[vi][:, [0, 2]].ravel()); return o
    def bodi(s):
        B, G = s.B, s.G; g = garis
        # tepi pintu dan kaca (dari samping kiri)
        depan = tumpul([(XA-.012, ZP+.02), (XA-.012, 1.10, .02), (XA-.040, ZQ-.02, .10), (XB+.018, ZQ, .05), (XB+.018, ZP, .05)], .07)
        blk = tumpul([(XB-.012, ZP, .06), (XB-.012, ZQ, .06), (XC, ZQ-.012, .15), (XC, ZP, .10)], .08)
        k_dpn = tumpul([(.875, 1.06, .10), (.835, 1.885, .13), (XB+.085, 1.905, .08), (XB+.085, 1.10, .08)], .1); k_blk = tumpul([(XB-.085, 1.13, .10), (XB-.085, 1.905, .10), (XC+.095, 1.888, .17), (XC+.095, 1.20, .16)], .1)
        k_kecil = tumpul([(-.985, 1.36, .07), (-.985, 1.86, .10), (-1.30, 1.835, .12), (-1.42, 1.60, .10)], .08)
        s.tepi = dict(depan=depan, belakang=blk, k_depan=k_dpn, k_belakang=k_blk)
        E = {k: tutup(g('s', tutup(A_(v)))) for k, v in dict(depan=depan, blk=blk, kd=k_dpn, kb=k_blk, kk=k_kecil).items()}; s.E = E
        # kulit utama: satu lembar dari tiang depan sampai ujung ekor
        n = 160; f = np.linspace(-pi*.9995, pi*.9995, n)*TB.R; cin = lambda x: TB.ke3(np.stack([0*f+x, f], -1)); u = np.linspace(XA, -3.62, 400); sisi = lambda q: TB.ke3(np.stack([u, 0*u+q], -1))
        luar = np.vstack([cin(XA), sisi(f[-1])[1:], cin(-3.62)[::-1][1:], sisi(f[0])[::-1][1:-1]])
        s.panel(TB, luar, B['cat'], G, [E['depan'], cermin(E['depan']), E['blk'], cermin(E['blk']), E['kk'], cermin(E['kk'])], g=.030, gap=.0010, bibir=.030)
        # hidung: bingkai dengan empat jendela
        tdp = tumpul([(.030, 1.02, .05), (.030, 2.16, .02), (.90, 2.16, .02), (.90, 1.0, .02)], .05)
        q = lambda P: MC.ke3(A_(P, float))
        kaca_d = q(tumpul([(.030, -.02, .06), (.030, 1.36, .05), (.62, 1.22, .12), (1.055, .60, .22), (1.13, .08, .16), (.74, -.10, .22)], .1, 12)); dagu = q(tumpul([(.14, -.34, .09), (.50, -.27, .10), (.86, -.34, .10), (.80, -.62, .14), (.40, -.72, .16), (.14, -.66, .10)], .1))
        ring = cin(XA)
        s.panel(MC, ring, B['cat'], G, [kaca_d, cermin(kaca_d), dagu, cermin(dagu)], g=.026, gap=.0014, bibir=.030); s.kd = kaca_d; s.dagu = dagu
        for P in (kaca_d, dagu):
            for Q in (P, cermin(P)): s.panel(MC, Q, B['kaca'], G, g=.024, off=-.003, bibir=0, roll=.002, gap=-.001); [ms.ikut(Q+ms.normal(Q)*-.001, .0065, B['karet'], G, 1, True)]
        for sg in (1, -1):
            c = (lambda P: P if sg > 0 else cermin(P)); s.panel(TB, c(E['kk']), B['kacas'], G, off=-.003, bibir=0, roll=.002, gap=-.001); ms.ikut(c(E['kk']), .0065, B['karet'], G, 1, True)
            # pintu depan (tetap) dan pintu geser belakang (benda sendiri)
            for x0, x1 in ((XB-.055, XB+.060), (XA-.060, XA+.004)): s.panel(TB, c(tutup(g('s', tutup(A_(tumpul([(x0, ZP-.02), (x0, ZQ+.02), (x1, ZQ+.02), (x1, ZP-.02)], .01)))))), B['karet'], G, off=-.050, bibir=0, g=.04)      # karet penutup celah
            s.panel(TB, c(E['depan']), B['cat'], G, [c(E['kd'])], g=.026); s.panel(TB, c(E['kd']), B['kacas'], G, off=-.003, bibir=0, roll=.002, gap=-.001); ms.ikut(c(E['kd']), .0065, B['karet'], G, 1, True)
            D = empty(parent=G); D.name = 'pintu_kiri' if sg > 0 else 'pintu_kanan'; setattr(s, D.name, D)
            s.panel(TB, c(E['blk']), B['cat'], D, [c(E['kb'])], g=.026); s.panel(TB, c(E['kb']), B['kacas'], D, off=-.003, bibir=0, roll=.002, gap=-.001); ms.ikut(c(E['kb']), .0065, B['karet'], D, 1, True)
            with Kumpul_(D, 'pintu_dalam'):                       # lapisan dalam pintu: karton kulit, sandaran tangan
                dl = tumpul([(XB-.055, ZP+.05, .05), (XB-.055, 1.10, .05), (XC+.08, 1.17, .08), (XC+.06, ZP+.05, .08)], .06); P = tutup(g('s', tutup(A_(dl)))); s.panel(TB, c(P), B['lapis'], D, off=-.034, bibir=0, g=.05)
                p2 = tumpul([(XB-.09, ZP+.10, .05), (XB-.09, .92, .05), (XC+.12, .97, .06), (XC+.10, ZP+.10, .06)], .05); s.panel(TB, c(tutup(g('s', tutup(A_(p2))))), B['kulit'], D, off=-.040, bibir=0, g=.05)
                s.gagang(-.76+0*sg, 1.045, sg, D)

    def di(s, x, z, sg=1, off=0): p = garis('s', [(x, z)])[0]; n = ms.normal(p[None])[0]; p = p+n*off; return Vector((p[0], sg*p[1], p[2])), Vector((n[0], sg*n[1], n[2]))
    def gagang(s, x, z, sg, D):
        B = s.B; P = [s.di(x+dx, z, sg, o)[0] for dx, o in ((.085, .003), (.078, .022), (.04, .030), (0, .031), (-.04, .030), (-.078, .022), (-.085, .003))]; selang(catmull(P, 6), [.0105]*37, B['krom'], D, 4)
        a = np.linspace(0, 2*pi, 30)[:-1]; ms.panel(TB, garis('s', [(x+.072*Co(t), z+.030*S(t)) for t in a]+[(x+.072, z)]), B['hitam'], D, off=.001, bibir=0, roll=.001, g=.02, sg=sg); q, _ = s.di(x-.135, z, sg, .003); ball(.010, q, B['krom'], D, 2)

    def rinci(s):
        """sambungan panel, paku keling, engsel, lubang mesin, knalpot, rel pintu, tulisan, wiper, antena"""
        B, G, g = s.B, s.G, garis
        with Kumpul_(G, 'heli_rinci'):
            gr = lambda P, r=.0026: selang([Vector(p) for p in P], [r]*len(P), B['hitam'], G, 1); paku = []
            def baris(P, off, jarak=.045):
                """paku keling di kedua sisi garis"""
                P = ms.rapat(P, jarak); n = ms.normal(P); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-9; e = np.cross(n, d); paku.extend([(p, m) for k in off for p, m in zip(P+e*k, n)])
            cin = lambda x, a, b: TB.ke3(np.stack([0*np.linspace(a, b, 90)+x, np.radians(np.linspace(a, b, 90))*TB.R], -1))
            for x in (-1.55, -2.10, -2.75, -3.30): P = cin(x, -178, 178); gr(P); baris(P, (.018, -.018), .035)
            mc = lambda x, a: cin(x, -a, a)
            for x, a in ((.40, 26), (-1.02, 24)): P = mc(x, a); gr(P); baris(P, (.016, -.016))
            for sg in (1, -1):
                sgn = A_([1, sg, 1])
                lr = g('s', [(.62, 2.10), (.2, 2.175), (-.4, 2.18), (-1.0, 2.15), (-1.45, 2.085)], True)*sgn; gr(lr); baris(lr, (.016,))                          # kaki rumah mesin
                P = g('s', [(XC-.03, ZQ+.055), (-1.25, 1.95), (-1.52, 1.86)], True)*sgn; gr(P); P = g('s', [(-1.05, 1.20), (-1.32, 1.27), (-1.55, 1.40)], True)*sgn; gr(P); baris(P, (.016,))
                kot = tumpul([(-1.06, .92), (-1.06, 1.14), (-1.34, 1.23), (-1.34, 1.06)], .03); P = g('s', tutup(A_(kot)))*sgn; gr(P)                                                                         # tutup bagasi
                kot = tumpul([(-.80, 2.25), (-.80, 2.44), (-1.10, 2.39), (-1.10, 2.23)], .03); P = g('s', tutup(A_(kot)))*sgn; gr(P); baris(P, (.014 if sg > 0 else -.014,), .04)                 # tutup servis mesin
                a = np.linspace(0, 2*pi, 40); P = g('s', [(-1.18+.05*Co(t), 1.60+.05*S(t)) for t in a])*sgn; gr(P); q, n = s.di(-1.18, 1.60, sg, .001); cyl(.012, .006, q, B['krom'], G, 0, n.to_track_quat('Z', 'Y').to_euler() and [math.degrees(v) for v in n.to_track_quat('Z', 'Y').to_euler()], 12)
                # rel pintu geser di belakang pintu
                P = [s.di(x, 1.075, sg, .010)[0] for x in np.linspace(XC-.03, -1.62, 26)]; selang(P, [.012]*26, B['satin'], G, 3); P = [s.di(x, ZQ+.028, sg, .008)[0] for x in np.linspace(XB+.02, XC-.10, 26)]; selang(P, [.010]*26, B['satin'], G, 3)
                # engsel dan gagang pintu depan
                for z in (.80, 1.02, 1.72): q, n = s.di(XA+.002, z, sg, .004); R = n.to_track_quat('Y', 'Z').to_euler(); box((.060, .016, .038), q, B['putih'] if z > 1 else B['abu'], G, .005, [math.degrees(v) for v in R]); kapsul(q+Vector((0, sg*.008, -.008)), q+Vector((0, sg*.008, .046)), .0075, B['baja'], G)
                s.gagang(XB+.13, 1.005, sg, G)
                # lubang udara mesin: corong gelap berbibir krom + sirip
                a = np.linspace(0, 2*pi, 60); O = [(.24+.155*Co(t), 2.385+.088*S(t)*(1+.15*Co(t))) for t in a]; P = g('s', O)*sgn; ms.panel(TB, g('s', O[:-1]), B['hitam'], G, off=.0015, bibir=0, g=.03, sg=sg); selang([Vector(p) for p in P+ms.normal(P)*.006], [.0115]*60, B['krom'], G, 3)
                for i in range(6): h = 2.385-.062+.025*i; w = .142*math.sqrt(max(0, 1-((h-2.385)/.088)**2)); P = [s.di(.24+w*q, h, sg, .010)[0] for q in np.linspace(-1, 1, 8)]; selang(P, [.0055]*8, B['baja'], G, 2)
                for i in range(5):                                                                                       # kisi pendingin di belakang
                    x = -1.18-.052*i; P = [s.di(x-.03*q, 2.205+.085*q, sg, .003)[0] for q in np.linspace(-.6, .8, 6)]; selang(P, [.0095]*6, B['hitam'], G, 2)
                # knalpot kembar
                p0 = Vector((-.98, sg*.20, 2.40)); d = Vector((-.78, sg*.42, .34)).normalized(); K = empty(p0, 0, 1, G); K.rotation_euler = d.to_track_quat('Y', 'Z').to_euler(); ms.bubut([(.092, .0), (.094, .24), (.104, .36), (.107, .40), (.099, .404), (.090, .36), (.082, .16), (.0, .14)], B['titan'], K, 48); ms.bubut([(.100, .19), (.106, .20), (.106, .225), (.100, .235)], B['baja'], K, 48)
            # wiper, tiang tengah, antena, pitot, pemotong kabel
            for sg in (1, -1):
                q = MC.ke3(A_([[sg*.16, -.045]]))[0]; w = MC.ke3(np.stack([np.linspace(sg*.16, sg*.115, 14), np.linspace(-.045, .56, 14)], -1)); n = ms.normal(w); w = w+n*.022; selang([Vector(p) for p in w], [.0075-.003*i/13 for i in range(14)], B['satin'], G, 3); cyl(.02, .03, q, B['satin'], G, .004, (0, 90, 0), 20)
                b = MC.ke3(np.stack([np.linspace(sg*.135, sg*.095, 16), np.linspace(.12, .72, 16)], -1)); b = b+ms.normal(b)*.008; selang([Vector(p) for p in b], [.0055]*16, B['karet'], G, 2)
            q = MC.ke3(A_([[0, -.30]]))[0]; kapsul(q-Vector((.03, 0, 0)), q+Vector((.20, 0, -.01)), .010, B['baja'], G, .006); 
            for y in (.0,): q = Vector((1.12, y, 2.08)); hull([(q.x+a, y+b, q.z+c) for a, c in ((.10, -.05), (-.10, -.02), (-.04, .11), (.0, .12)) for b in (-.007, .007)], B['satin'], G, .003)
            for x, h in ((-1.95, .17), (-2.45, .14)): z = float(AT(x)); hull([(x+a, b, z+c) for a, c in ((.07, -.02), (-.06, -.02), (-.10, h), (-.05, h)) for b in (-.008, .008)], B['putih'], G, .004)
            z = float(BW(-2.4)); hull([(-2.4+a, b, z+c) for a, c in ((.06, .02), (-.05, .02), (-.09, -.13), (-.05, -.13)) for b in (-.008, .008)], B['satin'], G, .004)
            # paku keling: butir rendah jadi satu
            bm_v, bm_f = [], []
            for p, n in paku:
                n = n/np.linalg.norm(n); u = np.cross(n, [0, 0, 1.0] if abs(n[2]) < .9 else [1.0, 0, 0]); u /= np.linalg.norm(u); v = np.cross(n, u); k = len(bm_v); r = .0046
                bm_v += [tuple(p+(u*Co(a)+v*S(a))*r) for a in (pi*i/3 for i in range(6))]+[tuple(p+(u*Co(a)+v*S(a))*r*.6+n*.0018) for a in (pi*i/3 for i in range(6))]; bm_f += [(k+i, k+(i+1) % 6, k+6+(i+1) % 6, k+6+i) for i in range(6)]+[tuple(range(k+6, k+12))]
            mesh(bm_v, bm_f, B['putih'], G, 60)
        # tulisan di rumah mesin: terbaca benar dari kedua sisi
        for sg in (1, -1):
            for t, uk, xc, z, m in (('DAIHATSU', .150, -.36, 2.33, ms.bahan('heli_tulisan', '#D0061A', .62, spec=.15)),): s.tulis(t, uk, xc, z, sg, m)
        s.logo_moncong()

    def tulis(s, t, uk, xc, z, sg, m, off=.0025):
        o = text(t, uk, (0, 0, 0), m, None, (0, 0, 0), 0, 900, bevel=0); o.data.space_character = 1.06; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); [bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .035], cuts=1) for _ in range(3)]; bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        q = A_([(xc-sg*v.co.x*1.10, z+v.co.y+.0) for v in me.vertices]); p = ms.tembak(np.stack([q[:, 0], 0*q[:, 0], q[:, 1]], -1), np.tile(A_([0, 1., 0]), (len(q), 1))); p = p+ms.normal(p)*off; p[:, 1] *= sg; me.vertices.foreach_set('co', p.ravel()); me.update(); l = link('heli_tulis', me, None, s.G); return l
    def logo_moncong(s):
        p = MC.ke3(A_([[0, -.155]]))[0]; n = ms.normal(p[None])[0]; e = Vector(-n).to_track_quat('Y', 'Z'); L = ms.logo(s.G, Vector(p+n*.006), .050, 0, s.B['krom'], s.B['hitam']); L.rotation_mode = 'QUATERNION'; L.rotation_quaternion = e; s.lg = L

    # ---------------------------------------------------------------- kabin
    def kabin(s):
        B, G = s.B, s.G
        with permukaan(), Kumpul_(G, 'heli_kabin'):
            # lantai mengikuti bentuk badan
            xs = np.linspace(-.86, 1.62, 40); yy = [ms.tembak(A_([[x, 0, LANTAI-.012]]), A_([[0, 1., 0]]))[0][1]-.070 for x in xs]; V = [(x, sg*y, z) for z in (LANTAI-.012, LANTAI) for sg in (1, -1) for x, y in zip(xs, yy)]; n = len(xs)
            idx = lambda a, b, i: (a*2+b)*n+i; mesh(V, [(idx(a, 0, i), idx(a, 0, i+1), idx(a, 1, i+1), idx(a, 1, i)) for a in (0, 1) for i in range(n-1)]+[(idx(0, b, i), idx(0, b, i+1), idx(1, b, i+1), idx(1, b, i)) for b in (0, 1) for i in range(n-1)], B['karpet'], G)
            for sg in (1, -1): box((XB-XC-.10, .05, .018), ((XB+XC)/2, sg*.590, LANTAI-.004), B['baja'], G, .004)                                             # ambang pintu dari logam
            # sekat belakang mengikuti badan
            a = np.linspace(0, 2*pi, 90)[:-1]; P = ms.tembak(np.tile(A_([-.93, 0, 1.25]), (89, 1)), np.stack([0*a, np.sin(a), np.cos(a)], -1)); P = P-(P-A_([-.93, 0, 1.25]))*.035; mesh([(-.93, 0, 1.25)]+P.tolist(), [(0, 1+i, 1+(i+1) % 89) for i in range(89)], B['lapis'], G)
            box((.02, 1.30, .05), (-.915, 0, 1.52), B['kayu'], G, .008); box((.022, 1.30, .006), (-.913, 0, 1.575), B['emas'], G, 0)
            # plafon: lampu garis, kisi udara
            for sg in (1, -1): box((.62, .018, .006), (-.40, sg*.30, 2.085), B['garisl'], G, 0); [cyl(.026, .012, (x, sg*.42, 2.045), B['satin'], G, .003, n=20) for x in (-.18, -.55)]
            # kursi
            def kursi(x, y, mewah):
                J = empty((x, y, LANTAI), 0, 1, G); w, k1, k2 = (.52, B['kulit'], B['kulit2']) if mewah else (.47, B['satin'], B['abu'])
                h = TOKOH/SK; top = (.585-.335+.20-.112)*h*1.0; s.top = top                                             # bantalan tepat di bawah paha
                box((.40, w*.62, top-.13), (-.02, 0, 0), B['satin'], J, .02); box((.50, w, .11), (.015, 0, top-.125), k1, J, .042); box((.09, w*.98, .085), (.235, 0, top-.115), k2 if mewah else k1, J, .036)
                S_ = empty((-.205, 0, top-.06), 0, 1, J); S_.rotation_euler[1] = -math.radians(7); H_ = .70 if mewah else .80
                box((.10, w, H_), (-.065, 0, 0), k1, S_, .045); [box((.06, .075, H_*.86), (-.022, sg*(w/2-.040), .02), k2 if mewah else k1, S_, .028) for sg in (1, -1)]; [box((.012, w*.60, .006), (-.012, 0, .10+.105*i), k2, S_, .002) for i in range(5 if mewah else 0)]
                mewah or (box((.09, w*.56, .20), (-.075, 0, H_+.01), k1, S_, .04), [cyl(.008, .05, (-.075, q, H_-.02), B['krom'], S_, 0, n=10) for q in (-.07, .07)])
                if mewah:
                    for sg in (1, -1): box((.34, .055, .045), (.03, sg*(w/2+.018), top+.155), k2, J, .02); box((.05, .024, .21), (-.08, sg*(w/2+.004), top-.05), B['satin'], J, .006)
                    selang([Vector((-.010, q, .04+.62*i/9)) for i in range(10) for q in (0,)], [.0022]*10, B['jahit'], S_, 1); box((.004, .070, .034), (-.0135, 0, H_-.085), B['merah'], S_, .004)
                    for sg in (1, -1): box((.004, .034, H_-.06), (-.0145, sg*.125, .05), B['hitam'], S_, .001); box((.012, .046, .030), (-.016, sg*.125, H_-.16), B['krom'], S_, .003)       # sabuk pengaman
                else:
                    for sg in (1, -1): selang([Vector((-.005, sg*.115, H_-.02)), Vector((.012, sg*.10, .45)), Vector((.03, sg*.06, .10))], [.012]*3, B['hitam'], S_, 2)
            for k, (x, y) in KURSI.items(): kursi(x, y, k.startswith('bos'))
            # meja konsol di antara kursi bos: kayu mengilap, gelas
            box((.34, .12, .30), (-.44, 0, LANTAI), B['kayu'], G, .012); box((.36, .13, .012), (-.44, 0, LANTAI+.30), B['emas'], G, .004)
            # panel instrumen: rendah supaya pandangan ke depan lega
            hull([(x, y, z) for y in (-.56, .56) for x, z in ((1.44, 1.05), (1.72, 1.03), (1.74, .80), (1.50, .74), (1.40, .90))], B['satin'], G, .03); hull([(x, y, z) for y in (-.60, .60) for x, z in ((1.38, 1.075), (1.76, 1.045), (1.76, 1.03), (1.38, 1.055))], B['hitam'], G, .01)
            box((.40, .24, .36), (1.42, 0, LANTAI), B['satin'], G, .03)
            R = (0, 14, 0)
            def layar(y, w, h, jenis):
                Q = empty((1.413, y, .965), 0, 1, G); Q.rotation_euler[1] = math.radians(-13); b = lambda dy, dz, w_, h_, m, d=.004: box((d, w_, h_), (-.006-d/2, dy, dz-h_/2), m, Q, 0); box((.012, w, h), (0, 0, -h/2), B['layar'], Q, .006)
                if jenis == 0: b(0, h*.22, w*.86, h*.42, B['biru']); b(0, -h*.22, w*.86, h*.42, B['coklat']); b(0, 0, w*.5, .004, B['garisl'], .006); [b(sg*w*.38, 0, .012, h*.7, B['layar'], .006) for sg in (1, -1)]; [b(sg*w*.38, h*.1*q, .008, .003, B['garisl'], .008) for sg in (1, -1) for q in (-3, -2, -1, 0, 1, 2, 3)]
                else: b(0, 0, w*.86, h*.84, B['layar']); selang([Vector((-.012, .055*Co(a), .055*S(a))) for a in np.linspace(0, 2*pi, 30)], [.0018]*30, B['hijau'], Q, 1); b(0, .02, .004, .07, B['garisl'], .006); selang([Vector((-.012, .03*S(a*5)*a, .06*a-.05)) for a in np.linspace(0, 1.6, 12)], [.0022]*12, B['merah'], Q, 1); [b(-w*.34, -h*.3+.022*i, .03, .008, B['hijau'], .006) for i in range(5)]
            for y, w, j in ((-.42, .20, 0), (-.20, .20, 1), (.0, .15, 1), (.20, .20, 1), (.42, .20, 0)): layar(y, w, .155, j)
            for i in range(4):
                for k in range(3): cyl(.010, .012, (1.40-.0*k, -.075+.05*i, .69+.045*k), B['krom' if (i+k) % 3 else 'merah'], G, 0, (0, -90, 0), 12)
            for y in (-.375, .375):                                                                                                  # tongkat kendali, tuas, pedal
                selang(catmull([(1.22, y, LANTAI), (1.20, y, LANTAI+.18), (1.13, y, LANTAI+.32), (1.09, y, LANTAI+.42)], 5), [.011]*16, B['baja'], G, 3); kapsul((1.092, y, LANTAI+.41), (1.075, y, LANTAI+.50), .020, B['hitam'], G); [box((.02, .07, .10), (1.52, y*.72+q, LANTAI+.03), B['baja'], G, .006, (0, 20, 0)) for q in (-.08, .08)]
            # pegangan naik di tiang tengah
            for sg in (1, -1): x = XB+.0; y = float(ms.tembak(A_([[x, 0, 1.5]]), A_([[0, 1., 0]]))[0][1])-.085; selang(catmull([(x-.045, sg*(y+.03), 1.66), (x-.05, sg*(y-.01), 1.62), (x-.05, sg*(y-.01), 1.32), (x-.045, sg*(y+.03), 1.28)], 5), [.010]*16, B['krom'], G, 3)

    # ---------------------------------------------------------------- ekor
    def ekor(s):
        B, G = s.B, s.G
        def sayap(P, tebal, m, sumbu_='y', n=26):
            """bidang tipis berpenampang sayap; P = [(lead xyz, trail xyz)] dari pangkal ke ujung"""
            vs = []; up = Vector((0, 1, 0)) if sumbu_ == 'y' else Vector((0, 0, 1))
            for a, b, tk in P:
                a, b = Vector(a), Vector(b)
                for i in range(n): u = (1-Co(2*pi*i/n))/2; h = tk*(2.6*(math.sqrt(u)*.30-u*.13-u*u*.35+u**3*.28-u**4*.10))*(1 if i < n/2 else -1); vs.append(a.lerp(b, u)+up*h)
            k = len(P); return mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n)), tuple((k-1)*n+i for i in range(n))], m, G, 50)
        with Kumpul_(G, 'heli_ekor'):
            sp = lambda z, a, b, t: ((a, 0, z), (b, 0, z), t)
            sayap([sp(1.80, -3.10, -3.72, .10), sp(1.95, -3.18, -3.75, .10), sp(2.15, -3.32, -3.80, .095)], 0, B['putih']); sayap([sp(2.15, -3.32, -3.80, .095), sp(2.40, -3.48, -3.88, .080), sp(2.58, -3.60, -3.93, .065), sp(2.66, -3.68, -3.95, .045), sp(2.68, -3.75, -3.94, .01)], 0, B['merah'])
            sayap([sp(2.140, -3.312, -3.798, .0965), sp(2.158, -3.324, -3.803, .0965)], 0, B['abu'])
            sayap([sp(1.86, -3.15, -3.66, .09), sp(1.62, -3.32, -3.70, .075), sp(1.44, -3.47, -3.74, .055), sp(1.40, -3.55, -3.73, .01)], 0, B['abu'])
            selang(catmull([(-3.50, 0, 1.47), (-3.58, 0, 1.36), (-3.74, 0, 1.31), (-3.86, 0, 1.33)], 6), [.014]*19, B['baja'], G, 3)                              # pelindung ekor
            hz = lambda y, a, b, t: ((a, y, 1.855), (b, y, 1.855), t)
            sayap([hz(-.80, -2.79, -3.02, .008), hz(-.78, -2.74, -3.04, .035), hz(-.70, -2.70, -3.05, .045), hz(0, -2.62, -3.05, .055), hz(.70, -2.70, -3.05, .045), hz(.78, -2.74, -3.04, .035), hz(.80, -2.79, -3.02, .008)], 0, B['putih'], 'z')
            for sg in (1, -1): hull([(x, sg*.80+y, z) for x, z in ((-2.68, 1.80), (-2.80, 2.05), (-3.06, 2.10), (-3.10, 1.78), (-3.0, 1.70)) for y in (-.012, .012)], B['merah'], G, .008)
            # gardan ekor
            kapsul((TX, 0, TZ), (TX, TY-.07, TZ), .062, B['putih'], G, .05); cyl(.026, .13, (TX, TY-.09, TZ), B['baja'], G, .003, (-90, 0, 0), 24)

    # ---------------------------------------------------------------- kaki luncur
    def kaki(s):
        B, G = s.B, s.G
        with permukaan(): kena = {x: ms.tembak(A_([[x, 0, 1.0]]), A_([[0, .50, -.866]]))[0] for x in (-.64, -.14, .34, .56)}
        kena_ = kena; kena = lambda x: kena_[min(kena_, key=lambda k: abs(k-x))]
        with Kumpul_(G, 'heli_kaki'):
            for sg in (1, -1):
                y = sg*.98; P = catmull([(1.78, y, .235), (1.66, y, .125), (1.48, y, .055), (1.25, y, .040), (.6, y, .040), (-.4, y, .040), (-1.30, y, .040)], 10); selang(P, [.040]*len(P), B['abu'], G, 6); ball(.040, (1.78, y, .235), B['abu'], G, 3); ball(.040, (-1.30, y, .040), B['abu'], G, 3)
                for x in (1.05, .30, -.45, -1.10): box((.26, .05, .012), (x, y, 0), B['baja'], G, .004)
                for x in (.78, -.98): cyl(.056, .13, (x-.065, y, .040), B['satin'], G, .008, (0, 90, 0), 28)
                # pijakan: bawah pintu belakang (lebar) dan pintu depan
                for x0, x1 in ((-.70, -.08), (.28, .62)):
                    box((x1-x0, .20, .022), ((x0+x1)/2, sg*1.01, .238), B['satin'], G, .008); [box((.012, .17, .006), (x, sg*1.01, .259), B['kuning'] if i in (0, 99) else B['baja'], G, 0) for i, x in enumerate(np.linspace(x0+.03, x1-.03, int((x1-x0)/.045)))]
                    for x in (x0+.06, x1-.06): selang([Vector((x, y, .04)), Vector((x, y, .24))], [.014]*2, B['satin'], G, 3); yb = float(kena(x)[1]); selang([Vector((x, sg*.93, .242)), Vector((x, sg*(yb-.02), float(kena(x)[2])+.01))], [.012]*2, B['satin'], G, 3)
            for x in (.78, -.98):
                zb = float(BW(x)) if x < .5 else .335; zb = max(.32, min(zb, .62)); kk = [(.94, .15), (.83, .27), (.66, min(.36, zb-.02)), (.46, min(.42, zb+.01)), (.22, zb+.02)]; P = catmull([(x, -.98, .05), *[(x, -y, z) for y, z in kk], *[(x, y, z) for y, z in kk[::-1]], (x, .98, .05)], 8); selang(P, [.034]*len(P), B['abu'], G, 6)

    # ---------------------------------------------------------------- baling
    def rotor(s):
        B, G = s.B, s.G
        with Kumpul_(G, 'heli_tiang'):                                       # diam: tiang, piringan bawah, tiga tuas
            ms_ = empty((HX, 0, 0), 0, 1, G); cyl(.135, .05, (0, 0, 2.60), B['satin'], ms_, .012); cyl(.085, .08, (0, 0, 2.64), B['baja'], ms_, .01); cyl(.120, .022, (0, 0, 2.715), B['baja'], ms_, .005)
            for i in range(3): a = 2*pi*i/3+.4; kapsul((.15*Co(a), .15*S(a), 2.60), (.112*Co(a), .112*S(a), 2.725), .013, B['krom'], ms_)
        s.R = empty((HX, 0, HZ_), 0, 1, G); s.R.name = 'rotor'
        with Kumpul_(s.R, 'heli_kepala'):
            R = s.R; z = lambda q: q-HZ_; cyl(.038, .30, (0, 0, z(2.62)), B['krom'], R, .003, n=32); cyl(.116, .020, (0, 0, z(2.742)), B['titan'], R, .005); cyl(.105, .085, (0, 0, -.045), B['satin'], R, .015); cyl(.060, .060, (0, 0, .04), B['baja'], R, .012); ball(.052, (0, 0, .105), B['merah'], R, 3, (1, 1, .7)); [cyl(.009, .012, (.083*Co(a), .083*S(a), .040), B['krom'], R, 0, n=6) for a in (2*pi*i/8 for i in range(8))]
            for k in range(4):
                E = empty((0, 0, 0), 90*k, 1, R); box((.20, .110, .050), (.17, 0, -.025), B['satin'], E, .014); box((.25, .080, .064), (.35, 0, -.032), B['baja'], E, .018); [cyl(.013, .085, (x, y, -.045), B['krom'], E, .002, n=10) for x in (.41, .455) for y in (-.022, .022)]; kapsul((.20, -.075, -.010), (.33, -.075, -.010), .017, B['baja'], E)
                box((.05, .13, .024), (.30, .085, -.012), B['satin'], E, .006); kapsul((.070, .088, z(2.756)), (.295, .138, -.012), .0085, B['krom'], E); [ball(.0155, p, B['baja'], E, 2) for p in ((.070, .088, z(2.756)), (.295, .138, -.012))]      # batang pengendali
            for a in (.7, .7+pi): u = Vector((Co(a), S(a), 0)); kapsul(u*.05+Vector((0, 0, -.075)), u*.135+Vector((0, 0, -.105)), .012, B['titan'], R); kapsul(u*.135+Vector((0, 0, -.105)), u*.105+Vector((0, 0, z(2.755))), .010, B['titan'], R)   # gunting
        s.bilah = []
        def bilah(r0, r1, c, tebal, G_, turun, m, uj, n=40, k=18, ch0=.55):
            """satu bilah sepanjang +X, ujung menyapu ke belakang; bahan ujung merah"""
            vs = []; prof = [((1-Co(2*pi*i/k))/2, 1 if i < k/2 else -1) for i in range(k)]
            for j in range(n+1):
                u = j/n; x = r0+(r1-r0)*u; w = c*(ch0+(1-ch0)*min(1, u/.10)**.8); sw = 0
                if u > .92: q = (u-.92)/.08; sw = -.55*c*q**1.8; w *= 1-.45*q**1.5
                tw = math.radians(9-9*u); tk = tebal*(1 if u < .97 else .5); zz = turun*(u**2)
                for f, sg in prof: h = sg*tk*2.6*(math.sqrt(f)*.30-f*.13-f*f*.35+f**3*.28-f**4*.10); y = w*(.28-f)+sw; vs.append((x, y*Co(tw), y*S(tw)+h+zz))
            o = mesh(vs, [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(n) for i in range(k)]+[tuple(range(k)), tuple(n*k+i for i in range(k))], m, G_, 60)
            o.data.materials.append(uj); o.data.materials.append(B['kuning'])
            for p in o.data.polygons: x = sum(o.data.vertices[i].co.x for i in p.vertices)/len(p.vertices); u = (x-r0)/(r1-r0); p.material_index = 1 if .90 < u else 0
            return o
        s.kelompok = empty(parent=s.R); s.kelompok.name = 'bilah_utama'
        for k in range(4): E = empty((0, 0, 0), 90*k, 1, s.kelompok); s.bilah.append(bilah(.36, RB, .215, .034, E, -.085, B['bilah'], B['merah']))
        def cakram(r, r0, G_, nama, bil, z=0.0, naik=0.0):
            n, k = 192, 12; V, U = [], []
            for j in range(k+1):
                for i in range(n): a = 2*pi*i/n; q = (r0+(1-r0)*j/k); V.append((r*q*Co(a), r*q*S(a), z+naik*q*q))
            me = bpy.data.meshes.new(nama); f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)]; me.from_pydata(V, [], f); uv = me.uv_layers.new(name='polar'); me.materials.append(cakram_bahan(nama, bil, MERAH, r0))
            for p in me.polygons:
                i = p.index % n
                for l, v in zip(p.loop_indices, p.vertices): uv.data[l].uv = (r0+(1-r0)*(v//n)/k, (i+1)/n if v % n == (i+1) % n else i/n)
                p.use_smooth = True
            o = bpy.data.objects.new(nama, me); bpy.context.scene.collection.objects.link(o); o.parent = G_; o.visible_shadow = False; o.rotation_euler[2] = pi/4; return o
        s.cakram = cakram(RB, .11, s.R, 'cakram_utama', 4, 0, .06)
        s.E = empty((TX, TY, TZ), 0, 1, G); s.E.name = 'rotor_ekor'; Q = s.E; Q.rotation_euler = (-pi/2, 0, 0); s.Er = empty(parent=Q)                        # sumbu putar = +Y badan
        with Kumpul_(s.Er, 'heli_kepala_ekor'): cyl(.045, .05, (0, 0, -.025), B['satin'], s.Er, .008, n=28); ball(.030, (0, 0, .028), B['merah'], s.Er, 3, (1, 1, .7)); [box((.10, .032, .024), (.075*Co(a), .075*S(a), -.012), B['baja'], s.Er, .005, (0, 0, math.degrees(a))) for a in (0, pi/2, pi, 3*pi/2)]
        s.kel_ekor = empty(parent=s.Er)
        for k in range(4): bilah(.10, TR, .085, .016, empty((0, 0, 0), 90*k, 1, s.kel_ekor), 0, B['bilah'], B['merah'], 16, 14, .7)
        s.cakram_ekor = cakram(TR, .14, s.Er, 'cakram_ekor', 4)
        s._bil = [o for k in (s.kelompok, s.kel_ekor) for o in k.children_recursive if o.type == 'MESH']

    # ---------------------------------------------------------------- lampu
    def lampu_(s):
        B, G = s.B, s.G; s.LM = {}
        def nyala(nama, c):
            m = bpy.data.materials.new('heli_lampu_'+nama); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = (*lin(c), 1); b['Emission Color'].default_value = (*lin(c), 1); b['Roughness'].default_value = .15; b['Coat Weight'].default_value = 1; s.LM[nama] = b['Emission Strength']; return m
        m = nyala('merah', '#FF1A12'); h = nyala('hijau', '#12E060'); p = nyala('putih', '#FFFFFF'); k = nyala('suar', '#FF2A1C'); so = nyala('sorot', '#FFF6E4')
        for sg, q in ((1, m), (-1, h)): kapsul((-2.78, sg*.828, 1.90), (-2.86, sg*.828, 1.905), .020, q, G)
        kapsul((-3.935, 0, 1.98), (-3.95, 0, 1.98), .022, p, G); cyl(.036, .012, (-3.80, 0, 2.672), B['satin'], G, .003, n=24); ball(.030, (-3.80, 0, 2.695), k, G, 3, (1, 1, 1.15)); cyl(.045, .015, (.15, 0, .335), B['satin'], G, .003, n=24); ball(.036, (.15, 0, .330), k, G, 3, (1, 1, .8))
        with Kumpul_(G, 'heli_lampu'):                                       # lampu sorot di perut depan + lampu darat di hidung
            for x, y, z, r in ((1.42, -.0, .40, .085), (1.88, .16, .60, .050), (1.88, -.16, .60, .050)):
                E = empty((x, y, z), 0, 1, G); E.rotation_euler = Vector((1, 0, -.38)).to_track_quat('Y', 'Z').to_euler(); ms.bubut([(.0, -.7*r), (.7*r, -.6*r), (r, 0), (r*1.03, .55*r), (r*.93, .56*r), (r*.88, .35*r)], B['abu'], E, 40); ms.bubut([(0, .30*r), (.88*r, .35*r)], so, E, 40)
                if r > .06: cyl(.016, .10, (x, y, z+.03), B['baja'], G, .003, n=16)
        s.LK = []                                                            # cahaya kabin: wajah penumpang tetap terbaca di balik kaca
        for x, e in ((-.05, 1.0), (1.05, .7)):
            l = bpy.data.lights.new('heli_kabin', 'AREA'); l.shape = 'RECTANGLE'; l.size = .5*SK; l.size_y = 1.1*SK; l.energy = 0; l['bobot'] = e; l.color = lin('#FFF1DE'); o = bpy.data.objects.new('heli_kabin_lampu', l); bpy.context.scene.collection.objects.link(o); o.parent = G; o.location = (x, 0, 2.06); o.rotation_euler = (0, math.radians(0 if x < 0 else 18), 0); o.visible_camera = o.visible_glossy = False; s.LK.append(l)
        l = bpy.data.lights.new('heli_sorot', 'SPOT'); l.energy = 0; l.spot_size = math.radians(34); l.spot_blend = .6; l.shadow_soft_size = .08; l.color = lin('#FFF3DC'); s.sorot = bpy.data.objects.new('heli_sorot', l); bpy.context.scene.collection.objects.link(s.sorot); s.sorot.parent = G; s.sorot.location = (1.50, 0, .36); s.sorot.rotation_euler = Vector((1, 0, -.55)).to_track_quat('-Z', 'Y').to_euler()

    # ---------------------------------------------------------------- pilot
    def pilot(s):
        """sosok sederhana: helm putih berkaca gelap, kemeja putih, tanda pangkat, headset"""
        B, G = s.B, s.G; x, y, z0 = s.kursi['pilot']; b = ms.bahan; km = b('heli_kemeja', '#EEF1F5', .7); cl_ = b('heli_celana', '#1B2233', .8); kl = b('heli_kulitp', '#D9A27C', .5); vs = b('heli_visor', '#0A0D12', .06, 0, 1); P = lambda a, c, d: (x+a, y+c, z0+d); t = s.top
        with Kumpul_(G, 'heli_pilot'):
            for sg in (1, -1):
                kapsul(P(-.03, sg*.085, t+.075), P(.30, sg*.10, t+.085), .078, cl_, G, .062); kapsul(P(.30, sg*.10, t+.085), P(.38, sg*.08+.04, .11), .060, cl_, G, .048); kapsul(P(.38, sg*.08+.04, .050), P(.50, sg*.08+.04, .050), .045, B['hitam'], G, .040)
                kapsul(P(-.05, sg*.185, t+.52), P(.10, sg*.25, t+.32), .062, km, G, .050); kapsul(P(.10, sg*.25, t+.32), P(.36, sg*(.06 if sg > 0 else .12)-.0, t+.26), .044, kl, G, .036); ball(.045, P(.385, sg*(.05 if sg > 0 else .12), t+.26), kl, G, 3); box((.09, .05, .012), P(-.05, sg*.165, t+.575), B['hitam'], G, .004); [box((.010, .046, .004), P(-.075+.02*i, sg*.165, t+.587), B['emas'], G, 0) for i in range(3)]
            hull([P(a*q*Co(u)-.03, w*q*S(u), h) for h, a, w, q in ((t+.03, .13, .16, 1), (t+.30, .125, .165, 1), (t+.48, .11, .19, 1), (t+.57, .07, .11, 1)) for u in (pi*i/12 for i in range(24))], km, G, .03, 80); hull([P(.10-.0*h, w, t+h) for h, w in ((.54, .025), (.54, -.025), (.25, .032), (.25, -.032), (.20, 0))]+[P(.085, 0, t+.4)], B['hitam'], G, .006)
            kapsul(P(-.02, 0, t+.55), P(0, 0, t+.66), .058, kl, G); hz = t+.80; ball(.165, P(.02, 0, hz-.01), kl, G, 4, (1, .93, 1.04)); ball(.200, P(-.005, 0, hz+.025), B['putih'], G, 4, (1.04, .98, 1.0))
            V = [];                                                                        # visor: potongan bola lebih besar di depan muka
            for j in range(13):
                for i in range(33): a = math.radians(-78+156*i/32); e = math.radians(-24+58*j/12); V.append(P(-.005+.214*1.04*Co(a)*Co(e), .214*.98*S(a)*Co(e), hz+.025+.214*S(e)))
            mesh(V, [(j*33+i, j*33+i+1, (j+1)*33+i+1, (j+1)*33+i) for j in range(12) for i in range(32)], vs, G, 180); [cyl(.050, .030, P(-.01, sg*.190-(.0 if sg > 0 else .0), hz-.02), B['abu'], G, .010, (-90*sg, 0, 0), 24) for sg in (1, -1)]
            selang(catmull([P(.0, .21, hz-.06), P(.12, .20, hz-.13), P(.19, .10, hz-.145), P(.20, .03, hz-.14)], 5), [.007]*16, B['hitam'], G, 2); ball(.018, P(.20, .03, hz-.14), B['hitam'], G, 2); box((.10, .055, .02), P(.02, 0, hz+.215), B['merah'], G, .008)

    # ---------------------------------------------------------------- kendali
    def letak(s, loc, arah=0, angguk=0, miring=0):
        s.G.location = loc; s.G.rotation_euler = (math.radians(miring), math.radians(-angguk), math.radians(arah)); return s
    def baling(s, t=0, putar=1, sudut=None):
        """putar 0..1. Sudut bawaan 1,7 putaran per detik pada 30 fps supaya bayang bilah di cakram mengalir, tidak terlihat mundur"""
        a = sudut if sudut is not None else (20+612*t if putar > 0 else 20); s.R.rotation_euler[2] = math.radians(a); s.Er.rotation_euler[2] = math.radians(a*2.7); ck = putar > .5; k = max(0, min(1, (putar-.5)/.5))
        for o in s._bil: o.hide_render = o.hide_viewport = ck
        for o in (s.cakram, s.cakram_ekor): o.hide_render = o.hide_viewport = not ck; o.data.materials[0].node_tree.nodes['kuat'].inputs[1].default_value = 1.8-.8*k
        return s
    def pintu(s, u, sisi='kiri'):
        """keluar 9 cm dulu, lalu meluncur ke belakang sejauh bukaan"""
        sg = 1 if sisi == 'kiri' else -1; D = s.pintu_kiri if sg > 0 else s.pintu_kanan; h = lambda q: (lambda v: v*v*(3-2*v))(max(0, min(1, q))); D.location = (-(XB-XC-.01)*h((u-.10)/.90), sg*.085*h(u/.22), 0); s._buka[sisi] = u; return s
    def lampu(s, t=0, nyala=1, sorot=0, kabin=1):
        f = t % 1.0; kd = 1 if f < .10 or .20 < f < .30 else .04; s.LM['merah'].default_value = s.LM['hijau'].default_value = 5*nyala; s.LM['putih'].default_value = 4*nyala; s.LM['suar'].default_value = 12*nyala*kd+.15; s.LM['sorot'].default_value = .35+22*sorot; s.sorot.data.energy = 5200*sorot; s.sorot.hide_render = sorot <= 0; [setattr(l, 'energy', 95*l['bobot']*kabin) for l in s.LK]; [setattr(o, 'hide_render', kabin <= 0) for o in s.G.children if o.name.startswith('heli_kabin_lampu')]; return s
    def dunia(s, p): bpy.context.view_layer.update(); return s.G.matrix_world@Vector(p)
    def titik(s, nama, sisi='kiri'):
        sg = 1 if sisi == 'kiri' else -1; x = (XB+XC)/2; return s.dunia(dict(ambang=(x, sg*.52, LANTAI), pijakan=(x, sg*1.02, .262), tanah=(x, sg*1.55, 0), jauh=(x+.25, sg*2.6, 0))[nama])
    def arah_keluar(s, sisi='kiri'): return math.degrees(s.G.rotation_euler[2])+(180 if sisi == 'kiri' else 0)
    def duduk(s, W, kursi, skala=TOKOH, **k):
        """tokoh menjadi penumpang: ikut bergerak bersama helikopter"""
        x, y, z = s.kursi[kursi]; q = skala/SK; W.G.parent = s.G; W.G.matrix_parent_inverse = Matrix(); W.G.scale = (q,)*3; W.G.location = (x+(.035 if kursi.startswith('bos') else -.02), y, z+.002); W.G.rotation_euler = (0, 0, pi/2); W.pose(**{**DUDUK, **k}); bpy.context.view_layer.update(); return W
    def turunkan(s, W, tempat='tanah', sisi='kiri', arah=None, skala=TOKOH, **k):
        p = s.titik(tempat, sisi) if isinstance(tempat, str) else Vector(tempat); W.G.parent = None; W.G.scale = (skala,)*3; W.G.location = p; W.G.rotation_euler = (0, 0, math.radians(s.arah_keluar(sisi) if arah is None else arah)); k and W.pose(**k); bpy.context.view_layer.update(); return W
    def periksa(s, W, rinci=False):
        """jarak terdekat tokoh ke kulit kabin (negatif = tembus), satuan dunia; pintu dianggap tertutup"""
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); inv = s.G.matrix_world.inverted(); r = []
        for o in W.G.children_recursive:
            if o.type not in ('MESH', 'CURVE') or o.hide_render: continue
            e = o.evaluated_get(dg); me = e.to_mesh(); M = inv@o.matrix_world; P = A_([(M@v.co)[:] for v in me.vertices]).reshape(-1, 3); e.to_mesh_clear()
            if not len(P): continue
            lt = float(P[:, 2].min()-LANTAI)*SK; f = badan_(P); g = np.stack([badan_(P+.003*d)-badan_(P-.003*d) for d in np.eye(3)], -1)/.006; f = -f/np.maximum(np.linalg.norm(g, axis=1), .3)*SK-np.where(P[:, 2] > LANTAI+.06, .08, 0); i = int(np.argmin(f)); r.append((float(f[i]), lt, tuple(np.round(P[i], 2)), o.name))
        q = min(r); at = [a for a in r if a[2][2] > LANTAI+.2]; return dict(dinding=round(q[0], 3), badan_atas=round(min(at)[0], 3) if at else None, lantai=round(min(a[1] for a in r), 3), di=q[2]) if rinci else min(q[0], min(a[1] for a in r))

# ------------------------------------------------------------------ gambar uji
def langit_terang(suas='siang'):
    import hd; hd.langit_hd('siang')
def studio(suas='siang', tanah=True):
    """langit biru, matahari tegas, pantulan langit; lantai beton"""
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; t = w.node_tree; L = t.links.new; N = lambda q: t.nodes.new('ShaderNode'+q); bg = t.nodes['Background']; g = N('TexCoord'); x = N('SeparateXYZ'); L(g.outputs['Generated'], x.inputs[0]); r = N('ValToRGB'); L(x.outputs[2], r.inputs[0]); e = r.color_ramp
    for i, (p, c) in enumerate(((0, '#8B8F92'), (.495, '#A9B4BA'), (.505, '#CFE4F2'), (.60, '#7DB6E4'), (.80, '#2F78C8'), (1, '#1B57A6'))): q = e.elements[i] if i < 2 else e.elements.new(p); q.position = p; q.color = (*lin(c), 1)
    mr = N('MapRange'); L(x.outputs[2], mr.inputs[0]); [setattr(mr.inputs[i], 'default_value', v) for i, v in ((1, -1), (2, 1), (3, 0), (4, 1))]; L(mr.outputs[0], r.inputs[0])
    dv = N('Math'); dv.operation = 'MAXIMUM'; dv.inputs[1].default_value = 0; L(x.outputs[2], dv.inputs[0]); ad = N('Math'); ad.operation = 'ADD'; ad.inputs[1].default_value = .22; L(dv.outputs[0], ad.inputs[0]); cb = N('CombineXYZ'); [L(ad.outputs[0], cb.inputs[i]) for i in range(3)]; vd = N('VectorMath'); vd.operation = 'DIVIDE'; L(g.outputs['Generated'], vd.inputs[0]); L(cb.outputs[0], vd.inputs[1])
    no = N('TexNoise'); no.inputs['Scale'].default_value = 1.7; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .52; no.inputs['Distortion'].default_value = .3; L(vd.outputs[0], no.inputs['Vector']); cr = N('ValToRGB'); L(no.outputs[0], cr.inputs[0]); cr.color_ramp.elements[0].position = .50; cr.color_ramp.elements[1].position = .72; a = N('MapRange'); L(x.outputs[2], a.inputs[0]); [setattr(a.inputs[i], 'default_value', v) for i, v in ((1, .0), (2, .10), (3, 0), (4, .9))]; mu = N('Math'); mu.operation = 'MULTIPLY'; L(cr.outputs[0], mu.inputs[0]); L(a.outputs[0], mu.inputs[1])
    mx = N('Mix'); mx.data_type = 'RGBA'; L(mu.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (1, 1, 1, 1); L(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .85
    l = bpy.data.lights.new('surya', 'SUN'); l.energy = 4.6; l.angle = math.radians(.7); l.color = lin('#FFF3E0'); o = bpy.data.objects.new('surya', l); s.collection.objects.link(o); o.rotation_euler = Vector((.55, -.62, .72)).to_track_quat('Z', 'Y').to_euler()
    if tanah: mesh([(x, y, 0) for x, y in ((-300, -300), (300, -300), (300, 300), (-300, 300))], [(0, 1, 2, 3)], mat('#A9ABAC', .85))
def kamera(dari, ke, lensa=50, tegak=True):
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); c.lens = lensa; c.sensor_fit = 'VERTICAL' if tegak else 'HORIZONTAL'; c.sensor_height = c.sensor_width = 36; c.clip_end = 2000; c.clip_start = .05; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o; o.location = dari; o.rotation_euler = (Vector(ke)-Vector(dari)).to_track_quat('-Z', 'Y').to_euler(); return o
def jepret(path, w, h, spp, exposure=0):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 7; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 24; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 5
    s.render.use_persistent_data = False; v = s.view_settings; v.view_transform = 'Khronos PBR Neutral'; v.look = 'None'; v.exposure = exposure; v.use_curve_mapping = True; k = v.curve_mapping.curves[3]
    if len(k.points) < 4: [k.points.new(*p) for p in ((.06, .045), (.25, .235), (.62, .645))]; v.curve_mapping.update()
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.render.image_settings.file_format = 'PNG'; s.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)
KAM = dict(depan=((17, 15, 4.2), (-.6, 0, 2.9), 34), samping=((-.6, 27, 3.4), (-.6, 0, 2.9), 34), belakang=((-19, 14, 6), (-1.2, 0, 2.9), 34), atas=((9, 9, 24), (-.6, 0, 1.5), 34), kabin=((3.4, 7.0, 3.6), (.2, 0, 2.7), 40), hidung=((9, 3.2, 3.0), (2.0, 0, 2.4), 40), kepala=((3.2, 4.6, 7.0), (0, 0, 5.5), 50), ekor=((-10, 5, 4.6), (-6.6, 0, 4.2), 45))
if __name__ == '__main__':
    import time; d, w, spp = sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 640, int(sys.argv[4]) if len(sys.argv) > 4 else 24; os.makedirs(d, exist_ok=True); t0 = time.time(); reset(); studio(); H = Helikopter(); print(f'bangun {time.time()-t0:.1f} dtk, titik {sum(len(o.data.vertices) for o in bpy.data.objects if o.type == "MESH")}', flush=True)
    for nm in sys.argv[2].split(','): t0 = time.time(); a, b, f = KAM[nm]; kamera(a, b, f, False); jepret(f'{d}/{nm}.png', w, round(w*.68), spp); print(nm, f'{time.time()-t0:.1f} dtk', flush=True)
