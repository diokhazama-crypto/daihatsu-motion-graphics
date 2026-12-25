"""Daeng Ilham: teman sales Dio, paling ramah dan heboh, selalu mengajak swafoto. Tokoh kartun, bukan potret.
  from ilham import Ilham;  I = Ilham(loc, rot, skala);  I.pose(mulut='tawa', ...)      # skala dan tinggi sama dengan Dio
  Ilham(..., songkok=True) = versi bersongkok recca (songkok Bugis); di baris perintah pakai awalan 'songkok_', misalnya songkok_badan
Memakai kerangka Tokoh/Dio; selama dibangun, bagian wajah, badan, baju dan sepatu di modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'senyum' (bawaan, lebar kelihatan gigi), 'tawa', 'kaget', 'bingung'. mata: 'buka', 'lebar', 'sipit', 'senang' (terpejam gembira). bentuk tangan tambahan: 'damai' (dua jari).
python ilham.py <folder> <badan,samping,belakang,senyum,tawa,kaget,bingung,banding,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
KULIT, HITAM = '#DBA780', '#15110F'
ILHAM = dict(kulit=KULIT, baju=NAVY, celana='#D9C9B2', sol='#F2552C', sepatu='#2B2E36', rambut=HITAM, lengan='pendek', nama='DAENG ILHAM')
BADAN_ = [(.60, .240, .184), (.70, .236, .178), (.85, .243, .182), (1.0, .258, .188), (1.09, .250, .171), (1.16, .192, .140), (1.215, .114, .109)]
ABU, ABU2 = '#7C838D', '#5A606A'
g1_ = lambda x, w: math.exp(-(x/w)**2)
dio_mat, dio_baju, dio_sepatu = dio.mat, dio.baju, dio.sepatu

@contextlib.contextmanager
def warna(peta, **lain):
    """ganti warna dan fungsi di modul dio selama satu panggilan"""
    ganti = dict(mat=lambda c, *a, **k: dio_mat(peta.get(c, c), *a, **k), **lain); lama = {k: getattr(dio, k) for k in ganti}; [setattr(dio, k, v) for k, v in ganti.items()]
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]

def kepala_(az, el, o=0):
    """wajah membulat ramah: pipi penuh karena sering tersenyum, dagu lebar, hidung agak lebar"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.45; A = (az+180) % 360-180; B = abs(A)
    lebar = .912+.022*g1_(z+.36, .26)-.125*ss(-.42, -.95, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.12)**p)**(1/p)+.042*g1_(A, 18)*g1_(el+56, 13)
    if B < 70:
        r += .026*g1_(B-34, 13)*g1_(el+15, 10)                                                          # pipi
        r += .122*g1_(A, 5.8)*g1_(el+10, 4.9)+.050*g1_(A, 3.8)*g1_(el-1, 9)+.066*g1_(B-7.6, 3.1)*g1_(el+12, 3.3)     # hidung, cuping
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- rambut
def balik_(ph, yy): c = Co(math.radians(yy)); x, y, z = c*S(math.radians(ph)), S(math.radians(yy)), c*Co(math.radians(ph)); return math.degrees(math.atan2(x, -y)), math.degrees(asin(z))
def pudar():
    """material potongan tipis: warna kulit menyatu ke hitam lewat atribut warna"""
    m = bpy.data.materials.new('pudar'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; v = t.nodes.new('ShaderNodeAttribute'); v.attribute_name = 'pudar'; t.links.new(v.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .62; return m
def rambut_(s):
    """samping dipangkas tipis memudar, atas tebal bertekstur disisir naik ke depan"""
    H = s.kpl; hit = mat(HITAM, .46, 0, .10); hit2 = mat('#241C18', .5, 0, .08); R = random.Random(12)
    T = [(0, 40), (22, 41), (36, 40), (44, 35), (50, 25), (57, 15), (65, 7), (71, -4), (76, -13), (81, -13), (86, 0), (92, 7), (99, 4), (106, -12), (120, -27), (180, -31)]
    bt = lambda az: kurva(T, abs((az+180) % 360-180)); N, K = 420, 90; vs = []
    for j in range(K+1):
        u = (j/K)**.9
        for i in range(N): az = -180+360*i/N; e0 = bt(az); el = 90-(90-e0)*u; vs.append(kepala_(az, el, (.010+.012*ss(10, 45, el))*max(0, 1-u**14)**.6-.0015*u**20))
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], pudar(), H, 180, 1e-5)
    at = o.data.color_attributes.new('pudar', 'FLOAT_COLOR', 'POINT'); c0, c1 = lin(KULIT), lin(HITAM)
    for v in o.data.vertices:
        c = v.co.normalized(); az, el = math.degrees(math.atan2(c.x, -c.y)), math.degrees(asin(c.z)); A = abs(az); bw = kurva([(0, 30), (60, 0), (80, -12), (100, -8), (180, -30)], A); f = ss(bw-9, bw+38, el); f = .30+.70*f if A < 60 or el > bt(az)+1 else .30+.6*f
        f = min(1, max(.25, f+R.uniform(-.035, .035))); at.data[v.index].color = (*[p+(q-p)*f**.55 for p, q in zip(c0, c1)], 1)
    if s.songkok: return songkok_(s)
    # massa atas
    T2 = [(0, 41), (25, 42.5), (38, 42), (48, 40), (60, 40), (90, 43), (125, 44), (180, 36)]; b2 = lambda az: kurva(T2, abs((az+180) % 360-180)); N, K = 420, 90; vs = []
    def tebal(az, el, u):
        a, e = math.radians(az), math.radians(el); x = S(a)*Co(e); y = -Co(a)*Co(e); dp = ss(.35, -.65, y)
        t = .050+.058*dp*(1-.35*ss(.25, .62, abs(x))); al = 1-(1-abs(S(x*17+1.6*S(y*5)+.7)))**2; return t+ss(.03, .3, u)*(.018*(al-1)+.004*S(x*60+y*9))
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = -180+360*i/N; e0 = b2(az); el = 90-(90-e0)*u; vs.append(kepala_(az, el, tebal(az, el, u)*max(0, 1-u**9)**.55-.004*u**20))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], hit, H, 180, 1e-5)
    def lok(Q, w, m, t=.55):
        n = len(Q); G = 10; vv = []
        for i, q in enumerate(Q):
            Tn = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = (q-Tn*q.dot(Tn)).normalized(); Bn = Tn.cross(N_); u = i/(n-1); f = w*(1-.35*(1-u)**2)*max(0, 1-u**2.6)**.62+.0006
            vv += [q+Bn*f*Co(2*pi*g/G)+N_*f*t*S(2*pi*g/G) for g in range(G)]
        mesh(vv, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, H, 180)
    def helai(ph, yy, L, w, m=hit, o=0):
        """gumpalan lurus runcing: keluar dari kulit kepala, disisir naik ke depan dengan sedikit miring ke samping"""
        az, el = balik_(ph, yy); el = max(el, b2(az)+1.0); u = (90-el)/(90-b2(az)); q = kepala_(az, el, tebal(az, el, u)*.35*max(0, 1-u**9)**.55); nr = Vector((S(math.radians(az))*Co(math.radians(el)), -Co(math.radians(az))*Co(math.radians(el)), S(math.radians(el))))
        dp = ss(5, -40, yy); d0 = nr*(.30+.35*dp)+Vector((.10, -.75+.65*dp, .15+.45*dp)); d1 = Vector((nr.x*.25+.50, -.95+.15*dp, .05+.22*dp)); P = []; n = 12
        for i in range(n+1): P.append(q.copy()); v = i/n; q = q+(d0.lerp(d1, v**.9)).normalized()*L/n
        lok([x+nr*o for x in P], w, m)
    for yy, L, w, n in ((40, .16, .036, 9), (30, .18, .037, 10), (18, .20, .037, 11), (6, .20, .037, 11), (-6, .20, .036, 12), (-17, .20, .036, 12), (-27, .19, .035, 12), (-36, .18, .034, 12), (-44, .165, .032, 13)):
        for i in range(n):
            ph = (-50+100*(i+.5+(.25 if yy % 2 else -.25))/n)*(1-.10*(yy < -30)); helai(ph+R.uniform(-1.5, 1.5), yy+R.uniform(-3, 3), L*R.uniform(.88, 1.12)*(1-.22*(abs(ph)/50)**2), w*R.uniform(.85, 1.1), hit2 if R.random() < .16 else hit)
    for i in range(70): helai(R.uniform(-46, 46), R.uniform(-42, 36), R.uniform(.14, .19), R.uniform(.004, .008), hit2, .014)

def songkok_(s):
    """songkok recca khas Bugis: anyaman serat lontar hitam, pinggiran benang emas bermotif wajik dan pucuk"""
    sp = lambda x: math.copysign(abs(x)**.87, x)                          # penampang agak persegi, mengikuti kepala
    H = s.kpl; m = bpy.data.materials.new('songkok'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    for nm, k, ke in (('warna', 'Color', 'Base Color'), ('emas', 'Fac', 'Metallic')): v = t.nodes.new('ShaderNodeAttribute'); v.attribute_name = nm; t.links.new(v.outputs[k], b.inputs[ke])
    b.inputs['Roughness'].default_value = .36
    PR = [(.396, .412, .222), (.402, .418, .232), (.399, .415, .300), (.386, .402, .400), (.371, .387, .490), (.359, .375, .530), (.338, .352, .553), (.300, .312, .562), (.15, .156, .567), (.002, .002, .568)]; L = [0]
    for p, q in zip(PR, PR[1:]): L.append(L[-1]+math.dist(p, q))
    L = [x/L[-1] for x in L]; TG = L[5]; N, K = 1152, 230; vs, W = [], []; em, em2, ht, ht2 = lin('#E9B23C'), lin('#C98A22'), lin('#1B1310'), lin('#33241B')
    for j in range(K+1):
        u = j/K; rx, ry, z = (kurva([(l, p[i]) for l, p in zip(L, PR)], u) for i in range(3)); v = u/TG; bk = int(u*92)
        for i in range(N):
            a = 2*pi*i/N; ring = abs(S(pi*u*92))**.6; kol = i//6; any_ = 1 if (kol+bk) % 2 else 0; d = .0024*ring+.0013*any_*ring; vs.append(((rx+d)*sp(S(a)), -(ry+d)*sp(Co(a)), z+(d if u > .8 else 0)))
            f = abs((i/N*32) % 1-.5)*2; q = f+abs(v-.245)/.125; pc = v < .47+.13*(1-f)                      # wajik di pita, pucuk di tepi atas
            e = pc and v > .02 and not .080 < v < .100 and not .395 < v < .415 and not .74 < q < 1.0 and not q < .30
            W.append((*[x*(1 if any_ else .80) for x in (em if any_ else em2)], 1) if e else (*(ht2 if any_ else ht), 1))
            if not e: W[-1] = (*W[-1][:3], 0)
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180); c = o.data.color_attributes.new('warna', 'FLOAT_COLOR', 'POINT'); e = o.data.attributes.new('emas', 'FLOAT', 'POINT')
    for i, w in enumerate(W): c.data[i].color = (*w[:3], 1); e.data[i].value = .75*w[3]
    r = selang([Vector((.400*sp(S(2*pi*i/120)), -.416*sp(Co(2*pi*i/120)), .224)) for i in range(120)], [.0085]*120, mat('#E9B23C', .32, .8), H); r.data.splines[0].use_cyclic_u = True
    for x in (o, r): x.rotation_euler = (math.radians(-5), 0, 0); x.location = (0, -.012, 0)

# -------------------------------------------------------------------- kepala
def kepala_ilham(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.102, kepala_(sg*91, -5, .006), k, H, 4, (.42, .74, 1.05)); ball(.060, kepala_(sg*85, -4, .034), mat('#A96C49', .7), H, 3, (.30, .55, 1.0)); ball(.032, kepala_(sg*90, -16, .02), k, H, 3, (.6, .8, 1))
        P = catmull([kepala_(sg*b, e, .043+h) for b, e, h in ((84, 1, -.012), (88, 8.5, .006), (94, 8.5, .012), (99, 1, .010), (99, -8, .006), (95, -16.5, .002), (89, -19, -.006))], 6); selang(P, [.0130*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(1.8, .8, 14), sg*3.8, -15.2, mat('#6B3A28', .8), H, .002, .0005, 2)
    R = random.Random(5); jg = mat('#2A1E19', .7); bk = mat('#7E5640', .8)                                  # janggut pendek di dagu + bayangan halus
    tempel(oval(8.6, 3.6, 40, .9), 0, -55.5, mat('#4A3428', .8), H, .0008, .0025)
    for _ in range(150):
        az = R.uniform(-10, 10); el = -54+R.uniform(-4.4, 4.0)*max(0, 1-(az/11)**2)**.5
        if abs(az) > 10: continue
        d = R.uniform(-1.5, 1.5); garis([(az, el+1.4), (az+d*.3, el), (az+d*.6, el-2.0)], R.uniform(.0026, .0036), jg, H, .003+R.uniform(0, .006), .2)
    for _ in range(150):
        az, el = R.uniform(-40, 40), R.uniform(-62, -44)
        if abs(az) > 10: ball(.0019, kepala_(az, el-.08*abs(az)*0, .0003), bk, H, 1)
    rambut_(s)

def mata_(s, sg, jenis, lirik, X=20, Y=1):
    """mata ramah: kelopak atas melengkung, bawah terangkat senyum, sudut luar sedikit turun"""
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo = {'buka': (9.3, 7.4, 4.2), 'lebar': (10.4, 11.2, 9.0), 'sipit': (9.2, 4.2, 2.6)}[jenis]
    up, lo = up*dio.KELOPAK[0], lo*dio.KELOPAK[0]
    f = lambda x: max(0, 1-abs(x/rx)**2.1)**.66; mr = lambda x: -.9*sg*x/rx; hi = lambda x: up*f(x)+mr(x); lw = lambda x: -lo*f(x)+mr(x); xs = [-rx+2*rx*i/24 for i in range(25)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FAF6F0', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.5, max(-3, min(3, ly*.8))+(.9 if jenis != 'lebar' else 0)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.1*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(5.6, mat('#120B08', .25), .0105); bulat(4.7, mat('#38200F', .3, 0, .15), .0118); bulat(2.7, hit, .0131); bulat(1.35, mat('#FFFFFF', .2, emit=.8), .0146, 1.6, 1.9 if jenis != 'sipit' else .6, 16)
    if jenis != 'sipit': bulat(.65, mat('#FFFFFF', .2, emit=.5), .0146, -1.8, -1.6, 12)
    a.append(garis([(sg*X+x*1.03, Y+hi(x)+.4) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.04)], .0086, hit, H, .009, .5)); lk = mat('#A4684A', .7)
    a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.8, -rx*.3, rx*.3, rx*.8)], .0032, mat('#7A4430', .6), H, .006, .3)); a.append(garis([(sg*X+x, Y+hi(x)+2.8) for x in (-rx*.8, -rx*.3, rx*.3, rx*.85)], .0036, lk, H, .001, .2))
    if jenis != 'lebar': a.append(garis([(sg*X+x, Y+lw(x*.9)-2.4) for x in (-rx*.55, 0, rx*.6)], .0032, lk, H, .0005, .2))

def alis_(s, sg, y, miring, X=20.5):
    """alis hitam tebal melengkung lembut"""
    y = y-1.6+(4.5 if sg > 0 else -1.0)*s.beda; P = [(-11.6, -2.6), (-11.0, 1.4), (-3, 4.6), (6, 4.2), (14.0, -2.2), (6, -.2), (-2, .2), (-9, -2.4)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]; m = mat('#0F0C0B', .6)
    t = math.radians(miring*24); c, n = Co(t), S(t); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .014, 5)); R = random.Random(7)
    for i in range(12):
        x = -10.8+1.75*i; z0 = -1.6+.10*(x+11)-.028*max(0, x-2)**2+R.uniform(-.3, .3); q = [(x, z0), (x+1.6, z0+1.7), (x+3.8, z0+2.6-.05*max(0, x)*2)]; s.sementara.append(garis([(sg*(X+u*c-w*n), y+w*c+u*n) for u, w in q], .0040, m, s.kpl, .012, .2))

# -------------------------------------------------------------------- baju, tali ID, ransel
def baju_(s):
    tul = s.tulis; s.tulis = lambda t, size, x, z, m, o=.003: tul(t, .0190, .166, z, m, o) if x == .172 else tul(t, size, x, z, m, o)       # bordir digeser supaya tidak tertutup tali ransel
    try:
        with warna({'#55BDEB': '#F7F7F4', '#F0527E': '#D3122E'}, pita=lambda *a, **k: None): dio_baju(s)
    finally: del s.tulis
    B = s.badan; pth, mr, br = mat('#F7F7F4', .55), mat('#D3122E', .5), mat('#1F56B5', .5); w = .0185
    for sg in (1, -1):                                                       # tali putih bermotif segitiga, wajik dan garis
        Q = [s.torso(sg*(.50-.465*u**.9), 1.150-.310*u, .006+.012*ss(.0, .42, u)-.002*u) for u in (i/60 for i in range(61))]; pita(Q, w, pth, B); L = [0]
        for p, q in zip(Q, Q[1:]): L.append(L[-1]+(q-p).length)
        at = lambda l, v: di_(Q, L, max(0, min(L[-1]-1e-5, l)))+Vector((v*w*.94, -.0064, 0)); n = 7; h = L[-1]/n
        def bid(P, m): mesh([at((i+a)*h, v) for a, v in P], [tuple(range(len(P)))], m, B)
        for i in range(n):
            c, d = (mr, br) if i % 2 else (br, mr); bid([(.04, -1), (.46, -1), (.25, -.05)], c); bid([(.04, 1), (.25, .05), (.46, 1)], d); bid([(.50, 0), (.68, -.8), (.86, 0), (.68, .8)], c); bid([(.62, 0), (.68, -.28), (.74, 0), (.68, .28)], pth); bid([(.92, -1), (.97, -1), (.97, 1), (.92, 1)], d)
    y = s.torso(0, .76).y-.022-.0126; t = lambda a, z, k, c, bold=900: text(a, k, (0, y, z), mat(c, .5), B, depth=.0004, bevel=0, w=bold); kt = lambda x, z, a, h, c: mesh([(x-a, y+.0002, z), (x+a, y+.0002, z), (x+a, y+.0002, z+h), (x-a, y+.0002, z+h)], [(0, 1, 2, 3)], mat(c, .5), B)
    kt(0, .706, .054, .024, '#D3122E'); t('SALES', .713, .0155, '#FFFFFF'); kt(0, .640, .024, .058, '#BFD6F2')
    lk = lambda x, z, rx, rz, c, o: mesh([(x+rx*Co(q), y-o, z+rz*S(q)) for q in (2*pi*i/28 for i in range(28))], [tuple(range(28))], mat(c, .6), B)
    lk(0, .644, .020, .0035, NAVY, .0001); mesh([(-.021, y-.0001, .641), (.021, y-.0001, .641), (.015, y-.0001, .654), (-.015, y-.0001, .654)], [(0, 1, 2, 3)], mat(NAVY, .6), B); lk(0, .673, .0135, .0160, HITAM, .0002); lk(0, .668, .0120, .0140, KULIT, .0003)      # pasfoto kecil
    t('DAENG', .616, .0205, NAVY); t('ILHAM', .596, .0205, NAVY); ransel(s)

def tali_(P, N, w, m, parent, t=.012):
    """tali empuk pipih; P titik, N arah luar"""
    vs = []; n = len(P); G = 16
    for i, p in enumerate(P):
        T = (P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized(); q = N[i]; q = (q-T*q.dot(T)).normalized(); b = T.cross(q)
        vs += [p+b*w*math.copysign(abs(Co(a))**.45, Co(a))+q*t*math.copysign(abs(S(a))**.75, S(a)) for a in (2*pi*g/G for g in range(G))]
    return mesh(vs, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, parent, 60)

def ransel(s):
    """ransel abu-abu: badan empuk, saku depan, ritsleting, dua tali bahu, botol minum"""
    B = s.badan; k1, k2, hk = kain(ABU, .8, 300, .18), kain(ABU2, .8, 300, .18), mat('#2A2D33', .5)
    def bantal(cx, cy, cz, a, b, c, m, p=4.2):                                    # kotak membulat
        N, K = 56, 36; vs = []
        for j in range(K+1):
            f = -pi/2+pi*j/K
            for i in range(N): q = 2*pi*i/N; x, y, z = Co(f)*Co(q), Co(f)*S(q), S(f); r = 1/(abs(x)**p+abs(y)**p+abs(z)**p)**(1/p); vs.append((cx+a*x*r*(1-.10*z*r), cy+b*y*r, cz+c*z*r))
        return mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, B, 180, 1e-5)
    y0 = .165; bantal(0, y0+.090, .915, .205, .100, .245, k1); bantal(0, y0+.185, .825, .155, .045, .125, k1); bantal(0, y0+.176, 1.035, .130, .030, .058, k2)
    def rits(P, r=.0065): selang(P, [r]*len(P), hk, B, 3)
    lk = lambda a, b, c, d, z0, q0, q1, y: [Vector((a*math.copysign(abs(Co(t))**.55, Co(t)), y, z0+(c if S(t) > 0 else d)*math.copysign(abs(S(t))**.55, S(t)))) for t in (q0+(q1-q0)*i/40 for i in range(41))]
    rits(lk(.192, 0, .225, .1, .925, 0, pi, y0+.125)); rits(lk(.128, 0, .085, .08, .845, 0, pi, y0+.224)); jahit([p+Vector((0, .003, -.012)) for p in lk(.128, 0, .085, .08, .845, 0, pi, y0+.224)], mat('#A9AFB8', .7), B)
    for x, y, z in ((.02, y0+.232, .926), (.10, y0+.135, 1.146)): kapsul((x, y, z), (x+.004, y+.006, z-.040), .0075, mat('#D3122E', .4), B)
    box((.085, .008, .034), (0, y0+.206, 1.018), mat('#E9EBEE', .5), B, .004); box((.060, .008, .010), (0, y0+.2085, 1.030), mat('#D3122E', .5), B, .002)
    tube([(-.05, y0+.07, 1.150), (-.035, y0+.065, 1.195), (.035, y0+.065, 1.195), (.05, y0+.07, 1.150)], .012, k2, B)
    bantal(.205, y0+.085, .775, .040, .062, .085, k2); cyl(.034, .21, (.218, y0+.085, .75), mat('#2E7FD8', .15, 0, .6), B, .010); cyl(.026, .035, (.218, y0+.085, .96), mat('white', .4), B, .006); bantal(-.205, y0+.085, .775, .030, .062, .085, k2)
    for sg in (1, -1):
        f = lambda a, z, o=.013: s.torso(sg*a, z, o); K = [f(pi-.62, 1.06, .02), f(pi-.72, 1.135, .022), Vector((sg*.158, .040, 1.202)), Vector((sg*.170, -.045, 1.196)), f(.88, 1.120, .030), f(.98, 1.04, .020), f(1.06, .96, .014), f(1.17, .885, .013), f(1.36, .82, .012), f(1.70, .775, .012), f(2.15, .745, .012), f(2.45, .735, .012)]
        P = catmull(K, 8); n = len(P); N = [Vector((p.x*.75, p.y, 0)).normalized()*(1-ss(1.10, 1.19, p.z))+Vector((sg*.25, 0, 1))*ss(1.10, 1.19, p.z) for p in P]; tali_(P, N, .031, k1, B, .0125); jt = mat('#A9AFB8', .7)
        for q in (.80, -.80):
            J = []
            for i, p in enumerate(P[:-1]): T = (P[i+1]-p).normalized(); u = (N[i]-T*N[i].dot(T)).normalized(); J.append(p+T.cross(u)*.031*q+u*.0118)
            jahit(J[14:60], jt, B, .0014)
        i = round(n*.615); T = (P[i+1]-P[i-1]).normalized(); u = (N[i]-T*N[i].dot(T)).normalized(); o = box((.074, .012, .026), (0, 0, 0), hk, B, .004); o.matrix_local = Matrix.Translation(P[i]+u*.016) @ Matrix((T.cross(u), u, T)).transposed().to_4x4()

def sepatu_(s, E):
    with warna({'#1C2B5C': '#30343D', '#E02430': '#1F56B5', '#26324F': '#3B404A', '#121D42': '#ECEBE6', '#A86F3E': '#5A606A'}): dio_sepatu(s, E)
def jam_(s, E):
    """jam pintar kotak"""
    k = mat('#23262D', .5, 0, .2); x = -.030; n = 40; w = .012; vs = []
    for i in range(n): t = 2*pi*i/n; vs += [Vector((x+dx, r*Co(t), r*S(t))) for dx, r in ((-w, .0535), (-w, .0580), (w, .0580), (w, .0535))]
    s.sementara += [mesh(vs, [(4*i+q, 4*i+(q+1) % 4, 4*((i+1) % n)+(q+1) % 4, 4*((i+1) % n)+q) for i in range(n) for q in range(4)], k, E, 40), box((.048, .052, .014), (x, 0, -.070), mat('#15171C', .2, .3, .8), E, .008), box((.038, .042, .002), (x, 0, -.0715), mat('#2F6FD0', .3, emit=.5), E, 0)]

@contextlib.contextmanager
def jadi_ilham():
    """ganti sementara bagian Dio dengan bagian Ilham"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, baju=baju_, kepala_dio=kepala_ilham, mata=mata_, alis=alis_, sepatu=sepatu_, jam=jam_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = ILHAM
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Ilham(Tokoh):
    beda = 0                                                                 # 1 = satu alis terangkat
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, songkok=False):
        s.songkok = songkok
        with jadi_ilham(): super().__init__('dio', loc, rot, skala)
    def torso(s, a, z, o=0):
        with jadi_ilham(): return super().torso(a, z, o)
    def pose(s, **k):
        with jadi_ilham(): return super().pose(**{**dict(ki=(-.34, -.07, .68), siku_ki=(-1, .25, .1), ka=(.34, -.07, .68), siku_ka=(1, .25, .1), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)), **k})
    def tangan(s, p, d, up, bentuk, sg):
        if bentuk not in ('damai', 'ponsel'): return super().tangan(p, d, up, bentuk, sg)
        n0 = len(s.sementara); E = super().tangan(p, d, up, 'tunjuk', sg); a, k = s.sementara, s.k
        for q in a[n0+2:n0+8]: bpy.data.objects.remove(q)                    # buang jari 'tunjuk' (4 lipat + telunjuk + jempol), pasang dua jari
        del a[n0+2:n0+8]
        if bentuk == 'ponsel':                                               # memegang HP: layar ke dirinya, kamera belakang ke arah penonton
            km = mat('#FFBE1A', .35, 0, .4); hp = lambda x0, x1, w, h, m, y=.085, z=.0, r=.022: a.append(hull([(x, y+sy*(h/2-r)+r*Co(q)*1.0, z+sz*(w/2-r)+r*S(q)) for x in (x0, x1) for sy in (-1, 1) for sz in (-1, 1) for q in (2*pi*i/20 for i in range(20))], m, E, .003))
            hp(.094, .112, .150, .300, km); hp(.090, .095, .138, .288, mat('#BFE3FF', .15, emit=.7)); hp(.110, .119, .058, .066, mat('#15171C', .2, 0, .8), .195, -.036, .014)
            for y, z in ((.210, -.036), (.180, -.036)): a.append(ball(.0125, (.119, y, z), mat('#3E5A7A', .08, .3, 1), E, 3, (.35, 1, 1)))
            for i, y in enumerate((.050, .015, -.020, -.053)): a.append(selang(catmull([Vector((.045, y*.9, -.060)), Vector((.098, y, -.088)), Vector((.135, y, -.050)), Vector((.134, y, .010+.006*(i % 2)))], 6), [.0235]*19, k, E))
            a.append(kapsul((.040, .045, .045), (.072, .115, .050), .025, k, E, .022)); return E
        for y in (-.014, -.040): a.append(kapsul((.115, y, .012), (.075, y, .058), .0225, k, E, .021))
        for y, an, L in ((.044, 15, .128), (.010, -9, .136)): t = math.radians(an); q = Vector((.095, y, 0)); a.append(kapsul(q, q+Vector((Co(t), S(t), 0))*L, .0235, k, E, .021))
        a.append(kapsul((.045, .050, .034), (.092, .002, .076), .0245, k, E)); return E
    def wajah(s, mata='buka', mulut='senyum', alis=0, naik=0, lirik=(0, 0), **k):
        s.beda = mulut == 'bingung'; super().wajah(mata=mata, mulut='', alis=alis, naik=naik, lirik=lirik, **{q: v for q, v in k.items() if q == 'keringat'}); H, a = s.kpl, s.sementara; Y = -29.5; bb = mat('#A85F4A', .5, 0, .05); gl = mat('#47101A', .5); gg = mat('#FCF8F0', .22, 0, .4); lid = mat('#E0656E', .45); lk = mat('#9A5C40', .7); turun = 0
        def senyum(w, at, bw, lg, gigi, lidah):
            """mulut lengkung: at tepi atas, bw kedalaman, lg lengkung sudut"""
            n = 28; X = [-w+2*w*i/n for i in range(n+1)]; f = lambda x: lg*(x/w)**2; h = lambda x: max(0, 1-abs(x/w)**2.3)**.75; my = -bw*.35
            def isi(u, x1, x0, m, o, t=0, r=6): P = [(x*u, f(x)+x1*h(x)-my) for x in X]+[(x*u, f(x)-x0*h(x)-my) for x in X[-2:0:-1]]; a.append(tempel(P, 0, Y+my, m, H, o, t, r))
            isi(1.07, at+1.5, bw+1.9, bb, .001, .008); isi(1, at, bw, gl, .0092)
            if lidah: a.append(tempel(oval(w*.56, bw*.27), 0, Y-bw*.70, lid, H, .0098, .005))
            isi(.95, at-.35, gigi, gg, .0108, .004)
            if gigi > bw*.7: a.append(garis([(x*.93, Y+f(x)+(at-gigi)*.5*h(x)-.1) for x in X[2:-2:4]], .0016, mat('#C9BFB2', .5), H, .0150, .3))
            for sg in (1, -1): a.append(garis([(sg*(w+1.0), Y+lg-2.6), (sg*(w+2.5), Y+lg+.2), (sg*(w+1.9), Y+lg+3.0)], .0062, lk, H, .002, .2)); a.append(garis([(sg*11, -13.5), (sg*(w*.55+7.5), -17), (sg*(w+4.6), Y+lg+2.5)], .0050, lk, H, -.0008, .12))
        if mulut == 'senyum': senyum(17.5, 1.0, 8.6, 6.2, 7.0, 0)
        elif mulut == 'tawa': senyum(17.0, 1.6, 18, 3.6, 5.2, 1)
        elif mulut == 'kaget': a += [tempel(oval(8.4, 10.6), 0, Y-6, bb, H, .001, .009), tempel(oval(6.8, 8.9), 0, Y-6, gl, H, .0105), tempel(oval(4.4, 2.8), 0, Y-11, lid, H, .0115, .004)]; turun = 1.0
        elif mulut == 'bingung': a += [garis([(-12, Y-3.2), (-6.5, Y-.6), (-1, Y-2.6), (5, Y-1.8), (11.5, Y+2.2)], .0105, mat('#6E3426', .5), H, .006, .45), tempel([(-6, .4), (0, 1.0), (6, 1.4), (4, -1.6), (0, -2.2), (-4, -1.8)][::-1], 0, Y-5.0, mat('#B9735A', .5), H, .001, .008, 5), garis([(12.8, Y-.4), (14.4, Y+2.4), (13.8, Y+5)], .0055, lk, H, .002, .2)]
        # kumis tipis
        m = mat('#1C1513', .65); R = random.Random(2); lb = mulut in ('senyum', 'tawa'); y0 = -21.6
        for sg in (1, -1):
            kl = lambda x: y0+(.6 if x > 1.5 else -.3)-(.009 if lb else .018)*x*x; X = [1.0+12.0*i/12 for i in range(13)]; tb = lambda x: 1.15*max(0, 1-(max(0, x-3)/10.2)**2)**.7*(.55+.45*min(1, x/3))+.12
            P = [(sg*x, kl(x)+tb(x)-y0) for x in X]+[(sg*x, kl(x)-tb(x)-y0) for x in X[::-1]]; cx = sg*7; a.append(tempel([(p-cx, q) for p, q in P][::-sg], cx, y0, m, H, .0015, .006, 4))
            for i in range(17): x = 1.0+.70*i; a.append(garis([(sg*x, kl(x)+tb(x)+.2), (sg*(x+.7), kl(x)-.1), (sg*(x+1.4), kl(x+1)-tb(x)-.5)], .0036, m, H, .006, .2))

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    EK = dict(senyum=dict(), tawa=dict(mulut='tawa', mata='senang', naik=1.5, kepala_rot=(-4, 0, 0)), kaget=dict(mulut='kaget', mata='lebar', naik=1.5, alis=-.2), bingung=dict(mulut='bingung', lirik=(2.6, 2.6), kepala_rot=(0, 7, 0)))
    for nm in A[1].split(','):
        sk = nm.startswith('songkok_'); n = nm.removeprefix('songkok_'); reset(); vw = bpy.context.scene.view_settings
        if n == 'poster':
            depan(); dunia_('#A9C4EA', .50); vw.exposure = -.05; x, y = -2.0, -3.0
            I = Ilham((x, y, 0), 4, 1.5, sk); I.pose(mulut='tawa', mata='buka', ki=(-.33, -.60, 1.12), siku_ki=(-1, 0, -.4), jempol_ki=(0, 0, 1), ka=(.36, -.22, 1.28), siku_ka=(.8, .3, -1), bentuk_ka='damai', jempol_ka=(-1, 0, .1), bentuk_ki='ponsel', kepala_rot=(-9, 6, -5), condong=(3, 3, 0))
            l = bpy.data.lights.new('s', 'SUN'); l.energy = 4.2; l.color = lin('#FFC58A'); l.angle = math.radians(2); o = link('s', l); o.rotation_euler = Vector((-6, -3.5, -5)).to_track_quat('-Z', 'Y').to_euler()
            lampu_area((x-1.6, y-2.6, 5.8), 1.8, 230, '#FFE4C4', (x, y, 2.3)); lampu_area((x+2.4, y+1.6, 4), 1, 150, '#FFC083', (x, y, 2.5)); c = camera((x-.02, y, 2.36), 3.5, 2, 16.5, 36); c.rotation_euler.rotate_axis('Z', math.radians(4)); c.data.dof.use_dof = True; c.data.dof.focus_object = empty((x, y-.45, 2.4)); c.data.dof.aperture_fstop = 1.1
            for q in bpy.data.objects:
                if q.type == 'LIGHT' and q.data.type == 'AREA' and q.location.y < y+1: q.visible_glossy = False       # lampu tidak memantul di papan nama
            render(os.path.abspath(f'{A[0]}/{nm}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#D6DEE8', power=1.45, fill=.55); w, h = 800, 1200
        if n == 'banding':
            Ilham((.50, 0, 0), -6, songkok=sk).pose(ka=(.52, -.20, 1.30), siku_ka=(.6, 0, -1), bentuk_ka='buka', jempol_ka=(-1, 0, 0), kepala_rot=(0, 4, 4)); D = Tokoh('dio', (-.50, 0, 0), 6); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.06, .68), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)); camera((.04, 0, 1.09), 9, 0, 4, 126); w = 1200
        elif n in ('badan', 'samping', 'belakang'): Ilham(rot={'samping': 90, 'belakang': 180}.get(n, 0), songkok=sk).pose(); camera((0, 0, 1.09), 9, 0, 4, 126)
        elif n == 'serong': Ilham(rot=32, songkok=sk).pose(); camera((0, 0, 1.74), 8, 0, 2, 245); h = 800
        else: Ilham(songkok=sk).pose(**EK[n]); camera((0, 0, 1.74), 8, 0, 2, 245); h = 800
        render(os.path.abspath(f'{A[0]}/{nm}.png'), round(w*k), round(h*k), spp)
