"""Iqbal: teman sales Dio, sedikit lebih berisi, setinggi Dio; khasnya muka datar serius sambil mengacungkan jempol (tokoh orisinal).
  from iqbal import Iqbal;  Q = Iqbal(loc, rot, skala);  Q.pose(**JEMPOL);  brosur(Q)      # tas selempang ikut badan; Iqbal(..., tas=False) tanpa tas; songkok=True = bersongkok recca Bugis
Memakai kerangka Tokoh/Dio seperti spv.py: selama dibangun, bagian di modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'datar' (bawaan), 'simpul' (senyum tipis), 'senyum' (gigi terlihat), 'tawa', 'o'. mata: 'datar' (bawaan), 'buka', 'lebar', 'sipit', 'senang'.
python iqbal.py <folder> <badan,samping,belakang,datar,senyum,kaget,tawa,banding,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh, ilham; from dio import *
IQB = dict(tokoh.GAYA['dio'], kulit='#E8B48C', nama='IQBAL')
BADAN_ = [(.60, .250, .190), (.67, .273, .200), (.76, .288, .206), (.88, .278, .200), (1.0, .264, .190), (1.09, .250, .171), (1.16, .191, .140), (1.215, .113, .109)]
g1_ = lambda x, w: math.exp(-(x/w)**2)
dio_baju, dio_lipatan, dio_sepatu = dio.baju, dio.lipatan, dio.sepatu

def kepala_(az, el, o=0):
    """kepala membulat: pipi agak tembam, dagu pendek lembut, hidung bulat"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.28; A = (az+180) % 360-180; B = abs(A)
    lebar = .925+.050*g1_(z+.44, .30)-.055*ss(-.70, -1, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/(1.12 if z > 0 else 1.075))**p)**(1/p)+.024*g1_(A, 15)*g1_(el+57, 11)
    if B < 75:
        r += .030*g1_(B-37, 17)*g1_(el+22, 13)                                                      # pipi
        r += .118*g1_(A, 6.0)*g1_(el+10.5, 5.0)+.036*g1_(A, 4.0)*g1_(el+1, 7)+.050*g1_(B-7.6, 3.2)*g1_(el+12.2, 3.4)  # hidung bulat
    return Vector((x, y, z))*(.43*r+o)

def lipatan_(a, z):
    """lipatan Dio + sedikit tarikan kain di perut"""
    A = abs((a+pi) % (2*pi)-pi); w = dio_lipatan(a, z)
    for z0, k, t in ((.72, .05, .0026), (.79, -.05, .0026)): w += t*g1_(z-z0-k*(A-.15), .012)*ss(.12, .28, A)*ss(1.0, .4, A)
    return w

def baju_(s):
    """seragam Dio apa adanya + isi kartu nama"""
    dio_baju(s); y = s.torso(0, .76).y-.022-.0125; B = s.badan; bx = lambda w, h, x, z, c: box((w, .001, h), (x, y, z), mat(c, .5), B, 0)
    bx(.112, .036, 0, .697, '#D3122E'); text('DAIHATSU', .0165, (0, y-.001, .709), mat('white', .5), B, depth=.0004, bevel=0)
    bx(.044, .048, 0, .643, '#CFE4F5'); [ball(r, (0, y-.0004, z), mat(c, .6), B, 3, (1, .06, k)) for r, z, c, k in ((.0135, .6715, '#17130F', 1), (.0118, .6680, IQB['kulit'], 1), (.0190, .6470, NAVY, .55))]
    text('IQBAL', .0290, (0, y-.0008, .6135), mat('#14213D', .5), B, depth=.0004, bevel=0); text('SALES', .0135, (0, y-.0008, .5965), mat('#5B616C', .5), B, w=800, depth=.0004, bevel=0)

def rambut_(s):
    """crop pendek: samping tipis rapi, atas bertekstur jumbai kecil yang jatuh ke depan lalu naik"""
    H = s.kpl; m = mat('#17120F', .58, 0, .04); sp_ = mat('#2E2521', .8); R = random.Random(12); N, K = 420, 80
    T = [(0, 36), (12, 36.5), (24, 36), (34, 34), (43, 29), (50, 22), (55, 13), (61, 6), (69, 1), (75, -9), (80, -11), (86, 2), (94, 4), (103, -12), (113, -27), (128, -36), (180, -39)]
    batas = lambda az: kurva(T, abs((az+180) % 360-180)); rg = lambda x: 1-(1-abs(S(x)))**2
    def atas(az, el): A = abs((az+180) % 360-180); return ss(6, 40, el-ss(100, 180, A)*6)
    def tebal(az, el, u):
        if s.songkok: return .016                                                            # rambut rapi tipis di bawah songkok
        at = atas(az, el); return .022+.050*at+.0034*(rg(math.radians(az*17+20*S(math.radians(el*6))))-1)*(1-at)*ss(.02, .2, u)
    vs = []; E = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = -180+360*i/N; e0 = batas(az); el = 90-(90-e0)*u; E.append((az, el)); vs.append(kepala_(az, el, tebal(az, el, u)*max(0, 1-u**10)**.55-.004*u**20))
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5); o.data.materials.append(sp_)
    for q in o.data.polygons: q.material_index = int(all(w >= len(E) or (abs(E[w][0]) > 56 and E[w][1] < (-14 if abs(E[w][0]) > 105 else 7)) for w in q.vertices))
    if s.songkok: return ilham.songkok_(s)
    def jumbai(p, d, L, w, naik, lk_=1):
        """satu jumbai runcing: p pangkal di permukaan, d arah"""
        n_ = p.normalized(); d = (d-n_*d.dot(n_)).normalized(); b = n_.cross(d); V = []; n, G = 9, 8; lk = R.uniform(-.25, .25)
        for i in range(n+1):
            u = i/n; q = p+d*L*u+b*L*lk*u*u; q = q.normalized()*(p.length+.016*lk_*S(pi*min(1, u*1.1))+naik*u*u); f = w*(.55+.45*S(pi*min(1, u*1.35+.12)))*(1-u**2.6)+.0006
            V += [q+b*f*Co(2*pi*g/G)+q.normalized()*f*.62*S(2*pi*g/G) for g in range(G)]
        mesh(V, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n) for g in range(G)]+[tuple(range(G)), tuple(n*G+g for g in range(G))], m, H, 180)
    ga_ = pi*(3-math.sqrt(5)); M = 420
    for i in range(M):                                                                       # sebaran merata di kubah kepala
        z = 1-(i+.5)/M*.80; t = i*ga_; az, el = math.degrees(t) % 360-180, math.degrees(asin(z)); at = atas(az, el); b = batas(az)
        if at < .35 or el < b+7: continue
        a = math.radians(az); dep = max(0, Co(a)); d = Vector((R.uniform(-.22, .22)+.35+.25*S(az*.06), -1, 0)) if el > 50 or dep > .3 else Vector((S(a)*.2, -.45, -.9))
        if dep <= .3 and el <= 50 and abs(az) > 120: d = Vector((R.uniform(-.3, .3), .2, -1))
        A = abs(az); c = ss(38, 58, el+ss(128, 152, A)*30) if A > 38 else 1
        if c < .12: continue
        jumbai(kepala_(az, el, tebal(az, el, .5)-.012-.006*(1-c)), d, R.uniform(.13, .19)*(.6+.4*at)*(.50+.50*c), R.uniform(.013, .023)*(.7+.3*c), (R.uniform(.0, .020)*c-.022*(1-c))-.016*ss(110, 140, A)*ss(65, 45, el) if el < 65 else R.uniform(.0, .020), .3+.7*c)
    for lap, (n_, e_, L0, w0) in enumerate(((17, 7, .185, .027), (15, 12, .205, .025))):            # poni pendek jatuh sedikit ke samping
        for i in range(n_): az = -37+74*i/(n_-1)+R.uniform(-1.2, 1.2); jumbai(kepala_(az, batas(az)+e_+R.uniform(0, 2), .052+.010*lap), Vector((.52+R.uniform(-.12, .14), -.2, -1)), L0*R.uniform(.82, 1.12)*(1-.25*ss(22, 38, abs(az))), w0*R.uniform(.85, 1.1), -.020)

def kepala_iqb(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.100, kepala_(sg*91, -6, .004), k, H, 4, (.44, .76, 1.0)); ball(.058, kepala_(sg*85, -5, .032), mat('#C98A66', .7), H, 3, (.30, .55, 1.0)); ball(.034, kepala_(sg*90, -16, .02), k, H, 3, (.6, .85, 1))
        P = catmull([kepala_(sg*b, e, .040+h) for b, e, h in ((84, 0, -.012), (88, 7, .006), (94, 7, .012), (99, 0, .010), (99, -9, .006), (95, -17, .002), (89, -19, -.006))], 6); selang(P, [.0130*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(1.7, .8, 14), sg*3.6, -15.2, mat('#80452F', .8), H, .002, .0005, 2)
    # rona pipi menyatu dengan kulit: warna per titik pada kepala
    h = next(o for o in H.children if o.type == 'MESH' and len(o.data.vertices) > 60000); at = h.data.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT'); a, b = lin(IQB['kulit']), lin('#E8745F')
    for v in h.data.vertices: p = v.co.normalized(); u = .24*math.exp(-(((abs(math.degrees(math.atan2(p.x, -p.y)))-37)/8.5)**2+((math.degrees(asin(p.z))+17)/6.5)**2)); at.data[v.index].color = (*[x+(y-x)*u for x, y in zip(a, b)], 1)
    m = k.copy(); q = m.node_tree; n = q.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'rona'; q.links.new(n.outputs[0], q.nodes['Principled BSDF'].inputs['Base Color']); h.data.materials[0] = m
    rambut_(s)

def mata_(s, sg, jenis, lirik, X=20, Y=.5):
    """mata bulat ramah: kelopak bawah sedikit terangkat oleh pipi"""
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo = {'buka': (9.4, 8.2, 4.6), 'lebar': (10.6, 11.2, 9.2), 'sipit': (9.6, 4.4, 2.2)}[jenis]; dt = getattr(s, 'datar', 0)
    f = lambda x: max(0, 1-abs(x/rx)**2.1)**.60; hi = lambda x: min(up*f(x), 4.3 if dt else 99)+(.1 if dt else -.5)*sg*x/rx; lw = lambda x: -lo*max(0, 1-abs(x/rx)**2.8)**.7-.5*sg*x/rx; xs = [-rx+2*rx*i/24 for i in range(25)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FAF7F4', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.5, max(-3, min(3, ly*.8))+(0 if dt else .9 if jenis == 'buka' else 0)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.1*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(6.0, mat('#160D0A', .25), .0105); bulat(5.1, mat('#4E2D1A', .3, 0, .15), .0118); bulat(2.8, hit, .0131); bulat(1.55, mat('#FFFFFF', .2, emit=.8), .0146, 1.7, 1.2 if dt else 2.2 if jenis != 'sipit' else .8, 16)
    if jenis != 'sipit': bulat(.75, mat('#FFFFFF', .2, emit=.5), .0146, -2.0, -1.6, 12)
    a.append(garis([(sg*X+x*1.02, Y+hi(x)+.4) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx)], .0084, hit, H, .009, .5)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0034, mat('#8A4F36', .6), H, .006, .3))
    if jenis != 'lebar': a.append(garis([(sg*X+x, Y+lw(x)-2.4+(.12*x*x/rx)) for x in (-rx*.7, -rx*.25, rx*.25, rx*.7)], .0034, mat('#C48A66', .7), H, -.0005, .2))

def alis_(s, sg, y, miring, X=20.5):
    """alis lengkung lembut"""
    y -= .6; m = mat('#1B1411', .65); P = [(-11.6, -2.6), (-11.4, 1.8), (-3, 4.2), (5, 3.8), (13.4, -1.6), (5, -.8), (-3, -1.0)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    t = math.radians(miring*26); c, n = Co(t), S(t); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .013, 5))

def sabit(s, w, naik, tb, u, t0, t1, Y, m, o, tebal=0, n=36, k=8):
    """lembar di antara lengkung bibir atas dan bawah; u, t0, t1 = lebar, tepi atas, tepi bawah"""
    f = lambda x: naik*(abs(x)/w)**1.8; h = lambda x: max(0, 1-abs(x/w)**2.6)**.7; vs = []
    for j in range(k+1):
        for i in range(n+1): x = w*S(pi/2*(-1+2*i/n)); a, b = f(x)+t0*h(x), f(x)-tb*t1*h(x); v = j/k; vs.append(kepala_(x*u, Y+a+(b-a)*v, o+tebal*(S(pi*v)*h(x))**.5))
    s.sementara.append(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, s.kpl, 180))

def lesung(s, Y, x=19.5):
    for sg in (1, -1): s.sementara.append(garis([(sg*(x-.4), Y+7), (sg*(x+.9), Y+4.8), (sg*(x+.5), Y+2.4)], .0050, mat('#C98B66', .7), s.kpl, -.001, .15))

def bibir_(s, Y):
    """senyum hangat simetris, sederet gigi, lesung pipi"""
    Y -= 1.5; q = (14.5, 5.6, 7.4); sabit(s, *q, 1.07, .9, 1.14, Y, mat('#C27862', .5, 0, .05), .001, .007); sabit(s, *q, 1, 0, 1, Y, mat('#5A1A1C', .5), .0088); sabit(s, *q, .95, -.3, .76, Y, mat('#FFFBF4', .25, 0, .4), .0100, .002); lesung(s, Y)

def simpul_(s, Y):
    a, H = s.sementara, s.kpl; Y -= 1.5; m = mat('#CC8168', .5, 0, .05); a.append(tempel([(-9, 1.0), (-4, -.6), (0, -1.0), (4, -.6), (9, 1.0), (5, -2.8), (0, -3.8), (-5, -2.8)][::-1], 0, Y, m, H, .001, .009, 5)); a.append(garis([(-14.5, Y+4.4), (-8, Y+.4), (0, Y-1.0), (8, Y+.4), (14.5, Y+4.4)], .0072, mat('#74382A', .5), H, .009, .4)); lesung(s, Y, 18.5)

def datar_(s, Y):
    """muka datar serius: garis lurus, bibir bawah sedikit maju"""
    a, H = s.sementara, s.kpl; Y -= .5; a.append(tempel([(-7, .2), (0, .5), (7, .2), (4.5, -2.6), (0, -3.2), (-4.5, -2.6)][::-1], 0, Y-.8, mat('#CC8168', .5, 0, .05), H, .001, .009, 5)); a.append(garis([(-11.5, Y-.5), (-6, Y), (0, Y+.1), (6, Y), (11.5, Y-.5)], .0078, mat('#74382A', .5), H, .009, .5))

def kaget_(s, Y):
    a, H = s.sementara, s.kpl; Y -= 4; a.append(tempel(oval(7.6, 9.2), 0, Y, mat('#C27862', .5, 0, .05), H, .001, .008)); a.append(tempel(oval(6.3, 7.8), 0, Y, mat('#5A1A1C', .5), H, .0095)); a.append(tempel(oval(4.4, 3.0), 0, Y-4.2, mat('#EE6E7C', .4), H, .0105, .004)); a.append(tempel([(-4.3, .9), (-2.5, 1.7), (0, 2.0), (2.5, 1.7), (4.3, .9), (3.2, -.6), (0, -.9), (-3.2, -.6)][::-1], 0, Y+4.6, mat('#FFFBF4', .25, 0, .4), H, .0105, .002, 3))

def sepatu_(s, E):
    """potongan sama dengan Dio, warna abu muda dengan lis biru"""
    P = {'#1C2B5C': '#DFE2E6', 'white': '#24468F', '#26324F': '#C3C8CF', '#E02430': '#2F6FD0', '#121D42': '#F4F5F6', '#A86F3E': '#8C939D'}; asli = dio.mat; dio.mat = lambda c, *a, **k: asli(P.get(c, c), *a, **k)
    try: dio_sepatu(s, E)
    finally: dio.mat = asli

def jam_(s, E):
    """jam pintar persegi bertali biru"""
    a = s.sementara; k = mat('#2F5FB8', .6); x = -.030; n = 40; w = .014; vs = []
    for i in range(n): t = 2*pi*i/n; vs += [Vector((x+dx, r*Co(t), r*S(t))) for dx, r in ((-w, .0545), (-w, .0600), (w, .0600), (w, .0545))]
    a.append(mesh(vs, [(4*i+q, 4*i+(q+1) % 4, 4*((i+1) % n)+(q+1) % 4, 4*((i+1) % n)+q) for i in range(n) for q in range(4)], k, E, 40)); a.append(box((.046, .052, .016), (x, 0, -.0735), mat('#1B1D22', .25, .3, .6), E, .007)); a.append(box((.036, .042, .001), (x, 0, -.0743), mat('#101B33', .1, 0, 1), E, 0))
    for i, c in enumerate(('#5CE08A', '#FFC43D', '#FF5A6E')): a.append(box((.004, .012+.007*i, .001), (x-.010+.010*i, 0, -.0750), mat(c, .4, emit=.8), E, 0))

# pose khas: jempol di kanan layar, brosur di kiri layar
JEMPOL = dict(ka=(.345, -.330, .985), siku_ka=(1, .15, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), ki=(-.285, -.265, .850), siku_ki=(-1, .25, -.6), jempol_ki=(0, -.3, 1))

@contextlib.contextmanager
def jadi_iqbal():
    """ganti sementara bagian Dio dengan bagian Iqbal"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lipatan_, baju=baju_, kepala_dio=kepala_iqb, mata=mata_, alis=alis_, bibir=bibir_, sepatu=sepatu_, jam=jam_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = IQB
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Iqbal(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, tas=True, songkok=False):
        s.songkok = songkok
        with jadi_iqbal(): super().__init__('dio', loc, rot, skala)
        if tas: tas_(s)
    def torso(s, a, z, o=0):
        with jadi_iqbal(): p = super().torso(a, z, o)
        p.y -= .056*math.exp(-abs((z-.765)/.175)**2.4)*ss(.585, .72, z)*max(0, Co(a))**.9; return p          # perut sedikit membulat
    def pose(s, **k):
        with jadi_iqbal(): super().pose(**{**dict(ki=(-.36, -.08, .66), siku_ki=(-1, .25, .1), ka=(.425, -.02, .69), siku_ka=(1, .35, .1), kaki_ki=(-.135, 0, 0), kaki_ka=(.135, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)), **k})
        for o in s.sementara:                                                                  # lengan sedikit lebih berisi
            if o.type == 'CURVE' and o.parent == s.badan and o.data.bevel_depth == 1: o.data.bevel_depth = 1.06
        return s
    def wajah(s, mulut='datar', mata='datar', **k):
        s.datar = mata == 'datar'; k = {**(dict(alis=.07, naik=-1.2) if s.datar else {}), **k}; m = dict(datar=datar_, simpul=simpul_, o=kaget_).get(mulut); super().wajah(mulut='' if m else mulut, mata='buka' if s.datar else mata, **k)
        if m: m(s, -29)
        if mulut == 'tawa': lesung(s, -31, 20)

# -------------------------------------------------------------------- barang bawaan
def tas_(s):
    """tas selempang hitam kecil; tali dari bahu kiri layar ke pinggang kanan layar"""
    ht, tl = kain('#1B1D22', .7, 300, .14), mat('#24272E', .6); B = s.badan; bs = mat('#AEB4BD', .3, .9); at, zt = .98, .745
    P = catmull([Vector((a, z, 0)) for a, z in ((at, zt), (.55, .85), (.05, .965), (-.45, 1.075), (-.95, 1.150), (-1.50, 1.172), (-1.95, 1.115), (-2.40, 1.020), (-2.95, .945), (-3.6, .870), (-4.5, .785), (at-2*pi, zt))], 12)
    vs = []; n = len(P)
    for i, p in enumerate(P):
        d = P[min(n-1, i+1)]-P[max(0, i-1)]; x, z = -d.y, d.x*.26; l = math.hypot(x, z); x, z = x/l, z/l
        vs += [s.torso(p.x+q*.0165*x/.26, p.y+q*.0165*z, o) for o in (.0085, .0135) for q in (-1, 0, 1)]
    mesh(vs, [(6*i+a, 6*i+b, 6*i+6+b, 6*i+6+a) for i in range(n-1) for a, b in ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (2, 5))], tl, B, 50)
    c = s.torso(at, .68); G = empty((c.x+.040*S(at), c.y-.040*Co(at), .600), math.degrees(at), 1, B)
    box((.190, .070, .145), (0, 0, 0), ht, G, .022); box((.196, .020, .082), (0, -.032, .068), ht, G, .009); box((.150, .012, .050), (0, -.036, .012), ht, G, .005)
    jahit([Vector((x, -.0432, z)) for x, z in ((-.088, .140), (-.088, .076), (.088, .076), (.088, .140))], mat('#5B616C', .7), G, .0010, .007, .005); box((.030, .008, .020), (0, -.043, .062), bs, G, .003); [box((.034, .014, .026), (sg*.080, .012, .138), bs, G, .003) for sg in (1, -1)]
    return G

def brosur(s, loc=(-.262, -.372, .860), rot=(-14, -6, 10)):
    """setumpuk brosur mobil warna-warni, terkipas di tangan kiri layar; loc = bagian bawah tumpukan"""
    G = empty(loc, 0, 1, s.badan); G.rotation_euler = [math.radians(x) for x in rot]; W, H = .158, .222; pt = mat('white', .4, 0, .3)
    for i, (an, c, mb, jd) in enumerate(((-1, '#D3122E', '#FFD23F', 'PROMO'), (11, '#FFBE1A', '#D3122E', 'BARU'), (22, '#2F6FD0', '#F8F5EE', 'PROMO'), (33, '#35A05F', '#FFBE1A', 'SIAP'), (44, '#F47A2A', '#2F6FD0', 'PROMO'))):
        E = empty((0, .0062*i, 0), 0, 1, G); E.rotation_euler = (0, math.radians(an-22), 0); y = -.0022; box((W, .004, H), (0, 0, 0), mat(c, .4, 0, .3), E, .0008)
        kt = lambda w, h, x, z, m, o=.0004: box((w, .0006, h), (x, y-o, z), m, E, 0)
        text(jd, .040 if len(jd) > 4 else .044, (0, y-.0006, .172), pt, E, depth=.0004, bevel=0); kt(W*.92, .078, 0, .080, pt); kt(W*.72, .007, 0, .058, mat('#F8F5EE', .5)); kt(W*.55, .007, 0, .042, mat('#F8F5EE', .5))
        o = hull([(x, y-q, .102+z) for q in (.0008, .0016) for x, z in ((-.056, 0), (.056, 0), (.060, .012), (.054, .021), (.030, .025), (.014, .041), (-.026, .041), (-.044, .025), (-.060, .019))], mat(mb if mb != '#F8F5EE' else '#4AA8E8', .4, 0, .3), E, 0)
        hull([(x, y-q, .102+z) for q in (.0016, .0022) for x, z in ((-.034, .025), (.020, .025), (.009, .036), (-.024, .036))], mat('#26303C', .2, 0, .5), E, 0); [ball(.0115, (sg*.033, y-.0014, .102), mat('#15171C', .6), E, 3, (1, .10, 1)) for sg in (1, -1)]
    return G

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    EKS = dict(datar={}, senyum=dict(mulut='simpul', mata='buka'), kaget=dict(mulut='o', mata='lebar', alis=-.25, naik=1), tawa=dict(mulut='tawa', mata='senang', naik=1.5))
    for n in A[1].split(','):
        reset(); vw = bpy.context.scene.view_settings
        if n == 'poster':
            marketing(); cahaya_marketing(); [setattr(o.data, 'energy', o.data.energy*.62) for o in bpy.data.objects if o.type == 'LIGHT']; vw.exposure = -.18; Q = Iqbal((0, -1, 0), 6, 1.5); Q.pose(**JEMPOL, kepala_rot=(2, 0, -2), kaki_ki=(-.15, -.02, 0), kaki_ka=(.15, .02, 0)); brosur(Q)
            lampu_area((-3.5, -6, 5), 2, 230, '#FFE0B8', (0, -1, 2.3)); lampu_area((2.8, 1.4, 4.6), 1.2, 260, '#FFC68F', (0, -1, 2.6)); lampu_area((-3.0, 1.2, 4.2), 1.0, 120, '#9CC4FF', (0, -1, 2.4)); camera((-.10, 0, 1.92), 9.5, 7, 4, 90)
            c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((0, -1.4, 2.4)); c.dof.aperture_fstop = .8; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#D9DCE1', power=1.65, fill=.65); w, h = 800, 1200
        if n == 'banding':
            P = dict(ki=(-.34, -.09, .67), siku_ki=(-1, .25, .1), ka=(.34, -.09, .67), siku_ka=(1, .25, .1), kaki_ki=(-.135, 0, 0), kaki_ka=(.135, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)); Tokoh('dio', (-.50, 0, 0), 0).pose(**P); Iqbal((.50, 0, 0), 0).pose(); camera((0, 0, 1.03), 9, 0, 4, 128); w = 1200
        else:
            Q = Iqbal((0, 0, 0), {'samping': 90, 'belakang': 180}.get(n, 0)); Q.pose(**(JEMPOL if n == 'badan' else EKS.get(n, {})))
            if n == 'badan': brosur(Q)
            if n in EKS: camera((0, 0, 1.65), 8, 0, 2, 240); h = 800
            else: camera((0, 0, 1.03), 9, 0, 4, 128)
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
