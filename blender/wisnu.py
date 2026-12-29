"""Pak Wisnu, sang bos: berwibawa dan tenang, agak gemuk sedikit, bahu lebar, kemeja putih rapi tanpa dasi, manset berkancing logam, jam mewah di tangan kanannya (kiri layar). Setinggi Dio. Tokoh kartun, bukan potret.
  from wisnu import Wisnu, EKSPRESI;  W = Wisnu(loc, rot, skala);  W.pose(**EKSPRESI['senyum'], ki=..., ...)      # skala sama dengan Dio
Memakai kerangka Tokoh/Dio seperti iqbal.py: selama dibangun, bagian di modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'tenang' (bawaan, senyum tipis tertutup), 'senyum' (gigi), 'tawa', 'o' (kaget), 'serius', dan mulut lain milik Tokoh. mata: 'buka', 'lebar', 'sipit', 'senang'.
pose khas: W.pose(**POSE['tegak' | 'jam' | 'sedekap' | 'arahan']); bawaan = tegak.
bentuk tangan: 'santai' (bawaan), 'kepal', 'buka', 'jempol', 'tunjuk'.
python wisnu.py <folder> <badan,tegak,samping,belakang,wajah,wajah34,tenang,senyum,tawa,kaget,serius,sedekap,arahan,banding,jempol,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, spv, tokoh; from dio import *
KULIT, HITAM, PUTIH = '#D9A277', '#14100F', '#F8F9FB'
WISNU = dict(kulit=KULIT, baju=PUTIH, celana='#23262F', sol='#0C0E13', sepatu='#15171C', rambut=HITAM, lengan='pendek', nama='WISNU', uj=.84, lis=PUTIH, jahit='#2B2F39')
BADAN_ = [(.60, .244, .184), (.635, .266, .196), (.72, .286, .204), (.84, .286, .203), (.98, .288, .201), (1.09, .275, .182), (1.16, .206, .148), (1.215, .124, .116)]
EKSPRESI = dict(tenang={}, senyum=dict(mulut='senyum', mata='buka', naik=.8), tawa=dict(mulut='tawa', mata='senang', naik=2), kaget=dict(mulut='o', mata='lebar', alis=-.3, naik=2.5), serius=dict(mulut='serius', mata='buka', alis=.12, naik=-1.4))
POSE = dict(tegak={}, jam=dict(ki=(-.075, -.435, .955), siku_ki=(-1, .05, -.75), jempol_ki=(0, .15, 1), bentuk_ki='santai', ka=(.085, -.335, .885), siku_ka=(1, .05, -.75), jempol_ka=(0, .15, 1), bentuk_ka='santai'),
            sedekap=dict(ki=(.070, -.375, .975), siku_ki=(-1, -.9, -.5), jempol_ki=(0, .2, 1), bentuk_ki='santai', ka=(-.080, -.290, .850), siku_ka=(1, -.7, -.5), jempol_ka=(0, .2, 1), bentuk_ka='santai', rentang=1.3),
            arahan=dict(ki=(-.60, -.30, 1.17), siku_ki=(-.3, .3, -1), jempol_ki=(0, 0, 1), bentuk_ki='tunjuk', condong=(-1, 0, 0), lirik=(-2.5, 0), kepala_rot=(-3, 0, -12)))
g1_ = lambda x, w: math.exp(-(x/w)**2)

def kepala_(az, el, o=0):
    """wajah lebar agak bulat: pipi berisi, rahang lebar lembut, dagu pendek, hidung sedang"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.36; A = (az+180) % 360-180; B = abs(A)
    lebar = .940+.048*g1_(z+.42, .30)-.030*ss(.30, .95, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/(1.125 if z > 0 else 1.045))**p)**(1/p)+.034*g1_(A, 14)*g1_(el+53, 9)-.010*g1_(A, 20)*g1_(el+41, 5)     # dagu, lekuk di bawah bibir
    if B < 80:
        r += .030*g1_(B-38, 18)*g1_(el+25, 14)+.012*g1_(B-19, 12)*g1_(el-14, 6)                       # pipi, tulang alis
        r += .116*g1_(A, 5.3)*g1_(el+10.2, 4.8)+.048*g1_(A, 3.7)*g1_(el-1, 8)+.054*g1_(B-7.0, 3.0)*g1_(el+12, 3.3)     # hidung, cuping
        r -= .009*g1_(B-(15+.24*max(0, -el-12)), 2.6)*ss(-9, -15, el)*ss(-34, -26, el)                # lipatan senyum halus
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- baju
def lipatan_(a, z):
    """kain dimasukkan ke celana: tarikan ketiak, tarikan di perut, kerut kecil di atas sabuk"""
    A = abs((a+pi) % (2*pi)-pi); w = 0
    for a0, z0, k, t, l in ((1.05, .985, .30, .0062, .34), (1.18, .915, .36, .0050, .32), (1.32, .845, .30, .0036, .30), (2.05, .97, -.28, .0060, .34), (1.92, .89, -.30, .0048, .32), (2.45, .83, -.16, .0036, .40)): w += t*g1_(z-z0-k*(A-a0)*.45, .014)*g1_(A-a0, l)
    for z0, k, t in ((.735, .07, .0030), (.815, -.06, .0028)): w += t*g1_(z-z0-k*(A-.15), .013)*ss(.14, .34, A)*ss(1.0, .42, A)
    b = ss(.715, .625, z)*ss(.16, .32, A); w += b*.0046*(S(A*19+2.0*S(A*3.1))*.6+S(A*31+1.3)*.4)                       # kerut masuk ke pinggang
    return w

def helai_(B, A, f0, f1, m, k=10, t=.007, gembung=.020):
    n = len(A)-1; vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*gembung*S(pi*j/k) for j in range(k+1) for a in A]
    o = luar(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180)); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .002; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = 1.0; return o

def luar(o):
    """arahkan permukaan lembaran terbuka ke luar badan supaya warnanya sama dengan kemeja"""
    me = o.data; n = sum(1 if q.normal.x*q.center.x+q.normal.y*q.center.y > 0 else -1 for q in me.polygons)
    if n < 0: me.flip_normals()
    return o

def kancing_(p, B, r=.0112):
    m, l = mat('#F1ECE2', .22, 0, .7), mat('#9AA1AD', .6); ball(r, p, m, B, 3, (1, .42, 1)); [ball(.0016, p+Vector((x*.0030, -r*.42, y*.0030)), l, B, 2) for x in (1, -1) for y in (1, -1)]

def baju_(s):
    """kemeja putih polos: kerah bertumpuk, belahan kancing, saku, jahitan; dimasukkan ke celana bahan bersabuk"""
    B = s.badan; put = kain(PUTIH); put.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = 0; put.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .46; put.node_tree.nodes['Bump'].inputs['Strength'].default_value = .09; ab = mat('#C3C9D3', .7); jh = mat('#C9CED8', .7); gr = lambda P, r=.0016, m=ab: selang(P, [r]*len(P), m, B, 2)
    cyl(.100, .20, (0, .004, 1.14), s.k, B, 0, n=48); s.patch(lambda z: (-.42*(z-1.150)/.060, .42*(z-1.150)/.060), 1.151, 1.214, s.k, .007)              # leher tebal, bukaan kerah
    n = 64; tegak_ = [.24+(2*pi-.48)*i/n for i in range(n+1)]; A = [.17+(2*pi-.34)*i/n for i in range(n+1)]
    atas = lambda a, r, h=0: Vector((r*1.03*S(a), -r*Co(a)+.004, 1.252+h+.014*(1-Co(a))/2))
    helai_(B, tegak_, lambda a: atas(a, .112, -.002), lambda a: s.torso(a, 1.178, .004), put, 5, .006, .004)                                             # kaki kerah
    def bawah(a):
        d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-.17)/.72); return s.torso(g*(.40+(max(d, .40)-.40)*u if d < .89 else d), 1.082+.094*u**.8, .034-.014*u)
    helai_(B, A, lambda a: atas(a, .118), bawah, put)                                                                                                     # daun kerah
    lp = lambda a, j: (lambda p, q: p.lerp(q, j)+(p-Vector((0, .004, p.z))).normalized()*(.020*S(pi*j)+.0050))(atas(a, .118), bawah(a))
    jahit([lp(a, .88) for a in A[1:-1]], jh, B, .0012, .008, .005)
    for q, d in ((0, .045), (-1, -.045)): jahit([lp(A[q]+d, .10+.78*i/10) for i in range(11)], jh, B, .0012, .008, .005)
    # belahan kancing
    luar(s.patch(lambda z: (-.082, .082), .612, 1.150, put, .0055, 6, 40))
    for a in (-.084, .084): gr([s.torso(a, .614+.534*i/30, .0050) for i in range(31)], .0013); jahit([s.torso(a*.74, .616+.530*i/30, .0060) for i in range(31)], jh, B, .0011, .008, .005)
    for z in (.665, .752, .839, .926, 1.013, 1.100): q = s.torso(0, z, .0085); kancing_(q, B); gr([q+Vector((0, .0022, h)) for h in (-.016, .016)], .0011)
    # saku di dada kanan layar
    K = [(.36, .985), (.36, .892), (.60, .868), (.84, .892), (.84, .985)]; tepi = lambda k, o: [s.torso(.60+(K[i][0]+(K[(i+1) % 5][0]-K[i][0])*j/8-.60)*k, .93+(K[i][1]+(K[(i+1) % 5][1]-K[i][1])*j/8-.93)*k, o) for i in range(5) for j in range(8)]
    vs = [s.torso(.60, .93, .0062)]+[p for k in (.33, .66, 1) for p in tepi(k, .0062)]; luar(mesh(vs, [(0, 1+i, 1+(i+1) % 40) for i in range(40)]+[(1+40*k+i, 1+40*(k+1)+i, 1+40*(k+1)+(i+1) % 40, 1+40*k+(i+1) % 40) for k in range(2) for i in range(40)], put, B, 180))
    L = tepi(1, .0048); gr(L+L[:1], .0017); jahit(tepi(.93, .0074)[:33], jh, B, .0011, .008, .005); gr([s.torso(.36+.48*i/14, .965, .0072) for i in range(15)], .0011)
    # jahitan bahu, punggung, sisi
    gr([s.torso(1.30+(2*pi-2.6)*i/50, 1.112, .0026) for i in range(51)], .0013); jahit([s.torso(1.30+(2*pi-2.6)*i/50, 1.105, .0032) for i in range(51)], jh, B, .0010, .008, .005)
    for sg in (1, -1): gr([s.torso(sg*(.70+.85*u), 1.150-.012*S(pi*u), .0030) for u in (i/14 for i in range(15))], .0012); gr([s.torso(sg*1.62, .62+.36*i/16, .0022) for i in range(17)], .0011)
    for q in (.10, -.10): gr([s.torso(pi+q-q*.25*i/20, 1.108-.47*i/20, .0022) for i in range(21)], .0011)                 # lipatan punggung
    # pinggang celana, sabuk kulit, gesper perak, saku miring, belahan depan
    cel = kain(WISNU['celana'], .8, 500, .12); tua = mat('#14161C', .8); sb = mat('#17110E', .34, 0, .35); pk = mat('#C9CED6', .20, .95); N = 88
    f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.86, S(a)), -ry*math.copysign(abs(Co(a))**.86, Co(a)), z))
    R = [(.249, .188, .626), (.250, .188, .59), (.246, .174, .552), (.238, .150, .510), (.208, .122, .474), (.10, .05, .460)]; mesh([f(*r, 2*pi*i/N) for r in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], cel, B, 180)
    o = mesh([f(.254, .192, z, 2*pi*i/N) for z in (.583, .627) for i in range(N)], [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], sb, B, 60); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .011; q.offset = 1
    [jahit([f(.2652, .2032, z, 2*pi*i/N) for i in range(N+1)], mat('#4A3A30', .7), B, .0009, .007, .005) for z in (.588, .622)]
    y = -.206; [box((w, .012, h), (x, y, z), pk, B, .0035) for w, h, x, z in ((.074, .0095, 0, .5795), (.074, .0095, 0, .6215), (.0095, .0515, -.0325, .5795), (.0095, .0515, .0325, .5795))]; box((.040, .010, .006), (.010, y-.002, .602), pk, B, .002)
    for a in (.55, -.55, 1.35, -1.35, 2.4, -2.4): q = f(.264, .202, .574, a); box((.017, .012, .062), q, cel, B, .003, (0, 0, math.degrees(math.atan2(S(a)*.202, Co(a)*.264))))
    def ping(z, a, o=.0012): i = next((i for i in range(len(R)-1) if R[i+1][2] <= z), 0); u = (R[i][2]-z)/(R[i][2]-R[i+1][2]); return f(R[i][0]+(R[i+1][0]-R[i][0])*u+o, R[i][1]+(R[i+1][1]-R[i][1])*u+o, z, a)
    for sg in (1, -1): selang([ping(.575-.060*u, sg*(.62+.42*u)) for u in (i/12 for i in range(13))], [.0020]*13, tua, B, 2)
    selang([ping(.578-.075*u, .05*(1-u)) for u in (i/10 for i in range(11))], [.0018]*11, tua, B, 2)

# -------------------------------------------------------------------- rambut
GARIS_ = [(0, 37.5), (14, 38), (27, 37.5), (37, 34), (45, 26), (51, 16), (56, 7), (62, 2), (68, -5), (73, -13), (78, -14), (84, 1), (92, 6), (100, -1), (108, -14), (120, -27), (140, -35), (180, -37)]
batas_ = lambda az: kurva(GARIS_, abs((az+180) % 360-180))

def pudar_():
    """potongan samping tipis: warna kulit menyatu ke hitam lewat warna titik"""
    m = bpy.data.materials.new('pudar_w'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; v = t.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'pudar'; t.links.new(v.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55; b.inputs['Coat Weight'].default_value = .05; return m

def rambut_(s):
    """pendek rapi: samping tipis memudar, atas lebih panjang disisir ke atas lalu ke samping (kanan layar)"""
    H = s.kpl; hit = mat(HITAM, .42, 0, .10); hit2 = mat('#231B18', .48, 0, .08); R = random.Random(21); N, K = 480, 110; vs, W = [], []; rg = lambda x: 1-(1-abs(S(x)))**2
    def posisi(az, el): a, e = math.radians(az), math.radians(el); return S(a)*Co(e), -Co(a)*Co(e), S(e)
    def atas(az, el): A = abs((az+180) % 360-180); return ss(20, 50, el) if A > 60 else ss(20+(1-ss(38, 60, A))*-60, 50-(1-ss(38, 60, A))*60, el)
    def tebal(az, el, u):
        x, y, z = posisi(az, el); at = atas(az, el); c = x*1.0-y*.50; dp = ss(.45, -.75, y)
        t = .012+at*(.068+.040*dp*(1-.30*ss(.30, .70, abs(x-.08)))+.010*g1_(x-.22, .30)*dp)
        return t+ss(.02, .22, u)*(at*(.0090*(rg(c*15+.8*S(y*4+x*2))-1)+.0032*(rg(c*47+S(y*7))-1))+(1-at)*.0016*(rg(math.radians(az*19+30*S(math.radians(el*5))))-1))
    tp = lambda az, el, u: tebal(az, el, u)*max(0, 1-u**12)**.55-.003*u**20
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = -180+360*i/N; e0 = batas_(az); el = 90-(90-e0)*u; vs.append(kepala_(az, el, tp(az, el, u))); W.append((az, el, e0))
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], pudar_(), H, 180, 1e-5); at = o.data.color_attributes.new('pudar', 'FLOAT_COLOR', 'POINT'); c0, c1 = lin(KULIT), lin(HITAM)
    for v in o.data.vertices:
        c = v.co.normalized(); az, el = math.degrees(math.atan2(c.x, -c.y)), math.degrees(asin(c.z)); A = abs(az); e0 = batas_(az); f = .46+.54*ss(-2, 30, el-e0) if A > 48 else 1; f = f+(1-f)*ss(18, 40, el); f = cl(f+R.uniform(-.05, .05)*(f < .98)); at.data[v.index].color = (*[p+(q-p)*f**.6 for p, q in zip(c0, c1)], 1)
    def lok(Q, w, m, t=.55):
        n = len(Q); G = 8; vv = []
        for i, q in enumerate(Q):
            T = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = (q-T*q.dot(T)).normalized(); Bn = T.cross(N_); u = i/(n-1); f = w*(S(pi*min(1, .10+.62*u))**.8 if u < .65 else (S(pi*.503)**.8)*(1-((u-.65)/.35)**2.2))+.0004; vv += [q+Bn*f*Co(2*pi*g/G)+N_*f*t*S(2*pi*g/G) for g in range(G)]
        mesh(vv, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, H, 180)
    def alir(az, el, L, w, m, naik, sm=.55, ujung=0):
        """gumpalan mengikuti arah sisir; naik = seberapa menonjol, ujung = ujung terangkat"""
        p = Vector(posisi(az, el)); Q = []; n = 16
        for i in range(n+1):
            a_, e_ = math.degrees(math.atan2(p.x, -p.y)), math.degrees(asin(p.z)); e0 = batas_(a_); u = i/n
            if e_ < e0+.5: break
            Q.append(kepala_(a_, e_, tp(a_, e_, (90-e_)/(90-e0))+naik*S(pi*min(1, u*1.05+.05))+ujung*u*u-.0015)); D = Vector((sm, 1, .35)) if atas(a_, e_) > .5 else Vector((.12*(1 if p.x > 0 else -1), .8, -.8))
            D = D-p*D.dot(p); p = (p+D.normalized()*L/n).normalized()
        if len(Q) > 6: lok(Q, w, m)
    for i in range(30): az = -44+88*i/29+R.uniform(-1, 1); alir(az, batas_(az)+R.uniform(.9, 3.5), R.uniform(.55, .85), R.uniform(.014, .021), hit, R.uniform(.010, .020), .55+R.uniform(-.12, .12), R.uniform(.0, .012))                # baris depan
    for i in range(26): az = -42+84*i/25+R.uniform(-1.5, 1.5); alir(az, batas_(az)+R.uniform(7, 14), R.uniform(.5, .8), R.uniform(.011, .018), hit if i % 4 else hit2, R.uniform(.012, .022), .55+R.uniform(-.15, .15), R.uniform(.004, .018))
    for i in range(210):                                                                                       # mahkota
        q = R.uniform(0, 1)**.5*.80; t = R.uniform(0, 2*pi); x, y = q*Co(t), q*S(t); z = math.sqrt(1-x*x-y*y); az, el = math.degrees(math.atan2(x, -y)), math.degrees(asin(z))
        if el > batas_(az)+8 and atas(az, el) > .8: alir(az, el, R.uniform(.28, .55), R.uniform(.006, .015), hit if R.random() > .15 else hit2, R.uniform(.004, .012), .55+R.uniform(-.2, .2), R.uniform(-.004, .012))
    for i in range(260):                                                                                      # helai halus
        az = R.uniform(-46, 46); e = batas_(az)+R.uniform(2, 30); alir(az, e, R.uniform(.4, .9), R.uniform(.0022, .0042), hit2 if i % 3 else hit, R.uniform(.010, .020), .55+R.uniform(-.15, .15), R.uniform(0, .010))
    sp1, sp2 = mat('#5B3D2D', .7), mat('#33231C', .6)
    for i in range(1500):                                                                                      # rambut samping dan belakang: pendek, rapat, memudar ke bawah
        az = R.choice((-1, 1))*180*(1-R.random()*.68); e0 = batas_(az); e = e0+4+R.random()**.8*56; q = e-e0
        if atas(az, e) < .75: alir(az, e, R.uniform(.07, .11)+.0016*q, R.uniform(.0020, .0036), sp1 if q < 9+R.uniform(-3, 3) else sp2 if q < 19+R.uniform(-4, 4) else hit, .0030+.00006*q, 0, .0015)

# -------------------------------------------------------------------- kepala dan wajah
def kepala_wisnu(s):
    H, k = s.kpl, s.k; dl = mat('#B97C55', .7); k.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0
    for sg in (1, -1):                                                                                         # telinga: daun, lekuk, lingkar luar-dalam, tragus, cuping
        ball(.104, kepala_(sg*91, -5, .006), k, H, 4, (.42, .74, 1.06)); ball(.062, kepala_(sg*86, -3, .032), dl, H, 3, (.30, .58, 1.0)); ball(.040, kepala_(sg*90, -17.5, .020), k, H, 3, (.62, .85, 1.0)); ball(.020, kepala_(sg*82, -6, .036), k, H, 3, (.7, .8, 1.2))
        T = lambda L, r: (lambda P: selang(P, [r*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H))(catmull([kepala_(sg*b, e, .042+h) for b, e, h in L], 7))
        T(((83, 1, -.012), (87, 9.5, .006), (94, 9.5, .013), (99.5, 1, .011), (99, -8, .007), (95, -17, .003), (89, -21, -.006)), .0135); T(((88, 5, .001), (93, 4, .008), (95, -3, .008), (92, -10, .004), (87, -12.5, -.002)), .0085)
        tempel(oval(1.7, .8, 16), sg*3.4, -14.9, mat('#8A5236', .8), H, .002, .0005, 2)
    # warna kulit: rona pipi, bayangan kumis dan jenggot sangat tipis
    h = next(o for o in H.children if o.type == 'MESH' and len(o.data.vertices) > 60000); at = h.data.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT'); a, b, c = lin(KULIT), lin('#D9694F'), lin('#5B4338')
    R = random.Random(5)
    for v in h.data.vertices:
        p = v.co.normalized(); A, E = abs(math.degrees(math.atan2(p.x, -p.y))), math.degrees(asin(p.z)); u = .20*math.exp(-((A-38)/10)**2-((E+17)/7.5)**2)+.10*math.exp(-(A/7)**2-((E+11)/5)**2)
        w = (.55+.9*R.random())*(.34*g1_(E+21.5, 2.8)*ss(15, 8, A)*(1-.45*g1_(A, 1.8))+.26*g1_(E+47, 7)*ss(30, 10, A)+.09*g1_(E+42, 12)*ss(66, 40, A)*ss(16, 26, A)); q = [x+(y-x)*u for x, y in zip(a, b)]; at.data[v.index].color = (*[x+(y-x)*w for x, y in zip(q, c)], 1)
    m = k.copy(); q = m.node_tree; n = q.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'rona'; q.links.new(n.outputs[0], q.nodes['Principled BSDF'].inputs['Base Color']); h.data.materials[0] = m
    rambut_(s)

def mata_(s, sg, jenis, lirik, X=20.5, Y=.5):
    """mata sipit memanjang: kelopak atas berisi, bulu mata, sudut luar sedikit naik"""
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo, r = {'buka': (11.4, 4.7, 3.2, 5.0), 'lebar': (11.8, 9.0, 7.4, 4.9), 'sipit': (11.2, 2.8, 2.0, 4.6)}[jenis]; q = dio.KELOPAK[0]; up, lo = up*q, lo*q
    f = lambda x: max(0, 1-abs(x/rx)**2.3)**.68; U = lambda x: sg*x/rx; hi = lambda x: up*f(x)+.7*U(x); lw = lambda x: -lo*f(x)+.7*U(x); xs = [-rx+2*rx*i/28 for i in range(29)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#F8F4F0', .55), H, .002, .007))
    lx, ly = lirik; cx, cy = max(-4, min(4, lx*.9))-sg*.5, max(-3, min(3, ly*.7))+.5
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.08*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.08, min(hi(x)-.08, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(r, redup('#150C09'), .0095); bulat(r*.84, redup('#40240F'), .0108); bulat(r*.46, redup('#0B0605'), .0121)
    if q > .5: bulat(1.25, mat('#FFFFFF', .2, emit=.8), .0136, 1.6, 1.6 if jenis != 'sipit' else .4, 16); bulat(.6, mat('#FFFFFF', .2, emit=.5), .0136, -1.8, -1.3 if jenis != 'sipit' else -.6, 12)
    # kelopak atas berisi, garis lipatan, garis mata, bulu mata
    kl = mat('#CE9468', .55); cp = lambda x: max(-rx, min(rx, x)); tb = lambda x: (3.0 if jenis != 'lebar' else 1.8)*max(0, 1-(x/(rx*1.10))**4); X_ = [-rx*1.07+2.14*rx*i/24 for i in range(25)]
    vs = [kepala_(sg*X+x, Y+hi(cp(x))-.3+(tb(x)+.5)*v/6, .001+.0135*S(pi*(.12+.88*v/6))**.6*max(0, 1-(x/(rx*1.09))**6)) for v in range(7) for x in X_]; a.append(mesh(vs, [(j*25+i, j*25+i+1, (j+1)*25+i+1, (j+1)*25+i) for j in range(6) for i in range(24)], kl, H, 180))
    a.append(garis([(sg*X+x, Y+hi(cp(x))+tb(x)+.7) for x in (-rx*.86, -rx*.4, 0, rx*.4, rx*.86)], .0036, mat('#B57A53', .7), H, .001, .25))
    a.append(garis([(sg*X+x, Y+hi(cp(x))+.1) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx)], .0088, hit, H, .010, .5)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0034, mat('#7E4A33', .6), H, .006, .3))
    for i in range(5): x = rx*(.50+.115*i); a.append(garis([(sg*(X+x), Y+hi(sg*min(x, rx))+.2), (sg*(X+x+.7), Y+hi(sg*min(x, rx))+.5), (sg*(X+x+1.3), Y+hi(sg*min(x, rx))+.9)], .0024, hit, H, .011, .25))
    if jenis != 'lebar': a.append(garis([(sg*X+x, Y+lw(x)-2.7+(.10*x*x/rx)) for x in (-rx*.7, -rx*.25, rx*.25, rx*.7)], .0036, mat('#BC8259', .7), H, -.0010, .2))

def alis_(s, sg, y, miring, X=21):
    """alis hitam lurus cukup tebal, berhelai"""
    y -= 3.6; m = mat('#15100E', .6); R = random.Random(7+sg); P = [(-12.8, -2.5), (-13.4, .2), (-12.4, 2.5), (-3, 3.1), (6, 3.3), (13.6, .9), (14.8, -.7), (6, -1.0), (-3, -2.1)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    t = math.radians(miring*26-1); c, n = Co(t), S(t); rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n); s.sementara.append(tempel([rot(x, z) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .013, 5))
    for i in range(26):
        x = -11.8+.92*i+R.uniform(-.3, .3); z0 = -1.9+R.uniform(0, 1.4)+.03*(x+13); at_ = lambda x: 2.6-max(0, x-5)*.24; P = [rot(x, min(z0, at_(x)-.4)), rot(x+1.3, min(z0+1.6, at_(x+1.3))), rot(x+3.0, min(z0+2.4, at_(x+3.0)))]; s.sementara.append(garis([(sg*X+u, y+v) for u, v in P], .0040, m, s.kpl, .0145, .25))

def sabit(s, w, naik, tb, u, t0, t1, Y, m, o, tebal=0, n=40, k=8):
    """lembar di antara lengkung bibir atas dan bawah; u, t0, t1 = lebar, tepi atas, tepi bawah"""
    f = lambda x: naik*(abs(x)/w)**1.8; h = lambda x: max(0, 1-abs(x/w)**2.6)**.7; vs = []
    for j in range(k+1):
        for i in range(n+1): x = w*S(pi/2*(-1+2*i/n)); a, b = f(x)+t0*h(x), f(x)-tb*t1*h(x); v = j/k; vs.append(kepala_(x*u, Y+a+(b-a)*v, o+tebal*(S(pi*v)*h(x))**.5))
    s.sementara.append(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, s.kpl, 180))

def redup(col):
    """bahan mata tanpa pantulan lampu, supaya iris tidak tampak keruh; kilau mata digambar sendiri"""
    m = mat(col, .6); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; return m

BIBIR = '#B86E57'
def lesung(s, Y, x=19.5):
    for sg in (1, -1): s.sementara.append(garis([(sg*(x-.6), Y+7), (sg*(x+.9), Y+4.6), (sg*(x+.3), Y+2.0)], .0046, mat('#B97C55', .7), s.kpl, -.001, .15))
def tenang_(s, Y):
    """senyum tipis tenang, mulut tertutup"""
    a, H = s.sementara, s.kpl; m = mat(BIBIR, .5, 0, .05); a.append(tempel([(-10.5, 1.7), (-5.5, 1.5), (-2, 2.3), (0, 1.8), (2, 2.3), (5.5, 1.5), (10.5, 1.7), (5, -.6), (0, -1.0), (-5, -.6)][::-1], 0, Y, m, H, .001, .006, 5))
    a.append(tempel([(-8.5, .7), (-4, -.4), (0, -.8), (4, -.4), (8.5, .7), (5.5, -2.7), (0, -3.9), (-5.5, -2.7)][::-1], 0, Y-.4, m, H, .001, .011, 5)); a.append(garis([(-14, Y+3.5), (-8.5, Y+.5), (0, Y-.8), (8.5, Y+.5), (14, Y+3.5)], .0066, mat('#6B3427', .5), H, .010, .4)); lesung(s, Y-.5, 17.5)
def senyum_(s, Y):
    """senyum sederet gigi"""
    Y -= .5; q = (15, 5.6, 8.0); sabit(s, *q, 1.07, 1.0, 1.17, Y, mat(BIBIR, .5, 0, .05), .001, .008); sabit(s, *q, 1, 0, 1, Y, mat('#54181A', .5), .0088); sabit(s, *q, .95, -.3, .80, Y, mat('#FFFBF4', .25, 0, .4), .0102, .002); gigi_(s, q, Y, -.4, .74, .0128); lesung(s, Y, 20.5)
def gigi_(s, q, Y, t0, t1, o):
    w, naik, tb = q; gg = mat('#D9CFC4', .5); f = lambda x: naik*(abs(x)/w)**1.8; h = lambda x: max(0, 1-abs(x/w)**2.6)**.7
    for x in (-10.4, -7.2, -3.8, 0, 3.8, 7.2, 10.4): s.sementara.append(garis([(x, Y+f(x)+t0*h(x)-.2), (x, Y+f(x)-tb*t1*h(x)+.2)], .0011, gg, s.kpl, o, .8))
def tawa_(s, Y):
    Y += .8; q = (16, 4.4, 16.5); sabit(s, *q, 1.07, 1.1, 1.10, Y, mat(BIBIR, .5, 0, .05), .001, .008); sabit(s, *q, 1, 0, 1, Y, mat('#4A1215', .5), .0088); s.sementara.append(tempel(oval(8.4, 3.5), 0, Y-12.0, mat('#E27080', .45), s.kpl, .0098, .008)); sabit(s, *q, .95, -.3, .34, Y, mat('#FFFBF4', .25, 0, .4), .0104, .003); gigi_(s, q, Y, -.4, .30, .0138); lesung(s, Y, 21)
def kaget_(s, Y):
    a, H = s.sementara, s.kpl; Y -= 4; a.append(tempel(oval(7.8, 8.8), 0, Y, mat(BIBIR, .5, 0, .05), H, .001, .009)); a.append(tempel(oval(6.2, 7.2), 0, Y, mat('#4A1215', .5), H, .0100)); a.append(tempel(oval(4.3, 2.6), 0, Y-4.0, mat('#E27080', .4), H, .0112, .004)); a.append(tempel([(-4.3, .7), (-2.5, 1.5), (0, 1.8), (2.5, 1.5), (4.3, .7), (3.2, -.7), (0, -1.0), (-3.2, -.7)][::-1], 0, Y+4.4, mat('#FFFBF4', .25, 0, .4), H, .0112, .002, 3))
def serius_(s, Y):
    a, H = s.sementara, s.kpl; m = mat(BIBIR, .5, 0, .05); a.append(tempel([(-9.5, .4), (-5, 1.7), (-2, 2.3), (0, 1.8), (2, 2.3), (5, 1.7), (9.5, .4), (4.5, -.7), (0, -.6), (-4.5, -.7)][::-1], 0, Y, m, H, .001, .006, 5))
    a.append(tempel([(-7.5, 0), (0, .3), (7.5, 0), (5, -2.7), (0, -3.5), (-5, -2.7)][::-1], 0, Y-.5, m, H, .001, .011, 5)); a.append(garis([(-12, Y-1.0), (-6.5, Y-.1), (0, Y), (6.5, Y-.1), (12, Y-1.0)], .0068, mat('#6B3427', .5), H, .010, .4))

# -------------------------------------------------------------------- jam tangan
def jam_(s, E, f):
    """jam bundar: rangka logam, muka logam terang, tali kulit gelap berjahit; f = arah telapak pada sumbu Z lokal"""
    a = s.sementara; k = mat('#231A17', .55, 0, .1); pk = mat('#D2D7DE', .20, .95); x = -.030; n = 48; w = .0135; r0, r1 = .0555, .0615; vs = []
    for i in range(n): t = 2*pi*i/n; vs += [Vector((x+dx, r*Co(t), r*S(t))) for dx, r in ((-w, r0), (-w, r1-.0015), (-w*.6, r1), (w*.6, r1), (w, r1-.0015), (w, r0))]
    a.append(mesh(vs, [(6*i+q, 6*i+(q+1) % 6, 6*((i+1) % n)+(q+1) % 6, 6*((i+1) % n)+q) for i in range(n) for q in range(6)], k, E, 40))
    for d in (-1, 1): a.append(dio.jahit([Vector((x+d*w*.72, (r1+.0004)*Co(t), (r1+.0004)*S(t))) for t in (2*pi*i/60 for i in range(61))], mat('#8C7766', .7), E, .0008, .005, .004))
    J = empty((x, 0, -f*.0605), parent=E); J.rotation_euler = (0 if f < 0 else pi, 0, 0); a.append(J); add = a.append                             # +Z J = menjauhi punggung tangan
    add(cyl(.0335, .011, (0, 0, 0), pk, J, .003, n=56)); add(cyl(.0320, .004, (0, 0, .0095), mat('#D9A93A', .18, .95), J, .0012, n=56)); add(cyl(.0278, .0012, (0, 0, .0130), mat('#E9ECF0', .28, .55), J, 0, n=56)); add(cyl(.0045, .009, (0, .0330, .0055), pk, J, .0012, rot=(-90, 0, 0), n=18))
    for y in (.029, -.029): add(box((.022, .012, .009), (0, y, .000), pk, J, .003))
    for t in range(12): c, q = Co(t*pi/6), S(t*pi/6); add(selang([Vector((.0205*c, .0205*q, .0146)), Vector((.0248*c, .0248*q, .0146))], [.0011 if t % 3 else .0017]*2, mat('#8A6418', .22, .9), J, 2))
    for t, l, r in ((2.35, .0135, .0016), (.75, .0195, .0012)): add(selang([Vector((0, 0, .0150)), Vector((l*Co(t), l*S(t), .0150))], [r]*2, mat('#8A6418', .22, .9), J, 2))
    add(ball(.0024, (0, 0, .0150), pk, J, 2))

@contextlib.contextmanager
def jadi_wisnu():
    """ganti sementara bagian Dio dengan bagian Wisnu"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lipatan_, baju=baju_, kepala_dio=kepala_wisnu, mata=mata_, alis=alis_, sepatu=spv.sepatu_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = WISNU
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Wisnu(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with jadi_wisnu(): super().__init__('dio', loc, rot, skala)
        bpy.data.objects.remove(s.pinggul); s.pinggul = None                                           # pinggang celana sendiri di baju_
    def torso(s, a, z, o=0):
        with jadi_wisnu(): p = super().torso(a, z, o)
        p.y -= .050*math.exp(-abs((z-.775)/.185)**2.4)*ss(.590, .70, z)*max(0, Co(a))**.9+.020*g1_(z-1.0, .08)*g1_(abs(a)-.55, .38)*(Co(a) > 0); return p    # perut sedikit berisi, dada
    def pose(s, rentang=1, **k):
        asli = tokoh.sendi; tokoh.sendi = lambda a, b, l1, l2, n: asli(a, b, l1*rentang, l2*rentang, n) if l1 == .27 else asli(a, b, l1, l2, n)          # rentang > 1: lengan sedikit memanjang untuk bersedekap
        try: s.pose_(**k)
        finally: tokoh.sendi = asli
        return s
    def pose_(s, **k):
        with jadi_wisnu(): super().pose(**{**dict(ki=(-.415, -.07, .665), siku_ki=(-1, .25, .1), jempol_ki=(.62, -.80, 0), bentuk_ki='santai', kaki_ki=(-.155, 0, 0), kaki_ka=(.155, 0, 0), arah_ki=(0, 0, -16), arah_ka=(0, 0, 16), condong=(-2.5, 0, 0), kepala_rot=(-3, 0, 0), ka=(.415, -.07, .665), siku_ka=(1, .25, .1), jempol_ka=(-.62, -.80, 0), bentuk_ka='santai'), **k})
        for o in s.sementara:                                                                          # lengan lebih tebal
            if o.type == 'CURVE' and o.parent == s.badan and o.data.bevel_depth == 1: o.data.bevel_depth = 1.08
        L = [o for o in s.sementara if o.type == 'CURVE' and o.parent == s.akar and o.data.bevel_depth == 1]
        for o in L:                                                                                    # paha sedikit lebih tebal, garis setrika ikut
            P = o.data.splines[0].points
            if len(P) == 60:
                for i, q in enumerate(P): q.radius *= 1.07+.11*math.exp(-(i/13)**2)
                paha = P
            elif len(P) == 44:
                for i, q in enumerate(P): q.co.y = paha[6+i].co.y-paha[6+i].radius-.0004
        for o in [o for o in s.sementara if o.type == 'CURVE' and o.parent == s.akar and o.data.bevel_depth < .01]: s.sementara.remove(o); bpy.data.objects.remove(o)     # jahitan samping kasar tidak dipakai di celana bahan
        return s
    def wajah(s, mulut='tenang', mata='buka', alis=.05, **k):
        m = dict(tenang=tenang_, senyum=senyum_, tawa=tawa_, o=kaget_, serius=serius_, datar=serius_).get(mulut); super().wajah(mulut='' if m else mulut, mata=mata, alis=alis, **k)
        if m: m(s, -30)
    def tangan(s, p, d, up, bentuk, sg):
        """jari beruas dengan kuku; telapak menghadap ke arah yang benar untuk tangan kiri dan kanan. Sumbu lokal: X lengan, Y jempol, Z*f telapak"""
        d = Vector(d).normalized(); up = Vector(up); up = (up-d*up.dot(d)).normalized(); n = d.cross(up); f = 1 if sg > 0 else -1
        E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, up, n)).transposed().to_4x4(); a = s.sementara; a.append(E); k = s.k; add = a.append; kk = mat('#EDC3A3', .3, 0, .4)
        def ruas(P, r0, r1, kuku=True):
            """jari dari titik-titik sendi (x, y, ke telapak)"""
            P = [Vector((x, y, z*f)) for x, y, z in P]; C = catmull(P, 6); u = (C[-1]-C[-2]).normalized(); m = len(C); Q = C+[C[-1]+u*r1*S(pi/2*i/6) for i in range(1, 7)]; add(selang(Q, [r0+(r1-r0)*i/(m-1) for i in range(m)]+[max(.0008, r1*Co(pi/2*i/6)) for i in range(1, 7)], k, E, 6)); return u, C[-1]
        def kuku_(u, q, r, b):
            b = (b-u*b.dot(u)).normalized(); o = ball(r*.80, (0, 0, 0), kk, E, 3); o.matrix_local = Matrix.Translation(q+b*r*.74+u*r*.10) @ Matrix((u, b.cross(u), b)).transposed().to_4x4() @ Matrix.Diagonal((1.05, .82, .42, 1)); add(o)
        def jari(y, sd, pj, r=.0225, buka=0, x0=.092, z0=-.004):
            """sd = sudut tiap ruas (derajat, 0 = lurus, + = menekuk ke telapak)"""
            q = Vector((x0, y, z0)); P = [q.copy()]; c = math.radians(buka)
            for t, l in zip(sd, pj): t = math.radians(t); q = q+Vector((Co(t)*Co(c), Co(t)*S(c), S(t)))*l; P.append(q.copy())
            u, e = ruas(P, r, r*.86); t = math.radians(sd[-1]); kuku_(u, e, r*.86, Vector((S(t), 0, -f*Co(t))))
        add(ball(.0545, (.004, 0, 0), k, E, 4, (1.25, 1, 1))); add(ball(.074, (.052, 0, 0), k, E, 4, (1.08, .98, .66))); add(ball(.034, (.040, .036, f*.018), k, E, 3, (1.25, .9, .9))); YY = (.042, .0145, -.0135, -.040); LL = (.95, 1.05, 1.0, .82); R_ = (.0228, .0232, .0228, .0208)
        [add(ball(.0205, (.096, y, -f*.016), k, E, 3)) for y in YY]                                                                # buku jari
        fist = lambda y, l, r: jari(y, (62, 152, 222), (.040*l, .044*l, .026*l), r)
        if bentuk == 'buka': [jari(y, (2, 8, 14), (.044*l, .036*l, .026*l), r, b) for y, l, r, b in zip(YY, LL, R_, (13, 3, -7, -19))]; u, e = ruas([(.030, .045, .010), (.062, .086, .014), (.092, .118, .014)], .0270, .0222); kuku_(u, e, .0222, Vector((0, 0, -f)))
        elif bentuk == 'santai': [jari(y, (16+4*i, 44+5*i, 72+5*i), (.042*l, .036*l, .024*l), r) for i, (y, l, r) in enumerate(zip(YY, LL, R_))]; u, e = ruas([(.028, .044, .012), (.064, .066, .026), (.100, .066, .040)], .0270, .0218); kuku_(u, e, .0218, Vector((0, 1, -f*.5)))
        else:
            for i, (y, l, r) in enumerate(zip(YY, LL, R_)):
                if i == 0 and bentuk == 'tunjuk': jari(y, (2, 5, 8), (.046, .040, .028), r)
                else: fist(y, l, r)
            if bentuk == 'jempol': u, e = ruas([(.036, .038, .010), (.044, .088, .008), (.042, .134, .004)], .0285, .0245); kuku_(u, e, .0245, Vector((0, 0, -f)))
            else: u, e = ruas([(.034, .044, .020), (.074, .052, .052), (.104, .022, .070)], .0265, .0222); kuku_(u, e, .0222, Vector((.35, .3, f)))
        s.manset_(E, f, sg); return E
    def manset_(s, E, f, sg):
        add = s.sementara.append
        # manset kemeja: dua lapis, jahitan, kancing
        pt = dio.kain(PUTIH); G = 44; x0, x1 = -.128, -.056; r0, r1 = .0915, .0868; vs = []
        Pf = [(x0-.004, r0-.010), (x0, r0), (x0+.006, r0+.0015), ((x0+x1)/2, (r0+r1)/2+.0015), (x1-.004, r1+.0012), (x1, r1-.001), (x1, r1-.007), (x1-.030, r1-.009)]
        for x, r in Pf: vs += [Vector((x, r*Co(2*pi*i/G), r*S(2*pi*i/G))) for i in range(G)]
        add(mesh(vs, [(j*G+i, j*G+(i+1) % G, (j+1)*G+(i+1) % G, (j+1)*G+i) for j in range(len(Pf)-1) for i in range(G)], pt, E, 40)); jt = mat('#C9CED8', .7)
        for x, r in ((x0+.009, r0+.0018), (x1-.008, r1+.0016)): add(dio.jahit([Vector((x, r*Co(2*pi*i/60), r*S(2*pi*i/60))) for i in range(61)], jt, E, .0011, .008, .005))
        t = math.radians(-128); r = (r0+r1)/2+.003; kc = Vector(((x0+x1)/2, r*Co(t), f*r*S(t))); u = Vector((0, Co(t), f*S(t))); lg = mat('#D8DCE2', .16, .95)
        for h, q, m in ((.000, .0135, lg), (.0045, .0095, mat('#1B2A4A', .12, .2, .8))): o = ball(q, (0, 0, 0), m, E, 3); o.matrix_local = Matrix.Translation(kc+u*h) @ u.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((1, 1, .42, 1)); add(o)
        if sg < 0: jam_(s, E, f)

def kantor():
    """latar kantor pimpinan saat senja: dinding kayu, jendela kota, meja besar, kursi kulit; lampu tepi hangat. Tanpa tulisan jabatan"""
    import ruang as RG; R = random.Random(4); X, Y = 5.2, 5.6; RG.dunia_('#5C6E94', .20); emas = mat('#D9A441', .25, .85); kulit_ = mat('#2A1B15', .38, 0, .3); ky, kt = mat('#4A2C1B', .42, 0, .3), mat('#2E1A10', .5, 0, .2)
    RG.kayu_(-X, X, -7, Y, -.03, 3, .34, ('#4B3022', '#553728', '#432A1D', '#5E3E2D')); box((4.6, 3.6, .02), (0, .2, 0), mat('#27324A', .95), None, .005); box((4.3, 3.3, .022), (0, .2, 0), mat('#31405E', .95), None, .005)
    box((2*X, .2, 6.4), (0, Y+.1, 0), kt, None, 0)
    for i in range(26): x = -.95+.235*i; box((.13, .10, 6.2), (x, Y-.04, 0), ky, None, .012)                       # bilah kayu
    # jendela kota senja di kiri layar
    a_, b_, c_ = (lin(q) for q in ('#F0985A', '#8A6C9A', '#2F3E72')); hx = lambda c: '#'+''.join('%02X' % round(255*(v*12.92 if v <= .0031308 else 1.055*v**(1/2.4)-.055)) for v in c)
    for i in range(40): v = i/39; q = [x+(y-x)*v*2 for x, y in zip(a_, b_)] if v < .5 else [x+(y-x)*(v*2-1) for x, y in zip(b_, c_)]; RG.tegak(-X, -1.25, .35+5.65*i/40, .35+5.65*(i+1)/40, Y-.03, mat(hx(q), .9, emit=.45))
    x = -X
    while x < -1.4:
        w, h = R.uniform(.35, .7), R.uniform(1.0, 3.3); w = min(w, -1.25-x); box((w-.03, .02, h), (x+w/2, Y-.07, .35), mat(R.choice(('#1E2542', '#262E52', '#19203A')), .8), None, 0)
        for a in range(int(w/.13)):
            for b in range(int(h/.2)):
                if R.random() < .45: box((.055, .01, .085), (x+.08+.13*a, Y-.086, .42+.2*b), mat('#FFD48A', .5, emit=R.choice((1.2, 2.0))), None, 0)
        x += w
    for q in (-X, -3.9, -2.6, -1.27): box((.08, .14, 5.8), (q, Y-.12, .3), mat('#15171C', .35, .5), None, .01)
    for z in (.3, 3.3, 5.95): box((X-1.22, .14, .08), ((-X-1.25)/2, Y-.12, z), mat('#15171C', .35, .5), None, .01)
    # rak di kanan layar dengan cahaya hangat
    for i, z in enumerate((1.45, 2.45, 3.45, 4.45)):
        box((2.5, .46, .07), (2.95, Y-.32, z), kt, None, .01); box((2.4, .03, .02), (2.95, Y-.12, z-.03), mat('#FFC57A', .5, emit=5), None, 0); x = 1.85
        if i == 3: continue
        while x < 3.95:
            if R.random() < .72: w, h = R.uniform(.06, .11), R.uniform(.46, .68); box((w-.008, .26, h), (x+w/2, Y-.30, z+.07), mat(R.choice(('#7A2E2A', '#2B3F63', '#C8B48A', '#3F5A48', '#1F2430', '#8C6A3A')), .6), None, .006); x += w
            else: x += .16
    RG.piala((4.02, Y-.34, 2.52), 1.25); RG.piala((3.72, Y-.34, 4.52), 1.35); ball(.20, (2.25, Y-.34, 4.78), emas, None, 4); cyl(.10, .08, (2.25, Y-.34, 4.52), kt, None, .01)
    # meja besar, kursi kulit, lampu meja, tanaman
    box((4.0, 1.15, .10), (0, 3.0, 1.16), ky, None, .02); box((3.7, .10, 1.10), (0, 2.55, .04), kt, None, .02); [box((.12, .95, 1.12), (q, 3.0, .02), kt, None, .02) for q in (-1.85, 1.85)]; box((3.72, .02, .03), (0, 2.49, .98), emas, None, .004)
    hull([(x, 4.15+d, z) for x, z in ((-.62, 1.0), (.62, 1.0), (.58, 2.75), (-.58, 2.75)) for d in (0, .24)], kulit_, None, .10); [ball(.022, (-.36+.24*i, 4.13, 1.5+.32*j), kulit_, None, 2) for i in range(4) for j in range(4)]
    cyl(.14, .03, (1.45, 2.95, 1.26), emas, None, .006); cyl(.016, .52, (1.45, 2.95, 1.28), emas, None, 0, n=12); cyl(.24, .26, (1.45, 2.95, 1.74), mat('#FFDFA8', .7, emit=2.2), None, .005, r2=.14); [box((.62, .44, .05), (-1.25+.02*i, 2.95, 1.26+.05*i), mat(c, .6), None, .006) for i, c in enumerate(('#7A2E2A', '#F1ECE2', '#2B3F63'))]
    RG.pot((-3.3, 3.9, 0), 1.35, '#23262E')
    # cahaya: utama lembut, tepi hangat dua sisi
    T = (0, -1, 2.0); RG.lampu_area((-3.4, -6.2, 5.2), 2.2, 300, '#FFE6C8', T); RG.lampu_area((3.2, 1.4, 4.4), 1.0, 420, '#FFB066', (0, -1, 2.4)); RG.lampu_area((-3.3, 1.3, 4.2), 1.0, 330, '#FF9A5A', (0, -1, 2.3)); RG.lampu_area((2.5, -7, 1.6), 3, 55, '#BBD0FF', T); RG.lampu_area((2.9, 3.4, 5.6), 2, 130, '#FFC98A', (2.9, Y, 2.6)); RG.lampu_area((0, 3.6, 6.2), 3, 90, '#FFC98A', (0, Y, 1.5))

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    DIO_ = dict(ki=(-.36, -.08, .67), siku_ki=(-1, .25, .1), ka=(.36, -.08, .67), siku_ka=(1, .25, .1), kaki_ki=(-.135, 0, 0), kaki_ka=(.135, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12))
    for n in A[1].split(','):
        reset(); bpy.context.scene.render.use_persistent_data = False
        if n == 'poster':
            kantor(); W = Wisnu((0, -1, 0), 7, 1.5); W.pose(**POSE['sedekap'], kepala_rot=(-3, 0, -4)); bpy.context.scene.view_settings.exposure = -.05
            camera((0, -1, 1.92), 13, 0, -3.5, 102); render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#B9C0CB', power=1.55, fill=.42); w, h = 1080, 1920
        if n == 'banding':
            Tokoh('dio', (-.52, 0, 0), 0).pose(**DIO_); Wisnu((.52, 0, 0), 0).pose(); w, h = 1620, 1920; camera((0, 0, 1.02), 9, 0, 3, 124)
        else:
            W = Wisnu((0, 0, 0), {'samping': 90, 'belakang': 180, 'wajah34': 35}.get(n, 0)); W.pose(**(dict(ka=(.345, -.330, .985), siku_ka=(1, .15, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='senyum', naik=.8) if n == 'jempol' else POSE['jam' if n == 'badan' else n] if n in POSE or n == 'badan' else EKSPRESI.get(n, {})))
            if n in ('badan', 'samping', 'belakang', 'jempol', 'tegak', 'sedekap', 'arahan'): camera((-.12 if n == 'arahan' else 0, 0, 1.00), 9, 0, 3, 108 if n == 'arahan' else 124)
            elif n in ('wajah', 'wajah34'): camera((0, 0, 1.70), 8, 0, 2, 185)
            else: camera((0, 0, 1.76), 8, 0, 2, 232); h = 1080
        dg = bpy.context.evaluated_depsgraph_get(); tinggi = {}
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.parent and o.parent.type == 'EMPTY' and len(o.data.vertices) > 2000: r = o
            else: continue
            t = r
            while t.parent: t = t.parent
            tinggi[round(t.location.x, 2)] = max(tinggi.get(round(t.location.x, 2), 0), max((r.matrix_world @ v.co).z for v in r.data.vertices))
        print('TINGGI', n, tinggi, flush=True); render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
