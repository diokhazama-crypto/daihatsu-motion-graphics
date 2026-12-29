"""Pak Muhajir: bos (bukan sales) di Seri Sales; tegak, hangat, berwibawa. Rambut hitam klimis tersisir ke belakang-samping, kumis tipis, jenggot kecil, kemeja putih lengan digulung, jam perak.
  from muhajir import Muhajir, EKS;  M = Muhajir(loc, rot, skala);  M.pose(**EKS['tawa'], **POSE['sedekap'])      # skala dan tinggi sama dengan Dio
Memakai kerangka Tokoh/Dio; selama dibangun, bagian modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'senyum' (bawaan, tertutup), 'gigi', 'tawa', 'kaget', 'serius' + milik Tokoh ('o', 'teriak', 'gelombang', ...). POSE: 'punggung' (bawaan, tangan di belakang), 'sedekap', 'arah' (menunjuk). bentuk_ki/ka tambahan: 'rebah' (jari merangkul lengan), 'selip' (tersembunyi di balik lengan).
mata: 'buka', 'lebar', 'sipit', 'senang'. dio.KELOPAK untuk kedip.
Animasi: pakai render.use_persistent_data = False (anggota badan dibuat ulang tiap pose).
python muhajir.py <folder> <badan,samping,belakang,sedekap,arah,punggung,wajah,wajah34,ramah,gigi,tawa,kaget,serius,banding,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh, spv; from dio import *
KULIT, PUTIH, HITAM = '#F7CBA2', '#F7F7F4', '#0C0A0A'
MUH = dict(tokoh.GAYA['dio'], kulit=KULIT, baju=PUTIH, celana='#1B1C21', sepatu='#15171C', rambut=HITAM, lengan='pendek', nama='MUHAJIR', uj=.60, lis=PUTIH, jahit='#34363E')
BADAN_ = [(.60, .222, .160), (.655, .240, .174), (.76, .242, .180), (.88, .252, .189), (1.0, .270, .199), (1.09, .264, .178), (1.16, .198, .143), (1.215, .114, .110)]      # sedang tegap, bahu lebar
g1_ = lambda x, w: math.exp(-(x/w)**2)
azel = lambda n: (math.degrees(math.atan2(n.x, -n.y)), math.degrees(asin(n.z)))

def kepala_(az, el, o=0):
    """oval agak lebar: pipi sedikit berisi, dagu bulat, hidung sedang melebar di bawah"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.34; A = (az+180) % 360-180; B = abs(A)
    lebar = .905+.022*g1_(z+.26, .28)-.105*ss(-.42, -.95, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.12)**p)**(1/p)+.044*g1_(A, 14)*g1_(el+57, 12)
    if B < 75:
        r += .020*g1_(B-36, 15)*g1_(el+17, 10)+.010*g1_(B-19, 13)*g1_(el-15, 6)
        r += .118*g1_(A, 5.3)*g1_(el+10, 4.7)+.058*g1_(A, 3.7)*g1_(el-1, 9)+.062*g1_(B-7.6, 3.0)*g1_(el+12, 3.2)
        r -= .006*g1_(B-(15+.22*max(0, -el-12)), 2.4)*ss(-10, -15, el)*ss(-30, -24, el)+.005*g1_(A, 1.8)*g1_(el+20, 3.5)
    return Vector((x, y, z))*(.43*r+o)

def banyak(L, m, parent, seg=2):
    """banyak helai dalam satu objek; L = [(titik, jari-jari)]"""
    cu = bpy.data.curves.new('hl', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = seg
    for P, R in L:
        sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_smooth = True
        for b, p, r in zip(sp.points, P, R): b.co = (*p, 1); b.radius = r
    return link('hl', cu, m, parent)

# -------------------------------------------------------------------- rambut
SISI = [(0, 41), (12, 41.5), (24, 42), (34, 40), (43, 34), (50, 23), (56, 11), (62, 0), (68, -9), (74, -12), (79, -8), (84, 3), (95, 5), (104, -11), (114, -27), (130, -35), (180, -38)]
batas_ = lambda az: kurva(SISI, abs((az+180) % 360-180))
def tebal_(az, el):
    """tebal rambut: bervolume di atas depan, rapi di samping, sedikit menutup atas telinga"""
    a = (az+180) % 360-180; A = abs(a); d = el-batas_(az)
    t = .030+.044*ss(18, 62, el)+.060*g1_(a-10, 50)*g1_(el-60, 20)+.012*ss(100, 150, A)*ss(-30, 10, el)+.022*g1_(A-90, 13)*g1_(el-13, 9)
    return t*(.10+.90*cl(d/(15 if A < 50 else 8))**.62)
def sisir_(n):
    """arah sisir: naik dari dahi, ke belakang dan sedikit ke kanan layar, lalu turun di belakang"""
    b = ss(.15, .85, n.y); d = Vector((.52*ss(-.55, .15, n.x)*ss(.25, .65, n.z)*ss(.75, .1, n.y), 1-.97*b, -.40-.6*b)); return (d-n*d.dot(n)).normalized()
def alur_(az, el, L, n=18, naik=0, akar=0):
    """jalur helai mengikuti arah sisir -> [(titik, normal)]"""
    q = kepala_(az, el).normalized(); out = []
    for i in range(n+1):
        A, E = azel(q); u = i/n
        if E < batas_(A)+(-1.0 if i == 0 else .8): break
        out.append((kepala_(A, E, tebal_(A, E)+naik*S(pi*u)-akar*(1-u)**5), q.copy())); q = (q+sisir_(q)*L/n).normalized()
    return out

def rambut_(s):
    H = s.kpl; m = mat(HITAM, .31, 0, .16); R = random.Random(21); N, K = 420, 90; vs = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = -180+360*i/N; el = 90-(90-batas_(az))*u; vs.append(kepala_(az, el, tebal_(az, el)*.93-.004*u**24))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    V, F = [], []
    def lok(J, w, pipih=.36, G=22, ujung=2.4):
        """gumpalan pipih beralur halus, meruncing di ujung"""
        n = len(J); b0 = len(V)
        if n < 5: return
        ph = R.uniform(0, 6)
        for i, (p, N_) in enumerate(J):
            T = (J[min(i+1, n-1)][0]-J[max(i-1, 0)][0]).normalized(); N_ = (N_-T*N_.dot(T)).normalized(); B = T.cross(N_); u = i/(n-1); f = w*(.10+.90*ss(0, .24, u))*max(0, 1-u**ujung)**.7+.0005
            for g in range(G): t = 2*pi*g/G; c = f*(1-.13*abs(S(3.5*t+ph))**3); V.append(p+B*c*Co(t)+N_*c*pipih*S(t))
        F.extend((b0+i*G+g, b0+i*G+(g+1) % G, b0+(i+1)*G+(g+1) % G, b0+(i+1)*G+g) for i in range(n-1) for g in range(G)); F.extend((tuple(b0+g for g in range(G)), tuple(b0+(n-1)*G+g for g in range(G))))
    M = 900
    for i in range(M):                                                       # sebaran merata
        z = 1-2*(i+.5)/M; el = math.degrees(asin(z)); az = (i*137.508) % 360-180; d = el-batas_(az)
        if d < 3: continue
        at = ss(15, 50, el); lok(alur_(az, el, R.uniform(.40, .66)*(.85+.15*at), 18, R.uniform(.000, .007)*at, .012), R.uniform(.015, .027), .20+R.uniform(.08, .20)*at)
    for lap, (e_, n_) in enumerate(((-.4, 40), (3.5, 34))):                             # baris depan: tumbuh dari garis rambut lalu tersisir
        for i in range(n_):
            az = -60+120*(i+.5*lap)/(n_-1)+R.uniform(-.8, .8); lok(alur_(az, batas_(az)+e_+R.uniform(0, .8), R.uniform(.55, .85)*(1-.25*ss(40, 60, abs(az))), 22, R.uniform(.001, .008)*(1-ss(38, 55, abs(az))), .004), R.uniform(.016, .024), .38-.16*ss(38, 55, abs(az)))
    for az, el, L, r in ((13, 48, .30, .046), (29, 47, .26, .040), (-3, 50, .34, .040), (21, 62, .26, .040), (4, 66, .26, .036)):      # ujung ikal kecil di atas
        J = alur_(az, el, L, 14, .012); p, n = J[-1]; T = (J[-1][0]-J[-3][0]).normalized(); n = (n-T*n.dot(T)).normalized(); sb = T.cross(n)
        for k in range(1, 19): t = 4.4*k/18; q = r*(1-.50*k/18); c = p+sb*r; J.append((c+T*q*S(t)-sb*q*Co(t)+n*(.004+.016*S(pi*k/20)), n.copy()))      # melingkar rebah di atas rambut
        lok(J, .0190, .60, 20, 3.0)
    mesh(V, F, m, H, 180); L = []
    for i in range(520):                                                     # helai halus
        az, el = R.uniform(-180, 180), math.degrees(asin(R.uniform(-.45, 1)))
        if el < batas_(az)+2: continue
        J = alur_(az, el, R.uniform(.3, .7), 14, R.uniform(.003, .010)*ss(10, 40, el))
        if len(J) > 6: k = len(J)-1; w = R.uniform(.0012, .0026); L.append(([p+q*.0015 for p, q in J], [w*S(pi*(.06+.9*i/k))**.6 for i in range(k+1)]))
    for sg in (1, -1):                                                       # tepi cambang dan pelipis: helai pendek supaya tidak seperti helm
        for i in range(90):
            az = R.uniform(44, 69); el = batas_(az)+R.uniform(-1.2, 1.5); J = [kepala_(sg*(az+u*R.uniform(4, 6)), el+u*(2.2 if az < 62 else -.5), .0015+.010*u) for u in (0, .35, .7, 1)]; L.append((J, [.0024, .0024, .0018, .0006]))
    banyak(L, m, H)

def telinga_(s, sg):
    """daun telinga: lengkung luar, lipatan dalam, cekungan, tragus, cuping; agak menonjol"""
    H = s.kpl; b = math.radians(33); u = Vector((sg*S(b), Co(b), 0)); v = Vector((0, .13, 1)).normalized(); w = Vector((sg*Co(b), -S(b), 0)); c = kepala_(sg*83, -4.5, -.006)+u*.052; n, k = 56, 26; vs = []
    def tepi(t): return .066*Co(t)*(1+.10*S(t))*(1-.30*ss(-.45, -1, S(t))), .112*S(t)-.006
    def h(r, t):
        q = .5+.5*Co(t); lb = ss(-.55, -.85, S(t)); return .021*g1_(r-.86, .11)*(.35+.65*ss(-.75, .1, Co(t)+.6*max(0, S(t))))*(1-.75*lb)+.013*g1_(r-.56, .10)*q*(1-lb)-.020*g1_(r, .36)+.010*lb*g1_(r-.75, .3)
    for sisi in (1, -1):
        for j in range(k+1):
            r = j/k
            for i in range(n): t = 2*pi*i/n; x, y = tepi(t); hh = h(r, t) if sisi > 0 else -.026*(1-r**2.2)**.6; hh = hh*(1-r**14) if sisi > 0 else hh; vs.append(c+u*x*r+v*y*r+w*hh)
    fs = [(o+j*n+i, o+j*n+(i+1) % n, o+(j+1)*n+(i+1) % n, o+(j+1)*n+i) for o in (0, (k+1)*n) for j in range(k) for i in range(n)]; mesh(vs, fs, s.k, H, 180, 1e-5)
    ball(.020, c-u*.040+w*.012+v*-.006, s.k, H, 3, (.8, .8, 1.15))

def kepala_muh(s):
    H, k = s.kpl, s.k; k.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0
    for sg in (1, -1): telinga_(s, sg); tempel(oval(1.7, .75, 14), sg*3.6, -15.0, mat('#8F5239', .8), H, .002, .0005, 2)
    h = next(o for o in H.children if o.type == 'MESH' and len(o.data.vertices) > 60000); at = h.data.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT'); a, b = lin(KULIT), lin('#E4745A')      # rona pipi dan hidung
    for v in h.data.vertices: A, E = azel(v.co.normalized()); u = .20*math.exp(-((abs(A)-36)/10)**2-((E+15)/7)**2)+.09*g1_(A, 7)*g1_(E+11, 5); at.data[v.index].color = (*[x+(y-x)*u for x, y in zip(a, b)], 1)
    m = k.copy(); q = m.node_tree; n = q.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'rona'; q.links.new(n.outputs[0], q.nodes['Principled BSDF'].inputs['Base Color']); h.data.materials[0] = m
    rambut_(s)

# -------------------------------------------------------------------- wajah
def mata_(s, sg, jenis, lirik, X=20, Y=.5):
    """agak sipit dan ramah: kelopak atas berlipat, bulu mata, kelopak bawah terangkat pipi"""
    a, H = s.sementara, s.kpl; hit = mat('#120C0A', .3, 0, .4); rx, up, lo = {'buka': (10.2, 5.6, 3.7), 'lebar': (10.8, 10.2, 8.4), 'sipit': (10.0, 3.6, 2.4)}[jenis]; kd = dio.KELOPAK[0]; up, lo = up*kd, lo*kd
    f = lambda x: max(0, 1-abs(x/rx)**2.2)**.62; mr = lambda x: .5*sg*x/rx; hi = lambda x: up*f(x)+mr(x); lw = lambda x: -lo*max(0, 1-abs(x/rx)**2.8)**.7+mr(x); xs = [-rx+2*rx*i/26 for i in range(27)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FAF6F1', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-4, min(4, lx*.8))-sg*.5, max(-3, min(3, ly*.8))+(.8 if jenis == 'buka' else 0)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.1*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(5.6, mat('#120A07', .6), .0105); bulat(4.75, mat('#46270F', .6), .0118); bulat(2.6, mat('#120C0A', .6), .0131); bulat(1.35, mat('#FFFFFF', .2, emit=.8), .0146, 1.6, 1.7 if jenis != 'sipit' else .4, 16)
    if jenis != 'sipit': bulat(.65, mat('#FFFFFF', .2, emit=.5), .0146, -1.9, -1.4, 12)
    kj = lambda x: max(-rx, min(rx, x)); kl = mat('#E2A578', .55); t_ = lambda x: 2.7*max(0, 1-(x/(rx*1.10))**4); X_ = [-rx*1.06+2.12*rx*i/20 for i in range(21)]; mm = up*.6+1.2       # kelopak atas
    if jenis != 'lebar': a.append(tempel([(x, hi(kj(x))+t_(x)+.2-mm) for x in X_]+[(x, hi(kj(x))-.1-mm) for x in X_[::-1]], sg*X, Y+mm, kl, H, .001, .012, 5))
    a.append(garis([(sg*X+x*1.04, Y+hi(x)+.3) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx)], .0092, hit, H, .011, .5)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0034, mat('#8E5338', .6), H, .006, .3))
    L = []                                                                   # bulu mata
    for i in range(6): v = .35+.60*i/5; x = v*rx; y = hi(kj(x))+.4; L.append(([kepala_(sg*(X+x+v*1.2*u), Y+y+.4*u*u+.2*u, .010+.010*u) for u in (0, .35, .7, 1)], [.0032, .0027, .0018, .0007]))
    a.append(banyak(L, hit, H)); a.append(garis([(sg*X+x, Y+lw(x)-2.1+.012*x*x) for x in (-rx*.65, -rx*.2, rx*.25, rx*.7)], .0028, mat('#DDA479', .7), H, -.0004, .2))

def alis_(s, sg, y, miring, X=20.5):
    """alis hitam cukup tebal, melengkung, berhelai"""
    y -= 2.2; m = mat('#100C0B', .6); R = random.Random(5); c, n = Co(math.radians(miring*26)), S(math.radians(miring*26)); rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n)
    P = [(-11.8, -1.6), (-11.6, .2), (-5, 3.2), (3, 4.2), (13.4, -1.6), (4, 1.6), (-4, .5)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    s.sementara.append(tempel([rot(x, z) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .010, 5)); L = []
    ts = lambda x: kurva([(-12.8, -1.0), (-6, 1.7), (1, 3.0), (7, 2.0), (13.6, -1.7)], x); lb = lambda x: kurva([(-12.8, 1.3), (-8, 1.9), (0, 1.75), (8, 1.1), (13.6, .2)], x)
    for i in range(150):
        x = -12.6+24.5*(i+R.random())/150; v = R.uniform(-1, .75); k = ss(-13, -3, x); q = (1.4+1.9*k, 1.7-1.5*k-.5*(v > 0)); L.append(([kepala_(sg*X+p, y+q_, .006+.009*S(pi*(.12+.75*u))) for u in (0, .33, .66, 1) for p, q_ in (rot(x+q[0]*u, ts(x)+lb(x)*v+(ts(x+q[0]*u)-ts(x))*k+q[1]*u*(1-.4*u)),)], [.0024, .0028, .0022, .0006]))
    s.sementara.append(banyak(L, m, s.kpl))

def kumis_(s, naik=0, turun=0, lebar=1):
    """kumis tipis pendek, titik jenggot di bawah bibir, dan jenggot kecil di dagu"""
    a, H = s.sementara, s.kpl; m = mat('#1C1412', .7); R = random.Random(7); L = []; Yk = -21.3+naik; tg = lambda x: Yk-.0125*x*x; tb = lambda x: 1.25*max(0, 1-(x/15.5)**2)**.55*(1-.35*g1_(x, 1.2))
    for sg in (1, -1):
        X_ = [.6+13.4*i/14 for i in range(15)]; Q = [(x*lebar-7, tg(x)+tb(x)*.7-Yk+.7) for x in X_]+[(x*lebar-7, tg(x)-tb(x)*.9-Yk+.7) for x in X_[::-1]]; a.append(tempel([(sg*x, y) for x, y in Q], sg*7, Yk-.7, m, H, .001, .003, 4))
        for i in range(170):
            x = .4+14.2*(i+R.random())/170; z = tg(x)+tb(x)*R.uniform(-.2, 1.1); d = (.5+1.6*x/15, -1.9+.2*x/15); q = R.uniform(.7, 1.1); L.append(([kepala_(sg*(x+d[0]*u*q)*lebar, z+d[1]*u*q, .002+.010*S(pi*(.1+.8*u))) for u in (0, .35, .7, 1)], [.0022, .0025, .0019, .0006]))
    Yb = -38.2-turun
    for i in range(44): x = R.uniform(-2.6, 2.6); z = Yb+.4-R.random()*2.3; L.append(([kepala_(x*(1-.25*u), z-1.7*u, .001+.008*S(pi*(.1+.8*u))) for u in (0, .35, .7, 1)], [.0016, .0020, .0016, .0005]))
    for i in range(170):
        x = 7.2*R.uniform(-1, 1)*(.55+.45*R.random()); z = -47.6-turun*.45-R.random()*4.2*(1-.045*abs(x)); q = R.uniform(.7, 1.2)*(1-.05*abs(x)); L.append(([kepala_(x*(1-.12*u)+R.uniform(-.1, .1), z-2.4*u*q, .001+.011*S(pi*(.1+.75*u))) for u in (0, .35, .7, 1)], [.0016, .0021, .0017, .0005]))
    a.append(banyak(L, m, H))

def lensa(s, w, naik, bw, u, t0, t1, Y, m, o, tebal=0, n=40, k=8, W=None):
    """lembar di antara lengkung bibir atas dan bawah; t0, t1 = letak tepi (0 atas .. 1 bawah)"""
    f = lambda x: naik*(abs(x)/w)**1.9; h = lambda x: max(0, 1-abs(x/w)**2.5)**.7; vs = []; W = W or (-1, 1)
    for j in range(k+1):
        for i in range(n+1): q = W[0]+(W[1]-W[0])*i/n; x = w*S(pi/2*q); a = f(x)-bw*t0*h(x); b = f(x)-bw*t1*h(x); v = j/k; vs.append(kepala_(x*u, Y+a+(b-a)*v, o+tebal*max(0, S(pi*v)*min(1, h(x)*2))**.5))
    s.sementara.append(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, s.kpl, 180))

BIBIR = '#D08A70'
def bibir_(s, Y):
    """senyum hangat, mulut tertutup"""
    Y -= 1.0; a, H = s.sementara, s.kpl; m = mat(BIBIR, .45, 0, .12)
    a.append(tempel([(-10, 1.9), (-5, 1.7), (-1.8, 2.0), (0, 1.5), (1.8, 2.0), (5, 1.7), (10, 1.9), (5, -.2), (0, -1.0), (-5, -.2)][::-1], 0, Y, m, H, .001, .006, 5))
    a.append(tempel([(-8.6, .7), (-4, -.8), (0, -1.2), (4, -.8), (8.6, .7), (5, -2.6), (0, -3.9), (-5, -2.6)][::-1], 0, Y, m, H, .001, .012, 5)); a.append(garis([(-14.5, Y+4.2), (-8, Y+.5), (0, Y-1.0), (8, Y+.5), (14.5, Y+4.2)], .0070, mat('#74392A', .5), H, .009, .4))

def terbuka(s, w, naik, bw, Y, lidah=0, gigi=.42):
    kr = dict(m=mat('#D8CFC4', .5)); lensa(s, w, naik, bw, 1.07, -.55/bw, 1+1.5/bw, Y, mat(BIBIR, .45, 0, .12), .001, .008); lensa(s, w, naik, bw, 1, 0, 1, Y, mat('#4A1417', .5), .0092)
    if lidah: s.sementara.append(tempel(oval(w*.50, bw*.20, 28), 0, Y-bw*.80, mat('#E8707A', .4), s.kpl, .0105, .005))
    lensa(s, w, naik, bw, .95, .03, gigi, Y, mat('#FFFBF3', .22, 0, .5), .0112, .003)
    X = [w*.95*q for q in (-.66, -.45, -.225, 0, .225, .45, .66)]; f = lambda x: naik*(abs(x)/w)**1.9; h = lambda x: max(0, 1-abs(x/w)**2.5)**.7
    s.sementara.append(banyak([([kepala_(x, Y+f(x)-bw*h(x)*(.05+(gigi-.07)*i/5), .0143) for i in range(6)], [.0011]*6) for x in X], kr['m'], s.kpl, 1))

def kaget_(s, Y):
    a, H = s.sementara, s.kpl; Y -= 4.5; a.append(tempel(oval(7.2, 8.4), 0, Y, mat(BIBIR, .45, 0, .12), H, .001, .010)); a.append(tempel(oval(5.4, 6.7), 0, Y, mat('#4A1417', .5), H, .0115)); a.append(tempel(oval(3.8, 2.3, 26), 0, Y-4.0, mat('#E8707A', .4), H, .0125, .004))
    a.append(tempel([(-3.6, .5), (-2, 1.3), (0, 1.6), (2, 1.3), (3.6, .5), (2.8, -.7), (0, -1.0), (-2.8, -.7)][::-1], 0, Y+4.2, mat('#FFFBF3', .22, 0, .5), H, .0125, .002, 3))

def serius_(s, Y):
    a, H = s.sementara, s.kpl; Y -= .4; m = mat(BIBIR, .45, 0, .12); a.append(tempel([(-9, .2), (-4, 1.5), (-1.6, 1.7), (0, 1.2), (1.6, 1.7), (4, 1.5), (9, .2), (4, -.5), (-4, -.5)][::-1], 0, Y, m, H, .001, .006, 5)); a.append(tempel([(-7.5, .3), (0, .3), (7.5, .3), (4.6, -2.5), (0, -3.3), (-4.6, -2.5)][::-1], 0, Y-.5, m, H, .001, .011, 5))
    a.append(garis([(-11.5, Y-.8), (-6, Y-.1), (0, Y-.2), (6, Y-.1), (11.5, Y-.8)], .0072, mat('#74392A', .5), H, .009, .5))

# -------------------------------------------------------------------- baju
def lipatan_(a, z):
    """lipatan halus: dari ketiak, kancing, dan kain yang masuk ke sabuk"""
    A = abs((a+pi) % (2*pi)-pi); w = 0
    for a0, z0, k, t in ((1.05, .98, .30, .0052), (1.18, .91, .34, .0044), (1.25, .83, .30, .0030), (2.05, .97, -.28, .0052), (1.95, .89, -.30, .0042), (2.2, .80, -.22, .0030)): w += .75*t*g1_(z-z0-k*(A-a0)*.45, .014)*g1_(A-a0, .34)
    for z0, k, t in ((.80, .06, .0022), (.93, -.08, .0022)): w += t*g1_(z-z0-k*(A-.15), .011)*ss(.10, .22, A)*ss(.75, .3, A)
    q = ss(.76, .64, z)*ss(.595, .63, z); w += q*(.0036*S(a*13+z*20)+.0022*S(a*21-z*28+1))
    return w

def licin_():
    """kain katun premium: licin, sedikit berkilau"""
    for q in (.66, .62, .60):
        m = kain(PUTIH, q, 460, .02); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Roughness'].default_value = .42; b['Sheen Weight'].default_value = .15
        for n in m.node_tree.nodes:
            if n.type == 'BUMP': n.inputs['Strength'].default_value = .035

def baju_(s):
    """kemeja putih dimasukkan, kerah terbuka tanpa dasi, saku, sabuk; tanpa nama atau jabatan"""
    licin_(); B = s.badan; put = kain(PUTIH, .62, 460, .10); ab = mat('#BFC4CC', .7); jh = mat('#CDD1D8', .7); kn = mat('#EDEBE4', .2, 0, .7)
    gr = lambda P, r=.0017, m=ab: selang(P, [r]*len(P), m, B, 2); jt = lambda P, r=.0011: jahit(P, ab, B, r, .0075, .0055)
    # leher terbuka
    cyl(.086, .20, (0, .004, 1.17), s.k, B, 0, n=48); bk = lambda z: .40*cl((z-1.112)/.10)**.85; s.patch(lambda z: (-bk(z), bk(z)), 1.113, 1.214, s.k, .0065, 12, 14)
    for sg in (1, -1): P = [s.torso(sg*(bk(z)+.012), z, .0085) for z in (1.106+.100*i/12 for i in range(13))]; selang(P, [.0052]*13, put, B, 4)                    # tepi belahan terlipat
    # kerah: penegak + daun kerah runcing, dua lapis
    n = 56; A = [.27+(2*pi-.54)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.246+.026*(1-Co(a))/2))
    def helai(f0, f1, m, k=9, t=.0075):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.022*S(pi*j/k) for j in range(k+1) for a in A]
        o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0; q = o.modifiers.new('b', 'BEVEL'); q.width = .0022; q.segments = 2; q.limit_method = 'ANGLE'
    def bawah(a): d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-.27)/.80); return s.torso(g*(.60+(max(d, .60)-.60)*u if d < 1.07 else d), 1.078+.100*u**.80, .036-.016*u)
    helai(lambda a: atas(a, .116), bawah, put); helai(lambda a: atas(a, .108), lambda a: s.torso(a, 1.185, -.004), put, 5, .005)
    lp = lambda a, j: (lambda p, q: p.lerp(q, j)+(p-Vector((0, .004, p.z))).normalized()*(.022*S(pi*j)+.0056))(atas(a, .116), bawah(a)); jt([lp(a, .87) for a in A[1:-1]])
    for q, d in ((0, .045), (-1, -.045)): jt([lp(A[q]+d, .10+.77*i/12) for i in range(13)])
    # belahan kancing
    s.patch(lambda z: (-.092, .092), .612, 1.112, put, .0055, 6); [gr([s.torso(a, .615+.495*i/26, .0055) for i in range(27)], .0015) for a in (-.095, .095)]; [jt([s.torso(a, .615+.490*i/30, .0066) for i in range(31)]) for a in (-.072, .072)]
    for z in (.665, .755, .845, .935, 1.022, 1.096):
        q = s.torso(0, z, .0085); ball(.0132, q+Vector((0, .0025, 0)), ab, B, 3, (1, .22, 1)); cyl(.0118, .0040, q+Vector((0, .0015, 0)), kn, B, .0012, (90, 0, 0), 28); o = mesh(*ring(.0082, .0116, 0, 28), kn, B, 40); o.location = q+Vector((0, -.0030, 0)); o.modifiers.new('t', 'SOLIDIFY').thickness = .0014
        [ball(.0015, q+Vector((x*.0030, -.0028, y*.0030)), mat('#7E838C', .6), B, 2) for x in (1, -1) for y in (1, -1)]; kapsul(q+Vector((-.003, -.0032, -.003)), q+Vector((.003, -.0032, .003)), .0008, mat('white', .7), B); kapsul(q+Vector((.003, -.0032, -.003)), q+Vector((-.003, -.0032, .003)), .0008, mat('white', .7), B)
    # saku dada (dada kiri tokoh)
    K = [(.36, .990), (.36, .892), (.62, .862), (.88, .892), (.88, .990)]; tp = lambda k, o: [s.torso(.62+(x-.62)*k, .930+(z-.930)*k, o) for i in range(5) for j in range(8) for x, z in ((K[i][0]+(K[(i+1) % 5][0]-K[i][0])*j/8, K[i][1]+(K[(i+1) % 5][1]-K[i][1])*j/8),)]
    lembar(s, [(x-pi/2, z) for x, z in K], put, .0050, 1, pi/2, 5); L = tp(1, .0045); gr(L+L[:1], .0024); jt(tp(.91, .0062)[:32]); gr([s.torso(.36+.52*i/12, .968, .0055) for i in range(13)], .0014); jt([s.torso(.37+.50*i/12, .964, .0060) for i in range(13)])
    # jahitan pundak belakang, lipit punggung, jahitan samping
    P = [s.torso(1.80+(2*pi-3.6)*i/50, 1.112, .0035) for i in range(51)]; gr(P, .0018); jt([p+Vector((0, 0, -.007)) for p in P])
    for sg in (1, -1): gr([s.torso(pi+sg*(.085+.02*u), 1.110-.44*u, .0030) for u in (i/24 for i in range(25))], .0016); gr([s.torso(sg*(pi/2+.12), .625+.30*u, .0025) for u in (i/14 for i in range(15))], .0014)
    s.patch(lambda z: (pi-.075, pi+.075), .625, 1.108, put, .0040, 6); gr([s.torso(pi-.05+.10*i/8, 1.112+.012*(1-(i/4-1)**2)*-1, .0070) for i in range(9)], .0030, put)
    # celana, sabuk, gesper
    cel = kain(MUH['celana'], .78, 500, .12); kt = mat('#121114', .30, 0, .45); pr = mat('#C9CED6', .18, .95); N = 88; f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.84, S(a)), -ry*math.copysign(abs(Co(a))**.84, Co(a)), z))
    Rg = [(.231, .170, .624), (.235, .174, .59), (.238, .172, .54), (.231, .150, .49), (.19, .11, .455), (.10, .05, .44)]; mesh([f(*r, 2*pi*i/N) for r in Rg for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(Rg)-1) for i in range(N)], cel, B, 180)
    pf = [(0, 0), (.004, .005), (.040, .005), (.044, 0)]; mesh([f(.2375+o, .1775+o, .584+h, 2*pi*i/N) for h, o in pf for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(3) for i in range(N)], kt, B, 40)
    for h in (.0075, .0365): jahit([f(.2432, .1832, .584+h, 2*pi*i/160) for i in range(161)], mat('#4A4B52', .6), B, .0008, .007, .005)
    y = -.1845
    for dx, dz, w, h in ((-.034, 0, .008, .056), (.034, 0, .008, .056), (0, .024, .076, .008), (0, -.024, .076, .008)): box((w, .010, h), (dx, y-.005, .606+dz-h/2), pr, B, .0028)
    kapsul((-.030, y-.011, .606), (.030, y-.011, .606), .0030, pr, B); box((.014, .011, .052), (.066, y-.003, .580), kt, B, .003)
    for a in (.72, -.72, 1.7, -1.7, 2.7, -2.7): q = f(.2445, .1845, .577, a); box((.016, .011, .060), q, cel, B, .003, (0, 0, math.degrees(math.atan2(q.x/.244**2, -q.y/.184**2))))
    for sg in (1, -1): P = [f(.2382-.004*(i/10)**2, .1728-.013*(i/10)**2, .578-.062*i/10, sg*(.95+.42*i/10)) for i in range(11)]; gr(P, .0018, mat('#0D0E11', .7))

def lengan_(s, sg, h, sk):
    """lengan kemeja berkerut di siku, ujungnya digulung rapi tiga lapis"""
    A = Vector((sg*.205, 0, 1.095)); e, b = sendi(A, h, .27, .27, sk); P = lentur(A, e, b); L = [0]; put = kain(PUTIH, .60, 460, .025); ab = mat('#BFC4CC', .7)
    for p, q in zip(P, P[1:]): L.append(L[-1]+(q-p).length)
    uj = L[-1]*MUH['uj']; di = lambda l: di_(P, L, max(0, min(L[-1], l))); dl = (A+b)/2-e; dl = dl if dl.length > .02 else Vector((0, -1, 0))
    def rangka(l): T = (di(l+.012)-di(l-.012)).normalized(); I = (dl-T*dl.dot(T)).normalized(); return di(l), I, T.cross(I)
    def pipa(prof, N, m, tutup=0):
        vs = []
        for fr in prof:
            for i in range(N): t = 2*pi*i/N; l, r = fr(t); p, I, J = rangka(l); vs.append(p+I*r*Co(t)+J*r*S(t))
        k = len(prof); o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(k-1) for i in range(N)], m, s.badan, 180); o.shadow_terminator_geometry_offset = .2; o.shadow_terminator_normal_offset = .004; return o
    r0 = lambda l: .0880-.0150*l/uj
    def ker(l, t):
        """kerut: terkumpul di sisi dalam siku, menyebar miring ke luar"""
        c = .5+.5*Co(t); w = 0
        for l0, k, a in ((.30, .010, .0042), (.255, -.014, .0048), (.215, .016, .0040), (.165, -.018, .0032), (.115, .022, .0028)): w += a*g1_(l-l0*uj/.30-k*Co(2*t+l0*9), .0075)*(.30+.70*c)
        return (.6*w+.0016*S(3*t+l*30)*ss(.02, .10, l))*ss(uj-.045, uj-.105, l)
    n = 120; s.sementara.append(pipa([(lambda t, l=.012+(uj-.03)*j/n: (l, r0(l)+ker(l, t))) for j in range(n+1)], 110, put))
    R = r0(uj)+.0015; mi = lambda t: .0045*S(t+1.0)+.0025*S(2*t)
    for l0, l1, o in ((-.086, -.050, .0055), (-.056, -.020, .0095), (-.026, .014, .0150)):                 # lapisan gulungan
        pr = [(l0, -.002), (l0+.001, o*.75), (l0+.005, o), ((l0+l1)/2, o+.0016), (l1-.006, o+.0008), (l1-.001, o-.0012), (l1+.001, o-.006), (l1-.002, o-.012), (l1-.012, o-.016)]; km = lambda t, o=o: .0011*S(5*t+o*900)
        s.sementara.append(pipa([(lambda t, l=l, q=q: (uj+l+mi(t)*(1 if l1 < 0 else .5), R+q+km(t))) for l, q in pr], 56, put))
    for l, q in ((-.0495, .0058), (-.0195, .0100)):                                                       # garis bayangan antar gulungan
        s.sementara.append(pipa([(lambda t, l=l+dx, q=q: (uj+l+mi(t), R+q)) for dx in (0, .0022)], 56, ab))
    P2 = []
    for i in range(73): t = 2*pi*i/72; p, I, J = rangka(uj+.004+mi(t)*.5); r = R+.0166; P2.append(p+I*r*Co(t)+J*r*S(t))
    s.sementara.append(jahit(P2, ab, s.badan, .0010, .0075, .0055))

def jam_(s, E):
    """jam logam perak berantai, wajah gelap; punggung tangan = -Z lokal"""
    a = s.sementara; pk = mat('#CBD1D9', .20, .97); pt = mat('#A7AEB8', .32, .95); x = -.034; r = .0565; n = 26
    for i in range(n):
        t = 2*pi*i/n; c = Vector((x, r*S(t), -r*Co(t)))
        if Co(t) > .82: continue
        for dx, w, m, o in ((0, .0105, pk, .0012), (-.0105, .0088, pt, 0), (.0105, .0088, pt, 0)): b = box((w, .0118, .0058), c+Vector((dx, o*S(t), -o*Co(t))), m, E, .0016); b.rotation_euler = (t+pi, 0, 0); a.append(b)
    a.append(cyl(.0335, .012, (x, 0, -.0660), pk, E, .003, n=56)); o = mesh(*ring(.0255, .0325, 0, 56), pk, E, 40); o.rotation_euler = (pi/2, 0, 0); o.location = (x, 0, -.0672); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .005; q.offset = 0; a.append(o)
    a.append(cyl(.0262, .003, (x, 0, -.0688), mat('#10141D', .12, 0, 1), E, .0005, n=48)); a.append(cyl(.0042, .008, (x+.032, 0, -.0610), pk, E, .001, rot=(0, 90, 0), n=16))
    for t in range(12): u = t*pi/6; b = box((.0050 if t % 3 else .0072, .0016, .0008), (x+.0205*Co(u), .0205*S(u), -.0696), mat('#E9EDF2', .3, .3), E, 0); b.rotation_euler = (0, 0, u); a.append(b)
    for t, l, w in ((.9, .011, .0013), (2.7, .016, .0010)): a.append(selang([Vector((x, 0, -.0697)), Vector((x+l*Co(t), l*S(t), -.0697))], [w]*2, mat('#F2F4F7', .3), E, 2))
    a.append(ball(.0022, (x, 0, -.0697), pk, E, 2))

def sepatu_(s, E):
    """pantofel hitam mengilap + garis jahitan ujung"""
    spv.sepatu_(s, E); lb = lambda t: (.071+.016*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.2)**(1/2.5); tg = lambda t: (.120-.070*ss(.34, .80, t))*max(0, 1-ss(.84, 1, t)**2*.80)
    for t in (.665, .685): P = [Vector(((lb(t)+.0045)*math.copysign(abs(Co(h))**.75, Co(h)), .100-.372*t, .036+(tg(t)+.0045)*S(h)**.80)) for h in (.03+(pi-.06)*i/30 for i in range(31))]; s.sementara.append(jahit(P, mat('#45474E', .5), E, .0011, .0055, .004))

@contextlib.contextmanager
def jadi_muhajir():
    """ganti sementara bagian Dio dengan bagian Pak Muhajir"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lipatan_, baju=baju_, kepala_dio=kepala_muh, mata=mata_, alis=alis_, bibir=bibir_, sepatu=sepatu_, jam=jam_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = MUH
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

KAKI = dict(kaki_ki=(-.145, 0, 0), kaki_ka=(.145, -.01, 0), arah_ki=(0, 0, -14), arah_ka=(0, 0, 14), condong=(-1.5, 0, 0), kepala_rot=(-2.5, 0, 0))
BLK = dict(ki=(-.085, .262, .730), siku_ki=(-1, .25, -.1), jempol_ki=(0, 0, 1), ka=(.080, .320, .705), siku_ka=(1, .25, -.1), jempol_ka=(0, 0, 1))
POSE = dict(punggung=BLK,
            sedekap=dict(ka=(-.055, -.352, .905), siku_ka=(1, -.55, -.8), bentuk_ka='rebah', jempol_ka=(0, -.15, 1), ki=(.075, -.262, .893), siku_ki=(-1, -.35, -1), bentuk_ki='selip'),
            arah={**BLK, **dict(ka=(.590, -.310, 1.030), siku_ka=(.2, .3, -1), bentuk_ka='tunjuk', jempol_ka=(-.2, 0, 1), lirik=(3, 0), kepala_rot=(-2, 0, 14))})
SANTAI = {**KAKI, **POSE['punggung']}
EKS = dict(ramah={}, gigi=dict(mulut='gigi'), tawa=dict(mulut='tawa', mata='senang', naik=1.5, kepala_rot=(-4, 3, 0)), kaget=dict(mulut='kaget', mata='lebar', naik=2, alis=-.15), serius=dict(mulut='serius', alis=.28, naik=-1.6))

class Muhajir(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with jadi_muhajir(): super().__init__('dio', loc, rot, skala)
        bpy.data.objects.remove(s.pinggul); s.pinggul = None
    def torso(s, a, z, o=0):
        with jadi_muhajir(): return super().torso(a, z, o)
    def pose(s, **k):
        k = {**SANTAI, **k}
        with jadi_muhajir():
            super().pose(**k); buang = [dio.kain(PUTIH), mat('white', .6), mat(MUH['lis'], .7)]
            for o in [o for o in s.sementara if o.type == 'CURVE' and o.parent == s.badan and o.data.materials[0] in buang]: s.sementara.remove(o); bpy.data.objects.remove(o)       # lengan kaus Dio diganti lengan_
            for sg, n in ((-1, 'ki'), (1, 'ka')): lengan_(s, sg, k[n], k['siku_'+n])
        return s
    def wajah(s, mulut='senyum', mata='buka', **k):
        m = dict(kaget=kaget_, serius=serius_).get(mulut); lain = mulut in ('gigi', 'tawa') or m; super().wajah(mulut='' if lain else mulut, mata=mata, **k); Y = -30.5
        if m: m(s, Y)
        elif mulut == 'gigi': terbuka(s, 14.5, 5.4, 7.6, Y-.6, 0, .80)
        elif mulut == 'tawa': terbuka(s, 15, 5.0, 14.5, Y+.4, 1, .36)
        kumis_(s, dict(tawa=.8, gigi=.5, kaget=.6, teriak=.8).get(mulut, 0), dict(tawa=8.6, gigi=2.2, kaget=6.6, teriak=11, o=6).get(mulut, 0), dict(kaget=.86, tawa=1.05, gigi=1.04, o=.86).get(mulut, 1))
    def tangan(s, p, d, up, bentuk, sg):
        """tangan dengan ruas jari dan kuku; +Z lokal = telapak (tangan ki dicerminkan)"""
        d = Vector(d).normalized(); up = Vector(up); up = (up-d*up.dot(d)).normalized(); E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, up, d.cross(up)*sg)).transposed().to_4x4(); a, k = s.sementara, s.k; a.append(E); ku = mat('#F8D5BC', .28, 0, .45)
        def jari(P, r, kuku=1):
            Q = catmull(P, 6); n = len(Q)-1; R = [r*(1-.14*i/n)*(1+.035*S(i/n*pi*3)) for i in range(n+1)]; T = (Q[-1]-Q[-2]).normalized(); e = R[-1]
            for i in range(1, 6): t = pi/2*i/5; Q.append(Q[n]+T*e*S(t)); R.append(max(.0008, e*Co(t)))
            a.append(selang(Q, R, k, E)); return Q[n], T, e
        def kuku(ujung, luar): q, T, e = ujung; o = Vector(luar); o = (o-T*o.dot(T)).normalized(); b = ball(1, q+T*e*.12+o*e*.74, ku, E, 3); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = Matrix((T, o.cross(T), o)).transposed().to_quaternion(); b.scale = (e*.66, e*.60, e*.36); a.append(b)
        if bentuk == 'selip': a.append(ball(.0500, (0, 0, 0), k, E, 4)); return E                            # tangan terselip di balik lengan (bersedekap)
        a.append(selang(catmull([(-.030, 0, 0), (-.005, 0, 0), (.020, 0, 0), (.050, 0, 0)], 5), [.0504-.012*ss(.55, 1, i/15) for i in range(16)], k, E)); a.append(ball(.074, (.052, 0, 0), k, E, 4, (1.05, .98, .66))); a.append(ball(.040, (.030, .034, .022), k, E, 3, (1.15, .9, .8)))
        if bentuk not in ('buka', 'rebah'): a.append(ball(.042, (.090, .020, .026), k, E, 4, (.86, 1.0, .92)))
        kep = lambda y, i: jari([(.080, y, -.016), (.118-.004*i, y*1.04, -.004), (.134-.005*i, y*1.05, .026), (.112-.004*i, y*1.02, .054), (.084, y, .056)], .0222-.0008*i)
        Yj = (.044, .015, -.015, -.043)
        if bentuk == 'rebah':                                               # jari merangkul lengan
            for i, (y, l) in enumerate(((.050, .098), (.017, .110), (-.017, .104), (-.049, .086))): q = Vector((.082, y, -.004)); kuku(jari([q, q+Vector((l*.45, 0, .000)), q+Vector((l*.80, 0, .014)), q+Vector((l*.98, 0, .040))], .0220 if i < 3 else .0200), (.6, 0, -1))
            kuku(jari([(.030, .045, .008), (.066, .082, .006), (.104, .098, .010)], .0240), (0, .5, -1))
        elif bentuk == 'buka':
            for i, (y, an, l) in enumerate(((.050, 17, .098), (.018, 5, .112), (-.017, -7, .104), (-.049, -21, .084))): t = math.radians(an); v = Vector((Co(t), S(t), 0)); q = Vector((.082, y, -.004)); kuku(jari([q, q+v*l*.40+Vector((0, 0, -.004)), q+v*l*.75, q+v*l+Vector((0, 0, .008))], .0225 if i < 3 else .0200), (0, 0, -1))
            kuku(jari([(.030, .045, .008), (.062, .092, .010), (.092, .130, .012)], .0245), (-.3, .3, -1))
        else:
            [kep(y, i) for i, y in enumerate(Yj) if not (i == 0 and bentuk == 'tunjuk')]
            if bentuk == 'tunjuk': kuku(jari([(.080, .044, -.006), (.130, .046, -.006), (.180, .046, -.002), (.222, .045, .004)], .0225), (0, 0, -1))
            if bentuk == 'jempol': kuku(jari([(.040, .040, .012), (.050, .085, .004), (.050, .125, -.002), (.046, .155, -.008)], .0262), (-.55, .1, -1))
            else: kuku(jari([(.030, .046, .020), (.058, .057, .046), (.086, .042, .080), (.098, .012, .089)], .0238), (.35, .35, 1))
        if sg > 0: dio.jam(s, E)
        return E

def ruang_bos():
    """ruang kerja pimpinan saat senja: panel kayu, jendela kota, meja besar, kursi kulit, rak piala; tanpa tulisan jabatan"""
    from ruang import kayu_, bidang, tegak, lampu_area, piala, pot
    R = random.Random(4); wn, wt, em = mat('#4A2C1C', .38, 0, .25), mat('#2A1810', .45), mat('gold', .22, .9); Y = 3.4; H = 4.2
    bidang(-6, 6, -9, Y, -.03, mat('#2A1A12', .6)); kayu_(-4.5, 4.5, -3, Y, -.021, 5, .26, ('#5A3824', '#64402A', '#523220', '#6B452D'))
    box((3.3, 2.6, .012), (0, .3, 0), mat('#3E151C', .95), None, .004); box((3.05, 2.35, .014), (0, .3, 0), mat('#561D27', .95), None, .004)
    box((6.2, .10, H), (-2.35, Y+.10, 0), wt, None, 0); [box((.155, .05, H-.30), (-5.2+.19*i, Y+.03, .16), wn, None, .010) for i in range(30)]; box((9.6, .10, .16), (0, Y, 0), wt, None, .01); box((9.6, .16, .22), (0, Y, H-.18), wt, None, .01); box((9.6, .02, .018), (0, Y-.085, H-.185), em, None, 0)
    # jendela dan kota senja
    W = bpy.data.materials.new('senja'); W.use_nodes = True; n = W.node_tree; b = n.nodes['Principled BSDF']; g = n.nodes.new('ShaderNodeTexCoord'); x = n.nodes.new('ShaderNodeSeparateXYZ'); c = n.nodes.new('ShaderNodeValToRGB'); n.links.new(g.outputs['Generated'], x.inputs[0]); n.links.new(x.outputs[2], c.inputs[0]); n.links.new(c.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .95; b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    e = c.color_ramp.elements; e[0].color = (*lin('#FFB45E'), 1); e[1].position = .75; e[1].color = (*lin('#2E4478'), 1); q = e.new(.24); q.color = (*lin('#F08A5A'), 1); q = e.new(.40); q.color = (*lin('#8A6A96'), 1); tegak(-1, 9, -.5, 8, 9, W)
    for i in range(26):
        x0 = .8+.27*i+R.uniform(-.1, .1); w, h = R.uniform(.26, .46), R.uniform(1.2, 2.9); y = 7.2+R.random()*1.2; box((w, .3, h+.5), (x0, y, -.5), mat(R.choice(('#2B3350', '#343B5C', '#232A44')), .7), None, 0)
        for a in range(3):
            for k in range(int(h/.17)):
                if R.random() < .45: box((w*.17, .01, .07), (x0+(a-1)*w*.29, y-.16, .05+.17*k), mat('#FFD58A', .5, emit=1.6), None, 0)
    for z in (.42, H-.25): box((4.2, .12, .09), (2.85, Y, z), wt, None, .008)
    for i in range(4): box((.07, .12, H-.6), (.80+1.32*i, Y, .42), wt, None, .008)
    box((4.2, .10, .42), (2.85, Y+.05, 0), wn, None, .008); [box((.085, .10, H-.35), (.56+.075*i, Y-.14, .10), mat('#7A2A33', .85), None, .03) for i in range(4)]
    # rak berlampu
    for x0 in (-2.35, -1.25):
        box((1.02, .06, 2.45), (x0, Y-.02, .30), mat('#1E130D', .5), None, 0)
        for z in (.30, .90, 1.50, 2.10, 2.72): box((1.06, .34, .045), (x0, Y-.17, z), wn, None, .006); z < 2.7 and box((.90, .015, .012), (x0, Y-.10, z+.575), mat('#FFD9A0', .5, emit=5), None, 0)
        for sg in (1, -1): box((.045, .34, 2.46), (x0+sg*.51, Y-.17, .30), wn, None, .006)
        for j, z in enumerate((.345, .945, 1.545, 2.145)):
            if (j+(x0 > -2)) % 2: piala((x0-.22, Y-.20, z), .95); piala((x0+.20, Y-.20, z), .75)
            else:
                u = x0-.42
                while u < x0+.30: w = R.uniform(.035, .065); box((w, .20, R.uniform(.28, .42)), (u+w/2, Y-.18, z), mat(R.choice(('#7E1F2A', '#1F3B5C', '#C9A24A', '#2F5E4E', '#D8CDB8', '#3A3F4A')), .55), None, .004); u += w+.004
    # meja, kursi kulit, lampu
    box((2.5, .95, .075), (0, 1.75, .74), wn, None, .014); box((2.3, .06, .60), (0, 1.36, .10), wn, None, .008); box((2.1, .02, .46), (0, 1.325, .17), wt, None, .006); [box((.42, .80, .72), (sg*.98, 1.78, .02), wn, None, .010) for sg in (1, -1)]; box((2.5, .012, .014), (0, 1.274, .765), em, None, 0)
    kl = mat('#3A2018', .34, 0, .35); hull([(x, y, z) for x in (-.36, .36) for y, z in ((2.60, .55), (2.72, .55), (2.86, 1.62), (2.74, 1.62))], kl, None, .07); [box((.62, .05, .012), (0, 2.655+.028*i, .92+.20*i), mat('#0B0807', .5), None, 0) for i in range(3)]
    G = (.74, 1.72, .815); cyl(.10, .025, G, em, None, .006); cyl(.012, .34, G, em, None, 0, n=14); cyl(.17, .17, (G[0], G[1], G[2]+.30), mat('#FFE2AE', .6, emit=1.6), None, 0, n=40, r2=.11); box((.30, .22, .05), (-.75, 1.62, .815), mat('#7E1F2A', .5), None, .006, (0, 0, 14)); box((.28, .20, .04), (-.74, 1.62, .865), mat('#1F3B5C', .5), None, .006, (0, 0, 6)); pot((2.35, 2.35, 0), .95, '#C9A24A')

def cahaya_bos():
    from ruang import dunia_, lampu_area
    dunia_('#B9C6E6', .16); lampu_area((-2.0, -4.4, 3.0), 1.7, 215, '#FFE6C6', (0, 0, 1.4)); lampu_area((2.4, 1.0, 2.7), .7, 85, '#FFA04E', (0, 0, 1.5)); lampu_area((-2.2, 1.0, 2.7), .7, 50, '#FFB870', (0, 0, 1.5)); lampu_area((2.6, -4.6, 1.6), 2.2, 26, '#BFD2FF', (0, 0, 1.2)); lampu_area((0, 1.8, 3.2), 2.0, 45, '#FFD9A6', (0, 2.6, .8)); lampu_area((5.0, 5.5, 3.2), 2, 60, '#FF9A55', (0, 1.5, .5))

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); bpy.context.scene.render.use_persistent_data = False; w, h = 1080, 1920; t = (0, 0, 1.6)
        if n == 'poster':
            ruang_bos(); cahaya_bos(); M = Muhajir((0, 0, .012), 4); M.pose(**POSE['sedekap'], kepala_rot=(-1, 0, -3)); camera((0, 0, 1.17), 4.7, 4, -7, 65); render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp); continue
        stage('#B9C4D0', power=1.45, fill=.50); M = Muhajir((0, 0, 0), {'samping': 90, 'belakang': 180, 'wajah34': 34, 'punggung': 150}.get(n, 0)); M.pose(**{**EKS.get(n, {}), **POSE.get('punggung' if n == 'belakang' else n, {})})
        for p, e, sz, c in (((-2.6, -4.5, 3.6), 42, 2.2, '#FFF0DC'), ((2.8, 2.6, 3.8), 95, 1.4, '#DCE9FF'), ((-2.4, 2.4, 3.6), 45, 1.2, '#FFE2C2')): lampu_area(p, sz, e, c, t)
        if n in ('badan', 'samping', 'belakang', 'punggung', 'sedekap', 'arah'): camera((.17 if n == 'arah' else 0, 0, 1.07), 9, 0, 1, 128 if n != 'arah' else 110)
        elif n == 'banding': M.G.location = (.475, 0, 0); D = Tokoh('dio', (-.475, 0, 0), 0); D.pose(ki=(-.34, -.09, .67), siku_ki=(-1, .25, .1), ka=(.34, -.09, .67), siku_ka=(1, .25, .1), kaki_ki=(-.135, 0, 0), kaki_ka=(.135, 0, 0)); camera((0, 0, 1.07), 9, 0, 1, 93)
        else: camera((0, 0, 1.655), 8, 0, 0, 218 if n.startswith('wajah') else 262); w, h = (1080, 1350) if n.startswith('wajah') else (1080, 1080)
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
