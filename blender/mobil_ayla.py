"""Daihatsu Ayla generasi 2 (2023+), gaya R ADS. Satuan meter, moncong ke +x, sama seperti car() di lib.py.
  from mobil_ayla import ayla;  G = ayla((0, 0, 0), rot=-38, scale=1.38, steer=15);  drive(G, jarak)
Bodi = permukaan implisit f(p) (positif di dalam). Jendela, lampu, grille dan celah pintu dipotong dengan boolean,
lalu normal cat dihitung langsung dari f supaya pantulannya mulus.
Uji cepat: python mobil_ayla.py <folder> <depan,samping,belakang,muka,buritan,lampu,velg,stop> [skala] [sampel] ; lembar: python mobil_ayla.py <folder> lembar"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lib
from lib import *
from mathutils.geometry import tessellate_polygon, delaunay_2d_cdt
FW, RW, R, AR = 1.2, -1.3, .315, .372                       # sumbu roda depan/belakang, jari-jari ban, lengkung roda
V = Vector

# ------------------------------------------------------------------ rumus bodi
_tab = {}
def tab(x, T):
    """seperti kubik(), dari tabel rapat supaya cepat"""
    k = tuple(T)
    if k not in _tab: a, b = min(t[0] for t in T), max(t[0] for t in T); _tab[k] = (a, 6000/(b-a), np.append(kubik(np.linspace(a, b, 6001), T), T[-1][1] if T[-1][0] > T[0][0] else T[0][1]))
    a, q, Y = _tab[k]; u = np.clip((x-a)*q, 0, 6000); i = u.astype(np.int32); return Y[i]+(Y[i+1]-Y[i])*(u-i)
def kubik(x, T):
    """interpolasi kubik monoton: mulus tanpa melenting"""
    X = np.array([t[0] for t in T], float); Y = np.array([t[1] for t in T], float); o = np.argsort(X); X, Y = X[o], Y[o]
    h = np.diff(X); d = np.diff(Y)/h; m = np.concatenate([[d[0]], np.where(d[:-1]*d[1:] > 0, 2*d[:-1]*d[1:]/np.where(d[:-1]+d[1:] == 0, 1, d[:-1]+d[1:]), 0), [d[-1]]])
    x = np.clip(x, X[0], X[-1]); i = np.clip(np.searchsorted(X, x)-1, 0, len(h)-1); t = (x-X[i])/h[i]
    return Y[i]*(1+2*t)*(1-t)**2+h[i]*m[i]*t*(1-t)**2+Y[i+1]*t*t*(3-2*t)+h[i]*m[i+1]*t*t*(t-1)
def smin(a, b, k): h = np.maximum(k-np.abs(a-b), 0)/k; return np.minimum(a, b)-h**3*k/6
def smax(a, b, k): return -smin(-a, -b, k)
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
PLAN = [(-1.86, .715), (-1.7, .765), (-1.5, .795), (-1.2, .815), (-.7, .822), (0, .822), (.7, .820), (1.2, .812), (1.5, .785), (1.72, .735), (1.95, .64)]
MIRING = [(.12, .055), (.2, .040), (.3, .022), (.45, .010), (.6, .002), (.72, 0), (.80, .003), (.86, .014), (.92, .030), (1.0, .056), (1.2, .125), (1.42, .222), (1.52, .275)]
KAP = [(.4, 1.0), (.85, .985), (1.05, .962), (1.3, .922), (1.55, .866), (1.75, .805), (1.86, .760), (1.92, .725), (2.0, .66)]
ATAP = [(-1.75, 1.375), (-1.55, 1.418), (-1.3, 1.452), (-1.0, 1.482), (-.7, 1.500), (-.4, 1.507), (-.1, 1.497), (.15, 1.470), (.45, 1.42)]
MUKA = [(.12, 1.80), (.18, 1.875), (.25, 1.905), (.35, 1.905), (.45, 1.903), (.60, 1.900), (.70, 1.890), (.76, 1.872), (.84, 1.82), (.95, 1.72)]
BURIT = [(.12, -1.72), (.18, -1.79), (.24, -1.818), (.36, -1.826), (.45, -1.832), (.545, -1.830), (.58, -1.819), (.625, -1.817), (.675, -1.797), (.80, -1.794), (.868, -1.790), (.92, -1.774), (.99, -1.752), (1.2, -1.672), (1.38, -1.590), (1.5, -1.53)]
def medan_ayla(p):
    x, y, z = p[..., 0], np.abs(p[..., 1]), p[..., 2]; s = np.zeros_like(x)
    # sisi
    w = tab(x, PLAN)-tab(z-.03*ss(.6, -1.2, x), MIRING)
    zs = tab(x, [(-1.6, .93), (-1.05, .86), (-.85, .72), (-.6, .53), (-.2, .43), (.4, .375), (.8, .35)])            # lekukan khas: dari pegangan pintu belakang turun ke bawah pintu depan
    a = ss(.78, .25, x)*ss(-1.0, -.72, x); u = (z-zs)
    w = w-a*.024*np.where(u > 0, np.exp(-(u/.17)**2), np.exp(-(u/.075)**2))
    w = w+.007*np.exp(-((z-tab(x, [(-1.6, .80), (-1, .785), (.8, .745), (1.5, .72)]))/.030)**2)*ss(1.55, 1.2, x)*ss(-1.6, -1.35, x)   # garis bahu
    for wx in (FW, RW): d = np.hypot(x-wx, z-R); w = w+(.020 if wx > 0 else .026)*ss(AR+.12, AR+.035, d)
    side = (w-y)*np.where(z > .95, .93, 1)
    # atas
    kap = tab(x, KAP)-.045*(y/.75)**2.2-.018*ss(.50, .66, y)+.010*np.exp(-((y-(.40+.10*(1.9-x)))/.05)**2)*ss(1.85, 1.5, x)*ss(.9, 1.1, x)
    kaca = (.955-x-.17*(y/.72)**2.2)*.575+.972+.030*np.clip(1-((x-.5)/.45)**2, 0, 1)
    atap = tab(x, ATAP)-.035*(y/.55)**2.4-.007*np.exp(-((y-.36)/.018)**2)*ss(.0, -.12, x)*ss(-1.45, -1.3, x)
    top = np.minimum(smax(kap, smin(kaca, atap, .09), .035)-z, 9)*np.where((x > .1) & (x < 1), .87, .985)
    # muka
    pipi = tab(z, [(.18, .62), (.27, .555), (.44, .335), (.63, .475), (.70, .52)])
    m = ss(-.004, .072, y-pipi)*ss(.74, .60, z)*ss(.17, .24, z)*ss(.86, .70, y)
    muka = tab(z, MUKA)-.215*(y/.8)**2.7+m*(.012+.040*np.clip(1-np.abs(z-.445)/.21, 0, 1))
    # buritan
    e = tab(z, [(.17, .40), (.255, .455), (.35, .548), (.447, .438), (.55, .43)]); bw = ss(.455, .425, z); gr = .345+.055*(y-.55)/.24         # bumper: bibir di atas plat, ceruk, dan sudut < >
    bur = tab(z, BURIT)+.165*(y/.76)**3.0+bw*(.024*(.30+.70*ss(.275, .36, z))*ss(.022, -.046, y-e)+.010*ss(.428, .392, y+.12*(z-.35)))-.015*ss(.020, -.024, z-gr)*ss(.015, .130, y-e)
    bur = bur+.024*ss(1.15, .35, ((y/.122)**4+((z-.760)/.050)**4))*ss(.71, .80, z)                                                               # ceruk gagang bagasi
    f = smin(smin(side, top, .075), z-.165, .05)
    f = smin(f, (muka-x)*.95, .06)
    return smin(f, (x-bur)*.95, .055)
atas_ayla = lambda x: float(np.clip(np.maximum(tab(np.array(x), KAP), np.minimum(tab(np.array(x), ATAP), (.955-x)*.575+.972)), 0, 2))
BENTUK = [medan_ayla, atas_ayla]                                              # bodi yang sedang dipakai; mobil lain boleh menggantinya
def medan(p): return BENTUK[0](p)
def normal(p, e=1.5e-3):
    g = np.stack([medan(p-np.eye(3)[i]*e)-medan(p+np.eye(3)[i]*e) for i in range(3)], -1); return g/np.linalg.norm(g, axis=-1, keepdims=True)
def cari(o, d, t1, f=medan, lv=0, n=48):
    """titik keluar pertama sepanjang sinar o+d*t; f(o) positif"""
    a = np.zeros(len(o)); b = np.full(len(o), float(t1)); jadi = np.zeros(len(o), bool); q = 0
    for t in np.linspace(0, t1, n)[1:]:
        i = np.flatnonzero(~jadi)
        if not len(i): break
        i, l = i[(v := f(o[i]+d[i]*t)) < lv], i[v >= lv]; b[i] = t; a[i] = q; jadi[i] = True; q = t
    for _ in range(14): c = (a+b)/2; k = f(o+d*c[:, None]) > lv; a = np.where(k, c, a); b = np.where(k, b, c)
    return o+d*((a+b)/2)[:, None]
def kulit(h, hs, f=medan, lv=0, kotak_=((-1.8, 1.88), (-.8, .8), (.17, None)), pus=(-1.15, 1.35, .60)):
    """jaring tertutup: titik kotak ditembakkan dari sumbu tengah ke permukaan"""
    (x0, x1), (y0, y1), (z0, z1) = kotak_; X, Y = np.linspace(x0, x1, int((x1-x0)/h)), np.linspace(y0, y1, int((y1-y0)/hs)); Z = np.linspace(0, 1, int((1.5 if z1 is None else z1-z0)/hs*.72)+2)
    pt = lambda x: z1 if z1 is not None else BENTUK[1](x)
    P, I, F = [], {}, []
    def id_(i, j, k):
        q = (i, j, k)
        if q not in I: I[q] = len(P); P.append((X[i], Y[j], z0+(pt(X[i])-z0)*Z[k]))
        return I[q]
    a, b, c = len(X)-1, len(Y)-1, len(Z)-1
    for i in range(a):
        for j in range(b):
            for k in (0, c): F.append([id_(i, j, k), id_(i+1, j, k), id_(i+1, j+1, k), id_(i, j+1, k)][::1 if k else -1])
        for k in range(c):
            for j in (0, b): F.append([id_(i, j, k), id_(i+1, j, k), id_(i+1, j, k+1), id_(i, j, k+1)][::-1 if j else 1])
    for j in range(b):
        for k in range(c):
            for i in (0, a): F.append([id_(i, j, k), id_(i, j+1, k), id_(i, j+1, k+1), id_(i, j, k+1)][::1 if i else -1])
    P = np.array(P); L = (pus[1]-pus[0])/(x1-x0); O = np.stack([pus[0]+(P[:, 0]-x0)*L, P[:, 1]*.35, np.full(len(P), pus[2])], -1); D = P-O; D /= np.linalg.norm(D, axis=1)[:, None]
    return cari(O, D, 1.6, f, lv, 40), F

# ------------------------------------------------------------------ poligon pada permukaan
def bingkai_(n): n = V(n).normalized(); u = V((0, 0, 1)).cross(n).normalized() if abs(n.z) < .95 else V((0, 1, 0)); return n, u, n.cross(u)
def bulat(P, r, n=6):
    """sudut poligon dibulatkan; r angka atau daftar per titik"""
    P = [V(p) for p in P]; out = []; N = len(P); r = r if isinstance(r, (list, tuple)) else [r]*N
    for i, p in enumerate(P):
        a, b = P[i-1]-p, P[(i+1) % N]-p; q = min(r[i], a.length*.48, b.length*.48)
        if q < 1e-4: out.append(p); continue
        a = p+a.normalized()*q; b = p+b.normalized()*q; out += [a.lerp(p, t).lerp(p.lerp(b, t), t) for t in (j/n for j in range(n+1))]
    return out
def rapat(P, h, tutup=True):
    out = []
    for a, b in zip(P, P[1:]+P[:1] if tutup else P[1:]): k = max(1, int((b-a).length/h)); out += [a.lerp(b, i/k) for i in range(k)]
    return out if tutup else out+[P[-1]]
def cermin(P, n): return [V((p[0], -p[1], p[2])) for p in P][::-1], (n[0], -n[1], n[2])
def ke2(P, n): n, u, v = bingkai_(n); return [(p.dot(u), p.dot(v)) for p in map(V, P)]
def jatuh(Q, n, o=0, dari=1.3, f=medan):
    """titik 2D pada bidang n dijatuhkan ke bodi dari luar, lalu digeser o sepanjang normal"""
    n, u, v = bingkai_(n); Q = np.array(Q); A = Q[:, :1]*np.array(u)+Q[:, 1:]*np.array(v); c = np.array(n)
    O = A+c*(2.6 if abs(n.x) > .5 else dari if abs(n.z) < .7 else 2.0); p = cari(O, np.tile(-c, (len(O), 1)), 2.4, lambda q: -f(q), 0, 120)
    return p+normal(p)*o if o else p
def tutup(P, n, m, parent, o=.0, h=.022, tebal=0, sudut=60, uv=False):
    """lembaran yang mengikuti bodi di dalam poligon P (titik 3D kira-kira)"""
    q = rapat([V((*a, 0)) for a in ke2(P, n)], h); q = [V((a.x, a.y)) for a in q]; N = len(q); xs, ys = [a.x for a in q], [a.y for a in q]
    g = [V((min(xs)+h*i, min(ys)+h*j)) for i in range(1, int((max(xs)-min(xs))/h)+1) for j in range(1, int((max(ys)-min(ys))/h)+1)]
    A = np.array([a[:] for a in q]); g = [p for p in g if np.min(np.hypot(*(A-np.array(p[:])).T)) > h*.55]
    r = delaunay_2d_cdt(q+g, [], [list(range(N))], 1, 1e-6); vs = jatuh([a[:] for a in r[0]], n, o); nm = normal(vs)
    ob = mesh([tuple(a) for a in vs], [tuple(f) for f in r[2]], m, parent, sudut)
    if ob.data.polygons and np.dot(np.array(ob.data.polygons[0].normal), nm[ob.data.polygons[0].vertices[0]]) < 0: ob.data.flip_normals()
    if tebal: s = ob.modifiers.new('t', 'SOLIDIFY'); s.thickness = tebal; s.offset = 1
    return ob
def prisma(P, n, a, b, mt):
    """batang poligon untuk memotong, dari kedalaman a sampai b sepanjang n"""
    n, u, v = bingkai_(n); q = ke2(P, n); N = len(q); T = tessellate_polygon([[V((*p, 0)) for p in q]]); e = lambda p, t: u*p[0]+v*p[1]+n*t
    return [e(p, a) for p in q]+[e(p, b) for p in q], [tuple(t) for t in T]+[tuple(i+N for i in t[::-1]) for t in T]+[(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], mt
def alur(P, n, a, b, mt, w=.0055):
    """prisma tipis sepanjang garis P: celah panel"""
    q = [V((*c, 0)) for c in ke2(P, n)]; K, L = [], []
    for i, p in enumerate(q):
        d = (q[min(i+1, len(q)-1)]-q[max(i-1, 0)]).normalized(); s = V((-d.y, d.x, 0))*w/2; K.append(p+s); L.append(p-s)
    nn, u, v = bingkai_(n); return prisma([u*c.x+v*c.y for c in K+L[::-1]], n, a, b, mt)
def garis_(P, n=10): return catmull([V(p) for p in P], n)
def pita_(P, n, r, m, parent, o=.002, tutup_=True, h=.02):
    """list karet/krom mengikuti bodi"""
    q = rapat([V((*a, 0)) for a in ke2(P, n)], h, tutup_); return tube([tuple(a) for a in jatuh([a[:2] for a in q], n, o)], r, m, parent, tutup_, False)

# ------------------------------------------------------------------ bahan
def kaca_(warna, tembus, nama):
    """kaca tipis: tembus pandang berwarna + pantulan"""
    k = (nama, warna, tembus)
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda x: t.nodes.new('ShaderNode'+x)
    tr, gl, mx, fr, o = N('BsdfTransparent'), N('BsdfGlossy'), N('MixShader'), N('Fresnel'), N('OutputMaterial'); c = lin(warna)
    tr.inputs[0].default_value = tuple(tembus*x for x in c)+(1,); gl.inputs['Roughness'].default_value = .02; fr.inputs[0].default_value = 1.6
    t.links.new(fr.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(gl.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0]); lib._m[k] = m; return m

# ------------------------------------------------------------------ bentuk panel (sisi kiri mobil, y positif; y/x hanya kira-kira)
S = (0, 1, 0); D = (1, 0, 0); B = (-1, 0, 0); LP = (.72, .69, 0); LB = (-.72, .69, 0); KD = (.50, 0, .866); KB = (-.93, 0, .36)
sd = lambda *q: [V((x, .8, z)) for x, z in q]; dp = lambda *q: [V((1.9, y, z)) for y, z in q]; bl = lambda *q: [V((-1.8, y, z)) for y, z in q]
JD = lambda: bulat(sd((.715, .962), (.60, 1.075), (.22, 1.335), (.10, 1.375), (-.115, 1.392), (-.125, .985)), [.015, .3, .10, .10, .02, .02])
JB = lambda: bulat(sd((-.225, .988), (-.215, 1.394), (-.62, 1.385), (-.80, 1.352), (-1.045, 1.135), (-1.01, 1.055), (-.93, 1.012)), [.02, .02, .2, .06, .03, .03, .03])
KDP = lambda: bulat([V(p) for p in ((.80, .655, 1.0), (.93, .30, .985), (.945, 0, .985), (.93, -.30, .985), (.80, -.655, 1.0), (.115, -.545, 1.42), (.165, 0, 1.46), (.115, .545, 1.42))], [.03, .3, 0, .3, .03, .05, .5, .05])
KBL = lambda: bulat([V(p) for p in ((-1.765, .60, 1.0), (-1.765, 0, .972), (-1.765, -.60, 1.0), (-1.735, -.680, 1.022), (-1.60, -.535, 1.362), (-1.60, .535, 1.362), (-1.735, .680, 1.022))], [.03, .3, .03, .02, .03, .03, .02])
LAMPU = lambda: bulat([V(p) for p in ((1.865, .462, .728), (1.76, .60, .762), (1.60, .73, .812), (1.45, .79, .842), (1.51, .785, .778), (1.60, .755, .715), (1.70, .69, .668), (1.84, .53, .640), (1.875, .47, .655))], [.01, .2, .2, .012, .1, .03, .03, .1, .01])
STOP = lambda: bulat([V(p) for p in ((-1.735, .612, .985), (-1.66, .70, .985), (-1.52, .775, .960), (-1.445, .795, .885), (-1.53, .785, .785), (-1.60, .765, .748), (-1.745, .585, .718))], [.012, .05, .1, .03, .06, .03, .015])
def grille():
    k = [(.475, .735), (.505, .655), (.46, .60), (.335, .447), (.555, .262)]; return bulat(dp((0, .748), *k, *[(-a, b) for a, b in k[::-1]]), [.4, .01, .02, .1, .02, .02, .02, .02, .1, .02, .01])
KABUT = lambda: bulat([V(p) for p in ((1.78, .645, .628), (1.74, .705, .640), (1.72, .735, .60), (1.72, .735, .30), (1.76, .700, .292), (1.80, .655, .40), (1.80, .610, .462), (1.80, .65, .50))], [.02, .01, .02, .02, .02, .05, .03, .03])

def badan(cat, hitam, dalam):
    """bodi berongga dengan semua potongan; mengembalikan mesh. Slot 0 cat, 1 hitam, 2 kabin"""
    P, F = kulit(.018, .0085); me = bpy.data.meshes.new('ayla'); me.from_pydata([tuple(p) for p in P], [], F); [me.materials.append(m) for m in (cat, hitam, dalam)]
    ob = bpy.data.objects.new('ayla', me); bpy.context.scene.collection.objects.link(ob)
    # rongga kabin
    fk = lambda p: smin(smin(medan(p)-.042, p[..., 2]-.42, .03), smin(.93-p[..., 0], p[..., 0]+1.66, .03), .03); fk0 = fk; fk = lambda p: np.minimum(fk0(p), .43+.6*ss(.71, .78, p[..., 2])-np.abs(p[..., 1]))
    Pk, Fk = kulit(.05, .05, fk, 0, ((-1.5, .8), (-.6, .6), (.45, 1.3)), (-1.0, .4, .9))
    A = [([V(p) for p in Pk], Fk, 2)]; Bb, Cc, Dd = [], [], []
    for sg in (1, -1):
        def m_(P, n): return (P, n) if sg > 0 else cermin(P, n)
        for J in (JD, JB): A.append(prisma(*m_(J(), S), .3, 1.1, 1))
        for wx in (FW, RW): A.append(prisma([V((wx+AR*Co(a), 0, R+AR*Si(a))) for a in (2*pi*i/72 for i in range(72))], (0, sg, 0), .47, 1.1, 1))
        Bb.append(prisma(*m_(LAMPU(), LP), 1.50, 2.4, 1)); Bb.append(prisma(*m_(STOP(), LB), 1.50, 2.4, 1)); Bb.append(prisma(*m_(KABUT(), D), 1.615, 2.2, 1))
        c = lambda *q, g=10: garis_(sd(*q), g)
        Cc.append(alur(*m_(c((.735, .268), (.745, .5), (.752, .80), (.748, .93), (.735, .972)), S), .52, 1.1, 1))                                 # pintu depan, tepi depan
        Cc.append(alur(*m_(c((.700, 1.012), (.60, 1.105), (.22, 1.366), (.08, 1.407), (-.12, 1.424), (-.60, 1.420), (-.84, 1.388), (-.97, 1.285), (-1.115, 1.10), (-1.10, .95), (-1.02, .79), (-.945, .68), (-.905, .56), (-.87, .43), (-.80, .33), (-.72, .278), (-.6, .264)), S), .40, 1.1, 1))
        Cc.append(alur(*m_(c((.728, .262), (.3, .262), (-.10, .262), (-.592, .262), g=4), S), .52, 1.1, 1))
        Dd.append(alur(*m_(c((-.172, .272), (-.170, .6), (-.168, .955), (-.170, 1.2), (-.172, 1.421)), S), .40, 1.1, 1))
        Dd.append(alur(*m_(garis_([V(p) for p in ((.905, .69, 1), (1.10, .688, .95), (1.30, .705, .9), (1.42, .728, .87), (1.50, .745, .84))]), (0, 0, 1)), .70, 1.3, 1))                          # kap
        Dd.append(alur(*m_(garis_(sd((1.475, .795), (1.44, .755), (1.405, .665))), S), .60, 1.1, 1, ))                                             # bumper depan
        Dd.append(alur(*m_(garis_([V((-1.8, y, z)) for y, z in ((.584, .722), (.570, .65), (.548, .592), (.490, .564), (.2, .560), (-.004, .560))]), B), 1.70, 2.2, 1))   # pintu belakang
        Dd.append(alur(*m_(garis_(sd((-1.545, .785), (-1.548, .70), (-1.562, .60))), S), .60, 1.1, 1))
    A.append(prisma(KDP(), KD, .5, 1.9, 1)); A.append(prisma(KBL(), KB, 1.5, 2.4, 1)); Bb.append(prisma(grille(), D, 1.80, 2.3, 1))
    buang = []
    for v, f, k in A+Bb+Cc+Dd:                                                          # solver MANIFOLD cepat, satu pemotong per modifier
        mc = bpy.data.meshes.new('potong'); mc.from_pydata([tuple(q) for q in v], [], f); [mc.materials.append(m) for m in (cat, hitam, dalam)]; mc.polygons.foreach_set('material_index', [k]*len(f))
        bm = bmesh.new(); bm.from_mesh(mc); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(mc); bm.free()
        oc = bpy.data.objects.new('potong', mc); bpy.context.scene.collection.objects.link(oc); buang.append(oc)
        md = ob.modifiers.new('p', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = oc; md.solver = 'MANIFOLD'; md.material_mode = 'INDEX'
    baru = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); ob.modifiers.clear(); tua = ob.data; ob.data = baru; bpy.data.meshes.remove(tua)
    for o in buang: q = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    me = ob.data; nv = len(me.vertices); co = np.empty(nv*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); luar = np.abs(medan(co)) < .004; nm = normal(co)
    nl = len(me.loops); li = np.empty(nl, int); me.loops.foreach_get('vertex_index', li); np_ = len(me.polygons); mi = np.empty(np_, int); me.polygons.foreach_get('material_index', mi)
    tot = np.empty(np_, int); me.polygons.foreach_get('loop_total', tot); fn = np.empty(np_*3, np.float32); me.polygons.foreach_get('normal', fn); fn = fn.reshape(-1, 3); pi_ = np.repeat(np.arange(np_), tot)
    ok = (mi[pi_] == 0) & luar[li]; N = np.where(ok[:, None], nm[li], fn[pi_]); me.shade_smooth(); me.normals_split_custom_set([tuple(a) for a in N])
    bpy.data.objects.remove(ob); return me
pi = math.pi; Co, Si = math.cos, math.sin

# ------------------------------------------------------------------ bagian-bagian
def putar(prof, n, m, parent=None, sudut=35, f=None):
    """benda putar terhadap sumbu y; prof [(r, y)], f(sudut, i) -> tambahan r"""
    vs = []; K = len(prof)
    for i in range(n):
        a = 2*pi*i/n
        for j, (r, y) in enumerate(prof): q = r+(f(i, j) if f else 0); vs.append((q*Co(a), y, q*Si(a)))
    return mesh(vs, [(i*K+j, i*K+j+1, ((i+1) % n)*K+j+1, ((i+1) % n)*K+j) for i in range(n) for j in range(K-1)], m, parent, sudut)
def roda(W):
    """ban 175/65 bertapak + velg hitam 8 palang (4 pasang V) gaya ADS"""
    karet, hit, tep = mat('#17181C', .75), mat('#2B2F38', .22, .55, 1), mat('#8E959F', .2, .9, .5)
    tapak = [(R-.004, -.082), (R, -.072), (R, -.058), (R, -.050), (R-.011, -.049), (R-.011, -.041), (R, -.040), (R, -.016), (R, -.008), (R-.011, -.007), (R-.011, .007), (R, .008), (R, .016), (R, .040), (R-.011, .041), (R-.011, .049), (R, .050), (R, .058), (R, .072), (R-.004, .082)]
    prof = [(.200, -.070), (.215, -.088), (.250, -.094), (.285, -.090)]+tapak+[(.302, .086), (.285, .090), (.268, .0935), (.262, .0915), (.250, .094), (.225, .090), (.212, .086), (.203, .074)]
    def blok(i, j):
        k = j-4
        if k in (0, 1, 2, 3, 16, 17, 18, 19): return -.0045 if (i+(j % 2)) % 6 < 1 else 0
        if k in (6, 7, 8, 11, 12, 13): return -.006 if (i+k*2) % 12 < 1 else 0
        return 0
    putar(prof, 288, karet, W, 28, blok)
    putar([(.204, -.085), (.196, -.08), (.186, 0), (.190, .060), (.198, .078), (.206, .082), (.209, .078)], 96, hit, W, 50)
    putar([(.2045, .0815), (.2085, .083), (.2105, .0775)], 96, tep, W, 60)
    putar([(.02, .012), (.135, .012), (.138, .008), (.138, -.004), (.02, -.004)], 72, mat('#9BA1AA', .3, .9), W, 30); cyl(.075, .03, (0, 0, 0), mat('#5A5F68', .4, .7), W, .004, (-90, 0, 0), 32)
    box((.075, .05, .13), (.115, 0, -.065), mat('#3A3E46', .4, .5), W, .012)
    for k in range(4):
        for d in (-1, 1):
            a = 2*pi*k/4+pi/4; b = a+d*math.radians(23.5); u, v = V((Co(a+d*.25), 0, Si(a+d*.25))), V((Co(b), 0, Si(b))); t = V((-Si(b), 0, Co(b)))
            P = [u*.030, u*.062, u.lerp(v, .55)*.115, v*.165, v*.1935]; W_ = (.018, .0155, .013, .013, .019); Y = (.066, .068, .066, .062, .066); vs = []
            for p, w, y in zip(P, W_, Y):
                for s, q in ((-1, -.030), (-1, -.003), (-.62, .003), (.62, .003), (1, -.003), (1, -.030)): vs.append(p+t*w*s+V((0, y+q, 0)))
            o = mesh(vs, [(6*i+j, 6*i+j+1, 6*i+j+7, 6*i+j+6) for i in range(4) for j in range(5)], hit, W, 30); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; s.use_limit_surface = False
        a = 2*pi*k/4; cyl(.0085, .018, (.046*Co(a), .056, .046*Si(a)), tep, W, .002, (-90, 0, 0), 6)
    putar([(.0, .080), (.020, .080), (.026, .077), (.029, .070), (.062, .063), (.066, .055), (.066, .03)], 64, hit, W, 40); putar([(.021, .0802), (.0225, .0815), (.024, .0790)], 48, tep, W, 60)
def emblem_ayla(E, r, kr):
    """lingkaran krom dengan bintang A tiga sudut (lambang muka Ayla). Bidang xz lokal, menghadap -y"""
    o = putar([(r*.80, 0), (r*.82, -.012), (r*.90, -.017), (r*.98, -.012), (r, 0)], 72, kr, E, 60); cyl(r*.84, .004, (0, 0, 0), mat('#0B0D12', .2, 0, 1), E, 0, (90, 0, 0), 48)
    for s in (1, -1):
        q = [(0.03, .78), (.60, -.46), (.36, -.34), (.03, .10)]; w = [(.03, .0), (.32, -.40), (.56, -.56), (.03, -.27)]
        for t in (q, w):
            c = V((sum(a for a, _ in t)/4, 0, sum(b for _, b in t)/4)); hull([(s*a*r, -.004, b*r) for a, b in t]+[(s*(c.x+(a-c.x)*.55)*r, -.014, (c.z+(b-c.z)*.55)*r) for a, b in t], kr, E, .0006)
def logo_d(E, r, kr, isi):
    """lambang Daihatsu: huruf D miring di dalam oval krom. Bidang xz lokal, menghadap -y"""
    o = putar([(r*.84, 0), (r*.86, -.008), (r*.93, -.012), (r*.985, -.008), (r, 0)], 96, kr, E, 60); o.scale = (1, 1, .70); o = cyl(r*.86, .003, (0, 0, 0), isi, E, 0, (90, 0, 0), 64); o.scale = (1, .70, 1)
    k = r*.86; L = bulat([V((x*k, y*k*.80, 0)) for x, y in ((-.86, .42), (0, .47), (.50, .38), (.88, .05), (.62, -.20), (-.46, -.74), (-.30, -.24))], [.01*r, .3*r, .3*r, .15*r, .2*r, .02*r, .05*r]); H = bulat([V((x*k, y*k*.80, 0)) for x, y in ((-.42, .20), (.05, .24), (.50, .07), (.34, -.09), (-.02, -.27))], [.02*r, .2*r, .1*r, .1*r, .02*r])
    A = [(a.x, a.y) for a in L]; Bb = [(a.x, a.y) for a in H]; P = A+Bb; N = len(P); T = tessellate_polygon([[V((*a, 0)) for a in A], [V((*a, 0)) for a in Bb]]); n, m = len(A), len(Bb)
    fs = [tuple(i+N for i in t) for t in T]+[(i, (i+1) % n, N+(i+1) % n, N+i) for i in range(n)]+[(n+i, n+(i+1) % m, N+n+(i+1) % m, N+n+i) for i in range(m)]; mesh([(x, -.002, z) for x, z in P]+[(x, -.010, z) for x, z in P], fs, kr, E, 40)
def pelat(s, loc, rot, G):
    E = empty(loc, rot, 1, G); box((.43, .012, .135), (0, 0, -.0675), mat('#1B1D22', .4), E, .004); box((.415, .012, .12), (0, -.004, -.06), mat('white', .4, 0, .5), E, .004)
    P = [V((x, -.0112, z)) for x, z in ((-.198, -.052), (.198, -.052), (.198, .052), (-.198, .052))]; tube([tuple(p) for p in bulat(P, .012)], .0013, mat('ink'), E, True, False)
    for x in (-.17, .17): cyl(.006, .004, (x, -.010, 0), mat('#9AA0A8', .3, .9), E, .001, (90, 0, 0), 12)
    text(s, .098 if len(s) < 6 else .072, (0, -.0104, -.035 if len(s) < 6 else -.026), mat('ink', .4), E, (90, 0, 0), .0015, 900, bevel=0)
def jok(x, y, G, m, l=.46, belakang=False):
    E = empty((x, y, .42), 0, 1, G)
    def bant(w, d, h, loc, ry, r=.05): o = box((d, w, h), loc, m, E, r, (0, ry, 0)); return o
    bant(l, .48, .15, (.02, 0, .08), -5); bant(l*.96, .13, .56, (-.22, 0, .16), -16)
    for k in ((0,) if l < .6 else (-.36, .36)): bant(.24, .09, .15, (-.40, k, .72), -14, .04); cyl(.007, .12, (-.375, k-.05, .65), mat('grey', .3, .8), E, 0, (0, -14, 0), 8); cyl(.007, .12, (-.375, k+.05, .65), mat('grey', .3, .8), E, 0, (0, -14, 0), 8)

def ayla(loc=(0, 0, 0), rot=0, scale=1, color=None, parent=None, steer=0, plate='AYLA', lights=0):
    BENTUK[:] = [medan_ayla, atas_ayla]; G = empty(loc, rot, scale, parent); cat = mat(color or '#CC0C08', .30, .10, .9); hk = mat('#0B0D12', .12, 0, 1); hd = mat('#15181E', .55); kab = mat('#565C68', .8); kr = mat('#DDE2E8', .12, 1); krt = mat('#0E0F12', .6)
    gls, gls2, ben = kaca_('#DCE8EA', .86, 'kaca_ayla'), kaca_('#B4C0C6', .80, 'kaca_ayla'), kaca_('#F4F8FF', .97, 'mika_ayla'); led = mat('#F2F7FF', .2, 0, 0, .8+lights*3)
    kunci_ = '_bodi_ayla'; simpan = next((m for m in bpy.data.meshes if m.get(kunci_) == cat.name), None)
    if not simpan: simpan = badan(cat, mat('#08090C', .75), kab); simpan[kunci_] = cat.name
    ob = bpy.data.objects.new('ayla', simpan); bpy.context.scene.collection.objects.link(ob); ob.parent = G
    ps = lambda P, n, sg: (P, n) if sg > 0 else cermin(P, n)
    # kaca dan list
    tutup(KDP(), KD, gls, G, -.004); tutup(KBL(), KB, gls2, G, -.004)
    pita_(KDP(), KD, .006, krt, G, -.001); pita_(KBL(), KB, .005, krt, G, -.001)
    for sg in (1, -1):
        for J, m in ((JD, gls), (JB, gls2)): tutup(*ps(J(), S, sg), m, G, -.006); pita_(*ps(J(), S, sg), .0055, krt, G, 0)
        tutup(*ps(sd((-.120, .975), (-.110, 1.398), (-.166, 1.400), (-.166, .975)), S, sg), hd, G, .0015); tutup(*ps(sd((-.174, .975), (-.174, 1.400), (-.226, 1.400), (-.234, .975)), S, sg), hd, G, .0015)      # pilar B hitam
        pita_(*ps(sd((-.852, 1.03), (-.842, 1.322)), S, sg), .008, krt, G, -.002, False)
        tutup(*ps(bulat(sd((.728, .966), (.560, .968), (.572, 1.095)), .008), S, sg), hd, G, .004, .012)                                                       # segitiga spion
        # lampu depan
        P, n = ps(LAMPU(), LP, sg); tutup(P, n, ben, G, -.001, .015); pita_(P, n, .0035, krt, G, 0)
        L = lambda *q: ps([V(a) for a in q], LP, sg)
        bw = [(1.845, .505, .655), (1.76, .625, .668), (1.665, .715, .684), (1.585, .765, .716), (1.528, .782, .775)]
        pita_(*L(*[tuple(a) for a in garis_(bw, 6)]), .0085, led, G, -.020, False, .012)                                                                           # DRL huruf L
        tutup(*ps(bulat([V(a) for a in ((1.84, .49, .718), (1.60, .722, .800), (1.50, .782, .824), (1.525, .78, .770), (1.60, .755, .725), (1.70, .69, .692), (1.84, .515, .676))], .01), LP, sg), mat('#2A2E36', .3, .7, .5), G, -.055, .02)
        for (x, y, z), r in (((1.80, .535, .710), .021), ((1.75, .598, .722), .027), ((1.69, .658, .738), .031), ((1.62, .715, .758), .031)):
            p = V(jatuh(ke2([V((x, sg*y, z))], (LP[0], sg*LP[1], 0)), (LP[0], sg*LP[1], 0), -.050)[0]); E = empty(p, math.degrees(math.atan2(sg*.45, .9)), 1, G); E.rotation_euler[2] += pi/2
            box((r*2.05, .020, r*1.75), (0, .012, -r*.95), kr, E, .004); box((r*1.75, .012, r*1.42), (0, -.001, -r*.80), mat('#1B1F27', .2, .4, 1), E, .004); ball(r*.40, (0, -.004, r*.22), mat('#EAF3FF', .05, 0, 1, .5+lights*3), E, 3, (1.25, .6, .8)); box((r*1.6, .008, r*.22), (0, -.010, -r*.55), mat('#EAF3FF', .1, 0, 1, .4+lights*2), E, .002)
        tutup(*ps(bulat([V(a) for a in ((1.856, .474, .727), (1.76, .600, .760), (1.60, .730, .809), (1.465, .787, .838), (1.500, .784, .812), (1.60, .737, .786), (1.76, .606, .741), (1.850, .486, .711))], .004), LP, sg), kr, G, -.012, .02)      # alis perak
        # lampu kabut + DRL ADS
        P, n = ps(KABUT(), D, sg); tutup(P, n, hk, G, -.022, .015); pita_(P, n, .005, hk, G, -.001)
        k = lambda z0, z1, o, m, a=.475, b=.742: tutup(*ps(bulat([V((1.8, y, z)) for y, z in ((a, z0+.5*(z1-z0)), (a+.035, z1), (b, z1+.004), (b, z0+.004), (a+.02, z0))], .006), D, sg), m, G, o, .012, .022)
        k(.422, .466, -.006, hk, .478, .728); k(.438, .453, .008, led, .515, .716)
        # lampu belakang: tutup hitam, lensa merah, bagian bening dengan reflektor
        P, n = ps(STOP(), LB, sg); tutup(P, n, ben, G, 0, .015); pita_(P, n, .0035, krt, G, 0)
        M = lambda q, m, o, h=.015: tutup(*ps(bulat([V(a) for a in q], .006), LB, sg), m, G, o, h, .006)
        M([(-1.74, .610, .982), (-1.66, .70, .982), (-1.53, .772, .957), (-1.54, .768, .936), (-1.66, .70, .946), (-1.74, .608, .946)], hk, -.002)
        M([(-1.74, .606, .942), (-1.66, .70, .942), (-1.53, .772, .932), (-1.462, .792, .885), (-1.475, .790, .862), (-1.60, .745, .862), (-1.745, .600, .862)], mat('#C40812', .12, 0, 1, .22+lights), -.004)
        M([(-1.745, .600, .859), (-1.60, .745, .859), (-1.477, .790, .859), (-1.508, .786, .820), (-1.60, .755, .818), (-1.745, .595, .814)], mat('#F01018', .12, 0, 1, .38+lights*2), -.004)
        M([(-1.745, .594, .808), (-1.60, .755, .812), (-1.516, .784, .814), (-1.545, .780, .780), (-1.61, .757, .754), (-1.742, .588, .726)], mat('#D9DEE5', .22, .5, 1), -.030)
        for zz in (.738, .752, .766, .780, .794): pita_(*ps([V((-1.735, .60, zz)), V((-1.62, .73, zz+.010)), V((-1.565, .768, zz+.014))], LB, sg), .0028, mat('#F4F6F8', .15, .3, 1), G, -.020, False)
        for y0, w in ((.635, '#FFB050'), (.715, '#F4F6F8')): ball(.017, V(jatuh(ke2([V((-1.64, sg*y0, .777))], (LB[0], sg*LB[1], 0)), (LB[0], sg*LB[1], 0), -.018)[0]), mat(w, .1, 0, 1, .1), G, 3)
        # garnis merah di pintu bagasi, menyambung dari lampu ke arah logo
        gl = lambda q, m, o, t=0, rr=.006: tutup(*ps(bulat(bl(*q), rr), B, sg), m, G, o, .016, t)
        gl(((.606, .980), (.545, .974), (.522, .918), (.500, .908), (.300, .890), (.262, .862), (.594, .866)), mat('#8E0A12', .10, .1, 1), .001, .007); pita_(*ps(bulat(bl((.606, .980), (.545, .974), (.522, .918), (.500, .908), (.300, .890), (.262, .862), (.594, .866)), .006), B, sg), .0016, mat('#4A0508', .4), G, .001)
        gl(((.590, .960), (.555, .956), (.543, .926), (.587, .928)), mat('#F01A20', .15, 0, 1, .35+lights*2), .0095); gl(((.586, .917), (.505, .901), (.308, .882), (.292, .871), (.583, .875)), mat('#F01A20', .15, 0, 1, .35+lights*2), .0095)
        tutup(*ps(bulat([V(a) for a in ((-1.735, .676, 1.020), (-1.60, .532, 1.358), (-1.60, .500, 1.358), (-1.745, .628, 1.010))], .008), KB, sg), hk, G, .001)                       # list hitam samping kaca
        # stiker karbon samping + tulisan ADS
        tutup(*ps(bulat(sd((.70, .285), (-.60, .285), (-.715, .345), (-.66, .378), (-.35, .350), (.70, .296)), .004), S, sg), mat('#1A1D23', .35, .3, .6), G, .0015)
        [text(t_, .056, tuple(jatuh(ke2([V((-.545+dx*-sg, 0, .305))], (0, sg, 0)), (0, sg, 0), .003)[0]), mat(w_, .4), G, (90, 0, 180 if sg > 0 else 0), .0006, 900, bevel=0) for t_, dx, w_ in (('A', -.050, '#F0402A'), ('DS', .022, '#E8EBEF'))]
        # gagang pintu
        for x0, z0 in ((-.005, .835), (-.865, .872)):
            p = V(jatuh(ke2([V((x0, 0, z0))], (0, sg, 0)), (0, sg, 0))[0]); q = V(jatuh(ke2([V((x0-.09, 0, z0+.004))], (0, sg, 0)), (0, sg, 0))[0]); u = V((0, sg, 0))
            ball(.052, p+u*-.003+V((.012, 0, .002)), mat('#7E0A08' if not color else color, .35, .1, 1), G, 4, (1.05, .09, .62))
            P = [q+u*-.004, q+u*.022, p.lerp(q, .5)+u*.034, p+u*.034+V((.055, 0, 0)), p+u*.020+V((.092, 0, -.001)), p+u*-.004+V((.096, 0, -.002))]; o = tube([tuple(a) for a in P], .0125, cat, G); o.data.resolution_u = 12
        # spion
        E = empty((.60, sg*.865, 1.035), 0, 1, G)
        def elip(m, x0, x1, k=1., z0=-9, z1=9):
            n_, l_ = 40, 24; vs = []
            for i in range(l_+1):
                b = -pi/2+pi*i/l_
                for j in range(n_):
                    a = 2*pi*j/n_; f = lambda c, e: math.copysign(abs(c)**e, c); X = .078*f(Co(b), .7)*f(Co(a), .75); Y = .118*f(Co(b), .7)*f(Si(a), .75); Z = .068*f(Si(b), .85)
                    vs.append((max(x0, min(x1, X*(1-.18*(Y*sg > 0))-.12*Y*sg))*k, Y*k, max(z0, min(z1, Z*(1-.10*sg*Y/.1)))*k))
            return mesh(vs, [(i*n_+j, i*n_+(j+1) % n_, (i+1)*n_+(j+1) % n_, (i+1)*n_+j) for i in range(l_) for j in range(n_)], m, E, 40, .0004)
        elip(cat, -.045, 9, 1, -.036); elip(hd, -.043, 9, .985, -9, -.02); o = elip(mat('#B9C4CF', .02, 1), -.047, -.040, .90); elip(mat('#E8791A', .2, 0, 1, lights), .03, 9, 1.012, -.040, -.029)
        tube([(.02, -sg*.05, -.050), (.035, -sg*.10, -.066), (.045, -sg*.155, -.062)], .019, hd, E); box((.10, .03, .03), (.045, -sg*.125, -.082), hd, E, .012)
        # wiper depan
        for y0, y1 in (((-.08, .46) if sg > 0 else (-.58, -.10)),):
            q = [V((.86-.05*abs((y0+(y1-y0)*i/8)/.55)**2-.10*i/8, y0+(y1-y0)*i/8, 1.03)) for i in range(9)]
            K = [V(a) for a in jatuh(ke2(q, KD), KD, .009)]; tube([tuple(a) for a in K], .0055, krt, G); K2 = [V(a) for a in jatuh(ke2(q, KD), KD, .020)]
            pv = V(jatuh(ke2([V((.93, y0+.04, .985))], KD), KD, .012)[0]); tube([tuple(pv), tuple(pv.lerp(K2[4], .5)+V((.004, 0, .010))), tuple(K2[4])], .007, krt, G); ball(.014, pv, krt, G, 3)
        # roda
        for wx in (FW, RW):
            W = empty((0, 0, 0), 0, 1, empty((wx, sg*.722, R), (steer if wx > 0 else 0)+(0 if sg > 0 else 180), 1, G)); WHEELS.setdefault(G.name, []).append((W, sg))
            c = next((o for o in bpy.data.objects if o.get('_roda_ayla') and o.children), None)
            if c:
                for a in c.children: q = a.copy(); bpy.context.scene.collection.objects.link(q); q.parent = W
            else: roda(W); W['_roda_ayla'] = 1
    # grille
    g = grille(); tutup(g, D, hd, G, -.055, .03); pita_(g, D, .004, krt, G, -.001)
    tutup(bulat(dp((0, .744), (.47, .731), (.495, .668), (.46, .640), (0, .640), (-.46, .640), (-.495, .668), (-.47, .731)), .006), D, hk, G, -.012, .015, .02)
    for sg in (1, -1): tutup(*ps(bulat(dp((.50, .660), (.455, .600), (.345, .462), (.300, .468), (.395, .640), (.46, .640)), .006), D, sg), mat('#1E222A', .4, 0, .4), G, -.010, .015, .02)
    vs, fs = [], []; ny = 23                                                                            # pola permata pada pita atas
    for j in range(4):
        for i in range(-ny, ny+1):
            y = (i+.5*(j % 2))*.0205; z = .656+.0225*j-.012*(y/.47)**2
            if abs(y) > .463+.0 or abs(y) < .078 or z > .738-.03*(y/.47)**2: continue
            s = .0098*(.55+.45*min(1, abs(y)/.3+.25)); q = [(y-s, z-s*.8), (y+s, z-s*.8), (y, z+s*1.05)]; a = jatuh(q, D, .0085); t = jatuh([(y, z-s*.2)], D, .0085+.007)[0]; b = len(vs); vs += [tuple(x) for x in a]+[tuple(t)]; fs += [(b, b+1, b+3), (b+1, b+2, b+3), (b+2, b, b+3)]
    mesh(vs, fs, mat('#3A404B', .15, .6, 1), G)
    for z, a in ((.622, .425), (.594, .405), (.566, .385)): pita_(dp((-a, z), (0, z), (a, z)), D, .0065, mat('#2C313A', .35, .2, .4), G, -.020, False)
    for z, a in ((.385, .40), (.345, .45), (.305, .50)): pita_(dp((-a, z), (0, z), (a, z)), D, .006, mat('#2C313A', .4), G, -.022, False)
    for i in range(-7, 8): y = i*.062; pita_(dp((y, .278), (y, .42)), D, .0045, mat('#2C313A', .4), G, -.030, False)
    q = V(jatuh([(0, .672)], D, .012)[0]); E = empty(q, 90, 1, G); E.rotation_euler[0] = math.radians(-6); emblem_ayla(E, .062, kr)
    pelat(plate, (1.915, 0, .487), 90, G)
    # bibir karbon ADS
    n_ = 36; vs = []
    for i in range(n_+1):
        y = -.70+1.40*i/n_; a = abs(y)/.70; x = float(jatuh([(y, .235)], D)[0][0]); zz = .012*max(0, a-.75)/.25
        for dx, z in ((-.05, .258), (.004, .262), (.040, .236+zz), (.044, .222+zz), (.036, .206+zz), (-.03, .186), (-.09, .184)): vs.append((x+dx*(1 if dx < 0 else 1-.55*max(0, a-.6)/.4), y, z))
    mesh(vs, [(7*i+j, 7*i+j+1, 7*i+j+8, 7*i+j+7) for i in range(n_) for j in range(6)], mat('#23272F', .3, .4, .8), G, 50)
    for s, y, c in (('A', -.027, '#FF2A20'), ('DS', .012, '#D5DAE0')): text(s, .042, (float(jatuh([(0, .235)], D)[0][0])+.0435, y+.0, .2125), mat(c, .3, .2, .5), G, (90, 0, 90), .001, 900, 'CENTER', 0)
    # buritan
    fs_ = lambda p: smin(smin(smin(tab(p[..., 0], ATAP+[(-1.95, 1.335)])-.035*(np.abs(p[..., 1])/.55)**2.4+.004-p[..., 2], p[..., 2]-(1.368-.05*(np.abs(p[..., 1])/.55)**2.4+.10*(p[..., 0]+1.6)), .012), p[..., 0]+1.725-.13*(np.abs(p[..., 1])/.55)**2.5, .015), smin(.560-np.abs(p[..., 1])+.10*(p[..., 0]+1.5), -1.50-p[..., 0], .012), .02)
    X, Y = np.linspace(-1.75, -1.50, 22), np.linspace(-.58, .58, 90)
    def lempeng():
        g = [(x, y) for x in X for y in Y]; g = np.array(g); q = np.stack([g[:, 0], g[:, 1], tab(g[:, 0], ATAP+[(-1.95, 1.335)])-.035*(np.abs(g[:, 1])/.55)**2.4-.022], -1)
        s = np.clip(q[:, 1]/(.572+.10*(q[:, 0]+1.5)), -9, 9); return q
    q = lempeng(); O = np.stack([np.full(len(q), -1.62), q[:, 1]*.86, tab(np.full(len(q), -1.62), ATAP)-.035*(np.abs(q[:, 1]*.86)/.55)**2.4-.026], -1); nx, ny_ = len(X), len(Y); vs = []; fs = []
    for up in (1, -1):
        d = np.stack([(q[:, 0]-O[:, 0]), (q[:, 1]-O[:, 1]), np.full(len(q), .02*up)], -1); d /= np.linalg.norm(d, axis=1)[:, None]; p = cari(O, d, .35, fs_, 0, 120); b = len(vs); vs += [tuple(a) for a in p]
        fs += [(b+i*ny_+j, b+i*ny_+j+1, b+(i+1)*ny_+j+1, b+(i+1)*ny_+j) for i in range(nx-1) for j in range(ny_-1)]
    rg = [i*ny_ for i in range(nx)]+[(nx-1)*ny_+j for j in range(1, ny_)]+[i*ny_+ny_-1 for i in range(nx-2, -1, -1)]+[j for j in range(ny_-2, 0, -1)]; fs += [(rg[i], rg[(i+1) % len(rg)], rg[(i+1) % len(rg)]+nx*ny_, rg[i]+nx*ny_) for i in range(len(rg))]
    mesh(vs, fs, cat, G, 40); box((.012, .26, .014), (-1.722, 0, 1.358), mat('#B3101A', .2, 0, 1, .4+lights), G, .004)
    q = V(jatuh([(0, .872)], B, .001)[0]); E = empty(q, -90, 1, G); E.rotation_euler[0] = math.radians(-7); logo_d(E, .078, kr, cat)
    for sg in (1, -1): pita_(bl((sg*.146, .968), (sg*.146, .87), (sg*.140, .812), (sg*.10, .808)), B, .0012, mat('#5A0605' if not color else '#101216', .5), G, 0, False)
    def tulis(t, y, z, u, m=kr, miring=0, w=900, o=.009):
        p = V(jatuh([(-y, z+u*.35)], B, o)[0]); p.z -= u*.35; q = text(t, u, tuple(p), m, G, (86, 0, -90-math.degrees(math.atan(.495*y*abs(y)/.439))), .003, w, bevel=.0006 if m == kr else 0); q.data.shear = miring; return q
    tulis('AYLA', -.450, .780, .068, miring=.45).data.space_character = 1.12; tutup(bulat(bl((-.480, .769), (-.548, .769), (-.548, .740), (-.480, .740)), .003), B, mat('#C3C9D1', .38, .7), G, .001, .015, .004); tulis('R', -.514, .744, .029, mat('ink'), w=800, o=.0072)
    tulis('ASTRA', .475, .786, .044); tutup(bulat(bl((.553, .781), (.397, .781), (.397, .752), (.553, .752)), .003), B, mat('#C3C9D1', .38, .7), G, .001, .015, .004); tulis('DAIHATSU', .475, .7575, .0250, mat('ink'), w=800, o=.0072); tulis('VVT-i', .420, .716, .036, miring=.3)
    pelat(plate, (float(jatuh([(0, .345)], B, .004)[0][0]), 0, .345), -90, G)
    pv = V(jatuh([(.19, .895)], B, .014)[0]); a = [V(p) for p in jatuh(ke2([V((-1.75, y, z)) for y, z in ((-.115, .995), (-.02, 1.006), (.10, 1.006), (.22, 1.002), (.345, .996))], KB), KB, .012)]          # wiper: poros di kanan logo
    tube([tuple(p) for p in a], .0065, krt, G); tube([tuple(pv), tuple(pv.lerp(a[0], .55)+V((-.012, 0, .008))), tuple(a[0]+V((-.014, -.004, .004))), tuple(a[1]+V((-.012, 0, .004))), tuple(a[2]+V((-.004, 0, .002)))], .010, krt, G); ball(.024, pv, krt, G, 3, (.8, 1, 1.25))
    # antena, tutup bensin, lampu sein samping
    p = V((-1.22, 0, 1.462)); ball(.028, p, krt, G, 3, (1.5, .8, .5)); tube([tuple(p), tuple(p+V((-.10, 0, .175)))], .0045, krt, G, False, False); ball(.007, p+V((-.10, 0, .177)), krt, G, 2)
    pita_([V((-1.32+.072*Co(a), .8, .835+.068*Si(a))) for a in (2*pi*i/40 for i in range(40))], S, .0014, mat('#4E0605' if not color else '#101216', .6), G, .0)
    # kolong, kabin
    box((2.6, 1.0, .20), (-.05, 0, .19), mat('#0A0B0E', .8), G, .02); hull([(x, y, z) for x, z in ((.90, .88), (.62, .90), (.52, .84), (.56, .62), (.90, .5)) for y in (-.66, .66)], kab, G, .03)
    box((.03, .24, .15), (.565, 0, .86), mat('#0A0C10', .1, 0, 1), G, .012, (0, -12, 0)); box((.006, .21, .115), (.548, 0, .878), mat('#1B3F78', .2, 0, 1, .35), G, .004, (0, -12, 0)); box((.09, .30, .07), (.60, -.37, .885), kab, G, .03)
    jk = mat('#8A919D', .85)
    for y in (.36, -.36): jok(.02, y, G, jk)
    jok(-.86, 0, G, jk, 1.16, True); box((.50, .16, .10), (.15, 0, .43), kab, G, .03)
    E = empty((.40, -.37, .845), 0, 1, G); E.rotation_euler[1] = math.radians(-24); k = mat('#1A1C21', .45); tube([(0, .175*Co(a), .165*Si(a)) for a in (2*pi*i/48 for i in range(48))], .015, k, E, True, False); ball(.052, (.02, 0, 0), k, E, 4, (.5, 1.15, 1))
    for a in (0, 180, 270): b = math.radians(a); tube([(.015, .03*Co(b), .03*Si(b)), (0, .165*Co(b), .158*Si(b))], .014, k, E)
    tube([(.03, 0, 0), (.22, 0, -.02)], .025, k, E); ball(.05, (.215, 0, 1.335), kab, G, 3, (.45, 2.3, .75))
    return G

# ------------------------------------------------------------------ render
SUDUT = dict(depan=((.03, 0, .69), 9.5, 42, 11, 128, 1600, 1000), samping=((0, 0, .72), 12, 0, 4, 200, 1600, 760), belakang=((-.02, 0, .69), 9.5, -48, 13, 128, 1600, 1000), muka=((1.2, 0, .74), 11, 90, 6, 170, 1200, 1000),
             buritan=((-1.2, 0, .74), 11, -90, 6, 170, 1200, 1000), lampu=((1.72, -.52, .66), 5, 62, 14, 175, 1200, 900), velg=((1.2, -.8, .36), 5, 18, 6, 190, 1000, 1000), stop=((-1.65, -.5, .8), 5, -52, 12, 165, 1200, 900))
def studio():
    stage('#B9C2CE', power=.8, fill=.24)
    for p, k, e, a, b, c in (((2.0, -7, 5.5), (0, 0, .5), 300, 8.0, 2.0, '#FFFFFF'), ((8, -1, 4.5), (.5, 0, .5), 190, 6.0, 1.8, '#FFF4E6'), ((-8, -1.5, 4.5), (0, 0, .6), 190, 6, 1.8, '#E4EEFF'), ((2.6, .8, 6), (.6, 0, .5), 150, 3.2, 3.2, '#FFFFFF')):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.shape = 'RECTANGLE'; l.size = a; l.size_y = b; l.color = lin(c); o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = p; o.rotation_euler = (V(k)-o.location).to_track_quat('-Z', 'Y').to_euler()
def lembar(d):
    """gabungan semua render jadi lembar_ayla.png (perlu pillow)"""
    from PIL import Image, ImageDraw, ImageFont
    H = lambda u, w=800: ImageFont.truetype(f'{HERE}/fonts/Inter-{w}.ttf', u); L = Image.new('RGB', (2400, 2447), '#F4F5F7'); g = ImageDraw.Draw(L)
    g.text((60, 48), 'DAIHATSU AYLA', font=H(92, 900), fill='#14213D'); g.text((64, 158), 'Model 3D Seri Sales  |  1.2 R ADS, merah  |  3,76 x 1,67 x 1,51 m, jarak sumbu roda 2,5 m', font=H(36), fill='#6B7484')
    for n, t, x, y, w, h in (('depan', 'Depan serong', 60, 240, 1130, 700), ('belakang', 'Belakang serong', 1210, 240, 1130, 700), ('samping', 'Samping', 60, 960, 1130, 537), ('muka', 'Depan', 1210, 960, 555, 537), ('buritan', 'Belakang', 1785, 960, 555, 537),
                             ('lampu', 'Lampu depan', 60, 1517, 740, 870), ('velg', 'Velg & ban', 820, 1517, 740, 870), ('stop', 'Lampu belakang', 1580, 1517, 760, 870)):
        a = Image.open(f'{d}/{n}.png').convert('RGB'); k = max(w/a.width, h/a.height)*(1.16 if n == 'velg' else 1); a = a.resize((round(a.width*k)+1, round(a.height*k)+1), 1); u, v = (a.width-w)//2, (a.height-h)//2; m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 28, 255)
        L.paste(a.crop((u, v, u+w, v+h)), (x, y), m); q = g.textlength(t, font=H(32)); g.rounded_rectangle((x+24, y+h-82, x+72+q, y+h-24), 16, '#14213D'); g.text((x+48, y+h-73), t, font=H(32), fill='white')
    L.save(f'{d}/lembar_ayla.png')
if __name__ == '__main__':
    d, nm = sys.argv[1], sys.argv[2].split(','); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 96; os.makedirs(d, exist_ok=True)
    if nm == ['lembar']: lembar(d); sys.exit()
    reset(); studio(); ayla(lights=.1)
    for n in nm:
        t, j, az, el, ln, w, h = SUDUT[n]; camera(t, j, az, el, ln); bpy.context.scene.cycles.transparent_max_bounces = 16; render(os.path.abspath(f'{d}/{n}.png'), int(w*k), int(h*k), spp)
