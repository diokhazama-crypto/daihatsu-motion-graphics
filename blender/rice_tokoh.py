"""Tokoh dan benda untuk video "Rice Cooker": Dio di rumah (kaus + sarung), istri Dio, kakek, bapak, Pak RT, sopir, anak, dan rice cooker.
Semua fiksi. Memakai kerangka Figur/Emak, jadi Dio dan tokoh lama tidak berubah.
python rice_tokoh.py <folder> <lembar1,lembar2,...> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tempfile, numpy as np, dio, tokoh, spv, juragan, emak, figuran, spv_kambing
from dio import *; from figuran import Figur, kerah, pinggang, telinga, g1_, lembar_, kp_pol, kp_kcb, kp_ob, BD_POL, BD_KCB, BD_OB
from emak import Emak, KOSONG; from juragan import sandal_
K = 1.5

# ---------------------------------------------------------------- pose lebih cepat: benda lama dihapus sekaligus
if not hasattr(tokoh.Tokoh, '_cepat'):
    _pose = tokoh.Tokoh.pose
    def pose_cepat(s, *a, **k):
        L = [o for o in s.sementara]; D = {o.data for o in L if o.data}; bpy.data.batch_remove(L); bpy.data.batch_remove([d for d in D if d.users == 0]); s.sementara = []; return _pose(s, *a, **k)
    tokoh.Tokoh.pose = pose_cepat; tokoh.Tokoh._cepat = True
_konteks = spv_kambing.konteks
spv_kambing.konteks = lambda T: T.jadi() if isinstance(T, (Figur, Emak, juragan.Spv)) else _konteks(T)

# ---------------------------------------------------------------- kain
def kain_gambar(nama, buat, rough=.8):
    """bahan kain bergambar memakai UV"""
    k = ('kaing', nama)
    if k in lib_m: return lib_m[k]
    p = os.path.join(tempfile.gettempdir(), f'rice_{nama}_{os.getpid()}.png'); buat().save(p)
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p); t.links.new(i.outputs[0], b.inputs['Base Color']); lib_m[k] = m; return m
import lib; lib_m = lib._m
def kotak_sarung(dasar='#A83A3C', a='#F0DFC0', b='#22456E', c='#D98A3A'):
    from PIL import Image
    N = 256; h = lambda q: np.array([int(q.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)], float); I = np.zeros((N, N, 3))+h(dasar); x = np.arange(N)
    g = lambda c0, w: ((np.abs((x-c0+N/2) % N-N/2) < w)*1.)
    for c0, w, col, al in ((64, 34, b, .55), (64, 5, a, .75), (30, 3, a, .6), (98, 3, a, .6), (190, 4, a, .8), (204, 4, c, .8), (176, 4, c, .8)):
        for M in (g(c0, w)[None, :, None], g(c0, w)[:, None, None]): I = I*(1-M*al)+h(col)*M*al
    return Image.fromarray(I.clip(0, 255).astype('u1'))
def kain_motif(col, motif):
    """kain bermotif emak (bunga, titik, batik) untuk kemeja"""
    m = dio.kain.__wrapped__(col) if hasattr(dio.kain, '__wrapped__') else KAIN(col)
    if 'motif' not in m:
        m['motif'] = 1; t = m.node_tree; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(emak._gambar(motif[0], col, *motif[1:])); i.projection = 'BOX'; i.projection_blend = .25; c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (2.4,)*3
        t.links.new(c.outputs['Object'], p.inputs[0]); t.links.new(p.outputs[0], i.inputs[0]); t.links.new(i.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color'])
    return m
KAIN = dio.kain

# ---------------------------------------------------------------- sarung: tabung kain yang mengikuti kedua kaki, juga saat duduk
class Sarung:
    N, M = 112, 44
    def __init__(s, T, m, sampai=.90, lebar=1): s.T, s.o, s.m, s.sampai, s.lebar = T, None, m, sampai, lebar
    def pasang(s):
        T = s.T; N, M = s.N, s.M; kaki = []
        for o in T.sementara:
            if o.parent == T.akar and o.type == 'CURVE' and o.data and len(o.data.splines[0].points) == 60: kaki.append(np.array([p.co[:3] for p in o.data.splines[0].points]))
        A, B = kaki[0], kaki[1]
        if A[0][0] < B[0][0]: A, B = B, A
        Mt = np.array(Matrix.Translation(T.badan.location) @ T.badan.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*T.badan.scale, 1))); a = 2*np.pi*np.arange(N)/N; ca, sa = np.cos(a), np.sin(a); V = np.zeros((M+1, N, 3)); smo = lambda x, p, q: (lambda u: u*u*(3-2*u))(np.clip((x-p)/(q-p), 0, 1))
        X = Mt[:3, 0]/np.linalg.norm(Mt[:3, 0])
        for j in range(M+1):
            u = j/M; zz = .66-.16*min(1, u*3.2); P = np.stack([.250*sa*(1+.03*u), -.190*ca*(1+.04*u)-.004, np.full(N, zz)], -1)@Mt[:3, :3].T+Mt[:3, 3]      # pinggang
            q = max(0, (u-.12)/.88)*s.sampai*59; i0 = min(57, int(q)); f = q-i0; pa = A[i0]*(1-f)+A[i0+1]*f; pb = B[i0]*(1-f)+B[i0+1]*f; i1, i2 = max(0, i0-5), min(59, i0+6); Tg = (A[i2]-A[i1])+(B[i2]-B[i1]); Tg /= np.linalg.norm(Tg)
            R = X-Tg*X.dot(Tg); R /= np.linalg.norm(R); Nn = np.cross(Tg, R); d = sa[:, None]*R+ca[:, None]*Nn
            sp = (d@(pa-pb)); w = smo(sp, -.16, .16)[:, None]; c = pb*(1-w)+pa*w; r = .150+.026*u; lip = (.010*np.sin(a*7+.8*np.sin(a*2))+.005*np.sin(a*13+1))*smo(u, .15, 1); r1 = (r+lip)*s.lebar
            Q = c+sa[:, None]*R*r1[:, None]+ca[:, None]*Nn*(r1*1.12)[:, None]; t = smo(u, .10, .42); V[j] = P*(1-t)+Q*t
        lp = np.exp(-(((a+np.pi) % (2*np.pi)-np.pi)/.5)**2); V[:, :, :] += 0                                        # tumpukan lipatan di depan
        V[:, :, 1] -= (lp[None]*.020*(1-np.linspace(0, 1, M+1)[:, None]*.4))
        V[:, :, 2] = np.maximum(V[:, :, 2], .035)
        if s.o is None or s.o.name not in bpy.data.objects:
            me = bpy.data.meshes.new('sarung'); W = np.concatenate([V, V[:, :1]], 1); n = N+1; F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(M) for i in range(N)]; me.from_pydata(W.reshape(-1, 3).tolist(), [], F); uv = me.uv_layers.new(); L = np.array(F).ravel(); uv.data.foreach_set('uv', np.stack([(L % n)/N*7, (L//n)/M*5], -1).ravel()); me.polygons.foreach_set('use_smooth', [True]*len(F)); s.o = link('sarung', me, s.m, T.akar); gl = selang([Vector(v) for v in V[0]], [.030]*N, s.m2(), T.akar, 5); gl.data.splines[0].use_cyclic_u = True; s.g = gl
        else:
            W = np.concatenate([V, V[:, :1]], 1).astype('f4'); s.o.data.vertices.foreach_set('co', W.ravel()); s.o.data.update()
        co = np.ones((N, 4), 'f4'); co[:, :3] = V[0]; s.g.data.splines[0].points.foreach_set('co', co.ravel()); s.g.data.update_tag()
    def m2(s): return mat('#8E2F34', .8)

# ---------------------------------------------------------------- bagian baju
def baju_kaus(col, tulisan=None):
    def f(s):
        """kaus polos berleher bulat"""
        B = s.badan; bj = KAIN(col); cyl(.080, .20, (0, .004, 1.18), s.k, B, 0, n=40); n = 72; tz = lambda a: 1.165+.030*((1-Co(a))/2)**.7; V = [s.torso(2*pi*i/n, tz(2*pi*i/n)+(1.215-tz(2*pi*i/n))*j/5, .0035) for j in range(6) for i in range(n)]
        mesh(V, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(5) for i in range(n)], s.k, B, 180); q = selang([s.torso(2*pi*i/n, tz(2*pi*i/n), .004) for i in range(n)], [.0100]*n, KAIN(col, .8), B, 4); q.data.splines[0].use_cyclic_u = True
        if tulisan: s.tulis(tulisan, .062, 0, .92, mat('#4C6A94', .7), .004)
    return f
def baju_kemeja(col, celana, motif=None, krh=None, sabuk='#17110D', saku_=True):
    def f(s):
        """kemeja berkerah dengan kancing dan saku"""
        B = s.badan; bj = kain_motif(col, motif) if motif else KAIN(col); kerah(s, krh or col); s.patch(lambda z: (-.085, .085), .612, 1.12, bj, .005, 4)
        for z in (.68, .77, .86, .95, 1.04): ball(.0110, s.torso(0, z, .008), mat('#FDF6DC', .3, 0, .4), B, 3, (1, .5, 1))
        if saku_: lembar_(s, .38, .95, .885, .985, bj, .009); lembar_(s, .38, .95, .972, .985, KAIN(col, .8), .012)
        pinggang(s, celana, sabuk)
    return f
def peci(s, kp, col='#17181F', lis=None, e0=30, t=.165):
    """peci: dinding tegak mengikuti kepala"""
    H = s.kpl; N = 96; V = []; m = mat(col, .85)
    def dasar(az): p = kp(az, e0+3*Co(math.radians(az)), .055); return p
    for u, g in ((0, 1), (.02, 1.01), (.9, .97), (1, .94), (1.02, .80), (1.02, .001)):
        for i in range(N): p = dasar(360*i/N); q = Vector((p.x*g, p.y*g, p.z*(1-u)+(.43*S(math.radians(e0))+.05+t)*u+(.0 if u < 1 else 0))); V.append(q)
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(5) for i in range(N)], m, H, 50, 1e-5)
    if lis: P = [dasar(360*i/N)*1.012+Vector((0, 0, .022)) for i in range(N)]; o = selang(P, [.011]*N, mat(lis, .5, .3), H, 4); o.data.splines[0].use_cyclic_u = True
def sepatu_biasa(s, E): spv.sepatu_(s, E)
def polos(col):                                                                  # warna yang sama untuk celana -> kulit (kaki telanjang)
    return lambda c, *a, **k: tokoh.kulit(col) if c == '#F1C3A1' else KAIN(c, *a, **k)

# ---------------------------------------------------------------- Dio di rumah
KS = '#F2EEE2'
class DioRumah(Figur):
    GY = dict(tokoh.GAYA['dio'], baju=KS, celana='#F1C3A1', jahit=KS, lis=KS, nama='DIO')
    ganti = dict(baju=baju_kaus(KS), sepatu=sandal_, jam=figuran.sarung_, kain=polos('#F1C3A0'), jahit=KOSONG)
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, sampai=.90):
        super().__init__(loc, rot, skala); s.srg = Sarung(s, kain_gambar('sarung', kotak_sarung), sampai); s.nasi_ = None
    def pose(s, **k): super().pose(**k); s.srg.pasang(); return s
    def nasi(s):
        """sebutir nasi di pipi"""
        p = dio.bentuk_kepala(-33, -19, .012); q = dio.bentuk_kepala(-33, -19, .10); d = (q-p).normalized(); G = empty(p, parent=s.kpl); G.rotation_mode = 'QUATERNION'; G.rotation_quaternion = d.to_track_quat('Z', 'Y'); ball(.030, (0, 0, .004), mat('#FFFDF2', .25, 0, .6, .25), G, 4, (.62, 1.35, .55)).rotation_euler[2] = .6; return G

# ---------------------------------------------------------------- perempuan
emak.GY['istri'] = dict(emak.G_, kulit='#F0BE98', baju='#7C8FC9', motif=('bunga', '#EEF1FF', '#F7D27A', '#5E70AE'), lis='#5E70AE', kepala='bergo', jilbab='#E9A9B8', manset='#5E70AE', lengan='panjang', uj=.93, bibir='#CF6470', sayu='#D79B86', panjang=.965, nama='ISTRI')
emak.GY['ibu'] = dict(emak.GY['pashmina'], baju='#1F7F79', motif=('batik', '#F3D79A', '#0F4F4B', '#C96F3A'), jilbab='#F2C879', bibir='#B84050', sayu='#C08A5A')
emak.GY['nenek'] = dict(emak.GY['bergo'], kulit='#DDA880', baju='#8A5AA8', motif=('titik', '#F3E7FF', '#F3E7FF', '#F3E7FF'), jilbab='#F4EFE6', manset='#6C4289', lis='#6C4289', bibir='#B5616A', sayu='#B98A78')
emak.GY['gadis'] = dict(emak.GY['istri'], baju='#E8734A', motif=('bunga', '#FFE9C9', '#FFFFFF', '#B5432A'), jilbab='#3E8E8A', manset='#B5432A', lis='#B5432A')

# ---------------------------------------------------------------- laki-laki lain
def kepala_kakek(s):
    juragan.kepala_jrg(s); peci(s, dio.bentuk_kepala, '#17181F', '#C9A24A', 26)
class Kakek(juragan.Spv):
    """kakek berpeci, kemeja batik, celana kain; rambut dan kumis putih"""
    kumis = False; perut = .05
    GK = dict(juragan.JURAGAN, baju='#8A4B2A', celana='#2E2A2C', jahit='#241F20', lis='#5A2C14', nama='KAKEK', lengan='pendek')
    import contextlib as _c
    @staticmethod
    @_c.contextmanager
    def jadi():
        mt = ('batik', '#F2D9A0', '#4A2110', '#D08A3A'); g_ = Kakek.GK
        with juragan.jadi_juragan():
            lama = {k: getattr(dio, k) for k in ('baju', 'kepala_dio', 'kain', 'sepatu')}; g = tokoh.GAYA['dio']; dio.baju = baju_kemeja(g_['baju'], g_['celana'], mt); dio.kepala_dio = kepala_kakek; dio.kain = lambda c, *a, **k: kain_motif(c, mt) if c == g_['baju'] else KAIN(c, *a, **k); dio.sepatu = sandal_; tokoh.GAYA['dio'] = g_
            try: yield
            finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1): super().__init__(loc, rot, skala*.94/spv.TINGGI)
    def wajah(s, mulut='senyum', **k):
        super().wajah(mulut=mulut, **k); n = len(s.sementara); spv.kumis_(s); ub = mat('#E4E1DB', .75)
        for o in s.sementara[n:]: o.data.materials.clear(); o.data.materials.append(ub)

def kepala_rt(s):
    telinga(s, kp_pol, '#9E6846'); spv.rambut_(s, [(0, 38), (40, 34), (56, 8), (64, 0), (72, -6), (79, -6), (86, 3), (94, 3), (103, -14), (114, -27), (130, -32), (180, -34)], kp_pol, False, '#2A2624', (.55, 0, .05), .018); peci(s, kp_pol, '#17181F', None, 28)
class PakRT(Figur):
    GY = dict(figuran.G_POL, baju='#D8CDB0', celana='#4A4238', jahit='#3A342C', lis='#B9AB86', nama='PAK RT'); TINGGI = 1.02; lepas_pinggul = True; perut = .05
    ganti = dict(bentuk_kepala=kp_pol, BADAN=BD_POL, lipatan=spv.lipatan_, baju=baju_kemeja('#D8CDB0', '#4A4238'), kepala_dio=kepala_rt, alis=figuran.alis_pol, sepatu=sandal_, jam=figuran.sarung_)
    def wajah(s, **k): super().wajah(**k); spv.kumis_(s)
class Bapak(figuran.Kacab):
    """kepala keluarga pembeli: kemeja batik biru"""
    MT = ('batik', '#BFD6F2', '#0F2650', '#E0B45A'); GY = dict(figuran.G_KCB, baju='#2B568F', celana='#2A2D36', jahit='#22252C', lis='#1C3A66', lengan='pendek', uj=.50, rambut='#2A2624', nama='BAPAK'); TINGGI = 1.0
    ganti = dict(figuran.Kacab.ganti, baju=baju_kemeja('#2B568F', '#2A2D36', MT), kain=lambda c, *a, **k: kain_motif(c, Bapak.MT) if c == '#2B568F' else KAIN(c, *a, **k), kepala_dio=lambda s: kepala_bapak(s))
def kepala_bapak(s):
    telinga(s, kp_kcb, '#C48A68'); spv.rambut_(s, [(0, 40), (20, 44), (40, 38), (52, 24), (60, 8), (71, -8), (79, -9), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)], kp_kcb, False, '#1C1816', (.42, .05, .20), .045)
class Sopir(figuran.OB):
    """sopir pengiriman: jaket oranye, topi biru terbalik, handuk kecil"""
    J = '#D9692B'; GY = dict(figuran.G_OB, baju=J, celana='#343A46', jahit='#2A303A', lis='#8E3E12', lengan='panjang', uj=.90, manset='#8E3E12', nama='SOPIR')
    def _topi(s):
        kk = figuran.kain; figuran.kain = lambda c, *a, **k: KAIN({'#F3C623': '#27508F', '#2FA59B': '#1B3866'}.get(c, c), *a, **k)
        try: figuran.kepala_ob(s)
        finally: figuran.kain = kk
    ganti = dict(figuran.OB.ganti, baju=baju_kemeja(J, '#343A46', None, '#8E3E12'), kepala_dio=_topi, sepatu=spv.sepatu_)
def kepala_anak(s): telinga(s, kp_ob, '#B57A55', 1.1); spv.rambut_(s, [(0, 30), (20, 27), (36, 25), (50, 18), (60, 4), (71, -8), (78, -9), (86, 3), (94, 3), (103, -14), (114, -28), (130, -34), (180, -36)], kp_ob, False, '#17120F', (.5, 0, .1), .045)
class Anak(figuran.OB):
    B_ = '#F2C53A'; GY = dict(figuran.G_OB, kulit='#E3AC80', baju=B_, celana='#2E5E9E', jahit='#244A7E', lis='#D9682B', nama='ANAK'); TINGGI = .62
    ganti = dict(figuran.OB.ganti, baju=lambda s: (baju_kaus(Anak.B_)(s), pinggang(s, '#2E5E9E', None)), kepala_dio=kepala_anak, sepatu=sandal_)
    def __init__(s, *a, **k): super().__init__(*a, **k); s.kpl.scale = (.92,)*3

# ---------------------------------------------------------------- rice cooker
class RiceCooker:
    """rice cooker tanpa merek; titik (0,0,0) = tengah alas. lampu 'hangat' menyala bila nyala > 0"""
    def __init__(s, loc=(0, 0, 0), rot=0, sk=1, parent=None, nyala=1, kabel=False):
        s.G = G = empty(loc, rot, sk, parent); pt, mr, ab = mat('#F6F1E8', .22, 0, .8), mat('#D98C94', .3, 0, .6), mat('#9AA2AC', .3, .7); N = 72
        def put(R, m, sm=50): return mesh([Vector((r*Co(2*pi*i/N)*1.04, r*S(2*pi*i/N), z)) for r, z in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], m, G, sm, 1e-5)
        put([(.0, .012), (.150, .012), (.156, .0), (.166, .0), (.170, .02)], mat('#4B4F57', .5)); put([(.168, .018), (.186, .05), (.196, .12), (.196, .20), (.190, .232)], pt, 180); put([(.1905, .228), (.200, .234), (.200, .246), (.1905, .252)], ab); put([(.190, .250), (.188, .270), (.165, .305), (.12, .325), (.06, .333), (.0, .334)], pt, 180)
        for i in range(9):                                                        # bunga kecil di badan samping
            a = math.radians((40+35*(i//3))*(1 if i % 2 else -1)-90); z = .09+.05*(i % 3); p = Vector((.196*1.04*Co(a), .196*S(a), z))
            if abs(Co(a)) > .55:
                for q in range(5): t = 2*pi*q/5; ball(.0085, p+Vector((-S(a)*Co(t)*.011, Co(a)*Co(t)*.011, S(t)*.011)), mr, G, 2, (1, 1, 1))
                ball(.006, p*1.012, mat('#F2C04A', .4), G, 2)
        q = [(.080*Co(t), .062*S(t)) for t in (2*pi*i/32 for i in range(32))]; hull([(x, -.196+.020*(x/.1)**2-d, .112+z) for x, z in q for d in (-.01, .012)], mat('#E7DED0', .3, 0, .5), G, .004)          # panel depan
        s.lp = bpy.data.materials.new('lampu_rc'); s.lp.use_nodes = True; b = s.lp.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = (*lin('#FF8A1E'), 1); b['Emission Color'].default_value = (*lin('#FF9A2E'), 1); s.b = b; s.terang(nyala)
        o = ball(.0165, (.024, -.2125, .128), s.lp, G, 3, (1.25, .5, 1.25)); ball(.011, (-.026, -.2115, .128), mat('#8A3A30', .3), G, 3, (1, .5, 1)); box((.050, .014, .020), (0, -.211, .078), mat('#C9565F', .35, 0, .4), G, .004)
        cyl(.026, .012, (.05, .06, .325), ab, G, .004, n=24); cyl(.010, .008, (.05, .06, .336), mat('#30343A', .6), G, 0, n=16); box((.060, .020, .030), (0, -.186, .238), mr, G, .006)
        P = catmull([Vector(p) for p in ((-.206, 0, .20), (-.228, .0, .27), (-.16, 0, .368), (0, 0, .392), (.16, 0, .368), (.228, 0, .27), (.206, 0, .20))], 8); selang(P, [.0125]*len(P), mr, G, 5)
        s.L = bpy.data.lights.new('hangat', 'POINT'); s.L.color = lin('#FF9A3C'); s.L.shadow_soft_size = .10; s.Lo = bpy.data.objects.new('hangat', s.L); bpy.context.scene.collection.objects.link(s.Lo); s.Lo.parent = G; s.Lo.location = (0, -.34, .30); s.L.energy = 0
    def terang(s, k, e=None): s.b['Emission Strength'].default_value = 6*k; s.__dict__.get('L') and e is not None and setattr(s.L, 'energy', e)

PELUK = dict(ki=(-.165, -.40, .83), ka=(.165, -.40, .83), siku_ki=(-1, .15, -.35), siku_ka=(1, .15, -.35), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, .2, 1), jempol_ka=(0, .2, 1))
RC_PELUK = (0, -.335, .70)                                                       # letak rice cooker di badan saat dipeluk

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else .5; spp = int(A[3]) if len(A) > 3 else 12; os.makedirs(A[0], exist_ok=True); import time
    for n in A[1].split(','):
        t = time.time(); reset(); lib_m.clear(); stage('#C9D3DE', power=1.6, fill=.6)
        if n == 'keluarga':
            for i, C in enumerate((Kakek, Bapak, PakRT, Sopir, Anak)): C(((i-2)*.95, 0, 0), 0, 1).pose(mata='buka')
        elif n == 'emak': [Emak(g, ((i-1.5)*1.0, 0, 0), 0, 1).pose() for i, g in enumerate(('istri', 'ibu', 'nenek', 'gadis'))]
        else:
            D = DioRumah((-1.4, 0, 0), 0, 1); D.pose(); D.nasi(); D = DioRumah((-.45, 0, 0), 25, 1); D.pose(**PELUK); RiceCooker(RC_PELUK, 0, 1, D.badan); D = DioRumah((.55, 0, 0), 0, 1); q = dict(kaki_ki=(-.15, -.36, 0), kaki_ka=(.15, -.36, 0), lutut=(0, -1, 1.2), pinggul=(0, 0, -.215)); D.pose(**PELUK, **q); RiceCooker(RC_PELUK, 0, 1, D.badan); D = DioRumah((1.5, 0, 0), 60, 1); D.pose(kaki_ki=(-.1, -.2, .02), kaki_ka=(.1, .22, .08))
        camera((0, 0, 1.0), 12, 0, 6, 170); s = bpy.context.scene; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1920*k), round(1080*k), spp); print(n, round(time.time()-t, 1), flush=True)
