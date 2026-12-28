"""Daihatsu Sigra 1.2 R penyegaran 2026 (putih, atap hitam). Dibangun seluruhnya dari kode.

    from mobil_sigra import sigra
    G = sigra((0, 0, 0), rot=-38, scale=1.38, steer=18, plate='SIGRA', lights=2)

Cara pakai sama dengan car() di lib.py: depan = +X, lantai z = 0, sisi kiri mobil = +Y, drive(G, jarak) memutar roda.
1 satuan = 1 meter (4,11 x 1,655 x 1,60; sumbu roda 2,525), jadi perbandingannya dengan Ayla di lib.py ikut ukuran asli.

Cara kerja: F(p) = 0 adalah permukaan bodi utuh. Tiap panel (kap, pintu, bumper, kaca, lampu) digambar sebagai
garis tepi 2D dari depan/samping/atas/belakang, diproyeksikan ke permukaan itu, lalu diisi segitiga rapat dengan
tepi membulat. Karena semua panel berada di permukaan yang sama, celahnya rapi dan pantulannya menyambung."""
import bpy, numpy as np
from mathutils.geometry import delaunay_2d_cdt
import lib
from lib import *
from tokoh import selang

FW, RW, R, AR = 1.2625, -1.2625, .315, .362          # sumbu depan/belakang, jari-jari roda, jari-jari lengkung roda
A_ = np.array

# ------------------------------------------------------------------ permukaan bodi
class Tabel:
    """garis lewat titik-titik, sudutnya dihaluskan"""
    def __init__(s, P, sig=.02):
        P = sorted(P); x, y = zip(*P); s.x = np.arange(x[0]-.3, x[-1]+.3, .002); v = np.interp(s.x, x, y)
        v = np.where(s.x < x[0], y[0]+(s.x-x[0])*(y[1]-y[0])/(x[1]-x[0]), np.where(s.x > x[-1], y[-1]+(s.x-x[-1])*(y[-1]-y[-2])/(x[-1]-x[-2]), v))
        n = int(sig/.002*3)+1; k = np.exp(-.5*(np.arange(-n, n+1)*.002/sig)**2); s.y = np.convolve(np.pad(v, n, 'edge'), k/k.sum(), 'valid')
    def __call__(s, x): return np.interp(x, s.x, s.y)

SISI = Tabel([(-.2, .66), (.0, .71), (.18, .772), (.30, .802), (.45, .812), (.60, .813), (.75, .816), (.88, .822), (1.0, .806), (1.06, .790), (1.12, .764), (1.3, .686), (1.5, .583), (1.7, .46)], .022)
SABUK = Tabel([(-2.1, 1.20), (-1.4, 1.165), (-.6, 1.105), (.2, 1.055), (.9, 1.02), (2.1, 1.02)], .10)
MUKA = Tabel([(-.2, 1.88), (.16, 1.965), (.27, 2.035), (.36, 2.030), (.50, 2.012), (.62, 2.012), (.74, 1.995), (.85, 1.955), (.95, 1.90), (1.2, 1.70)], .018)
MUKA_C = Tabel([(0, .27), (.35, .27), (.60, .40), (.80, .50), (1.2, .50)], .05)
BLK = Tabel([(-.2, 1.88), (.16, 1.965), (.30, 2.045), (.40, 2.050), (.47, 2.030), (.70, 2.030), (.90, 2.010), (1.05, 1.955), (1.25, 1.865), (1.45, 1.765), (1.7, 1.62)], .02)
ATAS = Tabel([(-2.2, 1.40), (-1.75, 1.505), (-1.45, 1.555), (-1.1, 1.583), (-.6, 1.592), (-.25, 1.578), (0, 1.535), (.10, 1.495), (.955, 1.062), (1.15, 1.038), (1.45, .995), (1.72, .935), (1.88, .875), (2.0, .80), (2.1, .72)], .035)
LENGK = Tabel([(-2.2, .0), (-.5, .0), (.05, .17), (1.0, .17), (1.35, .0), (2.2, .0)], .05)

def smax(a, b, k):
    h = np.maximum(k-np.abs(a-b), 0)/k; return np.maximum(a, b)+h*h*k*.25
def rabung(d, w, s=.006): return np.maximum(0, 1-(np.sqrt(d*d+s*s)-s)/w)
def jendela_(x, a, b, w):
    q = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1)); return q((x-a)/w+.5)*q((b-x)/w+.5)
def garis_atas(x): return .865+(1.30-x)*.050              # garis tarik lewat gagang pintu, naik ke lampu belakang
def garis_bawah(x): return .345+(.80-x)*.085

def W(x, z):
    b = SABUK(x); q = SISI(z/b*1.06)
    q = q-.105*np.maximum(0, (x-1.10)/.92)**3-.085*np.maximum(0, (-1.25-x)/.8)**2.0
    q = q+.024*rabung(z-garis_atas(x), .09)*jendela_(x, -1.62, 1.62, .6)-.014*np.exp(-((z-garis_atas(x)+.17)/.09)**2)*jendela_(x, -1.3, 1.1, .5)
    q = q+.022*rabung(z-garis_bawah(x), .09)*jendela_(x, -.95, .86, .25)
    for w in (FW, RW):
        d = np.hypot(x-w, z-R)-AR; q = q+.020*np.exp(-(np.maximum(d, -.05)/.055)**2)*(z > R-.2)
    return q

def F(p):
    x, y, z = p[..., 0], np.abs(p[..., 1]), p[..., 2]; y2 = y*y
    a = y-W(x, z)
    t = (z-ATAS(x+LENGK(x)*y2)+.085*y2)*.93
    f = x-MUKA(z)+MUKA_C(z)*np.maximum(y, 1e-6)**2.25
    r = -x-BLK(z)+.13*np.maximum(y, 1e-6)**2.4
    kf = np.where(x > 1, .06, .075)
    v = smax(a, t, kf); v = smax(v, f, .11); return smax(v, r, .10)

def normal(p, h=.0025):
    g = np.stack([F(p+h*e)-F(p-h*e) for e in np.eye(3)], -1); return g/np.linalg.norm(g, axis=-1, keepdims=True)

def tembak(O, D, jauh=2.4):
    """titik potong sinar dari dalam bodi dengan permukaan"""
    lo, hi = np.zeros(len(O)), np.full(len(O), jauh)
    for _ in range(34):
        m = (lo+hi)/2; i = F(O+D*m[:, None]) < 0; lo = np.where(i, m, lo); hi = np.where(i, hi, m)
    return O+D*lo[:, None]

# ------------------------------------------------------------------ dua peta 2D <-> permukaan
TAU = math.tan(math.radians(20))
class Keliling:
    """(s, t): s mengelilingi mobil (samping -> muka/belakang), t = tinggi"""
    xf, rf, xr, rr = 1.12, .80, -1.15, .80
    def ke3(k, q):
        s, t = q[:, 0], q[:, 1]; a = np.where(s > k.xf, (s-k.xf)/k.rf, np.where(s < k.xr, (s-k.xr)/k.rr, 0))
        return tembak(np.stack([np.clip(s, k.xr, k.xf), 0*s, t], -1), np.stack([np.sin(a), np.cos(a), 0*s+TAU], -1))
    def ke2(k, p):
        x, y, z = p.T; o = np.clip(x, k.xr, k.xf); dx = x-o; a = np.arctan2(dx, y); h = np.hypot(dx, y)
        return np.stack([np.where(dx > 0, k.xf+a*k.rf, np.where(dx < 0, k.xr+a*k.rr, x)), z-h*TAU], -1)
class Atasan:
    """(u, v): kap, kaca depan, atap"""
    xc, z0, ru, rv = 1.45, .45, .5, .8
    def ke3(k, q):
        u, v = q[:, 0], q[:, 1]/k.rv; a = np.maximum(0, (u-k.xc)/k.ru)
        return tembak(np.stack([np.minimum(u, k.xc), 0*u, 0*u+k.z0], -1), np.stack([np.sin(a), np.cos(a)*np.sin(v), np.cos(a)*np.cos(v)], -1))
    def ke2(k, p):
        x, y, z = p.T; z = z-k.z0; return np.stack([np.where(x < k.xc, x, k.xc+k.ru*np.arctan2(x-k.xc, np.hypot(y, z))), k.rv*np.arctan2(y, z)], -1)
KEL, ATP = Keliling(), Atasan()

def rapat(P, d=.006, tutup=False):
    P = np.asarray(P, float); P = np.vstack([P, P[:1]]) if tutup else P; L = np.linalg.norm(np.diff(P, axis=0), axis=1); ok = np.r_[True, L > 1e-7]; P = P[ok]; L = np.r_[0, np.cumsum(L[ok[1:]])]
    n = max(2, int(round(L[-1]/d))+1); t = np.linspace(0, L[-1], n); Q = np.stack([np.interp(t, L, P[:, i]) for i in range(P.shape[1])], -1); return Q[:-1] if tutup else Q

def K(v, pts, halus=False, off=0):
    """garis di permukaan. v: 's' (x,z) samping | 'f' (y,z) depan | 'r' (y,z) belakang | 't' (x,y) atas"""
    if halus: pts = [(p.x, p.y) for p in catmull([(a, b, 0) for a, b in pts], 14)]
    q = rapat(pts, .008) if len(pts) > 1 else A_(pts, float); a, b = q.T; o = 0*a; n = len(a); T = lambda e: np.tile(A_(e, float), (n, 1))
    if v == 's': P = tembak(np.stack([a, o, b], -1), T((0, 1, 0)))
    if v == 'f': P = tembak(np.stack([o+1.0, a, b], -1), T((1, 0, 0)))
    if v == 'r': P = tembak(np.stack([o-1.0, a, b], -1), T((-1, 0, 0)))
    if v == 't': P = tembak(np.stack([a, b, o+.55], -1), T((0, 0, 1)))
    return P+normal(P)*off if off else P

def titik(v, a, b, off=0, sg=1):
    p = K(v, [(a, b)])[0]; n = normal(p[None])[0]; p = p+n*off; return Vector((p[0], sg*p[1], p[2])), Vector((n[0], sg*n[1], n[2]))

def gabung(*C): return np.vstack(C)
def kembar(h):
    """separuh garis (y >= 0, dari tengah ke tengah) -> garis tertutup simetris"""
    m = h[::-1]*A_([1, -1, 1]); return np.vstack([h, m])

def dalam(q, P):
    x, y = q[:, 0:1], q[:, 1:2]; a, b = P, np.roll(P, -1, 0); r = np.zeros(len(q), bool)
    for i in range(0, len(q), 4000):
        s = slice(i, i+4000); c = (a[:, 1] > y[s]) != (b[:, 1] > y[s]); t = (y[s]-a[:, 1])/np.where(b[:, 1] == a[:, 1], 1e-12, b[:, 1]-a[:, 1]); r[s] = (np.sum(c & (x[s] < a[:, 0]+t*(b[:, 0]-a[:, 0])), 1) % 2).astype(bool)
    return r
def jarak(q, P):
    return np.concatenate([np.sqrt(((q[i:i+3000, None]-P[None])**2).sum(-1).min(1)) for i in range(0, len(q), 3000)]) if len(q) else np.zeros(0)

def panel(M, tepi, m, G, lubang=(), off=0, gap=.0028, roll=.006, bibir=.022, g=.024, bulat=.006, sg=1):
    """lembar bodi berbatas 'tepi' (titik 3D di permukaan) dengan tepi membulat dan bibir ke dalam"""
    cincin = []
    for i, T in enumerate([tepi, *lubang]):
        P = rapat(M.ke2(T), .0055, True); n = max(1, int(bulat/.0055*2.5)); k = np.exp(-.5*(np.arange(-n, n+1)*.0055/max(bulat, 1e-4))**2); k /= k.sum()
        P = np.stack([np.convolve(np.r_[P[-n:, c], P[:, c], P[:n, c]], k, 'valid') for c in (0, 1)], -1) if bulat else P; P = rapat(P, .0055, True)
        A = .5*np.sum(P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]); P = P if (A > 0) == (i == 0) else P[::-1]
        d = np.roll(P, -1, 0)-np.roll(P, 1, 0); d /= np.linalg.norm(d, axis=1, keepdims=True); nn = np.stack([-d[:, 1], d[:, 0]], -1); cincin.append((P+nn*gap, nn))
    semua = np.vstack([P for P, _ in cincin]); V, D, I, E = [], [], [], []; at = 0
    for P, nn in cincin: V.append(P); D.append(np.zeros(len(P))); I.append(np.arange(len(P))+at); E += [(at+i, at+(i+1) % len(P)) for i in range(len(P))]; at += len(P)
    nb = at; NN = np.vstack([n for _, n in cincin]); luar = cincin[0][0]; masuk = lambda q: dalam(q, luar) & ~np.any([dalam(q, P) for P, _ in cincin[1:]] or [np.zeros(len(q), bool)], 0)
    for d in (roll*.12, roll*.4, roll):
        q = semua+NN*d; ok = masuk(q) & (jarak(q, semua) > d*.93); V.append(q[ok]); D.append(np.full(ok.sum(), d)); I.append(np.arange(nb)[ok])
    lo, hi = luar.min(0), luar.max(0); gx, gy = np.meshgrid(np.arange(lo[0], hi[0], g), np.arange(lo[1], hi[1], g*.866)); gx = gx+(np.arange(len(gx)) % 2)[:, None]*g/2
    q = np.stack([gx.ravel(), gy.ravel()], -1); q = q[masuk(q)]; q = q[jarak(q, semua) > max(roll*1.6, g*.45)] if len(q) else q; V.append(q); D.append(np.full(len(q), 9.)); I.append(np.zeros(len(q), int))
    V, D, I = np.vstack(V), np.concatenate(D), np.concatenate(I)
    vo, _, fo, ov, _, _ = delaunay_2d_cdt([Vector(v) for v in V], E, [], 0, 1e-7); X = A_([tuple(v) for v in vo]); src = A_([o[0] if o else 0 for o in ov]); D, I = D[src], I[src]
    f = A_([tuple(t) for t in fo]); f = f[masuk(X[f].mean(1))]
    P = M.ke3(X); N = normal(P); B = M.ke3(semua); keluar = B-M.ke3(semua+NN*.006); keluar /= np.linalg.norm(keluar, axis=1, keepdims=True)
    c = np.clip((roll-D)/roll, 0, 1); lip = c > 0; P = P+N*(off-roll*(1-np.sqrt(1-c**2)))[:, None]; N = N*np.sqrt(1-(c*.97)**2)[:, None]+keluar[I]*(c*.97)[:, None]*lip[:, None]
    if bibir:                                                 # bibir panel ke arah dalam
        nB = normal(B); t = len(P); P = np.vstack([P, B+nB*(off-roll), B+nB*(off-roll-bibir)]); N = np.vstack([N, keluar, keluar]); fl = []
        for a, b in E: fl += [(t+a, t+b, t+nb+b), (t+a, t+nb+b, t+nb+a)]
        f = np.vstack([f, A_(fl)])
    if sg < 0: P = P*A_([1, -1, 1]); N = N*A_([1, -1, 1])
    fn = np.cross(P[f[:, 1]]-P[f[:, 0]], P[f[:, 2]]-P[f[:, 0]]); bal = (fn*N[f].sum(1)).sum(1) < 0; f[bal] = f[bal][:, ::-1]
    me = bpy.data.meshes.new('sigra'); me.from_pydata(P.tolist(), [], f.tolist()); o = link('sigra', me, m, G)
    me.polygons.foreach_set('use_smooth', [True]*len(f)); me.normals_split_custom_set_from_vertices((N/np.linalg.norm(N, axis=1, keepdims=True)).tolist()); return o

# ------------------------------------------------------------------ bahan
def bahan(nama, col, rough=.3, metal=0, coat=0, emit=0, gelap=False, spec=.5):
    k = ('sigra_'+nama, col, rough, metal, coat, emit)
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new('sigra_'+nama); m.use_nodes = True; t = m.node_tree; n = t.nodes['Principled BSDF']; b = n.inputs
    b['Base Color'].default_value = (*lin(col), 1); b['Roughness'].default_value = rough; b['Metallic'].default_value = metal; b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .025; b['Specular IOR Level'].default_value = spec
    if emit: b['Emission Color'].default_value = (*lin(col), 1); b['Emission Strength'].default_value = emit
    if gelap:                                                 # sisi dalam panel dicat hitam
        g = t.nodes.new('ShaderNodeNewGeometry'); d = t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.012, .012, .014, 1); x = t.nodes.new('ShaderNodeMixShader')
        t.links.new(g.outputs['Backfacing'], x.inputs[0]); t.links.new(n.outputs[0], x.inputs[1]); t.links.new(d.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], t.nodes['Material Output'].inputs[0])
    lib._m[k] = m; return m

def kaca(nama, warna, kilap=1.5):
    """kaca tipis: tembus dengan warna + pantulan, tanpa pembiasan sehingga bersih dari bintik"""
    k = ('sigra_kaca_'+nama, warna, kilap)
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new('sigra_kaca_'+nama); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; o = N('ShaderNodeOutputMaterial'); x = N('ShaderNodeMixShader'); a = N('ShaderNodeBsdfTransparent'); b = N('ShaderNodeBsdfGlossy'); f = N('ShaderNodeFresnel')
    a.inputs[0].default_value = (*lin(warna), 1); b.inputs['Roughness'].default_value = .015; f.inputs[0].default_value = kilap
    t.links.new(f.outputs[0], x.inputs[0]); t.links.new(a.outputs[0], x.inputs[1]); t.links.new(b.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0]); lib._m[k] = m; return m

# ------------------------------------------------------------------ bentuk bantu
def bubut(prof, m, G, n=96, geser=None, smooth=35):
    """putar profil (r, y) mengelilingi sumbu y; geser(i, j) mengubah r"""
    vs = [((r+(geser(i, j) if geser else 0))*math.sin(2*math.pi*i/n), y, (r+(geser(i, j) if geser else 0))*math.cos(2*math.pi*i/n)) for i in range(n) for j, (r, y) in enumerate(prof)]; k = len(prof)
    return mesh(vs, [(i*k+j, i*k+j+1, ((i+1) % n)*k+j+1, ((i+1) % n)*k+j) for i in range(n) for j in range(k-1)], m, G, smooth)

def pita(v, bawah, atas, m, G, off=0, halus=True, sg=0, M=KEL, **k):
    """panel tipis di antara dua garis; sg 0 = simetris melintang, garis mulai dari tengah (y=0)"""
    a, b = K(v, bawah, halus), K(v, atas, halus); T = kembar(gabung(b, a[::-1])) if sg == 0 else gabung(b, a[::-1])
    return panel(M, T, m, G, off=off, sg=sg or 1, **{**dict(bulat=.002, roll=.003, g=.02), **k})

def ikut(P, r, m, G, sg=1, cyc=False):
    c = selang([Vector((p[0], sg*p[1], p[2])) for p in P], [r]*len(P), m, G, 3); c.data.splines[0].use_cyclic_u = cyc; return c

def logo(G, loc, s, rotz, m, hitam):
    """emblem: cincin oval krom + tanda D bergaya"""
    H = empty(loc, rotz, s, G); n = 64; e = [(1.20*math.cos(2*math.pi*i/n), 0, 1.05*math.sin(2*math.pi*i/n)) for i in range(n)]
    c = selang([Vector(p) for p in e], [.085]*n, hitam, H); c.data.splines[0].use_cyclic_u = True
    mesh([(0, .02, 0)]+e, [(0, 1+i, 1+(i+1) % n) for i in range(n)], hitam, H)
    # tanda D: dua bulan sabit bertumpuk dengan celah miring di tengah
    for s_ in (1, -1):
        def lk(rx, rz, dasar, miring):
            a = [math.pi*i/24 for i in range(25)]; q = [(rx*math.cos(t), max(dasar, rz*math.sin(t))) for t in a]; q += [(-rx*.96+2*rx*.96*i/12, dasar) for i in range(1, 12)]; return [(s_*x, s_*z+miring*s_*x) for x, z in q]
        O, I = lk(1.12, .97, .045, .06), lk(.76, .66, .225, .06); k = len(O); V = [(x, y, z) for y in (-.12, .0) for Q in (O, I) for x, z in Q]
        o = mesh(V, [f for i in range(k) for j in ((i+1) % k,) for f in ((i, j, k+j, k+i), (i, j, 2*k+j, 2*k+i), (k+i, k+j, 3*k+j, 3*k+i))], m, H); bev(o, .02, 2)
    return H

# ------------------------------------------------------------------ roda
def roda(W_, B):
    """velg 14 inci dua warna, lima palang berpilin; muka luar = +y"""
    kr, ht, kt = B['poles'], B['velg'], B['karet']
    prof = [(.196, -.085), (.232, -.092), (.272, -.090), (.297, -.078), (.309, -.066), (.3145, -.052), (.315, -.036), (.307, -.034), (.307, -.027), (.315, -.025), (.3155, -.006), (.307, -.004), (.307, .004), (.3155, .006), (.315, .025), (.307, .027), (.307, .034), (.315, .036), (.3145, .052), (.309, .066), (.297, .078), (.272, .090), (.262, .0905), (.258, .0935), (.236, .0935), (.232, .090), (.205, .084), (.196, .074)]
    alur = {4, 5, 18, 19}; tengah = {9, 10, 13, 14}
    bubut(prof, kt, W_, 288, lambda i, j: -.008 if (j in alur and i % 6 < 1) else -.004 if (j in tengah and (i+3) % 8 < 1) else 0, 25)
    bubut([(.185, -.075), (.176, -.03), (.180, .055), (.188, .072), (.199, .078)], ht, W_, 96); bubut([(.186, .072), (.189, .081), (.200, .084), (.2045, .080)], kr, W_, 128)
    for r, h, y, c in ((.128, .012, -.012, 'cakram'), (.06, .06, -.02, 'velg')): cyl(r, h, (0, y, 0), B[c], W_, .002, (-90, 0, 0), 64)
    box((.075, .05, .10), (-.098, -.012, -.05), B['velg'], W_, .012)
    def palang(a0, pilin, w0, w1, r0, r1, m, muka, lif=0):
        n = 14; V, U = [], []
        for i in range(n+1):
            u = i/n; r = r0+(r1-r0)*u; a = a0+pilin*u**1.25; w = (w0+(w1-w0)*u**1.6)/2; y = .072-.030*(1-u)**2+lif
            for s, d in ((-1, 0), (-.72, .009), (.72, .009), (1, 0), (.8, -.035), (-.8, -.035)): b = a+s*w/r; V.append((r*math.sin(b), y+d-(.006 if muka and s > 0 else 0), r*math.cos(b)))
            if muka:
                for s in (-.66, .30): b = a+s*w/r; U.append((r*math.sin(b), y+.0105-(.006 if s > 0 else .0)*0-(.0045 if s > 0 else 0), r*math.cos(b)))
        mesh(V, [(6*i+j, 6*i+(j+1) % 6, 6*i+6+(j+1) % 6, 6*i+6+j) for i in range(n) for j in range(6)]+[tuple(range(6)), tuple(6*n+j for j in range(6))], m, W_, 30)
        if muka: mesh(U, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], muka, W_, 60)
    for k in range(5):
        a = 2*math.pi*k/5; palang(a, .42, .042, .092, .030, .191, ht, kr); palang(a+.60, .30, .022, .036, .034, .190, ht, None, -.008)
        # kaki poles di bibir velg, di ujung palang kedua
        b = a+.90; P = [(math.sin(b+d)*r, y, math.cos(b+d)*r) for r, d, y in ((.190, -.13, .0745), (.190, .20, .0745), (.150, .03, .066), (.150, -.06, .066))]; mesh(P, [(0, 1, 2, 3)], kr, W_)
    cyl(.036, .030, (0, .030, 0), ht, W_, .006, (-90, 0, 0), 40); bubut([(.0285, .058), (.0295, .0635), (.026, .0645), (.0245, .060)], kr, W_, 48)
    for k in range(4): a = 2*math.pi*(k+.5)/4; cyl(.0085, .02, (.052*math.sin(a), .032, .052*math.cos(a)), B['krom'], W_, .002, (-90, 0, 0), 6)

# ------------------------------------------------------------------ interior
def kabin(G, B):
    j, p, d = B['jok'], B['jokm'], B['dasbor']
    box((3.1, 1.36, .10), (-.35, 0, .27), B['hitam'], G, .02)
    def jok(x, y, z, w, h=.56, sandar=13, kepala=True):
        J = empty((x, y, z), 0, 1, G); box((.50, w, .15), (0, 0, 0), j, J, .05); box((.38, w*.52, .02), (.0, 0, .145), p, J, .01)
        S_ = empty((-.22, 0, .10), 0, 1, J); S_.rotation_euler[1] = -math.radians(sandar); box((.13, w, h), (0, 0, 0), j, S_, .05); box((.02, w*.5, h*.72), (.064, 0, h*.12), p, S_, .008)
        for q in ((-1, 1) if w > .8 else (0,)):
            box((.09, .25, .16), (0, q*w*.27, h+.05), j, S_, .04); [cyl(.007, .08, (0, q*w*.27+e, h-.01), B['krom'], S_, 0, n=12) for e in (-.05, .05)]
    for y in (-.36, .36): jok(.02, y, .46, .50)
    jok(-.78, 0, .50, 1.22); jok(-1.50, 0, .56, 1.06, .46, 8)
    hull([(x, y, z) for x, z in ((.93, .97), (.62, .99), (.55, .90), (.60, .66), (.95, .60)) for y in (-.65, .65)], d, G, .03)
    box((.03, .26, .15), (.555, 0, .90), B['layar'], G, .008, (0, -12, 0)); box((.02, .22, .11), (.542, 0, .92), B['layar2'], G, .004, (0, -12, 0))
    hull([(x, y, z) for x, z in ((.72, .99), (.56, 1.01), (.58, .93)) for y in (-.53, -.21)], d, G, .02)
    S_ = empty((.44, -.37, .91), 0, 1, G); S_.rotation_euler[1] = math.radians(-24)          # setir di kanan
    c = selang([Vector((0, .17*math.cos(2*math.pi*i/40), .17*math.sin(2*math.pi*i/40))) for i in range(40)], [.014]*40, B['hitam'], S_); c.data.splines[0].use_cyclic_u = True
    box((.05, .12, .09), (.012, 0, -.045), B['hitam'], S_, .02); [box((.022, .15, .03), (.012, s*.085, -.015), B['hitam'], S_, .008) for s in (-1, 1)]; box((.022, .035, .14), (.012, 0, -.15), B['hitam'], S_, .008); cyl(.022, .3, (.03, 0, 0), B['hitam'], S_, 0, (0, 90, 0), 20)
    box((.02, .20, .055), (.26, 0, 1.36), B['hitam'], G, .012)

# ------------------------------------------------------------------ mobil
def sigra(loc=(0, 0, 0), rot=0, scale=1, color=None, parent=None, steer=0, plate='SIGRA', lights=0, atap='hitam'):
    """color None = putih; atap 'hitam' (dua warna, versi 2026) atau 'bodi' (sewarna bodi)"""
    G = empty(loc, rot, scale, parent); lp = lights
    cat = bahan('cat', color or '#E2E5E9', .20, 0, 1, gelap=True); pn = bahan('piano', '#07080A', .10, 0, 1, gelap=True); sat = bahan('satin', '#14161A', .42); atp = pn if atap == 'hitam' else cat
    B = dict(hitam=bahan('hitam', '#0B0C0E', .6), krom=bahan('krom', '#F1F4F7', .10, .55, 1), poles=bahan('poles', '#DDE1E6', .20, .45, .6), velg=bahan('velg', '#101216', .22, .2, .8), karet=bahan('karet', '#17181B', .78), cakram=bahan('cakram', '#8D939B', .32, .9),
             jok=bahan('jok', '#626976', .8), jokm=bahan('jokm', '#D0222B', .75), dasbor=bahan('dasbor', '#3A3F48', .55), layar=bahan('layar', '#050608', .15), layar2=bahan('layar2', '#1D3F6E', .3, 0, 0, .2))
    kr, ht = B['krom'], B['hitam']; mer = bahan('lismerah', '#D8101C', .25, 0, 1); klam = kaca('mika', '#F6FAFF', 1.45); krl = bahan('kromlampu', '#E4E9EF', .14, .55, .6); led = bahan('led', '#F4F8FF', .2, 0, 1, .9+3*lp)
    SG = (1, -1)

    # ---- garis bersama
    kap_dpn = K('f', [(0, .806), (.14, .812), (.30, .829), (.43, .851), (.527, .871)], True)                      # tepi depan kap
    lmp_atas = K('t', [(1.770, .540), (1.715, .580), (1.645, .626), (1.575, .662), (1.50, .690)], True); lmp_atas = gabung(kap_dpn[-1:], lmp_atas)
    kap_smp = K('t', [(1.50, .690), (1.30, .706), (1.08, .706), (.885, .690)], True); sudut = kap_smp[-1:]
    lmp_dlm = K('f', [(.527, .871), (.505, .772)]); lmp_bwh = gabung(K('f', [(.505, .772), (.632, .712)]), K('f', [(.632, .712), (.715, .768)]))
    lmp_blk = gabung(lmp_bwh[-1:], K('s', [(1.655, .845), (1.50, .945)], True), lmp_atas[-1:])
    rail = gabung(sudut, K('t', [(.885, .690), (.62, .645), (.34, .600), (.13, .574), (-.08, .574), (-.40, .587), (-.85, .612), (-1.24, .645), (-1.50, .664), (-1.63, .672)], True)[1:])
    rl = lambda x, d=0: (x, float(np.interp(-x, -rail[:, 0], rail[:, 2]))-d)                                                 # titik di garis atap, d di bawahnya
    sab = lambda x, o=0: SABUK(x)-.028+o
    lkg = lambda w, a0, a1, r=AR: [(w+r*math.cos(math.radians(a0+(a1-a0)*i/30)), R+r*math.sin(math.radians(a0+(a1-a0)*i/30))) for i in range(31)]
    zs = .285                                                 # tepi bawah pintu
    # ---- kap dan atap
    panel(ATP, kembar(gabung(kap_dpn, lmp_atas[1:], kap_smp[1:], K('t', [(.885, .690), (.965, .45), (1.005, .22), (1.015, 0)], True)[1:])), cat, G, g=.028)
    kd_smp = K('t', [(.905, .640), (.52, .586), (.20, .535), (.075, .508)], True); kd_ats = K('t', [(.075, .508), (.115, .30), (.13, 0)], True); kd_bwh = K('t', [(1.0, 0), (.99, .22), (.95, .45), (.905, .640)], True)
    pin = K('r', [(.555, 1.448), (.40, 1.475), (.20, 1.487), (0, 1.490)], True)                                             # tepi pintu belakang di atap
    panel(ATP, kembar(gabung(kd_ats[::-1], kd_smp[::-1][1:], sudut, rail[1:], pin)), atp, G, g=.03)
    panel(ATP, kembar(gabung(K('t', [(1.012, 0), (1.002, .22), (.962, .45), (.888, .680)], True), kd_bwh[::-1])), ht, G, off=-.008, g=.03, roll=.003)
    panel(ATP, kembar(gabung(kd_bwh, kd_smp[1:], kd_ats[1:])), kaca('depan', '#EDF2F4'), G, off=-.004, g=.022, bibir=.006, roll=.003)
    fr = gabung(kd_bwh, kd_smp[1:], kd_ats[1:]); dl = lambda a: K('t', a, True)                                              # bingkai hitam kaca depan
    panel(ATP, kembar(fr), bahan('frit', '#060708', .3, 0, 0), G, [kembar(gabung(dl([(.925, 0), (.915, .22), (.875, .43), (.835, .555)]), dl([(.835, .555), (.52, .532), (.22, .488), (.135, .462)])[1:], dl([(.135, .462), (.165, .28), (.178, 0)])[1:]))], off=-.012, bibir=0, g=.03, roll=.001)

    for sg in SG:
        P = lambda T, m, hol=(), **k: panel(KEL, gabung(*T) if isinstance(T, (list, tuple)) else T, m, G, hol, sg=sg, **k); S = lambda p, h=False: K('s', p, h)
        # ---- samping: garis pintu
        d1 = S([(.885, 1.024), (.868, .98), (.845, .85), (.842, .60), (.835, .40), (.815, zs)], True); d2 = S([rl(-.205), (-.215, 1.10), (-.222, .70), (-.222, zs)], True)
        d3b = S(lkg(RW, 62, -4, AR+.028)); d3 = gabung(S([rl(-1.020), (-1.085, 1.30), (-1.165, 1.12), (-1.195, .98), (-1.175, .85), (-1.12, .73), (-1.0795, .6594)], True), d3b[:1])
        sb = lambda a, b, o=0: S([(x, sab(x, o)) for x in np.linspace(a, b, 14)])
        # spatbor depan
        P([sudut, kap_smp[::-1][1:], lmp_blk[::-1][1:-1], K('f', [(.715, .768)]), S([(1.73, .74), (1.665, .655), (1.560, .580)], True), S(lkg(FW, 42, 186)), S([(.90, zs), (.815, zs)]), d1[::-1][1:]], cat)
        # pintu depan: kulit bawah + bingkai hitam atas
        c1 = lambda T, lo, hi: T[(T[:, 2] <= hi) & (T[:, 2] >= lo)]
        P([sb(.862, -.216), c1(d2, zs-.01, sab(-.216)), S([(-.222, zs), (.815, zs)]), c1(d1, zs-.01, sab(.86))[::-1]], cat)
        jd = gabung(S([(.60, 1.070), (.625, 1.095), rl(.45, .078), rl(.25, .070), rl(.10, .058), rl(-.04, .050), rl(-.135, .048)], True), S([rl(-.135, .048), (-.142, 1.120)]), S([(-.142, 1.120), (.20, 1.095), (.60, 1.070)], True))
        P([sb(.862, -.216), c1(d2, sab(-.216), 2)[::-1], rail[(rail[:, 0] > -.205)][::-1]], atp, [jd]); P(jd, kaca('samping', '#BAC5CA'), off=-.012, bibir=.0, roll=.002, gap=-.004)
        # pintu tengah
        P([sb(-.226, -1.168), c1(d3, 0, sab(-1.17)), d3b[1:], S([(-.885, zs), (-.222, zs)]), c1(d2, zs-.01, sab(-.22))[::-1]], cat)
        jt = gabung(S([(-.295, 1.128), rl(-.290, .048), rl(-.60, .048), rl(-.965, .050)]), S([rl(-.965, .050), (-1.02, 1.31), (-1.095, 1.182)], True), S([(-1.095, 1.182), (-.70, 1.150), (-.295, 1.128)], True))
        P([sb(-.226, -1.158), c1(d3, sab(-1.16), 2)[::-1], rail[(rail[:, 0] <= -.21) & (rail[:, 0] > -1.02)][::-1], c1(d2, sab(-.22), 2)], atp, [jt]); P(jt, kaca('samping', '#BAC5CA'), off=-.012, bibir=0, roll=.002, gap=-.004)
        P([S([(-.845, 1.150), rl(-.815, .046)]), S([rl(-.785, .046), (-.812, 1.150)])], sat, off=-.006, bibir=.004, bulat=.001, roll=.002)
        # panel belakang (D-pilar) + kaca kecil
        lb = gabung(K('r', [(.612, 1.105), (.668, 1.112)]), S([(-1.80, 1.085), (-1.745, 1.040), (-1.760, .90), (-1.820, .775)], True))
        jk = gabung(S([(-1.115, 1.425), (-1.24, 1.405), (-1.42, 1.372), (-1.565, 1.300), (-1.600, 1.262), (-1.57, 1.225)], True), S([(-1.57, 1.225), (-1.42, 1.196), (-1.215, 1.186)], True), S([(-1.215, 1.186), (-1.16, 1.31), (-1.115, 1.425)], True))
        jkf = gabung(S([(-1.066, 1.455), (-1.24, 1.433), (-1.44, 1.394), (-1.600, 1.312), (-1.645, 1.262), (-1.605, 1.200)], True), S([(-1.605, 1.200), (-1.42, 1.166), (-1.193, 1.156)], True), S([(-1.193, 1.156), (-1.12, 1.30), (-1.066, 1.455)], True))
        pjb = K('r', [(.555, 1.448), (.585, 1.33), (.605, 1.20), (.612, 1.105)], True)
        P([rail[(rail[:, 0] <= -1.02)], pjb[1:], lb[1:], S([(-1.820, .775), (-1.76, .66), (-1.655, .560), (-1.575, .500)], True), S(lkg(RW, 149, 62)), S(lkg(RW, 62, 62, AR+.028)), d3[::-1]], cat, [jkf])
        P(jkf, pn if atap == 'hitam' else sat, [jk], off=-.001, bibir=.012); P(jk, kaca('samping', '#BAC5CA'), off=-.006, bibir=0, roll=.002, gap=-.004)
        # lapisan dalam pintu: menutup celah supaya cahaya tidak bocor ke kabin
        P([sb(.80, -1.10), S([(-1.10, .75), (-.84, .30), (.76, .30)])], B['dasbor'], off=-.040, bibir=0, g=.05); P(S([(-.165, 1.05), rl(-.165, .02), rl(-.265, .02), (-.265, 1.05)]), ht, off=-.030, bibir=0, g=.04)
        P(S([rl(-.985, .03), (-1.10, 1.10), (-1.20, 1.12), rl(-1.075, .03)]), ht, off=-.030, bibir=0, g=.04)
        # kaki bodi (side skirt)
        P([S([(.90, zs), (-.885, zs)]), S([(-.895, .235), (-.86, .170), (.80, .170), (.898, .235)])], cat, off=.004); pita('s', [(.80, .150), (-.86, .150)], [(.80, .172), (-.86, .172)], ht, G, off=-.012, sg=sg, halus=False)
        P([S(lkg(RW, 62, -4, AR+.024)), S(lkg(RW, -5, 63, AR+.001))], cat, off=-.004, roll=.002, gap=.001, bulat=.001)
        # gagang pintu hitam + tutup bensin (kiri)
        for x, z in ((-.10, .955), (-1.045, .998)):
            Q = [titik('s', x+dx, z+.004-.03*dx, o, sg)[0] for dx, o in ((.100, .004), (.092, .022), (.05, .031), (0, .033), (-.05, .031), (-.092, .022), (-.100, .004))]
            selang(catmull(Q, 8), [.0150]*49, pn if atap == 'hitam' else cat, G); P(S([(x+.070*math.cos(a), z-.004+.027*math.sin(a)-.002*math.cos(a)) for a in np.linspace(0, 2*math.pi, 30)[:-1]]), bahan('cekung', '#8F959C' if not color else color, .4, 0, .5), off=.0012, bibir=0, roll=.001, g=.012)
        if sg > 0: c = S([(-1.415+.075*math.copysign(abs(math.cos(a))**.6, math.cos(a)), .925+.068*math.copysign(abs(math.sin(a))**.6, math.sin(a))) for a in np.linspace(0, 2*math.pi, 48)[:-1]]); ikut(c+normal(c)*-.0005, .0022, ht, G, 1, True)
        # ---- spion
        p0, _ = titik('s', .655, 1.075, 0, sg); M_ = empty((.665, sg*.875, 1.118), 0, 1, G); M_.rotation_euler = (math.radians(sg*4), 0, math.radians(-sg*10))
        V = [];                                                 # rumah spion: superelips meruncing ke luar
        for i in range(25):
            f = math.pi*i/24
            for k in range(40):
                a = 2*math.pi*k/40; u = -math.cos(f); sp = lambda t, e: math.copysign(abs(t)**e, t); r = math.sin(f)**.55; w = 1-.22*max(0, u)-.10*max(0, -u); cx = sp(math.cos(a), .8); V.append(((.075 if cx > 0 else .035)*cx*r*w, sg*(.118*u), .070*sp(math.sin(a), .8)*r*w+.008*u))
        mesh(V, [(i*40+k, i*40+(k+1) % 40, (i+1)*40+(k+1) % 40, (i+1)*40+k) for i in range(24) for k in range(40)], pn if atap == 'hitam' else cat, M_, 180, 1e-5)
        kotak_ = [(-.0365-.0006*(1-abs(a)), sg*(.004+.098*a), .052*b+.006*a) for a, b in ((-.92, -.7), (-.8, -.95), (.75, -.78), (.95, -.5), (.95, .55), (.75, .82), (-.8, .95), (-.92, .7))]; mesh(kotak_, [tuple(range(8))], bahan('cermin', '#C8D6DE', .03, 1), M_)
        selang([Vector((.066-.03*(i/10)**2*1.2, sg*(-.03+.135*i/10), -.012+.006*i/10)) for i in range(11)], [.0065]*11, krl, M_, 4); hull([Vector((x, sg*y, z)) for x in (.63, .70) for y, z in ((.765, 1.035), (.752, 1.085), (.84, 1.07), (.84, 1.095))], pn, G, .008)

        # ---- lampu depan
        lamp = gabung(lmp_atas, lmp_blk[::-1][1:], lmp_bwh[::-1][1:], lmp_dlm[::-1][1:-1])
        panel(KEL, lamp, bahan('smoke', '#5B636D', .20, .6, .5), G, off=-.055, bibir=0, sg=sg, gap=.001); panel(KEL, lamp, klam, G, off=0, bibir=0, sg=sg, g=.03)
        ikut(lamp-normal(lamp)*.006, .0045, pn, G, sg, True)
        Fz = lambda q, m, o, **k: panel(KEL, gabung(*[K(v, p) for v, p in q]), m, G, off=o, sg=sg, **{**dict(bibir=.02, bulat=.004, roll=.003, g=.014), **k})
        for a, b in ((0, .055), (.066, .118)):                    # dua ruang LED
            Fz([('f', [(.543+a, .858+a*.50), (.534+a, .806+a*.10), (.534+b, .806+b*.10), (.543+b, .858+b*.50)])], krl, -.032); Fz([('f', [(.551+a, .846+a*.46), (.546+a, .818+a*.16), (.526+b, .818+b*.16), (.531+b, .846+b*.46)])], led, -.026, bibir=0)
        Fz([('f', [(.528, .796), (.700, .816)]), ('s', [(1.66, .876)]), ('s', [(1.66, .866)]), ('f', [(.700, .804), (.526, .786)])], krl, -.018, bibir=.03, bulat=.001, roll=.002)                        # bilah pemisah
        Fz([('f', [(.670, .925), (.672, .850)]), ('s', [(1.70, .880), (1.60, .920)])], krl, -.040)
        Fz([('f', [(.532, .772), (.632, .728), (.690, .772), (.690, .796)])], bahan('reflektor', '#DDE3E9', .22, .9), -.040); p, n = titik('f', .628, .762, -.034, sg); ball(.021, p, bahan('sein', '#FF8A12', .2, 0, 1, .35+lp), G, 3); Fz([('f', [(.655, .746), (.690, .776), (.690, .786), (.655, .778)])], bahan('sein', '#FF8A12', .2, 0, 1, .35+lp), -.036, bibir=0)
        # ---- rumah foglamp
        fg = K('f', [(.640, .527), (.752, .600), (.758, .352), (.655, .468)]); P(fg, pn, off=-.036, bibir=0, gap=0, bulat=.008); fgi = K('f', [(.668, .512), (.737, .566), (.741, .400), (.676, .474)])
        P(fg, pn, [fgi], off=.004, bibir=.03, bulat=.006, roll=.006); p, n = titik('f', .706, .515, -.012, sg); q = n.to_track_quat('Y', 'Z').to_euler(); Q = empty(p, 0, 1, G); Q.rotation_euler = q
        bubut([(.044, -.03), (.046, .006), (.042, .013), (.037, .010), (.034, -.004)], kr, Q, 48); cyl(.036, .006, (0, -.020, 0), krl, Q, 0, (-90, 0, 0), 40); ball(.036, (0, -.004, 0), klam, Q, 4, (1, .35, 1)); ball(.014, (0, -.008, 0), led, Q, 3)
        p, n = titik('f', .665, .372, .0005, sg); o = cyl(.0105, .0016, p, bahan('sensor', '#C9CDD2', .4), G, .0005, n=28); o.rotation_euler = n.to_track_quat('Z', 'Y').to_euler(); c = [p+(n.orthogonal().normalized()*math.cos(a)+n.cross(n.orthogonal().normalized())*math.sin(a))*.0135 for a in np.linspace(0, 2*math.pi, 25)[:-1]]; ikut([(a.x, a.y, a.z) for a in c], .0012, ht, G, 1, True)

        # ---- lampu belakang luar
        LB = gabung(lb[:-1], K('s', [(-1.820, .775)]), K('r', [(.690, .757), (.612, .752)]), K('r', [(.612, .752), (.614, .93), (.612, 1.100)]))
        mb, ml = bahan('dasarmerah', '#3A0306', .3, .2, .5), kaca('merah', '#D8141E', 1.5); nl = bahan('nyala', '#FF1420', .25, 0, 1, .7+2.5*lp)
        P(LB, mb, off=-.040, bibir=0, gap=.001); P(LB, ml, off=0, bibir=0, g=.03); ikut(LB-normal(LB)*.006, .004, pn, G, sg, True)
        rr = lambda q: gabung(*[K(v, p) for v, p in q])
        P(rr([('r', [(.622, 1.085), (.70, 1.078)]), ('s', [(-1.775, 1.055), (-1.768, 1.035)]), ('r', [(.70, 1.056), (.622, 1.062)])]), nl, off=-.016, bibir=.012, bulat=.002, roll=.002, g=.014)
        P(rr([('r', [(.622, 1.010), (.72, 1.008)]), ('s', [(-1.785, .985), (-1.785, .965)]), ('r', [(.72, .987), (.622, .990)])]), nl, off=-.016, bibir=.012, bulat=.002, roll=.002, g=.014)
        P(rr([('s', [(-1.770, 1.02), (-1.775, .90), (-1.825, .80)]), ('s', [(-1.845, .80), (-1.795, .90), (-1.790, 1.02)])]), nl, off=-.016, bibir=.012, bulat=.002, roll=.002, g=.014)
        ch = rr([('r', [(.626, .945), (.715, .945), (.712, .815), (.626, .810)])]); P(ch, bahan('mikabening', '#B9C2C9', .15, .7, 1), off=.0025, bibir=.004, bulat=.008); P(ch, klam, off=.006, bibir=.004, bulat=.008)
        P(rr([('r', [(.640, .884), (.700, .884), (.699, .872), (.640, .872)])]), krl, off=.0045, bibir=0, bulat=.001, roll=.001); p, n = titik('r', .668, .843, .003, sg); ball(.013, p, bahan('sein', '#FF8A12', .2, 0, 1, .35+lp), G, 3, (.5, 1, 1))
        # sisi dalam di pintu bagasi
        lt = rr([('r', [(.600, 1.092), (.33, 1.076)]), ('r', [(.265, .978), (.600, .966)])]); P(lt, mb, off=-.030, bibir=0, gap=.001); P(lt, ml, off=.002, bibir=.02); ikut(lt-normal(lt)*.004, .0035, pn, G, sg, True)
        for a in (1.060, 1.000): P(rr([('r', [(.590, a+.010), (.35-(1.06-a)*.6, a+.004), (.35-(1.06-a)*.6, a-.012), (.590, a-.012)])]), nl, off=-.012, bibir=.012, bulat=.001, roll=.002, g=.014)

        # ---- roda
        for wx in (FW, RW):
            W_ = empty((0, 0, 0), 0, 1, empty((wx, sg*.712, R), (steer if wx > 0 else 0)+(0 if sg > 0 else 180), 1, G)); WHEELS.setdefault(G.name, []).append((W_, sg)); roda(W_, B)
            T = [(wx+AR*1.03*math.cos(math.radians(a)), R+AR*1.03*math.sin(math.radians(a))) for a in range(-12, 193, 8)]                                   # liner spatbor
            mesh([(x, sg*y, z) for x, z in T for y in (.35, .775)]+[(wx, sg*.35, R)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(T)-1)]+[(2*i, 2*i+2, 2*len(T)) for i in range(len(T)-1)], ht, G, 60)
            hull([(wx-AR-.012-dx, sg*y, z) for dx in (0, .012) for y in (.60, .79) for z in (.15, .30)], ht, G, .004)                      # karet lumpur

    # ---- bumper depan
    gr = [(.505, .772), (.607, .708), (.485, .535), (.640, .527)]; hb = gabung(K('f', [(.640, .527), (.752, .600), (.758, .352), (.655, .468), (.478, .455), (.470, .400), (.612, .288), (.40, .278), (0, .276)]))
    luar = gabung(K('s', lkg(FW, 42, -9)), K('s', [(1.640, .205), (1.75, .200)]), K('f', [(.74, .200), (.55, .196), (0, .192)]))
    kiri = gabung(hb[::-1], K('f', [(.640, .527), (.485, .535), (.607, .708), (.632, .712)])[1:], lmp_bwh[lmp_bwh[:, 1] > .634], K('s', [(1.73, .74), (1.665, .655), (1.560, .580)], True), luar[1:])
    panel(KEL, kembar(kiri), cat, G, bulat=.007, roll=.008, bibir=.05)
    pita('f', [(0, .165), (.60, .165), (.72, .172)], [(0, .195), (.55, .199), (.74, .203)], ht, G, off=-.018)
    hit = gabung(kap_dpn, lmp_dlm[1:], K('f', [(.505, .772), (.607, .708), (.485, .535), (.640, .527), (.70, .55), (.70, .43), (.478, .455), (.470, .400), (.612, .288), (0, .276)])[1:]); panel(KEL, kembar(hit), ht, G, off=-.050, gap=-.004, bibir=0)
    # grille: papan hitam mengilap, lis merah, bilah satin
    gb = lambda y, z0: z0+.085*(y/.5)**1.7
    pita('f', [(0, .722), (.16, .730), (.33, .748), (.505, .776)], [(0, .803), (.14, .809), (.30, .826), (.42, .845), (.517, .862)], pn, G, off=-.004, roll=.006, bulat=.004)
    for s in SG: ikut(K('f', [(.118, .726), (.25, .737), (.38, .754), (.500, .774)], True, .002), .0055, mer, G, s)
    for i in range(6):
        z = .690-.0305*i; e = np.interp(z+.05, [.535, .708, .772], [.482, .604, .52]); yy = np.linspace(0, e, 9); pita('f', [(y, z-.0085+.050*(y/.55)**1.7) for y in yy], [(y, z+.0085+.050*(y/.55)**1.7) for y in yy], sat, G, off=-.014-.001*i, bibir=.035, roll=.0035, bulat=.001)
    pita('f', [(0, .455), (.30, .455), (.478, .457), (.655, .470)], [(0, .533), (.30, .533), (.485, .533), (.650, .529)], pn, G, off=.006, bibir=.03, roll=.010, bulat=.003); ikut(K('f', [(-.66, .503), (0, .500), (.66, .503)], True, .0065), .0028, B['velg'], G)
    for z, e in ((.375, .485), (.330, .545)): pita('f', [(0, z-.008), (e, z-.006)], [(0, z+.008), (e, z+.010)], sat, G, off=-.020, bibir=.03, halus=False)
    pita('f', [(0, .398), (.47, .400)], [(0, .456), (.478, .458)], pn, G, off=-.010, halus=False)
    p, n = titik('f', 0, .742, .012); logo(G, p, .066, 90, kr, ht)
    x = titik('f', 0, .46, 0)[0].x+.022; box((.016, .47, .135), (x, 0, .405), ht, G, .008); box((.012, .455, .12), (x+.007, 0, .4125), bahan('plat', '#F7F7F4', .45), G, .005); text(plate, .098, (x+.0138, 0, .437), bahan('tinta', '#0B0D12', .5), G, (90, 0, 90), .0008, 900, bevel=0)

    # ---- belakang: pintu bagasi, bumper, spoiler
    tb = gabung(pin[::-1], K('r', [(.555, 1.448), (.585, 1.33), (.605, 1.20), (.606, 1.105), (.606, .755), (.590, .60), (.560, .455)], True)[1:], K('r', [(.560, .455), (.30, .440), (0, .436)], True)[1:])
    kb = gabung(K('r', [(0, 1.452), (.30, 1.442), (.525, 1.415)], True), K('r', [(.525, 1.415), (.556, 1.30), (.580, 1.17), (.584, 1.118)], True)[1:], K('r', [(.584, 1.118), (.30, 1.104), (0, 1.100)], True)[1:])
    ltd = K('r', [(.600, .966), (.265, .978), (.33, 1.076), (.600, 1.092)])
    i0 = np.argmin(np.abs(tb[:, 2]-1.092)+9*(tb[:, 1] < .59)); i1 = np.argmin(np.abs(tb[:, 2]-.966)+9*(tb[:, 1] < .59)); tbl = gabung(tb[:i0], ltd[::-1], tb[i1+1:])
    panel(KEL, kembar(tbl), cat, G, [kembar(kb)], bulat=.005); panel(KEL, kembar(kb), kaca('belakang', '#BAC5CA'), G, off=-.005, bibir=0, g=.022)
    kbi = gabung(K('r', [(0, 1.425), (.30, 1.415), (.470, 1.385)], True), K('r', [(.470, 1.385), (.505, 1.29), (.528, 1.17)], True)[1:], K('r', [(.528, 1.17), (.30, 1.150), (0, 1.146)], True)[1:]); panel(KEL, kembar(kb), bahan('frit', '#060708', .3, 0, 0), G, [kembar(kbi)], off=-.013, bibir=0, roll=.001)
    bb = gabung(K('r', [(0, .436), (.30, .440), (.560, .455)], True)[1:], K('r', [(.560, .455), (.590, .60), (.606, .752)], True)[1:], K('r', [(.612, .752), (.690, .757)]), K('s', [(-1.820, .775)]), K('s', [(-1.820, .775), (-1.76, .66), (-1.655, .560), (-1.575, .500)], True)[1:], K('s', lkg(RW, 149, 190)), K('s', [(-1.64, .215), (-1.76, .208)]), K('r', [(.74, .208), (.55, .204), (0, .200)]))
    panel(KEL, kembar(bb), cat, G, bulat=.007, roll=.008, bibir=.05)
    pita('r', [(0, .288), (.45, .290), (.66, .300), (.735, .335)], [(0, .318), (.45, .320), (.66, .330), (.745, .358)], pn, G, off=.0015, bibir=.003); pita('r', [(0, .172), (.55, .172), (.72, .180)], [(0, .203), (.55, .207), (.74, .211)], ht, G, off=-.016)
    for s in SG: pita('r', [(.50, .345), (.68, .357)], [(.50, .366), (.68, .378)], bahan('reflek', '#C20E18', .2, 0, 1, .15), G, off=.002, sg=s, bibir=.003, halus=False); p, n = titik('r', .30, .385, .0006, s); o = cyl(.0105, .0016, p, bahan('sensor', '#C9CDD2', .4), G, .0005, n=28); o.rotation_euler = n.to_track_quat('Z', 'Y').to_euler()
    pita('r', [(0, .872), (.30, .878), (.575, .888)], [(0, .940), (.30, .945), (.588, .945)], pn if atap == 'hitam' else kr, G, off=.016, bibir=.02, roll=.009, bulat=.003); pita('r', [(0, .933), (.30, .937), (.575, .937)], [(0, .940), (.30, .944), (.582, .944)], B['poles'], G, off=.0185, bibir=.002, roll=.001, bulat=.0005)
    p, n = titik('r', 0, .918, .024); logo(G, p, .054, -90, kr, ht)
    p, n = titik('r', 0, .765, .004); bx = p.x; box((.014, .47, .135), (bx, 0, .698), ht, G, .008); box((.012, .455, .12), (bx-.006, 0, .7055), bahan('plat', '#F7F7F4', .45), G, .005); text(plate, .098, (bx-.0128, 0, .730), bahan('tinta', '#0B0D12', .5), G, (90, 0, -90), .0008, 900, bevel=0)
    for t, s_, y, z in (('SIGRA', .058, -.43, .585), ('1.2 R', .034, -.47, .538), ('DAIHATSU', .034, .43, .585)):
        p, n = titik('r', abs(y), z, .001, 1 if y > 0 else -1); o = text(t, s_, p, bahan('huruf', '#7E868F', .22, .6, .6), G, (90, 0, 0), .0025, 900, bevel=.0008); o.rotation_euler = (math.radians(90), 0, math.atan2(n.y, n.x)+math.pi/2)
    # spoiler atap + lampu rem ketiga
    V = []; nu = 41
    for i in range(nu):
        u = -1+2*i/(nu-1); y = .580*u; e = abs(u)**3
        for x, z in ((-1.60, .004), (-1.70, .010), (-1.80, .012), (-1.865, .006), (-1.875, -.006), (-1.86, -.016), (-1.78, -.018), (-1.70, -.020)):
            xx = x+.085*e*(1.9 if x < -1.75 else .6); zt = float(ATAS(max(x, -1.62)))-.085*y*y-.02*e+(-1.62-min(x, -1.62))*-.16; V.append((xx, y, zt+z-(.012*e)))
    mesh(V, [(8*i+k, 8*i+(k+1) % 8, 8*i+8+(k+1) % 8, 8*i+8+k) for i in range(nu-1) for k in range(8)]+[tuple(range(8)), tuple(8*(nu-1)+k for k in range(8))], atp, G, 40)
    zt = float(ATAS(-1.62))-.04; box((.010, .24, .016), (-1.872, 0, zt-.008), bahan('reflek', '#C20E18', .2, 0, 1, .15), G, .003)
    # wiper: dua di depan, satu di belakang
    for a, b in (((.955, -.42), (.80, .20)), ((.985, .10), (.845, .56))):
        n0_ = set(G.children); T = [titik('t', a[0]+(b[0]-a[0])*u, abs(a[1]+(b[1]-a[1])*u), .013, 1 if a[1]+(b[1]-a[1])*u >= 0 else -1)[0] for u in np.linspace(0, 1, 15)]; selang(T, [.0075]*4+[.0055]*11, ht, G); selang([v+Vector((-.004, 0, -.006)) for v in T[4:]], [.005]*11, B['karet'], G); ball(.017, T[0], ht, G, 3); [o.__setitem__('wiper', 1) for o in set(G.children)-n0_]
    T = [titik('r', abs(y), z, .012, 1 if y >= 0 else -1)[0] for y, z in zip(np.linspace(0, .33, 12), np.linspace(1.085, 1.155, 12))]; selang(T, [.010]*3+[.0065]*9, ht, G); ball(.022, T[0], ht, G, 3)
    # antena sirip hiu
    zt = float(ATAS(-1.30)); V = [];
    for i in range(17):
        u = i/16; h = .064*math.sin(math.pi*min(1, u*.94+.04))**.8*(.35+.65*u)*1.15; w = .026*math.sin(math.pi*(u*.90+.07))**.6
        for k in range(13): a = math.pi*k/12; V.append((-1.17-.17*u-.03*math.sin(a)*u, w*math.cos(a), zt-.006+max(.004, h)*math.sin(a)**.8+.02*(.5-u)))
    mesh(V, [(13*i+k, 13*i+k+1, 13*i+14+k, 13*i+13+k) for i in range(16) for k in range(12)]+[tuple(range(13)), tuple(16*13+k for k in range(13))], atp, G, 60)
    # ---- dalam dan kolong
    kabin(G, B); box((3.3, 1.10, .14), (0, 0, .175), ht, G, .02); box((.50, 1.0, .42), (1.62, 0, .20), ht, G, .02); box((.40, 1.0, .45), (-1.72, 0, .22), ht, G, .02); box((1.0, 1.2, .30), (1.35, 0, .50), ht, G, .02)
    for x in (FW, RW): cyl(.03, 1.4, (x, -.7, R), ht, G, 0, (-90, 0, 0), 16)
    return G
