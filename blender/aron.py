"""Aron: teman sales Dio. Kulit lebih putih, poni lurus sedikit bergelombang, ceria, hobi bola, KIDAL. Setinggi Dio, sedikit lebih ramping.
  from aron import Aron, bola;  A = Aron(loc, rot, skala);  A.pose(mulut='lebar', ...);  A.pegang_bola()      # skala sama dengan Dio
Memakai kerangka Tokoh/Dio; selama dibangun, bagian wajah, badan, baju dan sepatu di modul dio diganti sementara, jadi Dio tidak berubah.
Tangan/kaki KIRI Aron = sisi +X = 'ka' (kanan layar). Jam tangan di pergelangan kanan karena kidal.
mulut: 'senyum' (bawaan), 'lebar', 'kaget', 'gol', 'kecewa'. mata: 'buka', 'lebar', 'sipit' (mata tersenyum).
python aron.py <folder> <badan,samping,belakang,senyum,kaget,gol,kecewa,tinggi,tendang,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
TINGGI = 1.0                                 # semua sales sama tinggi
ARON = dict(kulit='#FFDEC2', baju=NAVY, celana='#E2D4BB', sol='#15171C', sepatu='#F6F6F4', rambut='#14110F', lengan='pendek', nama='ARON')
BADAN_ = [(z, x*.935, y*.94) for z, x, y in dio.BADAN[:-1]]+[dio.BADAN[-1]]
g1_ = lambda x, w: math.exp(-(x/w)**2)
baju_dio = dio.baju

def kepala_(az, el, o=0):
    """kepala lonjong: pipi halus, dagu bulat kecil, hidung mungil membulat"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.4; A = (az+180) % 360-180; B = abs(A)
    lebar = .885-.066*ss(-.42, -.98, z)+.026*g1_(z+.36, .28)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.94)**p+(abs(z)/1.155)**p)**(1/p)
    r += .022*g1_(A, 13)*g1_(el+60, 12)+.012*g1_(B-32, 14)*g1_(el+17, 12)                                    # dagu, tulang pipi
    if B < 30: r += .118*g1_(A, 5.0)*g1_(el+10.5, 4.6)+.030*g1_(A, 3.6)*g1_(el+2, 8)+.036*g1_(B-6.6, 2.7)*g1_(el+12.2, 2.9)
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- rambut ikal
TB_ = [(0, 36), (22, 37), (36, 36), (46, 30), (53, 20), (59, 6), (64, -5), (70, -13), (76, -13), (82, -2), (89, 4), (97, 1), (105, -18), (115, -32), (130, -38), (180, -40)]
batas_ = lambda az: kurva(TB_, abs((az+180) % 360-180))
def arah_(x, th): c = math.sqrt(max(0, 1-x*x)); y, z = -c*Co(th), c*S(th); return math.degrees(math.atan2(x, -y)), math.degrees(asin(z))
def tebal_(az, el):
    """tebal rambut: atas mengembang, samping tipis rapi"""
    A = abs((az+180) % 360-180); at = ss(14, 52, el); return .021+.050*at+.010*at*g1_(A, 60)+.014*ss(100, 150, A)*ss(-38, 5, el)*(1-at)
def rambut_(s):
    H = s.kpl; m = mat(ARON['rambut'], .40, 0, .14); R = random.Random(21); N, K = 420, 90; rg = lambda x: 1-(1-abs(S(x)))**2.0; vs = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N):
            az = -180+360*i/N; e0 = batas_(az); el = 90-(90-e0)*u; a = math.radians(az)
            g = rg(a*17+1.1*S(math.radians(el*9))+.6*S(a*5))-1; h = rg(a*46+S(math.radians(el*12)))-1; k = ss(.05, .25, u)
            vs.append(kepala_(az, el, (tebal_(az, el)+k*(.0050*g+.0018*h))*max(0, 1-u**10)**.55-.005*u**20))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    def lok(Q, w, t=.62, G=12, p=5):
        """gumpal ikal: gemuk di tengah, runcing di ujung, dengan alur helai"""
        n = len(Q); vv = []
        for i, q in enumerate(Q):
            T = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = (q-T*q.dot(T)).normalized(); Bn = T.cross(N_); u = i/(n-1); f = w*(min(1, .25+u*3)**.7)*max(0, 1-u**p)**.55+.0008
            for g in range(G*2): b = pi*g/G; k = 1-.17*(g % 4 == 0); vv.append(q+Bn*f*k*Co(b)+N_*f*t*k*S(b))
        M = 2*G; mesh(vv, [(i*M+g, i*M+(g+1) % M, (i+1)*M+(g+1) % M, (i+1)*M+g) for i in range(n-1) for g in range(M)]+[tuple(range(M)), tuple((n-1)*M+g for g in range(M))], m, H, 180)
    def ikal(x0, t0, t1, w, geser=0, amp=.030, f=1.6, ph=0, naik=.004, jatuh=.016, n=44):
        """mengalir dari ubun-ubun; t0, t1 derajat (0 = depan mata, 90 = puncak, 180 = belakang)"""
        Q = []
        for i in range(n+1):
            u = i/n; q = 2*pi*f*u+ph; A = amp*(.45+.75*u); x = max(-.93, min(.93, x0+geser*u*u+A*S(q))); az, el = arah_(x, math.radians(t0+(t1-t0)*u)); d = el-batas_(az)
            o = tebal_(az, max(el, batas_(az)))*ss(-26, 4, d)+jatuh*(1-ss(-26, 4, d))+naik+A*.42*Co(q); Q.append(kepala_(az, el, o*min(1, .55+u*3)))
        lok(Q, w)
    for i in range(46): ikal(R.uniform(-.80, .80), R.uniform(95, 150), R.uniform(48, 70), R.uniform(.028, .040), R.uniform(-.08, .10), R.uniform(.007, .015), R.uniform(.7, 1.1), R.uniform(0, 6.28), R.uniform(.002, .012))
    for i in range(52): t = R.uniform(105, 165); ikal(R.uniform(-.78, .78), t, min(218, t+R.uniform(40, 62)), R.uniform(.026, .036), R.uniform(-.05, .05), R.uniform(.005, .012), R.uniform(1.2, 1.9), R.uniform(0, 6.28), R.uniform(-.004, .005))
    def keriting(az, el, L, w, putar, hook, ph, naik, goyang=15, f=.85, n=60):
        """helai poni: hampir lurus, menyamping, ujung sedikit melengkung; L panjang (derajat)"""
        Q = []; a, e = az, el; L *= .70+.10*S(az*1.7)                  # panjang dibuat tidak rata
        for i in range(n+1):
            u = i/n; d = e-batas_(a); o = tebal_(a, max(e, batas_(a)))*ss(-20, 3, d)+.026*(1-ss(-20, 3, d))+naik+.004*S(2*pi*f*u+ph); Q.append(kepala_(a, e, o*min(1, .6+u*3)))
            h = math.radians(-90+17+goyang*S(2*pi*f*u+ph)+hook*.13*ss(.55, 1, u)); a += Co(h)*L/n/max(.35, Co(math.radians(e))); e += S(h)*L/n
        lok(Q, w*1.12, .55, 12, 2.8)
    for az, el, L, w, pt, hk, ph, nk in ((-60, 46, 42, .036, 1, 190, .4, .004), (-49, 58, 48, .040, 1, 230, 2.4, .010), (-36, 62, 54, .042, 1, 250, .8, .006), (-24, 64, 50, .044, -1, 230, 3.2, .014), (-13, 65, 57, .044, 1, 260, 1.4, .008), (0, 66, 52, .044, 1, 240, 4.0, .016),
                                         (11, 65, 58, .044, -1, 260, .2, .008), (23, 64, 50, .043, 1, 250, 2.8, .015), (34, 62, 54, .042, -1, 240, 1.0, .006), (46, 58, 48, .040, -1, 220, 3.6, .011), (58, 47, 42, .036, -1, 190, 1.8, .004)): keriting(az, el, L, w, pt, hk, ph, nk)
    for az, el, L, w, pt, hk, ph, nk in ((-42, 68, 38, .038, -1, 240, 1.0, .026), (-19, 71, 38, .040, 1, 250, 2.6, .030), (5, 72, 38, .040, -1, 250, .6, .030), (28, 70, 38, .040, 1, 240, 3.0, .028), (48, 66, 36, .036, -1, 230, 1.6, .024)): keriting(az, el, L, w, pt, hk, ph, nk)

def kulit_pipi(s):
    """rona merah muda halus di pipi, hidung dan telinga menyatu dengan kulit"""
    o = max((c for c in s.kpl.children if c.type == 'MESH'), key=lambda c: len(c.data.vertices)); me = o.data; ca = me.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT')
    for v in me.vertices:
        q = v.co.normalized(); az, el = math.degrees(math.atan2(q.x, -q.y)), math.degrees(asin(q.z)); k = .42*g1_(abs(az)-31, 11)*g1_(el+15, 7.5)+.18*g1_(az, 7)*g1_(el+10, 6); ca.data[v.index].color = (k, k, k, 1)
    m = s.k.copy(); me.materials[0] = m; t = m.node_tree; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'rona'; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'
    b = t.nodes['Principled BSDF']; x.inputs[6].default_value = b.inputs['Base Color'].default_value; x.inputs[7].default_value = (*lin('#F2907F'), 1); t.links.new(a.outputs[0], x.inputs[0]); t.links.new(x.outputs[2], b.inputs['Base Color'])

def kepala_aron(s):
    H, k = s.kpl, s.k; kulit_pipi(s)
    for sg in (1, -1):
        ball(.100, kepala_(sg*92, -5, .003), k, H, 4, (.44, .72, 1.08)); ball(.058, kepala_(sg*85, -4, .028), mat('#F3BFA4', .7), H, 3, (.30, .55, 1.0)); ball(.032, kepala_(sg*91, -16, .022), k, H, 3, (.6, .8, 1))
        P = catmull([kepala_(sg*b, e, .039+h) for b, e, h in ((84, 1, -.012), (88, 9, .006), (94, 9, .012), (99, 1, .010), (99, -8, .006), (95, -17, .002), (89, -19, -.006))], 6); selang(P, [.0125*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(1.25, .60, 14), sg*2.9, -14.9, mat('#B5705C', .8), H, .002, .0005, 2)
    rambut_(s)

# -------------------------------------------------------------------- wajah
def mata_(s, sg, jenis, lirik):
    """kelopak tunggal, bulat ramah, ujung luar sedikit turun"""
    a, H = s.sementara, s.kpl; X, Y = 19.5, .5; hit = mat(GELAP, .3, 0, .4); rx, up, lo = {'buka': (9.4, 7.2, 6.0), 'lebar': (10.2, 11.0, 9.6), 'sipit': (10.0, 7.0, .8)}[jenis]
    up, lo = up*dio.KELOPAK[0], lo*dio.KELOPAK[0]
    f = lambda x: max(0, 1-abs(x/rx)**2.2)**.60; ty = lambda x: -.75*sg*x/rx; lk = (lambda x: 1.2*(1-(x/rx)**2)) if jenis == 'sipit' else (lambda x: 0)
    hi = lambda x: up*f(x)+ty(x); lw = lambda x: -lo*f(x)+lk(x)*2+ty(x); xs = [-rx+2*rx*i/24 for i in range(25)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, min(lw(x), hi(x)-.02)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FBF9F7', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.5, max(-3, min(3, ly*.8))+(2.0 if jenis == 'sipit' else 0)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.12*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    k = .90 if jenis == 'lebar' else 1; bulat(6.0*k, mat('#120B08', .25), .0105); bulat(5.1*k, mat('#3E2416', .3, 0, .15), .0118); bulat(3.0*k, hit, .0131); bulat(1.55 if jenis != 'sipit' else 1.2, mat('#FFFFFF', .2, emit=.8), .0146, 1.8, 2.3 if jenis != 'sipit' else 1.6, 16); bulat(.7, mat('#FFFFFF', .2, emit=.5), .0146, -2.0, -1.6, 12)
    a.append(garis([(sg*X+x*1.02, Y+hi(x)+.4) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.03)], .0098, hit, H, .009, .45)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.8, -rx*.3, rx*.3, rx*.8)], .0030, mat('#B5705C', .6), H, .006, .3))
    if jenis == 'sipit': a.append(garis([(sg*X+x, Y+lw(x)-2.9) for x in (-rx*.7, -rx*.25, rx*.25, rx*.7)], .0040, mat('#E9B09C', .7), H, .0005, .2))          # kantung mata tersenyum

def alis_(s, sg, y, miring, X=19.5):
    """alis lurus agak tipis, ujung membulat"""
    y -= 4.2; P = [(-10.6, -1.7), (-10.4, 1.3), (-3, 2.6), (5, 2.7), (12.4, .2), (5, -.5), (-3, -1.0)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 6)][:-1]
    t = math.radians(miring*26-3); c, n = Co(t), S(t); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, mat('#1C1512', .6), s.kpl, .001, .012, 5))

def mulut_(s, jenis):
    a, H = s.sementara, s.kpl; Y = -29.5; bb, gl, gg, lid = mat('#DB8478', .45, 0, .08), mat('#4A0E14', .5), mat('#FFFDF8', .22, 0, .5), mat('#EE6F78', .42); gr = mat('#8E4038', .5)
    def buka(w, at, bw, ck, gigi, p=2.3, lidah=1, rim=1.25, y0=0):
        """ck: lengkung sudut ke atas (+) atau ke bawah (-)"""
        n = 28; X = [-w+2*w*i/n for i in range(n+1)]; f = lambda x: ck*(x/w)**2+y0; h = lambda x: max(0, 1-abs(x/w)**p)**.62; U = lambda x: f(x)+at*h(x); D_ = lambda x: f(x)-bw*h(x); my = y0+(at-bw)/2+ck*.3
        P = lambda e: [(x*(1+e/w), U(x)+e*(.5+.5*h(x))) for x in X]+[(x*(1+e/w), D_(x)-e*(.5+.5*h(x))) for x in X[-2:0:-1]]
        T = lambda L, m, o, t=0, r=7: a.append(tempel([(x, y-my) for x, y in L], 0, Y+my, m, H, o, t, r)); T(P(rim), bb, .001, .009); T(P(0), gl, .0105)
        if lidah: a.append(tempel([(x, y) for x, y in oval(w*.55, bw*.24, 28)], 0, Y+y0-bw*.74, lid, H, .0122, .003, 4))
        if gigi:
            L = [(x*.95, U(x)-.05*h(x)) for x in X]+[(x*.95, max(D_(x)+.3, U(x)-gigi*h(x)**.6)) for x in X[-2:0:-1]]; yy = sum(q[1] for q in L)/len(L); a.append(tempel([(x, y-yy) for x, y in L], 0, Y+yy, gg, H, .0128, .003, 5))
    if jenis == 'senyum':
        a.append(tempel([(-9, .8), (-4, -.2), (0, -.6), (4, -.2), (9, .8), (5, -2.0), (0, -3.0), (-5, -2.0)][::-1], 0, Y-.8, bb, H, .001, .009, 5)); a.append(garis([(-14.5, Y+4.4), (-8, Y+.5), (0, Y-1.1), (8, Y+.5), (14.5, Y+4.4)], .0070, gr, H, .009, .4))
    elif jenis == 'lebar': buka(15.5, .6, 11.0, 5.2, 4.8, y0=-1.0)
    elif jenis == 'kaget': buka(6.8, 6.2, 8.6, 0, 0, 2.0, 1, 1.5, -1.5)
    elif jenis == 'gol': buka(14.2, 3.6, 18.0, 3.0, 4.6, 2.6)
    elif jenis == 'kecewa':
        a.append(garis([(-10.5, Y-5.2), (-6, Y-1.5), (0, Y-.2), (6, Y-1.5), (10.5, Y-5.2)], .0082, gr, H, .009, .4)); a.append(tempel([(-6.4, -.6), (0, 1.0), (6.4, -.6), (4.4, -3.0), (0, -3.8), (-4.4, -3.0)][::-1], 0, Y-2.6, bb, H, .001, .015, 5)); a.append(garis([(-4, Y-10.2), (0, Y-9.4), (4, Y-10.2)], .0042, mat('#E0A38E', .7), H, .001, .3))
    if jenis in ('senyum', 'lebar', 'gol'):                                                                   # lesung pipi
        w = {'senyum': 18.2, 'lebar': 20.6, 'gol': 19.6}[jenis]; [a.append(garis([(sg*w, Y+7.4), (sg*(w+1.7), Y+4.8), (sg*(w+1.1), Y+1.8)], .0046, mat('#D9917C', .7), H, .0002, .2)) for sg in (1, -1)]

# -------------------------------------------------------------------- baju, sepatu, jam
def baju_(s):
    """seragam yang sama dengan Dio + lis putih di kerah + kartu nama ARON"""
    asli = s.tulis; s.tulis = lambda t, z, x, *q: asli(t, .0235, .158, *q) if z == .026 else asli(t, z, x, *q)          # bordir dada digeser karena badan lebih ramping
    baju_dio(s); del s.tulis; B = s.badan; pth = mat('white', .5)
    def bawah(a): d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-.13)/.80); return s.torso(g*(.50+(max(d, .5)-.50)*u if d < .93 else d), 1.078+.098*u**.85, .040-.022*u)
    E = [bawah(.13+(2*pi-.26)*i/96) for i in range(97)]; atas = lambda a: Vector((.108*1.02*S(a), -.108*Co(a)+.004, 1.262+.012*(1-Co(a))/2)); tj = lambda a: [atas(a).lerp(bawah(a), j/8)+(atas(a)-Vector((0, .004, atas(a).z))).normalized()*.022*S(pi*j/8) for j in range(9)]
    for P in (E, tj(.13), tj(2*pi-.13)): selang(P, [.0048]*len(P), pth, B, 4)
    y = s.torso(0, .76).y-.022-.0125; bi = mat(NAVY, .5); box((.112, .003, .030), (0, y, .703), bi, B, 0); text('DAIHATSU', .0135, (0, y-.002, .7125), pth, B, depth=.0006, bevel=0)
    box((.050, .003, .056), (0, y, .640), mat('#BFD9EE', .5), B, 0); ball(.0125, (0, y-.001, .677), mat('#5B6B84', .6), B, 3, (1, .22, 1)); o = ball(.021, (0, y-.001, .646), mat('#5B6B84', .6), B, 3, (1, .13, .72))
    text('ARON', .036, (0, y-.0005, .598), bi, B, depth=.0008, bevel=0)

def sepatu_(s, E):
    """sneaker putih, panel hitam di tumit, samping dan ujung; sol hitam"""
    add = s.sementara.append; y0, y1 = .098, -.270; pt, ht = mat('#F6F6F4', .42, 0, .15), mat('#17181D', .5, 0, .1)
    lb = lambda t: (.069+.017*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.4)**(1/2.6); tg = lambda t: (.130-.018*math.exp(-((t-.20)/.14)**2)-.070*ss(.40, .90, t))*max(0, 1-ss(.86, 1, t)**2*.80)*(1 if t > .06 else .72+.28*(t/.06))
    def P(t, th, o=0): c, q = Co(th), S(th); w, h = lb(t)+o, tg(t)+o; return Vector((w*math.copysign(abs(c)**.72, c), y0+(y1-y0)*t+(o if t < .1 else -o if t > .9 else 0), .043+h*q**.80))
    def kul(ft, h0, h1, m, o, n=12, k=16):
        """ft(j/k) -> (t0, t1): lembar mengikuti badan sepatu"""
        vs = []
        for j in range(k+1): t0, t1 = ft(j/k); vs += [P(cl(t0+(t1-t0)*i/n), h0+(h1-h0)*j/k, o) for i in range(n+1)]
        add(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, E, 180))
    kul(lambda j: (0, 1), 0, pi, pt, 0, 44, 30); kul(lambda j: (0, .15+.05*S(pi*j)), .02, pi-.02, ht, .0035, 8, 24)
    for q in (0, 1): w = lambda h: pi-h if q else h; kul(lambda j: (.24+.34*j**1.5, .42+.22*j), w(.06), w(1.02), ht, .0036, 8, 18)                       # ayunan samping
    kul(lambda j: (.44, .74), pi/2-.36, pi/2+.36, ht, .0040, 12, 12)                                                                      # lidah sepatu
    def sol(z0, z1, o, m, naik=0):
        n = 44; R = [(lb(i/n)+o, y0+o*.9+(y1-y0-1.8*o)*i/n, i/n) for i in range(n+1)]; L = [(w, y, t) for w, y, t in R]+[(-w, y, t) for w, y, t in reversed(R)]; nn = len(L)
        up = lambda t: naik*ss(.78, 1, t); vs = [Vector((x, y, z+up(t))) for z in (z0, z1) for x, y, t in L]; add(mesh(vs, [(i, (i+1) % nn, nn+(i+1) % nn, nn+i) for i in range(nn)]+[tuple(range(nn)), tuple(nn+i for i in range(nn))], m, E, 40))
    sol(0, .026, .011, ht, .006); sol(.025, .046, .0120, mat('#FBFBF9', .5), .004); sol(.045, .052, .0085, ht, .003); lace = mat('#FFFFFF', .7)
    for j in range(5): t = .46+.055*j; add(selang([P(t+.012*abs(i-4)/4, pi/2+(i-4)*.15, .008) for i in range(9)], [.0060]*9, lace, E, 3))
    for q in (1, -1): p = P(.46, pi/2, .012); add(selang(catmull([p, p+Vector((q*.030, .004, .022)), p+Vector((q*.052, -.012, .004)), p+Vector((q*.022, -.012, -.001)), p], 6), [.0046]*25, lace, E, 3))

def jam_(s, E):
    """jam olahraga biru di pergelangan kanan; punggung tangan kanan = +Z lokal"""
    a = s.sementara; b = mat('#2D74D6', .5); x = -.030; n = 40; w = .014; vs = []
    for i in range(n): t = 2*pi*i/n; vs += [Vector((x+dx, r*Co(t), r*S(t))) for dx, r in ((-w, .0535), (-w, .0590), (w, .0590), (w, .0535))]
    a.append(mesh(vs, [(4*i+q, 4*i+(q+1) % 4, 4*((i+1) % n)+(q+1) % 4, 4*((i+1) % n)+q) for i in range(n) for q in range(4)], b, E, 40)); a.append(box((.046, .044, .014), (x, 0, .054), mat('#15171C', .3, 0, .5), E, .006)); a.append(box((.034, .032, .002), (x, 0, .068), mat('#8FE3FF', .3, emit=.5), E, 0))

@contextlib.contextmanager
def jadi_aron():
    """ganti sementara bagian Dio dengan bagian Aron"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, baju=baju_, kepala_dio=kepala_aron, mata=mata_, alis=alis_, sepatu=sepatu_, jam=lambda s, E: None, bibir=lambda s, Y: mulut_(s, 'senyum')); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = ARON
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Aron(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with jadi_aron(): super().__init__('dio', loc, rot, skala*TINGGI)
        s.kpl.location.z += .76*(dio.bentuk_kepala(0, 90).z-kepala_(0, 90).z)          # puncak kepala (tanpa rambut) sejajar Dio
    def torso(s, a, z, o=0):
        with jadi_aron(): return super().torso(a, z, o)
    def tangan(s, p, d, up, bentuk, sg):
        E = super().tangan(p, d, up, bentuk, sg); s.tgn = {**getattr(s, 'tgn', {}), sg: E}; sg < 0 and jam_(s, E); return E
    def pose(s, **k):
        with jadi_aron(): return super().pose(**{**dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)), **k})
    def wajah(s, mata='buka', mulut='senyum', alis=0, naik=0, lirik=(0, 0), keringat=0, **k): super().wajah(mata=mata, mulut='', alis=alis, naik=naik, lirik=lirik, keringat=keringat); mulut_(s, mulut)
    def pegang_bola(s, r=.165, sg=1):
        """bola di telapak tangan kiri (pakai bentuk_ka='buka', telapak ke atas)"""
        o = bola((.085, 0, .045+r), r, s.tgn[sg], (25, 10, 0)); s.sementara.append(o); return o

def bola(loc, r=.165, parent=None, rot=(0, 0, 0)):
    """bola sepak klasik: 12 segi lima hitam, 20 segi enam putih, jahitan melekuk"""
    f = (1+5**.5)/2; V = [Vector(v).normalized() for a in (1, -1) for b in (f, -f) for v in ((0, a, b), (a, b, 0), (b, 0, a))]; d = min((V[0]-v).length for v in V[1:])*1.01; T = lambda a, b: V[a]*2/3+V[b]/3; tt = lambda a: [b for b in range(12) if b != a and (V[a]-V[b]).length < d]; F = []
    for a in range(12): F.append((V[a], [T(a, b) for b in tt(a)], 1))
    for a in range(12):
        for b in tt(a):
            for c in tt(a):
                if a < b < c and c in tt(b): F.append(((V[a]+V[b]+V[c]).normalized(), [T(p, q) for p, q in ((a, b), (b, a), (b, c), (c, b), (c, a), (a, c))], 0))
    vs, fs, w = [], [], []; R = 10; m = 8
    for c, P, h in F:
        u = (P[0]-c*P[0].dot(c)).normalized(); v = c.cross(u); P = sorted(P, key=lambda p: math.atan2(p.dot(v), p.dot(u))); n = len(P); L = [P[i].lerp(P[(i+1) % n], j/m) for i in range(n) for j in range(m)]; n = len(L); b = len(vs); ct = sum(P, Vector())/len(P); vs.append(c*r*1.0)
        for k in range(1, R+1): q = (k/R)**.8; vs += [ct.lerp(p, q).normalized()*r*(1-.045*max(0, (q-.86)/.14)**2) for p in L]
        fs += [(b, b+1+i, b+1+(i+1) % n) for i in range(n)]+[(b+1+k*n+i, b+1+(k+1)*n+i, b+1+(k+1)*n+(i+1) % n, b+1+k*n+(i+1) % n) for k in range(R-1) for i in range(n)]; w += [h]*(n*R)
    me = bpy.data.meshes.new('bola'); me.from_pydata(vs, [], fs); me.materials.append(mat('#F7F7F5', .35, 0, .35)); me.materials.append(mat('#15161A', .35, 0, .35))
    for p, h in zip(me.polygons, w): p.material_index = h; p.use_smooth = True
    o = link('bola', me, None, parent); o.location = loc; o.rotation_euler = [math.radians(x) for x in rot]; return o

EKSPRESI = dict(senyum=dict(mulut='lebar', mata='sipit', naik=1.5), kaget=dict(mulut='kaget', mata='lebar', alis=-.25, naik=2.5), gol=dict(mulut='gol', mata='senang', alis=-.1, naik=3), kecewa=dict(mulut='kecewa', mata='buka', alis=-.75, naik=-1, lirik=(0, -3)))
TELAPAK = dict(ka=(.47, -.30, .93), siku_ka=(.8, .3, -.8), bentuk_ka='buka', jempol_ka=(1, -.3, .1))

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset()
        if n == 'poster':
            siapkan('showroom'); x = 1.55; bpy.context.scene.view_settings.exposure = -.34
            for o in bpy.data.objects:
                if o.type == 'LIGHT': o.data.energy *= .62                                   # latar lebih redup, tokoh jadi pusat cahaya
            bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value *= .7
            B = Aron((x, -2.6, 0), 8, 1.5); B.pose(**TELAPAK, ki=(-.33, -.02, .74), siku_ki=(-1, .5, .1), kaki_ki=(-.16, .02, 0), kaki_ka=(.17, -.05, 0), arah_ki=(0, 0, -16), arah_ka=(0, 0, 20), mulut='lebar', mata='buka', naik=1, condong=(-2, 2, 0), kepala_rot=(0, -4, -5)); B.pegang_bola()
            lampu_area((x-3.8, -7.0, 5.0), 1.7, 330, '#FFDDB0', (x, -2.6, 2.1)); lampu_area((x+3.0, -.2, 4.6), 1.1, 380, '#FFC27E', (x, -2.6, 2.6)); lampu_area((x-3.0, -.4, 4.2), 1.1, 200, '#9CC4FF', (x, -2.6, 2.5))
            camera((x+.05, -2.6, 1.96), 12.5, 0, 5.5, 100); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((x, -3.0, 2.4)); c.dof.aperture_fstop = .5; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#DCE3EC', power=1.45, fill=.55); B = Aron((0, 0, 0), {'samping': 90, 'belakang': 180, 'tinggi': 6, 'tendang': 38}.get(n, 0)); w, h = 800, 1200
        if n in ('badan', 'samping', 'belakang'): B.pose(mulut='lebar' if n == 'badan' else 'senyum'); camera((0, 0, 1.10), 9, 0, 4, 122)
        elif n == 'tendang': B.pose(kaki_ka=(.13, -.56, .30), arah_ka=(-32, 0, 4), kaki_ki=(-.12, .06, 0), lutut=(0, -1, .1), ki=(-.62, -.16, 1.16), siku_ki=(-.2, .4, -1), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.55, .26, .95), siku_ka=(.5, .5, -1), bentuk_ka='buka', jempol_ka=(0, 0, 1), condong=(9, 0, 0), kepala_rot=(-8, 0, 0), **EKSPRESI['gol']); bola((.15, -1.02, .62), .165, B.G, (20, 30, 0)); camera((.30, 0, 1.10), 9, 0, 4, 122); w = 1200
        elif n == 'tinggi':
            B.G.location = (.50, 0, 0); B.pose(**TELAPAK, mulut='lebar', lirik=(-2, 0), kepala_rot=(0, 0, -8)); B.pegang_bola(); D = Tokoh('dio', (-.52, 0, 0), 6); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)); camera((.05, 0, 1.10), 9, 0, 4, 122); w = 1200
            bpy.context.view_layer.update(); q = lambda T, f: (T.kpl.matrix_world @ f(0, 90)).z; print('TINGGI puncak kepala dio %.4f aron %.4f' % (q(D, dio.bentuk_kepala), q(B, kepala_)))
        else: B.pose(**EKSPRESI.get(n, {})); camera((0, 0, 1.76), 8, 0, 2, 235); h = 800
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
