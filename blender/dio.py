"""Dio menurut character sheet: wajah, rambut, kemeja navy bermotif samping, chino krem, sepatu navy 3 garis, kartu nama.
Dipakai oleh tokoh.Tokoh('dio'). Bergaya kartun 3D, bukan potret realistis."""
from tokoh import *
import tokoh as TK
NAVY, KREM, GELAP = '#173A85', '#E6D9C3', '#15100E'
cl = lambda x: max(0, min(1, x)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(cl((x-a)/(b-a)))

def bentuk_kepala(az, el, o=0):
    """kepala agak persegi: rahang tegas, dagu bulat"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.6; A = (az+180) % 360-180
    lebar = .935-.05*ss(-.35, -.95, z)+.012*math.exp(-((z+.30)/.25)**2)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.07)**p)**(1/p)
    r += .036*math.exp(-A*A/230-((el+48)/13)**2)                                                       # dagu
    if abs(A) < 30:                                                                                    # hidung menyatu
        r += .112*math.exp(-(A/4.6)**2-((el+9.5)/4.6)**2)+.050*math.exp(-(A/3.4)**2-((el-1)/9)**2)
        r += .046*(math.exp(-((A-6.4)/2.6)**2-((el+11.6)/3.0)**2)+math.exp(-((A+6.4)/2.6)**2-((el+11.6)/3.0)**2))
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- baju
def lembar(s, poly, m, o=.005, sisi=1, pusat=pi/2, ring=3):
    """poligon (sudut, tinggi) menempel di baju"""
    n = len(poly); pp = []
    for i in range(n):
        (a, b), (c, d) = poly[i], poly[(i+1) % n]; pp += [(a+(c-a)*k/4, b+(d-b)*k/4) for k in range(4)]
    n = len(pp); cx, cy = sum(p[0] for p in pp)/n, sum(p[1] for p in pp)/n; vs = [s.torso(sisi*(pusat+cx), cy, o)]
    for k in range(1, ring+1): vs += [s.torso(sisi*(pusat+cx+(x-cx)*k/ring), cy+(y-cy)*k/ring, o) for x, y in pp]
    fs = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+k*n+i, 1+(k+1)*n+i, 1+(k+1)*n+(i+1) % n, 1+k*n+(i+1) % n) for k in range(ring-1) for i in range(n)]
    return mesh(vs, fs, m, s.badan, 180)

def pita(P, lebar, m, parent, tebal=.005):
    vs = []
    for q in P: vs += [q+Vector((dx, dy, 0)) for dx, dy in ((-lebar, 0), (lebar, 0), (lebar, -tebal), (-lebar, -tebal))]
    n = len(P); return mesh(vs, [(4*i+a, 4*i+(a+1) % 4, 4*i+4+(a+1) % 4, 4*i+4+a) for i in range(n-1) for a in range(4)]+[(0, 1, 2, 3), tuple(4*n-4+i for i in range(4))], m, parent, 40)

def baju(s):
    B = s.badan; navy = mat(NAVY, .68); tua = mat('#112C68', .7); krem = mat(KREM, .75); pth = mat('white', .5)
    # bukaan leher, lapisan krem
    s.patch(lambda z: (-.95*(z-1.085)/.13, .95*(z-1.085)/.13), 1.088, 1.214, krem, .005); s.patch(lambda z: (-.72*(z-1.095)/.12, .72*(z-1.095)/.12), 1.097, 1.214, s.k, .008)
    cyl(.080, .20, (0, .004, 1.18), s.k, B, 0, n=40)
    # kerah: tegak + lipatan runcing
    n = 48; A = [.36+(2*pi-.72)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.262+.012*(1-Co(a))/2))
    def helai(f0, f1, m, k=8, t=.007):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.016*S(pi*j/k) for j in range(k+1) for a in A]
        o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0
    def bawah(a):
        d = min(a, 2*pi-a); g = 1 if a < pi else -1; h = max(0, 1-abs(d-.40)/.62)**1.35; return s.torso(g*(d+.20*h), 1.172-.115*h, .021)
    helai(lambda a: atas(a, .108), bawah, navy); helai(lambda a: atas(a, .104), lambda a: s.torso(a, 1.19, -.006), krem, 4, .004)
    G_ = [bawah(a)+Vector((0, 0, .010))+(bawah(a)-Vector((0, 0, bawah(a).z))).normalized()*.0045 for a in A]; selang(G_, [.0024]*len(G_), tua, B, 2)
    # belahan kancing, saku, garis jahitan
    s.patch(lambda z: (-.085, .085), .612, 1.10, navy, .005, 4); garis_ = lambda P, r=.0022: selang(P, [r]*len(P), tua, B, 2)
    for a in (-.09, .09): garis_([s.torso(a, .615+.475*i/20, .005) for i in range(21)])
    for z in (.67, .76, .85, .94, 1.03):
        q = s.torso(0, z, .008); ball(.0115, q, mat('#46557E', .35, 0, .4), B, 3, (1, .5, 1)); ball(.0045, q+Vector((0, -.005, 0)), tua, B, 2, (1, .5, 1))
    K = [(.33, .975), (.33, .89), (.42, .868), (.80, .868), (.90, .89), (.90, .975)]; L = [s.torso(K[i % 6][0]+(K[(i+1) % 6][0]-K[i % 6][0])*k/6, K[i % 6][1]+(K[(i+1) % 6][1]-K[i % 6][1])*k/6, .004) for i in range(6) for k in range(6)]
    garis_(L+L[:1], .0028); garis_([s.torso(.33+.57*i/12, .957, .004) for i in range(13)])
    garis_([s.torso(1.25+(2*pi-2.5)*i/40, 1.115, .003) for i in range(41)])
    s.tulis('DAIHATSU', .026, .172, 1.030, pth, .005); tulis_belakang(s, 'DAIHATSU', .062, 1.035, pth)
    # motif samping: serpihan krem, biru muda, biru
    W = dict(k=mat('#E4EBD2', .6), m=mat('#7CC4EE', .6), b=mat('#2D74D6', .6), n=mat('#0F2A66', .6))
    M = [('k', [(-.03, 1.0), (.035, .90), (.04, .875), (-.05, .885)]), ('b', [(-.06, .875), (.05, .868), (.13, .80), (.02, .775), (-.07, .80)]), ('k', [(-.10, .85), (-.075, .80), (-.13, .785)]), ('k', [(.15, .855), (.21, .815), (.17, .775), (.13, .80)]),
         ('m', [(-.24, .775), (-.06, .782), (-.04, .70), (-.20, .705)]), ('b', [(-.04, .775), (.09, .77), (.05, .69), (-.03, .69)]), ('m', [(.10, .768), (.30, .752), (.20, .69), (.07, .69)]),
         ('m', [(-.33, .69), (-.13, .695), (-.10, .612), (-.36, .612)]), ('k', [(-.11, .69), (.0, .685), (-.02, .612), (-.08, .612)]), ('b', [(.01, .68), (.14, .68), (.11, .612), (.0, .612)]), ('k', [(.16, .68), (.24, .682), (.21, .612), (.13, .612)]), ('k', [(.26, .69), (.40, .672), (.43, .612), (.36, .612), (.33, .645), (.28, .612), (.23, .612)]), ('k', [(-.42, .665), (-.36, .69), (-.40, .612), (-.46, .612)])]
    ge = lambda P: [(x*1.35-.16, z) for x, z in P]
    for sg in (1, -1):
        for w, P in M: lembar(s, ge(P), W[w], .0045, sg)
        for i in range(7): garis__(s, sg, ge([(-.215+.025*i, .765), (-.18+.02*i, .712)]), W['k'])
        for i in range(6): garis__(s, sg, ge([(.125+.024*i, .748), (.10+.016*i, .70)]), W['n'])
        for i in range(5): garis__(s, sg, ge([(-.32+.04*i, .68), (-.33+.045*i, .62)]), W['b'])
        lembar(s, ge([(-.02, .85), (.03, .845), (.02, .80), (-.02, .80)]), W['n'], .0065, sg)
    # tali, pengait, kartu
    tali, pink = mat('#55BDEB', .5), mat('#F0527E', .5)
    for sg in (1, -1):
        Q = [s.torso(sg*(.50-.465*u**.9), 1.155-.315*u, .020-.004*u) for u in (i/20 for i in range(21))]; pita(Q[:17], .0155, tali, B); pita(Q[16:], .0155, pink, B)
        for i in (3, 8, 13): pita([Q[i]+(Q[i+1]-Q[i])*t+Vector((0, -.003, 0)) for t in (0, .5, 1)], .0095, pink if i != 8 else pth, B)
        for i in (5, 6, 10, 11, 15): pita([Q[i]+(Q[i+1]-Q[i])*t+Vector((0, -.003, 0)) for t in (.1, .8)], .003, mat('#1C5FA8', .5), B)
    y = s.torso(0, .76).y-.022; box((.030, .016, .03), (0, y, .822), pink, B, .005); box((.022, .018, .055), (0, y-.002, .768), mat('#14161C', .3, 0, .5), B, .006); ball(.012, (0, y-.012, .765), mat('#C8CDD6', .2, .9), B, 3)
    box((.135, .014, .185), (0, y-.002, .575), mat('#AEB6C4', .22, 0, .8), B, .016); box((.112, .016, .150), (0, y-.004, .583), mat('#FBFBFA', .3, 0, .6), B, .008); box((.036, .018, .010), (0, y-.004, .745), mat('#5E6675', .4), B, .004)

def garis__(s, sg, ab, m): (a, b), (c, d) = ab; P = [s.torso(sg*(pi/2+a+(c-a)*i/4), b+(d-b)*i/4, .0055) for i in range(5)]; selang(P, [.0022]*5, m, s.badan, 2)

def tulis_belakang(s, t, size, z, m):
    o = s.tulis(t, size, 0, z, m, .004)
    for v in o.data.vertices:
        X, zz = -v.co.x, v.co.z; lo, hi = -1.5, 1.5
        for _ in range(22):
            mi = (lo+hi)/2
            if s.torso(mi, zz, .004).x < X: lo = mi
            else: hi = mi
        v.co = s.torso(pi-lo, zz, .004)

# -------------------------------------------------------------------- kepala
def kepala_dio(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.098, kepala(sg*91, -5, .004), k, H, 4, (.42, .72, 1.05)); ball(.058, kepala(sg*85, -4, .030), mat('#D08C68', .7), H, 3, (.30, .55, 1.0)); ball(.030, kepala(sg*90, -15, .02), k, H, 3, (.6, .8, 1))
    for sg in (1, -1): tempel(oval(1.5, .7, 14), sg*3.1, -14.6, mat('#8A4C36', .8), H, .002, .0005, 2)
    tl = mat('#5A3425', .6)
    for az, el, r in ((-27, -31, .0068), (24, -27, .0050), (31, -8, .0036)): ball(r, kepala(az, el, .001), tl, H, 2)
    rambut(s)

def rambut(s):
    """hitam, belah samping, poni disisir naik ke kanan layar, bervolume, sisi menutup pelipis"""
    H = s.kpl; m = mat(GELAP, .30, 0, .32); BL = -25; r = math.radians
    def batas(az):
        a = (az+180) % 360-180; A = abs(a); e = 37+7*math.exp(-((a+20)/13)**2)-.10*max(0, a)           # dahi terbuka di belahan
        e += (8-e)*ss(38, 54, A); e += (-9-e)*ss(64, 74, A); e += (16-e)*ss(76, 87, A); return e+(-25-e)*ss(97, 122, A)-3*ss(150, 180, A)
    BT = [batas(i/2) for i in range(720)]; W = [math.exp(-(k/6)**2) for k in range(-15, 16)]; BH = [sum(BT[(i+k-15) % 720]*w for k, w in enumerate(W))/sum(W) for i in range(720)]
    def batas(az): q = (az % 360)*2; i = int(q); f = q-i; return BH[i % 720]*(1-f)+BH[(i+1) % 720]*f
    def sisir(az, el):
        a, e = r(az), r(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); return math.degrees(math.atan2(x, z+1e-6)), math.degrees(math.asin(max(-1, min(1, y))))
    rg = lambda x: 1-(1-abs(S(x)))**2.4
    def tebal(az, el, u):
        ph, yy = sisir(az, el); d = ph-BL; k = .55 if d > 0 else .32; psi = yy-k*abs(d); depan = 1-ss(-5, 35, yy); at = 1-ss(42, 92, abs(ph-4)); bl = ss(15, 55, yy); t = (.034+.050*at)*(1-.42*bl)*(1-.62*ss(12, -26, el)*ss(80, 110, abs((az+180) % 360-180)))
        if d > 0: t += .062*depan*math.exp(-((d-24)/32)**2)*ss(0, 14, d)
        t -= (.030*math.exp(-(d/3)**2)+.012*math.exp(-(d/8)**2))*depan*at
        g1 = rg(r(psi*180/13+22*S(r(d*2.1))+9*S(r(d*5+psi*3)))); g2 = rg(r(psi*180/4.2+30*S(r(d*2.7)))); az_ = az+4*S(r(el*5+az*3)); g1 += (rg(r(az_*180/12))-g1)*bl; g2 += (rg(r(az_*180/4))-g2)*bl; am = ss(.02, .28, u)*(.5+.5*at)*(1-.9*ss(.62, .95, u)*bl); return t+am*(.021*(g1-1)+.0062*(g2-1)), d
    N, K = 540, 130; vs = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N): az = 360*i/N; el = 90-(90-batas(az))*u; t, _ = tebal(az, el, u); vs.append(kepala(az, el, t*max(0, 1-u**(12-9*ss(95, 130, abs((az+180) % 360-180))))**.5-.006*u**20))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    def lok(P, w, t=.45, o0=.0):
        """gumpalan rambut pipih runcing; P = (az, el, tinggi)"""
        Q = catmull([kepala(a, e, h+o0) for a, e, h in P], 8); n = len(Q); G = 12; vv = []
        for i, q in enumerate(Q):
            T = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = (q-T*q.dot(T)).normalized(); Bn = T.cross(N_); u = i/(n-1); f = w*(S(pi*(.12+.88*u))**.75)+.0006
            vv += [q+Bn*f*Co(2*pi*g/G)+N_*f*t*S(2*pi*g/G)*(1+.25*abs(S(4*pi*g/G))) for g in range(G)]
        mesh(vv, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, H, 180)
    # poni: bergelombang dari belahan ke pelipis kanan layar
    for P, w in (([(-22, 52, .055), (-8, 55, .105), (12, 49, .100), (30, 38, .060), (41, 25, .022)], .046), ([(-23, 58, .06), (-5, 63, .125), (20, 58, .120), (42, 43, .070), (54, 25, .028)], .050), ([(-22, 47, .040), (-10, 47, .078), (6, 43, .070), (20, 36, .034), (27, 31, .014)], .034),
                 ([(-24, 66, .06), (0, 74, .135), (40, 66, .125), (60, 45, .070), (68, 22, .035)], .050), ([(-27, 50, .045), (-37, 46, .060), (-47, 34, .045), (-52, 20, .022)], .036), ([(-28, 60, .055), (-46, 55, .072), (-58, 38, .052), (-63, 18, .026)], .040),
                 ([(-21, 48, .040), (-25, 43, .050), (-29, 35, .032), (-31, 27, .014)], .015), ([(-60, 50, .065), (-72, 36, .050), (-75, 16, .028), (-72, -4, .014)], .036), ([(64, 48, .075), (73, 34, .052), (75, 14, .030), (72, -4, .014)], .036)): lok(P, w)
    R = random.Random(5)
    for i in range(30):
        ps = -60+3.1*i+R.uniform(-1, 1); P = []; d0 = R.uniform(4, 12); L = R.uniform(45, 85)
        for q in range(25):
            d = d0+L*q/24; yy = ps+.55*d; ph = BL+d; c = Co(r(yy)); x, y, z = c*S(r(ph)), S(r(yy)), c*Co(r(ph)); el = math.degrees(math.asin(z)); az = math.degrees(math.atan2(x, -y)); b = batas(az)
            if el < b+4: break
            P.append(kepala(az, el, tebal(az, el, (90-el)/(90-b))[0]+.002))
        if len(P) > 8: selang(P, [.0068*S(pi*(.06+.94*q/(len(P)-1)))**.7+.0004 for q in range(len(P))], m, H, 3)

def mata(s, sg, jenis, lirik, X=20.5, Y=1):
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo = {'buka': (9.6, 7.4, 6.2), 'lebar': (10.8, 11.0, 9.5), 'sipit': (9.6, 3.8, 3.8)}[jenis]
    f = lambda x: max(0, 1-abs(x/rx)**2.3)**.62; hi = lambda x: up*f(x)+.6*sg*x/rx; lw = lambda x: -lo*f(x)+.6*sg*x/rx; xs = [-rx+2*rx*i/22 for i in range(23)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FFFFFF', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.6, max(-3, min(3, ly*.8))
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.12*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(5.9, mat('#1E120C', .25), .0105); bulat(5.0, mat('#5A331D', .22, 0, .6), .0118); bulat(2.9, hit, .0131); bulat(1.35, mat('#FFFFFF', .2, emit=.8), .0146, 1.7, 2.1 if jenis != 'sipit' else .8, 16)
    a.append(garis([(sg*X+x*1.03, Y+hi(x)+.5) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.04)], .0098, hit, H, .009, .45)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.8, -rx*.3, rx*.3, rx*.8)], .0032, mat('#8A5138', .6), H, .006, .3))
    if jenis != 'sipit': a.append(garis([(sg*X+x, Y+hi(x)+3.0) for x in (-rx*.8, -rx*.3, rx*.3, rx*.85)], .0036, mat('#B97650', .7), H, .001, .2))

def alis(s, sg, y, miring, X=20.5):
    P = [(-11.5, -1.6), (-9, 1.7), (-2, 3.4), (5, 3.3), (12.5, -.6), (5, .4), (-2, -.2), (-9, -2.0)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    c = Co(math.radians(miring*26)); n = S(math.radians(miring*26)); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, mat(GELAP, .6), s.kpl, .001, .016, 5))

def bibir(s, Y):
    a, H = s.sementara, s.kpl; m = mat('#D27F70', .42, 0, .2); a.append(tempel([(-10.5, 2.2), (-5.5, 2.2), (-2, 3.2), (0, 2.6), (2, 3.2), (6, 2.6), (11.5, 3.4), (6, -.4), (0, -1.2), (-5.5, -.6)][::-1], 0, Y, m, H, .001, .008, 5))
    a.append(tempel([(-8.5, 1.4), (-4, 0), (0, -.6), (5, .2), (9.5, 2.0), (6, -2.6), (0, -4.0), (-5.5, -2.8)][::-1], 0, Y-1.0, m, H, .001, .012, 5)); a.append(garis([(-12, Y+2.6), (-6, Y-.1), (0, Y-1.2), (6, Y+.2), (13.2, Y+4.2)], .0058, mat('#6E2B26', .5), H, .010, .4))

# -------------------------------------------------------------------- sepatu
def sepatu(s, E):
    """lari retro navy: 3 garis putih, tumit putih, lis merah, sol krem + karet cokelat; tanpa tulisan merek"""
    a = s.sementara; add = a.append; y0, y1 = .098, -.262; put = mat('white', .5); navy = mat('#1C2B5C', .72)
    lb = lambda t: (.070+.017*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.4)**(1/2.6)
    tg = lambda t: (.128-.018*math.exp(-((t-.20)/.14)**2)-.068*ss(.42, .92, t))*max(0, 1-ss(.86, 1, t)**2*.80)*(1 if t > .06 else .72+.28*(t/.06))
    def P(t, th, o=0): c, q = Co(th), S(th); w, h = lb(t)+o, tg(t)+o; return Vector((w*math.copysign(abs(c)**.72, c), y0+(y1-y0)*t+(o if t < .1 else -o if t > .9 else 0), .045+h*q**.80))
    def kulit_(t0, t1, h0, h1, m, o, n=12, k=12, geser=0):
        vs = [P(cl(t0+(t1-t0)*i/n+geser*j/k), h0+(h1-h0)*j/k, o) for j in range(k+1) for i in range(n+1)]; add(mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, E, 180))
    kulit_(.0, 1, 0, pi, navy, 0, 44, 30)
    def sol(z0, z1, o, m, naik=0):
        n = 44; R = [(lb(i/n)+o, y0+o*.9+(y1-y0-1.8*o)*i/n, i/n) for i in range(n+1)]; L = [(w, y, t) for w, y, t in R]+[(-w, y, t) for w, y, t in reversed(R)]; nn = len(L)
        up = lambda t: naik*ss(.78, 1, t); vs = [Vector((x, y, z+up(t))) for z in (z0, z1) for x, y, t in L]; add(mesh(vs, [(i, (i+1) % nn, nn+(i+1) % nn, nn+i) for i in range(nn)]+[tuple(range(nn)), tuple(nn+i for i in range(nn))], m, E, 40))
    sol(.0, .014, .010, mat('#A86F3E', .7), .006); sol(.013, .044, .012, mat('#F3EBDB', .55), .004); sol(.043, .054, .0085, mat('#E02430', .45), .003)
    kulit_(.90, 1.0, .02, pi-.02, mat('#26324F', .6), .004, 8, 24); kulit_(.0, .10, .85, pi-.85, put, .004, 6, 20)
    for q in (0, 1):
        for j in range(3):
            t = .43+.080*j; h0, h1 = .14, 1.02; kulit_(t, t+.046, pi-h0 if q else h0, pi-h1 if q else h1, put, .0035, 4, 12, -.085)
    lace = mat('#121D42', .7)
    for j in range(5): t = .46+.055*j; add(selang([P(t+.012*abs(i-4)/4, pi/2+(i-4)*.17, .006) for i in range(9)], [.0062]*9, lace, E, 3))
    for q in (1, -1): p = P(.46, pi/2, .010); add(selang(catmull([p, p+Vector((q*.030, .004, .022)), p+Vector((q*.052, -.012, .004)), p+Vector((q*.022, -.012, -.001)), p], 6), [.0048]*25, lace, E, 3))
