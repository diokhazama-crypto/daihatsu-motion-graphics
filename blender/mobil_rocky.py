"""Daihatsu Rocky (facelift, paket ADS, kuning atap hitam) untuk Seri Sales. 1 satuan = 1 meter, depan = +X, sama seperti car().
Ukuran asli: 4030 x 1710 x 1635 mm, jarak sumbu roda 2525 mm, ban 205/60 R17.

Pakai : from mobil_rocky import rocky, gelinding
        G = rocky((0, 0, 0), -38, 1.38, steer=18); gelinding(G, jarak)
Render: python mobil_rocky.py <folder> depan_serong,samping,... [lebar] [sampel]   |   python mobil_rocky.py <folder> poster [lebar] [sampel]
        python mobil_rocky.py <folder> lembar

Bodi dibuat dari dua kulit melengkung (bodi bawah dan kabin). Semua lampu, celah pintu, pelindung, dan kaca digambar
sebagai bentuk 2D (tampak depan/samping/belakang) lalu ditempel mengikuti lengkung kulit itu."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lib import *
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Matrix
KUNING = '#FFB700'
FW, RW, R, AR = 1.262, -1.263, .339, .392
rad = math.radians
ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(np.clip((np.asarray(x, float)-a)/(b-a), 0, 1))

def halus(tabel, sig):
    """tabel (x, y) -> fungsi interpolasi yang dihaluskan"""
    X, Y = map(np.array, zip(*sorted(tabel))); x = np.linspace(X[0]-.6, X[-1]+.6, 1600); y = np.interp(x, X, Y); d = x[1]-x[0]
    n = int(4*sig/d)+1; k = np.exp(-.5*(np.arange(-n, n+1)*d/sig)**2); y = np.convolve(np.pad(y, n, 'edge'), k/k.sum(), 'valid')
    return lambda q: np.interp(q, x, y)

# ------------------------------------------------------------------ kulit bodi bawah
GARIS = [(2.05, 0), (2.045, .2), (2.02, .42), (1.955, .62), (1.83, .745), (1.62, .812), (1.26, .838), (.6, .838), (0, .838), (-.6, .840), (-1.26, .845), (-1.60, .822), (-1.80, .755), (-1.915, .62), (-1.965, .42), (-1.98, .2), (-1.98, 0)]
HZ = halus([(2.1, .905), (2.0, .925), (1.85, .962), (1.55, .998), (1.2, 1.028), (.95, 1.043), (.5, 1.045), (0, 1.052), (-.6, 1.072), (-1.1, 1.10), (-1.5, 1.115), (-1.95, 1.115)], .07)
DDEPAN = halus([(.18, .15), (.27, .085), (.35, .03), (.44, .004), (.56, 0), (.66, .004), (.76, .022), (.84, .045), (.92, .075), (1.0, .11)], .018)
DBLK = halus([(.2, .15), (.28, .07), (.36, .015), (.46, 0), (.62, .002), (.665, .02), (.70, .045), (.80, .048), (.92, .052), (1.0, .068), (1.1, .10)], .012)
def tinggi(x, y):
    """tinggi permukaan atas: kap mesin, bahu jendela"""
    x, y = np.asarray(x, float), np.abs(np.asarray(y, float)); w = .35+.65*ss(.6, 1.2, x)
    return HZ(x)-.052*w*(y/.8)**3+.016*ss(.9, 1.15, x)*(1-ss(.47, .56, y))

class Bodi:
    def __init__(s):
        p = np.array([v[:2] for v in catmull([(x, y, 0) for x, y in GARIS], 60)])
        k = np.exp(-.5*(np.arange(-60, 61)/22)**2); k /= k.sum(); a = p[1:61][::-1]*(1, -1); b = p[-61:-1][::-1]*(1, -1); q = np.vstack([a, p, b])
        p = np.stack([np.convolve(q[:, i], k, 'valid') for i in (0, 1)], 1); p[0, 1] = p[-1, 1] = 0
        s.s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); s.L = s.s[-1]; s.x, s.y = p.T
        t = np.gradient(p, s.s, axis=0); s.nx, s.ny = t[:, 1], -t[:, 0]; n = np.hypot(s.nx, s.ny); s.nx /= n; s.ny /= n; s.ny *= np.clip(np.minimum(s.s, s.L-s.s)/.05, 0, 1)
        i = np.argmax(s.y > .60); j = len(s.y)-np.argmax(s.y[::-1] > .60)-1; s.iF, s.iR = i, j
        s.atas = tinggi(s.x-.08*s.nx, s.y-.08*s.ny)
    def top(s, q): return np.interp(np.abs(q), s.s, s.atas)
    def inset(s, q, z):
        x = np.interp(q, s.s, s.x); f = ss(1.50, 1.86, x); b = ss(-1.55, -1.83, x); c = 1-f-b
        zc = .885-.022*x; pintu = ss(1.0, .7, x)*ss(-1.05, -.75, x)
        d = np.where(z > zc, .10*(z-zc), .030*(zc-z))+.20*np.maximum(0, .40-z)+pintu*(.020*np.exp(-((z-.655)/.10)**2)-.006*np.exp(-((z-.47)/.05)**2))
        lebar = 0
        for w in (FW, RW):
            r = np.hypot((x-w)*.94, np.maximum(z, R)-R); lebar = np.maximum(lebar, 1-ss(AR+.045, AR+.17, r))
        d = d*c+f*DDEPAN(z)+b*DBLK(z)-.020*lebar*(1-ss(.92, 1.0, z))
        rr = .05+.02*f; u = np.clip((z-(np.interp(q, s.s, s.atas)-rr))/rr, 0, 1); return d+rr*.9*(1-np.sqrt(np.maximum(0, 1-(u*.985)**2)))
    def _p(s, q, z):
        q = np.clip(q, 0, s.L); d = s.inset(q, z); i = lambda a: np.interp(q, s.s, a)
        return np.stack([i(s.x)-d*i(s.nx), i(s.y)-d*i(s.ny), z], -1)
    def titik(s, q, z, o=0):
        q, z = np.asarray(q, float), np.asarray(z, float); sg = np.where(q < 0, -1., 1.); a = np.abs(q); e = .004
        P = s._p(a, z); n = np.cross(s._p(np.minimum(a+e, s.L), z)-s._p(np.maximum(a-e, 0), z), s._p(a, z+e)-s._p(a, z-e)); n /= np.linalg.norm(n, axis=-1, keepdims=True)+1e-12
        n[..., 1] *= np.clip(np.minimum(a, s.L-a)/.03, 0, 1); P = P+n*np.asarray(o)[..., None] if np.ndim(o) else P+n*o
        P[..., 1] *= sg; n[..., 1] *= sg; return P, n
    def cari(s, mode, u, z):
        """koordinat tampak -> panjang busur: F depan (y), S samping (x), R belakang (y), FW/RW busur dari tengah depan/belakang"""
        u = np.asarray(u, float); sg = np.where(u < 0, -1., 1.); a = np.abs(u)
        if mode == 'F': return sg*np.interp(a, s.y[:s.iF+40], s.s[:s.iF+40])
        if mode == 'R': return sg*np.interp(a, s.y[s.iR-40:][::-1], s.s[s.iR-40:][::-1])
        if mode == 'FW': return u
        if mode == 'RW': return sg*(s.L-a)
        return np.interp(-u, -s.x, s.s)

# ------------------------------------------------------------------ kulit kabin
KB = [(1.00, 0), (.985, .25), (.93, .48), (.84, .63), (.68, .705), (.30, .742), (-.3, .757), (-1.0, .752), (-1.45, .725), (-1.68, .665), (-1.80, .55), (-1.85, .28), (-1.865, 0)]
KA = [(.30, 0), (.285, .22), (.24, .42), (.17, .535), (.06, .585), (-.12, .605), (-.45, .618), (-1.0, .612), (-1.36, .592), (-1.52, .55), (-1.605, .45), (-1.65, .23), (-1.66, 0)]
Z0, Z1 = 1.02, 1.525
class Kabin:
    L = 1.0
    def __init__(s):
        s.A, s.B = (np.array([v[:2] for v in catmull([(x, y, 0) for x, y in K], 40)]) for K in (KB, KA)); s.p = np.linspace(0, 1, len(s.A))
    def _p(s, q, z):
        h = (z-Z0)/(Z1-Z0); q = np.clip(q, 0, 1); i = lambda C, k: np.interp(q, s.p, C[:, k]); g = h+.16*h*(1-h)*0
        x = i(s.A, 0)*(1-g)+i(s.B, 0)*g; w = np.interp(q, [0, .3, .4, .7, .8, 1], [.035, .02, 0, 0, .02, .035])*4*h*(1-h)
        y = i(s.A, 1)*(1-h)+i(s.B, 1)*h; b = 4*h*(1-h)*.020
        return np.stack([x+np.where(q < .5, w, -w), y*(1+b/.7), z], -1)
    titik = Bodi.titik
    def cari(s, mode, u, z):
        u = np.atleast_1d(np.asarray(u, float)); z = np.broadcast_to(np.asarray(z, float), u.shape); sg = np.where(u < 0, -1., 1.) if mode in 'FR' else np.ones_like(u)
        lo, hi = {'F': (0, .30), 'R': (.80, 1), 'S': (.05, .95)}[mode]; a = np.full(u.shape, lo, float); b = np.full(u.shape, hi, float)
        for _ in range(26):
            m = (a+b)/2; P = s._p(m, z); maju = P[..., 1] < np.abs(u) if mode == 'F' else P[..., 1] > np.abs(u) if mode == 'R' else P[..., 0] > u
            a = np.where(maju, m, a); b = np.where(maju, b, m)
        return sg*(a+b)/2
BD, KBN = Bodi(), Kabin()

# ------------------------------------------------------------------ alat tempel
def bulat(P, r=.02, n=6):
    """bulatkan sudut poligon"""
    out = []; N = len(P); rr = r if hasattr(r, '__len__') else [r]*N
    for i in range(N):
        a, b, c = (np.array(P[(i+k) % N], float) for k in (-1, 0, 1)); u, v = a-b, c-b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); q = min(rr[i], lu*.48, lv*.48)
        if q < 1e-4: out.append(b); continue
        p0, p1 = b+u/lu*q, b+v/lv*q; out += [p0*(1-t)**2+2*b*t*(1-t)+p1*t*t for t in np.linspace(0, 1, n+1)]
    return out
def rapat(P, step, tutup=True):
    out = []
    for i in range(len(P) if tutup else len(P)-1):
        a, b = np.array(P[i], float), np.array(P[(i+1) % len(P)], float); n = max(1, math.ceil(np.linalg.norm(b-a)/step)); out += [a+(b-a)*k/n for k in range(n)]
    return np.array(out if tutup else out+[P[-1]])
def dalam(P, Q):
    x, y = P[:, 0], P[:, 1]; r = np.zeros(len(P), bool)
    for a, b in zip(Q, np.roll(Q, -1, 0)):
        c = (a[1] > y) != (b[1] > y); r ^= c & (x < (b[0]-a[0])*(y-a[1])/((b[1]-a[1]) or 1e-12)+a[0])
    return r
def jarak(P, Q):
    d = np.full(len(P), 9.)
    for a, b in zip(Q, np.roll(Q, -1, 0)):
        v = b-a; t = np.clip(((P-a)@v)/max(v@v, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(P-a-t[:, None]*v, axis=1))
    return d
def isi(P, step, lubang=(), sy=None, tambah=None):
    """triangulasi rapat poligon 2D -> titik, segitiga, sisi tepi"""
    sy = sy or step; lo, hi = P.min(0), P.max(0); gx = np.linspace(lo[0], hi[0], max(2, int((hi[0]-lo[0])/step)+2)); gy = np.linspace(lo[1], hi[1], max(2, int((hi[1]-lo[1])/sy)+2))
    g = np.stack(np.meshgrid(gx, gy), -1).reshape(-1, 2); g = g if tambah is None else np.vstack([g, tambah]); T = min(step, sy)*.45; ok = dalam(g, P) & (jarak(g, P) > T)
    for H in lubang: ok &= ~dalam(g, H) & (jarak(g, H) > T)
    V = [Vector(p) for p in P]; E = [(i, (i+1) % len(P)) for i in range(len(P))]
    for H in lubang: k = len(V); V += [Vector(p) for p in H]; E += [(k+i, k+(i+1) % len(H)) for i in range(len(H))]
    V += [Vector(p) for p in g[ok]]; v, _, f, *_ = delaunay_2d_cdt(V, E, [], 1 if not lubang else 0, 1e-6); v = np.array(v); f = np.array(f)
    c = v[f].mean(1); k = dalam(c, P)
    for H in lubang: k &= ~dalam(c, H)
    return v, f[k]

def tempel(K, mode, P, m, o=.006, tebal=.014, r=.012, step=.03, sg=1, G=None, lubang=(), bevel=.003, cembung=0, sy=None):
    """tempelkan poligon 2D pada kulit K; o = tonjolan, tebal = tebal ke dalam, cembung = gembung di tengah"""
    P = rapat(bulat(P, r) if r else P, step); v, f = isi(P, step, [rapat(bulat(H, r), step) for H in lubang], sy); q = K.cari(mode, v[:, 0], v[:, 1])*sg
    oo = o if not cembung else o+cembung*(1-np.exp(-(jarak(v, P)/.018)**2)); a, _ = K.titik(q, v[:, 1], oo); vs = a.tolist(); fs = f.tolist()
    if tebal:
        n = len(vs); e = {}
        for t in fs:
            for i in range(3): k = (t[i], t[(i+1) % 3]); e[k] = 1
        E = [k for k in e if (k[1], k[0]) not in e]; vs += K.titik(q, v[:, 1], o-tebal)[0].tolist(); fs += [(b, c, c+n, b+n) for b, c in E]
    me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[x for x in bm.verts if not x.link_faces], context='VERTS'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    up = [x for x in bm.faces if len(x.verts) == 3]; c = up[0].calc_center_median(); i = int(np.argmin(np.linalg.norm(a-np.array(c), axis=1))); nn = K.titik(q[i:i+1], v[i:i+1, 1])[1][0]
    if up[0].normal.dot(Vector(nn)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); ob = link('t', me, m, G, 40)
    if bevel and tebal: b = ob.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = rad(40)
    return ob

def pita(K, mode, L, w, m, o=.0015, G=None, sg=1, tutup=False, step=.02):
    """garis selebar w yang menempel di kulit (celah pintu, sekat)"""
    P = rapat(L, step, tutup); q = K.cari(mode, P[:, 0], P[:, 1])*sg; a, n = K.titik(q, P[:, 1], o); N = len(a)
    t = np.roll(a, -1, 0)-np.roll(a, 1, 0) if tutup else np.gradient(a, axis=0); b = np.cross(n, t); b /= np.linalg.norm(b, axis=1, keepdims=True)+1e-12
    vs = np.stack([a-b*w/2, a+b*w/2], 1).reshape(-1, 3).tolist(); return mesh(vs, [(2*i, 2*i+1, 2*((i+1) % N)+1, 2*((i+1) % N)) for i in range(N if tutup else N-1)], m, G, 60)
def selang(K, mode, L, r, m, o=.0, G=None, sg=1, tutup=False, step=.03):
    P = rapat(L, step, tutup); a, _ = K.titik(K.cari(mode, P[:, 0], P[:, 1])*sg, P[:, 1], o); return tube([tuple(p) for p in a], r, m, G, tutup, False)
def letak(K, mode, u, z, G, o=0, sg=1):
    """grup kecil di permukaan: sumbu lokal X = kanan (dilihat dari luar), Y = atas, Z = keluar"""
    a, n = K.titik(K.cari(mode, np.array([u]), np.array([z]))*sg, np.array([z]), o); n = Vector(n[0]); x = Vector((0, 0, 1)).cross(n).normalized()
    E = empty((0, 0, 0), 0, 1, G); E.matrix_basis = Matrix.Translation(Vector(a[0])) @ Matrix((x, n.cross(x), n)).transposed().to_4x4(); return E
def huruf(K, mode, t, size, u, z, m, G, o=.004, depth=.004, spasi=1.05, w=900):
    """tulisan 3D melengkung mengikuti bodi"""
    b = text(t, size, (0, 0, 0), m, None, (0, 0, 0), depth, w, bevel=.0008); b.data.space_character = spasi; b.data.resolution_u = 4
    me = bpy.data.meshes.new_from_object(b.evaluated_get(bpy.context.evaluated_depsgraph_get())); cu = b.data; bpy.data.objects.remove(b); bpy.data.curves.remove(cu)
    v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); arah = -1 if mode == 'R' else 1
    a, _ = K.titik(K.cari(mode, u+arah*v[:, 0], z+v[:, 1]), z+v[:, 1], o+v[:, 2]+depth); me.vertices.foreach_set('co', a.ravel()); me.update(); return link('tx', me, None, G)
def cat(o, m): o.data.materials.clear(); o.data.materials.append(m); return o

def kaca(warna='#0D1418', bening=.62, nama='kaca'):
    """kaca film: tembus pandang + pantulan di sudut landai (murah, tanpa pembiasan)"""
    k = (nama, warna, bening)
    import lib
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    t = N.new('ShaderNodeBsdfTransparent'); c = np.array(lin('#CFE3E6'))*bening; t.inputs[0].default_value = (*c, 1); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02
    f = N.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.55; x = N.new('ShaderNodeMixShader'); u = N.new('ShaderNodeOutputMaterial')
    L.new(f.outputs[0], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], u.inputs[0]); lib._m[k] = m; return m

# ------------------------------------------------------------------ emblem D
def emblem(E, h, m, d=.006):
    """lambang D Daihatsu di bidang lokal XY"""
    k = h/2
    luar = [(-1.32, .82), (-.62, .82), (.35, .56), (1.02, .22), (1.18, -.10), (.92, -.38), (.2, -.62), (-1.0, -.82), (-.72, -.22)]
    dl = [(-.20, .36), (.32, .20), (.72, .02), (.76, -.10), (.52, -.24), (.0, -.36), (-.42, -.42), (-.28, .0)]
    a = rapat(bulat([(x*k, y*k) for x, y in luar], .22*k), .05*h); b = rapat(bulat([(x*k, y*k) for x, y in dl], .16*k), .05*h); v, f = isi(a, .08*h, [b]); n = len(v)
    e = {(t[i], t[(i+1) % 3]) for t in f.tolist() for i in range(3)}; E2 = [q for q in e if (q[1], q[0]) not in e]
    return bev(mesh([(x, y, z) for z in (d, 0) for x, y in v], f.tolist()+[(p, q, q+n, p+n) for p, q in E2], m, E, 40), .0012, 2)

# ------------------------------------------------------------------ roda
def _putar(prof, m, W, n=96, smooth=35):
    """bidang putar di sekitar sumbu Y dari profil (r, y)"""
    k = len(prof); vs = [(r*math.cos(2*math.pi*i/n), y, r*math.sin(2*math.pi*i/n)) for i in range(n) for r, y in prof]
    return mesh(vs, [(i*k+j, i*k+j+1, ((i+1) % n)*k+j+1, ((i+1) % n)*k+j) for i in range(n) for j in range(k-1)], m, W, smooth)
def roda(W):
    karet = mat('#14161A', .72); gelap = mat('#0B0D10', .22, .3, 1); perak = mat('#D7DBE0', .2, .85, .6); w = .1025
    # ban: dinding samping membulat, tapak bersudut dengan alur dan blok bahu
    _putar([(.218, .080), (.226, .092), (.245, .100), (.285, .1035), (.310, .099), (.326, .088), (.3325, .074), (.3325, -.074), (.326, -.088), (.310, -.099), (.285, -.1035), (.245, -.1), (.218, -.08)], karet, W, 128)
    vs, fs = [], []; N = 44
    def blok(a0, a1, y0, y1, r0, r1, geser=0):
        b = len(vs)
        for r in (r0, r1):
            for a, y in ((a0, y0), (a1, y0), (a1+geser, y1), (a0+geser, y1)): vs.append((r*math.cos(a), y, r*math.sin(a)))
        fs.extend([(b, b+1, b+2, b+3), (b+4, b+5, b+6, b+7)]+[(b+i, b+(i+1) % 4, b+4+(i+1) % 4, b+4+i) for i in range(4)])
    for i in range(N):
        a, d = 2*math.pi*i/N, 2*math.pi/N
        for sg in (1, -1): blok(a, a+d*.80, sg*.048, sg*.080, .326, R, sg*d*.12); blok(a+d*.3, a+d*1.08, sg*.006, sg*.041, .326, R, sg*d*.35); blok(a+d*.05, a+d*.72, sg*.080, sg*.0935, .318, .3325, sg*d*.05)
    mesh(vs, fs, karet, W)
    _putar([(.300, .1030), (.3015, .1050), (.303, .1050), (.3045, .1025)], karet, W)
    for j in range(2):                                                                       # tulisan timbul di dinding ban
        t = 'ROCKY  205/60R17'; n = len(t)
        for i, ch in enumerate(t):
            if ch == ' ': continue
            a = math.pi*j+rad(90)-(i-(n-1)/2)*.088; o = text(ch, .024, (0, 0, 0), mat('#2B2F35', .6), W, depth=.0008, bevel=0, w=800)
            z = Vector((math.cos(a), 0, math.sin(a))); y = Vector((0, 1, 0)); x = y.cross(z)*-1; x = z.cross(y)
            o.matrix_basis = Matrix.Translation(z*.262+y*.1022) @ Matrix((x*-1, z, y)).transposed().to_4x4()
    # velg 17 inci: 5 jari-jari ganda dua warna
    _putar([(.214, -.08), (.200, -.07), (.192, .03), (.200, .078), (.212, .090), (.222, .094), (.226, .088)], gelap, W); _putar([(.207, .0905), (.2155, .0955), (.2215, .0955), (.225, .0915)], perak, W)
    cyl(.198, .02, (0, -.035, 0), mat('#111317', .6), W, 0, (-90, 0, 0))
    cyl(.142, .012, (0, .022, 0), mat('#8D939B', .32, .9), W, .002, (-90, 0, 0), 64); cyl(.07, .03, (0, .022, 0), mat('#3A3F46', .5, .6), W, .004, (-90, 0, 0))
    def jari(L, m, y0, y1, k):
        """L = poligon (menyamping, radius); permukaan melengkung ke dalam di tengah"""
        P = rapat(bulat(L, .010), .02); v, f = isi(P, .02); n = len(v); a = 2*math.pi*k/5; c, s_ = math.cos(a), math.sin(a); r = np.hypot(*v.T); h = y1-.026*np.exp(-((r-.055)/.085)**2)+.0*r
        T = lambda x, z, y: (x*c+z*s_, y, -x*s_+z*c); e = {(t[i], t[(i+1) % 3]) for t in f.tolist() for i in range(3)}; E = [q for q in e if (q[1], q[0]) not in e]
        bev(mesh([T(x, z, q) for (x, z), q in zip(v, h)]+[T(x, z, q-(y1-y0)) for (x, z), q in zip(v, h)], f.tolist()+[(p, q, q+n, p+n) for p, q in E], m, W, 40), .0025, 2)
    for k in range(5):
        for q in (1, -1):
            jari([(q*.004, .040), (q*.030, .038), (q*.088, .196), (q*.082, .206), (q*.034, .212)], gelap, .055, .088, k)
            jari([(q*.012, .050), (q*.026, .048), (q*.080, .203), (q*.060, .208)], perak, .080, .0915, k)
        a = 2*math.pi*(k+.5)/5; cyl(.0085, .010, (.047*math.sin(a), .058, .047*math.cos(a)), mat('#A8AEB6', .25, .9), W, .002, (-90, 0, 0), 6)
    cyl(.062, .045, (0, .022, 0), gelap, W, .006, (-90, 0, 0)); cyl(.031, .012, (0, .064, 0), gelap, W, .003, (-90, 0, 0)); _putar([(.027, .0755), (.0285, .0775), (.0305, .0755)], perak, W)
    E = empty((0, .0765, 0), 0, 1, W); E.rotation_euler = (rad(-90), 0, math.pi); emblem(E, .026, perak, .002)

# ------------------------------------------------------------------ mobil
def rocky(loc=(0, 0, 0), rot=0, scale=1, color=None, parent=None, steer=0, plate='ROCKY', lights=0):
    G = empty(loc, rot, scale, parent); bodi = mat(color or KUNING, .2, 0, 1); hitam = mat('#07080A', .12, 0, 1); doff = mat('#1A1C1F', .55); celah = mat('#0A0806', .8)
    perak = mat('#B9BEC5', .3, .75, .3); krom = mat('#E4E8EC', .1, 1); grafit = mat('#4A4E55', .3, .7, .4)
    led = mat('#F2F8FF', .2, 0, 1, 1.0+4*lights); merah = mat('#C00A12', .12, 0, 1, .10+1.6*lights); merah2 = mat('#FF2A20', .25, 0, 1, .7+3*lights); sein = mat('#FF9A1F', .2, 0, 1, .25)
    T = lambda mode, P, m, K=BD, **k: tempel(K, mode, P, m, G=G, **k)
    J = lambda mode, L, w=.006, m=celah, K=BD, **k: pita(K, mode, L, w, m, G=G, **k)
    # ---- kulit bawah: satu lembar mulus dari tengah depan ke tengah belakang, dicerminkan
    bz = .235; arc = lambda wx: [(float(BD.cari('S', wx+AR*math.cos(a), 0)), R+AR*math.sin(a)) for a in np.linspace(math.asin((bz-R)/AR), math.pi-math.asin((bz-R)/AR), 60)]
    bawah = [(0, bz)]+arc(FW)+arc(RW)+[(BD.L, bz)]; sa = np.linspace(BD.L, 0, 220); tg = lambda s, z0, z1: np.stack([np.full(60, s), np.linspace(z0, z1, 60)], 1)[1:-1]
    P = np.vstack([rapat(bawah, .025, False), tg(BD.L, bz, float(BD.top(BD.L))), np.stack([sa, BD.top(sa)], 1), tg(0, float(BD.top(0)), bz)])
    q = np.arange(.012, BD.L, .03); extra = np.vstack([np.stack([q, BD.top(q)-d], 1) for d in (.004, .010, .018, .028, .040, .055)]); v, f = isi(P, .028, sy=.012, tambah=extra); vs, fs = [], []
    for sg in (1, -1):
        b = len(vs); vs += BD.titik(np.where(v[:, 0] < 1e-6, 1e-9, v[:, 0])*sg, v[:, 1])[0].tolist(); fs += (f+b).tolist()
    # ---- kap mesin dan bahu: dari tepi atas bodi ke kaki kabin
    qa = np.interp(np.linspace(0, 1, 240), [0, .2, .36, .8, .92, 1], [0, BD.cari('F', .6, 0), BD.cari('S', .85, 0), BD.cari('S', -1.45, 0), BD.cari('R', .6, 0), BD.L])
    qb = np.interp(np.linspace(0, 1, 240), [0, .2, .36, .8, .92, 1], [0, .19, .36, .67, .82, 1]); E0 = BD.titik(qa, BD.top(qa))[0]; E1 = KBN.titik(qb, np.full(240, 1.06), -.015)[0]; ks = np.concatenate([[0, .01, .025, .05], np.linspace(.08, 1, 26)])
    for sg in (1, -1):
        b = len(vs); D = E0[:, None]*(1-ks[None, :, None])+E1[:, None]*ks[None, :, None]; z = tinggi(D[..., 0], D[..., 1]); w = np.exp(-np.arange(len(ks))*0-(ks/.05)); D[..., 2] = z*(1-w)+E0[:, None, 2]*w; D[..., 1] *= sg; n = len(ks)
        vs += D.reshape(-1, 3).tolist(); fs += [(b+i*n+j, b+i*n+j+1, b+(i+1)*n+j+1, b+(i+1)*n+j) for i in range(239) for j in range(n-1)]
    mesh(vs, fs, bodi, G, 50, .0012)
    # ---- kolong dan rongga roda
    box((2.0, 1.45, .3), (0, 0, .22), doff, G, .02); box((.60, 1.0, .5), (1.52, 0, .26), doff, G, .02); box((.50, 1.0, .5), (-1.56, 0, .28), doff, G, .02); box((3.3, .9, .5), (-.05, 0, .28), doff, G, .02)
    gl = mat('#08090A', .95)
    for wx in (FW, RW):
        for sg in (1, -1):
            an = np.linspace(rad(-14), rad(194), 40); vv = [(wx+(AR+.004)*math.cos(a), sg*y, R+(AR+.004)*math.sin(a)) for a in an for y in (.50, .775)]; mesh(vv, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(39)], gl, G, 60)
            mesh([(wx+(AR+.01)*math.cos(a), sg*.50, R+(AR+.01)*math.sin(a)) for a in an], [tuple(range(40))], gl, G)
    # ---- pelindung hitam: lengkung roda, ambang pintu, bawah bumper
    for sg in (1, -1):
        for wx in (FW, RW):
            a0, a1 = rad(-15), rad(195); an = np.linspace(a0, a1, 44); lr = lambda a: AR+.062+.022*abs(math.sin(2*a))**1.5*(1 if math.sin(a) > 0 else 0)
            L = [(wx+(AR-.006)*math.cos(a), R+(AR-.006)*math.sin(a)) for a in an]+[(wx+lr(a)*math.cos(a), R+lr(a)*math.sin(a)) for a in an[::-1]]; T('S', L, doff, o=.013, tebal=.035, r=0, step=.02, sg=sg, bevel=.005)
        T('S', [(.835, .23), (.835, .345), (.70, .395), (-.70, .395), (-.835, .345), (-.835, .23)], doff, o=.016, tebal=.03, r=.02, sg=sg, bevel=.006)
        T('S', [(.66, .272), (.60, .318), (-.60, .318), (-.66, .272)], perak, o=.024, tebal=.02, r=.012, sg=sg, bevel=.004)
        T('S', [(.74, .512), (.735, .548), (-.735, .560), (-.74, .524)], hitam, o=.013, tebal=.02, r=.012, sg=sg, bevel=.005)        # moulding pintu
    muka(G, T, J, bodi, hitam, doff, celah, perak, krom, grafit, led, sein, plate)
    samping(G, T, J, bodi, hitam, doff, celah, krom, sein)
    belakang(G, T, J, bodi, hitam, doff, celah, perak, krom, merah, merah2, sein, plate)
    kabin(G, T, J, bodi, hitam, doff, celah, krom)
    for sg in (1, -1):
        for wx in (FW, RW):
            W = empty((0, 0, 0), 0, 1, empty((wx, sg*.742, R), (steer if wx > 0 else 0)+(0 if sg > 0 else 180), 1, G)); WHEELS.setdefault(G.name, []).append((W, sg)); roda(W)
            K = box((.07, .06, .15), (-.115, -.012, -.06), mat('#C3161C', .3, 0, .6), W.parent, .012)
    return G

def gelinding(G, jarak):
    """putar roda sesuai jarak tempuh (jari-jari roda Rocky)"""
    for W, sg in WHEELS[G.name]: W.rotation_euler[1] = sg*jarak/(R*G.scale[0])

def sarang(P, h, t, m, G, o, dalam_=.012):
    """kisi sarang lebah di dalam poligon P (y, z)"""
    P = np.array(P); lo, hi = P.min(0), P.max(0); vs, fs = [], []; dx = h*math.sqrt(3); C = []; j = 0; z = lo[1]-h
    while z < hi[1]+h:
        n = int((hi[0]+dx)/dx)+1; C += [((i+(.5 if j % 2 else 0))*dx, z) for i in range(-n, n+1)]; z += 1.5*h; j += 1
    C = np.array(C); C = C[dalam(C, P) | (jarak(C, P) < h*.95)]
    for c in C:
        for i in range(6):
            a, b = rad(60*i+30), rad(60*i+90); q = [(c[0]+r*math.cos(w), c[1]+r*math.sin(w)) for w in (a, b) for r in (h-t, h+.0004)]; q = np.array(q); mid = q.mean(0)[None]
            if not dalam(mid, P)[0]: continue
            s = BD.cari('F', q[:, 0], q[:, 1]); A = BD.titik(s, q[:, 1], o)[0]; B = BD.titik(s, q[:, 1], o-dalam_)[0]; k = len(vs); vs += A.tolist()+B.tolist(); fs += [(k, k+1, k+3, k+2), (k, k+2, k+6, k+4)]
    return mesh(vs, fs, m, G)

def muka(G, T, J, bodi, hitam, doff, celah, perak, krom, grafit, led, sein, plate):
    gr = [(-.50, .775), (.50, .775), (.665, .62), (.60, .44), (.50, .355), (-.50, .355), (-.60, .44), (-.665, .62)]
    kecil = lambda P, k, kz, z0: [(y*k, z0+(z-z0)*kz) for y, z in P]
    T('F', kecil(gr, 1.05, 1.08, .56), hitam, o=.014, tebal=.03, r=.05, bevel=.007, lubang=[kecil(gr, .94, .88, .555)])                      # bingkai grille
    T('F', kecil(gr, .97, .94, .555), mat('#050607', .7), o=.001, tebal=0, r=.05)
    sarang(rapat(bulat(kecil(gr, .95, .895, .555), .045), .03), .030, .0055, mat('#23272D', .28, .3, .8), G, .010)
    T('F', [(-.46, .752), (.46, .752), (.56, .665), (-.56, .665)], hitam, o=.016, tebal=.02, r=.02, bevel=.005); huruf(BD, 'F', 'DAIHATSU', .078, 0, .680, krom, G, .017, .003, 1.22)
    T('F', [(-.52, .802), (.52, .802), (.50, .789), (-.50, .789)], krom, o=.018, tebal=.02, r=.004, bevel=.003)
    # bumper bawah hitam + pelat pelindung perak
    T('F', [(-.70, .235), (.70, .235), (.66, .345), (.50, .338), (-.50, .338), (-.66, .345)], doff, o=.012, tebal=.03, r=.02, bevel=.005)
    T('F', [(-.44, .240), (.44, .240), (.36, .318), (-.36, .318)], perak, o=.024, tebal=.02, r=.02, bevel=.005); [T('F', [(y-.012, .252), (y+.012, .252), (y+.008, .302), (y-.008, .302)], doff, o=.027, tebal=.01, r=.004, bevel=0) for y in (-.24, -.08, .08, .24)]
    for sg in (1, -1):
        k = dict(sg=sg)
        # lampu utama tipis menyapu ke samping, berlapis: rumah hitam, modul LED, garis DRL, kaca
        rumah = [(.530, .760), (.560, .845), (.74, .880), (1.00, .915), (1.075, .905), (1.00, .842), (.86, .790), (.70, .752)]
        T('FW', rumah, mat('#0A0C10', .25, 0, .8), o=.004, tebal=.02, r=.012, step=.02, **k); T('FW', [(.575, .842), (.74, .876), (1.0, .910), (1.05, .903), (.99, .893), (.76, .857), (.60, .826)], led, o=.010, tebal=.01, r=.005, step=.02, bevel=.002, **k)
        T('FW', [(.585, .768), (.70, .764), (.85, .800), (.97, .846), (.965, .854), (.845, .812), (.70, .776), (.588, .780)], sein, o=.010, tebal=.01, r=.003, step=.02, bevel=.001, **k)
        for u, z in ((.625, .803), (.715, .815), (.805, .832)):
            E = letak(BD, 'FW', u, z, G, .004, sg); kr = mat('#3C434C', .15, .9)
            o = box((.070, .044, .010), (0, 0, 0), kr, E, .006); ball(.019, (0, 0, .008), mat('#DDEBFA', .05, 0, 1, .55), E, 3, (1.25, 1, .55)); ball(.009, (0, 0, .016), led, E, 3, (1.2, 1, .5))
        E = letak(BD, 'FW', .905, .858, G, .004, sg); ball(.014, (0, 0, .004), sein, E, 3, (1.3, 1, .5))
        T('FW', rumah, kaca(bening=.95, nama='lampu'), o=.017, tebal=.015, r=.012, step=.02, bevel=.004, cembung=.004, **k)
        # rumah lampu kabut hitam + DRL tegak
        T('FW', [(.735, .335), (.745, .60), (.80, .640), (.965, .600), (.900, .455), (.885, .335)], hitam, o=.010, tebal=.02, r=.025, step=.02, bevel=.005, **k)
        T('FW', [(.775, .375), (.780, .470), (.797, .470), (.794, .375)], led, o=.020, tebal=.015, r=.004, step=.02, bevel=.002, **k); T('FW', [(.762, .355), (.766, .490), (.812, .490), (.808, .355)], grafit, o=.014, tebal=.01, r=.008, step=.02, **k)
        E = letak(BD, 'FW', .835, .555, G, .010, sg); cyl(.036, .010, (0, 0, 0), grafit, E, .003); cyl(.029, .012, (0, 0, .002), mat('#DDEBFA', .08, 0, 1, .4), E, .004); ball(.012, (0, 0, .013), led, E, 3, (1, 1, .5))
        # celah kap dan spatbor
        J('FW', [(.0, .848), (.30, .848), (.50, .853), (.56, .862)], **k)
    # celah kap di permukaan atas
    for sg in (1, -1):
        L = [(1.905, .60), (1.86, .655), (1.75, .69), (1.4, .700), (1.05, .700), (.90, .690)]; P = [Vector(p) for p in catmull([(x, y, 0) for x, y in L], 12)]; vv = []
        for i, p in enumerate(P): t = (P[min(len(P)-1, i+1)]-P[max(0, i-1)]).normalized(); n = Vector((-t.y, t.x, 0))*.003; vv += [((p+n*k).x, sg*(p+n*k).y, float(tinggi((p+n*k).x, (p+n*k).y))+.0015) for k in (-1, 1)]
        mesh(vv, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)], celah, G)
    # plat nomor
    plat(letak(BD, 'F', 0, .455, G, .016), plate, doff)

def plat(E, s, doff):
    kotak3((.46, .155, .012), doff, E, .010); kotak3((.44, .137, .012), mat('#F7F6F1', .45, 0, .3), E, .008, z=.004); h = mat('#101318', .5)
    text(s, .098, (0, -.022, .0165), h, E, (0, 0, 0), .0012, 900, bevel=0); text('12 - 29', .022, (0, -.055, .0165), h, E, (0, 0, 0), .0008, 800, bevel=0)
    [cyl(.006, .003, (x, .0, .016), mat('#9AA0A8', .3, .8), E, .001, n=16) for x in (-.205, .205)]
    for L in ([(-.212, -.060), (.212, -.060), (.212, .060), (-.212, .060)],): tube([(x, y, .0165) for x, y in L], .0011, h, E, True, False)
def kotak3(u, m, E, r, z=0):
    P = bulat([(-u[0]/2, -u[1]/2), (u[0]/2, -u[1]/2), (u[0]/2, u[1]/2), (-u[0]/2, u[1]/2)], r); n = len(P)
    return bev(mesh([(x, y, z+k) for k in (u[2], 0) for x, y in P], [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], m, E), .0015, 2)

def samping(G, T, J, bodi, hitam, doff, celah, krom, sein):
    zt = lambda x: float(tinggi(x, .8))-.012
    for sg in (1, -1):
        k = dict(sg=sg)
        J('S', [(.80, .40), (.825, .60), (.815, .85), (.77, zt(.77))], **k); J('S', [(-.165, .40), (-.165, zt(-.16))], **k)
        J('S', [(-.80, .40), (-.80, .50), (-.86, .66), (-.985, .82), (-1.03, .95), (-1.04, zt(-1.04))], **k); J('S', [(.80, .398), (-.80, .398)], **k)
        for x in (.0, -.90+.05):                                                              # gagang pintu: cekungan + batang
            E = letak(BD, 'S', x, .925, G, .0, sg); ball(.044, (0, -.002, -.010), mat('#A87400' if bodi.name.startswith("('"+KUNING) else '#30343A', .5), E, 3, (1.45, .72, .35)); hull([(a*.108, b*.016, z) for a in (-1, 1) for b in (-1, 1) for z in (.016, .026)]+[(a*.094, b*.013, .034) for a in (-1, 1) for b in (-1, 1)], bodi, E, .006)
            [box((.022, .02, .024), (a*.078, 0, -.002), bodi, E, .005) for a in (-1, 1)]
        # spion: tutup hitam mengilap, garis sein, kaca
        M = empty((.735, sg*.785, 1.07), 0, 1, G); q = lambda *p: (p[0], sg*p[1], p[2])
        hull([q(x, y, z) for x, y, z in ((-.05, -.055, -.045), (.05, -.055, -.045), (-.045, -.055, .03), (.045, -.055, .03), (-.03, .06, .0), (.04, .06, .0), (-.02, .06, .02), (.03, .06, .02))], hitam, M, .008)
        a = ball(.5, q(0, .115, .062), hitam, M, 5); a.scale = (.135, .225, .150); a.rotation_euler[2] = sg*rad(-6)
        for w in a.data.vertices:                                                             # kerucut: datar di belakang, kotak membulat
            c = w.co; e = .72
            for i in range(3): c[i] = math.copysign(abs(c[i]*2)**e/2, c[i])
            if c.x < 0: c.x *= .55
        c = ball(.5, q(-.030, .115, .062), mat('#C9D6DE', .03, 1), M, 4); c.scale = (.020, .185, .115); c.rotation_euler[2] = sg*rad(-6)
        tube([q(.052, .035, .048), q(.066, .10, .046), q(.052, .185, .050), q(.020, .222, .055)], .0055, sein, M)
        if sg < 0: J('S', bulat([(-1.33, .815), (-1.17, .815), (-1.17, .955), (-1.33, .955)], .035), .004, tutup=True, **k)                  # tutup bensin
        T('S', [(1.02, .795), (.875, .782), (.875, .802), (1.00, .812)], hitam, o=.006, tebal=.01, r=.004, **k)

def belakang(G, T, J, bodi, hitam, doff, celah, perak, krom, merah, merah2, sein, plate):
    # bumper bawah
    T('RW', [(-.94, .235), (.94, .235), (.90, .40), (.72, .475), (.56, .475), (.50, .43), (-.50, .43), (-.56, .475), (-.72, .475), (-.90, .40)], doff, o=.012, tebal=.03, r=.02, bevel=.005)
    T('R', [(-.46, .245), (.46, .245), (.38, .345), (-.38, .345)], perak, o=.024, tebal=.02, r=.02, bevel=.005); [T('R', [(y-.012, .258), (y+.012, .258), (y+.008, .325), (y-.008, .325)], doff, o=.027, tebal=.01, r=.004, bevel=0) for y in (-.27, -.09, .09, .27)]
    J('RW', [(-.93, .655), (.93, .655)], .007)
    # panel hitam penghubung lampu + garis krom
    T('RW', [(-.62, .835), (.62, .835), (.62, .925), (-.62, .925)], hitam, o=.010, tebal=.02, r=.008, bevel=.004); T('R', [(-.55, .842), (.55, .842), (.55, .852), (-.55, .852)], krom, o=.015, tebal=.01, r=.002, bevel=.002)
    emblem(letak(BD, 'R', 0, .893, G, .012), .060, krom, .006)
    for sg in (1, -1):
        k = dict(sg=sg, step=.02); L = [(.50, .800), (.50, .945), (.80, .975), (1.10, .985), (1.17, .960), (1.05, .875), (.97, .740), (.83, .725), (.76, .800)]
        T('RW', L, mat('#160507', .15, 0, 1), o=.008, tebal=.02, r=.015, bevel=.004, **k)
        T('RW', [(.52, .895), (.52, .930), (.80, .958), (1.10, .970), (1.135, .955), (1.05, .938), (.82, .922)], merah2, o=.013, tebal=.01, r=.006, bevel=.002, **k)
        T('RW', [(.865, .745), (.90, .910), (1.03, .925), (.955, .755)], merah, o=.013, tebal=.01, r=.010, bevel=.002, **k); T('RW', [(.885, .760), (.912, .890), (.935, .892), (.908, .762)], merah2, o=.017, tebal=.01, r=.004, bevel=.001, **k)
        T('RW', [(.60, .822), (.60, .872), (.86, .888), (.85, .830), (.79, .815)], mat('#D9DDE2', .15, .2, 1), o=.012, tebal=.01, r=.006, bevel=.002, **k); T('RW', [(.60, .822), (.60, .872), (.70, .878), (.70, .822)], sein, o=.0135, tebal=.01, r=.006, bevel=.002, **k)
        T('RW', L, cat_merah(), o=.020, tebal=.015, r=.015, bevel=.004, cembung=.004, **k)
        T('RW', [(.80, .500), (.815, .590), (.90, .600), (.885, .500)], hitam, o=.010, tebal=.02, r=.012, bevel=.003, **k); T('RW', [(.825, .515), (.834, .578), (.872, .583), (.862, .515)], merah, o=.015, tebal=.01, r=.006, bevel=.002, **k)
        J('RW', [(.655, .655), (.665, .728)], .006, sg=sg)
    # cekungan plat, lampu plat, gagang bagasi
    T('R', [(-.33, .665), (.33, .665), (.30, .828), (-.30, .828)], hitam, o=.004, tebal=.02, r=.02, bevel=.004); plat(letak(BD, 'R', 0, .742, G, .006), plate, doff)
    huruf(BD, 'R', 'ROCKY', .058, .43, .700, krom, G, .003, .003, 1.15); huruf(BD, 'R', 'ADS', .046, -.45, .704, krom, G, .003, .003, 1.1)
    for x in (.62,): cyl(.028, .12, (-1.75, x*-1, .232), krom, G, .004, (0, -90, 0)); cyl(.022, .003, (-1.8705, -x, .232), celah, G, 0, (0, -90, 0))
def cat_merah():
    m = kaca('#FF2020', .9, 'mika'); m.node_tree.nodes['Transparent BSDF'].inputs[0].default_value = (.95, .10, .09, 1); return m

def kabin(G, T, J, bodi, hitam, doff, celah, krom):
    K = KBN; zb = lambda x: float(tinggi(x, .76))
    # bentuk kaca: depan & belakang (y, z), samping (x, z)
    ax = lambda z, d=0: .905-(z-1.02)*1.30-d
    dp = [(-.665, 1.065), (.665, 1.065), (.505, 1.497), (-.505, 1.497)]; bl = [(-.565, 1.155), (.565, 1.155), (.47, 1.475), (-.47, 1.475)]
    s1 = [(ax(1.09, .20), 1.082), (ax(1.49, .06), 1.485), (-.145, 1.492), (-.125, zb(-.12)+.030)]; s2 = [(-.215, zb(-.2)+.030), (-.235, 1.492), (-.86, 1.482), (-1.075, 1.245), (-1.03, zb(-1.0)+.045), (-.95, zb(-.95)+.032)]; s3 = [(ax(1.09, .05), 1.082), (ax(1.09, .17), 1.082), (ax(1.25, .15), 1.215)]
    ke = lambda mode, P, r: (lambda Q: np.stack([K.cari(mode, Q[:, 0], Q[:, 1]), Q[:, 1]], 1))(rapat(bulat(P, r), .02))
    F, B, S = ke('F', dp, .05), ke('R', bl, .05), [ke('S', p, r) for p, r in ((s1, .03), (s2, .04))]
    # kerangka hitam: lembar parameter penuh [0..1], berlubang di tempat kaca
    C = 4.0; sk = lambda A: np.asarray(A)*(C, 1); half = lambda A: A[A[:, 0] > -1e-9]
    Fh = np.vstack([[(0, F[:, 1].min())], half(F)[np.argsort(-0*half(F)[:, 0])], [(0, F[:, 1].max())]]); vs, fs = [], []
    P = rapat([(-C, .985), (C, .985), (C, Z1), (-C, Z1)], .035); H = [sk(F)]+[sk(s*(g, 1)) for s in S for g in (1, -1)]; Bp = B.copy()
    # belakang melintasi sambungan +-1: lubang dibelah dua lewat takik di tepi
    Bk = Bp[Bp[:, 0] > 0]; Bk = Bk[np.argsort(Bk[:, 1])]; lo, hi = Bk[0, 1], Bk[-1, 1]; kanan = [(C, lo)]+[tuple(x) for x in sk(Bk)]+[(C, hi)]; kiri = [(-x, z) for x, z in kanan[::-1]]
    P = np.vstack([rapat([(-C, .985), (C, .985)], .035, False), rapat([(C, .985), (C, lo)], .03, False)[1:-1], kanan, rapat([(C, hi), (C, Z1)], .03, False)[1:], rapat([(C, Z1), (-C, Z1)], .035, False)[1:], rapat([(-C, Z1), (-C, hi)], .03, False)[1:-1], kiri, rapat([(-C, lo), (-C, .985)], .03, False)[1:-1]])
    v, f = isi(P, .035, H, .028); vs = K.titik(np.where(np.abs(v[:, 0]) < 1e-7, 1e-7, v[:, 0])/C, v[:, 1])[0].tolist(); fs = f.tolist()
    # atap melengkung menyatu dengan tepi atas kabin
    qs = np.linspace(-1, 1, 401); E = K.titik(qs, np.full(401, Z1))[0]; ks = np.concatenate([[0, .012, .03, .06, .10], np.linspace(.15, 1, 16)]); b = len(vs); punggung = halus([(.35, 1.532), (.2, 1.560), (0, 1.585), (-.4, 1.607), (-.9, 1.607), (-1.3, 1.592), (-1.7, 1.562)], .08)
    for i in range(401):
        c = np.array([np.clip(E[i, 0], -1.35, -.05), 0, 0]); e = E[i]
        for t in ks: p = e*(1-t)+c*t; p[2] = Z1+(punggung(p[0])-Z1)*(1-(1-t)**2.6); vs.append(p.tolist())
    n = len(ks); fs += [(b+i*n+j, b+(i+1)*n+j, b+(i+1)*n+j+1, b+i*n+j+1) for i in range(400) for j in range(n-1)]; mesh(vs, fs, hitam, G, 45, .0012)
    # pelapis plafon dalam supaya tidak bolong dilihat dari kaca
    gl = kaca(bening=.60); bening = kaca(bening=.80)
    def kc(mode, L, r, m, sg=1): tempel(K, mode, L, m, o=-.005, tebal=0, r=r, step=.04, sg=sg, G=G); selang(K, mode, bulat(L, r), .0055, doff, .0, G, sg, True)
    kc('F', dp, .05, bening); kc('R', bl, .05, gl)
    for sg in (1, -1):
        kc('S', s1, .03, bening, sg); kc('S', s2, .04, gl, sg)
        # bodi kuning naik di belakang pintu belakang: garis bahu menanjak, pilar D tetap hitam (atap melayang)
        tempel(K, 'S', [(-1.03, 1.06), (-1.105, 1.225), (-1.30, 1.275), (-1.66, 1.20), (-1.72, 1.06)], bodi, o=.007, tebal=.02, r=.02, step=.03, sg=sg, G=G, bevel=.006)
        J('S', [(-.18, zb(-.18)), (-.185, 1.515)], .006, K=K, sg=sg); selang(K, 'S', [(ax(1.05, .16), zb(.7)+.014), (.3, zb(.3)+.013), (-.3, zb(-.3)+.013), (-1.02, zb(-1.02)+.017)], .008, doff, .002, G, sg)
        selang(K, 'S', [(.10, 1.522), (-.4, 1.522), (-1.0, 1.522), (-1.42, 1.520)], .006, doff, .002, G, sg)
    # spoiler atap + lampu rem ketiga
    def sp(u, k): x = -1.60-.17*k-.0+.055*(abs(u)/.56)**2.5*(.4+.6*k); return x, u*(1-.05*k), 1.562-.030*k-.040*(abs(u)/.56)**2
    us = np.linspace(-.56, .56, 29); ka = np.linspace(-.6, 1, 9); A = [[sp(u, k) for u in us] for k in ka]; vv = [p for r in A for p in r]; n = 29; m_ = len(vv); vv += [(x+.012, y*.985, z-(.030 if i//n == 8 else .045)) for i, (x, y, z) in enumerate(vv)]
    ff = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(8) for j in range(n-1)]; ff += [tuple(m_+t for t in q[::-1]) for q in ff]; tp = [8*n+j for j in range(n)]; ff += [(tp[j], tp[j+1], m_+tp[j+1], m_+tp[j]) for j in range(n-1)]
    for j in (0, n-1): ff += [(i*n+j, (i+1)*n+j, m_+(i+1)*n+j, m_+i*n+j) for i in range(8)]
    bev(mesh(vv, ff, hitam, G, 40), .006); box((.012, .24, .012), (-1.768, 0, 1.512), mat('#C00A12', .2, 0, 1, .5), G, .003)
    # antena sirip hiu
    hull([(-1.30, y, 1.590) for y in (-.028, .028)]+[(-1.44, y, 1.585) for y in (-.032, .032)]+[(-1.455, 0, 1.655), (-1.43, 0, 1.658)], hitam, G, .008)
    # wiper depan + belakang, panel cowl
    cw = [K.titik(K.cari('F', np.array([y]), np.array([1.05])), np.array([1.05]), .035)[0][0] for y in np.linspace(-.60, .60, 21)]
    ribbon([Vector((p[0]+.015, p[1], 0)) for p in cw], .10, 1.050, doff, h=.02, parent=G)
    wf = lambda y, z, o=.016: tuple(K.titik(K.cari('F', np.array([y]), np.array([z])), np.array([z]), o)[0][0])
    for y0, y1, L in ((-.50, .02, 1), (.06, .52, 1)):
        tube([wf(y0, 1.055, .02), wf(y0+(y1-y0)*.5, 1.085, .03), wf(y0+(y1-y0)*.62, 1.092, .026)], .0065, doff, G); tube([wf(y0+(y1-y0)*t, 1.075+.022*t, .010) for t in np.linspace(.08, 1.08, 8)], .006, mat('#0A0B0D', .5), G); ball(.016, wf(y0, 1.055, .02), doff, G, 3)
    wr = lambda y, z, o: tuple(K.titik(K.cari('R', np.array([y]), np.array([z])), np.array([z]), o)[0][0])
    ball(.024, wr(0, 1.145, .012), doff, G, 3); tube([wr(0, 1.145, .022), wr(-.14, 1.175, .022)], .008, doff, G); tube([wr(-.02+-.30*t, 1.168+.02*t, .010) for t in np.linspace(0, 1, 6)], .006, mat('#0A0B0D', .5), G)
    interior(G, doff)

def interior(G, doff):
    kain = mat('#23262B', .85); kain2 = mat('#3A3F47', .8); pl = mat('#15171A', .6); setir = -1            # setir kanan (Indonesia) = sisi -Y
    box((2.75, 1.36, .05), (-.42, 0, .56), pl, G, .01); [box((2.6, .05, .42), (-.4, sg*.70, .60), pl, G, .01) for sg in (1, -1)]
    hull([(x, y, z) for y in (-.66, .66) for x, z in ((.86, .70), (.86, 1.02), (.62, 1.045), (.50, 1.00), (.47, .90), (.58, .70))], pl, G, .025)
    hull([(x, y, z) for y in (-.10, .13) for x, z in ((.50, 1.03), (.488, 1.03), (.475, 1.15), (.487, 1.15))], mat('#0B1420', .1, 0, 1), G, .004); hull([(x, setir*.36+y, z) for y in (-.19, .19) for x, z in ((.62, 1.03), (.52, 1.03), (.56, 1.085), (.64, 1.07))], pl, G, .015)
    S = empty((.40, setir*.36, 1.00), 0, 1, G); S.rotation_euler = (0, rad(-66), 0); tube([(.17*math.cos(a), .17*math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 25)[:-1]], .016, pl, S, True)
    ball(.055, (0, 0, -.012), pl, S, 3, (1, 1.2, .5)); [tube([(.03*math.cos(a), .03*math.sin(a), -.01), (.165*math.cos(a), .165*math.sin(a), 0)], .013, kain2, S) for a in (rad(90), rad(-90), math.pi)]
    def jok(x, y, w=.46, kepala=True):
        J = empty((x, y, .60), 0, 1, G); hull([(a, b*w/2, z) for b in (-1, 1) for a, z in ((-.20, .02), (.30, .02), (.32, .17), (.24, .21), (-.20, .16))], kain, J, .035)
        hull([(a, b*w/2*k, z) for b in (-1, 1) for a, z, k in ((-.14, .14, 1), (-.26, .12, 1), (-.27, .70, .86), (-.36, .68, .86))], kain, J, .04); hull([(a, b*w*.27, z) for b in (-1, 1) for a, z in ((-.13, .20), (-.24, .62), (-.27, .30))], kain2, J, .02)
        for q in ([0] if kepala is True else kepala): hull([(a, q+b*.115, z) for b in (-1, 1) for a, z in ((-.275, .76), (-.355, .75), (-.29, .92), (-.36, .91))], kain, J, .03); [cyl(.007, .12, (-.315, q+b*.05, .66), mat('#C5CAD0', .2, 1), J, 0, n=12) for b in (-1, 1)]
    jok(.02, .36); jok(.02, -.36); jok(-.86, 0, 1.24, (-.40, .40)); box((.10, .20, .06), (.30, 0, 1.44), pl, G, .015)

# ------------------------------------------------------------------ gambar
PANDANG = dict(depan_serong=((.05, 0, .76), 11.5, 52, 10, 146, 16/9), samping=((.03, 0, .80), 13, 0, 4, 176, 16/9), belakang_serong=((-.05, 0, .78), 11.5, -128, 12, 146, 16/9), depan=((0, 0, .82), 13, 90, 5, 222, 16/9), belakang=((0, 0, .82), 13, -90, 6, 222, 16/9),
               detail_lampu=((1.86, -.42, .66), 6, 58, 10, 190, 16/9), detail_velg=((FW, -.80, .40), 6, 12, 5, 165, 16/9), atas=((0, 0, .7), 13, 40, 48, 74, 16/9))
def studio():
    """studio bersih: latar lembut, softbox besar supaya pantulan bodi rapi"""
    s = bpy.context.scene; stage('#C9D6E2', (38, 0, 40), 1.0, .42, '#FFF3E2'); G = bpy.data.objects
    def soft(loc, ke, e, a, b, c='#FFFFFF'):
        l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = a, b; l.energy = e; l.color = lin(c); o = bpy.data.objects.new('a', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(ke)-o.location).to_track_quat('-Z', 'Y').to_euler(); return o
    soft((0, 0, 6), (0, 0, 0), 230, 5, 2.2); soft((6, -5, 3.2), (0, 0, .7), 260, 3, 2.4, '#FFF0DC'); soft((-6, -5, 3), (0, 0, .7), 190, 3, 2.4, '#E2EEFF'); soft((5.5, 5, 2.6), (0, 0, .8), 160, 2.5, 2, '#E2EEFF'); soft((-6, 5, 3), (0, 0, .8), 160, 3, 2)
def adegan(n):
    reset(); studio(); G = rocky(steer=22 if n in ('depan_serong', 'detail_velg') else 0, lights=.35); t, d, az, el, lensa, asp = PANDANG[n]
    latar = [o for o in bpy.data.objects if o.name.startswith('m') and o.data and hasattr(o.data, 'polygons') and max((abs(v.co.x) for v in o.data.vertices), default=0) > 150]
    for o in latar: o.rotation_euler[2] = rad(az)                                                # layar latar selalu di belakang mobil
    camera(t, d, az, el, lensa)
def poster(jalur, w, spp):
    """Rocky di panggung showroom, Dio di sampingnya"""
    import ruang as RU; from gaya import wajah_terbuka; from ruang import Tokoh
    Tokoh.wajah = wajah_terbuka; reset(); RU.showroom(mobil=False)(1.); RU.cahaya_showroom(); s = bpy.context.scene; s.view_settings.exposure = -.30
    rocky((.75, 2.75, .03), -58, 1.38, steer=16, lights=.5); RU.papan_mobil((-2.35, 3.9, .02), 12, 'ROCKY')
    D = Tokoh('dio', (-1.12, -.35, 0), 10, 1.5)
    D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.52, -.30, 1.12), siku_ka=(.6, .2, -1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='tawa', condong=(-2, 3, 0), kepala_rot=(0, 4, 6),
           kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14))
    RU.lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (-1, 0, 1.8)); RU.lampu_area((4.5, -4.5, 3.6), 3, 200, '#FFF4E6', (1, 1.8, .8))
    camera((-.05, 0, 2.05), 14.5, 0, 6, 62); c = s.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((-.5, .2, 1.6)); c.dof.aperture_fstop = 1.1
    render(jalur, w, w*16//9, spp)

def lembar(d):
    """satu lembar gabungan dari render terpisah"""
    from PIL import Image, ImageDraw, ImageFont
    W, m = 2400, 40; L = Image.new('RGB', (W, 2290), '#F2F4F7'); g = ImageDraw.Draw(L); f = lambda s, w=900: ImageFont.truetype(f'{HERE}/fonts/Inter-{w}.ttf', s)
    g.text((m, 34), 'DAIHATSU ROCKY', font=f(76), fill='#14213D'); g.rectangle((m, 134, m+150, 144), fill='#FFB700'); g.text((W-m, 74), 'Model 3D  |  Seri Sales', font=f(36, 800), fill='#5B6678', anchor='ra')
    a, b = (W-3*m)//2, (W-4*m)//3; y = 175
    for baris, w in ((('depan_serong', 'belakang_serong'), a), (('samping', 'depan'), a), (('belakang', 'detail_lampu', 'detail_velg'), b)):
        h = w*9//16
        for i, n in enumerate(baris):
            x = m+i*(w+m); im = Image.open(f'{d}/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS); k = Image.new('L', (w, h), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w-1, h-1), 22, fill=255); L.paste(im, (x, y), k)
            t = n.replace('_', ' ').capitalize(); q = f(26, 800); g.rounded_rectangle((x+18, y+18, x+42+g.textlength(t, font=q), y+62), 10, fill='#14213D'); g.text((x+30, y+40), t, font=q, fill='white', anchor='lm')
        y += h+m
    L.crop((0, 0, W, y)).save(f'{d}/lembar_rocky.png')

if __name__ == '__main__':
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); w = int(A[2]) if len(A) > 2 else 1600; spp = int(A[3]) if len(A) > 3 else 64
    for n in A[1].split(','):
        if n == 'poster': poster(os.path.abspath(f'{A[0]}/poster_rocky.png'), min(w, 1080), spp); continue
        if n == 'lembar': lembar(A[0]); continue
        adegan(n); render(os.path.abspath(f'{A[0]}/{n}.png'), w, int(w/PANDANG[n][5]), spp)
