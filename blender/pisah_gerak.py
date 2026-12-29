"""Gerak bersama untuk video perpisahan: Pak Wisnu dan Pak Muhajir (dan staf untuk lambai/idle). Skala 1.5, 30 fps, t = detik, u = 0..1.
  from pisah_gerak import *
  (pm, rm), (pw, rw) = posisi_salaman((0, 0, 0), arah=0);  M = Muhajir(pm, rm, 1.5);  W = Wisnu(pw, rw, 1.5)
  salaman(M, W, t)                         # 9 detik: ulur, genggam, goyang 2x, tepuk bahu 3x, tahan, lepas
Tiap fungsi mengatur pose satu frame. render.use_persistent_data harus False."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dio, tokoh, wisnu, muhajir; from dio import *
from wisnu import Wisnu; from muhajir import Muhajir
from mathutils.bvhtree import BVHTree
V = Vector; LAMA = 9.0
cl01 = lambda x: max(0., min(1., x))
hal = lambda x: (lambda u: u*u*u*(u*(6*u-15)+10))(cl01(x))                       # percepatan & perlambatan lembut
seg_ = lambda t, a, d: hal((t-a)/d)
mix = lambda a, b, u: tuple(x+(y-x)*u for x, y in zip(a, b))
KEDIP = lambda t, *T: 1-.88*max([0]+[S(pi*cl01((t-a)/.20))**.8 for a in T])

# ------------------------------------------------------------ bentuk tangan (x = arah jari, y = arah jempol, p = arah telapak)
YY = (.042, .0145, -.0135, -.040); LL = (.95, 1.05, 1.0, .82)
def rata(P, n=6):
    """titik dibagi rata menurut panjang, supaya dua bentuk bisa dicampur"""
    P = [V(p) for p in P]; L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+(b-a).length)
    return [di_(P, L, L[-1]*i/(n-1)) for i in range(n)]
def ruas_(y, sd, pj, buka=0):
    q = V((.092, y, .004)); P = [q.copy()]; c = math.radians(buka)
    for t, l in zip(sd, pj): t = math.radians(t); q = q+V((Co(t)*Co(c), Co(t)*S(c), S(t)))*l; P.append(q.copy())
    return P
bentuk_ = lambda J, K: [rata(p) for p in J]+[rata(K)]
SANTAI_ = bentuk_([ruas_(y, (16+4*i, 44+5*i, 72+5*i), (.042*l, .036*l, .024*l)) for i, (y, l) in enumerate(zip(YY, LL))], [(.028, .044, .012), (.064, .066, .026), (.100, .066, .040)])
BUKA_ = bentuk_([ruas_(y, (2, 8, 14), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (13, 3, -7, -19))], [(.030, .045, .010), (.062, .086, .014), (.092, .118, .014)])
ULUR_ = bentuk_([ruas_(y, (0, 4, 8), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (3, 1, -1, -4))], [(.030, .045, .010), (.055, .088, .010), (.082, .118, .010)])
BAHU_ = bentuk_([ruas_(y, (12, 34, 52), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (7, 2, -3, -9))], [(.030, .045, .010), (.066, .080, .018), (.094, .098, .036)])
PAHA_ = bentuk_([ruas_(y, (6, 14, 24), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (7, 2, -3, -9))], [(.030, .045, .010), (.064, .080, .012), (.094, .096, .018)])
JARAK_P, JARAK_X = .096, .200                                                    # tebal dua telapak, jarak dua pergelangan saat menggenggam
def penampang(x):
    """setengah tinggi dan tebal tangan pada x dari pergelangan"""
    e = lambda c, a: math.sqrt(max(0, 1-((x-c)/a)**2)); return max(.0725*e(.052, .080), .0545*e(.004, .068), .030), max(.049*e(.052, .080), .0545*e(.004, .068), .030)
def genggam_(h):
    """jari melilit tangan lawan; h 0 = jari turun di depan telapak lawan, 1 = memeluk sampai punggung tangannya"""
    J = []
    for y, X, l in zip(YY, (.193, .170, .148, .127), (.172, .168, .160, .150)):
        r = .025; H, T = penampang(JARAK_X-X); H += r; T += r; f0 = math.pi-math.asin(max(-.9, min(.9, y/H))); P = [V((.088, y, .006)), V((X-.022, y*.92, max(-.002, JARAK_P-T*abs(Co(f0))-.002)))]; f, q, sisa = f0, None, l; q = V((X, H*S(f), JARAK_P+T*Co(f))); P.append(q.copy()); batas = f0+(math.radians(318)-f0)*h
        while sisa > 0:
            if f < batas: f += .12; n = V((X, H*S(f), JARAK_P+T*Co(f)))
            else: d = V((0, H*Co(f), -T*S(f))).normalized(); n = q+d*.009
            sisa -= (n-q).length; q = n; P.append(q.copy())
        J.append(P)
    return bentuk_(J, [(.036, .050, .006), (.060, .086, .024), (.088, .096, .064), (.110, .087, .104), (.118, .066, .140)])
campur_ = lambda A, B, u: [[a.lerp(b, u) for a, b in zip(p, q)] for p, q in zip(A, B)]
def genggaman(g):
    """g 0 = terulur lurus, .5 = jari turun, 1 = menggenggam"""
    if g < .5: A = campur_(ULUR_, genggam_(0), hal(g/.5)); A[4] = ULUR_[4]; return A
    h = hal((g-.5)/.5); A = genggam_(h); A[4] = [a.lerp(b, h)+V((0, .030*S(pi*h), 0)) for a, b in zip(ULUR_[4], A[4])]; return A

def tangan_(s, p, d, up, bt, sg):
    """pengganti Tokoh.tangan bila bentuk berupa dict(jari=..., d=arah tangan, jempol=...) dalam ruang badan"""
    if isinstance(bt, str): return type(s).tangan(s, p, d, up, bt, sg)
    a, k = s.sementara, s.k; dl = V(d).normalized(); f = 1 if sg > 0 else -1; W = isinstance(s, Wisnu)
    def rangka(d, up, c, nm='tangan'): up = V(up); up = (up-d*up.dot(d)).normalized(); E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, up, d.cross(up)*c)).transposed().to_4x4(); E['bag'] = nm+('_ki' if sg < 0 else '_ka'); a.append(E); return E
    dt = V(bt['d']).normalized() if bt.get('d') else dl; E = rangka(dt, bt.get('jempol', up), f); ku = mat('#F8DCC8' if W else '#F8D5BC', .3, 0, .4); add = a.append
    add(ball(.0530, (0, 0, 0), k, E, 4, (1.15, 1, 1))); add(ball(.074, (.052, 0, 0), k, E, 4, (1.08, .98, .66))); add(ball(.032, (.040, .036, .010), k, E, 3, (1.25, .9, .9))); [add(ball(.0205, (.094, y, -.010), k, E, 3)) for y in YY]
    for i, P in enumerate(bt['jari']):
        r0, r1 = ((.0218, .0188), (.0222, .0190), (.0218, .0188), (.0200, .0174), (.0262, .0216))[i]; C = catmull(P, 5); m = len(C); T = (C[-1]-C[-2]).normalized(); add(selang(C+[C[-1]+T*r1*S(pi/2*j/6) for j in range(1, 7)], [r0+(r1-r0)*j/(m-1) for j in range(m)]+[max(.0008, r1*Co(pi/2*j/6)) for j in range(1, 7)], k, E, 6))
        b = -((P[-1]-P[-2]).normalized()-(P[-3]-P[-4]).normalized())+V((0, .05, -.12) if i < 4 else (0, .25, -.45)); b = (b-T*b.dot(T)).normalized(); o = ball(r1*.80, (0, 0, 0), ku, E, 3); o.matrix_local = Matrix.Translation(C[-1]+b*r1*.74+T*r1*.10) @ Matrix((T, b.cross(T), b)).transposed().to_4x4() @ Matrix.Diagonal((1.05, .82, .42, 1)); add(o)
    if W: s.manset_(rangka(dl, up, 1, 'manset'), f, sg)
    elif isinstance(s, Muhajir) and sg > 0: dio.jam(s, rangka(dl, up, 1, 'jam'))
    return E

# ------------------------------------------------------------ pose dasar
TEGAK = dict(ki=(-.415, -.07, .665), siku_ki=(-1, .25, .1), jempol_ki=(.62, -.80, 0), ka=(.415, -.07, .665), siku_ka=(1, .25, .1), jempol_ka=(-.62, -.80, 0), kaki_ki=(-.150, 0, 0), kaki_ka=(.150, 0, 0), arah_ki=(0, 0, -14), arah_ka=(0, 0, 14), condong=(-2, 0, 0), kepala_rot=(-2.5, 0, 0), pinggul=(0, 0, 0), gepeng=1)
def tegak(T): return dict(TEGAK, mulut='senyum' if isinstance(T, Wisnu) else 'gigi', bentuk_ki=dict(jari=SANTAI_), bentuk_ka=dict(jari=SANTAI_)) if isinstance(T, (Wisnu, Muhajir)) else dict({k: v for k, v in TEGAK.items() if 'jempol' not in k}, mulut='senyum')
def matriks(T, k):
    """ruang badan -> dunia untuk pose k, tanpa perlu membangun posenya"""
    g = k.get('gepeng', 1); G = Matrix.Translation(T.G.location) @ T.G.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*T.G.scale, 1)); q = V(k['pinggul'])+V((0, 0, .20)); w = 1/math.sqrt(g)
    from mathutils import Euler; return G @ Matrix.Translation((0, 0, k.get('angkat', 0))) @ Matrix.Translation(q) @ Euler([math.radians(x) for x in k['condong']]).to_matrix().to_4x4() @ Matrix.Diagonal((w, w, g, 1))
def pasang(T, k, kelopak=1):
    """T.pose dengan lengan yang memanjang halus bila sasaran jauh, tangan bentuk sendiri, dan kedip"""
    if 'tangan' not in T.__dict__: T.tangan = lambda *a: tangan_(T, *a)
    L = T.sementara; D = {o.data for o in L if o.data}; bpy.data.batch_remove(L); bpy.data.batch_remove([d for d in D if d.users == 0]); T.sementara = []
    asli = tokoh.sendi
    def sendi_(a, b, l1, l2, n): r = max(1, (V(b)-V(a)).length/.525) if l1 == .27 else 1; return asli(a, b, l1*r, l2*r, n)
    tokoh.sendi = muhajir.sendi = sendi_; dio.KELOPAK[0] = kelopak
    try: T.pose(**k)
    finally: tokoh.sendi = muhajir.sendi = asli; dio.KELOPAK[0] = 1.
    return T
def napas(k, t, p=0, g=1):
    """napas dan ayunan berat badan yang sangat halus; telapak tetap di lantai"""
    n = S(2*pi*t/3.6+p); k['gepeng'] = k.get('gepeng', 1)*(1+.004*g*n); a, b = S(2*pi*t/5.3+p*1.7), S(2*pi*t/4.4+p+1)
    k['pinggul'] = tuple(V(k['pinggul'])+V((.006*g*a, 0, -.002*g))); k['condong'] = tuple(V(k['condong'])+V((.4*g*n, .5*g*a, 0))); k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((.7*g*b, .6*g*a, 1.0*g*S(2*pi*t/6.1+p)))); return k

# ------------------------------------------------------------ 2. salaman
JARAK = .96                                                                      # jarak dua tokoh dalam satuan tokoh (dikali skala)
def jarak_salaman(skala=1.5): return JARAK*skala
def posisi_salaman(pusat=(0, 0, 0), arah=0, skala=1.5, serong=50):
    """((tempat, putar) Pak Muhajir di kiri layar, (tempat, putar) Pak Wisnu di kanan layar); arah = putaran pasangan (derajat)"""
    a = math.radians(arah); d = V((Co(a), S(a), 0))*jarak_salaman(skala)/2; c = V(pusat); return (tuple(c-d), arah+serong), (tuple(c+d), arah-serong)
def salaman(M, W, t):
    """9 detik. 0-1.3 mengulurkan tangan, 1.3-1.9 menggenggam, 2.0-4.2 goyang pelan 2 kali, 3.2-7.0 tangan kiri Pak Muhajir di bahu (tepuk 3 kali), 7.2-7.9 genggaman dilepas, 9.0 kembali tegak"""
    sk = M.G.scale[0]; ulur = seg_(t, .15, 1.15)*(1-seg_(t, 7.75, 1.15)); rapat = seg_(t, .95, .50)*(1-seg_(t, 7.62, .45)); g = cl01((t-1.35)/.60)*(1-cl01((t-7.05)/.62)); bahu = seg_(t, 2.7, 1.05)*(1-seg_(t, 6.2, 1.05))
    goyang = S(2*pi*(t-2.05)/1.15)*seg_(t, 2.05, .3)*(1-seg_(t, 4.0, .35)) if 2.05 < t < 4.35 else 0
    km, kw = tegak(M), tegak(W); napas(km, t, 0, .8); napas(kw, t, 2, .8); hor = seg_(t, .2, 1.1)*(1-seg_(t, 7.9, 1.0))
    km['condong'] = tuple(V(km['condong'])+V((2*hor+1.5*bahu, 0, -9*bahu))); kw['condong'] = tuple(V(kw['condong'])+V((2*hor, 0, 0))); km['kepala_rot'] = tuple(V(km['kepala_rot'])+V((-1*hor-2*bahu, 0, 12+4*bahu))); kw['kepala_rot'] = tuple(V(kw['kepala_rot'])+V((-1*hor+2*S(pi*seg_(t, 4.6, 1.2)), 0, -12))); km['lirik'], kw['lirik'] = (3.4, 0), (-3.4, 0)
    Bm, Bw = matriks(M, km), matriks(W, kw); Am, Aw = Bm @ V((-.205, 0, 1.095)), Bw @ V((-.205, 0, 1.095)); C = (M.G.location+W.G.location)/2; C = C.lerp((Am+Aw)/2, .25); C += (M.G.location-W.G.location).normalized().cross(V((0, 0, 1)))*(-.05*sk); C.z = M.G.location.z+sk*(1.085+.040*goyang); a = Aw-Am; a.z = 0; a.normalize(); z = V((0, 0, 1)); N = z.cross(a)      # N = arah telapak Pak Muhajir
    for B, k, sg, i in ((Bm, km, 1, 0), (Bw, kw, -1, 1)):
        R = B.inverted().to_3x3(); d, n = a*sg, N*sg; jauh = 1-rapat; tk = d*Co(.10*goyang)+z*S(.10*goyang)*sg; w = C-tk*sk*(JARAK_X/2+.075*jauh)-n*sk*(JARAK_P/2+.050*jauh); w = B.inverted() @ w; r = V(k['ki']); u = ulur; p = r.lerp(w, u)+V((-.05, -.10, .03))*S(pi*u)*.8
        D = (R @ tk).normalized(); lr = (w-V((-.30, -.02, .84))).normalized(); D = V((0, -.2, -1)).lerp(D, hal(u*1.15)).normalized(); jp = V(k['jempol_ki']).lerp(R @ z, hal(u*1.3)).normalized()
        k.update(ki=tuple(p), siku_ki=tuple(V(k['siku_ki']).lerp(V((-.8, .35, -.75)), u)), jempol_ki=tuple(jp), bentuk_ki=dict(jari=campur_(SANTAI_, genggaman(g), hal(u*1.2)), d=tuple(D), jempol=tuple(jp)))
    if bahu > 0:                                                                 # tangan kiri Pak Muhajir ke bahu kanan Pak Wisnu
        R = Bm.inverted().to_3x3(); A = Bm @ V((.205, 0, 1.095)); h = Aw-A; h.z = 0; h.normalize(); lu = Bw.to_3x3() @ V((-1, 0, 0)); lu.normalize(); n = (z*.86+lu*.42-h*.12).normalized(); d = (h-n*h.dot(n)).normalized(); tepuk = sum(S(pi*cl01((t-x)/.52)) for x in (4.05, 4.70, 5.35)) if t < 6 else 0
        c = Aw+lu*sk*.030+n*sk*(.0912+.0475+.040*tepuk+.045*(1-bahu))+lu*sk*.10*S(pi*bahu); w = Bm.inverted() @ (c-d*sk*.055); r = V(km['ka']); m = V((.46, -.13, 1.21)); u = bahu; p = r*(1-u)**2+(m*2-(r+w)/2)*2*u*(1-u)+w*u*u; e = hal(u*1.1); jp = R @ (-(d.cross(n))); jp = jp if (R @ d).cross(jp).dot(R @ -n) > 0 else -jp
        km.update(ka=tuple(p), siku_ka=tuple(V(km['siku_ka']).lerp(V((.8, .1, -.8)), u)), jempol_ka=tuple(V(km['jempol_ka']).lerp(jp, e))); km['bentuk_ka'] = dict(jari=campur_(SANTAI_, BAHU_, e), d=tuple(V((0, -.2, -1)).lerp(R @ d, e).normalized()), jempol=km['jempol_ka'])
    pasang(M, km, KEDIP(t, .5, 3.1, 6.05)); pasang(W, kw, KEDIP(t, .9, 4.4, 7.4))

# ------------------------------------------------------------ pemeriksaan
def jala(T, saring=lambda o: True):
    """(objek, titik dunia, BVH) semua bagian tokoh"""
    dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in (T.G if isinstance(T, tokoh.Tokoh) else T).children_recursive:
        if o.type not in ('MESH', 'CURVE') or not saring(o): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); Mw = o.matrix_world; P = [Mw @ v.co for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear()
        if len(P) > 60: L.append((o, P, BVHTree.FromPolygons(P, F), [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]))
    return L
ARAH = [V(v).normalized() for v in ((.31, .87, .38), (-.71, .22, .67), (.12, -.55, -.83))]
def silang(T, p, a):
    n = 0; q = p
    while n < 40:
        h = T.ray_cast(q, a)
        if h[0] is None: break
        n += 1; q = h[0]+a*1e-5
    return n
def tembus(A, B, skala=1.5):
    """kedalaman tembus terbesar dan jarak terdekat antara dua tokoh/benda (satuan tokoh)"""
    A, B = jala(A), jala(B); dekat, C = 9, {}
    for X, Y in ((A, B), (B, A)):
        for o, P, _, lo, hi in X:
            for q, _p, T, l2, h2 in Y:
                if any(lo[i] > h2[i]+.03 or l2[i] > hi[i]+.03 for i in range(3)): continue
                for p in P[::2]:
                    if any(p[i] > h2[i]+.03 or p[i] < l2[i]-.03 for i in range(3)): continue
                    x, n, _i, d = T.find_nearest(p)
                    if x is None: continue
                    kk = (jenis(o), jenis(q)); di = d > .002 and d > C.get(kk, (0,))[0] and all(silang(T, p, a)%2 for a in ARAH)
                    if di: C[kk] = (d, o.name, q.name, tuple(round(v, 3) for v in p))
                    else: dekat = min(dekat, d)
    return round(dekat/skala, 4), {k: (round(v[0]/skala, 4), *v[1:]) for k, v in sorted(C.items(), key=lambda x: -x[1][0])[:5]}
def jenis(o):
    p = o.parent; n = p.get('bag'); return n or ('badan' if o.type == 'MESH' else 'lengan')

def uji(n, dari, t, skala=1.5):
    reset(); bpy.context.scene.render.use_persistent_data = False; stage('#B9C0CB', power=1.55, fill=.42)
    if n == 'salaman': (pm, rm), (pw, rw) = posisi_salaman((0, 0, 0)); M, W = Muhajir(pm, rm, 1.5), Wisnu(pw, rw, 1.5); return [M, W], lambda t: salaman(M, W, t)

if __name__ == '__main__':                                                       # python pisah_gerak.py <folder> <gerak> <t1,t2,...> [dekat] [lebar]
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); n = A[1]; TT, f = uji(n, 0, 0); lebar = int(A[4]) if len(A) > 4 else 480; dk = A[3] if len(A) > 3 else '0'
    if dk == '1': camera((-.05, 0, 1.62), 9, 0, 6, 300)
    elif dk == '2': camera((-.05, 0, 1.62), 9, 180, 6, 300)
    elif dk == '3': camera((.2, 0, 1.75), 9, 20, 60, 260)
    else: camera((0, 0, 1.62), 14, 0, 4, 128)
    for q in A[2].split(','):
        f(float(q)); bpy.context.view_layer.update()
        if len(TT) > 1: print('TEMBUS', q, *tembus(*TT), flush=True)
        if dk != '-': render(os.path.abspath(f'{A[0]}/{n}{dk}_{float(q):05.2f}.png'), lebar, lebar if dk != '0' else round(lebar*1.25), 10)
