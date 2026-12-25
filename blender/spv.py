"""SPV galak: supervisor sales, wajah selalu marah, buncit, lebih tinggi dari Dio.
  from spv import Spv;  B = Spv(loc, rot, skala);  B.pose(mulut='bentak', ...)      # skala sama dengan Dio; tinggi tambahan sudah dihitung
Memakai kerangka Tokoh/Dio; selama dibangun, bagian wajah, badan, baju dan sepatu di modul dio diganti sementara, jadi Dio tidak berubah.
mulut: 'cemberut' (bawaan), 'geram' (gigi terkatup), 'bentak' (mulut terbuka), 'sinis'. mata: 'buka' (melotot kesal), 'lebar' (melotot), 'sipit'.
python spv.py <folder> <badan,samping,belakang,wajah,wajah34,geram,bentak,sinis,tinggi,poster,marah> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
from dio import garis__ as _g
TINGGI = 1.14
SPV = dict(kulit='#DDA07A', baju='#F3F4F6', celana='#23262E', sol='#0C0E13', sepatu='#15171C', rambut='#17130F', lengan='pendek', nama='SPV', uj=.58, lis='#C6CBD4', jahit='#3A3F4A')
BADAN_ = [(.60, .226, .160), (.655, .264, .184), (.76, .306, .206), (.90, .290, .200), (1.0, .268, .190), (1.09, .252, .171), (1.16, .194, .141), (1.215, .122, .114)]
g1_ = lambda x, w: math.exp(-(x/w)**2)

def kepala_(az, el, o=0):
    """kepala lebar: rahang persegi, pipi turun, tulang alis menonjol, hidung besar"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.75; A = (az+180) % 360-180; B = abs(A)
    lebar = .935+.050*g1_(z+.42, .26)-.030*ss(.35, .9, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.96)**p+(abs(z)/1.08)**p)**(1/p)
    r += .030*g1_(A, 17)*g1_(el+53, 13)+.022*g1_(B-37, 17)*g1_(el+31, 15)                                   # dagu, pipi turun
    if B < 60:
        r += .034*g1_(B-17, 13)*g1_(el-14, 5.5)-.012*g1_(A, 5)*g1_(el-10, 6)                                  # tulang alis, lekuk pangkal hidung
        r += .150*g1_(A, 5.8)*g1_(el+10, 5.2)+.075*g1_(A, 4.2)*g1_(el-1, 9)+.075*g1_(B-8.4, 3.2)*g1_(el+12, 3.6)    # hidung besar, cuping mengembang
        r -= .014*g1_(B-(15.5+.20*max(0, -el-12)), 2.4)*ss(-10, -15, el)*ss(-36, -28, el)                        # lipatan hidung ke mulut
    return Vector((x, y, z))*(.43*r+o)

def lipatan_(a, z):
    """kemeja ketat: tarikan mendatar dari kancing di perut + lipatan bawah ketiak"""
    A = abs((a+pi) % (2*pi)-pi); w = 0
    for z0, k, t in ((.70, .10, .0045), (.755, .03, .005), (.81, -.05, .005), (.865, -.11, .004)): w += t*g1_(z-z0-k*(A-.15), .012)*ss(.10, .25, A)*ss(.95, .35, A)
    for a0, z0, k, t in ((1.05, .98, .30, .005), (1.2, .92, .34, .004), (2.05, .96, -.28, .005), (1.9, .87, -.28, .004), (2.2, .68, -.12, .004)): w += t*g1_(z-z0-k*(A-a0)*.45, .013)*g1_(A-a0, .34)
    return w

def baju_(s):
    """kemeja putih dimasukkan, dasi merah, papan nama, sabuk"""
    B = s.badan; put = kain(SPV['baju']); ab = mat('#C6CBD4', .7); jh = mat('#D3D7DE', .7); mr = mat('#B3101F', .42, 0, .15); mt = mat('#8E0A17', .45)
    cyl(.088, .20, (0, .004, 1.18), s.k, B, 0, n=40); s.patch(lambda z: (-.34*(z-1.170)/.045, .34*(z-1.170)/.045), 1.171, 1.214, s.k, .008)
    n = 48; A = [.10+(2*pi-.20)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.258+.012*(1-Co(a))/2))
    def helai(f0, f1, m, k=8, t=.008):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.022*S(pi*j/k) for j in range(k+1) for a in A]
        o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0
    def bawah(a): d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-.10)/.80); return s.torso(g*(.46+(max(d, .46)-.46)*u if d < .90 else d), 1.100+.080*u**.85, .040-.020*u)
    helai(lambda a: atas(a, .114), bawah, put); helai(lambda a: atas(a, .110), lambda a: s.torso(a, 1.19, -.006), put, 4, .004)
    lp = lambda a, j: (lambda p, q: p.lerp(q, j)+(p-Vector((0, .004, p.z))).normalized()*(.022*S(pi*j)+.0062))(atas(a, .114), bawah(a)); jahit([lp(a, .86) for a in A], ab, B, .0013, .009, .006)
    gr = lambda P, r=.0020: selang(P, [r]*len(P), ab, B, 2)
    s.patch(lambda z: (-.085, .085), .612, 1.165, put, .005, 4); [gr([s.torso(a, .615+.545*i/24, .005) for i in range(25)], .0016) for a in (-.09, .09)]
    for z in (.665, .735): q = s.torso(0, z, .008); ball(.0115, q, mat('#E6E9EE', .28, 0, .5), B, 3, (1, .5, 1))
    gr([s.torso(1.25+(2*pi-2.5)*i/40, 1.115, .003) for i in range(41)], .0018); [gr([s.torso(sg*(.62+.95*u), 1.150-.012*S(pi*u), .0035) for u in (i/14 for i in range(15))], .0016) for sg in (1, -1)]
    # saku dan pulpen
    K = [(.40, .975), (.40, .885), (.48, .862), (.80, .862), (.88, .885), (.88, .975)]; L = [s.torso(K[i][0]+(K[(i+1) % 6][0]-K[i][0])*k/6, K[i][1]+(K[(i+1) % 6][1]-K[i][1])*k/6, .004) for i in range(6) for k in range(6)]; gr(L+L[:1], .0020)
    for i, c in enumerate(('#15171C', '#B3101F')):
        q = s.torso(.50+.075*i, .985, .011); kapsul(q+Vector((0, 0, -.03)), q+Vector((0, 0, .024)), .0062, mat(c, .3, 0, .5), B); kapsul(q+Vector((0, -.0075, -.018)), q+Vector((0, -.0075, .018)), .0020, mat('gold', .2, .9), B)
    # papan nama merah (kiri layar), bordir merek di atas saku
    lembar_ = lambda a0, a1, z0, z1, m, o: s.patch(lambda z: (a0, a1), z0, z1, m, o, 12, 4); lembar_(-.93, -.36, 1.000, 1.058, mat('gold', .25, .85), .009); lembar_(-.915, -.375, 1.005, 1.053, mr, .0115); s.tulis(s.papan, .0215 if len(s.papan) > 8 else .026, s.torso(-.645, 1.03, .0135).x+.006, 1.0215, mat('white', .5), .0135)
    s.tulis('DAIHATSU', .025, .176, 1.020, mat('#B3101F', .5), .005); tulis_belakang(s, 'DAIHATSU', .062, 1.035, mat('#B3101F', .5))
    # dasi: simpul agak longgar, mengikuti lengkung perut
    y = lambda z, o: s.torso(0, z, o).y; hull([(sg*w, y(z, .012)-e, z) for w, z in ((.040, 1.176), (.025, 1.095)) for sg in (1, -1) for e in (0, .030)], mr, B, .009)
    vs = []; m_ = 26; z0, z1 = 1.100, .690
    for j in range(m_+1):
        u = j/m_; z = z0+(z1-z0)*u; w = .022+.040*min(1, u/.80) if u < .87 else .062*(1-u)/.13+.001; vs += [Vector((x*w, y(z, .016)-.010*(1-x*x)+.03*x*x*w, z)) for x in (-1, -.6, -.2, .2, .6, 1)]
    o = mesh(vs, [(6*j+i, 6*j+i+1, 6*j+i+7, 6*j+i+6) for j in range(m_) for i in range(5)], mr, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .008
    for k in range(8):                                                                        # garis miring dasi
        P = []
        for i in range(7):
            x = -1+2*i/6; u = .10+.095*k+.035*x; z = z0+(z1-z0)*u; w = .022+.040*min(1, u/.80); P.append(Vector((x*w*.93, y(z, .016)-.010*(1-x*x)+.03*x*x*w-.0035, z)))
        if .10+.095*k+.035 < .86: selang(P, [.0030]*7, mt if k % 2 else mat('#E8C46A', .5), B, 2)
    z = .905; box((.108, .012, .012), (0, y(z, .016)-.018, z), mat('gold', .2, .9), B, .003)                 # penjepit dasi
    # pinggang celana dan sabuk (perut sedikit menggantung di atasnya)
    cel = kain(SPV['celana'], .8, 500, .12); N = 72; f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.84, S(a)), -ry*math.copysign(abs(Co(a))**.84, Co(a)), z))
    R = [(.232, .172, .622), (.236, .175, .59), (.240, .172, .54), (.232, .150, .49), (.19, .11, .455), (.10, .05, .44)]; vs = [f(*r, 2*pi*i/N) for r in R for i in range(N)]
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], cel, B, 180); o = mesh([f(.240+.001*h, .180, .586+h*.044, 2*pi*i/N) for h in (0, 1) for i in range(N)], [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], mat('#1A120E', .32, 0, .4), B, 60); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .012
    box((.082, .016, .056), (0, -.190, .580), mat('gold', .22, .9), B, .008); box((.054, .018, .030), (0, -.192, .593), mat('#1A120E', .32, 0, .4), B, .004)
    for a in (.62, -.62, 1.7, -1.7, 2.6, -2.6): q = f(.244, .184, .580, a); box((.016, .012, .062), q, cel, B, .003, (0, 0, math.degrees(a)))

def rambut_(s, T=None, kp=None, uban=True, hitam='#1C1715', kilap=(.45, 0, .10), tebal0=.030):
    """pendek, disisir ke belakang, dahi melebar, uban di samping"""
    kepala_ = kp or globals()['kepala_']; H = s.kpl; hit = mat(hitam, *kilap); ub = mat('#4A4542', .5) if uban else hit; R = random.Random(4); N, K = 480, 90
    T = T or [(0, 40), (9, 41), (20, 47), (31, 50), (41, 44), (50, 32), (57, 16), (64, 3), (71, -8), (79, -9), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)]
    batas = lambda az: kurva(T, abs((az+180) % 360-180)); rg = lambda x: 1-(1-abs(S(x)))**2.2
    def tebal(az, el, u):
        A = abs((az+180) % 360-180); a, e = math.radians(az), math.radians(el); x = S(a)*Co(e); sp = ss(48, 75, A); at = ss(20, 60, el)
        t = tebal0-.012*sp*(1-at)+.012*g1_(A, 60)*g1_(el-52, 20)-.006*ss(0, -35, el)
        alur = rg(x*26+.6*S(e*5+a)) if True else 0; hl = rg(x*71+S(e*9)); smp = rg(math.radians(az*13+18*S(math.radians(el*5)))); g = alur*at+smp*(1-at)
        return t+ss(.02, .2, u)*(.0085*(g-1)*(.45+.55*at)+.003*(hl-1))
    vs = []; E = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N):
            az = -180+360*i/N; e0 = batas(az); el = 90-(90-e0)*u; E.append((abs(az), el)); vs.append(kepala_(az, el, tebal(az, el, u)*max(0, 1-u**9)**.55-.005*u**20))
    fs = [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)]
    abu = lambda q: E[q][0] > 52 and E[q][1] < 9-.30*max(0, E[q][0]-95)
    o = mesh(vs, fs, hit, H, 180, 1e-5); o.data.materials.append(ub)
    for p in o.data.polygons: p.material_index = int(abu(p.vertices[0])) if p.vertices[0] < len(E) else 0
    for i in range(110):                                                     # helai halus ke belakang
        az0 = R.uniform(-46, 46); e0 = batas(az0)+R.uniform(1.5, 12); a, e = math.radians(az0), math.radians(e0); x = S(a)*Co(e); th0 = math.atan2(S(e), Co(a)*Co(e)); L = R.uniform(.5, 1.2); Q = []
        for k in range(13):
            th = th0+L*k/12; c = math.sqrt(1-x*x); y, z = -c*Co(th), c*S(th); az, el = math.degrees(math.atan2(x, -y)), math.degrees(asin(z)); b = batas(az)
            if el < b+1: break
            u = (90-el)/(90-b); Q.append(kepala_(az, el, tebal(az, el, u)*max(0, 1-u**9)**.55+.0015))
        if len(Q) > 6: w = R.uniform(.004, .010); selang(Q, [w*S(pi*(.05+.9*i/(len(Q)-1)))**.7 for i in range(len(Q))], ub if R.random() < .12 else hit, H, 3)

def kepala_spv(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.108, kepala_(sg*91, -5, .006), k, H, 4, (.42, .74, 1.08)); ball(.062, kepala_(sg*85, -4, .034), mat('#B8704F', .7), H, 3, (.30, .55, 1.0)); ball(.036, kepala_(sg*90, -17, .02), k, H, 3, (.6, .8, 1))
        P = catmull([kepala_(sg*b, e, .044+h) for b, e, h in ((84, 1, -.012), (88, 9, .006), (94, 9, .012), (99, 1, .010), (99, -8, .006), (95, -17, .002), (89, -20, -.006))], 6); selang(P, [.0135*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(2.0, .85, 14), sg*4.2, -15.6, mat('#6E3625', .8), H, .002, .0005, 2)
    lk = mat('#B5754F', .7); L = lambda P, r=.0060, o=-.0012: garis(P, r, lk, H, o, .15)
    for sg in (1, -1):
        L([(sg*2.6, 7), (sg*3.4, 12), (sg*2.6, 17.5)], .0090); L([(sg*11.5, -11.5), (sg*16.5, -17), (sg*19.5, -25), (sg*19, -32)], .0075); L([(sg*12, -6.5), (sg*19, -8.6), (sg*28, -5.8)], .0060); L([(sg*33, 4), (sg*38, 5.5), (sg*42, 9)], .0045); L([(sg*33.5, 1), (sg*39, .3), (sg*43.5, 1.2)], .0045); L([(sg*17, -40), (sg*20, -46), (sg*17, -51)], .0050)
    for e, w in ((27.5, 17), (33, 13)): L([(-w, e+1.6), (-w*.5, e), (0, e-1.4), (w*.5, e), (w, e+1.6)], .0060)
    bk = mat('#B9805E', .8); R = random.Random(9)                               # bayangan cukuran tipis di dagu
    for _ in range(170):
        az, el = R.uniform(-46, 46), R.uniform(-60, -34)
        if abs(az) < 16 and el > -42: continue
        ball(.0021, kepala_(az, el, .0003), bk, H, 1)
    rambut_(s)

def mata_(s, sg, jenis, lirik):
    """melotot: kelopak atas memotong miring ke arah hidung"""
    a, H = s.sementara, s.kpl; X, Y = 20.5, 1.5; hit = mat(GELAP, .3, 0, .4); rx, up, lo, c0, c1 = {'buka': (10.2, 8.2, 6.0, 3.6, 3.4), 'lebar': (11.2, 11.5, 9.0, 6.4, 4.0), 'sipit': (9.8, 6.0, 3.6, 1.5, 2.2)}[jenis]
    q = dio.KELOPAK[0]; up, lo, c0, c1 = up*q, lo*q, c0*q-(1-q)*1.5, c1*q
    f = lambda x: max(0, 1-abs(x/rx)**2.3)**.62; U = lambda x: sg*x/rx; lw = lambda x: -lo*f(x)+.6*U(x); hi = lambda x: max(lw(x)+.02, min(up*f(x), c0+c1*U(x))); xs = [-rx+2*rx*i/26 for i in range(27)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#F8F1EC', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.9, max(-3, min(3, ly*.8))-.9
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.1*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    k = .84 if jenis == 'lebar' else .95; bulat(5.2*k, mat('#160D0A', .25), .0105); bulat(4.4*k, mat('#43230F', .3, 0, .15), .0118); bulat(2.3*k, hit, .0131); bulat(1.05, mat('#FFFFFF', .2, emit=.8), .0146, 1.5, 1.3 if jenis != 'sipit' else .3, 16)
    # kelopak atas tebal + garis mata + kantung mata
    kl = mat(s.g.get('kelopak', '#C98B66'), .55); t = lambda x: 3.6*max(0, 1-(x/(rx*1.12))**4); X_ = [-rx*1.08+2.16*rx*i/20 for i in range(21)]; cx_ = lambda x: max(-rx, min(rx, x)); m_ = c0*.7+1.6
    a.append(tempel([(x, hi(cx_(x))+t(x)+.2-m_) for x in X_]+[(x, hi(cx_(x))-.2-m_) for x in X_[::-1]], sg*X, Y+m_, kl, H, .002, .017, 5))
    a.append(garis([(sg*X+x, Y+hi(cx_(x))+.1) for x in (-rx, -rx*.6, -rx*.2, rx*.2, rx*.6, rx)], .0095, hit, H, .012, .5)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0042, mat(s.g.get('garis_mata', '#8A4C36'), .6), H, .006, .3))

def alis_(s, sg, y, miring, X=20.5):
    """alis tebal menukik ke hidung; selalu galak, 'miring' hanya menambah"""
    y = y-19+13.6; m = mat('#15100E', .6); th = .34+.10*miring; c, n = Co(th), S(th); R = random.Random(5+sg)
    P = [(-15.0, -3.0), (-14.2, 3.0), (-5, 5.0), (5, 4.2), (14.5, -.6), (6, -1.6), (-4, -2.4), (-12, -4.0)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n); s.sementara.append(tempel([rot(x, z) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .022, 5))
    for i in range(15):
        x = -14+1.75*i; z0 = -2.6+R.uniform(-.5, .6)+max(0, x)*.10; q = [rot(x, z0), rot(x+1.3, z0+3.0), rot(x+3.6, min(z0+5.4, 5.2)-max(0, x-4)*.35)]; s.sementara.append(garis([(sg*X+u, y+v) for u, v in q], .0062, m, s.kpl, .019, .15))

def kumis_(s, turun=0):
    m = mat('#1A1412', .65); a = s.sementara; R = random.Random(2); Y = -22.2
    for sg in (1, -1):
        a.append(tempel([(sg*x, y) for x, y in ((-.3, 2.2), (4, 3.4), (9, 2.4), (14, -1.6), (17, -6.4-turun), (13.6, -5.6-turun), (9, -3.6), (4, -3.0), (-.3, -2.6))][::sg], 0, Y, m, s.kpl, .003, .030))
        for i in range(13): x = .8+1.15*i; a.append(garis([(sg*x, Y+2.4-.018*x*x), (sg*(x+1.0), Y-.4-.02*x*x), (sg*(x+1.7), Y-3.0-.022*x*x-turun*(x > 9))], .0066, m if R.random() > .12 else mat('#5F5854', .6), s.kpl, .024, .2))

def sepatu_(s, E):
    """pantofel hitam mengilap"""
    add = s.sementara.append; y0, y1 = .100, -.272; ht = mat('#131418', .16, 0, .9); lb = lambda t: (.071+.016*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.2)**(1/2.5); tg = lambda t: (.120-.070*ss(.34, .80, t))*max(0, 1-ss(.84, 1, t)**2*.80)*(1 if t > .06 else .72+.28*(t/.06))
    def P(t, th, o=0): c, q = Co(th), S(th); w, h = lb(t)+o, tg(t)+o; return Vector((w*math.copysign(abs(c)**.75, c), y0+(y1-y0)*t+(o if t < .1 else -o if t > .9 else 0), .036+h*q**.80))
    def kul(t0, t1, h0, h1, m, o, n=12, k=12): vs = [P(t0+(t1-t0)*i/n, h0+(h1-h0)*j/k, o) for j in range(k+1) for i in range(n+1)]; add(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, E, 180))
    kul(0, 1, 0, pi, ht, 0, 40, 28); kul(.70, 1, .02, pi-.02, ht, .0035, 10, 24)
    def sol(z0, z1, o, m, a=0, b=1): n = 40; R = [(lb(a+(b-a)*i/n)+o, y0+o+(y1-y0-2*o)*(a+(b-a)*i/n)) for i in range(n+1)]; L = R+[(-w, y) for w, y in reversed(R)]; nn = len(L); add(mesh([Vector((x, y, z)) for z in (z0, z1) for x, y in L], [(i, (i+1) % nn, nn+(i+1) % nn, nn+i) for i in range(nn)]+[tuple(range(nn)), tuple(nn+i for i in range(nn))], m, E, 40))
    sol(.022, .038, .010, mat('#3A2A20', .5)); sol(0, .024, .006, mat('#0C0D10', .6), 0, .34); sol(.012, .024, .008, mat('#0C0D10', .6), .30, 1); lc = mat('#0B0C0F', .6)
    for j in range(4): t = .40+.055*j; add(selang([P(t, pi/2+(i-4)*.13, .005) for i in range(9)], [.0045]*9, lc, E, 3))

@contextlib.contextmanager
def jadi_spv():
    """ganti sementara bagian Dio dengan bagian SPV"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lipatan_, baju=baju_, kepala_dio=kepala_spv, mata=mata_, alis=alis_, sepatu=sepatu_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = SPV
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Spv(Tokoh):
    jadi = staticmethod(jadi_spv); papan = 'SUPERVISOR'; perut = .112; kumis = True; urat_ = (43, 30)
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with s.jadi(): super().__init__('dio', loc, rot, skala*TINGGI)
        bpy.data.objects.remove(s.pinggul)
    def torso(s, a, z, o=0):
        with s.jadi(): p = super().torso(a, z, o)
        p.y -= s.perut*math.exp(-abs((z-.755)/.165)**2.6)*ss(.592, .700, z)*max(0, Co(a))**.9; return p                        # perut buncit ke depan
    def pose(s, **k):
        with s.jadi(): return super().pose(**{**dict(ki=(-.325, -.10, .655), siku_ki=(-1, .25, .1), ka=(.325, -.10, .655), siku_ka=(1, .25, .1), kaki_ki=(-.16, 0, 0), kaki_ka=(.16, 0, 0), arah_ki=(0, 0, -16), arah_ka=(0, 0, 16)), **k})
    def wajah(s, mata='buka', mulut='cemberut', alis=0, naik=0, lirik=(0, 0), urat=0, **k):
        super().wajah(mata=mata, mulut='', alis=alis, naik=naik, lirik=lirik); H, a = s.kpl, s.sementara; Y = -33.5; bb = mat('#A9604A', .55); gl = mat('#3A0B10', .5); gg = mat('#F6F1E6', .25, 0, .4); lid = mat('#D9606A', .45)
        def buka(P, dalam=1):
            """P: tepi mulut (derajat) relatif (0, Y)"""
            my = sum(p[1] for p in P)/len(P); a.append(tempel([(x*1.09, (y-my)*1.13) for x, y in P], 0, Y+my, bb, H, .001, .008)); a.append(tempel([(x, y-my) for x, y in P], 0, Y+my, gl, H, .0065))
        if mulut == 'cemberut': a.append(garis([(-14.5, Y-6.5), (-9.5, Y-1.8), (-3, Y+.4), (3, Y+.4), (9.5, Y-1.8), (14.5, Y-6.5)], .0125, mat('#5E2A20', .5), H, .006, .45)); a.append(tempel([(-8, .8), (0, 2.0), (8, .8), (5, -2.2), (0, -2.9), (-5, -2.2)][::-1], 0, Y-3.4, bb, H, .001, .016, 5))
        elif mulut == 'senyum': a.append(garis([(-12, Y+3.6), (-7, Y-.2), (0, Y-1.6), (7, Y-.2), (12, Y+3.6)], .0125, mat('#5E2A20', .5), H, .006, .45)); a.append(tempel([(-6, .8), (0, 0), (6, .8), (3.6, -1.6), (0, -2.3), (-3.6, -1.6)][::-1], 0, Y-2.8, bb, H, .001, .013, 5))
        elif mulut == 'sinis': a.append(garis([(-13, Y-4.5), (-6, Y-1.6), (1, Y-.8), (8, Y-1.6), (14.5, Y+1.2)], .0120, mat('#5E2A20', .5), H, .006, .45)); a.append(tempel([(-7, .6), (0, 1.6), (7, .8), (5, -2), (0, -2.6), (-5, -2)][::-1], 0, Y-4.6, bb, H, .001, .014, 5))
        else:
            w, at, bw = (15, 2.2, 8.5) if mulut == 'geram' else (13.5, 2.6, 19); n = 24; f = lambda x, p: max(0, 1-abs(x/w)**p)**(1/p); xs = [-w+2*w*i/n for i in range(n+1)]; dr = lambda x: -5.0*(abs(x)/w)**2; U = lambda x: dr(x)*.75+at*f(x, 3.5); D_ = lambda x: dr(x)*.6-bw*f(x, 3.2)
            buka([(x, U(x)) for x in xs]+[(x, D_(x)) for x in xs[-2:0:-1]])
            def gigi(lo, hi, k):
                for i in range(k):
                    x0, x1 = -w*.88+1.76*w*i/k+.18, -w*.88+1.76*w*(i+1)/k-.18; Q = [(x0+(x1-x0)*j/4) for j in range(5)]; P = [(x, lo(x)) for x in Q]+[(x, hi(x)) for x in Q[::-1]]; mx, my = sum(p[0] for p in P)/10, sum(p[1] for p in P)/10; a.append(tempel([(x-mx, y-my) for x, y in P], mx, Y+my, gg, H, .0085, .006, 3))
            if mulut == 'geram': md = lambda x: (U(x)+D_(x))/2; gigi(lambda x: md(x)+.15, lambda x: U(x)-.7, 8); gigi(lambda x: D_(x)+.8, lambda x: md(x)-.15, 8)
            else: gigi(lambda x: U(x)-4.6, lambda x: U(x)-.6, 8); gigi(lambda x: D_(x)+.8, lambda x: D_(x)+3.6, 6) if 0 else None; a.append(tempel(oval(w*.60, bw*.26), 0, Y-bw*.66, lid, H, .009, .010))
        if s.kumis: kumis_(s, 1.5 if mulut == 'bentak' else 0)
        if urat:                                                                  # urat marah ala komik di pelipis
            m = mat('#D3122E', .4); cx, cy = s.urat_
            for q in range(4): t = pi/2*q+.35; a.append(garis([(cx+(6.4*Co(t+b)*r), cy+5.4*S(t+b)*r) for b, r in ((.32, 1.0), (.55, .42), (1.02, .42), (1.25, 1.0))], .0105, m, H, .008, .7))

def papan_jalan(s, loc, rot):
    """clipboard target"""
    G = empty(loc, 0, 1, s.badan); G.rotation_euler = [math.radians(x) for x in rot]; box((.24, .014, .32), (0, 0, -.16), mat('#6B4327', .5), G, .008); box((.21, .006, .27), (0, -.010, -.145), mat('white', .6), G, 0); box((.09, .018, .03), (0, -.012, .125), mat('#C8CDD6', .2, .9), G, .005); text('TARGET', .036, (0, -.0145, .075), mat('#D3122E'), G, depth=.001, bevel=0)
    for i in range(5): box((.15-.02*(i % 3), .002, .007), (-.01, -.0145, .045-.036*i), mat('#6E7682', .7), G, 0)
    return G

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); vw = bpy.context.scene.view_settings
        if n in ('poster', 'marah'):
            marketing(); cahaya_marketing(); vw.exposure = -.16
            if n == 'poster':
                B = Spv((0, -1, 0), 8, 1.5); B.pose(kepala_rot=(4, 0, -8), condong=(3, 0, 0)); lampu_area((-3.5, -6, 5), 2, 230, '#FFE0B8', (0, -1, 2.3)); lampu_area((2.8, 1.4, 4.6), 1.2, 210, '#FFC68F', (0, -1, 2.6)); camera((0, 0, 2.25), 13, 0, 1.5, 88); fok = (0, -1.3, 2.4)
            else:
                B = Spv((.78, -1, 0), -34, 1.5); B.pose(ka=(.30, -.09, .66), ki=(-.40, -.44, 1.13), siku_ki=(-.6, .2, -1), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), mulut='bentak', mata='lebar', alis=.5, urat=1, condong=(7, 0, 0), kepala_rot=(4, 0, -4))
                D = Tokoh('dio', (-.88, -1, 0), 30, 1.5); D.pose(ki=(-.16, -.27, .86), ka=(.16, -.27, .86), siku_ki=(-1, .5, -.3), siku_ka=(1, .5, -.3), mulut='gelombang', mata='lebar', alis=-.9, naik=1, lirik=(3, 1.5), keringat=2, condong=(-7, 0, 0), kepala_rot=(-3, 0, 4)); lampu_area((-3.5, -6, 5), 2, 230, '#FFE0B8', (0, -1, 2.3)); lampu_area((3.2, 1.4, 4.6), 1.2, 170, '#FFC68F', (0, -1, 2.6)); camera((0, 0, 2.05), 13, 0, 2.5, 74); fok = (0, -1.2, 2.3)
            c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty(fok); c.dof.aperture_fstop = .5; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#D9DCE1', power=1.45, fill=.55); B = Spv((0, 0, 0), {'samping': 90, 'belakang': 180, 'wajah34': 32, 'tinggi': 6}.get(n, 0)); w, h = 800, 1200
        if n in ('badan', 'samping', 'belakang'): B.pose(); camera((0, 0, 1.19), 9, 0, 4, 116)
        elif n == 'tinggi': B.G.location = (.52, 0, 0); B.pose(lirik=(-3, -1), kepala_rot=(3, 0, -10)); D = Tokoh('dio', (-.52, 0, 0), 6); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.06, .68), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); camera((0, 0, 1.24), 9, 0, 4, 116); w = 1200
        else: B.pose(mulut=dict(geram='geram', bentak='bentak', sinis='sinis').get(n, 'cemberut'), mata=dict(bentak='lebar', sinis='sipit').get(n, 'buka'), urat=n == 'bentak', alis=.4 if n in ('geram', 'bentak') else 0); camera((0, 0, 1.92), 8, 0, 2, 225); h = 800
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
