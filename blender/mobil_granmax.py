"""Daihatsu Gran Max Pick Up 1.5 (bak 3 arah) versi kartun 3D, dibangun sepenuhnya dari kode.
Ukuran asli (mm): 4195 x 1665 x 1850, jarak sumbu roda 2650, bak 2350 x 1585 x 360, ban 175/80 R14. 1 satuan = 1 meter,
sama dengan car() (Ayla) di lib.py: moncong ke +X, lantai z=0, roda terdaftar di WHEELS sehingga drive(G, jarak) tetap jalan.

    G = granmax((0, 0, 0), rot=-38, steer=20, bak=.5)
    buka_bak(G, belakang=.5, kiri=1, kanan=0)      # tiga pintu bak; .5 = rata, 1 = menggantung

Kabin = satu permukaan mulus S(u, t). Pintu, kaca, lampu dan grille adalah potongan dari permukaan yang sama, jadi celahnya selalu pas."""
import numpy as np
from lib import *
from mathutils.geometry import delaunay_2d_cdt      # setelah bpy (dari lib)
pi = math.pi; S_, C_ = math.sin, math.cos
FX, RX, RR = 1.325, -1.325, .315          # sumbu depan, sumbu belakang, jari-jari roda
XB, RC, ZR = .365, .07, 1.735             # dinding belakang kabin, sudut belakang, awal lengkung atap
PINTU = {}                                # nama mobil -> engsel tiga pintu bak

# ------------------------------------------------------------------ permukaan kabin
def halus(T):
    """interpolasi kubik monoton"""
    X = [a for a, _ in T]; Y = [b for _, b in T]; n = len(T); d = [(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)]
    m = [d[0]]+[0 if d[i-1]*d[i] <= 0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1, n-1)]+[d[-1]]
    def f(x):
        x = max(X[0], min(X[-1], x)); i = next((k for k in range(n-1) if x <= X[k+1]), n-2); h = X[i+1]-X[i]; t = (x-X[i])/h
        return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h*m[i]+(3*t*t-2*t**3)*Y[i+1]+(t**3-t*t)*h*m[i+1]
    return f
DEPAN = halus([(.20, 1.985), (.28, 2.035), (.38, 2.058), (.50, 2.062), (.585, 2.046), (.62, 2.030), (.72, 2.020), (.82, 1.992), (.92, 1.940), (1.0, 1.872), (1.055, 1.800), (1.10, 1.745), (1.25, 1.612), (1.45, 1.430), (1.62, 1.270), (1.70, 1.186), (1.735, 1.135)])
LEBAR = halus([(.20, .785), (.30, .818), (.45, .828), (.60, .832), (.85, .832), (1.0, .824), (1.08, .812), (1.25, .787), (1.45, .754), (1.62, .725), (1.70, .706), (1.735, .686)])
DALAM = halus([(.20, .46), (.6, .52), (1.0, .50), (1.1, .46), (1.735, .36)])
PANGKAT = halus([(.20, 3.4), (.6, 3.3), (1.0, 3.0), (1.1, 3.0), (1.735, 3.2)])

def _cincin(u, z):
    f, w, A, p = DEPAN(z), LEBAR(z), DALAM(z), PANGKAT(z); xc = f-A; sg = 1
    if u < 0: u, sg = -u, -1
    if u <= 1:
        a = u*pi/2; r = (abs(C_(a)/A)**p+abs(S_(a)/w)**p)**(-1/p); return xc+r*C_(a), sg*r*S_(a)
    if u <= 2:
        y = w
        if z < .85:                                             # bibir spatbor
            x = xc-(u-1)*(xc-XB-RC); d = math.hypot(x-FX, z-RR); y += .010*max(0, 1-abs(d-.395)/.05)**2*(3-2*max(0, 1-abs(d-.395)/.05))
        return xc-(u-1)*(xc-XB-RC), sg*y
    if u <= 2.4: a = (u-2)/.4*pi/2; return XB+RC-RC*S_(a), sg*(w-RC+RC*C_(a))
    return XB, sg*(w-RC)*(1-(u-2.4))

def P(u, t):
    if t <= ZR: x, y = _cincin(u, t); return Vector((x, y, t))
    k = 1-(t-ZR)/.6; x, y = _cincin(u, ZR); c = .5*(DEPAN(ZR)+XB); return Vector((c+(x-c)*k, y*k, ZR+.092*(1-abs(k)**3)))
def N(u, t):
    if t > ZR+.56: return Vector((0, 0, 1))
    e = 2e-3; a = P(u+e, t)-P(u-e, t); b = P(u, t+e)-P(u, max(.2, t-e)); n = a.cross(b); return n.normalized() if n.length > 1e-12 else Vector((0, 0, 1))

def _cari(f, v, a, b, naik):
    for _ in range(34):
        m = (a+b)/2
        if (f(m) < v) == naik: a = m
        else: b = m
    return (a+b)/2
def dari_x(x, z): return _cari(lambda u: P(u, z).x, x, 0, 2, False)         # sisi: (x, z) -> u
def dari_y(y, z): return math.copysign(_cari(lambda u: P(u, z).y, abs(y), 0, 1, True), y)
def dari_b(y, z): return 3.4-y/(LEBAR(z)-RC)                                # belakang
PETA = dict(x=dari_x, y=dari_y, b=dari_b, U=lambda a, z: a/1.2)

# ------------------------------------------------------------------ poligon 2D
def bulat(Q, r=.03, n=6, langkah=.02):
    """tumpulkan sudut lalu rapatkan titik; r boleh daftar per sudut"""
    Q = [np.array(q, float) for q in Q]; m = len(Q); r = r if isinstance(r, (list, tuple)) else [r]*m; out = []
    for i in range(m):
        a, b, c = Q[i-1], Q[i], Q[(i+1) % m]; la, lc = np.linalg.norm(a-b), np.linalg.norm(c-b); d = min(r[i], la*.48, lc*.48)
        if d < 1e-4: out.append(b); continue
        p, q = b+(a-b)/la*d, b+(c-b)/lc*d; out += [(1-t)**2*p+2*t*(1-t)*b+t*t*q for t in (k/n for k in range(n+1))]
    L = []
    for a, b in zip(out, out[1:]+out[:1]):
        k = max(1, math.ceil(np.linalg.norm(b-a)/langkah)); L += [a+(b-a)*j/k for j in range(k)]
    return L
def geser(Q, d):
    """d > 0 melebar"""
    n = len(Q); A = sum(Q[i][0]*Q[(i+1) % n][1]-Q[(i+1) % n][0]*Q[i][1] for i in range(n)); s = 1 if A > 0 else -1; out = []
    for i in range(n):
        a, b, c = Q[i-1], Q[i], Q[(i+1) % n]; e, f = b-a, c-b; e = e/(np.linalg.norm(e)+1e-12); f = f/(np.linalg.norm(f)+1e-12)
        v = np.array([e[1]+f[1], -e[0]-f[0]])*s; v = v/(np.linalg.norm(v)+1e-12); out.append(b+v*d/max(.5, abs(v[0]*e[1]-v[1]*e[0])))
    return out
def peta(Q, c): return [(PETA[c](a, b), b) for a, b in Q]
def dalam_(px, py, Q):
    Q = np.asarray(Q); x0, y0 = Q[:, 0], Q[:, 1]; x1, y1 = np.roll(x0, -1), np.roll(y0, -1); r = np.zeros(len(px), bool)
    for a, b, c, d in zip(x0, y0, x1, y1):
        if b == d: continue
        k = (b > py) != (d > py); r ^= k & (px < (c-a)*(py-b)/(d-b)+a)
    return r

def lembar(luar, lubang, m, G, o=0, tebal=.018, cermin=True, langkah=.028, bibir=.0035, balik=False, tengah=True):
    """potongan permukaan kabin: luar & lubang = poligon (u, t); o = jarak ke luar; tebal = bibir tepi yang masuk ke dalam"""
    V, E = [], []
    for Q in [luar]+lubang:
        b = len(V); V += [tuple(q) for q in Q]; E += [(b+i, b+(i+1) % len(Q)) for i in range(len(Q))]
    A = np.array(luar); u0, u1, t0, t1 = max(A[:, 0].min(), 0) if cermin else A[:, 0].min(), min(A[:, 0].max(), 3.4), A[:, 1].min(), min(A[:, 1].max(), ZR+.6)
    if cermin and A[:, 0].min() < 0: b = len(V); V += [(0, t0-.1), (0, t1+.1)]; E.append((b, b+1))
    if A[:, 0].max() > 3.4: b = len(V); V += [(3.4, t0-.1), (3.4, t1+.1)]; E.append((b, b+1))
    if A[:, 1].max() > ZR+.6: b = len(V); V += [(u0-.1, ZR+.6), (3.5, ZR+.6)]; E.append((b, b+1))
    us = sorted({0., 1., 2., 3.4} | {i*langkah/1.2 for i in range(-60, int(2.4/langkah))} | {2+.04*i for i in range(11)} | {2.4+.05*i for i in range(21)}); ts = [.2+langkah*i*.8 for i in range(int(2.2/langkah/.8))]
    g = np.array([(u, t) for u in us if u0-1e-9 <= u <= u1+1e-9 for t in ts if t0 < t < t1])
    if len(g):
        k = dalam_(g[:, 0], g[:, 1], luar)
        for Q in lubang: k &= ~dalam_(g[:, 0], g[:, 1], Q)
        V += [tuple(q) for q in g[k]]
    vo, _, fo = delaunay_2d_cdt([Vector(v) for v in V], E, [], 0, 1e-6)[:3]
    vo = np.array([tuple(v) for v in vo]); F = np.array([tuple(f) for f in fo]); c = vo[F].mean(1); k = dalam_(c[:, 0], c[:, 1], luar) & (c[:, 0] < 3.4) & (c[:, 1] < ZR+.6)
    if cermin: k &= c[:, 0] > 0
    for Q in lubang: k &= ~dalam_(c[:, 0], c[:, 1], Q)
    ar = (vo[F[:, 1]]-vo[F[:, 0]])[:, 0]*(vo[F[:, 2]]-vo[F[:, 0]])[:, 1]-(vo[F[:, 1]]-vo[F[:, 0]])[:, 1]*(vo[F[:, 2]]-vo[F[:, 0]])[:, 0]
    F = F[k & (abs(ar) > 1e-10)]; pakai = sorted(set(F.ravel())); no = {a: i for i, a in enumerate(pakai)}; F = [tuple(no[a] for a in f) for f in F]
    uv = [tuple(vo[a]) for a in pakai]; nr = [N(*q) for q in uv]; vs = [P(*q)+n*o for q, n in zip(uv, nr)]
    if tebal:
        hit = {}
        for f in F:
            for i in range(3): e = (f[i], f[(i+1) % 3]); hit.setdefault(frozenset(e), []).append((e, f))
        tepi = [v[0] for v in hit.values() if len(v) == 1]; tepi = [(e, f) for e, f in tepi if not ((cermin and max(abs(uv[e[0]][0]), abs(uv[e[1]][0])) < 1e-5) or min(uv[e[0]][0], uv[e[1]][0]) > 3.4-1e-5 or min(uv[e[0]][1], uv[e[1]][1]) > ZR+.6-1e-5)]
        co = {}
        for (a, b), f in tepi:
            d = next(x for x in f if x not in (a, b)); t = (vs[b]-vs[a]).normalized(); c_ = t.cross(nr[a]+nr[b]).normalized()
            if c_.dot(vs[d]-vs[a]) > 0: c_ = -c_
            for x in (a, b): co[x] = co.get(x, Vector())+c_
        R1, R2 = {}, {}
        for x, c_ in co.items():
            c_ = c_.normalized(); n = nr[x]; R1[x] = len(vs); vs.append(vs[x]-n*bibir+c_*bibir*.6); nr.append((n+c_).normalized()); R2[x] = len(vs); vs.append(vs[x]-n*tebal+c_*bibir*.7); nr.append(c_)
        for (a, b), f in tepi: F += [(a, b, R1[b], R1[a]), (R1[a], R1[b], R2[b], R2[a])]
    F = [f if (vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]).dot(nr[f[0]]+nr[f[1]]+nr[f[2]]) >= 0 else f[::-1] for f in F]
    if cermin: n0 = len(vs); vs += [Vector((v.x, -v.y, v.z)) for v in vs]; nr += [Vector((v.x, -v.y, v.z)) for v in nr]; F += [tuple(i+n0 for i in f[::-1]) for f in F]
    if balik: F = [f[::-1] for f in F]; nr = [-n for n in nr]
    me = bpy.data.meshes.new('kabin'); me.from_pydata(vs, [], F); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.normals_split_custom_set_from_vertices(nr)
    return link('kabin', me, m, G)

# ------------------------------------------------------------------ bahan
def kaca(nama, warna, kuat=.10, tepi=.85):
    """kaca tipis: tembus pandang + pantulan"""
    nama = 'granmax_'+nama; m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); a = t.nodes.new('ShaderNodeBsdfTransparent'); b = t.nodes.new('ShaderNodeBsdfGlossy'); x = t.nodes.new('ShaderNodeMixShader'); f = t.nodes.new('ShaderNodeLayerWeight'); o = t.nodes.new('ShaderNodeOutputMaterial'); r = t.nodes.new('ShaderNodeMapRange')
    a.inputs[0].default_value = (*lin(warna), 1); b.inputs[0].default_value = (1, 1, 1, 1); b.inputs[1].default_value = .02; f.inputs[0].default_value = .35; r.inputs[3].default_value = kuat; r.inputs[4].default_value = tepi
    t.links.new(f.outputs['Facing'], r.inputs[0]); t.links.new(r.outputs[0], x.inputs[0]); t.links.new(a.outputs[0], x.inputs[1]); t.links.new(b.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0]); return m

def bubut(prof, m, G, n=96, smooth=40, fr=None):
    """benda putar terhadap sumbu Y; prof = [(r, y)]; fr(r, y, a) boleh mengubah jari-jari"""
    vs = [((fr(r, y, 2*pi*i/n) if fr else r)*S_(2*pi*i/n), y, (fr(r, y, 2*pi*i/n) if fr else r)*C_(2*pi*i/n)) for r, y in prof for i in range(n)]
    return mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)], m, G, smooth)

def pipa(a, b, r, m, G, n=20): return tube([a, b], r, m, G, False, False)
def kotak8(x0, x1, y0, y1, z0, z1, m, G, bv=.006): return box((x1-x0, y1-y0, z1-z0), ((x0+x1)/2, (y0+y1)/2, z0), m, G, bv)

# ------------------------------------------------------------------ roda kaleng
def roda(G, x, sg, steer):
    W = empty((0, 0, 0), 0, 1, empty((x, sg*.722, RR), (steer if x > 0 else 0)+(0 if sg > 0 else 180), 1, G)); WHEELS.setdefault(G.name, []).append((W, sg))
    kr = mat('#17181C', .72); al = mat('#C3C8D0', .30, .55, .5); gl = mat('#0B0C0F', .7)
    ys = [-.0875, -.083, -.074, -.066, -.052, -.050, -.040, -.038, -.022, -.017, -.007, -.004, .004, .007, .017, .022, .038, .040, .050, .052, .066, .074, .083, .0875]
    def tapak(r, y, a):
        if r < RR-.02: return r
        q = 1 if any(abs(abs(y)-c) < .007 for c in (.045, .0)) else 0; k = (a*30/pi+(0 if abs(y) < .045 else .5)+(4*y if abs(y) < .045 else 0)) % 1
        s = .6 if abs(y) < .046 else 1; q = max(q, s if k < .16 else 0); return r-.0075*q
    prof = [(.182, -.075), (.20, -.084), (.235, -.0875), (.27, -.086), (.293, -.082)]+[(RR-.012*max(0, (abs(y)-.066)/.0215)**2, y) for y in ys[2:-2]]+[(.293, .082), (.285, .0855), (.281, .0862), (.262, .0878), (.258, .0868), (.235, .088), (.212, .087), (.2, .084), (.182, .075)]
    bubut(prof, kr, W, 480, 28, tapak)
    bubut([(.186, .070), (.193, .083), (.190, .087), (.184, .084), (.178, .070), (.172, .050), (.168, .020), (.160, .012), (.150, .016), (.135, .034), (.118, .044), (.098, .046), (.080, .038), (.070, .036), (.060, .042), (.034, .046), (.0, .046)], al, W, 96, 60)
    bubut([(.178, .070), (.176, -.07), (.182, -.078)], al, W, 64, 60)
    for k in range(10):
        a = 2*pi*k/10; c = (.127*S_(a), .0385, .127*C_(a)); E = empty(c, 0, 1, W); E.rotation_euler = (0, a, 0); D = empty((0, 0, 0), 0, 1, E); D.rotation_euler = (math.radians(24), 0, 0)
        o = cyl(.0165, .010, (0, .0005, 0), gl, D, .002, (-90, 0, 0), 24); o.scale = (1.15, 1, 1); q = tube([(.0205*C_(t), .0065, .0178*S_(t)) for t in (2*pi*i/24 for i in range(24))], .0028, al, D, True)
    for k in range(5): a = 2*pi*k/5+.3; cyl(.0095, .016, (.057*S_(a), .040, .057*C_(a)), mat('#8C929C', .3, .9), W, .002, (-90, 0, 0), 6)
    cyl(.034, .030, (0, .040, 0), mat('#23262C', .45), W, .008, (-90, 0, 0), 40)
    cyl(.15, .05, (0, -.05, 0), mat('#4A4F58', .5, .6), W, .01, (-90, 0, 0), 48)

# ------------------------------------------------------------------ dinding bak berlekuk
def daun(G, L, H, m, T=.034, bagian=4, lekuk=.009):
    """pelat pintu bak: x = -L/2..L/2, z = 0..H, sisi luar ke +Y"""
    tp = [0, .0015, .004, .008, .014]; sx = lambda t: t*t*(3-2*t); w = .014
    lis = [(-L/2+.045+(L-.09)*i/bagian+(.022 if i else .0), -L/2+.045+(L-.09)*(i+1)/bagian-(.022 if i < bagian-1 else 0)) for i in range(bagian)]; zl = [(.050, H*.5-.014), (H*.5+.014, H-.062)]
    ax = {-L/2+t for t in tp} | {L/2-t for t in tp}; az = {t for t in tp} | {H-t for t in tp}
    for a, b in lis: ax |= {a+w*k/4 for k in range(5)} | {b-w*k/4 for k in range(5)}
    for a, b in zl: az |= {a+w*k/4 for k in range(5)} | {b-w*k/4 for k in range(5)}
    def rapat(A, mx):
        A = sorted(A); o = [A[0]]
        for a in A[1:]:
            if a-o[-1] < 2e-4: continue
            k = max(1, math.ceil((a-o[-1])/mx)); p = o[-1]; o += [p+(a-p)*j/k for j in range(1, k+1)]
        return o
    X, Z = rapat(ax, .08), rapat(az, .04); r = .014
    def dl(v, a, b): return sx(max(0, min(1, (v-a)/w)))*sx(max(0, min(1, (b-v)/w)))
    def y(x, z, luar):
        d = min(x+L/2, L/2-x, z, H-z); e = r-math.sqrt(max(0, r*r-(r-min(d, r))**2)); q = max((dl(x, a, b) for a, b in lis))*max(dl(z, a, b) for a, b in zl)
        return (T/2-e-lekuk*q) if luar else -(T/2-e-lekuk*.0)
    nx, nz = len(X), len(Z); vs = [(x, y(x, z, 1), z) for x in X for z in Z]+[(x, y(x, z, 0), z) for x in X for z in Z]; b = nx*nz; q = lambda i, j: i*nz+j
    fs = [(q(i, j), q(i, j+1), q(i+1, j+1), q(i+1, j)) for i in range(nx-1) for j in range(nz-1)]; fs += [tuple(b+k for k in f[::-1]) for f in fs]
    K = [q(i, 0) for i in range(nx)]+[q(nx-1, j) for j in range(1, nz)]+[q(i, nz-1) for i in range(nx-2, -1, -1)]+[q(0, j) for j in range(nz-2, 0, -1)]; fs += [(K[i], K[(i+1) % len(K)], b+K[(i+1) % len(K)], b+K[i]) for i in range(len(K))]
    o = mesh(vs, fs, m, G, 50); o.modifiers.new('n', 'WEIGHTED_NORMAL').weight = 90; return o

def buka_bak(G, belakang=None, kiri=None, kanan=None):
    """0 tertutup, .5 rata seperti meja, 1 menggantung ke bawah"""
    for E, v in zip(PINTU[G.name], (belakang, kiri, kanan)):
        if v is not None: E.rotation_euler[0] = -math.radians(174*max(0, min(1, v)))

def emblem(loc, s, m, G, rot=(0, 0, 0)):
    """lambang D Daihatsu, menghadap +X"""
    E = empty(loc, 0, s, G); E.rotation_euler = [math.radians(a) for a in rot]
    L = [(-.50, .30), (-.10, .40), (.28, .34), (.50, .10), (.44, -.18), (.12, -.38), (-.30, -.38), (-.52, -.34), (-.34, -.10), (-.22, .10), (-.30, .22)]; D = [(-.02, .20), (.16, .17), (.27, .05), (.22, -.10), (.04, -.21), (-.14, -.21), (-.05, -.04), (.02, .10)]
    cu = bpy.data.curves.new('emblem', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = .05; cu.bevel_depth = .035; cu.bevel_resolution = 3
    for Q in (bulat(L, .16, 8, .06), bulat(D, .06, 8, .06)):
        sp = cu.splines.new('POLY'); sp.points.add(len(Q)-1); sp.use_cyclic_u = True
        for t, q in zip(sp.points, Q): t.co = (q[0], q[1], 0, 1)
    o = link('emblem', cu, m, E); o.rotation_euler = (pi/2, 0, pi/2); return E

# ------------------------------------------------------------------ mobil
def granmax(loc=(0, 0, 0), rot=0, scale=1, color=None, parent=None, steer=0, plate='GRANMAX', lights=0, bak=0):
    G = empty(loc, rot, scale, parent)
    cat = mat(color or '#07080A', .221, 0, 1); cat.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .18
    hit = mat('#101216', .5); doff = mat('#1B1E24', .55); gelap = mat('#040506', .85); int_ = mat('#3A3F49', .7); karet = mat('#0A0B0D', .6)
    chrome = mat('#DDE2E8', .14, 1); besi = mat('#15171B', .5, .2); perak = mat('#B9BFC8', .28, .9); kc = kaca('kaca', '#B9CBD0', .10); bening = kaca('bening', '#F6FAFF', .03, .5)

    # ---------------- garis potong
    busur = lambda r, a0, a1, n=30: [(FX+r*C_(math.radians(a0+(a1-a0)*i/n)), RR+r*S_(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    RA = .385; bw = lambda r, z: math.degrees(math.asin((z-RR)/r))
    arch = busur(RA, bw(RA, .325), 180-bw(RA, .375))
    garis_bawah = [(-.1, .235), (.35, .235), (.7, .25)]+[(dari_x(x, z), z) for x, z in arch]+[(u, .375) for u in np.arange(math.ceil(dari_x(arch[-1][0], .375)/.05+.2)*.05, 3.55, .05)]
    luar = bulat(garis_bawah+[(3.5, .4), (3.5, 2.4), (-.1, 2.4)], 0)
    # bemper: sampai busur roda
    bp = [(-.1, .245), (.35, .245), (.7, .26)]+[(dari_x(x, z), z) for x, z in busur(RA+.006, bw(RA+.006, .335), bw(RA+.006, .592), 12)]+[(.9, .600), (.6, .600), (.3, .600), (-.1, .600)]
    rapat = lambda Q: bulat(Q, 0)                                  # titik rapat supaya tepi ikut melengkung
    bemper = rapat(bp)
    bemper_l = rapat([(-.12, .20), (.7, .20), (dari_x(FX+RA-.03, .30), .22), (dari_x(FX+RA-.03, .33), .33)]+[(dari_x(x, z), z) for x, z in busur(RA-.012, bw(RA-.012, .345), bw(RA-.012, .575), 12)]+[(dari_x(FX+.268, .606), .606), (.9, .607), (.6, .607), (.3, .607), (-.12, .607)])
    pintu_ = bulat([(.445, .425), (.445, 1.675), (.50, 1.700), (.985, 1.700), (1.235, 1.10), (1.235, .83), (1.13, .735), (1.02, .66), (.925, .53), (.895, .425)], [.03, .04, .04, .05, .08, .08, .09, .09, .09, .03])
    k_pintu = bulat([(.520, 1.115), (.520, 1.640), (.950, 1.640), (1.128, 1.115)], [.04, .05, .05, .03])
    k_segi = bulat([(1.180, 1.120), (1.035, 1.560), (1.405, 1.120)], [.025, .02, .03])
    depan_ = lambda z: .738+(z-1.10)*(-.105/.6)                                                      # setengah lebar kaca depan
    k_dep = bulat([(-.12, 1.112)]+[(depan_(1.112), 1.112), (depan_(1.685)-.005, 1.685), (-.12, 1.698)], [0, .045, .06, 0])
    k_dep = [np.array(((dari_y(a, z) if a > 0 else a*1.3), z)) for a, z in k_dep]
    k_bel = bulat([(-.12, 1.20), (.49, 1.20), (.46, 1.60), (-.12, 1.60)], [0, .05, .05, 0]); k_bel = [np.array((3.4-a/(LEBAR(z)-RC), z)) for a, z in k_bel]
    lampu_ = bulat([(.520, .668), (.500, .760), (.560, .835), (.80, .935), (1.05, .978), (1.29, .972), (1.345, .930), (1.27, .820), (1.13, .720), (.96, .665)], [.03, .04, .06, .1, .08, .04, .03, .07, .08, .06])
    gril = bulat([(-.12, .668), (.425, .668), (.455, .715), (.425, .775), (-.12, .785)], [0, .025, .025, .025, 0])
    mulut = bulat([(-.12, .295), (.52, .295), (.59, .335), (.54, .455), (.50, .475), (-.12, .475)], [0, .035, .035, .04, .04, 0])
    kabut = bulat([(.665, .345), (.655, .455), (.835, .465), (.845, .40), (.825, .345)], .025)
    kap = bulat([(-.12, .840), (.40, .840), (.62, .905), (.95, .995), (1.10, 1.030), (.95, 1.052), (-.12, 1.056)], [0, .08, .08, .06, .02, .02, 0])
    cowl = bulat([(-.12, 1.064), (.98, 1.060), (1.02, 1.085), (-.12, 1.096)], [0, .01, .015, 0])
    X = lambda Q: [np.array(q) for q in peta(Q, 'x')]; U = lambda Q: [np.array(q) for q in peta(Q, 'U')]
    # ---------------- panel cat
    lub = [bemper_l, X(geser(pintu_, .0035)), X(k_segi), k_dep, k_bel, U(geser(lampu_, .004)), U(gril), U(geser(kap, .003)), U(cowl)]
    lembar(luar, lub, cat, G)
    lembar(bemper, [U(mulut), U(kabut)], cat, G, .004, .03)
    lembar(X(geser(pintu_, -.0035)), [X(k_pintu)], cat, G)
    lembar(U(geser(kap, -.003)), [], cat, G); lembar(U(cowl), [], hit, G, -.004)
    # lapisan dalam (menutup celah, jadi trim interior)
    lem = [k_dep, k_bel, X(geser(k_pintu, .01)), X(geser(k_segi, .008)), U(geser(lampu_, .01)), U(geser(gril, .01)), U(geser(mulut, .01)), U(geser(kabut, .01)), U(geser(cowl, .012))]
    lembar(luar, lem, mat('#0B0C0F', .8), G, -.020, 0, langkah=.05); lembar(luar, lem, int_, G, -.034, 0, langkah=.05, balik=True)
    # kaca + karet
    for Q, cc, lb in ((k_dep, None, .020), (k_bel, None, .018), (k_pintu, 'x', .014), (k_segi, 'x', .012)):
        if cc: a, b = X(Q), X(geser(Q, -lb))
        else:                                                    # geser dalam ruang hampir-metrik
            s = 1.2 if Q is k_dep else .76; q = [np.array((u*s, z)) for u, z in Q]; q = geser(q, -lb); a, b = Q, [np.array((u/s, z)) for u, z in q]
            b = [np.array((-.12 if Q is k_dep and u < -.05 else 3.55 if Q is k_bel and u > 3.45 else u, z)) for u, z in b]
        lembar(a, [b], karet, G, .0015, .02); lembar(b, [], kc, G, -.004, 0)
    # talang air di tepi atap
    for sg in (1, -1):
        T = [P(sg*u, ZR-.012)+N(sg*u, ZR-.012)*.003 for u in [.90+.02*i for i in range(6)]+[1+.05*i for i in range(1, 20)]+[2+.05*i for i in range(9)]]; tube(T, .0065, cat, G, False, False)

    # ---------------- grille dua tingkat, bemper
    def kotak_dalam(Q, o, m=gelap): lembar(Q, [], m, G, -o, 0)
    kotak_dalam(U(geser(gril, .02)), .055); kotak_dalam(U(geser(mulut, .02)), .06); kotak_dalam(U(geser(kabut, .02)), .035, doff)
    def bilah(a, z0, z1, o, m, t=.03): lembar([np.array(q) for q in peta(bulat([(-.12, z0), (a, z0), (a, z1), (-.12, z1)], 0), 'U')], [], m, G, o, t, bibir=.004)
    bilah(.445, .716, .736, .003, cat); bilah(.44, .690, .699, -.012, doff); bilah(.44, .752, .761, -.012, doff)
    for z in (.335, .378, .421): bilah(.57, z, z+.017, -.010, doff)
    for a in (.22, .44):
        for sg in (1, -1): u = sg*a/1.2; q = P(u, .385)-N(u, .385)*.030; box((.02, .012, .17), (q.x, q.y, .30), doff, G, .003)
    for sg in (1, -1):                                           # tutup bundar lubang lampu kabut
        u = sg*.750/1.2; n = N(u, .405); q = P(u, .405)-n*.032; E = empty(q, 0, 1, G); E.rotation_euler = n.to_track_quat('Z', 'Y').to_euler(); cyl(.040, .014, (0, 0, 0), hit, E, .004); cyl(.029, .010, (0, 0, .010), doff, E, .003)
    lembar([np.array(q) for q in peta(bulat([(-.12, .236), (.60, .240), (.86, .250), (1.047, .262), (1.050, .290), (.86, .276), (.60, .264), (-.12, .258)], .0), 'U')], [], doff, G, .008, .03)
    q = P(0, .875); n = N(0, .875); emblem(q+n*.008, .118, chrome, G, (0, -math.degrees(math.asin(n.z)), 0))

    # ---------------- lampu depan
    Lp = U(lampu_); lembar(Lp, [], bening, G, .001, .0); lembar(Lp, [], mat('#A9B1BC', .22, .85), G, -.070, 0)
    lembar(Lp, [U(geser(lampu_, -.007))], mat('#15171B', .3), G, -.001, .076)
    lamp = mat('#F4FAFF', .15, 0, 1, .55+lights); kuning = mat('#FF9A1E', .2, 0, 1, .25)
    for sg in (1, -1):
        def mangkuk(a, z, r, dl, isi, sk=1.0, putar=.45):
            u = sg*a/1.2; n = N(u, z); q = P(u, z); d = (n*(1-putar)+Vector((1, 0, 0))*putar).normalized(); E = empty(q-n*dl, 0, 1, G); E.rotation_euler = d.to_track_quat('Y', 'Z').to_euler(); K = empty((0, 0, 0), 0, 1, E); K.scale = (sk, 1, 1)
            bubut([(.0005, -.030)]+[(r*k/10, -.030+.050*(k/10)**2) for k in range(1, 11)]+[(r*1.07, .020), (r*1.09, .012), (r*1.07, -.02)], chrome, K, 56, 40)
            ball(r*.40, (0, -.004, 0), isi, E, 4, (1, 1, 1)); cyl(r*.46, .006, (0, -.014, 0), hit, E, .001, (-90, 0, 0), 32); bubut([(r*1.05, .021), (r*1.12, .024), (r*1.15, .016)], perak, K, 56, 60)
        mangkuk(.850, .798, .074, .040, lamp, 1.22); mangkuk(1.150, .872, .050, .036, kuning, 1.1, .2); mangkuk(.635, .748, .036, .032, lamp)

    # ---------------- samping: pelis pintu, gagang, tulisan, spion
    lembar(X(bulat([(.455, .705), (.455, .755), (1.095, .755), (1.055, .705)], .012)), [], hit, G, .010, .012, bibir=.005)
    for sg in (1, -1):
        y = LEBAR(.95); lembar([np.array((sg*u, z)) for u, z in X(bulat([(.485, .915), (.485, .985), (.635, .985), (.635, .915)], .022))], [], gelap, G, .0012, 0, cermin=False)
        hull([(x, sg*(y+dy), z) for x, z in ((.490, .938), (.490, .968), (.628, .938), (.628, .968)) for dy in (.012, .034)], hit, G, .010); cyl(.011, .006, (.655, sg*(LEBAR(.95)-.001), .952), perak, G, .001, (-90*sg, 0, 0), 24)
        text('GRAN MAX', .062, (.775, sg*(LEBAR(.82)+.0025), .800), mat('#E8ECF1', .3, .3, .6), G, (90, 0, 0 if sg < 0 else 180), .0015, 900, bevel=0)
        # spion di pangkal pilar
        q = P(sg*1.0, 1.13); K = empty((1.285, sg*.945, 1.215), sg*-8, 1, G)
        for dz in (.0, .07): pipa((1.30, sg*.77, 1.11+dz), (1.285, sg*.90, 1.165+dz), .0125, hit, G)
        hull([(1.255, sg*y_, z) for y_ in (.768, .795) for z in (1.085, 1.215)]+[(1.335, sg*y_, z) for y_ in (.768, .795) for z in (1.085, 1.150)], hit, G, .008)
        kr = [(a, b) for a, b in bulat([(-.074, -.125), (-.080, .115), (-.05, .135), (.055, .135), (.078, .115), (.072, -.115), (.045, -.132), (-.05, -.135)], .04, 6, .03)]
        lay = [(-.035, .97), (-.030, 1.0), (.0, 1.0), (.018, .95), (.030, .84), (.036, .66)]; vs = [(x, sg*a*k, b*k) for x, k in lay for a, b in kr]; nn = len(kr); o = mesh(vs, [(j*nn+i, j*nn+(i+1) % nn, (j+1)*nn+(i+1) % nn, (j+1)*nn+i) for j in range(len(lay)-1) for i in range(nn)]+[tuple(range(nn)), tuple(range((len(lay)-1)*nn, len(lay)*nn))], hit, K, 40)
        mesh([(-.0365, sg*a*.88, b*.90) for a, b in kr], [tuple(range(nn))], mat('#DCE6EE', .02, 1), K)
        hull([(x, sg*y_, z) for x, y_, z in ((.040, .0, -.018), (.036, .066, -.018), (.012, .083, -.018), (.040, .0, .004), (.036, .066, .004), (.012, .083, .004))], mat('#FF9A1E', .2, 0, 1, .15), K, .003)

    # ---------------- wiper + penyemprot
    for a0, a1, z1 in ((-.33, .20, 1.155), (.30, .80, 1.150)):
        TT = lambda y, z, o: P(dari_y(y, z), z)+N(dari_y(y, z), z)*o
        L = [TT(-(a0+(a1-a0)*i/12)*.74, 1.150+.018*i/12, .010) for i in range(13)]; tube(L, .0055, karet, G, False, False); tube([p+Vector((.004, 0, .004)) for p in L[1:-1]], .0040, besi, G, False, False)
        pv = TT(-a1*.74+.02, 1.082, .012); md = L[6]+Vector((.010, 0, .010)); tube([pv, pv.lerp(md, .5)+Vector((.012, 0, .008)), md], .0062, besi, G); ball(.014, pv, besi, G, 3)
    # ---------------- interior
    jok, jok2 = mat('#5B616D', .85), mat('#454A55', .85); ds = mat('#23262D', .65); ds2 = mat('#565C68', .6)
    kotak8(.42, 1.62, -.72, .72, .55, .62, mat('#1A1C21', .9), G, 0); kotak8(.43, .98, -.70, .70, .60, .80, mat('#23262D', .8), G, .02)
    hull([(x, y, z) for x, z in ((1.42, 1.112), (1.24, 1.085), (1.22, .98), (1.36, .80), (1.46, .80)) for y in (-.735, .735)]+[(x, y, z) for x, z in ((1.70, 1.045), (1.70, .80)) for y in (-.50, .50)], ds, G, .025)
    hull([(x, y, z) for x, z in ((1.235, 1.065), (1.215, .985), (1.30, .86), (1.32, 1.06)) for y in (-.12, .14)], ds2, G, .01); kotak8(1.205, 1.225, -.08, .10, .985, 1.045, mat('#0E1822', .1, 0, 1, .05), G, .004)
    hull([(x, -.37+y, z) for x, z in ((1.42, 1.17), (1.26, 1.145), (1.25, 1.08), (1.42, 1.08)) for y in (-.17, .17)], ds, G, .02)
    for y, w in ((-.37, .50), (.27, .66)):
        box((.50, w, .13), (.815, y, .80), jok, G, .045); o = box((.12, w-.02, .56), (.590, y, .88), jok, G, .045, (0, -9, 0)); box((.40, w*.55, .02), (.835, y, .925), jok2, G, .01)
        for yy in ((y,) if w < .6 else (y-.16, y+.16)): box((.085, .25, .16), (.540, yy, 1.455), jok, G, .035, (0, -8, 0)); [pipa((.535, yy+k, 1.36), (.535, yy+k, 1.48), .006, perak, G) for k in (-.05, .05)]
    E = empty((1.105, -.37, 1.095), 0, 1, G); E.rotation_euler = (0, math.radians(-58), 0); tube([(.185*C_(a), .185*S_(a), 0) for a in (2*pi*i/36 for i in range(36))], .0145, mat('#0E0F12', .5), E, True); cyl(.055, .03, (0, 0, -.02), ds, E, .012); [box((.03, .15, .014), (.10*C_(a), .10*S_(a), -.008), ds, E, .005, (0, 0, math.degrees(a)+90)) for a in (0+pi, pi/2, -pi/2)]
    pipa((1.12, -.37, 1.08), (1.36, -.37, .93), .025, ds, G); pipa((1.13, .02, .82), (1.06, .02, 1.02), .009, perak, G); ball(.027, (1.055, .02, 1.035), hit, G, 3)
    box((.012, .20, .055), (1.17, 0, 1.63), hit, G, .01)

    # ---------------- rumah roda depan & bawah kabin
    for sg in (1, -1):
        A = [math.radians(-10+200*i/40) for i in range(41)]; mesh([(FX+(RA+.022)*C_(a), sg*y, RR+(RA+.022)*S_(a)) for a in A for y in (.42, .812)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(40)], gelap, G, 60)
        mesh([(FX, sg*.42, RR)]+[(FX+(RA+.022)*C_(a), sg*.42, RR+(RA+.022)*S_(a)) for a in A], [(0, i, i+1) for i in range(1, 41)], gelap, G)
        kotak8(.40, .90, sg*.60-.17, sg*.60+.17, .36, .50, gelap, G, .02); hull([(x, sg*y, z) for x, z in ((.915, .40), (.925, .26), (.940, .26), (.930, .40)) for y in (.60, .80)], hit, G, .003)
        pipa((.45, sg*.78, .372), (.88, sg*.78, .372), .018, hit, G)
    kotak8(.42, 1.90, -.42, .42, .34, .56, gelap, G, .03); kotak8(1.72, 1.88, -.60, .60, .27, .55, gelap, G, .03)

    # ---------------- sasis, poros, tangki, knalpot
    ss = mat('#1D2026', .55, .15); x0, x1 = -2.09, .55
    for sg in (1, -1):
        kotak8(x0, x1, sg*.37-.035, sg*.37+.035, .52, .64, ss, G, .008)
        for k in range(4): tube([(RX+.50*(1-.16*k)*t, sg*.53, RR+.135-.014*k-.085*(1-t*t)*(1-.16*k)**2+(.0)) for t in (i/10-1 for i in range(21))], .008, besi, G, False, False)
        pipa((RX-.50, sg*.53, .45), (RX-.52, sg*.40, .56), .02, besi, G); pipa((RX+.50, sg*.53, .45), (RX+.50, sg*.40, .56), .02, besi, G); kotak8(RX-.045, RX+.045, sg*.53-.04, sg*.53+.04, RR-.03, RR+.10, besi, G, .01)
        pipa((RX-.09, sg*.46, RR+.02), (RX-.20, sg*.42, .62), .020, ss, G)
        hull([(RX-.455-e, sg*y, z) for y in (.63, .82) for z in (.17, .56) for e in (0, .008)], hit, G, .002)              # karpet lumpur
        # sepatbor belakang tipis di bawah bak
        A = [math.radians(32+116*i/30) for i in range(31)]; mesh([(RX+.375*C_(a), sg*y, RR+.375*S_(a)) for a in A for y in (.62, .815)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(30)], hit, G, 60).modifiers.new('t', 'SOLIDIFY').thickness = .006
    for x in (.15, -.35, -.85, -1.75, -2.06): kotak8(x-.03, x+.03, -.37, .37, .54, .62, ss, G, .006)
    pipa((RX, -.66, RR), (RX, .66, RR), .042, ss, G); ball(.125, (RX, 0, RR), ss, G, 4, (1.05, .85, 1)); cyl(.085, .06, (RX-.13, 0, RR), ss, G, .02, (0, 90, 0)); pipa((RX+.1, 0, RR+.01), (.55, 0, .46), .034, mat('#6B717C', .4, .7), G)
    kotak8(-.62, .10, .44, .76, .34, .58, mat('#24272E', .5), G, .05); [kotak8(x-.015, x+.015, .435, .765, .335, .585, besi, G, .012) for x in (-.46, -.06)]
    ab = mat('#8B929D', .35, .8); tube([(.6, -.22, .42), (.1, -.24, .40), (-.35, -.26, .38)], .024, ab, G); cyl(.075, .48, (-.82, -.26, .40), ab, G, .03, (0, 90, 0)); tube([(-.82, -.26, .40), (-1.05, -.27, .50), (-1.35, -.27, .55), (-1.65, -.27, .47), (-2.02, -.50, .40), (-2.10, -.52, .39)], .021, ab, G)
    kotak8(-.30, .14, -.74, -.52, .40, .56, hit, G, .02)                                                                 # kotak aki
    # ban cadangan di bawah ekor
    E = empty((-1.80, 0, .455), 0, 1, G); E.rotation_euler[0] = pi/2; bubut([(.18, -.07), (.24, -.085), (.29, -.075), (.305, -.05), (.305, .05), (.29, .075), (.24, .085), (.18, .07)], mat('#17181C', .8), E, 64); bubut([(.18, -.06), (.17, 0), (.12, -.03), (0, -.03)], perak, E, 48)

    # ---------------- bak: lantai berlekuk, rangka, tiga pintu
    D0, D1, W2, ZL, HB = .300, -2.130, .832, .735, .365; T = .034
    pr = []; ny = 15; lb = (2*W2-2*T)/ny
    for i in range(ny): y = -W2+T+lb*i; pr += [(y+.012, 0), (y+.022, .014), (y+lb-.022, .014), (y+lb-.012, 0)]
    pr = [(-W2+T, 0)]+pr+[(W2-T, 0)]; lt = mat(color or '#15171C', .38, 0, .5)
    mesh([(x, y, ZL+z) for x in (D0-T, D1+T) for y, z in pr], [(i, i+1, len(pr)+i+1, len(pr)+i) for i in range(len(pr)-1)], lt, G); kotak8(D1+T, D0, -W2+T, W2-T, .690, ZL-.001, hit, G, 0)
    for i in range(6): kotak8(-2.0+.44*i-.025, -2.0+.44*i+.025, -.79, .79, .635, .692, ss, G, .004)
    for sg in (1, -1): kotak8(D1+.002, D0, sg*(W2-.022)-.020, sg*(W2-.022)+.020, .655, ZL-.004, cat, G, .008)
    kotak8(D1-.0, D1+.05, -W2+.002, W2-.002, .655, ZL-.004, cat, G, .008)
    # dinding depan tetap
    E = empty((D0-T/2, 0, ZL), -90, 1, G); daun(E, 2*W2, HB+.012, cat, T, 3)
    PINTU[G.name] = []
    def pintu(loc, r, L, bg):
        E = empty(loc, 0, 1, G); E.rotation_mode = 'XYZ'; F = empty(loc, r, 1, G); E.location = (0, 0, 0); E.parent = F; PINTU[G.name].append(E); K = empty((0, -T/2, .003), 0, 1, E); daun(K, L, HB, cat, T, bg)
        for i in range(3 if L < 2 else 4):                                                                                 # engsel
            x = -L/2+.18+(L-.36)*i/((3 if L < 2 else 4)-1); cyl(.011, .09, (x-.045, .002, 0), besi, F, .002, (0, 90, 0), 20); box((.055, .008, .055), (x, T/2+.001, .002), hit, K, .003); box((.055, .010, .05), (x, .002, -.055), hit, F, .003)
        return K
    B = pintu((D1, 0, ZL), 90, 2*W2-.004, 3); Ls = D0-D1-2*T-.010; xm = (D0+D1)/2
    Kk = pintu((xm, W2, ZL), 0, Ls, 5); Kn = pintu((xm, -W2, ZL), 180, Ls, 5); buka_bak(G, bak, 0, 0)
    for K in (Kk, Kn):                                                                                                     # pengunci di ujung daun samping
        for s in (1, -1):
            box((.050, .012, .105), (s*(Ls/2-.040), T/2+.002, HB-.135), besi, K, .004); box((.022, .020, .085), (s*(Ls/2-.040), T/2+.010, HB-.130), perak, K, .006, (4, 0, 0)); cyl(.012, .05, (s*(Ls/2-.040)-.025, T/2+.012, HB-.045), besi, K, .003, (0, 90, 0), 20)
    # lis pantul + tulisan pintu belakang (muka +Y daun belakang menghadap ke belakang mobil)
    text('DAIHATSU', .125, (0, T/2+.0005, HB*.5-.046), mat('#E8ECF1', .35, 0, .5), B, (90, 0, 180), .003, 900, bevel=.0008); 
    for s in (1, -1): box((.022, .02, .085), (s*(W2-.03), T/2+.006, HB-.135), perak, B, .006)
    text('GRAN MAX', .050, (-.60, T/2-.0045, .076), perak, B, (90, 0, 180), .002, 900, bevel=0); text('1.5', .056, (.66, T/2-.0045, .076), mat('#E3170F', .4, 0, .5), B, (90, 0, 180), .002, 900, bevel=0)
    # kait terpal
    def kait(p, dy, dx): d = Vector((dx, dy, 0)); p = Vector(p); tube([p+Vector((0, 0, .008)), p+d*.020+Vector((0, 0, .004)), p+d*.030+Vector((0, 0, -.020)), p+d*.020+Vector((0, 0, -.036)), p+d*.004+Vector((0, 0, -.030))], .0052, perak, G)
    for sg in (1, -1):
        for i in range(6): kait((.16-.43*i, sg*(W2-.004), .690), sg, 0)
    for y in (-.50, 0, .50): kait((D1+.002, y, .690), 0, -1)

    # ---------------- rangka pelindung belakang kabin
    xg = D0-T/2; zt = 1.715; bk = mat(color or '#0C0D10', .3, 0, 1)
    tube([(xg, -.70, ZL+HB), (xg, -.70, zt-.09)]+[(xg, -.70+.09*(1-C_(a)), zt-.09+.09*S_(a)) for a in (pi/2*i/8 for i in range(1, 9))]+[(xg, .61+.09*S_(a), zt-.09+.09*C_(a)) for a in (pi/2*i/8 for i in range(9))]+[(xg, .70, ZL+HB)], .019, bk, G, False, False)
    pipa((xg, -.70, 1.225), (xg, .70, 1.225), .014, bk, G); [pipa((xg, y, 1.225), (xg, y, zt), .0095, bk, G) for y in (-.42, -.28, -.14, 0, .14, .28, .42)]; pipa((xg, -.70, 1.60), (xg, .70, 1.60), .011, bk, G)
    for sg in (1, -1): kotak8(xg-.03, xg+.03, sg*.70-.035, sg*.70+.035, ZL+HB+.010, ZL+HB+.026, besi, G, .003)

    # ---------------- lampu belakang berlapis, plat
    kotak8(-2.10, -2.05, -.80, .80, .555, .600, hit, G, .008)
    for sg in (1, -1):
        y0 = sg*.625; kotak8(-2.105, -2.03, y0-.165, y0+.165, .490, .640, hit, G, .014); kotak8(-2.109, -2.10, y0-.150, y0+.150, .503, .627, chrome, G, .004)
        for (a, b), c, em in (((-.150, -.030), '#C1060F', .12+.5*lights), ((-.026, .058), '#FF8A12', .10), ((.062, .150), '#F2F5F8', .08)):
            aa, bb = sorted((y0-sg*a, y0-sg*b)); kotak8(-2.122, -2.107, aa, bb, .505, .625, mat(c, .12, 0, 1, em), G, .008)
            for k in range(5): kotak8(-2.1245, -2.120, aa+.008, bb-.008, .519+.021*k, .5215+.021*k, mat(c, .3, 0, 1), G, 0)
        cyl(.022, .008, (-2.121, sg*(.625+.090), .565), mat('#FF2A2A', .1, 0, 1, .25), G, .003, (0, -90, 0), 32); cyl(.024, .012, (-2.102, sg*.36, .60), mat('#D0101A', .1, 0, 1, .1), G, .004, (0, -90, 0), 32)
        cyl(.017, .010, (-1.98, sg*.836, .672), mat('#FF9A1E', .2, 0, 1), G, .003, (-90*sg, 0, 0), 24)
    def plat(x, z, e):
        kotak8(x-.010, x, -.226, .226, z-.079, z+.079, hit, G, .004) if e > 0 else kotak8(x, x+.010, -.226, .226, z-.079, z+.079, hit, G, .004)
        kotak8(*sorted((x, x+e*.007)), -.215, .215, z-.068, z+.068, mat('white', .45), G, .003); xx = x+e*.0075
        for a, b, c, d in ((-.205, .205, .056, .060), (-.205, .205, -.060, -.056), (-.205, -.201, -.060, .060), (.201, .205, -.060, .060)): kotak8(*sorted((xx-.0005*e, xx+.0008*e)), a, b, z+c, z+d, mat('ink', .5), G, 0)
        text(plate, .094 if len(plate) > 5 else .11, (xx, 0, z-.034), mat('ink', .5), G, (90, 0, 90*e), .0012, 900, bevel=0); [cyl(.007, .004, (xx, y, z+.0), perak, G, .001, (0, 90*e, 0), 16) for y in (-.19, .19)] if len(plate) < 5 else None
    plat(2.078, .415, 1); plat(-2.112, .405, -1); kotak8(-2.10, -2.07, -.10, .10, .470, .56, hit, G, .006); box((.03, .12, .025), (-2.125, 0, .478), hit, G, .006)
    # roda
    for x in (FX, RX):
        for sg in (1, -1): roda(G, x, sg, steer)
    return G
