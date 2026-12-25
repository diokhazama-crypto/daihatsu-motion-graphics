"""Dio menurut character sheet: wajah, rambut, kemeja navy bermotif samping, chino krem, sepatu navy 3 garis, kartu nama.
Dipakai oleh tokoh.Tokoh('dio'). Bergaya kartun 3D, bukan potret realistis."""
from tokoh import *
import tokoh as TK
NAVY, KREM, GELAP = '#173A85', '#E6D9C3', '#15100E'
cl = lambda x: max(0, min(1, x)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(cl((x-a)/(b-a)))

def bentuk_kepala(az, el, o=0):
    """kepala agak persegi: rahang tegas, dagu bulat"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.55; A = (az+180) % 360-180
    lebar = .905-.15*ss(-.42, -.90, z)+.012*math.exp(-((z+.30)/.25)**2)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.12)**p)**(1/p)
    r += .050*math.exp(-A*A/260-((el+56)/14)**2)                                                       # dagu
    if abs(A) < 30:                                                                                    # hidung menyatu
        r += .125*math.exp(-(A/4.6)**2-((el+9.5)/4.6)**2)+.062*math.exp(-(A/3.4)**2-((el-1)/9)**2)
        r += .046*(math.exp(-((A-6.4)/2.6)**2-((el+11.6)/3.0)**2)+math.exp(-((A+6.4)/2.6)**2-((el+11.6)/3.0)**2))
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- baju
BADAN = [(.60, .238, .182), (.70, .229, .174), (.85, .234, .176), (1.0, .252, .184), (1.09, .246, .168), (1.16, .188, .138), (1.215, .112, .108)]      # bahu lebar, pinggang ramping
def lipatan(a, z):
    """lipatan kain halus: tarikan dari ketiak dan kerut di pinggang"""
    A = abs((a+pi) % (2*pi)-pi); g = lambda x, w: math.exp(-(x/w)**2); w = 0
    for a0, z0, k, t in ((1.05, .97, .30, .0050), (1.15, .90, .34, .0042), (2.05, .96, -.28, .0050), (1.95, .88, -.30, .0040)): w += t*g(z-z0-k*(A-a0)*.45, .013)*g(A-a0, .34)
    for a0, z0, k, t in ((1.35, .70, .10, .0045), (1.65, .655, -.08, .0045), (1.0, .665, .16, .0032), (2.3, .69, -.12, .0045), (2.75, .735, .05, .0035)): w += t*g(z-z0-k*(A-a0), .011)*g(A-a0, .40)
    return w

def kain(col, rough=.66, halus=420, kuat=.10):
    """material kain: anyaman halus + kerut lembut"""
    m = mat(col, rough); t = m.node_tree; b = t.nodes['Principled BSDF'].inputs
    if not b['Normal'].links:
        g = t.nodes.new('ShaderNodeTexCoord'); n1 = t.nodes.new('ShaderNodeTexNoise'); n2 = t.nodes.new('ShaderNodeTexNoise'); a = t.nodes.new('ShaderNodeMath'); bp = t.nodes.new('ShaderNodeBump'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 5
        n1.inputs['Scale'].default_value = 7; n1.inputs['Detail'].default_value = 1; n2.inputs['Scale'].default_value = halus; [t.links.new(g.outputs['Object'], n.inputs['Vector']) for n in (n1, n2)]; t.links.new(n1.outputs[0], a.inputs[0]); t.links.new(n2.outputs[0], a.inputs[2])
        bp.inputs['Strength'].default_value = kuat*2.2; bp.inputs['Distance'].default_value = .006; t.links.new(a.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b['Normal']); b['Sheen Weight'].default_value = .10
    return m

def jahit(P, m, parent, r=.0016, pj=.010, sela=.006):
    """jahitan putus-putus sepanjang garis"""
    L = [0]
    for p, q in zip(P, P[1:]): L.append(L[-1]+(q-p).length)
    def di(l): k = max(1, next((x for x, y in enumerate(L) if y >= l), len(P)-1)); return P[k-1].lerp(P[k], (l-L[k-1])/max(1e-6, L[k]-L[k-1]))
    cu = bpy.data.curves.new('jh', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 1; l = sela
    while l+pj < L[-1]:
        sp = cu.splines.new('POLY'); sp.points.add(1); sp.points[0].co = (*di(l), 1); sp.points[1].co = (*di(l+pj), 1); l += pj+sela
    return link('jh', cu, m, parent)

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
    B = s.badan; navy = kain(NAVY); tua = mat('#0F2759', .7); bng = mat('#4C6DB4', .7); krem = mat(KREM, .75); pth = mat('white', .5)
    # bukaan leher kecil di atas kancing
    s.patch(lambda z: (-.34*(z-1.170)/.045, .34*(z-1.170)/.045), 1.171, 1.214, s.k, .008)
    cyl(.080, .20, (0, .004, 1.18), s.k, B, 0, n=40)
    # kerah: tegak + lipatan runcing
    n = 48; A = [.13+(2*pi-.26)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.262+.012*(1-Co(a))/2))
    def helai(f0, f1, m, k=8, t=.007):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.022*S(pi*j/k) for j in range(k+1) for a in A]
        o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0
    def bawah(a):
        """tepi bawah kerah: ujung depan runcing, ke belakang menyatu dengan bahu"""
        d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-.13)/.80); return s.torso(g*(.50+(max(d, .5)-.50)*u if d < .93 else d), 1.078+.098*u**.85, .040-.022*u)
    helai(lambda a: atas(a, .108), bawah, navy); helai(lambda a: atas(a, .104), lambda a: s.torso(a, 1.19, -.006), krem, 4, .004)
    lp = lambda a, j: (lambda p, q: p.lerp(q, j)+(p-Vector((0, .004, p.z))).normalized()*(.022*S(pi*j)+.0052))(atas(a, .108), bawah(a))
    jahit([lp(a, .86) for a in A], bng, B, .0014, .009, .006)
    for q in (0, -1): jahit([lp(A[q]+(.05 if q == 0 else -.05), .12+.74*i/10) for i in range(11)], bng, B, .0014, .009, .006)
    # belahan kancing, saku, garis jahitan
    s.patch(lambda z: (-.085, .085), .612, 1.165, navy, .005, 4); garis_ = lambda P, r=.0022: selang(P, [r]*len(P), tua, B, 2)
    for a in (-.09, .09): garis_([s.torso(a, .615+.545*i/20, .005) for i in range(21)], .0016); jahit([s.torso(a*.80, .615+.545*i/20, .0055) for i in range(21)], bng, B)
    for z in (.67, .76, .85, .94, 1.03, 1.115):
        q = s.torso(0, z, .008); ball(.0115, q, mat('#D9DEE8', .28, 0, .5), B, 3, (1, .5, 1)); [ball(.0017, q+Vector((x*.0032, -.0056, y*.0032)), tua, B, 2) for x in (1, -1) for y in (1, -1)]; ball(.0138, q+Vector((0, .003, 0)), tua, B, 3, (1, .3, 1))
    K = [(.33, .975), (.33, .89), (.42, .868), (.80, .868), (.90, .89), (.90, .975)]; L = [s.torso(K[i % 6][0]+(K[(i+1) % 6][0]-K[i % 6][0])*k/6, K[i % 6][1]+(K[(i+1) % 6][1]-K[i % 6][1])*k/6, .004) for i in range(6) for k in range(6)]
    garis_(L+L[:1], .0020); jahit([s.torso(.615+(q[0]-.615)*.90, .921+(q[1]-.921)*.88, .0055) for q in ((K[i % 6][0]+(K[(i+1) % 6][0]-K[i % 6][0])*k/6, K[i % 6][1]+(K[(i+1) % 6][1]-K[i % 6][1])*k/6) for i in range(1, 5) for k in range(7))], bng, B); garis_([s.torso(.33+.57*i/12, .957, .004) for i in range(13)])
    garis_([s.torso(1.25+(2*pi-2.5)*i/40, 1.115, .003) for i in range(41)])
    s.tulis('DAIHATSU', .026, .172, 1.030, pth, .005); tulis_belakang(s, 'DAIHATSU', .062, 1.035, pth)
    for z in (.618, .632): jahit([s.torso(2*pi*i/160, z, .0025) for i in range(161)], bng if z > .62 else tua, B)
    for sg in (1, -1): garis_([s.torso(sg*(.62+.95*u), 1.150-.012*S(pi*u), .0035) for u in (i/14 for i in range(15))], .0016)      # jahitan bahu
    for i, c in enumerate(('#C9CED8', '#D9A441')):                                                             # pulpen di saku
        q = s.torso(.47+.075*i, .985, .010); kapsul(q+Vector((0, 0, -.03)), q+Vector((0, 0, .022)), .0058, mat('#14161C' if i else NAVY, .3, 0, .5), B); kapsul(q+Vector((0, -.0075, -.018)), q+Vector((0, -.0075, .016)), .0020, mat(c, .2, .9), B)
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
        Q = [s.torso(sg*(.50-.465*u**.9), 1.150-.310*u, .006+.012*ss(.0, .42, u)-.002*u) for u in (i/20 for i in range(21))]; pita(Q[:17], .0155, tali, B); pita(Q[16:], .0155, pink, B)
        for i in (3, 8, 13): pita([Q[i]+(Q[i+1]-Q[i])*t+Vector((0, -.003, 0)) for t in (0, .5, 1)], .0095, pink if i != 8 else pth, B)
        for i in (5, 6, 10, 11, 15): pita([Q[i]+(Q[i+1]-Q[i])*t+Vector((0, -.003, 0)) for t in (.1, .8)], .003, mat('#1C5FA8', .5), B)
    y = s.torso(0, .76).y-.022; box((.030, .016, .03), (0, y, .822), pink, B, .005); box((.022, .018, .055), (0, y-.002, .768), mat('#14161C', .3, 0, .5), B, .006); ball(.012, (0, y-.012, .765), mat('#C8CDD6', .2, .9), B, 3)
    box((.135, .014, .185), (0, y-.002, .575), mat('#AEB6C4', .22, 0, .8), B, .016); box((.112, .016, .150), (0, y-.004, .583), mat('#FBFBFA', .3, 0, .6), B, .008); box((.036, .018, .010), (0, y-.004, .745), mat('#5E6675', .4), B, .004)

def isi_kartu(s):
    """isi kartu nama Dio: pita DAIHATSU, foto, nama"""
    y = s.torso(0, .76).y-.022-.0125; B = s.badan; bx = lambda w, h, x, z, c: box((w, .001, h), (x, y, z), mat(c, .5), B, 0)
    bx(.112, .036, 0, .697, '#D3122E'); text('DAIHATSU', .0165, (0, y-.001, .709), mat('white', .5), B, depth=.0004, bevel=0)
    bx(.044, .048, 0, .643, '#CFE4F5'); [ball(r, (x, y-.0004-o, z), mat(c, .6), B, 3, (1, .06, k)) for r, x, z, c, k, o in ((.0142, .0010, .6722, '#17130F', .95, 0), (.0115, 0, .6675, '#F1C3A0', 1.05, .0003), (.0190, 0, .6470, NAVY, .55, 0))]
    text('DIO', .0330, (0, y-.0008, .6120), mat('#14213D', .5), B, depth=.0004, bevel=0); text('SALES', .0135, (0, y-.0008, .5965), mat('#5B616C', .5), B, w=800, depth=.0004, bevel=0)
BAJU_DIO = baju                                                                            # penanda: tokoh lain yang meminjam badan Dio mengganti dio.baju, jadi kartunya tidak ikut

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
        ball(.098, kepala(sg*91, -5, .004), k, H, 4, (.42, .72, 1.05)); ball(.058, kepala(sg*85, -4, .030), mat('#E0A584', .7), H, 3, (.30, .55, 1.0)); ball(.030, kepala(sg*90, -15, .02), k, H, 3, (.6, .8, 1))
    for sg in (1, -1): tempel(oval(1.5, .7, 14), sg*3.1, -14.6, mat('#8A4C36', .8), H, .002, .0005, 2)
    tl = mat('#5A3425', .6)
    for az, el, r in ((-27, -31, .0052), (30, -10, .0034)): ball(r, kepala(az, el, .001), tl, H, 2)
    for sg in (1, -1):                                                       # lingkar telinga
        P = catmull([kepala(sg*b, e, .040+h) for b, e, h in ((84, 1, -.012), (88, 8, .006), (94, 8, .012), (99, 1, .010), (99, -8, .006), (95, -16, .002), (89, -18, -.006))], 6); selang(P, [.0125*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
    rambut(s)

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

def ke_az(x, d): s = d/HH; w = kurva(LB, s)*tutup(s); return math.degrees(math.copysign(asin(min(1, abs(x)/w)**(PP/2)), x)), math.degrees(asin(s))
def titik(x, d, o=0): return bentuk_kepala(*ke_az(x, d), o*PX)

# batas rambut di foto: (x, d) kiri layar ke kanan layar
GARIS = [(-51, 6), (-46.5, 20), (-41.5, 33), (-36, 42.5), (-27, 49), (-14, 51.5), (3, 52), (18, 53), (30, 50.5), (38.5, 42), (45, 27), (49, 13), (51.5, 4)]
def rambut(s):
    """hitam, dahi terbuka, disisir naik lalu ke samping-belakang; sisi rapi menutup atas telinga, tengkuk pendek"""
    H = s.kpl; m = mat('#1A1411', .42, 0, .12); BL = 20; r = math.radians; R = random.Random(8)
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
        t = 12+2.0*sp+13.5*ga((yy+36)/27)*ga((ph+2)/38)-4*bl*ss(0, -30, el); t -= 5*ga(q/4.5)*ss(10, -30, yy)*ss(-75, -50, yy); t *= 1-.60*ss(-5, -42, el)*ss(88, 112, A)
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
    for i in range(170): ikut(R.uniform(-105, 105), R.uniform(-55, 15), R.uniform(35, 75), R.uniform(.5, .9), R.uniform(.8, 1.6))
    J = lambda P, w: lok(catmull([titik(x, d, o) for x, d, o in P], 7), w, .5)
    J([(-20, 60, 9), (-29, 55, 9), (-36, 47, 9), (-40, 37, 6), (-41, 27, 3.4), (-39.5, 18, 1.3)], 2.5); J([(-25, 58, 9), (-34, 51, 8.5), (-41, 42, 8), (-44.5, 31, 5), (-45.5, 21, 2.8), (-45, 12, 1.2)], 2.6)
    J([(-14, 61, 9), (-24, 56.5, 9), (-31.5, 49, 8), (-35.5, 40, 4), (-36, 33, 1.4)], 1.5); J([(26, 57, 9), (36, 49, 8), (43, 38, 6), (47.5, 24, 5), (50, 9, 2.4)], 3.0); J([(20, 58, 9), (31, 52, 8), (39, 42, 6.5), (43.5, 31, 3), (45, 23, 1.3)], 1.9)

KELOPAK = [1.]                                                                            # bukaan mata untuk animasi kedip: 1 terbuka, .12 tertutup
def mata(s, sg, jenis, lirik, X=20.5, Y=1):
    a, H = s.sementara, s.kpl; hit = mat(GELAP, .3, 0, .4); rx, up, lo = {'buka': (10.0, 7.0, 5.5), 'lebar': (10.8, 11.0, 9.5), 'sipit': (9.6, 3.8, 3.8)}[jenis]
    up, lo = up*KELOPAK[0], lo*KELOPAK[0]
    f = lambda x: max(0, 1-abs(x/rx)**2.3)**.62; hi = lambda x: up*f(x)+1.25*sg*x/rx; lw = lambda x: -lo*f(x)+1.25*sg*x/rx; xs = [-rx+2*rx*i/22 for i in range(23)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FAF7F4', .22, 0, .5), H, .002, .008))
    lx, ly = lirik; cx, cy = max(-3.4, min(3.4, lx*.8))-sg*.6, max(-3, min(3, ly*.8))
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.12*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(5.9, mat('#1E120C', .25), .0105); bulat(5.0, mat('#5A331D', .3, 0, .15), .0118); bulat(2.9, hit, .0131); bulat(1.35, mat('#FFFFFF', .2, emit=.8), .0146, 1.7, 2.1 if jenis != 'sipit' else .8, 16)
    if jenis != 'sipit': bulat(.65, mat('#FFFFFF', .2, emit=.5), .0146, -1.9, -2.0, 12)
    a.append(garis([(sg*X+x*1.03, Y+hi(x)+.5) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.04)], .0092, hit, H, .009, .5)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.8, -rx*.3, rx*.3, rx*.8)], .0032, mat('#8A5138', .6), H, .006, .3))
    if jenis != 'sipit': a.append(garis([(sg*X+x, Y+hi(x)+3.0) for x in (-rx*.8, -rx*.3, rx*.3, rx*.85)], .0036, mat('#CF9670', .7), H, .001, .2))

def alis(s, sg, y, miring, X=20.5):
    y -= 2.6; P = [(-12.8, -2.0), (-11.6, 2.0), (-2, 3.9), (6, 3.6), (14.2, -1.6), (5.5, -.6), (-2, -1.0), (-10, -2.6)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]
    c = Co(math.radians(miring*26)); n = S(math.radians(miring*26)); s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, mat(GELAP, .6), s.kpl, .001, .013, 5)); R = random.Random(3)
    for i in range(10):
        x = -11.2+1.75*i; h = 1.3; x1 = x+R.uniform(3.4, 4.6); z0 = -1.4+R.uniform(-.3, .5)-.02*x*(x > 4)*4; z1 = z0+h+1.0; s.sementara.append(garis([(sg*(X+q*c-w*n), y+w*c+q*n) for q, w in ((x, z0), ((x+x1)/2, (z0+z1)/2+.5), (min(x1, 8.5), min(z1, 2.6)))], .0034, mat('#3A2C24', .6), s.kpl, .013, .2))

def bibir(s, Y):
    """senyum tipis percaya diri, satu sudut sedikit naik"""
    a, H = s.sementara, s.kpl; m = mat('#DE9C84', .5, 0, .05); a.append(tempel([(-11, 2.0), (-5.5, 1.5), (-2, 2.2), (0, 1.8), (2, 2.2), (6, 2.0), (12.5, 3.8), (6, .2), (0, -1.0), (-5.5, -.4)][::-1], 0, Y, m, H, .001, .005, 5))
    a.append(tempel([(-8, .6), (-4, -.4), (0, -.8), (5, .0), (9, 1.4), (6, -2.0), (0, -3.3), (-5, -2.3)][::-1], 0, Y-.8, m, H, .001, .010, 5)); a.append(garis([(-13.5, Y+3.0), (-7, Y+.1), (0, Y-1.0), (7, Y+.6), (15, Y+5.4)], .0068, mat('#7E4232', .5), H, .009, .4))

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

# -------------------------------------------------------------------- jam tangan, kuku
def jam(s, E):
    """jam tangan di pergelangan; punggung tangan = -Z lokal"""
    a = s.sementara; k = mat('#15171C', .45, 0, .2); pk = mat('#D5DAE2', .18, .95); x = -.030; n = 40; w = .013; vs = []
    for i in range(n): t = 2*pi*i/n; vs += [Vector((x+dx, r*Co(t), r*S(t))) for dx, r in ((-w, .0535), (-w, .0585), (w, .0585), (w, .0535))]
    a.append(mesh(vs, [(4*i+q, 4*i+(q+1) % 4, 4*((i+1) % n)+(q+1) % 4, 4*((i+1) % n)+q) for i in range(n) for q in range(4)], k, E, 40))
    a.append(cyl(.030, .014, (x, 0, -.0615), pk, E, .003, n=40)); a.append(cyl(.0245, .004, (x, 0, -.0705), mat('#12306F', .15, 0, 1), E, .001, n=40)); a.append(cyl(.004, .008, (x, -.031, -.0615), pk, E, .001, rot=(90, 0, 0), n=16))
    for t in range(12): a.append(ball(.0014, (x+.020*Co(t*pi/6), .020*S(t*pi/6), -.0728), mat('white', .4), E, 1))
    for t, l in ((.9, .012), (2.6, .017)): a.append(selang([Vector((x, 0, -.0730)), Vector((x+l*Co(t), l*S(t), -.0730))], [.0012]*2, mat('white', .4), E, 2))
