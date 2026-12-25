"""Haris: teman sales Dio, paling kalem. Ramping, sawo matang, rambut ikal berdiri, kumis sangat tipis, ransel hitam, brosur di dua tangan.
  from haris import Haris;  H = Haris(loc, rot, skala);  H.pose(mulut='senyum', ...)      # skala dan tinggi sama dengan Dio
Memakai kerangka Tokoh/Dio; selama dibangun, bagian modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'senyum' (bawaan, tipis), 'datar', 'kaget', 'tertawa'. mata: 'buka' (tenang), 'lebar', 'senang'. brosur=False: tangan bebas (ki=, ka=, bentuk_ki=, ... seperti Tokoh).
python haris.py <folder> <badan,samping,belakang,senyum,datar,kaget,tertawa,banding,poster> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
TINGGI = 1.00                                  # semua sales sama tinggi
HARIS = dict(kulit='#D49B6F', baju='#173A85', celana='#DCCDB4', sol='#EFE8DA', sepatu='#F3EEE2', rambut='#17130F', lengan='pendek', nama='HARIS')
BADAN_ = [(.60, .218, .164), (.70, .207, .157), (.85, .212, .160), (1.0, .234, .170), (1.09, .236, .158), (1.16, .182, .132), (1.215, .110, .106)]
g1_ = lambda x, w: math.exp(-(x/w)**2)
baju_dio, sepatu_dio = dio.baju, dio.sepatu

def kepala_(az, el, o=0):
    """kepala lonjong: tulang pipi halus, rahang menyempit, dagu ramping, hidung lurus"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.32; A = (az+180) % 360-180; B = abs(A)
    lebar = .885-.075*ss(-.35, -.95, z)-.02*ss(.3, .9, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.94)**p+(abs(z)/1.17)**p)**(1/p)+.040*g1_(A, 13)*g1_(el+60, 12)
    if B < 70:
        r += .018*g1_(B-42, 13)*g1_(el+12, 9)
        r += .122*g1_(A, 4.8)*g1_(el+11.5, 4.6)+.066*g1_(A, 3.0)*g1_(el+2, 10)+.050*g1_(B-6.3, 2.6)*g1_(el+13.4, 2.9)
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- rambut
SISI = [(0, 38), (12, 39.5), (24, 39.5), (34, 36), (42, 30), (49, 19), (55, 9), (62, 1), (69, -6), (75, -10), (80, -9), (85, 2), (94, 4), (101, -2), (109, -17), (120, -29), (140, -35), (180, -37)]
batas_ = lambda az: kurva(SISI, abs((az+180) % 360-180))
def isi_(az, el):
    """0 = samping pendek, 1 = atas bervolume"""
    A = abs((az+180) % 360-180); b = 30+7*g1_(A-90, 45)-10*ss(120, 180, A); return ss(b-7, b+7, el) if A > 42 else ss(b-7, b+7, el)*(1-ss(28, 42, A))+ss(28, 42, A)*ss(b-7, b+7, el)
def tinggi_(az, el): A = abs((az+180) % 360-180); return .016+isi_(az, el)*(.026+.125*ss(22, 74, el)+.045*g1_(A, 48)*g1_(el-50, 18))

def rambut_(s):
    """samping dicukur pendek, atas tumpukan ikal tebal yang berdiri"""
    H = s.kpl; hit = mat('#1B1512', .46, 0, .06); pdk = kain('#2A211D', .80, 210, .30); R = random.Random(12); N, K = 420, 100; vs = []; E = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N):
            az = -180+360*i/N; e0 = batas_(az); el = 90-(90-e0)*u; E.append(isi_(az, el)); vs.append(kepala_(az, el, (tinggi_(az, el)*(.80 if E[-1] > .3 else 1)+.0012*S(az*2.6+el*1.1)*(1-E[-1]))*max(0, 1-u**11)**.55-.004*u**20))
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], hit, H, 180); o.data.materials.append(pdk)
    for p in o.data.polygons: p.material_index = int(E[p.vertices[0]] < .30)
    def helai(P, w, putar, pipih=.62):
        """gumpalan ikal: pita tebal beralur helai rambut, meruncing di ujung"""
        n = len(P); G = 40; V = []; N_ = None
        for i, q in enumerate(P):
            T = (P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized(); N_ = (N_ or (q-Vector((0, 0, -.1)))); N_ = (N_-T*N_.dot(T)).normalized(); B = T.cross(N_); u = i/(n-1); f = w*(ss(-.35, .30, u)*(1-u**2.6)**.62)+.0008
            for g in range(G): t = 2*pi*g/G; c = f*(1-.15*abs(S(4.5*t+putar*u))**3-.05*abs(S(8*t+1+putar*u))); V.append(q+B*c*Co(t)+N_*c*pipih*S(t))
        mesh(V, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], hit, H, 180)
    def ikal(az, el, k):
        """satu ikal: tumbuh berdiri, meliuk, lalu ujungnya menggulung"""
        c = kepala_(az, el, tinggi_(az, el)*.78); n = c.normalized(); n = (n+Vector((0, 0, .45))).normalized(); a = n.cross(Vector((0, 0, 1))); a = (a if a.length > .05 else Vector((1, 0, 0))).normalized(); b = n.cross(a); m = 40
        t0 = R.uniform(0, 6.28); d = a*Co(t0)+b*S(t0); e = n.cross(d)*R.choice((-1, 1)); r = R.uniform(.062, .082)*k; P = []
        for i in range(m+1):
            u = i/m; t = 2*pi*(.10+1.05*u); q = r*(1.05-.55*u); P.append(c+d*q*S(t)*1.15+e*q*(1-Co(t))*.9-e*r*.8+n*((.012+.075*u**.8)*k-.020))
        helai(P, R.uniform(.036, .046)*k, R.uniform(-2, 2))
    T_ = []; k_ = lambda el: .52+.48*ss(28, 62, el)                          # ikal mengecil ke arah samping supaya menyatu
    for i in range(560):
        z = 1-2*(i+.5)/560; el = math.degrees(asin(z)); az = (i*137.508+20) % 360-180
        if isi_(az, el) > .62 and el > batas_(az)+6: T_.append((az, el))
    for az, el in T_: ikal(az+R.uniform(-3, 3), el+R.uniform(-2, 2), k_(el))
    for q in range(2):                                                       # dua baris depan: naik dari garis rambut lalu menggulung ke belakang, tidak jatuh ke dahi
        for i in range(11-q):
            az = -38+7.6*(i+.5*q); el = batas_(az)+1+7*q; sg = 1 if (i+q) % 3 else -1; p = kepala_(az, el, .006); n = kepala_(az, el, 0).normalized(); sm = Vector((sg, 0, 0)); u_ = Vector((0, 0, 1)); L = R.uniform(.82, 1.10)*(1-.35*abs(az/42)**2)
            helai(catmull([p-u_*.006, p+n*.040+u_*.030*L-sm*.016, p+n*.066+u_*.080*L-sm*.022, p+n*.072+u_*.128*L+sm*.004, p+n*.084+u_*.150*L+sm*.044, p+n*.104+u_*.126*L+sm*.066, p+n*.110+u_*.096*L+sm*.050, p+n*.104+u_*.088*L+sm*.026], 7), .037*(.75+.25*L), 1.5)

def kepala_haris(s):
    H, k = s.kpl, s.k; dl = mat('#A9683F', .7)
    for sg in (1, -1):
        ball(.094, kepala_(sg*91, -4, .004), k, H, 4, (.42, .70, 1.08)); ball(.055, kepala_(sg*85, -3, .030), dl, H, 3, (.30, .55, 1.0)); ball(.028, kepala_(sg*90, -15, .02), k, H, 3, (.6, .8, 1))
        P = catmull([kepala_(sg*b, e, .040+h) for b, e, h in ((84, 2, -.012), (88, 9, .006), (94, 9, .012), (99, 2, .010), (99, -7, .006), (95, -15, .002), (89, -17, -.006))], 6); selang(P, [.0120*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(1.35, .65, 14), sg*2.9, -16.2, mat('#6E3A24', .8), H, .002, .0005, 2)
    rambut_(s)
    kl, m, R = mat('#A87450', .8), mat('#74503A', .8), random.Random(6); yk = lambda x: -21.5-.020*x*x      # kumis sangat tipis: bayangan halus selebar mulut + helai jarang
    for sg in (1, -1):
        tempel([(sg*x, y+22.9) for x, y in [(x, yk(x)+.95*(1-x/12.2)**.5) for x in (.9, 3, 5, 7, 9, 11, 12)]+[(x, yk(x)-.95*(1-x/12.2)**.5) for x in (12, 11, 9, 7, 5, 3, .9)]][::sg], 0, -22.9, kl, H, .0006, .0004, 3)
        for i in range(18): x = 1.2+.56*i; h = 1.0*(1-x/14)**.6; y = yk(x)+R.uniform(-.2, .2); garis([(sg*x, y+h), (sg*(x+.5), y), (sg*(x+1.2), y-h)], .0013, m, H, .0010, .3)

# -------------------------------------------------------------------- wajah
def mata_(s, sg, jenis, lirik, X=20, Y=1):
    """mata tenang: kelopak atas agak turun dan datar"""
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo, c0 = {'buka': (10.0, 7.8, 5.6, 5.8), 'lebar': (10.4, 10.5, 9.0, 99), 'sipit': (9.6, 5.0, 3.8, 2.4)}[jenis]
    f = lambda x: max(0, 1-abs(x/rx)**2.4)**.62; mr = lambda x: 1.0*sg*x/rx; hi = lambda x: min(up*f(x), c0-.012*x*x)+mr(x); lw = lambda x: -lo*f(x)+mr(x); hi_ = lambda x: max(lw(x), hi(x)); xs = [-rx+2*rx*i/26 for i in range(27)]
    a.append(tempel([(x, hi_(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#F8F3EE', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-4.2, min(4.2, lx*.8))-sg*.6, max(-3, min(3, ly*.8))-.2
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.12*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi_(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    k = .90 if jenis == 'lebar' else 1; bulat(5.6*k, mat('#170E0A', .25), .0105); bulat(4.7*k, mat('#3E2313', .3, 0, .15), .0118); bulat(2.6*k, hit, .0131); bulat(1.25, mat('#FFFFFF', .2, emit=.8), .0146, 1.6, 1.6, 16)
    a.append(garis([(sg*X+x*1.03, Y+hi_(max(-rx, min(rx, x)))+.4) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.03)], .0095, hit, H, .009, .55)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.8, -rx*.3, rx*.3, rx*.8)], .0032, mat('#7A4128', .6), H, .006, .3))
    a.append(garis([(sg*X+x, Y+hi_(x)+(3.4 if jenis == 'buka' else 2.6)) for x in (-rx*.8, -rx*.3, rx*.3, rx*.85)], .0040, mat('#A8693F', .7), H, .001, .2))

def alis_(s, sg, y, miring, X=20):
    """alis hitam lurus, rapi"""
    y -= 2.4; m = mat('#14100D', .6); P = [(-11.6, -1.7), (-11.0, 1.7), (-3, 2.6), (6, 2.7), (13.6, -.9), (6, -.4), (-2, -1.0), (-9, -2.1)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    c, n = Co(math.radians(miring*26)), S(math.radians(miring*26)); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .012, 5))

def bibir_(s, Y):
    """senyum tipis, cool: satu sudut sedikit lebih naik"""
    Y -= 2.2
    a, H = s.sementara, s.kpl; m = mat('#BE7A5E', .5, 0, .05); a.append(tempel([(-10.5, 1.7), (-5, .7), (-1.8, 1.1), (0, .7), (1.8, 1.1), (5.5, .9), (10.5, 2.4), (5, -.2), (0, -.8), (-5, -.5)][::-1], 0, Y, m, H, .001, .005, 5))
    a.append(tempel([(-7, -.2), (-4, -.7), (0, -1.0), (5, -.4), (8, .3), (5, -2.6), (0, -3.5), (-5, -2.8)][::-1], 0, Y-.6, m, H, .001, .010, 5)); a.append(garis([(-12.4, Y+2.4), (-7, Y+.1), (0, Y-.9), (6, Y+.1), (10, Y+1.9), (13.2, Y+4.3)], .0066, mat('#6A3424', .5), H, .009, .4))

# -------------------------------------------------------------------- baju, ransel, sepatu, brosur
def baju_(s):
    """seragam sama dengan Dio + nama HARIS + ransel hitam"""
    baju_dio(s); B = s.badan; y = s.torso(0, .76).y-.022; tx = mat('#12275C', .5)
    text('HARIS', .034, (0, y-.0130, .612), tx, B, depth=.0006, bevel=0); box((.112, .001, .016), (0, y-.0124, .583), mat('#E5232E', .4), B, 0)
    ball(.021, (0, y-.0115, .688), mat('#D49B6F', .6), B, 3, (.85, .05, 1)); ball(.023, (0, y-.0112, .700), mat('#1B1512', .6), B, 3, (.95, .04, .85)); ball(.034, (0, y-.0112, .652), mat('#173A85', .6), B, 3, (1, .04, .45))      # pasfoto kecil
    kn = kain('#1B1D22', .62, 260, .14); kr = mat('#2B2E35', .55); lg = mat('#0D0E11', .5); pr = mat('#A9AFB8', .3, .85); yb = .150
    def badan_tas(w, h, d, x0, y0, z0, m, p=3.4, n=56, k=20):
        """kantong membulat"""
        vs = []
        for j in range(k+1):
            t = -pi/2+pi*j/k; c = math.copysign(abs(Co(t))**(2/p), Co(t)); yy = y0+d/2+d/2*math.copysign(abs(S(t))**(2/p), S(t)); vs += [Vector((x0+w/2*c*math.copysign(abs(Co(q))**(2/p), Co(q)), yy, z0+h/2+h/2*c*math.copysign(abs(S(q))**(2/p), S(q)))) for q in (2*pi*i/n for i in range(n))]
        return mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)], m, B, 180, 1e-5)
    badan_tas(.345, .52, .19, 0, yb, .640, kn); badan_tas(.265, .235, .075, 0, yb+.150, .672, kn)
    def rit(w, h, x0, z0, yy, a0, a1, r=.0045, p=3.4):
        P = [Vector((x0+w/2*math.copysign(abs(Co(t))**(2/p), Co(t)), yy, z0+h/2*math.copysign(abs(S(t))**(2/p), S(t)))) for t in (a0+(a1-a0)*i/50 for i in range(51))]; selang(P, [r]*51, lg, B, 3); return P
    rit(.348, .523, 0, .900, yb+.105, -.25, pi+.25); rit(.348, .523, 0, .900, yb+.080, 0, 2*pi, .0035); P = rit(.268, .238, 0, .790, yb+.185, .05, pi-.05); q = P[12]; kapsul(q, q+Vector((.004, .012, -.036)), .0048, pr, B)
    selang(catmull([(-.045, yb+.06, 1.150), (-.036, yb+.05, 1.200), (.036, yb+.05, 1.200), (.045, yb+.06, 1.150)], 8), [.010]*25, kr, B, 4)
    box((.085, .008, .030), (0, yb+.226, .800), kr, B, .004); box((.060, .004, .010), (0, yb+.232, .810), pr, B, .001)
    for sg in (1, -1):                                                       # tali bahu
        P = catmull([(sg*.095, yb+.035, 1.090), (sg*.118, .105, 1.185), (sg*.137, .030, 1.208), (sg*.150, -.055, 1.188)]+[tuple(s.torso(sg*a, z, .012)) for a, z in ((.98, 1.110), (1.12, 1.03), (1.22, .95), (1.36, .87), (1.62, .79))]+[tuple(s.torso(sg*2.15, .735, .012)), (sg*.15, yb+.03, .72)], 8); n = len(P); V = []
        for i, q in enumerate(P):
            T = (P[min(n-1, i+1)]-P[max(0, i-1)]).normalized(); o = Vector((q.x*.8, q.y, max(0, q.z-1.06)*2.2)).normalized(); o = (o-T*o.dot(T)).normalized(); b = T.cross(o); w = .024 if i < 58 else .024-.012*min(1, (i-58)/5); V += [q+b*w*x+o*h for x, h in ((-1, -.004), (-.92, .008), (.92, .008), (1, -.004))]
        mesh(V, [(4*i+j, 4*i+(j+1) % 4, 4*i+4+(j+1) % 4, 4*i+4+j) for i in range(n-1) for j in range(4)], kn, B, 60)
        for e in (-.78, .78): jahit([(V[4*i+1]+V[4*i+2])/2+(V[4*i+2]-V[4*i+1])*.5*e+(V[4*i+1]-V[4*i]).normalized()*.001 for i in range(6, 56)], mat('#5A5F69', .6), B, .0012, .009, .006)

def sepatu_(s, E):
    """sneaker putih gading polos"""
    add = s.sementara.append; y0, y1 = .098, -.262; gd = mat('#F1EBDD', .5, 0, .12); gd2 = mat('#E6DECC', .55); jh = mat('#C9BFA9', .7)
    lb = lambda t: (.068+.016*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.4)**(1/2.6); tg = lambda t: (.124-.014*g1_(t-.20, .14)-.066*ss(.42, .92, t))*max(0, 1-ss(.86, 1, t)**2*.80)*(1 if t > .06 else .72+.28*(t/.06))
    def P(t, th, o=0): c, q = Co(th), S(th); w, h = lb(t)+o, tg(t)+o; return Vector((w*math.copysign(abs(c)**.72, c), y0+(y1-y0)*t+(o if t < .1 else -o if t > .9 else 0), .045+h*q**.80))
    def kul(t0, t1, h0, h1, m, o, n=12, k=12): vs = [P(t0+(t1-t0)*i/n, h0+(h1-h0)*j/k, o) for j in range(k+1) for i in range(n+1)]; add(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, E, 180))
    kul(0, 1, 0, pi, gd, 0, 44, 30); kul(0, .12, .55, pi-.55, gd2, .0035, 6, 20)
    def sol(z0, z1, o, m): n = 44; R = [(lb(i/n)+o, y0+o*.9+(y1-y0-1.8*o)*i/n) for i in range(n+1)]; L = R+[(-w, y) for w, y in reversed(R)]; nn = len(L); add(mesh([Vector((x, y, z)) for z in (z0, z1) for x, y in L], [(i, (i+1) % nn, nn+(i+1) % nn, nn+i) for i in range(nn)]+[tuple(range(nn)), tuple(nn+i for i in range(nn))], m, E, 40))
    sol(0, .012, .008, mat('#D8CDB6', .7)); sol(.011, .050, .011, mat('#F7F3E9', .5)); sol(.034, .037, .0122, mat('#D8CDB6', .6))
    add(jahit([P(.80, .12+(pi-.24)*i/30, .0015) for i in range(31)], jh, E, .0014, .007, .005))
    for q in (0, 1): add(jahit([P(.16+.30*i/24, (pi-1.05+.35*i/24) if q else 1.05-.35*i/24, .0015) for i in range(25)], jh, E, .0014, .007, .005))
    lc = mat('#FBF8F0', .6)
    for j in range(5): t = .46+.055*j; add(selang([P(t+.012*abs(i-4)/4, pi/2+(i-4)*.17, .006) for i in range(9)], [.0058]*9, lc, E, 3))
    for q in (1, -1): p = P(.46, pi/2, .010); add(selang(catmull([p, p+Vector((q*.028, .004, .018)), p+Vector((q*.046, -.012, .002)), p+Vector((q*.020, -.012, -.001)), p], 6), [.0044]*25, lc, E, 3))

BW, BH = .27, .34
def brosur(G):
    """tiga brosur warna-warni seperti kipas; muka = -Y lokal"""
    from ruang import siluet
    def kertas(rot, dx, dz, dy, c1): g = empty((dx, dy, dz), 0, 1, G); g.rotation_euler = (0, math.radians(rot), 0); box((BW, .005, BH), (0, 0, -BH/2), mat('#FBFAF6', .5), g, 0); box((BW-.014, .003, BH-.014), (0, -.0025, -BH/2+.007), mat(c1, .45, 0, .3), g, 0); return g
    g = kertas(-13, -.050, .030, .016, '#1E9E6A'); [ball(.016, (-.10+.045*i, -.005, .125), mat(c, .5), g, 2, (1, .1, 1)) for i, c in enumerate(('#FFFFFF', '#FFD23F', '#FFFFFF', '#FFD23F'))]
    g = kertas(12, .052, .026, .009, '#1F62B5'); box((.10, .002, .020), (.045, -.005, .122), mat('#FFD23F', .5), g, 0); box((.07, .002, .012), (.055, -.005, .100), mat('#FFFFFF', .5), g, 0)
    g = kertas(0, 0, 0, 0, '#F6B81C'); mr = mat('#D3122E', .42, 0, .3); mesh([(x, -.0050, z) for x, z in ((-.128, .163), (.128, .163), (.128, .060), (-.128, .034))], [(0, 1, 2, 3)], mr, g)
    text('PROMO', .058, (0, -.0070, .086), mat('#FFFFFF', .5), g, depth=.0012, bevel=0); text('MOBIL BARU', .0225, (0, -.0070, .010), mat('#7A0E1C', .5), g, depth=.001, bevel=0)
    mesh([(x, -.0048, z) for x, z in ((-.128, -.060), (.128, -.036), (.128, -.163), (-.128, -.163))], [(0, 1, 2, 3)], mat('#1F62B5', .45), g); c = siluet((0, -.0060, -.088), .190, '#E3170F', g); c.scale = (.19, .10, .19)
    for x, c in ((-.075, '#FFD23F'), (0, '#FFFFFF'), (.075, '#4FC3A1')): box((.055, .002, .013), (x, -.0060, -.146), mat(c, .5), g, 0)

@contextlib.contextmanager
def jadi():
    """ganti sementara bagian Dio dengan bagian Haris"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, baju=baju_, kepala_dio=kepala_haris, mata=mata_, alis=alis_, bibir=bibir_, sepatu=sepatu_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = HARIS
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Haris(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        s.br = None
        with jadi(): super().__init__('dio', loc, rot, skala*TINGGI)
        s.pinggul.scale = (.90, .92, 1); s.kpl.scale = (.76*1.12/1.17,)*3                    # puncak kepala (tanpa rambut) sejajar Dio
    def torso(s, a, z, o=0):
        with jadi(): return super().torso(a, z, o)
    def tulis(s, t, size, x, z, m, o=.003):
        if t == 'DAIHATSU' and size < .03: size, x = .0205, .150                      # bordir dada digeser sedikit supaya tidak tertutup tali ransel
        return super().tulis(t, size, x, z, m, o)
    def pose(s, brosur=True, br=(0, -.300, .935), br_rot=(-16, 0, 0), **k):
        """br: letak tengah brosur (koordinat badan), br_rot: putaran brosur"""
        d = dict(kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12), ki=(-.29, -.10, .69), siku_ki=(-1, .25, .1), ka=(.29, -.10, .69), siku_ka=(1, .25, .1))
        if brosur:
            s.br = Matrix.Translation(br) @ __import__('mathutils').Euler([math.radians(x) for x in br_rot]).to_matrix().to_4x4()
            for sg, n in ((-1, 'ki'), (1, 'ka')): d[n] = tuple(s.br @ Vector((sg*(BW/2+.088), .048, -.075))); d['siku_'+n] = (sg, .35, -.55); d['bentuk_'+n] = 'pegang'
        with jadi(): super().pose(**{**d, **k})
        for o in s.sementara:                                                                     # kaki lebih ramping
            if o.parent == s.akar: o.scale.x *= .92; o.location.x *= .92; o.scale.y *= .94
        return s
    def tangan(s, p, d, up, bentuk, sg):
        if bentuk != 'pegang': return super().tangan(p, d, up, bentuk, sg)
        a, k = s.sementara, s.k; ada = set(bpy.data.objects); G = empty(parent=s.badan); G.matrix_local = s.br
        if sg < 0: brosur(G)
        w = BW/2; ball(.066, (sg*(w+.040), .030, -.040), k, G, 4, (.92, .72, 1.05)); q = s.br.inverted() @ Vector(p); kapsul(q, (sg*(w+.050), .032, -.045), .047, k, G, .046)
        for i, z in enumerate((.018, -.014, -.046, -.076)): kapsul((sg*(w+.022), .034, z), (sg*(w-.060), .036, z+.006), .0205, k, G, .019)      # jari di belakang kertas
        selang(catmull([(sg*(w+.052), .004, -.030), (sg*(w+.026), -.026, -.006), (sg*(w-.020), -.027, .014), (sg*(w-.044), -.0255, .020)], 6), [.0235]*13+[.0230, .0222, .0205, .0175, .012, .003], k, G)
        ball(.0135, (sg*(w-.030), -.0405, .0165), mat('#E0AE8A', .3, 0, .4), G, 3, (1.1, .45, .85))
        if sg > 0:
            d = Vector(d).normalized(); n = Vector((-.35*sg, 1, 0)); n = (n-d*n.dot(d)).normalized(); E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, n.cross(d), n)).transposed().to_4x4(); dio.jam(s, E)
        a.extend(o for o in bpy.data.objects if o not in ada and o not in a); return G
    def wajah(s, mata='buka', mulut='senyum', alis=0, naik=0, lirik=(0, 0), **k):
        super().wajah(mata=mata, mulut=mulut if mulut in ('senyum',) else '', alis=alis, naik=naik, lirik=lirik, **k); H, a = s.kpl, s.sementara; bb, gl, gg, lid = mat('#B06A50', .5), mat('#3A0B10', .5), mat('#FBF8F0', .22, 0, .5), mat('#E0656E', .45); Y = -31
        if mulut == 'datar': a.append(tempel([(-8.5, .2), (-4, 1.2), (0, 1.0), (4, 1.2), (8.5, .2), (5, -2.4), (0, -3.2), (-5, -2.4)][::-1], 0, Y, bb, H, .001, .009, 5)); a.append(garis([(-10.5, Y-.7), (-4, Y-.5), (0, Y-.7), (4, Y-.5), (10.5, Y-.9)], .0066, mat('#6A3424', .5), H, .009, .4))
        elif mulut == 'kaget': a.append(tempel(oval(6.6, 7.8), 0, Y-2.8, bb, H, .001, .009)); a.append(tempel(oval(4.9, 6.0), 0, Y-2.8, gl, H, .0100)); a.append(tempel(oval(3.4, 1.9, 24), 0, Y-6.4, lid, H, .0115, .003))
        elif mulut == 'tertawa':
            n = 28; w = 14; X = [-w+2*w*i/n for i in range(n+1)]; h = lambda x: max(0, 1-abs(x/w)**2.3)**.7; f = lambda x: .024*x*x-1.6; D = lambda u, b: [(x*u, f(x)+(u-1)*6) for x in X]+[(x*u, f(x)-b*h(x)) for x in X[-2:0:-1]]; ym = -5
            t = lambda P, *q: a.append(tempel([(x, y-ym) for x, y in P], 0, Y+ym, *q)); t(D(1.09, 13.2), bb, H, .001, .007); t(D(.97, 11.6), gl, H, .0085); a.append(tempel(oval(6.6, 2.5, 28), 0, Y-9.6, lid, H, .0105, .005)); t([(x*.92, f(x)-.35) for x in X]+[(x*.92, f(x)-4.4*h(x)) for x in X[-2:0:-1]], gg, H, .0110, .003)

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    EX = dict(senyum={}, datar=dict(mulut='datar', lirik=(5, 0), kepala_rot=(0, 0, -5)), kaget=dict(mata='lebar', mulut='kaget', naik=3, alis=-.15), tertawa=dict(mata='senang', mulut='tertawa', naik=1, kepala_rot=(-4, 3, 0)))
    for n in A[1].split(','):
        reset(); vw = bpy.context.scene.view_settings
        if n == 'poster':
            showroom(); cahaya_showroom(); vw.exposure = -.34; H = Haris((0, -1, .02), 7, 1.5); H.pose(kepala_rot=(-1, 3, -5), condong=(0, 0, 0), kaki_ki=(-.13, 0, 0), kaki_ka=(.14, -.03, 0)); t = (0, -1, 2.3)
            lampu_area((-3.4, -6, 4.8), 1.8, 230, '#FFE0B8', t); lampu_area((2.7, 1.3, 4.8), 1.1, 250, '#FFC98F', (0, -1, 2.7)); lampu_area((-2.8, 1.0, 4.2), 1.0, 130, '#A9CBFF', (0, -1, 2.6))
            camera((0, 0, 2.10), 13, 0, 1.8, 84); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((0, -1.4, 2.4)); c.dof.aperture_fstop = .5; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#D9DCE1', power=1.45, fill=.55); H = Haris((0, 0, 0), {'samping': 90, 'belakang': 180, 'banding': -4}.get(n, 0)); w, h = 800, 1200
        if n in ('badan', 'samping', 'belakang'): H.pose(); camera((0, 0, 1.145), 9, 0, 4, 119)
        elif n == 'banding': H.G.location = (.50, 0, 0); H.pose(); D = Tokoh('dio', (-.50, 0, 0), 6); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.06, .68), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); camera((0, 0, 1.145), 9, 0, 4, 119); w = 1200
        else: H.pose(**EX[n]); camera((0, 0, 1.83), 8, 0, 2, 214); h = 800
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
