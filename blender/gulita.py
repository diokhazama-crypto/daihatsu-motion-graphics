"""Maharaja Gulita: penguasa sombong dari dunia ciptaannya sendiri (tokoh orisinal seri ini).
  from gulita import Gulita;  M = Gulita(loc, rot, skala);  M.pose(mulut='angkuh', sihir=1, kibar=.6, ...)
Memakai kerangka Tokoh; bagian Dio diganti sementara selama dibangun, jadi Dio tidak berubah.
mulut: 'angkuh' (bawaan), 'murka', 'terpesona', 'tawa'. mata: 'buka', 'lebar', 'sipit'.
python gulita.py <folder> <badan,samping,belakang,angkuh,murka,terpesona,tawa,tinggi> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
from mathutils import noise
TINGGI = 1.24
MARUN, HITAM, EMAS, BARA, UNGU = '#6E0F26', '#17101C', '#E2A93B', '#FF7A1E', '#8C4BE0'
GUL = dict(kulit='#6A52A3', baju='#2A1330', celana='#17101C', sol='#0C0E13', sepatu='#15171C', rambut='#17101C', lengan='panjang', nama='GULITA', uj=.97, lis='#2A1330', jahit='#17101C', manset='#2A1330')
BADAN_ = [(.60, .172, .128), (.70, .170, .126), (.85, .200, .146), (1.0, .248, .170), (1.09, .250, .165), (1.16, .180, .130), (1.215, .098, .094)]
g1_ = lambda x, w: math.exp(-(x/w)**2)
emas = lambda: mat(EMAS, .24, .9)
bara = lambda k=5: mat(BARA, .5, emit=k)

def lava(skala=5, lebar=.05, col='#1B1520', kuat=7, api='#FF6A14'):
    """batu gelap dengan retakan menyala"""
    k = ('lava', skala, lebar, col, kuat)
    import lib
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; N = t.nodes; b = N['Principled BSDF'].inputs; b['Base Color'].default_value = (*lin(col), 1); b['Roughness'].default_value = .5
    g = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); v = N.new('ShaderNodeTexVoronoi'); r = N.new('ShaderNodeMapRange'); n2 = N.new('ShaderNodeTexNoise'); mu = N.new('ShaderNodeMath'); ad = N.new('ShaderNodeVectorMath'); bp = N.new('ShaderNodeBump'); r2 = N.new('ShaderNodeMapRange')
    n.inputs['Scale'].default_value = skala*1.4; v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = skala; sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; sc.inputs['Scale'].default_value = .9/skala; L = t.links.new
    L(g.outputs['Object'], n.inputs['Vector']); L(n.outputs[1], sc.inputs[0]); L(g.outputs['Object'], ad.inputs[0]); L(sc.outputs[0], ad.inputs[1]); L(ad.outputs[0], v.inputs['Vector']); L(v.outputs[0], r.inputs[0])
    for i, q in ((1, 0), (2, lebar), (3, 1), (4, 0)): r.inputs[i].default_value = q
    n2.inputs['Scale'].default_value = skala*.55; L(g.outputs['Object'], n2.inputs['Vector']); L(n2.outputs[0], r2.inputs[0])
    for i, q in ((1, .42), (2, .62), (3, 0), (4, kuat)): r2.inputs[i].default_value = q
    mu.operation = 'MULTIPLY'; L(r.outputs[0], mu.inputs[0]); L(r2.outputs[0], mu.inputs[1]); L(mu.outputs[0], b['Emission Strength']); b['Emission Color'].default_value = (*lin(api), 1); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .03; L(v.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b['Normal']); lib._m[k] = m; return m

def kabut(col, kuat=1, skala=3, isi=.6, seed=0):
    """asap datar: noise dikali pudar melingkar (bidang satuan -1..1 di XZ)"""
    m = bpy.data.materials.new('kabut'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); L = t.links.new; g = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); mp = N.new('ShaderNodeMapping'); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; r = N.new('ShaderNodeMapRange'); r2 = N.new('ShaderNodeMapRange'); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; e = N.new('ShaderNodeEmission'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial')
    mp.inputs['Location'].default_value = (seed*3.1, seed*1.7, 0); n.inputs['Scale'].default_value = skala; n.inputs['Detail'].default_value = 5; n.inputs['Distortion'].default_value = 1.4; L(g.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); L(g.outputs['Object'], ln.inputs[0]); L(ln.outputs['Value'], r.inputs[0]); L(n.outputs[0], r2.inputs[0]); r.interpolation_type = 'SMOOTHSTEP'
    for i, q in ((1, .15), (2, 1), (3, isi), (4, 0)): r.inputs[i].default_value = q
    for i, q in ((1, .36 if skala else 0), (2, .68 if skala else .01), (3, 0), (4, 1)): r2.inputs[i].default_value = q
    L(r.outputs[0], mu.inputs[0]); L(r2.outputs[0], mu.inputs[1]); e.inputs[0].default_value = (*lin(col), 1); e.inputs[1].default_value = kuat; L(mu.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return m
def asap(loc, w, h, col, parent=None, kuat=1, skala=3, isi=.6, seed=0):
    o = mesh([(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], kabut(col, kuat, skala, isi, seed), parent); o.location = loc; o.scale = (w, 1, h); o.visible_shadow = False; o.visible_diffuse = False; return o

def kristal(loc, r, h, m, parent=None, rot=(0, 0, 0), n=6, seed=0):
    """batang kristal runcing dua ujung"""
    R = random.Random(seed); P = [(0, 0, 0), (0, 0, h)]
    for i in range(n): a = 2*pi*i/n+R.uniform(-.15, .15); q = r*R.uniform(.82, 1.1); P += [(q*Co(a), q*S(a), h*R.uniform(.20, .28)), (q*.86*Co(a), q*.86*S(a), h*R.uniform(.62, .74))]
    o = hull(P, m, parent, 0, 1); o.location = loc; o.rotation_euler = [math.radians(x) for x in rot]; return o

def ukel(s0, arah, w, n=40, putar=1.35):
    """garis sulur (2D): batang lengkung berujung ikal"""
    P = []
    for i in range(n+1): u = i/n; r = w*(1-.80*u); a = arah*(2*pi*putar*u); P.append((s0[0]+arah*(w-r*Co(a)), s0[1]+r*S(a)*arah))
    return P

# -------------------------------------------------------------------- kepala
def kepala_(az, el, o=0):
    """tirus panjang: tulang pipi tinggi, dagu lancip, hidung bengkok"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.3; A = (az+180) % 360-180; B = abs(A)
    lebar = .86-.36*ss(-.18, -.95, z)+.02*g1_(z-.45, .3); dl = .93-.10*ss(-.3, -.95, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/dl)**p+(abs(z)/1.24)**p)**(1/p)
    r += .16*g1_(A, 24)*g1_(el+58, 13)                                                    # dagu maju
    if B < 70:
        r += .045*g1_(B-42, 13)*g1_(el+7, 8)-.045*g1_(B-36, 15)*g1_(el+30, 11)                # tulang pipi, pipi cekung
        r += .030*g1_(B-19, 13)*g1_(el-14, 5)-.030*g1_(B-19, 9)*g1_(el-3, 6)                     # tulang alis, rongga mata
        r += .200*g1_(A, 4.4)*g1_(el+9, 5.0)+.135*g1_(A, 3.6)*g1_(el-1.5, 6.5)+.055*g1_(B-6.2, 2.6)*g1_(el+11, 3.2)
    return Vector((x, y, z))*(.43*r+o)

def kepala_gul(s):
    H, k = s.kpl, s.k; tua = mat('#43306F', .7)
    for sg in (1, -1):                                                               # telinga runcing
        P = [kepala_(sg*84, -13, .0), kepala_(sg*88, 7, .0), kepala_(sg*98, 4, .0), kepala_(sg*96, -10, .0)]; T = kepala_(sg*97, 25, .20); hull(P+[p.lerp(T, .5)+Vector((sg*.030, -.005, 0)) for p in P[:3]]+[T], k, H, .012, 180)
        Q = [kepala_(sg*86, -8, .035), kepala_(sg*88, 4, .055)]; selang(catmull(Q+[Q[1].lerp(T, .75)], 6), [.012*(1-.8*i/12) for i in range(13)], tua, H, 3)
        tempel(oval(1.4, .8, 14), sg*3.4, -13.6, mat('#2A1B4A', .8), H, .002, .0005, 2)
        selang([kepala_(sg*92, -14, .03)-Vector((0, 0, .035*S(pi*i/8)+.0)) + Vector((sg*.012*i/8, 0, -.05*i/8)) for i in range(9)], [.006]*9, emas(), H, 3); o = kristal(kepala_(sg*92, -14, .04)+Vector((0, 0, -.135)), .020, .09, mat(UNGU, .1, 0, 1, .8), H)
    L = lambda P, r=.006: garis(P, r, tua, H, -.001, .15)
    for sg in (1, -1): L([(sg*10, -9.5), (sg*15, -17), (sg*17, -27)], .0075); L([(sg*11.5, -6.8), (sg*20, -9.5), (sg*29, -5)], .006); L([(sg*2.4, 8), (sg*3.4, 13), (sg*3, 18)], .006); L([(sg*50, -4), (sg*42, -13), (sg*36, -26)], .006)
    # rambut hitam disisir ke belakang, garis depan lancip di tengah
    m = mat('#130D18', .34, 0, .25); T = [(0, 31), (5, 36), (14, 46), (26, 50), (38, 44), (50, 30), (60, 13), (68, -3), (76, -4), (86, 9), (98, 6), (110, -20), (130, -48), (180, -56)]; bt = lambda az: kurva(T, abs((az+180) % 360-180)); N, K = 420, 84; vs = []; rg = lambda x: 1-(1-abs(S(x)))**2.2
    tb = lambda az, el, u: .040+.022*g1_(el-60, 30)+.030*ss(100, 150, abs(az))*ss(20, -40, el)+ss(.02, .2, u)*.013*(rg(S(math.radians(az))*Co(math.radians(el))*20+.4*S(math.radians(el*3)))-1)
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = -180+360*i/N; e0 = bt(az); el = 90-(90-e0)*u; vs.append(kepala_(az, el, tb(az, el, u)*max(0, 1-u**9)**.55-.005*u**20))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    for sg in (1, -1):                                                              # sejumput rambut perak di pelipis
        for q in range(5): P = []; [P.append(kepala_(sg*(44+q*3.2+u*42), bt(44+q*3.2+u*42)+7+q*2.4+3*S(pi*u), .046)) for u in (i/14 for i in range(15))]; selang(P, [.0105*S(pi*(.06+.9*i/14))**.6 for i in range(15)], mat('#B9A9DD', .4, 0, .2), H, 3)
    mahkota(H)

def mahkota(H):
    """pecahan obsidian melayang mengelilingi kepala; inti menyala"""
    C = empty((0, .03, .535), parent=H); C.rotation_euler[0] = math.radians(-7); ob = mat('#0D0A13', .10, .1, 1); R = random.Random(7); C.name = 'mahkota'
    for q, r, h in ((.300, .010, 0), (.312, .006, .040)): tube([(q*1.0*Co(2*pi*i/24), q*1.04*S(2*pi*i/24), h) for i in range(24)], r, emas(), C, True)
    for i in range(9):
        a = 2*pi*i/9-pi/2; d = abs(((a+pi/2+pi) % (2*pi))-pi)/pi; h = .46-.22*d+(.0 if i % 2 == 0 else -.09); q = .315; G = empty((q*Co(a), q*1.04*S(a), .055), math.degrees(a)+90, 1, C); G.rotation_euler[0] = math.radians(17); w = .062 if i % 2 == 0 else .044
        P = [(0, 0, 0), (0, -.006, h)]
        for x, y, z in ((-1, 0, .30), (1, 0, .34), (0, -.62, .36), (0, .5, .32), (-.62, -.1, .62), (.55, -.1, .68)): P.append((x*w, y*w, z*h))
        hull(P, ob, G, 0, 1); Z = [(0, -.62*w-.004, .12*h+.02), (.18*w, -.64*w-.004, .34*h), (-.14*w, -.42*w-.004, .55*h), (.05*w, -.20*w-.006, .80*h)]; selang([Vector(p) for p in Z], [.002, .0055, .0050, .0015], bara(7), G, 2); selang([Vector(Z[1]), Vector((.52*w, -.32*w-.004, .46*h))], [.004, .001], bara(7), G, 2)
        if i % 2 == 0: kristal((0, -.02, -.075), .017, .062, mat(UNGU, .1, 0, 1, 1.6), G, n=5)
    for i in range(14): a = R.uniform(0, 2*pi); q = R.uniform(.28, .42); o = kristal((q*Co(a), q*S(a), R.uniform(.02, .40)), R.uniform(.007, .014), R.uniform(.02, .045), ob if i % 3 else bara(5), C, [R.uniform(0, 180) for _ in range(3)], 5, i)

def mata_(s, sg, jenis, lirik):
    """mata jingga menyala, celah pupil tegak"""
    a, H = s.sementara, s.kpl; X, Y = 19.5, 2.5; rx, up, lo, c0, c1 = {'buka': (10.0, 6.6, 4.6, 3.6, 2.8), 'lebar': (11.5, 12, 9.5, 13, 0), 'sipit': (9.8, 4.6, 3.2, 1.7, 1.8)}[jenis]; f = lambda x: max(0, 1-abs(x/rx)**2.1)**.75; U = lambda x: sg*x/rx
    lw = lambda x: -lo*f(x)+2.0*U(x); hi = lambda x: max(lw(x)+.02, min(up*f(x)+2.0*U(x), c0+c1*U(x)+2.0*U(x)))
    xs = [-rx+2*rx*i/26 for i in range(27)]; gl = mat('#120A1C', .4); lx, ly = lirik; cx, cy = max(-3.6, min(3.6, lx*.8))-sg*.6, max(-3, min(3, ly*.8))+(0 if jenis == 'lebar' else -.3)
    a.append(tempel([(x*1.14, hi(x)+1.1) for x in xs]+[(x*1.14, lw(x)-1.1) for x in xs[-2:0:-1]], sg*X, Y, gl, H, .001, .003)); a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FFB02E', .3, 0, .3, 1.5), H, .0045, .007))
    def bentuk(P, m, o):
        P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; n = len(P); mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n; a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    q = 6.4 if jenis == 'lebar' else 5.0; bentuk([(cx+q*Co(t), cy+q*S(t)) for t in (2*pi*i/36 for i in range(36))], mat('#FF5A0A', .3, 0, .3, 1.7), .0125); w = 2.9 if jenis == 'lebar' else 1.25; bentuk([(cx+w*Co(t), cy+q*.86*S(t)) for t in (2*pi*i/30 for i in range(30))], mat('#160606', .3, 0, .4), .0140); bentuk([(cx+1.7+1.2*Co(t), cy+1.8+1.2*S(t)) for t in (2*pi*i/16 for i in range(16))], mat('#FFFFFF', .2, emit=1.5), .0150)
    cc = lambda x: max(-rx, min(rx, x)); kl = mat('#503B86', .5)
    if jenis != 'lebar': m_ = c0*.7+1.4; X_ = [-rx*1.08+2.16*rx*i/20 for i in range(21)]; t = lambda x: 3.4*max(0, 1-(x/(rx*1.12))**4); a.append(tempel([(x, hi(cc(x))+t(x)-m_) for x in X_]+[(x, hi(cc(x))-.3-m_) for x in X_[::-1]], sg*X, Y+m_, kl, H, .003, .016, 5))
    a.append(garis([(sg*X+x, Y+hi(cc(x))+.3) for x in (-rx*1.05, -rx*.5, 0, rx*.5, rx*1.05)], .0085, gl, H, .012, .45)); a.append(garis([(sg*X+x, Y+lw(x)-.6) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0050, gl, H, .007, .3))

def alis_(s, sg, y, miring, X=20):
    """alis tipis melengkung tinggi, ujung luar lancip ke atas"""
    y -= 4.4; m = mat('#130D18', .5); d = miring*7
    P = catmull([kepala_(sg*a, y+e, .010) for a, e in ((5.5, -4.5-d), (12, .2-d*.6), (20, 5.5), (29, 9+d*.4), (37, 9.5+d*.8), (44, 12+d))], 8); n = len(P); s.sementara.append(selang(P, [.0195*max(.04, (1-i/(n-1)))**.75*min(1, .55+i/9) for i in range(n)], m, s.kpl, 4))

def kumis_(s, naik=0):
    """kumis panjang melingkar di ujung + janggut runcing"""
    a, H = s.sementara, s.kpl; m = mat('#130D18', .38, 0, .3)
    for sg in (1, -1):
        A = [kepala_(sg*1.2, -20, .014), kepala_(sg*7, -21.5, .022), kepala_(sg*15, -25, .030), kepala_(sg*24, -26, .055)]; q = A[-1]; r = .060
        for i in range(17): t = i/16; an = -pi/2+2*pi*1.25*t; rr = r*(1-.72*t); A.append(q+Vector((sg*(.085+rr*Co(an)), -.030*t, .060+naik*.04+rr*S(an))))
        P = catmull(A, 5); n = len(P); a.append(selang(P, [.0265*max(.16, 1-i/(n-1))**.85*min(1, .35+i/9) for i in range(n)], m, H, 5))
    p0 = kepala_(0, -58, -.012); P = [p0+Vector((.028*S(3.2*u)*u, -.03-.085*u+.03*u*u, .03-.250*u)) for u in (i/20 for i in range(21))]; a.append(selang(P, [.050*(1-u)**.8*(.72+.28*min(1, u*6))+.0008 for u in (i/20 for i in range(21))], m, H, 5))
    for t in (0, 2.1, 4.2): a.append(selang([p+Vector((.020*(1-i/20)*Co(t+i*.12), .020*(1-i/20)*S(t+i*.12), 0)) for i, p in enumerate(P)], [.024*(1-u)**.8+.0006 for u in (i/20 for i in range(21))], m, H, 4))
    a.append(tempel(oval(3.2, 2.6, 20), 0, -45.5, m, H, .001, .010, 4))

# -------------------------------------------------------------------- busana
def baju_(s):
    """tunik gelap bersulam, selempang emas, bros gerhana, kerah kelopak, bahu batu lava"""
    B = s.badan; em = emas(); mr = kain(MARUN, .6, 300, .16); ht = kain(HITAM, .6, 300, .16); cyl(.078, .24, (0, .004, 1.12), s.k, B, 0, n=40)
    sulam = lambda P, r=.0030, m=None: selang(P, [r*(.45+.55*S(pi*i/(len(P)-1))) for i in range(len(P))], m or em, B, 3)
    s.patch(lambda z: (-.30-.10*(z-.6), .30+.10*(z-.6)), .605, 1.165, mr, .006, 8)                         # panel depan marun
    for sg in (1, -1):
        selang([s.torso(sg*(.31+.10*(.565*i/24)), .605+.55*i/24, .009) for i in range(25)], [.0058]*25, em, B, 4)
        for z0, w in ((.70, .032), (.795, .034), (.89, .036), (.985, .036)):                          # sulur emas bercermin
            for ar, k in ((1, 1), (-1, .62)): sulam([s.torso(sg*(.035+x*4.2), z, .0085) for x, z in ukel((0, z0), 1, w*k*.62)] if ar > 0 else [s.torso(sg*(.05+x*4.2), 2*z0-z-.022, .0085) for x, z in ukel((0, z0), 1, w*k*.62)])
    for z in (.655, .748, .842, .938, 1.035): p = s.torso(0, z, .012); box((.026, .010, .026), p-Vector((0, 0, .013)), em, B, .003, (0, 45, 0)); ball(.0075, p-Vector((0, .008, 0)), mat(UNGU, .1, 0, 1, 1), B, 2)
    # selempang pinggang + gesper kristal
    N = 80; f = lambda z, o, a: s.torso(a, .62, o)+Vector((0, 0, z-.62)); vs = [f(z, o, 2*pi*i/N) for z, o in ((.575, .010), (.585, .022), (.625, .026), (.668, .022), (.680, .010)) for i in range(N)]; mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(4) for i in range(N)], mat('#A8741F', .35, .75), B, 180)
    for z in (.588, .665): c = selang([f(z, .025, 2*pi*i/N) for i in range(N)], [.006]*N, em, B, 3); c.data.splines[0].use_cyclic_u = True
    for i in range(20): p = f(.627, .029, 2*pi*(i+.5)/20); ball(.0085, p, mat('#C2203F', .15, 0, 1), B, 2)
    gerhana(B, s.torso(0, .627, .040), .052); gerhana(B, s.torso(0, 1.105, .020), .062)
    # kalung rantai dari bros ke bahu
    for sg in (1, -1):
        for i in range(15): u = (i+.5)/15; p = s.torso(sg*(.12+.85*u), 1.105-.050*S(pi*u)+.012*u, .015); o = tube([(.0105*Co(t*pi/4), 0, .0075*S(t*pi/4)) for t in range(8)], .0030, em, B, True); o.location = p; o.rotation_euler = (0 if i % 2 else 1.1, 0, -sg*(.15+.85*u))
    # bahu batu lava bertingkat
    lv = lava(9, .085, '#1E1722', 9)
    for sg in (1, -1):
        for (x, y, z), r, sc, sd in (((.300, 0, 1.140), .135, (1.15, 1.10, .62), 1), ((.345, .01, 1.205), .092, (1.1, 1.1, .70), 2), ((.255, .02, 1.205), .080, (1, 1.2, .6), 3)):
            o = ball(r, (sg*x, y, z), lv, B, 3, (1, 1, 1)); o.scale = sc; o.rotation_euler[1] = sg*.28
            for v in o.data.vertices: d = v.co.normalized(); v.co = d*r*(1+.20*noise.noise(d*2.1+Vector((sd*3, sg, 0)))+.10*noise.noise(d*5+Vector((0, sd, sg))))
            for p in o.data.polygons: p.use_smooth = False
        for i, (x, y, h, t) in enumerate(((.42, 0, .20, 38), (.355, .03, .25, 20), (.33, -.07, .13, 26), (.40, .09, .15, 40))): kristal((sg*x, y, 1.19-.02*i), .026, h, mat('#0D0A13', .1, .1, 1) if i % 2 else mat('#5A2BA8', .08, 0, 1, .5), B, (0, sg*t, 0), 6, i)
    # kerah kelopak
    n = 9
    for i in range(n):
        a = math.radians(62+(236)*i/(n-1)); d = abs(i-(n-1)/2)/((n-1)/2); h = .47-.16*d*d; w = .115; K, M_ = 14, 8; vs = []; tepi = [[], []]
        for k in range(K+1):
            u = k/K; lb = w*(.42+.95*u)*(1-ss(.55, 1.02, u)**1.7*.98); R = .150+.150*u+.13*u*u; z = 1.165+h*u-.03*u**3
            for j in range(M_+1): t = (j/M_*2-1); aa = a+t*lb/R; q = R-.018*(1-t*t)*S(pi*u); p = Vector((q*S(aa), -q*Co(aa)+.02, z-.02*abs(t)*u)); vs.append(p); (tepi[0].append(p) if j == 0 else tepi[1].append(p) if j == M_ else None)
        fs = [(k*(M_+1)+j, k*(M_+1)+j+1, (k+1)*(M_+1)+j+1, (k+1)*(M_+1)+j) for k in range(K) for j in range(M_)]; o = mesh(vs, fs, mr if i % 2 == 0 else ht, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .010; q.offset = 0; E = tepi[0]+tepi[1][::-1]; selang(E, [.0068]*len(E), em, B, 3)
        cn = lambda u, x=0: (lambda R: Vector(((R-.028)*S(a+x/R), -(R-.028)*Co(a+x/R)+.02, 1.165+h*u-.03*u**3)))(.150+.150*u+.13*u*u); selang([cn(.12+.66*q/12) for q in range(13)], [.0045*(1-.7*q/12) for q in range(13)], em, B, 3)
        for sg in (1, -1): selang([cn(.42+y*2.2, sg*x) for x, y in ukel((0, 0), 1, .024, 26, 1.2)], [.0026]*27, em, B, 2)

def gerhana(B, p, r):
    """lambang gerhana: cakram kristal gelap, sinar emas"""
    G = empty(p, parent=B); em = emas(); cyl(r*.80, .012, (0, .0, 0), em, G, .003, (90, 0, 0), 40)
    for i in range(16): a = 2*pi*i/16; l = r*(1.32 if i % 2 == 0 else 1.08); hull([(r*.70*Co(a+d), y, r*.70*S(a+d)) for d in (-.13, .13) for y in (0, -.010)]+[(l*Co(a), -.004, l*S(a))], em, G, 0, 1)
    ball(r*.62, (0, -.010, 0), mat(UNGU if UNGU != '#8C4BE0' else '#7A35E0', .06, 0, 1, 1.3), G, 4, (1, .42, 1)); ball(r*.50, (r*.14, -.014-r*.16, r*.10), mat('#0D0716', .08, 0, 1), G, 4, (1, .30, 1)); return G

def rok(a, z, kibar=0):
    """permukaan jubah bawah; a 0 = depan; z tinggi pada kerangka badan (lantai = -.20)"""
    u = cl((.64-z)/.82); w = 1+.20*u*u; rx, ry = .180+.21*u**.9, .136+.23*u**.95; f = 1+u*(.055*S(a*11+1.2*S(a*2))+.030*S(a*5+.7)); A = (a+pi) % (2*pi)-pi; bl = max(0, -Co(A)); x, y = rx*f*S(a), -ry*f*Co(a)
    return Vector((x+kibar*u**1.6*.16*(.6+.4*S(a*3)), y+bl*u*.10+kibar*u**1.5*bl*.32, z+kibar*u**2*bl*.10+.0*w))
def jubah(s, kibar=0, angin=1):
    """rok jubah terbuka di depan + mantel panjang di punggung; dibuat ulang tiap pose"""
    B, a_ = s.badan, s.sementara; em = emas(); mr = kain(MARUN, .6, 300, .16); ht = kain(HITAM, .6, 300, .16); N, K = 150, 40; g = lambda u: .16+.50*u**1.2; lem = lambda i, k: (lambda u: (g(u)+(2*pi-2*g(u))*i/N, .640-.815*u))(k/K)
    o = mesh([rok(*lem(i, k), kibar*.5) for k in range(K+1) for i in range(N+1)], [(k*(N+1)+i, k*(N+1)+i+1, (k+1)*(N+1)+i+1, (k+1)*(N+1)+i) for k in range(K) for i in range(N)], ht, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .010; a_.append(o); lu = lambda p, o=.008: p+Vector((p.x, p.y, 0)).normalized()*o
    E = [rok(*lem(0, k), kibar*.5) for k in range(K+1)]+[rok(*lem(i, K), kibar*.5) for i in range(N+1)]+[rok(*lem(N, k), kibar*.5) for k in range(K, -1, -1)]; a_.append(selang(E, [.0085]*len(E), em, B, 4))
    o = mesh([lu(rok(a+(0), z, kibar*.5), .007) for z in (-.135, -.06) for a in (g(1)+.03+(2*pi-2*g(1)-.06)*i/N for i in range(N+1))], [(i, i+1, N+2+i, N+1+i) for i in range(N)], mr, B, 180); a_.append(o)
    a_.append(selang([lu(rok(g(1)+.03+(2*pi-2*g(1)-.06)*i/N, -.055, kibar*.5), .010) for i in range(N+1)], [.0040]*(N+1), em, B, 3))
    for i in range(22): c = g(1)+.14+(2*pi-2*g(1)-.28)*i/21; a_.append(selang([lu(rok(c+x*2.6-.05, -.100+y*.9, kibar*.5), .010) for x, y in ukel((0, 0), 1 if i % 2 else -1, .024, 24)], [.0032]*25, em, B, 2))
    for sg in (1, -1):                                                                    # sulur di tepi bukaan
        for j in range(6): z0 = .52-.095*j; u = (.64-z0)/.82; a_.append(selang([lu(rok(sg*(g(u)+.10+x*(4-1.6*u)), z0+y, kibar*.5), .009) for x, y in ukel((0, 0), 1, .025, 24)], [.0031]*25, em, B, 2))
    # panel tunik di tengah
    P = [(x*(.105+.05*u), -.128-.075*u-.012*Co(x*pi*3)*u, .60-.52*u) for u in (k/12 for k in range(13)) for x in (-1, -.6, -.2, .2, .6, 1)]; o = mesh(P, [(6*k+i, 6*k+i+1, 6*k+i+7, 6*k+i+6) for k in range(12) for i in range(5)], mr, B, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .008; a_.append(o); E = [Vector(P[6*k]) for k in range(13)]+[Vector(P[72+i]) for i in range(6)]+[Vector(P[6*k+5]) for k in range(12, -1, -1)]; a_.append(selang(E, [.0065]*len(E), em, B, 3))
    for j in range(4):
        for sg in (1, -1): a_.append(selang([Vector((sg*(.012+x), -.138-.075*(.12+.22*j)-.010, .60-.52*(.12+.22*j)+y)) for x, y in ukel((0, 0), 1, .028, 24)], [.0034]*25, em, B, 2))
    # mantel dari bahu
    n, K = 60, 46; vs = []
    def mt(i, k):
        t = i/n*2-1; u = k/K; w = .33+.36*u**.8+kibar*.85*u**1.5; lip = S(t*15+u*1.5)*(.012+.045*u)+S(t*7+1)*.02*u; x = t*w+kibar*angin*.55*u**1.7; lip *= 1-.92*g1_(u-.33, .20)*g1_(t, .55); y = .150+.42*u**.8*(1-.75*t*t)+lip-.10*abs(t)**3*(1-u)+kibar*u**1.3*(.34+.16*S(3*u+2.2*t)); z = 1.19-.05*t*t-1.365*u+kibar*u**1.8*(.62+.28*t*angin)+kibar*.07*S(6*u+3*t)*u; return Vector((x, y, z))
    vs = [mt(i, k) for k in range(K+1) for i in range(n+1)]; fs = [(k*(n+1)+i, k*(n+1)+i+1, (k+1)*(n+1)+i+1, (k+1)*(n+1)+i) for k in range(K) for i in range(n)]
    o = mesh(vs, fs, mr, B, 180); a_.append(o); o = mesh([p+Vector((0, .014, 0)) for p in vs], fs, ht, B, 180); a_.append(o); E = [mt(0, k) for k in range(K+1)]+[mt(i, K) for i in range(n+1)]+[mt(n, k) for k in range(K, -1, -1)]; a_.append(selang([p+Vector((0, .007, 0)) for p in E], [.011]*len(E), em, B, 4)); G = [mt(i, K-4)+Vector((0, .020, 0)) for i in range(2, n-1)]; a_.append(selang(G, [.005]*len(G), em, B, 3))
    for q in range(9):
        i0 = 6+6*q; a_.append(selang([(lambda i, k: mt(i, k)+Vector((0, .022, 0)))(i0+x*60, K-9+y*80) for x, y in ukel((0, 0), 1 if q % 2 else -1, .034, 26)], [.005]*27, em, B, 2))
    pt = lambda x, z, o=.030: (lambda u: mt(n/2+x/(2*(.33+.36*u**.8))*n, u*K)+Vector((0, o, 0)))(.34-z/1.365)          # gerhana besar di punggung, mengikuti kain
    a_.append(selang([pt(.17*Co(t), .17*S(t)) for t in (2*pi*i/48 for i in range(49))], [.009]*49, em, B, 3)); [a_.append(selang([pt(r*Co(t), r*S(t)) for r in (.19, .22, .25 if i % 2 else .30)], [.010, .006, .001], em, B, 2)) for i, t in enumerate(2*pi*i/16 for i in range(16))]
    def cakram(x0, z0, r, o, m): q = [pt(x0, z0, o)]+[pt(x0+r*k/4*Co(2*pi*i/40), z0+r*k/4*S(2*pi*i/40), o) for k in range(1, 5) for i in range(40)]; a_.append(mesh(q, [(0, 1+i, 1+(i+1) % 40) for i in range(40)]+[(1+k*40+i, 1+k*40+40+i, 1+k*40+40+(i+1) % 40, 1+k*40+(i+1) % 40) for k in range(3) for i in range(40)], m, B, 180))
    cakram(0, 0, .120, .026, mat('#7A35E0', .3, 0, .4, .8)); cakram(-.022, .016, .100, .032, mat('#0D0716', .3, 0, .4))

def sepatu_(s, E):
    """sandal rumah berbulu"""
    add = s.sementara.append; m = mat('#E9B7D6', .95); R = random.Random(3); vs, fs = [], []
    add(ball(.1, (0, -.10, .062), m, E, 4, (.92, 1.45, .66))); L = [(.082*Co(t)*(1 if S(t) < 0 else .9), -.075+.185*S(t)) for t in (2*pi*i/36 for i in range(36))]; add(hull([(x, y, z) for x, y in L for z in (0, .030)], mat('#7A4C8E', .7), E, .008)); add(ball(.072, (0, .045, .085), s.k, E, 3, (.9, 1.0, 1.1)))
    for i in range(900):
        th, ph = R.uniform(0, 2*pi), math.acos(R.uniform(-.25, 1)); d = Vector((S(ph)*Co(th), S(ph)*S(th), Co(ph))); c = Vector((d.x*.092, -.10+d.y*.145, .062+d.z*.066)); t = (d+Vector((R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(-.2, .5)))).normalized(); l = R.uniform(.022, .042); u = t.cross(Vector((.3, .5, .8))).normalized()*.0050; w = t.cross(u).normalized()*.0050; k = len(vs)
        if c.y > .02 and c.z > .05: continue
        vs += [c+u, c-u*.5+w*.87, c-u*.5-w*.87, c+t*l]; fs += [(k, k+1, k+3), (k+1, k+2, k+3), (k+2, k, k+3)]
    o = mesh(vs, fs, m, E, 180); add(o)
    for sg in (1, -1): add(ball(.030, (sg*.040, -.165, .125), m, E, 3)); add(ball(.017, (sg*.040, -.190, .132), mat('#FFB02E', .3, 0, .3, 1), E, 3)); add(ball(.008, (sg*.040, -.204, .133), mat('#160606', .3), E, 2)); add(hull([(sg*(.045+x), -.12+y, .125) for x, y in ((-.02, 0), (.02, 0), (0, .03))]+[(sg*.062, -.095, .200)], mat('#7A4C8E', .6), E, .004))

def sihir(s, p, seed=0, k=1):
    """pusaran bara dan kristal di atas telapak"""
    G = empty(p, parent=s.badan); s.sementara.append(G); R = random.Random(seed); add = s.sementara.append
    for q in range(5):
        a0 = 2*pi*q/5; P = [Vector(((.035+.16*u)*Co(a0+5.2*u), (.035+.16*u)*S(a0+5.2*u)*.8, .02+.42*u**1.2+.02*S(9*u+q)))*k for u in (i/34 for i in range(35))]; add(selang(P, [k*.0062*S(pi*(.04+.94*i/34))**.8 for i in range(35)], bara(2.2 if q % 2 else 3.4), G, 3))
    add(ball(.040*k, (0, 0, .07*k), mat('#FFC25A', .5, emit=5), G, 3))
    for i in range(16): a, u = R.uniform(0, 2*pi), R.uniform(.1, 1); r = (.09+.17*u)*k; add(kristal((r*Co(a), r*S(a), .42*u*k), R.uniform(.010, .020)*k, R.uniform(.035, .075)*k, mat(UNGU, .1, 0, 1, 1.6), G, [R.uniform(-60, 60) for _ in range(3)], 5, i))
    for i in range(60): a, u = R.uniform(0, 2*pi), R.uniform(0, 1.5); r = (.03+.20*u*R.random()**.5)*k; add(ball(R.uniform(.0025, .0065)*k, (r*Co(a), r*S(a), .52*u*k), bara(9), G, 1))
    add(asap((0, .06, .20*k), .30*k, .38*k, '#8A3BE8', G, .8, 2.6, .55, seed)); add(asap((0, .10, .10*k), .20*k, .20*k, '#FF6A14', G, .9, 0, .45, seed)); l = bpy.data.lights.new('sihir', 'POINT'); l.energy = 9*k; l.color = lin('#FF8A3A'); l.shadow_soft_size = .08; o = bpy.data.objects.new('sihir', l); bpy.context.scene.collection.objects.link(o); o.parent = G; o.location = (0, -.03, .10*k); add(empty(parent=G)); s.lampu.append(o)

@contextlib.contextmanager
def jadi_gulita():
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lambda a, z: 0, baju=baju_, kepala_dio=kepala_gul, mata=mata_, alis=alis_, sepatu=sepatu_, jam=lambda s, E: None); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = GUL
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Gulita(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        s.lampu = []
        with jadi_gulita(): super().__init__('dio', loc, rot, skala*TINGGI)
        s.kpl.scale = (.62,)*3; s.kpl.location.z = 1.60
    def torso(s, a, z, o=0):
        with jadi_gulita(): return super().torso(a, z, o)
    def pose(s, kibar=.12, angin=1, sihir_ki=0, sihir_ka=0, **k):
        for o in s.lampu: d = o.data; bpy.data.objects.remove(o); bpy.data.lights.remove(d)
        s.lampu = []; s.tgn = {}
        for o in [o for o in s.sementara if o.type == 'LIGHT']: s.sementara.remove(o)
        with jadi_gulita(): super().pose(**{**dict(ki=(-.34, -.12, .78), siku_ki=(-1, .3, -.2), ka=(.34, -.12, .78), siku_ka=(1, .3, -.2), kaki_ki=(-.095, -.05, 0), kaki_ka=(.095, -.05, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10)), **k})
        jubah(s, kibar, angin)
        for sg, q in ((-1, sihir_ki), (1, sihir_ka)):
            if q: sihir(s, s.tgn[sg]+Vector((0, -.03, .07)), 3+sg, q)
        return s
    def tangan(s, p, d, up, bentuk, sg):
        """sarung tangan bersulam + lengan lebar"""
        k = s.k; s.k = kain('#241029', .6, 300, .16); E = super().tangan(p, d, up, bentuk, sg); s.k = k; add = s.sementara.append; em = emas(); mr = kain(MARUN, .6, 300, .16); d = Vector(d).normalized(); s.tgn[sg] = Vector(p)+d*.09; M = 40
        add(selang([Vector((.012, .052*Co(2*pi*i/24), .046*S(2*pi*i/24))) for i in range(25)], [.0075]*25, em, E, 3)); add(ball(.014, (.055, 0, -.056), mat(UNGU, .08, 0, 1, 1.2), E, 3, (1, 1, .6)))
        R = [(-.25, .080), (-.17, .096), (-.08, .128), (-.005, .172)]; dw = E.matrix_local.to_3x3().inverted() @ Vector((0, 0, -1)); dw.x = 0; C_ = catmull([Vector((x, r, 0)) for x, r in R], 6); vs = [Vector((c.x, c.y*Co(2*pi*i/M)*(1+.05*S(6*pi*i/M)), c.y*S(2*pi*i/M)))+dw*max(0, c.x+.2)**1.4*.55 for c in C_ for i in range(M)]; n = len(C_)
        o = mesh(vs, [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(n-1) for i in range(M)], mr, E, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .010; add(o); c = selang(vs[-M:], [.0085]*M, em, E, 3); c.data.splines[0].use_cyclic_u = True; add(c); c = selang([v*1.004+Vector((0, 0, 0)) for v in vs[-4*M:-3*M]], [.0055]*M, em, E, 3); c.data.splines[0].use_cyclic_u = True; add(c); return E
    def wajah(s, mata='buka', mulut='angkuh', alis=0, naik=0, lirik=(0, 0), **k):
        super().wajah(mata=mata, mulut='', alis=alis, naik=naik, lirik=lirik); H, a = s.kpl, s.sementara; Y = -33; bb = mat('#3B2560', .5); gl = mat('#1C0716', .5); gg = mat('#F3EBDD', .25, 0, .4)
        if mulut == 'angkuh': a.append(garis([(-11, Y-2.6), (-4, Y-1.0), (3, Y-.6), (9, Y+.6), (14, Y+3.2)], .0105, mat('#2A1740', .5), H, .006, .4)); a.append(tempel([(-6, .7), (0, 1.5), (6, .9), (4, -1.7), (0, -2.2), (-4, -1.7)][::-1], .5, Y-3.6, bb, H, .001, .012, 5))
        else:
            w, at, bw, dr = dict(murka=(13, 2.5, 11, -3.2), terpesona=(6.5, 3.6, 7, 0), tawa=(16, -.5, 12, 4.5))[mulut]; f = lambda x, p: max(0, 1-abs(x/w)**p)**(1/p); xs = [-w+2*w*i/28 for i in range(29)]; D0 = lambda x: dr*(x/w)**2; U = lambda x: D0(x)+at*f(x, 2.6); L_ = lambda x: D0(x)-bw*f(x, 2.4); P = [(x, U(x)) for x in xs]+[(x, L_(x)) for x in xs[-2:0:-1]]; my = sum(p[1] for p in P)/len(P)
            a.append(tempel([(x*1.12, (y-my)*1.14) for x, y in P], 0, Y+my, bb, H, .001, .007)); a.append(tempel([(x, y-my) for x, y in P], 0, Y+my, gl, H, .0065)); a.append(tempel(oval(w*.55, bw*.26), 0, Y-bw*.68+D0(0), mat('#D9606A', .45), H, .009, .008))
            if mulut != 'terpesona':
                for i in range(8):
                    x0, x1 = -w*.86+1.72*w*i/8+.15, -w*.86+1.72*w*(i+1)/8-.15; Q = [x0+(x1-x0)*j/4 for j in range(5)]; h = 6.2 if i in (1, 6) else 3.4; T = [(x, U(x)-.5) for x in Q[::-1]]+([(x0, U(x0)-1.6), ((x0+x1)/2, U((x0+x1)/2)-h), (x1, U(x1)-1.6)] if i in (1, 6) else [(x, U(x)-h) for x in Q]); mx, yy = sum(p[0] for p in T)/len(T), sum(p[1] for p in T)/len(T); a.append(tempel([(x-mx, y-yy) for x, y in T][::-1], mx, Y+yy, gg, H, .0085, .006, 3))
        kumis_(s, {'murka': -.4, 'terpesona': 1.6, 'tawa': .8}.get(mulut, 0))

RAUT = dict(angkuh=dict(mata='buka', mulut='angkuh', alis=.1, kepala_rot=(-6, 0, 0)), murka=dict(mata='buka', mulut='murka', alis=.8), terpesona=dict(mata='lebar', mulut='terpesona', alis=-.6, naik=2), tawa=dict(mata='sipit', mulut='tawa', alis=.4, kepala_rot=(-8, 0, 0)))
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); stage('#CFC8D8', power=1.5, fill=.5); w, h = 800, 1200
        M = Gulita((0, 0, 0), {'samping': 90, 'belakang': 180}.get(n, 0))
        if n in ('badan', 'samping', 'belakang'): M.pose(**RAUT['angkuh']); camera((0, 0, 1.52), 10, 0, 4, 104)
        elif n == 'tinggi': M.G.location = (.62, 0, 0); M.pose(**{**RAUT['angkuh'], 'lirik': (-3, -2), 'kepala_rot': (0, 0, -12)}); D = Tokoh('dio', (-.72, 0, 0), 8); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.06, .68), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); camera((0, 0, 1.52), 10, 0, 4, 104); w = 1200
        else: M.pose(**{**RAUT[n], 'kepala_rot': (0, 0, 0)}); camera((0, 0, 2.36), 8, 0, 2, 176); h = 800
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
