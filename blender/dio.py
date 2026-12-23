"""Dio menurut character sheet: wajah, rambut, kemeja navy bermotif samping, chino krem, sepatu navy 3 garis, kartu nama.
Dipakai oleh tokoh.Tokoh('dio'). Bergaya kartun 3D, bukan potret realistis."""
from tokoh import *
import tokoh as TK
NAVY, KREM, GELAP = '#173A85', '#E6D9C3', '#15100E'
cl = lambda x: max(0, min(1, x)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(cl((x-a)/(b-a)))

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
    cyl(.108, .24, (0, .014, 1.20), kulit('#DBA47F'), B, 0, n=40)
    # kerah: tegak + lipatan runcing
    n = 48; A = [.36+(2*pi-.72)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.262+.012*(1-Co(a))/2))
    def helai(f0, f1, m, k=8, t=.007):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.016*S(pi*j/k) for j in range(k+1) for a in A]
        o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0
    def bawah(a):
        d = min(a, 2*pi-a); g = 1 if a < pi else -1; h = max(0, 1-abs(d-.40)/.62)**1.35; return s.torso(g*(d+.20*h), 1.172-.115*h, .021)
    helai(lambda a: atas(a, .124), bawah, navy); helai(lambda a: atas(a, .119), lambda a: s.torso(a, 1.19, -.006), krem, 4, .004)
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
# Satuan px dari foto acuan: x dari tengah wajah, d ke atas dari garis mata. 1 px = PX satuan.
PX, HH = .0078, 81.5; asin = lambda v: math.asin(max(-1, min(1, v)))
def kurva(T, x):
    """kurva halus lewat tabel [(x, nilai)]"""
    if x <= T[0][0]: return T[0][1]
    if x >= T[-1][0]: return T[-1][1]
    i = next(i for i in range(len(T)-1) if T[i][0] <= x <= T[i+1][0]); (x0, a), (x1, b) = T[i], T[i+1]; h = x1-x0; u = (x-x0)/h
    m0 = (b-T[i-1][1])/(x1-T[i-1][0]) if i else (b-a)/h; m1 = (T[i+2][1]-a)/(T[i+2][0]-x0) if i+2 < len(T) else (b-a)/h
    return a*(2*u**3-3*u*u+1)+h*m0*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+h*m1*(u**3-u*u)
LB = [(-1, 14), (-.93, 26), (-.84, 34.5), (-.73, 41.5), (-.58, 47.3), (-.40, 51.5), (-.15, 54.5), (0, 54.5), (.2, 56), (.6, 60), (1, 60)]
DP = [(-1, 62), (-.93, 70), (-.80, 72), (-.62, 68.5), (-.45, 67.5), (-.2, 68), (0, 67), (.15, 71), (.45, 75), (.71, 79), (1, 80)]
BL_ = [(-1, 22), (-.6, 42), (-.3, 58), (0, 68), (.3, 74), (1, 80)]
tutup = lambda s: math.sqrt(max(0, 1-s*s)) if s > 0 else math.sqrt(max(0, 1-abs(s)**9)); PP = 2.35
HD = [(-32, 0), (-28.5, 3), (-25, 8), (-20, 15.5), (-15, 15), (-8, 10), (0, 5.5), (10, 2), (18, 0)]; HL = [(-32, 7), (-22, 7.6), (-15, 7.0), (-6, 5.6), (18, 5.5)]
ga = lambda a, b=0: math.exp(-a*a-b*b)

def relief(x, d):
    """tonjolan wajah ke depan (px)"""
    A = abs(x); r = 0
    if -34 < d < 18: r += kurva(HD, d)*ga(x/kurva(HL, d))
    r += 6.2*ga((A-10.4)/4.0, (d+22.5)/(4.6 if d > -22.5 else 3.4))-.9*ga((A-17.5)/3.5, (d+22)/7)          # sayap hidung + lipatannya
    r += -5.5*ga((A-22)/12, (d-1)/7.5)+2.2*ga((A-25)/15, (d-14)/6)+3.0*ga((A-31)/13, (d+20)/11)              # rongga mata, tulang alis, pipi
    r += -2.4*ga(x/12, (d+58.5)/3.6)+2.6*ga(x/15, (d+71)/8)-1.4*ga(x/2.6, (d+34.5)/4)   # bawah bibir, dagu, alur bibir atas
    return r

def bentuk_kepala(az, el, o=0):
    a = math.radians(az); s = S(math.radians(el)); c = tutup(s); w = kurva(LB, s)*c; sn, cs = S(a), Co(a); y = (kurva(DP, s) if cs > 0 else kurva(BL_, s))*c
    x = w*math.copysign(abs(sn)**(2/PP), sn); f = y*abs(cs)**(2/PP); d = s*HH
    if cs > 0: f += relief(x, d)*ss(0, .35, cs)
    n = Vector((sn/54, -cs/70, s/80)).normalized(); return Vector((x*PX, -math.copysign(f, cs)*PX, d*PX))+n*o

def ke_az(x, d): s = d/HH; w = kurva(LB, s)*tutup(s); return math.degrees(math.copysign(asin(min(1, abs(x)/w)**(PP/2)), x)), math.degrees(asin(s))
def titik(x, d, o=0): return bentuk_kepala(*ke_az(x, d), o*PX)

def tm(P, m, parent, o=.3, tebal=0, ring=6):
    """poligon px menempel di wajah, sedikit menggembung"""
    n = len(P); cx, cy = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n; vs = [titik(cx, cy, o+tebal)]
    for k in range(1, ring+1): u = k/ring; t = tebal*math.sqrt(max(0, 1-u**3)); vs += [titik(cx+(x-cx)*u, cy+(y-cy)*u, o+t) for x, y in P]
    return mesh(vs, [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+k*n+i, 1+(k+1)*n+i, 1+(k+1)*n+(i+1) % n, 1+k*n+(i+1) % n) for k in range(ring-1) for i in range(n)], m, parent, 180)

def gm(P, r, m, parent, o=.4, ujung=.35):
    Q = catmull([titik(x, d, o) for x, d in P], 8); n = len(Q); return selang(Q, [r*PX*(ujung+(1-ujung)*S(pi*i/(n-1))**.6) for i in range(n)], m, parent)

def halus(P, k=5): return [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], k)][:-1]
camp = lambda a, b, u: tuple(x+(y-x)*u for x, y in zip(a, b))

def warna(x, d, depan):
    c = lin(KULIT)
    if not depan: return c
    A = abs(x); c = camp(c, lin('#B87652'), .24*ga((A-22)/14, (d-4)/7.5)+.13*ga((A-15)/2.6, (d+22)/6)+.22*ga(x/13, (d+58)/3.5)+.25*ga(x/11, (d+28.5)/2.2))
    c = camp(c, lin('#E08A70'), .26*ga((A-32)/13, (d+22)/10)+.20*ga(x/11, (d+19)/7)); c = camp(c, lin('#F3C7A3'), .35*ga(x/26, (d-36)/15)+.25*ga(x/3, (d+6)/11))
    km = .10*ga((d+33.5+.012*x*x)/3.3)*ss(29, 19, A)*(.55+.45*ss(3, 9, A)); jg = .10*ga((x-1)/6, (d+57.5)/2.6)+.03*ga(x/17, (d+76)/5)
    return camp(c, lin('#5F4A44'), min(.7, km+jg))

def berwarna(o, C):
    k = o.data.color_attributes.new('kulit', 'FLOAT_COLOR', 'POINT')
    for q, c in zip(k.data, C): q.color = (*c, 1)

KULIT = '#EDBD9A'
def kulit_muka():
    m = mat('#EDBD9A', .47, 0, .06); t = m.node_tree; b = t.nodes['Principled BSDF']
    if not b.inputs['Base Color'].links:
        v = t.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'kulit'; t.links.new(v.outputs[0], b.inputs['Base Color']); q = b.inputs; q['Subsurface Weight'].default_value = .16; q['Subsurface Radius'].default_value = (1, .35, .2); q['Subsurface Scale'].default_value = .03
    return m

def kepala_dio(s):
    H, k = s.kpl, s.k; N, K = 380, 300; AZ = [180*math.copysign(abs(v)**1.7, v) for v in (-1+2*i/N for i in range(N))]; vs, C = [], []
    for j in range(K+1):
        sv = -1+2*j/K; sv = math.copysign(1-(1-abs(sv))**1.25, sv); el = math.degrees(asin(sv))
        for az in AZ:
            q = bentuk_kepala(az, el); x, d = q.x/PX, sv*HH; c = warna(x, d, abs(az) < 80)
            if abs(az) < 60 and abs(x) < 24 and -62 < d < -30: h, c = titik_bibir(x, d, 5.0); q = bentuk_kepala(az, el, h*PX)
            vs.append(q); C.append(c)
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], kulit_muka(), H, 180); berwarna(o, C)
    gl = mat('#7D4433', .8); [tm([(sg*5.6+2.3*Co(t)*(1 if sg*Co(t) > 0 else .8), -24.9+1.0*S(t)+.5*sg*Co(t)) for t in (2*pi*i/20 for i in range(20))], gl, H, .25, .1, 3) for sg in (1, -1)]
    tl = mat('#4A2A20', .6); [ball(r*PX, titik(x, d, .1), tl, H, 2) for x, d, r in ((-34, -49, .95), (-18.5, -63, .6), (25, -67, .45), (39, -45, .4))]
    tua = mat('#C07F5E', .6)
    for sg in (1, -1):                                                       # telinga: daun, lingkar luar, lekuk
        E = empty((sg*51.5*PX, 1*PX, -23*PX), parent=H); E.rotation_euler = (math.radians(-8), math.radians(sg*9), math.radians(sg*-15)); p = PX
        E.scale = (.8, .86, .86); ball(19*p, (sg*4*p, 0, 0), k, E, 4, (.26, .62, 1.0)); ball(12*p, (sg*7*p, -1.5*p, 1*p), tua, E, 4, (.22, .55, 1.0)); ball(5.2*p, (sg*5.5*p, -4*p, -15*p), k, E, 3, (.6, .9, 1))
        L = [(-9.5, 1), (-9, 10), (-4, 17), (4, 18), (10, 12), (11, 2), (8, -8), (3, -15)]; Q = catmull([Vector((sg*8.5*p, y*p, z*p)) for y, z in L], 6); selang(Q, [2.5*p]*len(Q), k, E, 5)
        Q = catmull([Vector((sg*9.0*p, y*p, z*p)) for y, z in ((-1, 9), (4, 6), (5, -2), (1, -8), (-4, -9))], 6); selang(Q, [1.7*p*(.5+.5*S(pi*i/(len(Q)-1))) for i in range(len(Q))], k, E, 4)
    rambut(s)

# batas rambut di foto: (x, d) kiri layar ke kanan layar
GARIS = [(-51, 6), (-46.5, 20), (-42, 34), (-36, 43), (-26, 50), (-13, 54), (4, 55.5), (20, 53), (31, 47), (39, 38), (45, 27), (49, 13), (51.5, 4)]
def rambut(s):
    """hitam, dahi terbuka, disisir naik lalu ke samping-belakang; sisi rapi menutup atas telinga, tengkuk pendek"""
    H = s.kpl; m = mat(GELAP, .36, 0, .22); BL = 20; r = math.radians; R = random.Random(8)
    D_ = [ke_az(x, d)[0:1]+(d,) for x, d in GARIS]; sm = [(69, -10), (72, -19), (79, -20), (85, -8), (90, 0), (97, -3), (102, -34), (110, -54), (124, -61), (180, -63)]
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
        return t+am*(3.9*(g1-1)+1.0*(g2-1))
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
            u = (90-el)/(90-b); P.append(bentuk_kepala(az, el, PX*(tebal(az, el, u)*max(0, 1-u**11)**.55+naik*S(pi*i/n)-.4)))
        if len(P) > 7: lok(P, w)
    for x, d in [(-44, 37), (-39, 46), (-33, 51), (-26, 55), (-18, 58), (-10, 60), (-2, 61.5), (6, 61.5), (13, 60), (19, 58.5), (25, 55.5), (31, 52), (36, 47), (41, 41)]:    # baris depan
        az, el = ke_az(x, d+1.5); ph, yy = arah(az, el); ikut(ph, yy, R.uniform(42, 66), R.uniform(3.8, 5.6), 2.2)
    for i in range(70): ikut(R.uniform(-80, 85), R.uniform(-60, 5), R.uniform(30, 60), R.uniform(2.2, 4.8), R.uniform(.6, 2.2))
    for i in range(60): ikut(R.uniform(-105, 105), R.uniform(-55, 15), R.uniform(35, 75), R.uniform(.5, .9), R.uniform(.8, 1.6))
    J = lambda P, w: lok(catmull([titik(x, d, o) for x, d, o in P], 7), w, .5)
    J([(-20, 60, 11), (-29, 55, 11.5), (-36, 47, 9), (-40, 37, 6), (-41, 27, 3.4), (-39.5, 18, 1.3)], 2.5); J([(-25, 58, 11), (-34, 51, 11), (-41, 42, 8), (-44.5, 31, 5), (-45.5, 21, 2.8), (-45, 12, 1.2)], 2.6)
    J([(-14, 61, 11), (-24, 56.5, 11.5), (-31.5, 49, 8), (-35.5, 40, 4), (-36, 33, 1.4)], 1.5); J([(26, 57, 11), (36, 49, 10.5), (43, 38, 8), (47.5, 24, 5), (50, 9, 2.4)], 3.0); J([(20, 58, 11), (31, 52, 10), (39, 42, 6.5), (43.5, 31, 3), (45, 23, 1.3)], 1.9)

def mata(s, sg, jenis, lirik):
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .35, 0, .3); X, Y = sg*23.4, -.6; rx, up, lo = {'buka': (13.2, 7.4, 5.8), 'lebar': (13, 9.0, 7.4), 'sipit': (13, 3.8, 3.4)}[jenis]
    f = lambda x: max(0, 1-abs(x/rx)**2.1)**.72; mr = lambda x: .75*sg*x/rx; hi = lambda x: up*f(x)+mr(x); lw = lambda x: -lo*f(x)+mr(x); xs = [-rx+2*rx*i/26 for i in range(27)]
    G = lambda x, y, u: u*max(0, 1-(x/rx)**2)*max(0, 1-(y/(up+1))**2)                    # bola mata sedikit menonjol
    def isi(P, m, o, ring=6):
        n = len(P); cx, cy = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n; vs = [titik(X+cx, Y+cy, o+G(cx, cy, 2.4))]
        for k in range(1, ring+1): vs += [titik(X+cx+(x-cx)*k/ring, Y+cy+(y-cy)*k/ring, o+G(cx+(x-cx)*k/ring, cy+(y-cy)*k/ring, 2.4)) for x, y in P]
        a.append(mesh(vs, [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+k*n+i, 1+(k+1)*n+i, 1+(k+1)*n+(i+1) % n, 1+k*n+(i+1) % n) for k in range(ring-1) for i in range(n)], m, H, 180))
    isi([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], mat('#F1EBE6', .3, 0, .3), .5)
    lx, ly = lirik; cx, cy = max(-4.5, min(4.5, lx*.9))-sg*.3, max(-3, min(3, ly*.8))+.9
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; isi([(x, max(lw(x)+.05, min(hi(x)-.05, y))) for x, y in P], m, o, 4)
    bulat(7.3, mat('#120A07', .45), .62); bulat(6.4, mat('#4A2914', .45), .72); bulat(3.5, mat('#040303', .5), .82); bulat(1.6, mat('#FFFFFF', .2, emit=.8), .94, 2.2, 2.6 if jenis != 'sipit' else .6, 14)
    lid = mat('#B27453', .6); a.append(gm([(X+x*1.03, Y+hi(x)+.25) for x in (-rx, -rx*.75, -rx*.35, 0, rx*.35, rx*.75, rx)], .95, hit, H, 1.5, .55)); a.append(gm([(X+x, Y+lw(x)-.2) for x in (-rx*.95, -rx*.5, 0, rx*.5, rx*.95)], .42, lid, H, .8, .3))
    if jenis != 'sipit': a.append(gm([(X+x*1.05, Y+hi(x)+(2.9 if abs(x) < rx*.8 else 1.6)) for x in (-rx, -rx*.55, 0, rx*.55, rx)], .42, lid, H, .15, .2))

ALIS = {-1: [(-6.5, 12.5), (-13, 17), (-23, 19.5), (-33, 19.7), (-39.5, 16), (-44, 8.2), (-41.5, 7), (-33, 11), (-23, 12.4), (-13, 10.4), (-7, 8.6)], 1: [(4.5, 11.0), (8, 15), (17, 18.4), (28.5, 19.8), (35, 17), (41, 9.6), (33.5, 11.8), (25, 13.8), (14.5, 12.6), (5.5, 9.0)]}
def alis(s, sg, naik, miring):
    P = halus(ALIS[sg], 4); n = len(P); cx = sum(p[0] for p in P)/n; cy = sum(p[1] for p in P)/n; t = -sg*miring*.42; c, q = Co(t), S(t)
    Q = [(cx+(x-cx)*c-(y-cy)*q, cy+(y-cy)*c*.74+(x-cx)*q+naik*1.1+1.2) for x, y in P]; s.sementara.append(tm(Q[::-1], mat('#33271F', .9), s.kpl, .12, .45, 6))

ATAS, TENGAH, BAWAH = [(0, -39.6), (5, -38.2), (10, -39.9), (15, -42.4), (20.5, -45)], [(0, -46.2), (5, -45.3), (10, -45.7), (15, -45.8), (20.5, -45)], [(0, -54), (7, -53.2), (13, -50.6), (17, -47.8), (20.5, -45)]
def titik_bibir(x, d, lengkung):
    """tinggi (px) dan warna kulit di sekitar mulut; lengkung None = tanpa bibir"""
    c = warna(x, d, True); h = 0; xx = abs(x)*1.19
    if lengkung is None or xx > 23: return h, c
    A = min(20.5, xx); d_ = -45+(d+44-lengkung*(min(26, xx)/20.5)**2)*1.18; T, M, B = kurva(ATAS, A), kurva(TENGAH, A), kurva(BAWAH, A); f = ss(21.5, 18, xx); u, l = (d_-M)/max(.6, T-M), (M-d_)/max(.6, M-B)
    if u >= 0: h = 1.7*f*S(pi*min(1, u)**.8)**.8 if u < 1 else 0; c = camp(c, lin('#CB8272'), f*ss(1.16, .86, u)*.92)
    else: h = 2.5*f*S(pi*min(1, l)**.75)**.8 if l < 1 else 0; c = camp(c, lin('#D98D80'), f*ss(1.14, .84, l)*.92); c = camp(c, (.95, .62, .56), .22*f*ga((l-.42)/.22, x/9))
    return h, camp(c, lin('#7A3A30'), .9*ga((d_-M)/.75)*ss(23, 19.5, xx))

def bibir(s, lengkung):
    """lembaran penutup senyum bawaan untuk ekspresi lain"""
    N, K = 96, 64; vs, C = [], []
    for j in range(K+1):
        for i in range(N+1): x = -31+62*i/N; d = -63.5+33*j/K; h, c = titik_bibir(x, d, lengkung); e = ss(0, 1, min(1, min(i, N-i)/14, min(j, K-j)/9)); vs.append(titik(x, d, h-.3+2.9*e if lengkung is None else h-.3+1.2*e)); C.append(c)
    o = mesh(vs, [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(K) for i in range(N)], kulit_muka(), s.kpl, 180); o.visible_shadow = False; berwarna(o, C); s.sementara.append(o)

def mulut(s, jenis):
    a, H = s.sementara, s.kpl
    if jenis == 'senyum': return                                             # sudah dipahat di kepala
    if jenis in ('teriak', 'o'): bibir(s, None)
    if jenis in ('senyum', 'datar', 'cemberut', 'gelombang'): return bibir(s, {'senyum': 5.0, 'datar': 0, 'cemberut': -4.5, 'gelombang': -2.5}[jenis])
    w, ta, y0, ba = {'tawa': (19.5, -2.4, -40, 15), 'teriak': (15, 3, -43, 17), 'o': (7.5, 5, -46, 7)}[jenis]; n = 28; at, bw = mat('#C67C6C', .5), mat('#D58878', .45, 0, .1)
    top = lambda x: y0+ta*(1-(x/w)**2); bot = lambda x: y0-ba*max(0, 1-abs(x/w)**2.3)**.72; xs = [-w+2*w*i/n for i in range(n+1)]
    a.append(tm([(x, top(x)) for x in xs]+[(x, bot(x)) for x in xs[-2:0:-1]], mat('#3E0D10', .6), H, 3.6, .0, 8))
    if jenis != 'o': a.append(tm([(x*.55, y0-ba*.76+3.6*math.copysign(max(0, 1-(x/w)**2)**.5, q)) for q in (1, -1) for x in (xs if q > 0 else xs[::-1])], mat('#D9626A', .4, 0, .2), H, 3.9, .8, 5))
    if jenis != 'o': g = lambda x: top(x)-(6.4 if jenis == 'tawa' else 5)*max(0, 1-abs(x/w)**4)**.6; a.append(tm([(x*.95, top(x)-.2) for x in xs]+[(x*.95, g(x)) for x in xs[-2:0:-1]], mat('#FBF8F3', .18, 0, .6), H, 4.15, .5, 6))
    a.append(gm([(x*1.03, top(x)+1.5*(1-(x/w)**4)) for x in xs[::4]], .95, at, H, 3.4, .35)); a.append(gm([(x*1.03, bot(x)-1.0*(1-(x/w)**4)) for x in [-w]+[w*Co(pi*i/8) for i in range(7, 0, -1)]+[w]], 1.25, bw, H, 3.4, .35))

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
