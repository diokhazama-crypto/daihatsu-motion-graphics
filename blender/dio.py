"""Rambut, kepala dan sepatu Dio. Wajah dan baju polo ada di tokoh.py. Dipakai oleh tokoh.Tokoh('dio')."""
from tokoh import *
GELAP = '#15100E'
cl = lambda x: max(0, min(1, x)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(cl((x-a)/(b-a)))

# -------------------------------------------------------------------- kepala
# Satuan px dari foto acuan: x dari tengah wajah, d ke atas dari garis mata. 1 px = PX satuan.
PX, HH = .0078, 81.5; asin = lambda v: math.asin(max(-1, min(1, v)))
def kurva(T, x):
    """kurva halus lewat tabel [(x, nilai)]"""
    if x <= T[0][0]: return T[0][1]
    if x >= T[-1][0]: return T[-1][1]
    i = next(i for i in range(len(T)-1) if T[i][0] <= x <= T[i+1][0]); (x0, a), (x1, b) = T[i], T[i+1]; h = x1-x0; u = (x-x0)/h
    m0 = (b-T[i-1][1])/(x1-T[i-1][0]) if i else (b-a)/h; m1 = (T[i+2][1]-a)/(T[i+2][0]-x0) if i+2 < len(T) else (b-a)/h
    return a*(2*u**3-3*u*u+1)+h*m0*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+h*m1*(u**3-u*u)
PP = 2.35
LB = [(-1, 14), (-.93, 26), (-.84, 34.5), (-.73, 41.5), (-.58, 47.3), (-.40, 51.5), (-.15, 54.5), (0, 54.5), (.2, 56), (.6, 60), (1, 60)]
tutup = lambda s: math.sqrt(max(0, 1-s*s)) if s > 0 else math.sqrt(max(0, 1-abs(s)**9))
ga = lambda a, b=0: math.exp(-a*a-b*b)

def bentuk_kepala(az, el, o=0):
    """kepala bulat, bentuk awal"""
    a, e = math.radians(az), math.radians(el); z = S(e); r = .43*(1+.055*math.exp(-((z+.38)/.38)**2))+o
    return Vector((r*1.03*S(a)*Co(e), -r*.96*Co(a)*Co(e), r*z))

def ke_az(x, d): s = d/HH; w = kurva(LB, s)*tutup(s); return math.degrees(math.copysign(asin(min(1, abs(x)/w)**(PP/2)), x)), math.degrees(asin(s))
def titik(x, d, o=0): return bentuk_kepala(*ke_az(x, d), o*PX)

def kepala_dio(s):
    H, k = s.kpl, s.k; n, K = 96, 60; vs = [kepala(360*i/n, -90+180*j/K) for j in range(K+1) for i in range(n)]
    mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(K) for i in range(n)], k, H, 180, 1e-5)
    for sg in (1, -1): ball(.085, kepala(sg*92, -6, .008), k, H, 4, (.45, .75, 1)); ball(.045, kepala(sg*86, -6, .035), mat('#D98E6B', .7), H, 3, (.35, .6, .9))
    ball(.042, kepala(0, -9, .012), k, H, 4, (.95, 1.0, .85)); rambut(s)

# batas rambut di foto: (x, d) kiri layar ke kanan layar
GARIS = [(-51, 6), (-46.5, 20), (-42, 34), (-36, 43), (-26, 50), (-13, 54), (4, 55.5), (20, 53), (31, 47), (39, 38), (45, 27), (49, 13), (51.5, 4)]
def rambut(s):
    """hitam, dahi terbuka, disisir naik lalu ke samping-belakang; sisi rapi menutup atas telinga, tengkuk pendek"""
    H = s.kpl; m = mat(GELAP, .36, 0, .22); BL = 20; r = math.radians; R = random.Random(8)
    D_ = [ke_az(x, d)[0:1]+(d,) for x, d in GARIS]; sm = [(69, -10), (72, -19), (79, -20), (85, -8), (90, 0), (99, -3), (106, -24), (116, -39), (128, -45), (180, -47)]
    TB = [(-a, d) for a, d in reversed(sm)]+D_+sm
    BT = [kurva(TB, i-180) for i in range(361)]; batas = lambda az: (lambda q: (lambda i: BT[i]*(1-q+i)+BT[min(360, i+1)]*(q-i))(int(q)))((az+180) % 360)
    def arah(az, el): a, e = r(az), r(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); return math.degrees(math.atan2(x, z+1e-6)), math.degrees(asin(y))
    def balik(ph, yy): c = Co(r(yy)); x, y, z = c*S(r(ph)), S(r(yy)), c*Co(r(ph)); return math.degrees(math.atan2(x, -y)), math.degrees(asin(z))
    rg = lambda x: 1-(1-abs(S(x)))**2.2
    SW = lambda y: 1.55*y if y < -10 else -15.5+.62*(y+10)                             # depan menyamping, belakang mengalir ke bawah
    def tebal(az, el, u):
        """tebal rambut (px)"""
        ph, yy = arah(az, el); q = ph-BL; A = abs((az+180) % 360-180); sp = ss(35, 75, abs(ph)); bl = ss(20, 60, yy); lo = ss(5, -45, el)
        t = 12+2.0*sp+7.5*ga((yy+34)/26)*ga((ph+4)/42)-4*bl*ss(0, -30, el); t -= 5*ga(q/4.5)*ss(10, -30, yy)*ss(-75, -50, yy); t *= 1-.60*ss(-5, -42, el)*ss(88, 112, A)
        psi = abs(q)-SW(yy); g1 = rg(r(psi*180/15+16*S(r(yy*2.3+q)))); g2 = rg(r(psi*180/5+22*S(r(yy*3.1))))
        az_ = az+5*S(r(el*4+az*2)); g1 += (rg(r(az_*180/13))-g1)*bl; g2 += (rg(r(az_*180/4.5))-g2)*bl; am = ss(.02, .25, u)*(1-.85*ss(.6, .95, u)*bl)*(1-.35*sp)
        kc = (.80-.42*sp)*(1-.30*bl*(1-sp)); return kc*t+am*(.55+.45*kc)*(3.0*(g1-1)+.9*(g2-1))
    N, K = 540, 120; vs = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N):
            az = -180+360*i/N; e0 = math.degrees(asin(batas(az)/HH)); el = 90-(90-e0)*u; A = abs(az); n = 11-6*ss(95, 125, A)
            vs.append(bentuk_kepala(az, el, PX*(tebal(az, el, u)*max(0, 1-u**n)**.55-.7*u**20)))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    def lok(Q, w, t=.40):
        n = len(Q); G = 10; vv = []
        for i, q in enumerate(Q):
            T = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = (q-T*q.dot(T)).normalized(); Bn = T.cross(N_); u = i/(n-1); f = w*PX*S(pi*(.06+.94*u))**.65+.0004
            vv += [q+Bn*f*Co(2*pi*g/G)+N_*f*t*S(2*pi*g/G) for g in range(G)]
        mesh(vv, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, H, 180)
    def ikut(ph, yy, L, w, naik=.6):
        """gumpalan yang mengikuti arah sisir"""
        P = []; q0 = ph-BL; sg = 1 if q0 >= 0 else -1; psi = abs(q0)-SW(yy); n = 22
        for i in range(n+1):
            y = yy+L*i/n; az, el = balik(BL+sg*(psi+SW(y)), y); b = math.degrees(asin(batas(az)/HH))
            if el < b+2.5: break
            u = (90-el)/(90-b); P.append(bentuk_kepala(az, el, PX*(tebal(az, el, u)*max(0, 1-u**11)**.55+naik*.7*S(pi*i/n)-.4)))
        if len(P) > 7: lok(P, w)
    for x, d in [(-44, 37), (-39, 46), (-33, 51), (-26, 55), (-18, 58), (-10, 60), (-2, 61.5), (6, 61.5), (13, 60), (19, 58.5), (25, 55.5), (31, 52), (36, 47), (41, 41)]:    # baris depan
        az, el = ke_az(x, d+1.5); ph, yy = arah(az, el); ikut(ph, yy, R.uniform(42, 66), R.uniform(3.8, 5.6), 2.2)
    for i in range(70): ikut(R.uniform(-80, 85), R.uniform(-60, 5), R.uniform(30, 60), R.uniform(2.2, 4.8), R.uniform(.6, 2.2))
    for i in range(60): ikut(R.uniform(-105, 105), R.uniform(-55, 15), R.uniform(35, 75), R.uniform(.5, .9), R.uniform(.8, 1.6))
    J = lambda P, w: lok(catmull([titik(x, d, o) for x, d, o in P], 7), w, .5)
    J([(-20, 60, 9), (-29, 55, 9), (-36, 47, 9), (-40, 37, 6), (-41, 27, 3.4), (-39.5, 18, 1.3)], 2.5); J([(-25, 58, 9), (-34, 51, 8.5), (-41, 42, 8), (-44.5, 31, 5), (-45.5, 21, 2.8), (-45, 12, 1.2)], 2.6)
    J([(-14, 61, 9), (-24, 56.5, 9), (-31.5, 49, 8), (-35.5, 40, 4), (-36, 33, 1.4)], 1.5); J([(26, 57, 9), (36, 49, 8), (43, 38, 6), (47.5, 24, 5), (50, 9, 2.4)], 3.0); J([(20, 58, 9), (31, 52, 8), (39, 42, 6.5), (43.5, 31, 3), (45, 23, 1.3)], 1.9)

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
