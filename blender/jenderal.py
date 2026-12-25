"""Jenderal: kambing Etawa bos kantor. Badan putih gemuk, kepala hitam, telinga panjang jatuh, tanduk kecil, mata setengah merem, kacamata hitam, dasi merah, kartu kosong. Bulu helai asli (hair curves).
  from jenderal import Jenderal;  J = Jenderal(loc, rot, skala, pose='berdiri'|'duduk'|'gebrak'|'cap')      # skala sama dengan Dio, menghadap -Y
python jenderal.py <folder> <depan,samping,belakang,duduk,gebrak,cap> [skala] [sampel] [kepadatan bulu]      lalu: python jenderal.py <folder> lembar"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dio import *
import numpy as np
from mathutils import Euler, bvhtree
import lib
def box(u, p, *a): return lib.box(u, (p[0], p[1], p[2]-u[2]/2), *a)
def cyl(r, h, p, *a, **k): return lib.cyl(r, h, (p[0], p[1], p[2]-h/2), *a, **k)      # letak = titik tengah
PADAT = 1.0; RG = np.random.default_rng(5); HITAM, PUTIH = (.0125, .0105, .0100), (.95, .925, .88)

def ambil(o):
    """titik dan segitiga objek (setelah modifier) dalam ruang induknya"""
    bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); me.calc_loop_triangles(); v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); t = np.empty(len(me.loop_triangles)*3, int); me.loop_triangles.foreach_get('vertices', t); e.to_mesh_clear()
    v = v.reshape(-1, 3); M = np.array(o.matrix_basis); return v @ M[:3, :3].T+M[:3, 3], t.reshape(-1, 3)
def lebur(O, m, parent, voxel=.012, halus=12, hapus=True):
    """satukan bentuk dasar jadi satu badan mulus"""
    vs, fs, n = [], [], 0
    for o in O:
        v, t = ambil(o); vs += [tuple(p) for p in v]; fs += [tuple(int(i)+n for i in q) for q in t]; n += len(v)
        if hapus: bpy.data.objects.remove(o)
    o = mesh(vs, fs, m, parent, 180); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = halus; return o

def mbulu():
    m = mat('#010203', .5).copy(); t = m.node_tree; b = t.nodes['Principled BSDF'].inputs; a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'warna'; t.links.new(a.outputs['Color'], b['Base Color']); b['Roughness'].default_value = .52; b['Specular IOR Level'].default_value = .35; return m
def bulu(o, parent, n, panjang, sisir, warna, tebal=.0017, gumpal=.55, tegak=.35, k=6, topeng=None):
    """tanam n helai di permukaan o. panjang/sisir/warna: fungsi (titik, normal) -> larik"""
    v, t = ambil(o); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; N = np.cross(b-a, c-a); A = np.linalg.norm(N, axis=1); N /= np.maximum(A, 1e-12)[:, None]; n = int(n*PADAT); i = RG.choice(len(t), n, p=A/A.sum()); r = np.sqrt(RG.random(n)); q = RG.random(n)
    P = a[i]*(1-r)[:, None]+b[i]*(r*(1-q))[:, None]+c[i]*(r*q)[:, None]; N = N[i]; L = panjang(P, N)*RG.uniform(.72, 1.15, n); W = warna(P, N)
    if topeng is not None:                                                              # bulu tertindih dasi / tali
        for s in range(0, n, 40000): d = np.linalg.norm(P[s:s+40000, None]-topeng[None, :, :3], axis=2)-topeng[None, :, 3]; L[s:s+40000] *= np.clip(d.min(1)/.03, 0, 1)*.85+.15
    D = sisir(P, N); D -= N*(D*N).sum(1)[:, None]*.9; f = np.stack([np.sin(P@np.array(w)+h) for w, h in (((31, 17, 9), 1), ((-13, 29, 21), 2), ((19, -23, 27), 3))], 1); D = D/np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]+N*tegak+f*.22+RG.normal(0, .10, (n, 3)); D /= np.linalg.norm(D, axis=1)[:, None]
    u = np.linspace(0, 1, k)[None, :, None]; X = P[:, None]-N[:, None]*.002+(D*L[:, None])[:, None]*u+np.array([0, 0, -1])*(L[:, None, None]*.28*u*u)
    if gumpal:
        from mathutils import kdtree; K = max(8, n//26); T = kdtree.KDTree(K); [T.insert(P[j], j) for j in range(K)]; T.balance(); g = np.array([T.find(p)[1] for p in P]); X += (X[g]-X)*(gumpal*u**1.6)*RG.uniform(.4, 1, (n, 1, 1))
    cu = bpy.data.hair_curves.new('bulu'); cu.add_curves([k]*n); cu.position_data.foreach_set('vector', X.astype(np.float32).ravel()); R = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); R.data.foreach_set('value', (tebal*RG.uniform(.7, 1.2, (n, 1))*(1-.85*np.linspace(0, 1, k)[None]**2)).astype(np.float32).ravel())
    C = cu.attributes.new('warna', 'FLOAT_COLOR', 'CURVE'); W = W*RG.uniform(.86, 1.05, (n, 1)); C.data.foreach_set('color', np.concatenate([W, np.ones((n, 1))], 1).astype(np.float32).ravel()); cu.materials.append(mbulu()); h = bpy.data.objects.new('bulu', cu); bpy.context.scene.collection.objects.link(h); h.parent = parent; return h
def tetap(c): return lambda P, N: np.tile(np.array(c, float), (len(P), 1))
def sepanjang(T):
    """arah bulu mengikuti ruas badan terdekat. T: (a, b, jari)"""
    Q, Dr, J = [], [], []
    for a, b, r in T: a, b = np.array(a, float), np.array(b, float); [(Q.append(a+(b-a)*(i+.5)/8), Dr.append((b-a)/np.linalg.norm(b-a)), J.append(r)) for i in range(8)]
    Q, Dr, J = map(np.array, (Q, Dr, J))
    def f(P, N): d = np.concatenate([np.linalg.norm(P[s:s+40000, None]-Q[None], axis=2)-J for s in range(0, len(P), 40000)]); w = np.exp(-(d-d.min(1)[:, None])/.055); return w@Dr
    return f

def kuku(p, arah, m, parent, s=1, putar=0):
    """kuku belah; ujung menunjuk ke `arah`"""
    E = empty(p, parent=parent); E.rotation_mode = 'QUATERNION'; E.rotation_quaternion = Vector(arah).to_track_quat('-Z', 'Y') @ Euler((0, 0, putar)).to_quaternion(); E.scale = (s,)*3
    for d in (1, -1): o = hull([(d*.036+a*x, y, z) for a in (1, -1) for x, y, z in ((.031, -.092, -.105), (.031, .052, -.105), (.033, -.085, -.080), (.026, -.030, .030), (.026, .046, .030))], m, E, .016)
    return E

POSE = dict(     # lengan: (siku, pergelangan, arah kuku) untuk sisi kiri layar (-1) dan kanan (+1)
    berdiri={-1: ((-.375, .02, .90), (-.385, -.06, .72), (-.05, -.15, -1)), 1: ((.375, .02, .90), (.385, -.06, .72), (.05, -.15, -1))},
    duduk={-1: ((-.390, .02, .87), (-.395, -.25, .835), (0, -1, -.25)), 1: ((.390, .02, .87), (.395, -.25, .835), (0, -1, -.25))},
    gebrak={-1: ((-.400, -.24, 1.05), (-.27, -.60, .885), (.03, -.10, -1)), 1: ((.41, -.16, .98), (.31, -.52, .885), (-.05, -.15, -1))},
    cap={-1: ((-.385, -.26, 1.03), (-.21, -.60, 1.010), (.0, -.03, -1)), 1: ((.41, -.16, .98), (.31, -.52, .885), (-.05, -.15, -1))})

class Jenderal:
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, pose='berdiri', buka=0, kepala=(0, 0, 0), lirik=0, marah=0):
        s.G = empty(loc, rot, skala); A = s.badan = empty((0, 0, .13 if pose == 'duduk' else 0), parent=s.G); X = mat('white'); mk = mat('#2B2422', .32, 0, .45); T = []
        bd = [ball(.345, (0, -.075, .735), X, None, 5, (1.04, .98, .92)), ball(.280, (0, .01, .575), X, None, 5, (1.10, 1, .85)), ball(.222, (0, 0, 1.00), X, None, 5, (1.08, .95, 1.1)), selang([(0, .01, 1.05), (0, .0, 1.20), (0, -.03, 1.34), (0, -.045, 1.46)], [.185, .158, .142, .13], X, None, 10)]
        inti = lebur(bd, X, None, .016, 10, False); v, t = ambil(inti); bpy.data.objects.remove(inti); s.bvh = bvhtree.BVHTree.FromPolygons([tuple(p) for p in v], [tuple(map(int, q)) for q in t]); O = list(bd); T += [((0, 0, 1.45), (0, 0, 1.15), .15), ((0, 0, 1.12), (0, -.02, .45), .27)]
        for sx in (1, -1):
            sk, pg, ar = POSE[pose][sx]; b = (sx*.205, -.005, 1.075); P = catmull([b, sk, pg], 8); n = len(P)-1; O += [ball(.112, b, X, None, 4), selang(P, [.098-.040*i/n for i in range(n+1)], X, None, 10), ball(.060, pg, X, None, 3)]; T += [(b, sk, .10), (sk, pg, .07)]; kuku(Vector(pg)+Vector(ar).normalized()*.055, ar, mk, A, .92)
            if pose == 'duduk': Q = [(sx*.150, -.06, .555), (sx*.205, -.36, .555), (sx*.205, -.425, .37), (sx*.205, -.430, .200)]
            else: Q = [(sx*.140, .0, .56), (sx*.158, -.045, .37), (sx*.158, .030, .235), (sx*.158, .005, .120)]
            P = catmull(Q, 8); n = len(P)-1; O += [selang(P, [.150*(1-i/n)**1.25+.062 for i in range(n+1)], X, None, 10)]; T += [(Q[i], Q[i+1], .13-.03*i) for i in range(3)]; kuku(Vector(Q[-1])+Vector((0, -.015, -.012)), (0, -.0001, -1), mk, A, 1.05)
        kl = mat('#EFE8DA', .9).copy(); nt = kl.node_tree; g, sp, rp = (nt.nodes.new(q) for q in ('ShaderNodeTexCoord', 'ShaderNodeSeparateXYZ', 'ShaderNodeValToRGB')); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = 1.30; mr.inputs[2].default_value = 1.33; nt.links.new(g.outputs['Object'], sp.inputs[0]); nt.links.new(sp.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], rp.inputs[0]); rp.color_ramp.elements[0].color = (.86, .82, .76, 1); rp.color_ramp.elements[1].color = (.014, .012, .011, 1); nt.links.new(rp.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
        kulit = lebur(O, kl, A, .012, 10); s.topeng = []; s.dasi(A); s.kartu(A)
        def pj(P, N): z = P[:, 2]; dada = np.exp(-((z-1.12)/.13)**2)*(P[:, 1] < 0)*np.exp(-(P[:, 0]/.2)**2); tb = np.exp(-(P[:, 0]/.34)**4)*(z > .45); return .030+.020*tb+.034*dada+.012*(N[:, 2] < -.3)
        def wr(P, N): z = P[:, 2]+.022*np.sin(P[:, 0]*37+1)+.018*np.sin(P[:, 1]*41)+RG.normal(0, .010, len(P)); return np.where((z > 1.315)[:, None], np.array(HITAM), np.array(PUTIH))
        bulu(kulit, A, 190000, pj, sepanjang(T), wr, topeng=np.array(s.topeng))
        ek = lebur([selang(catmull([(0, .245, .74), (0, .335, .83), (0, .360, .96)], 6), [.060, .058, .055, .052, .05, .047, .044, .040, .036, .032, .026, .018, .012][:13], X, None, 8)], kl, A, .010, 4); bulu(ek, A, 9000, lambda P, N: np.full(len(P), .075), tetap((0, .12, 1)), tetap(PUTIH), gumpal=.6, tegak=.22)      # ekor
        s.kepala(A, buka, kepala, lirik, marah)
    def muka(s, x, z, o=0): h = s.bvh.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0))); return h[0]+Vector((0, -o, 0))
    def dasi(s, A):
        """kerah pita merah, simpul, dasi pendek"""
        m = kain('#C4121F', .5, 300, .15); m2 = kain('#A50D19', .5, 300, .15); pt = [Vector((.192*S(a), -.012-.186*Co(a), 1.196-.030*Co(a))) for a in (2*pi*i/48 for i in range(48))]
        vs = [p+Vector((S(2*pi*i/48)*o, -Co(2*pi*i/48)*o, h)) for i, p in enumerate(pt) for o, h in ((0, -.024), (.010, -.020), (.012, 0), (.010, .020), (0, .024))]; mesh(vs, [(5*i+j, 5*((i+1) % 48)+j, 5*((i+1) % 48)+j+1, 5*i+j+1) for i in range(48) for j in range(4)], m2, A, 180); s.topeng += [(*p, .025) for p in pt]
        def y(z): return min(s.muka(x, z).y for x in (-.05, 0, .05))-.017
        lb = [(1.135, .030), (1.09, .040), (1.03, .050), (.97, .059), (.925, .064), (.868, 0)]; V, F = [], []
        for z, w in lb:
            for u in (-1, -.5, 0, .5, 1): V.append((u*w, y(z)-.013*(1-u*u), z))
        F = [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(5) for j in range(4)]; o = mesh(V, F, m, A, 180); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2; o.modifiers.new('t', 'SOLIDIFY').thickness = -.010
        for z, w in lb: s.topeng += [(x, y(z)+.02, z, .030) for x in (-w*.7, 0, w*.7)]
        yy = y(1.15)-.012; hull([(sx*x, yy+dy, z) for sx in (1, -1) for x, z in ((.044, 1.196), (.027, 1.128)) for dy in (-.022, .030)], m, A, .010)
    def kartu(s, A):
        """tali hitam dan kartu kosong"""
        m = kain('#23272F', .6, 300, .2); X = 0.0
        for sx in (1, -1):
            P = [Vector((sx*.170, .06, 1.225)), Vector((sx*.182, -.04, 1.200))]+[(lambda u: s.muka(sx*(.165*(1-u)+.012*u), 1.16*(1-u)+.815*u, .030))(i/12) for i in range(13)]; P = catmull(P, 3); W = [Vector((.5, 0, .22*sx)).normalized() if i > 4 else Vector((.3, -.6, 0)).normalized() for i in range(len(P))]
            o = mesh([p+w*d*.0125 for p, w in zip(P, W) for d in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)], m, A, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .005; s.topeng += [(p.x, p.y+.02, p.z, .018) for p in P]
        p = s.muka(0, .80, .030); q = s.muka(0, .62, .030); E = empty((0, s.muka(0, .71, .018).y-.004, .795), parent=A); E.rotation_euler[0] = 0; lg = mat('#C9CDD2', .25, .9)
        box((.030, .010, .026), (0, 0, .018), lg, E, .004); tube([(.012*Co(a), -.002, .012*S(a)-.002) for a in (2*pi*i/14 for i in range(14))], .0028, lg, E, True); box((.150, .010, .195), (0, 0, -.110), mat('#B9C2CB', .2, 0, .6), E, .012); box((.132, .006, .176), (0, -.0045, -.110), mat('#FBFBF9', .45), E, .008); box((.036, .014, .007), (0, 0, -.018), mat('#5B636C', .5), E, .003)
        s.topeng += [(x, q.y+.03, z, .045) for x in (-.05, 0, .05) for z in (.77, .71, .66)]
    def kepala(s, A, buka, put, lirik, marah):
        X = mat('white'); H = s.kpl = empty((0, -.055, 1.445), 0, 1.50, A); H.rotation_euler = [math.radians(a) for a in put]; hm = mat('#15110F', .8); gr = mat('#2A2523', .42, 0, .35)
        O = [ball(.150, (0, .0, .070), X, None, 5, (.96, 1.0, 1.08)), selang([(0, -.02, .075), (0, -.09, .062), (0, -.16, .028), (0, -.215, -.012), (0, -.248, -.034)], [.128, .104, .083, .080, .078], X, None, 12), ball(.080, (0, -.255, -.036), X, None, 4, (1.10, .72, .90))]
        for sx in (1, -1): O += [ball(.058, (sx*.082, -.082, .150), X, None, 4, (.95, .95, .80)), ball(.078, (sx*.070, -.04, -.015), X, None, 4)]
        kp = lebur(O, hm, H, .0085, 9); J = empty((0, -.03, -.050), parent=H); J.rotation_euler[0] = math.radians(31*buka); rh = lebur([selang([(0, 0, -.005), (0, -.09, -.030), (0, -.165, -.042), (0, -.215, -.040)], [.074, .066, .058, .046], X, None, 10)], hm, J, .008, 7)
        muk = lambda P, N: np.where(P[:, 1] < -.225, .004, np.where(P[:, 1] < -.13, .009, .0135)); arah = lambda P, N: np.stack([P[:, 0]*2, np.full(len(P), .9), -.25-(P[:, 1] > 0)*.8], 1)
        def wm(P, N): u = np.clip((-.17-P[:, 1])/.09, 0, 1)[:, None]; return np.array(HITAM)*(1-u)+np.array((.050, .043, .040))*u
        bulu(kp, H, 60000, muk, arah, wm, .0011, .30, .28, 4); bulu(rh, J, 14000, lambda P, N: np.full(len(P), .008), tetap((0, .8, -.5)), lambda P, N: wm(P+np.array([0, -.03, 0]), N), .0011, .3, .28, 4)
        # mulut
        if buka:
            lebur([selang([(0, -.03, .022), (0, -.10, .012), (0, -.170, .004), (0, -.205, 0)], [.050, .050, .045, .034], X, None, 8)], mat('#6E1622', .45), J, .007, 4); selang(catmull([(0, -.05, .050), (0, -.12, .054), (0, -.185, .050), (0, -.212, .040)], 5), [.034]*10+[.032, .029, .025, .020, .014, .008], mat('#E26B78', .3, 0, .35), J, 8)
            for i in range(6): x = -.0325+.013*i; box((.0118, .010, .026), (x, -.238+7*x*x, -.004), mat('#F3EBD9', .3, 0, .4), J, .003)
            selang(catmull([(-.070, -.215, -.082), (-.045, -.275, -.090), (0, -.298, -.088), (.045, -.275, -.090), (.070, -.215, -.082)], 6), [.0062]*25, mat('#8C2B38', .45), H, 6)
        else:
            P = catmull([(-.090, -.165, -.030), (-.092, -.205, -.054), (-.075, -.262, -.075), (-.030, -.302, -.078), (0, -.306, -.073), (.030, -.302, -.076), (.075, -.262, -.068), (.093, -.205, -.034), (.092, -.170, -.004)], 5); selang(P, [.0046*min(1, .3+i/4, .3+(len(P)-1-i)/4) for i in range(len(P))], mat('#8D6A62', .5), H, 5)      # senyum miring meremehkan
        hd = lebur([ball(.033, (sx*.026, -.300, -.010), X, None, 3, (1.1, .5, .70)) for sx in (1, -1)]+[ball(.024, (0, -.310, -.028), X, None, 3, (.9, .5, 1.2))], gr, H, .005, 5)
        for sx in (1, -1): ball(.0125, (sx*.034, -.3175, -.007), mat('#050404', .7), H, 3, (1.3, .42, .60))
        # jenggot, jambul
        r = random.Random(7); a = lebur([ball(.040, (0, -.150, -.090), X, None, 3, (1, 1.1, .5))], hm, J, .007, 2); bulu(a, J, 3800, lambda P, N: .085*np.exp(-(P[:, 0]/.030)**2)+.012, tetap((0, -.30, -1)), tetap(HITAM), .0015, .75, .10)
        b = lebur([ball(.050, (0, -.045, .212), X, None, 3, (1.1, 1, .5))], hm, H, .008, 2); bulu(b, H, 3200, lambda P, N: np.full(len(P), .060), tetap((.35, -.8, .25)), tetap(HITAM), .0014, .75, .55)
        for sx in (1, -1): s.mata(H, sx, lirik, marah); s.telinga(H, sx, hm); s.tanduk(H, sx)
        s.kacamata(H)
    def mata(s, H, sx, lirik, marah):
        """mata madu setengah merem, pupil mendatar"""
        E = empty((sx*.079, -.112, .143), parent=H); E.rotation_euler = Euler((math.radians(4), 0, math.radians(sx*20))); r = .046; ball(r, (0, 0, 0), mat('#FBF3E2', .12, 0, .8), E, 4); la = -sx*.14+lirik*.25; d = lambda x, z, q: Vector((x, -math.sqrt(max(0, 1-x*x-z*z)), z))*q
        def cakram(cx, cz, rx, rz, m, o, p=2, n=36): c = d(cx, cz, r+o); mesh([c]+[d(cx+f*rx*math.copysign(abs(Co(t))**(2/p), Co(t)), cz+f*rz*math.copysign(abs(S(t))**(2/p), S(t)), r+o) for f in (.5, 1) for t in (2*pi*i/n for i in range(n))], [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+i, 1+n+i, 1+n+(i+1) % n, 1+(i+1) % n) for i in range(n)], m, E, 180)
        cakram(la, -.12, .56, .56, mat('#4A2A12', .3), .0006); cakram(la, -.12, .50, .50, mat('#E3A02E', .2, 0, .7), .0012); cakram(la, -.12, .34, .15, mat('#0C0807', .15, 0, .8), .0022, 4); cakram(la+.17, .05, .085, .085, mat('white', .2, emit=1), .0030)
        L = empty(parent=E); L.rotation_euler[1] = math.radians(-sx*(2+16*marah)); e0 = .17+.12*marah; hk = mat('#3B322F', .6)
        def kelopak(e0, e1, q, n=24, k=9): o = mesh([Vector((S(a)*Co(e), -Co(a)*Co(e), S(e)))*q for e in (e0+(e1-e0)*j/k for j in range(k+1)) for a in (-1.8+3.6*i/n for i in range(n+1))], [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], hk, L, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .005
        kelopak(e0, 1.5, r*1.10); kelopak(-1.5, -.62, r*1.08)
        for e, w, m in ((e0, .0042, mat('#080606', .5)), (e0+.38, .0022, mat('#1B1513', .7))): selang([Vector((S(a)*Co(e), -Co(a)*Co(e), S(e)))*r*1.13 for a in (-1.5+3*i/18 for i in range(19))], [w]*19, m, L, 4)
        P = [Vector((sx*x, y, z)) for x, y, z in ((.026, -.143, .188-.014*marah), (.075, -.140, .200), (.118, -.106, .196+.016*marah))]; selang(catmull(P, 6), [.004, .007, .009, .010, .011, .011, .0115, .011, .010, .009, .007, .005, .003], mat('#0A0807', .7), H, 6)
    def telinga(s, H, sx, hm):
        """telinga Etawa: lebar, melipat, menjuntai panjang"""
        E = empty((sx*.118, .030, .115), parent=H); C_ = catmull([(0, 0, 0), (sx*.060, .004, .016), (sx*.112, -.002, -.040), (sx*.130, -.012, -.160), (sx*.130, -.024, -.290), (sx*.118, -.040, -.385)], 5); K = len(C_)-1; n = 8; G = []
        for m, o, w0 in ((hm, 0, 1), (mat('#6B4A44', .6), .011, .62)):
            vs = []
            for i, c in enumerate(C_):
                u = i/K; T = (C_[min(K, i+1)]-C_[max(0, i-1)]).normalized(); w = w0*(.026+.054*S(pi*min(1, u*.78+.12))**.8)*(1-max(0, u-.86)*4.2); n0 = Vector((-sx*T.z*-1, -.55, 0)); b = Vector((sx*.80, 1, 0)); b = (b-T*b.dot(T)).normalized(); nn = T.cross(b).normalized(); nn = nn if nn.x*sx > 0 else -nn
                for j in range(n+1): q = -1+2*j/n; vs.append(c+b*w*q-nn*(.030*q*q+o*(1-.0*u)))
            t = mesh(vs, [(i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j) for i in range(8 if o else 0, K) for j in range(n)], m, E, 180)
            if not o: q = t.modifiers.new('t', 'SOLIDIFY'); q.thickness = .014; q.offset = 0; bulu(t, E, 26000, lambda P, N: .015+.012*np.clip(-P[:, 2]/.38, 0, 1), sepanjang([(C_[i], C_[i+5], .05) for i in range(0, K-4, 5)]), tetap(HITAM), .0012, .45, .22, 5)
    def tanduk(s, H, sx):
        """tanduk kecil melengkung dengan ruas"""
        P = catmull([(sx*.052, .012, .195), (sx*.060, .012, .240), (sx*.074, .036, .280), (sx*.092, .074, .296), (sx*.106, .108, .283)], 16); n = len(P)-1; selang(P, [(.028*(1-i/n)**.7+.0025)*(1+.11*max(0, 1-1.15*i/n)*S(i*1.5)) for i in range(n+1)], mat('#7A6858', .42, 0, .3), H, 9)
    def kacamata(s, H):
        """kacamata hitam persegi, melorot di hidung"""
        E = empty((0, -.203, .052), parent=H); E.rotation_euler[0] = math.radians(-9); bk = mat('#060606', .12, 0, .9); ln = mat('#07080A', .10)
        for sx in (1, -1):
            Q = [(x, z) for x, z in ((.024, .036), (.150, .040), (.144, -.036), (.036, -.036))]; P = []
            for i in range(4):                                                             # sudut membulat
                a, b, c = (Vector((*Q[(i+j) % 4], 0)) for j in (-1, 0, 1)); p, q = b+(a-b).normalized()*.014, b+(c-b).normalized()*.014; P += [p*(1-u)**2+b*2*u*(1-u)+q*u*u for u in (0, .25, .5, .75, 1)]
            f = lambda p: Vector((sx*p.x, .32*max(0, p.x-.04)**1.5, p.y)); R = [f(p) for p in P]; tube(R, .0068, bk, E, True); c = f(sum(P, Vector())/len(P)); n = len(R); mesh([c+Vector((0, -.004, 0))]+R, [(0, 1+i, 1+(i+1) % n) for i in range(n)], ln, E, 180); mesh([c+Vector((0, .004, 0))]+R, [(0, 1+(i+1) % n, 1+i) for i in range(n)], ln, E, 180)
            selang(catmull([(sx*.150, .012, .032), (sx*.168, .060, .036), (sx*.166, .15, .046), (sx*.150, .225, .050)], 6), [.0062]*19, bk, E, 6); box((.012, .003, .005), (sx*.139, .006, .033), mat('#D9DCE0', .2, 1), E, .001)
        selang(catmull([(-.030, 0, .024), (0, -.006, .034), (.030, 0, .024)], 6), [.0068]*13, bk, E, 6)

# ---------------------------------------------------------------- perabot
def kursi(z=.555):
    """kursi kantor hitam; z = tinggi dudukan"""
    k = kain('#17181B', .55, 260, .2); p = mat('#101113', .4, 0, .3); c = mat('#B9BEC4', .22, .95); E = empty((0, 0, 0)); box((.66, .60, .11), (0, -.10, z-.055), k, E, .05); box((.60, .54, .03), (0, -.08, z-.125), p, E, .012)
    P = empty((0, .345, z+.10), parent=E); P.rotation_euler[0] = math.radians(-7); box((.62, .11, .98), (0, .02, .48), k, P, .052); [box((.56, .012, .006), (0, -.038, h), p, P, .002) for h in (.30, .58)]; box((.42, .10, .20), (0, -.005, .90), k, P, .045); box((.09, .03, .30), (0, .07, -.04), p, P, .01)
    for sx in (1, -1): tube(catmull([(sx*.30, .05, z-.10), (sx*.40, .04, z-.03), (sx*.425, .02, z+.18), (sx*.425, -.03, z+.285)], 6), .017, c, E); box((.085, .40, .040), (sx*.405, -.12, z+.300), p, E, .018)
    cyl(.030, z-.26, (0, 0, .19+(z-.26)/2-.05), c, E, 0, n=24); cyl(.055, .10, (0, 0, .16), p, E, .01, n=24)
    for i in range(5):
        a = 2*pi*i/5+.3; x, y = S(a), -Co(a); selang([(x*.03, y*.03, .150), (x*.20, y*.20, .118), (x*.37, y*.37, .088)], [.032, .026, .018], c, E, 6)
        for d in (1, -1): q = Vector((x*.37+Co(a)*d*.016, y*.37+S(a)*d*.016, .037)); v = Vector((Co(a), S(a), 0))*.009; selang([q-v, q+v], [.036, .036], p, E, 10)
MJ = .74
def meja(y=-.78, h=MJ, w=1.40):
    ky = mat('#B98556', .45, 0, .25); g = mat('#2B2E33', .4, .3); box((w, .60, .055), (0, y, h-.0275), ky, None, .014); [box((.05, .52, h-.055), (sx*(w/2-.07), y, (h-.055)/2), g, None, .008) for sx in (1, -1)]; box((w-.16, .025, .34), (0, y+.12, h-.25), g, None, .006)
def kertas(p, rz=0, cap=True, s=1, rx=0):
    E = empty(p, rz, s); E.rotation_euler[0] = math.radians(rx); box((.27, .37, .004), (0, 0, .002), mat('#FCFCFA', .7), E, .001); g = mat('#B7BDC6', .7); [box((.20 if i % 4 != 3 else .12, .0075, .001), (0 if i % 4 != 3 else -.04, .145-.022*i, .0045), g, E, 0) for i in range(8)]
    if cap: jejak(E, (.055, -.105, .0052))
def jejak(E, p, s=1):
    """cap jejak kuku merah"""
    m = mat('#D01727', .6); ring = [(.052*s*Co(a)+p[0], .052*s*S(a)+p[1], p[2]) for a in (2*pi*i/40 for i in range(40))]; tube(ring, .0028, m, E, True)
    for sx in (1, -1): mesh([(p[0]+sx*x*s, p[1]+y*s, p[2]+.0006) for x, y in ((.004, -.026), (.018, -.028), (.026, -.012), (.022, .012), (.010, .032), (.005, .016))], [tuple(range(6))[::sx]], m, E)
def cangkir(p, rot=(0, 0, 0)):
    E = empty(p); E.rotation_euler = [math.radians(a) for a in rot]; m = mat('#F4F4F1', .2, 0, .6); cyl(.045, .095, (0, 0, .0475), m, E, .006, n=32); cyl(.039, .004, (0, 0, .0955), mat('#3A2114', .2, 0, .5), E, 0, n=32); tube([(.045+.030*S(a), 0, .048+.026*Co(a)) for a in (pi*i/10 for i in range(11))], .0065, m, E)

def studio(w, h, spp, path, tgt, tinggi, az=0, el=5):
    """cahaya lembut, latar transparan dengan bayangan (nanti ditaruh di putih polos)"""
    s = bpy.context.scene; wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; b = wd.node_tree.nodes['Background'].inputs; b[0].default_value = (1, 1, 1, 1); b[1].default_value = .62
    for p, u, e, c in (((-2.6, -3.6, 3.6), 2.6, 150, '#FFF4E6'), ((3.2, -2.6, 2.2), 2.6, 70, '#EAF1FF'), ((-1.7, 2.8, 3.2), 1.6, 100, 'white'), ((2.2, 2.5, 2.9), 1.6, 105, 'white')): lampu_area(p, u, e, c, (0, 0, 1.0))
    f = mesh([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mat('white', .9)); f.is_shadow_catcher = True; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; s.cycles_curves.shape = 'RIBBONS'
    d = 12; camera(tgt, d, az, el, 36*d/tinggi); s.cycles.adaptive_threshold = .03; render(path, w, h, spp)

if __name__ == '__main__':
    from ruang import lampu_area; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 48; PADAT = float(A[4]) if len(A) > 4 else 1; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); T, H, az, el = (0, 0, .97), 2.28, 0, 5
        if n in ('depan', 'samping', 'belakang'): Jenderal(rot=dict(depan=0, samping=90, belakang=180)[n])
        elif n == 'duduk': kursi(); Jenderal(pose='duduk', kepala=(-5, 0, 5), lirik=.3); az = -24; T = (0, -.03, 1.04); H = 2.42
        elif n == 'gebrak':
            meja(); Jenderal(pose='gebrak', buka=1, kepala=(-6, 4, 6), marah=1); az = 24; el = 15; T = (0, -.35, .96); H = 2.62; cangkir((.50, -.84, MJ+.05), (14, 14, 20)); kertas((.10, -.86, MJ+.055), 14, False, .8, 8); o = cyl(.008, .20, (-.02, -1.0, MJ+.15), mat('#1F4FA8', .3), None, .002, n=12); o.rotation_euler = (.5, 1.2, .4)
            for i in range(7): a = pi*(1.0+.165*i); p = Vector((-.27, -.62, MJ+.008)); d = Vector((Co(a), S(a)*.9, .10)); selang([p+d*.150, p+d*.235], [.009, .002], mat('#F2A91B', .5), None, 5)
        else:
            meja(); Jenderal(pose='cap', kepala=(13, 0, -6)); az = 20; el = 17; T = (0, -.35, .96); H = 2.62; kertas((-.20, -.76, MJ), 0, False, 1.15); E = empty((-.21, -.615, MJ+.005)); cyl(.050, .030, (0, 0, .015), mat('#8E1420', .5), E, .005, n=32); cyl(.052, .020, (0, 0, .038), mat('#5A3018', .4, 0, .4), E, .005, n=32); selang([(0, 0, .04), (0, 0, .07), (0, 0, .105), (0, 0, .125)], [.026, .017, .021, .024], mat('#9A5A2C', .35, 0, .5), E, 10)
            jejak(empty((-.13, -.87, MJ+.007)), (0, 0, 0), 1.1); box((.17, .12, .022), (.20, -.80, MJ+.011), mat('#22252A', .4), None, .006); box((.145, .095, .006), (.20, -.80, MJ+.023), mat('#C01523', .8), None, .002); [kertas((.50, -.82, MJ+.0045*i), -6+5*(i % 3), i == 7) for i in range(8)]
        studio(round(1080*k), round(1280*k), spp, os.path.abspath(f'{A[0]}/{n}.png'), T, H, az, el)
