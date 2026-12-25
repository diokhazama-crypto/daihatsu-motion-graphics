"""Penjahat mungil bertudung (tokoh orisinal), tiga pilihan: kayu (topeng ukir), porselen (topeng retak emas), bayangan (tanpa wajah).
python topeng.py <folder> kayu,porselen,bayangan [skala] [sampel]"""
from gulita import *; import gulita as GL
from ruang import lampu_area, dunia_
V = dict(kayu=dict(luar='#1B1A20', dalam='#8E1F1A', emas='#E2A93B', sarung='#4A2417', mata='#FFB02E'), porselen=dict(luar='#1D2350', dalam='#5B2E8C', emas='#D9C38A', sarung='#1A1C33', mata='#4FE3FF'), bayangan=dict(luar='#4A1024', dalam='#1C1220', emas='#C9783A', sarung='#1A1216', mata='#FF6A1E'))
if os.environ.get('WARNA', 'zamrud') == 'zamrud':                                            # hijau zamrud, hitam, emas (WARNA=awal untuk warna pertama)
    for j, l, d, m in (('kayu', '#136B43', '#12201B', '#FFB02E'), ('porselen', '#0F6A45', '#13261F', '#5DFFA0'), ('bayangan', '#0E5A3A', '#0F1A16', '#7DFF5A')): V[j].update(luar=l, dalam=d, emas='#DDA83E', sarung='#2A2018', mata=m)
def topeng(H, jenis, v):
    """permukaan topeng: medan tinggi + lubang mata dan mulut"""
    Nx, Nz = 230, 270; z0, z1 = -.53, .45; ky = jenis == 'kayu'
    lb = (lambda z: .445*max(0, 1-abs((z+.04)/.49)**3.0)**.5*(1-.20*ss(0, -.5, z))) if ky else (lambda z: .43*max(0, 1-abs((z+.04)/.49)**2.4)**.5*(1-.26*ss(.05, -.5, z)))
    def mt(x, z):                                                                 # >0 di dalam lubang mata
        a = abs(x)-.185; m = .34 if ky else .16; q = z-.055-m*a; return 1-(abs(a)/(.128 if ky else .115))**2-(q/(.047 if ky and q > 0 else .062 if ky else .050))**2
    def ml(x, z):
        if ky: q = z+.285-.55*x*x; return 1-(abs(x)/.235)**4-(q/.062)**2
        q = z+.265-1.45*x*x; return 1-(abs(x)/.215)**2-(q/.017)**2
    def alis(x, z): a = abs(x); return g1_(z-(.150+.42*(a-.10)-.9*max(0, a-.27)**2*4), .042)*ss(.02, .07, a)*ss(.43, .34, a)
    def y(x, z):
        a = abs(x); r = .53-.95*x*x-.22*z*z
        if ky: r += .055*alis(x, z)+.115*g1_(x, .060)*g1_(z+.075, .085)+.055*g1_(a-.065, .035)*g1_(z+.125, .035)+.05*g1_(a-.27, .10)*g1_(z+.12, .08)+.045*g1_(1+ml(x, z)*0-1+max(0, -ml(x, z))-.35, .35)*(ml(x, z) < 0)+.06*g1_(x, .12)*g1_(z+.47, .07)+.03*g1_(x, .05)*g1_(z-.30, .10); r += .007*S(60*(math.hypot(a-.27, z+.12)))*g1_(math.hypot(a-.27, z+.12), .10)
        else: r += .085*g1_(x, .038)*g1_(z+.055, .10)*1+.018*alis(x, z)+.022*g1_(a-.22, .09)*g1_(z+.12, .07)+.022*g1_(x, .10)*g1_(z+.40, .06)
        return -r-.02*max(0, 1-abs(max(mt(x, z), ml(x, z)) if ky else mt(x, z))/.35)-(0 if ky or a > .19 else .014*g1_(z+.265-1.45*x*x, .024)*(1-(a/.19)**4))
    M = [mat('#8A3A1E', .42, 0, .45), mat('#E2A93B', .28, .85), mat('#17110F', .4, 0, .4), mat('#C3271D', .35, 0, .5)] if ky else [mat('#F2EEE6', .16, 0, .9), mat('#E3B24C', .22, .9), mat('#0E4A33', .3, 0, .6), mat('#7B1F3C', .3, 0, .6)]
    vs = [((2*i/Nx-1)*lb(z), 0, z) for z in (z0+(z1-z0)*j/Nz for j in range(Nz+1)) for i in range(Nx+1)]; vs = [(x, y(x, z), z) for x, _, z in vs]; fs, mi = [], []
    R = random.Random(5); rk = []
    if not ky:
        for sx, sz, dx, dz, n in ((.30, .40, -.030, -.040, 9), (.17, .235, .035, -.006, 6), (-.40, -.02, .030, -.035, 7), (-.29, -.15, -.006, -.040, 5)):
            p = [(sx, sz)]; [p.append((p[-1][0]+dx+R.uniform(-.022, .022), p[-1][1]+dz+R.uniform(-.018, .018))) for _ in range(n)]; rk += list(zip(p, p[1:]))
    def dekat(x, z): return min((math.hypot(x-(a[0]+(b[0]-a[0])*t), z-(a[1]+(b[1]-a[1])*t)) for a, b in rk for t in [cl(((x-a[0])*(b[0]-a[0])+(z-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2))]), default=9)
    for j in range(Nz):
        for i in range(Nx):
            k = j*(Nx+1)+i; x, _, z = vs[k]; a = abs(x); e, u = mt(x, z), ml(x, z)
            if e > 0 or (u > 0): continue
            tp = lb(z)-a
            if ky: q = 1 if alis(x, z) > .55 or tp < .020 or z > z1-.02 or z < z0+.02 else 2 if e > -.55 else 3 if u > -.75 else 1 if a < .040*(1-abs(z-.33)/.09) and z > .24 else 3 if a < .062*(1-abs(z-.33)/.125) and z > .20 else 1 if abs(math.hypot(a-.27, z+.12)-.088) < .009 else 0
            else: q = 1 if dekat(x, z) < .0052 or tp < .012 else 2 if e > -.42 or (abs(a-.185) < .020*(1-(z+.13)/-.13*0) and -.20 < z < .0 and abs(a-.185) < .020*(z+.20)/.20) or (abs(a-.185) < .018 and .1 < z < .245 and abs(a-.185) < .018*(.245-z)/.13) else 3 if u > -2.2 and a < .20 and abs(z+.265-1.45*x*x) < .034*(1-(a/.20)**2) else 2 if a < .030*(1-abs(z-.29)/.07) and abs(z-.29) < .07 else 0
            fs.append((k, k+1, k+Nx+2, k+Nx+1)); mi.append(q)
    o = mesh(vs, fs, M[0], H, 180); [o.data.materials.append(m) for m in M[1:]]
    if len(o.data.polygons) == len(mi):
        for p, q in zip(o.data.polygons, mi): p.material_index = q
    q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .030; q.offset = -1 if sum(p.normal.y for p in o.data.polygons) < 0 else 1
    if ky:
        gd = mat('#F5E6C2', .3, 0, .5)
        for sg in (1, -1):
            for x, s_, h in ((.175, 1, .15), (.095, -1, .085)): P = [Vector((sg*(x+.02*u*u), -.545+.95*x*x-.035*S(pi*u), -.285+.55*x*x+s_*(-.055+h*u))) for u in (i/12 for i in range(13))]; selang(P, [.024*max(.05, 1-i/12)**.7 for i in range(13)], gd, H, 6)
        for i in range(6): x = -.125+.05*i; box((.040, .02, .042), (x, -.485+.95*x*x, -.272+.55*x*x), gd, H, .008)
        kristal((0, -.545, .27), .034, .115, mat('#FFB02E', .1, 0, 1, 1), H)
V['perunggu'] = dict(luar='#136B43', dalam='#12201B', emas='#DDA83E', sarung='#2A2018', mata='#6DFF8A')
def perunggu(H, v):
    """topeng perunggu ukir: alis menukik, mulut cemberut, kumis dan janggut sulur emas"""
    Nx, Nz, z0, z1 = 300, 330, -.55, .45; lb = lambda z: .44*max(0, 1-abs((z+.05)/.50)**2.8)**.5*(1-.26*ss(-.05, -.5, z)); em = mat('#F0B848', .22, .9); br = mat('#8A5A2C', .34, .92); ht = mat('#1A130E', .45, .6)
    ec = lambda sg, t: (sg*(.190+.128*Co(t)), .040+.42*.128*Co(t)+(.050 if S(t) > 0 else .040)*S(t)*(1-.25*Co(t)))
    def mt(x, z): a = abs(x)-.190; q = z-.040-.42*a; return 1-(a/.128)**2-(q/((.050 if q > 0 else .040)*(1-.25*a/.128)))**2
    bz = lambda a: .100+.60*(a-.07)-.55*max(0, a-.27); mz = lambda x: -.290-1.25*x*x
    def y(x, z):
        a = abs(x); r = .53-.95*x*x-.22*z*z; al = g1_(z-bz(a), .046)*ss(.0, .06, a)*ss(.43, .35, a)
        r += .080*al-.030*g1_(a-.19, .12)*g1_(z-.035, .075)+.125*g1_(x, .042+.022*ss(.05, -.12, z))*ss(.17, .02, z)*ss(-.165, -.120, z)+.040*g1_(a-.062, .030)*g1_(z+.118, .030)+.052*g1_(a-.285, .085)*g1_(z+.085, .060)-.030*g1_(a-.25, .07)*g1_(z+.24, .08)
        r += (.034*g1_(z-mz(x)-.030, .026)+.038*g1_(z-mz(x)+.034, .028))*ss(.185, .12, a)+.060*g1_(x, .10)*g1_(z+.455, .07)+.030*g1_(a-.055, .018)*g1_(z-.10, .05)
        r += .020*(1-abs(((z-.20-.35*a)*16) % 1*2-1))**2*ss(.17, .20, z-.35*a+.04)*ss(.13, .17, a)*ss(.36, .28, a)*ss(.44, .38, z)
        return -r
    vs = [((2*i/Nx-1)*lb(z), 0, z) for z in (z0+(z1-z0)*j/Nz for j in range(Nz+1)) for i in range(Nx+1)]; vs = [(x, y(x, z), z) for x, _, z in vs]; fs = []; mi = []
    for j in range(Nz):
        for i in range(Nx):
            k = j*(Nx+1)+i; x, _, z = vs[k]; a = abs(x); e = mt(x, z)
            if e > .06: continue
            fs.append((k, k+1, k+Nx+2, k+Nx+1)); mi.append(0)
    o = mesh(vs, fs, br, H, 180); o.data.materials.append(ht)
    if len(o.data.polygons) == len(mi): [setattr(p, 'material_index', q) for p, q in zip(o.data.polygons, mi)]
    q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .030; q.offset = -1 if sum(p.normal.y for p in o.data.polygons) < 0 else 1
    pt = lambda x, z, o=.004: Vector((x, y(x, z)-o, z)); g = lambda Q, r, m=em, o=.004: selang([pt(x, z, o) for x, z in Q], r if isinstance(r, list) else [r]*len(Q), m, H, 5); ram = lambda r, n, p=.8: [r*max(.08, S(pi*(.10+.88*i/(n-1))))**p for i in range(n)]
    for sg in (1, -1):
        Q = [ec(sg, 2*pi*i/60) for i in range(61)]; g(Q, .0115)                                      # bingkai mata
        Q = [(sg*a, bz(a)+.004) for a in (.035+.345*i/30 for i in range(31))]; g(Q, [.027*max(.12, 1-(i/30)**2.2)**.6*min(1, .5+i/8) for i in range(31)], em, -.004)                                   # alis emas
        Q = [(sg*(.030+.020*u+.215*u), -.205-.075*S(pi*u*.62)+.020*u) for u in (i/16 for i in range(17))]; x0, zz = Q[-1]; Q += [(x0+sg*(.052*S(2*pi*1.15*t))*(1-.7*t), zz+(.052-.052*Co(2*pi*1.15*t))*(1-.35*t)) for t in (i/26 for i in range(1, 27))]; g(Q, [.021*max(.25, 1-i/(len(Q)-1))**.8 for i in range(len(Q))])                          # kumis sulur
        for x0, q0, w, ar in ((.300, .035, .050, 1), (.235, .285, .050, 1)): Q = [(sg*(x0+x), q0-.07*(q0 < .1)*1.6+z) for x, z in ukel((0, 0), ar, w, 34)]; g([q for q in Q if abs(q[0]) < lb(q[1])-.012], ram(.0085, len([q for q in Q if abs(q[0]) < lb(q[1])-.012])))
        for d in (.040, .085): Q = [(sg*(d+.02*S(3*u)), -.395-(.125-.5*d)*u) for u in (i/14 for i in range(15))]; g(Q, [.018*(1-u)**.7+.002 for u in (i/14 for i in range(15))])
    g([(x, mz(x)) for x in (-.165+.33*i/30 for i in range(31))], ram(.0095, 31, .5), ht, -.002); g([(.012*S(4*u), -.385-.150*u) for u in (i/16 for i in range(17))], [.024*(1-u)**.7+.002 for u in (i/16 for i in range(17))])
    E = [(-lb(z), z) for z in (z0+.004+(z1-z0-.008)*i/80 for i in range(81))]; E += [(-x, z) for x, z in E[::-1]]; g(E+E[:1], .0125)
    for q, (w, h, z) in enumerate(((.105, .085, .165), (.075, .085, .225), (.045, .10, .285))): g([(w*(1-abs(2*t-1))**0*(2*t-1), z+h*(1-abs(2*t-1)**1.6)) for t in (i/20 for i in range(21))], .0095)
    p = pt(0, .235, .012); hull([p+Vector((x*.030, 0 if abs(x)+abs(z) else -.028, z*.046)) for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1), (0, 0))], mat(v['mata'], .08, 0, 1, 1.3), H, 0, 1)
def kepala_t(s):
    H, v, j = s.kpl, V[GL.JENIS], GL.JENIS; gl = mat('#070608', .9)
    ball(.445, (0, .03, 0), gl, H, 5, (1, .92, 1.12)); e = mat(v['mata'], .5, emit=5)
    for sg in (1, -1):
        if j == 'bayangan':                                                            # mata menyala + seringai di kegelapan
            P = [(sg*(.075+.235*u), -.470+.35*(.075+.235*u)**2*2, .015+.115*u) for u in (i/12 for i in range(13))]; selang([Vector(p) for p in P], [.046*S(pi*(.06+.90*i/12))**.7 for i in range(13)], mat(v['mata'], .5, emit=2.2), H, 6); selang([Vector(p)+Vector((0, -.022, 0)) for p in P[2:10]], [.026*S(pi*(.06+.9*i/7))**.7 for i in range(8)], mat('#FFD27A' if v['mata'] == '#FF6A1E' else '#E6FFC0', .5, emit=2.4), H, 5); asap((sg*.20, -.40-.01*sg, .07), .19, .16, v['mata'], H, .8, 0, .5)
        else: ball(.040, (sg*.180, -.415, .058), e, H, 4, (1.5, .6, .8)); asap((sg*.185, -.40, .055), .15, .12, v['mata'], H, 1.0, 0, .7)
    if j == 'bayangan':
        N = 14; f = lambda x: -.235+1.15*x*x; Z = [Vector((x, -.478+.7*x*x, f(x)+(.030 if i % 2 else -.030)*(1-(x/.25)**2))) for i, x in enumerate(-.25+.5*i/N for i in range(N+1))]; o = tube(Z, .010, mat(v['mata'], .5, emit=2.6), H, smooth=False)
        for sg in (1, -1): selang([Vector((x, -.474+.7*x*x, f(x)+sg*.040*(1-(x/.25)**2))) for x in (-.25+.5*i/20 for i in range(21))], [.007]*21, mat(v['mata'], .5, emit=2.2), H, 4)
    elif j == 'perunggu': perunggu(H, v)
    else: topeng(H, j, v)
    # tudung: bibir depan sampai ujung lancip di belakang
    N, K = 96, 40; lu, dl, em = kain(v['luar'], .75, 260, .2), kain(v['dalam'], .75, 260, .2), mat(v['emas'], .26, .85); P = []
    for k in range(K+1):
        u = k/K; r = (1-u**2.5)**.5 if u < 1 else 0
        for i in range(N):
            t = 2*pi*i/N; x, z = S(t), Co(t); lp = u*(1-u)*4*(.022*S(7*t+5*u)+.016*S(13*t+2)); px = .575*x*abs(x)**-.0*(1-.10*max(0, z)**3-.20*max(0, -z)**2)*(r+lp); pz = (.640*z+.085*max(0, z)**9)*(r+lp)-.02+.16*u*u; P.append((px, -.395+.10*max(0, -z)-.045*max(0, z)**3+1.02*u-.05*S(pi*u), pz))
    o = mesh(P, [(k*N+i, k*N+(i+1) % N, (k+1)*N+(i+1) % N, (k+1)*N+i) for k in range(K) for i in range(N)], lu, H, 180, 1e-5); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .035; q.offset = 1; c = selang(P[:N], [.030]*N, lu, H, 6); c.data.splines[0].use_cyclic_u = True if c.type == 'CURVE' else None
    selang([Vector(p)*1.0+Vector((p[0]*.03, -.024, p[2]*.03)) for p in P[:N]]+[Vector(P[0])*1.0+Vector((0, -.024, P[0][2]*.03))], [.0135]*(N+1), em, H, 4)
def baju_t(s):
    B, v = s.badan, V[GL.JENIS]; em = mat(v['emas'], .26, .85); lu, dl = kain(v['luar'], .75, 260, .2), kain(v['dalam'], .75, 260, .2)
    s.patch(lambda z: (-.42-.10*(z-.6), .42+.10*(z-.6)), .605, 1.165, dl, .006, 8)
    for sg in (1, -1):
        selang([s.torso(sg*(.43+.10*(.565*i/24)), .605+.55*i/24, .009) for i in range(25)], [.0075]*25, em, B, 4)
        for z0 in (.73, .83, .93): selang([s.torso(sg*(.05+x*4.2), z, .0085) for x, z in ukel((0, z0), 1, .030)], [.0042*(.45+.55*S(pi*i/40)) for i in range(41)], em, B, 3)
    N = 80; f = lambda z, o, a: s.torso(a, .62, o)+Vector((0, 0, z-.62)); q = [f(z, o, 2*pi*i/N) for z, o in ((.560, .012), (.572, .026), (.625, .032), (.678, .026), (.690, .012)) for i in range(N)]; mesh(q, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(4) for i in range(N)], mat(v['sarung'], .7), B, 180)
    for z in (.580, .670): selang([f(z, .030, 2*pi*i/N) for i in range(N+1)], [.0065]*(N+1), em, B, 3)
    for i in range(18): p = f(.625, .035, 2*pi*(i+.5)/18); hull([p+Vector((x*.017*Co(2*pi*(i+.5)/18), x*.017*S(2*pi*(i+.5)/18), z*.020)) for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1))]+[p*1.0+Vector((.008*S(2*pi*(i+.5)/18), -.008*Co(2*pi*(i+.5)/18), 0))], em, B, 0, 1)
    if GL.JENIS == 'perunggu': gerhana(B, s.torso(0, .625, .045), .075)
    # lipatan tudung di bahu + kancing kristal
    n, K = 110, 16; C_ = catmull([Vector(p) for p in ((.20, 0, 1.33), (.33, 0, 1.30), (.43, 0, 1.20), (.455, 0, 1.09), (.44, 0, 1.03))], 4); vs = []
    for c in C_:
        w = ss(1.33, 1.05, c.z)
        for i in range(n): a = 2*pi*i/n; k = 1+w*.035*S(a*9+S(a*2)); vs.append((c.x*k*S(a), -c.x*k*.80*Co(a), c.z-.06*w*g1_((a+pi) % (2*pi)-pi, .5)))
    m = len(C_); o = mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)], lu, B, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .016; E = [Vector(p) for p in vs[-n:]]; selang(E+E[:1], [.0105]*(n+1), em, B, 4)
    p = Vector((0, -.395, 1.075)) if GL.JENIS != 'perunggu' else s.torso(0, .985, .02); cyl(.066, .020, p, em, B, .004, (90, 0, 0), 8); o = kristal(p+Vector((0, -.030, -.060)), .036, .12, mat(v['mata'], .1, 0, 1, 1.0), B)
def sepatu_t(s, E):
    """sepatu bot berujung melengkung"""
    add, v = s.sementara.append, V[GL.JENIS]; m, em = mat(v['sarung'], .45, 0, .3), mat(v['emas'], .26, .85); add(ball(.1, (0, -.085, .070), m, E, 4, (.95, 1.45, .74))); P = catmull([(0, -.17, .055), (0, -.245, .075), (0, -.275, .135), (0, -.235, .165)], 6); add(selang(P, [.066*(1-.82*i/(len(P)-1)) for i in range(len(P))], m, E, 6)); add(ball(.024, P[-1], em, E, 3)); add(cyl(.082, .22, (0, .035, .06), m, E, .01, r2=.100)); add(cyl(.110, .045, (0, .035, .27), em, E, .01)); add(hull([(.092*Co(t), -.075+.175*S(t), z) for t in (2*pi*i/36 for i in range(36)) for z in (0, .028)], mat('#0D0B0E', .7), E, .006))
rok_panjang = GL.rok
def rok_pendek(a, z, kibar=0): p = rok_panjang(a, z, kibar); p.z = .64-(.64-p.z)*.56; return p
def bot(s, E):
    """sepatu bot kulit tinggi berlis emas"""
    add, v = s.sementara.append, V[GL.JENIS]; m, m2, em = mat('#4A3220', .5, 0, .25), mat('#2A1C13', .55, 0, .2), mat(v['emas'], .26, .85); add(ball(.1, (0, -.085, .072), m, E, 4, (1.0, 1.5, .78))); add(hull([(.100*Co(t), -.078+.180*S(t), z) for t in (2*pi*i/36 for i in range(36)) for z in (0, .032)], mat('#0D0B0E', .7), E, .006))
    add(cyl(.090, .30, (0, .030, .05), m, E, .01, r2=.112)); add(cyl(.128, .085, (0, .030, .315), m2, E, .012, r2=.138))
    for z, r in ((.318, .132), (.396, .140), (.105, .102)): add(selang([Vector((r*Co(2*pi*i/32), .030+r*S(2*pi*i/32), z)) for i in range(33)], [.0085]*33, em, E, 4))
    for z in (.165, .215, .265): add(selang([Vector(((.098+.03*(z-.05))*S(a), .030-(.098+.03*(z-.05))*Co(a), z+.018*abs(S(a)))) for a in (-1.2+2.4*i/14 for i in range(15))], [.0075]*15, m2, E, 4))
    c = Vector((0, .030-.140, .357)); add(hull([c+Vector((x*.026, 0 if abs(x)+abs(z) else -.018, z*.034)) for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1), (0, 0))], em, E, 0, 1))
class Topeng(Gulita):
    def tangan(s, p, d, up, bentuk, sg):
        if s.jenis != 'perunggu': return super().tangan(p, d, up, bentuk, sg)
        k = s.k; s.k = kain('#33241A', .55, 300, .14); E = Tokoh.tangan(s, p, d, up, bentuk, sg); s.k = k; add = s.sementara.append; em = emas(); s.tgn[sg] = Vector(p)+Vector(d).normalized()*.09; M = 36; ku, k2 = mat('#4A3220', .5, 0, .25), mat('#2A1C13', .55, 0, .2)
        def cincin(R, m): vs = [Vector((x, r*Co(2*pi*i/M), r*S(2*pi*i/M))) for x, r in R for i in range(M)]; add(mesh(vs, [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(len(R)-1) for i in range(M)], m, E, 180))
        cincin([(-.225, .070), (-.225, .098), (-.13, .090), (-.02, .078), (-.02, .050)], ku)
        for x, r in ((-.225, .100), (-.02, .080)): add(selang([Vector((x, r*Co(2*pi*i/M), r*S(2*pi*i/M))) for i in range(M+1)], [.0085]*(M+1), em, E, 4))
        for q in (0, 1): add(selang([Vector((-.205+.165*u, (.099-.014*u)*Co(2*pi*(1.5*u*(1 if q else -1))+pi/2*0), (.099-.014*u)*S(2*pi*(1.5*u*(1 if q else -1))))) for u in (i/50 for i in range(51))], [.0065]*51, k2, E, 4))
        return E
    def __init__(s, jenis, loc=(0, 0, 0), rot=0, skala=1):
        v = V[jenis]; s.jenis = jenis; s.siap(); GL.GUL = dict(GL.GUL, kulit=v['sarung'], baju=v['luar'], lis=v['luar'], manset=v['luar']); super().__init__(loc, rot, skala); s.kpl.scale = (1.02,)*3; s.kpl.location.z = 1.665
        if jenis == 'perunggu': sx, sz = 1.14, .80; s.akar.scale = (sx, sx, sz); s.kpl.scale = (1.06/sx, 1.06/sx, 1.06/sz); s.kpl.location.z = 1.72
    def siap(s):
        v = V[s.jenis]; GL.JENIS = s.jenis; GL.MARUN, GL.HITAM, GL.EMAS = v['dalam'], v['luar'], v['emas']; GL.UNGU = v['mata']; GL.kepala_ = lambda az, el, o=0: (lambda a, e: Vector((S(a)*Co(e), -Co(a)*Co(e), S(e)))*(.36+o))(math.radians(az), math.radians(el)); GL.kepala_gul, GL.baju_, GL.sepatu_ = kepala_t, baju_t, sepatu_t; pd = s.jenis == 'perunggu'; GL.rok = rok_pendek if pd else rok_panjang; GL.sepatu_ = bot if pd else sepatu_t; GL.GUL = dict(GL.GUL, celana='#17130F') if pd else GL.GUL
    def wajah(s, **k): pass
    def pose(s, **k): s.siap(); return super().pose(**{**dict(ki=(-.44, -.10, .66), siku_ki=(-1, .25, .1), ka=(.47, -.34, .92), siku_ka=(.8, .4, -.7), bentuk_ka='buka', jempol_ka=(1, 0, .3), arah_ki=(0, 0, -16), arah_ka=(0, 0, 16), kaki_ki=(-.13, -.06, 0), kaki_ka=(.13, -.06, 0), kibar=.30, kepala_rot=(4, 0, 0)), **k})
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); stage('#4A4658', power=.5, fill=.32); t = (0, 0, 1.5); lampu_area((-2.8, -4.5, 4.2), 1.6, 330, '#FFE6CF', t); lampu_area((2.6, 2.4, 3.6), 1, 330, V[n]['mata'], t); lampu_area((-2.8, 2.2, 3.4), 1, 220, '#B9A6FF', t); lampu_area((2.8, -4, 1.6), 1.6, 60, '#BFD0FF', t)
        Topeng(n, rot=14).pose(); camera((.02, 0, 1.52), 11.6, 0, 5, 108)
        if n == 'perunggu': bpy.context.scene.camera.data.lens = 122; aim(bpy.context.scene.camera, (.02, 0, 1.36), 11.6, 0, 5)
        if 'dekat' in sys.argv: bpy.context.scene.camera.data.lens = 235; aim(bpy.context.scene.camera, (0, 0, 1.92), 11.6, 4, 2); n += '_dekat'
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(800*k), round(1000*k), int(A[3]) if len(A) > 3 else 40)
