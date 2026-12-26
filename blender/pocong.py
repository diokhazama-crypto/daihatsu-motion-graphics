"""Pocong untuk Seri Sales: muka serem tapi lucu, kain kafan, desain orisinal. Menghadap -Y, tinggi sama dengan Dio.
  from pocong import Pocong, EKSPRESI, campur, lompat
  P = Pocong(loc, rot, skala, varian=0, detail=1)          varian 0 = pocong utama, 1.. = bentuk/lipatan/noda berbeda; detail .5 = untuk latar
  P.pose(**EKSPRESI['bahagia'], tekan=.9)                  semua parameter angka, boleh berubah halus tiap frame
  Q = P.salin(loc, rot)                                    kembaran yang memakai mesh sama (hampir gratis, posenya ikut P)
Satu pocong = satu objek mesh P.o; susunan titik tetap, pose() hanya menggeser titik.
Tempat menempel benda: P.tgn['ki'], P.tgn['ka'] (empty; +X arah jari, +Y arah jempol, +Z telapak), P.kpl (kepala). P.duduk_di() = titik pantat bawah.

pose():
 wajah  atas, bawah   kelopak dalam derajat (62/-58 terbuka, sama = terpejam, keduanya positif = senyum)
        lirik (x, y) derajat, pupil 1 = biasa, besar ukuran bola mata, alis naik, miring (+ sedih/polos, - galak)
        lebar, buka (satuan), senyum -1..1, gigi 0..1, pipi 0..1 pipi naik, malu 0..1 rona pipi
 badan  tekan <1 memendek, >1 memanjang; angkat; duduk 0..1; bungkuk derajat; condong (x, y, z) dan kepala_rot (x, y, z) derajat; jambul (x, y)
 tangan tangan 0 tersembunyi .. 1 keluar (tangan_ki / tangan_ka untuk satu sisi); ki, ka = posisi pergelangan; arah_ki/ka arah jari; jempol_ki/ka; genggam 0..1"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lib import *
from lib import _m
pi = math.pi
LEHER, MAHKOTA, PINGGANG, KAKI = 1.235, 2.0, .70, .135       # tinggi ikatan tali
SAMA_DIO = 1.09                                               # skala 1 = ikatan ubun-ubun setinggi puncak rambut Dio
ZM = 1.595                                                    # pusat muka
LX = .282                                                     # setengah lebar bukaan muka
MATA0 = (.118, 1.655)                                         # posisi mata
BENTUK = np.array([(0, .200, .185), (.05, .178, .165), (.10, .130, .122), (KAKI, .112, .106), (.18, .150, .140), (.30, .205, .185), (.48, .252, .220), (.62, .262, .228), (PINGGANG, .250, .218), (.80, .278, .240),
    (.95, .292, .248), (1.08, .278, .236), (1.17, .225, .200), (LEHER, .172, .165), (1.29, .235, .235), (1.38, .322, .318), (1.50, .372, .366), (1.64, .384, .376), (1.77, .355, .352), (1.88, .268, .272),
    (1.955, .150, .156), (MAHKOTA, .082, .082), (2.05, .112, .108), (2.12, .165, .150), (2.20, .215, .185), (2.28, .235, .20), (2.4, .24, .2)])
NETRAL = dict(atas=62, bawah=-60, lirik=(0, 0), pupil=1, besar=1, alis=0, miring=.25, lebar=.052, buka=.006, senyum=-.25, gigi=.75, pipi=0, malu=0,
    tekan=1, angkat=0, duduk=0, bungkuk=0, condong=(0, 0, 0), kepala_rot=(0, 0, 0), jambul=(0, 0), tangan=0, tangan_ki=None, tangan_ka=None,
    ki=(-.12, -.40, 1.0), ka=(.12, -.40, 1.0), arah_ki=(.15, -1, .25), arah_ka=(-.15, -1, .25), jempol_ki=(.3, 0, 1), jempol_ka=(-.3, 0, 1), genggam=.35)
EKSPRESI = dict(
    netral={},
    baca=dict(atas=30, bawah=-52, lirik=(0, -27), alis=.012, miring=.5, lebar=.034, buka=.016, senyum=.1, gigi=1, kepala_rot=(13, 0, 0), bungkuk=4, tangan=1,
        ki=(-.185, -.37, 1.03), ka=(.185, -.37, 1.03), arah_ki=(.25, -.75, .55), arah_ka=(-.25, -.75, .55), jempol_ki=(.75, .3, .7), jempol_ka=(-.75, .3, .7), genggam=.75),
    bisik=dict(atas=44, bawah=-34, lirik=(24, 2), pupil=1.12, alis=.014, miring=1, lebar=.026, buka=.024, senyum=.2, gigi=.4, pipi=.35, malu=1, kepala_rot=(4, 9, 12), condong=(5, 3, 0), tangan_ka=1,
        ka=(.215, -.385, 1.30), arah_ka=(-.10, -.12, 1), jempol_ka=(-.35, 1, 0), genggam=.12),
    bahagia=dict(atas=38, bawah=35, pupil=1.15, alis=.024, miring=.35, lebar=.098, buka=.072, senyum=1, gigi=1, pipi=1, malu=.55, kepala_rot=(-5, 0, 0)),
    kaget=dict(atas=84, bawah=-84, besar=1.13, pupil=.62, alis=.046, miring=.5, lebar=.044, buka=.098, senyum=-.2, gigi=.7, kepala_rot=(-7, 0, 0), tekan=1.05))
EKSPRESI['senang'] = EKSPRESI['bahagia']

def campur(a, b, u):
    """pose antara a (u=0) dan b (u=1); keduanya dict parameter pose()"""
    A, B = {**NETRAL, **a}, {**NETRAL, **b}
    for X in (A, B):
        for k in ('tangan_ki', 'tangan_ka'): X[k] = X['tangan'] if X[k] is None else X[k]
    f = lambda x, y: tuple(f(p, q) for p, q in zip(x, y)) if isinstance(x, (tuple, list)) else x+(y-x)*u
    return {k: f(A[k], B[k]) for k in NETRAL}

def lompat(u, tinggi=.42, kuat=1):
    """satu lompatan, u 0..1: ancang-ancang, naik memanjang, melayang, mendarat memendek, pulih. Hasil dict angkat, tekan, jambul (u=0 dan 1 = berdiri biasa)"""
    T = [(0, 1), (.16, .80), (.27, 1.14), (.48, 1.0), (.64, 1.08), (.71, 1.04), (.79, .76), (.90, 1.05), (1, 1)]; u = max(0, min(1, u))
    for (a, x), (b, y) in zip(T, T[1:]):
        if u <= b: q = (u-a)/(b-a); s = x+(y-x)*q*q*(3-2*q); break
    v = (u-.24)/(.71-.24); h = tinggi*4*v*(1-v) if 0 < v < 1 else 0; j = -.10*math.sin(2*pi*v) if 0 < v < 1 else .05*math.sin(pi*min(1, max(0, (u-.71)/.29)))
    return dict(angkat=h, tekan=1+(s-1)*kuat, jambul=(0, j*kuat))

# ---------------------------------------------------------------- bahan
def _nodes(nama, rough):
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF'].inputs; b['Roughness'].default_value = rough
    w = t.nodes.new('ShaderNodeAttribute'); w.attribute_name = 'warna'; g = t.nodes.new('ShaderNodeAttribute'); g.attribute_name = 'asal'; return m, t, b, w, g
def bahan_kain():
    if 'kafan' in _m: return _m['kafan']
    m, t, b, w, g = _nodes('kafan', .82); L = t.links.new; L(w.outputs['Color'], b['Base Color']); b['Sheen Weight'].default_value = .12
    n1, n2 = t.nodes.new('ShaderNodeTexNoise'), t.nodes.new('ShaderNodeTexNoise'); a = t.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 4; bp = t.nodes.new('ShaderNodeBump')
    n1.inputs['Scale'].default_value = 11; n1.inputs['Detail'].default_value = 3; n2.inputs['Scale'].default_value = 330
    for n in (n1, n2): L(g.outputs['Vector'], n.inputs['Vector'])
    L(n1.outputs[0], a.inputs[0]); L(n2.outputs[0], a.inputs[2]); L(a.outputs[0], bp.inputs['Height']); bp.inputs['Strength'].default_value = .32; bp.inputs['Distance'].default_value = .010; L(bp.outputs[0], b['Normal'])
    _m['kafan'] = m; return m
def bahan_kulit():
    if 'pucat' in _m: return _m['pucat']
    m, t, b, w, g = _nodes('pucat', .5); t.links.new(w.outputs['Color'], b['Base Color']); b['Subsurface Weight'].default_value = .10; b['Subsurface Radius'].default_value = (.8, .5, .6); b['Subsurface Scale'].default_value = .04; b['Coat Weight'].default_value = .05; b['Coat Roughness'].default_value = .45
    _m['pucat'] = m; return m
KAIN, TALI, KULIT, SKLERA, IRIS, PUPIL, KILAU, GARIS, MULUT, LIDAH, GIGI, CELAH = range(12)
def bahan():
    return [bahan_kain(), mat('#A08A66', .9), bahan_kulit(), mat('#F3F0E4', .16, 0, .6, .10), mat('#4A3A33', .25, 0, .5), mat('#0B090C', .12, 0, .6), mat('#FFFFFF', .2, emit=1), mat('#38323F', .55), mat('#2A1420', .6), mat('#A9707F', .5), mat('#EFE8D2', .3, 0, .3), mat('#1B171D', .95)]

# ---------------------------------------------------------------- hitungan (semua numpy)
halus = lambda a, b, x: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a), 0, 1))
g_ = lambda x, w: np.exp(-(x/w)**2)
linv = lambda h: np.array(lin(h))
def profil(z, j):
    """lengkung mulus lewat titik BENTUK (Hermite tanpa lewat batas)"""
    X, Y = BENTUK[:, 0], BENTUK[:, j]; d = np.diff(Y)/np.diff(X); m = np.r_[d[0], np.where(d[1:]*d[:-1] > 0, 2*d[1:]*d[:-1]/(d[1:]+d[:-1]+1e-12), 0), d[-1]]
    z = np.clip(z, X[0], X[-1]); i = np.clip(np.searchsorted(X, z)-1, 0, len(X)-2); h = X[i+1]-X[i]; u = (z-X[i])/h
    return (2*u**3-3*u**2+1)*Y[i]+(u**3-2*u**2+u)*h*m[i]+(3*u**2-2*u**3)*Y[i+1]+(u**3-u**2)*h*m[i+1]
def putar(r):
    x, y, z = np.radians(r); c, s = np.cos, np.sin
    X = np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]]); Y = np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]); Z = np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]); return Z@Y@X
def satuan(v): v = np.asarray(v, float); return v/np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))
def pipa(P, R, n=8, tutup=False):
    """tabung sepanjang P (k,3); R radius per titik. Hasil kisi (k, n, 3)"""
    P = np.asarray(P, float); T = np.gradient(P, axis=0)
    if tutup: T = np.roll(P, -1, 0)-np.roll(P, 1, 0)
    T = satuan(T+1e-9); up = np.array([.13, .31, .94]) if abs(T[:, 2]).mean() < .8 else np.array([.94, .31, .13]); A = satuan(np.cross(T, up)); B = np.cross(T, A); f = 2*pi*np.arange(n)/n
    return P[:, None]+np.broadcast_to(R, len(P))[:, None, None]*(A[:, None]*np.cos(f)[None, :, None]+B[:, None]*np.sin(f)[None, :, None])
def ujung(k, r):
    """radius tabung dengan ujung membulat"""
    e = np.minimum(np.arange(k), np.arange(k)[::-1])/2.; return r*np.sqrt(np.clip(1-(1-np.clip(e, 0, 1))**2, .02, 1))

class Pocong:
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, varian=0, detail=1):
        s.G = empty(loc, rot, skala*SAMA_DIO); s.akar = empty(parent=s.G); s.varian = varian; s.R = np.random.default_rng(40+varian); s.kembar = []
        r = s.R.uniform(-1, 1, 6) if varian else np.zeros(6)
        s.gemuk, s.jangkung, s.uk_mata, s.gelap = 1+.09*r[0], 1+.05*r[1], 1+.08*r[2], .5+.5*r[3]; s.jb = r[4:6]*.06+np.array([.05, .02])
        s.nu, s.nv = int(168*detail), int(210*detail); s.lipat_(); s.o = None; s.tetap_()
        s.tgn = dict(ki=empty(parent=s.akar), ka=empty(parent=s.akar)); s.kpl = empty(parent=s.akar); s.pose()

    # -------------------------------------------------- kain
    def lipat_(s):
        R = s.R; s.fs = R.uniform(0, 2*pi, 12)
        L = []                                               # lipatan melintang: (sudut, tinggi, lengkung, miring, panjang, lebar, tebal)
        for z0, z1, n, kuat in ((.24, .64, 8, 1), (.77, 1.17, 9, 1), (1.36, 1.86, 5, .28)):
            for i in range(n): L.append((R.uniform(-pi, pi), z0+(z1-z0)*(i+R.uniform(.1, .9))/n, R.uniform(.02, .085)*R.choice([1, 1, -1]), R.uniform(-.16, .16), R.uniform(.55, 1.15), R.uniform(.016, .030), R.uniform(.008, .016)*kuat))
        s.L = L
    def timbul(s, a, z, rapat=0):
        """tonjolan kain dari bentuk dasarnya"""
        f = s.fs; d = np.zeros(np.broadcast(a, z).shape); aw = a+.13*np.sin(6*z+f[0])+.10*np.sin(2*a+7*z+f[1])+.05*np.sin(5*a-11*z+f[9])
        lob = lambda n, p: np.abs(np.sin(.5*(n*aw+p+.7*np.sin(2*a+p)+.5*np.sin(3*a+f[2]))))**.65-.72                   # punggung bulat, lembah tajam
        for zt, n, naik, turun, k in ((KAKI, 15, .19, .10, .036), (PINGGANG, 17, .15, .17, .030), (LEHER, 16, .14, .19, .036), (MAHKOTA, 14, .5, .19, .044)):
            n = int(n); e = np.where(z > zt, np.exp(-(z-zt)/naik), np.exp((z-zt)/turun)); d += k*e*lob(n, f[3]+zt*9)*(.72+.28*np.sin(4*a+f[8]+zt*7))
        d += .022*halus(2.03, 2.2, z)*lob(9, f[4])+.010*halus(.10, 0, z)*lob(11, f[5])
        for ac, zc, b, mr, pj, w, t in s.L:
            da = (a-ac+pi) % (2*pi)-pi; q = z-(zc+b*da*da+mr*da); d += t*g_(da, pj)*np.where(q > 0, g_(q, w*1.5), g_(q, w*.62))
        ae = .62-1.15*(1.19-z)/1.0+.05*np.sin(9*z+f[6]); da = (a-ae+pi) % (2*pi)-pi; m = halus(.17, .24, z)*(1-halus(1.14, 1.21, z)); d += .021*m*halus(-.035, .012, da)*np.exp(-np.clip(da, 0, 9)/1.3)   # tepi kain yang menumpuk
        if rapat: b = halus(.16, .3, z)*(1-halus(1.05, 1.2, z)); d += rapat*b*.13*(np.abs(np.sin(17*z+.55*np.sin(2*a+f[7])+.4*np.sin(3*a+f[8])))**.7-.6)
        return d
    def kain(s, a, z, o=0, rapat=0):
        d = s.timbul(a, z, rapat)+o; q = s.gemuk+(1-s.gemuk)*halus(1.1, 1.3, z); return np.stack(np.broadcast_arrays((profil(z, 1)*q+d)*np.sin(a), -(profil(z, 2)*q+d)*np.cos(a), z), -1)
    @staticmethod
    def lubang(x, z): return np.sqrt((x/LX)**2+((z-ZM-.004)/np.where(z > ZM, .285, .262))**2)

    # -------------------------------------------------- muka
    def kulit_y(s, x, z, pipi=0):
        r = np.clip((x/.352)**2+((z-ZM)/.36)**2, 0, .999); y = -.338*np.sqrt(1-r); X = np.abs(x)
        y -= (.066+.016*pipi)*np.exp(-((X-.165)/.078)**2-((z-1.500-.022*pipi)/.066)**2)                # pipi tembem
        y -= .046*np.exp(-(x/.030)**2-((z-1.566)/.026)**2)+.012*np.exp(-(x/.055)**2-((z-1.42)/.035)**2)   # hidung, dagu
        return y+.016*np.exp(-((X-MATA0[0])/.10)**2-((z-MATA0[1])/.10)**2)                                # cekungan mata

    def tetap_(s):
        """bagian yang tidak berubah antar-pose: bentuk tali, warna kain"""
        nu, nv = s.nu, s.nv; a = 2*pi*np.arange(nu)/nu-pi; k = int(nv*.07)
        z = np.r_[np.linspace(.05, 0, k), np.linspace(.004, 2.30, nv), np.linspace(2.30, 2.06, k)]; dalam = np.r_[np.linspace(.55, .95, k), np.ones(nv), np.linspace(.93, .55, k)]
        s.A, s.Z = np.meshgrid(a, z); f = s.fs; t = halus(2.05, 2.30, s.Z); s.Z = s.Z-t*(.035+.030*np.sin(2*s.A+f[9])+.022*np.sin(5*s.A+f[10])); s.dalam = dalam[:, None]
        from mathutils import noise as N_; s.nd = np.array([.5+.75*N_.fractal((math.sin(x)*1.4+s.varian*5, math.cos(x)*1.4, y*4.5), .9, 2.1, 4) for x, y in zip(s.A.ravel(), s.Z.ravel())]).reshape(s.A.shape)            # peta noda tanah
        # tali: lilitan, simpul, dan ujung menjuntai, ditulis sebagai (sudut, tinggi, jarak dari kain)
        s.tali = []; w = np.linspace(0, 1, 90)
        for zt, r, lilit, asim, pj in ((KAKI, .0135, 2, .15, .13), (PINGGANG, .0125, 1, -.35, .17), (LEHER, .0150, 2, .42, .20), (MAHKOTA, .0125, 3, .3, .17)):
            for i in range(lilit): s.tali.append(('ring', zt+(i-(lilit-1)/2)*r*1.75, r, asim+i))
            for sg in (-1, 1): s.tali.append(('juntai', zt, r*.85, asim, sg, pj*(1 if sg > 0 else .8)))
            s.tali.append(('simpul', zt, r*1.75, asim))

    def tali_(s, rapat):
        out = []
        for t in s.tali:
            if t[0] == 'ring':
                a = 2*pi*np.arange(72)/72; z = np.full(72, t[1])+.004*np.sin(a+t[3]); d = s.timbul(a, z, rapat); d = np.max([np.roll(d, i) for i in range(-4, 5)], 0); d = np.mean([np.roll(d, i) for i in range(-5, 6)], 0)+t[2]*.35; q = 1+(s.gemuk-1)*(t[1] < 1.1); P = np.stack([(profil(z, 1)*q+d)*np.sin(a), -(profil(z, 2)*q+d)*np.cos(a), z], -1); out.append((pipa(P, t[2]*(1+.10*np.sin(24*a)), 8, True), True))
            elif t[0] == 'juntai':
                _, zt, r, a0, sg, pj = t; u = np.linspace(0, 1, 12); a = a0+sg*(.05+.22*u**.7)*(.18/max(.09, float(profil(np.array(zt), 1))))**.5; z = zt+.02*np.sin(pi*np.clip(u*2.2, 0, 1))-pj*u**1.25; z = np.maximum(z, .02)
                aa = a[:, None]+np.linspace(-.14, .14, 9); zz = np.broadcast_to(z[:, None], aa.shape); db = s.timbul(aa, zz, rapat).max(1); db = np.convolve(np.r_[db[:1], db, db[-1:]], [.25, .5, .25], 'valid'); P = s.kain(a, z, db-s.timbul(a, z, rapat)+r+.004+.010*np.sin(pi*u), rapat); m = 1/(1+0*u); P0 = s.kain(np.full(12, a0), np.full(12, zt), .02); q = np.exp(-u*9)[:, None]; out.append((pipa(P*(1-q)+P0*q, r*np.r_[np.ones(10), 1.25, .9]*m, 7), False))
            else:
                _, zt, r, a0 = t; c = np.array([(profil(np.array(zt), 1)+.018)*math.sin(a0), -(profil(np.array(zt), 2)+.018)*math.cos(a0), zt]); th = np.linspace(-pi/2, pi/2, 9)[:, None]; ph = 2*pi*np.arange(12)/12
                out.append((c+r*np.stack([1.25*np.cos(th)*np.cos(ph), np.cos(th)*np.sin(ph), .95*np.sin(th)*np.ones_like(ph)], -1), True))
        return out

    # -------------------------------------------------- gerak badan
    def tekuk(s, P, k):
        """dari bentuk berdiri (P) ke pose: kepala menoleh, badan memendek/memanjang, duduk, membungkuk"""
        P = np.array(P, float); sh = P.shape; P = P.reshape(-1, 3); w = halus(LEHER-.03, LEHER+.09, P[:, 2])[:, None]
        t = np.clip((P[:, 2]-MAHKOTA)/.28, 0, 1.3)**1.5; P[:, 0] += t*(s.jb[0]+k['jambul'][0]); P[:, 1] += t*(s.jb[1]+k['jambul'][1])
        q = np.array([0, 0, LEHER]); P = P*(1-w)+w*((P-q)@putar(k['kepala_rot']).T+q)
        x, y, z = P.T; S_ = np.linspace(-.2, 2.6, 1400); dS = S_[1]-S_[0]; b = k['tekan']; kp = 1+(b-1)*.35; W = halus(LEHER-.12, LEHER+.12, S_); sk = b*(1-W)+kp*W
        d = k['duduk']; th = d*np.radians(87)*(halus(.36, .62, S_)-halus(.72, 1.0, S_))-np.radians(k['bungkuk'])*halus(.55, 1.2, S_); kap = np.gradient(th, dS)/sk
        Cy = np.cumsum(np.sin(th)*sk)*dS; Cz = np.cumsum(np.cos(th)*sk)*dS; i0 = np.searchsorted(S_, 0); Cy -= Cy[i0]; Cz -= Cz[i0]; I = lambda F: np.interp(z, S_, F)
        rr = 1/np.sqrt(I(sk)); y = y*rr; x = x*rr; K = I(kap); lim = .80/np.maximum(1e-6, np.abs(K)); y = np.where(y*K > 0, np.sign(y)*lim*np.tanh(np.abs(y)/lim), y)   # sisi dalam tekukan tidak saling tembus
        T = I(th); return np.stack([x, I(Cy)+y*np.cos(T), I(Cz)-y*np.sin(T)], -1).reshape(sh)
    def duduk_di(s):
        """titik bawah pantat (ruang s.G) pada pose terakhir, untuk ditaruh di jok"""
        p = s.akar.matrix_basis@Vector(s.tekuk(np.array([[0, .19*s.gemuk, .80]]), s.k)[0]); return p*1
    def letak(s, p): return s.akar.matrix_basis@Vector(s.tekuk(np.array([p], float), s.k)[0])

    # -------------------------------------------------- pose
    def pose(s, **kw):
        lain = set(kw)-set(NETRAL)
        if lain: raise TypeError(f'parameter pocong tidak dikenal: {sorted(lain)}')
        s.k = k = {**NETRAL, **kw}; B = []; add = lambda G, m, tutup=False, warna=None: B.append((np.asarray(G, float), m, tutup, warna)); rapat = float(np.clip(1-k['tekan'], 0, .35)); rapat = max(rapat, 0)
        # kain; bagian depan kepala ditarik ke dalam supaya muka terlihat
        P = s.kain(s.A, s.Z, 0, rapat); P[..., :2] *= s.dalam[..., None]; q = s.lubang(P[..., 0], s.Z); m = (1-halus(.92, .995, q))*(P[..., 1] < 0)*(s.Z > 1.25)*(s.Z < 1.95); P[..., 1] *= 1-.62*m
        d = s.timbul(s.A, s.Z, rapat); f = s.fs; Z, A = s.Z, s.A
        n3 = max(2, s.nu//56); cek = np.clip((.5*(np.roll(d, n3, 1)+np.roll(d, -n3, 1))-d)/.012, 0, 1); c = linv('#DAD7CC')*(1-.26*cek[..., None])*(1-.30*halus(.004, -.022, d)[..., None])*(1+.05*np.sin(5*A+9*Z+f[0])*np.sin(3*A-6*Z+f[1]))[..., None]
        n = s.nd; no = np.clip(halus(.46+.12*s.gelap, .02, Z+.55*(n-.5))*(.45+.55*n), 0, .85)+.40*halus(.68, .86, n)*(1-halus(.7, 1.1, Z))+.12*halus(2.1, 2.3, Z); c = c*(1-no[..., None])+linv('#7A6046')*no[..., None]
        c = np.where(s.dalam[..., None] < 1, c*.55, c); add(P, KAIN, True, c)
        # tepi kerudung: kain tergulung mengelilingi muka
        a = 2*pi*np.arange(120)/120; ex, ez = LX*np.sin(a), ZM+.004+np.where(np.cos(a) > 0, .285, .262)*np.cos(a); aa = np.arcsin(np.clip(ex/profil(ez, 1), -1, 1)); R_ = s.kain(aa, ez, 0); R_[:, 0] = ex
        ker = np.sin(11*a+f[5]+.8*np.sin(3*a)); R_ += np.stack([.004*ker*np.sin(a), .004*ker-.001, .004*ker*np.cos(a)], -1); G = pipa(R_, .0165+.0040*np.sin(7*a+f[6]+np.sin(2*a))+.003*ker, 10, True); add(G, KAIN, True, np.broadcast_to(linv('#DEDBD0'), G.shape))
        for G, tt in s.tali_(rapat): add(G, TALI, tt)
        s.muka_(k, add); s.tangan_(k, add, rapat)
        V = np.concatenate([g.reshape(-1, 3) for g, *_ in B])
        C = np.concatenate([np.ones((g.shape[0]*g.shape[1], 3))*.5 if w is None else np.asarray(w).reshape(-1, 3) for g, _, _, w in B])
        if s.o is None:
            F, M, o = [], [], 0
            for g, m, tt, _ in B:
                r, c = g.shape[:2]; i, j = np.meshgrid(np.arange(r-1), np.arange(c if tt else c-1), indexing='ij'); j2 = (j+1) % c; F.append(np.stack([o+i*c+j, o+i*c+j2, o+(i+1)*c+j2, o+(i+1)*c+j], -1).reshape(-1, 4)); M += [m]*(len(F[-1])); o += r*c
                if m in (TALI, KAIN) and len(F) > 1 and g.shape[1] in (8, 10): e = np.arange(c); b = o-c; q = o-r*c; F.append(np.stack([b+e, b+(e+1) % c, q+(e+1) % c, q+e], -1)); M += [m]*c   # cincin menutup
            F = np.concatenate(F); me = bpy.data.meshes.new('pocong'); me.from_pydata(V.tolist(), [], F.tolist()); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
            [me.materials.append(x) for x in bahan()]; me.polygons.foreach_set('material_index', np.array(M, 'i')); me.polygons.foreach_set('use_smooth', np.ones(len(M), bool))
            at = me.attributes.new('asal', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', (V+np.array([s.varian*1.7, 0, 0])).astype('f').ravel()); me.attributes.new('warna', 'FLOAT_COLOR', 'POINT'); s.o = link('pocong', me, None, s.akar)
        me = s.o.data; V = s.tekuk(V, k)*np.array([1, 1, s.jangkung]); me.vertices.foreach_set('co', V.astype('f').ravel())
        me.attributes['warna'].data.foreach_set('color', np.c_[np.clip(C, 0, 1), np.ones(len(C))].astype('f').ravel()); me.update()
        s.akar.location = (0, 0, k['angkat']); s.akar.rotation_euler = [math.radians(x) for x in k['condong']]
        for n, M in s.mt.items():                                   # tempat menempel benda
            p, D, U = M; t = [np.array(s.tekuk((p+e)[None], k)[0])*np.array([1, 1, s.jangkung]) for e in (0*D, D*.01, U*.01)]; x = satuan(t[1]-t[0]); y = t[2]-t[0]; y = satuan(y-x*(x@y)); z = np.cross(x, y); from_ = np.stack([x, y, z], 1)
            E = s.kpl if n == 'kpl' else s.tgn[n]; MM = [[*from_[i], t[0][i]] for i in range(3)]+[[0, 0, 0, 1]]
            from mathutils import Matrix; E.matrix_basis = Matrix(MM)
        for o in s.kembar: o.parent.location, o.parent.rotation_euler = s.akar.location, s.akar.rotation_euler
        return s

    def salin(s, loc=(0, 0, 0), rot=0, skala=1):
        G = empty(loc, rot, skala*SAMA_DIO); A = empty(parent=G); A.location, A.rotation_euler = s.akar.location, s.akar.rotation_euler; o = bpy.data.objects.new('pocong', s.o.data); bpy.context.scene.collection.objects.link(o); o.parent = A; s.kembar.append(o); return G

    def muka_(s, k, add):
        pp = k['pipi']; r = np.sin(np.linspace(0, 1, 52)*pi/2*.985)[:, None]; f = 2*pi*np.arange(112)/112; x, z = .345*r*np.sin(f), ZM+.352*r*np.cos(f); y = s.kulit_y(x, z, pp)
        mx, mz = MATA0; e = np.sqrt(((np.abs(x)-mx)/.128)**2+((z-mz+.010)/.138)**2); cin = np.exp(-np.clip(e-.74, 0, 9)**2/.075)
        w = np.broadcast_to(linv('#E3E6DC'), x.shape+(3,)); mix = lambda w, c, t: w*(1-t[..., None])+linv(c)*t[..., None]
        w = mix(w, '#9EA2A8', .4*halus(.72, 1, s.lubang(x, z))); w = mix(w, '#51475C', (.74-.30*pp)*cin); pi_ = np.exp(-((np.abs(x)-.175)/.052)**2-((z-1.505-.02*pp)/.036)**2); w = mix(w, '#D07E8C', (.10+.80*k['malu'])*pi_*.9); w = mix(w, '#8F8791', .35*np.exp(-(x/.03)**2-((z-1.56)/.02)**2))
        add(np.stack([x, y, z], -1), KULIT, True, w)
        for sg in (-1, 1): s.mata_(k, add, sg)
        s.mulut_(k, add)

    def mata_(s, k, add, sg):
        mx, mz = MATA0; b = k['besar']*s.uk_mata; rx, ry, rz = .090*b, .072*b, .100*b; Rm = putar((3, 0, sg*13)); c = np.array([sg*mx, s.kulit_y(np.array(mx), np.array(mz))+.022+.040*float(halus(0, 35, np.array(float(k['bawah'])))), mz]); U = lambda P, o=1.: c+(np.asarray(P)*np.array([rx, ry, rz])*o)@Rm.T
        th = np.linspace(-pi/2, pi/2, 22)[:, None]; ph = 2*pi*np.arange(32)/32; add(U(np.stack([np.cos(th)*np.cos(ph), np.cos(th)*np.sin(ph), np.sin(th)*np.ones_like(ph)], -1)), SKLERA, True)
        gx, gy = k['lirik']; gx = gx-sg*13; D = putar((-gy, 0, 0)); D = putar((0, 0, gx))@D
        def bulat(R, m, o, arah, dz=0, kr=0): r = np.linspace(0, 1, 7)[:, None]*math.radians(R); q = 2*pi*np.arange(28)/28; add(U(np.stack([np.sin(r)*np.cos(q), -np.cos(r)*np.ones_like(q), np.sin(r)*np.sin(q)], -1)@arah.T, o), m, True)
        p = k['pupil']; bulat(33*p, IRIS, 1.006, D); bulat(23*p, PUPIL, 1.012, D); K1 = putar((0, 0, gx-sg*0-9*p))@putar((-gy-13*p, 0, 0)); bulat(8.0*p**.5, KILAU, 1.020, K1); bulat(3.6*p**.5, KILAU, 1.020, putar((0, 0, gx+9*p))@putar((-gy+11*p, 0, 0)))
        # kelopak: kulit bola yang berputar di sudut mata; + miring = ujung luar turun (polos)
        mi = 7*k['miring']; v = np.linspace(-pi/2, pi/2, 25); sv, cv = np.sin(v), np.cos(v); ke = lambda be, o: U(np.stack([sv*np.ones_like(be), -cv*np.cos(be), cv*np.sin(be)], -1), o); W = linv('#6A6076')
        at, bw = k['atas']-mi*sg*sv, k['bawah']+.3*mi*sg*sv; t = np.minimum(at, 88)
        tutup = np.maximum(at, bw+3)
        for tepi, uj, tb in ((np.radians(tutup), pi/2+.5, .0068), (np.radians(bw), -pi/2-.5, .0042)):
            j = np.linspace(0, 1, 9)[:, None]; G = ke(tepi+(uj-tepi)*j, 1.075); jj = (j*np.ones_like(sv))[..., None]; warna = W*(1-jj)*.95+jj*linv('#5D5368') if uj > 0 else linv('#AAA5AA')*(1-jj)+jj*linv('#A09AA2'); add(G, KULIT, False, warna); rap = np.clip(1-(tutup-bw)/40, 0, 1) if uj > 0 else 0; add(pipa(ke(tepi, 1.075), tb*(1+1.1*rap)*(.45+.55*cv), 7), GARIS)
        # alis: pendek, tebal, lembut
        u = np.linspace(-1, 1, 13); ax = mx+u*.052; az = mz+rz+.034+k['alis']-.012*u*u-k['miring']*.017*u; y = s.kulit_y(ax, az)-.006; add(pipa(np.stack([sg*ax, y, az], -1), .0115*np.clip(1-np.abs(u)**3.5, .08, 1), 8), GARIS)

    def mulut_(s, k, add):
        L, H, sn, pp = k['lebar'], k['buka'], k['senyum'], k['pipi']; zc = 1.462+.008*sn+.18*H; u = np.sin(np.linspace(-pi/2, pi/2, 25)); at = zc+.034*sn*u*u*min(1, L/.07)+(.10+.30*min(1, max(0, H/max(L, .01)-1.1)))*H*np.sqrt(np.clip(1-u*u, 0, 1))**1.4; bw = at-(H*1.1+.0005)*np.clip(1-np.abs(u)**2.6, 0, 1)**.75
        Y = lambda x, z, o: s.kulit_y(x, z, pp)-o; kisi = lambda x, z, o: np.stack([x, Y(x, z, o), z], -1); x = L*u; t = np.linspace(0, 1, 9)[:, None]
        add(kisi(np.broadcast_to(x, (9, 25)), at*(1-t)+bw*t, .0035), MULUT)
        lw = np.sqrt(np.clip(1-u*u, 0, 1)); lb = bw+(at-bw)*.03; la = lb+(at-bw)*.40*lw; xl = x*.66; ib = lambda q: np.interp(xl, x, q); lb, la = ib(lb), ib(lb)+(ib(la)-ib(lb)); add(kisi(np.broadcast_to(xl, (9, 25)), la*(1-t)+lb*t, .0055), LIDAH)
        cl = np.r_[np.stack([x, at], -1), np.stack([x[::-1], bw[::-1]], -1)[1:-1]]; add(pipa(kisi(cl[:, 0], cl[:, 1], .003), .0052, 8, True), GARIS, True)
        for sx, lw_, tg in ((-1, .0125, .023), (1, .0110, .017)):                                      # dua gigi kelinci yang tidak sama panjang
            g = k['gigi']*tg; gx = sx*.0125*np.clip(L/.04, .7, 1)+np.linspace(-1, 1, 7)*lw_*np.clip(L/.04, .6, 1); za = np.interp(gx, x, at)-.001; r = np.linspace(-1, 1, 7); tb = np.maximum(g*(1-.28*np.abs(r)**3), .0004); t2 = np.linspace(0, 1, 7)[:, None]
            G = kisi(np.broadcast_to(gx, (7, 7)), za-tb*t2, .007*min(1, g/.006)+.0045*(1-r**4)*np.sin(pi*np.clip(t2*.9+.1, 0, 1))); add(G, GIGI)

    def tangan_(s, k, add, rapat):
        s.mt = dict(kpl=(np.array([0, 0, 1.62]), np.array([1., 0, 0]), np.array([0, 1., 0]))); W = linv('#D6DACF'); Wk = linv('#8E8794')
        for n, sg in (('ki', -1), ('ka', 1)):
            u = k['tangan'] if k['tangan_'+n] is None else k['tangan_'+n]; u = max(0., min(1., u)); a0, z0 = sg*.62, .985; bk = halus(0, .35, np.array(u)); akar = s.kain(np.array(a0), np.array(z0), -.10); dl = s.kain(np.array(a0), np.array(z0), -.16)
            # celah kain: bibir kain terbuka di sekitar lengan
            v = 2*pi*np.arange(36)/36; bz = z0+.078*np.cos(v); ba = a0+.150*float(bk)*np.sin(v)*np.abs(np.sin(v))**.25; tp = s.kain(ba, bz, .004*float(bk)-.04*(1-float(bk)), rapat); r = np.linspace(0, 1, 6)[:, None, None]; ct = s.kain(np.array(a0), np.array(z0), .002*float(bk)-.05*(1-float(bk)), rapat)
            isi = np.stack([s.kain(a0+(ba-a0)*q, z0+(bz-z0)*q, .003*float(bk)-.05*(1-float(bk)), rapat) for q in np.linspace(.02, 1, 6)]); add(isi, CELAH, True); G = pipa(tp, .0155*float(bk)*(1+.25*np.sin(5*v))+.0005, 10, True); add(G, KAIN, True, np.broadcast_to(linv('#DEDBD0'), G.shape))
            p = np.array(k[n], float); D = satuan(k['arah_'+n]); J = np.array(k['jempol_'+n], float); J = satuan(J-D*(D@J)); N = np.cross(D, J)*(1 if sg > 0 else -1)      # N ke arah telapak
            e = float(halus(.05, 1, np.array(u))); p = dl*(1-e)+p*e; sk = .25+.75*e; F = np.stack([D, J, N], 1); H = lambda Q: p+(np.asarray(Q, float)*sk)@F.T
            t = np.linspace(0, 1, 12)[:, None]; tg = p-D*min(.15, .5*np.linalg.norm(p-akar)); LN = akar*(1-t)**2+tg*2*t*(1-t)+p*t*t; w = lambda G: np.broadcast_to(W, G.shape); G = pipa(LN, (.047-.009*t[:, 0])*sk, 12); add(G, KULIT, True, w(G))
            th = np.linspace(-pi/2, pi/2, 11)[:, None]; ph = 2*pi*np.arange(16)/16; G = H(np.stack([.050+.066*np.cos(th)*np.cos(ph), .062*np.cos(th)*np.sin(ph), .036*np.sin(th)*np.ones_like(ph)], -1)); add(G, KULIT, True, w(G))
            c = k['genggam']; tk = np.linspace(0, 1, 9)
            def jari(q0, an, L, r, lk):
                b = np.cumsum(np.r_[0, np.full(8, 1/8)])*0+tk*lk; d = np.stack([np.cos(b)*math.cos(an), np.full(9, math.sin(an))*np.cos(b*.4), np.sin(b)], -1); P = np.array(q0)+np.r_[np.zeros((1, 3)), np.cumsum((d[1:]+d[:-1])/2*L/8, 0)]
                G = pipa(P, ujung(9, r)*(1-.12*tk), 10); G = H(G); cl = w(G)*(1-.45*halus(.72, 1, tk)[:, None, None])+Wk*.45*halus(.72, 1, tk)[:, None, None]; add(G, KULIT, True, cl)
            for y, an, L in ((.046, .20, .105), (.016, .05, .122), (-.016, -.09, .116), (-.045, -.26, .096)): jari((.082, y, 0), an*(1-.7*c), L, .0195, .25+2.1*c)
            jari((.030, .042, .008), 1.05-.35*c, .098, .0215, .15+1.2*c); s.mt[n] = (p, D, J)
