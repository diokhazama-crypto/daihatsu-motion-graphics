"""Tiga tokoh baru untuk video "Joget Closing": Polisi, Kacab (kepala cabang), OB (office boy).
  from figuran import Polisi, Kacab, OB;  P = Polisi(loc, rot, skala);  P.pose(mulut='', ...)      # skala sama dengan Dio
Memakai kerangka Tokoh/Dio seperti spv.py: bagian di modul dio diganti sementara selama dibangun, jadi Dio tidak berubah.
python figuran.py <folder> <polisi,kacab,ob> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh, spv, hendra, iqbal; from dio import *
g1_ = lambda x, w: math.exp(-(x/w)**2)
TUA = '#C9BFB2'
G_POL = dict(tokoh.GAYA['dio'], kulit='#C98F63', baju='#C3A878', celana='#4A382A', jahit='#3A2B20', lis='#8D7448', rambut='#120E0C', nama='POLISI')
G_KCB = dict(tokoh.GAYA['dio'], kulit='#E9B892', baju='#2A3040', celana='#2A3040', jahit='#1E2330', lis='#2A3040', manset='#F6F6F3', lengan='panjang', uj=.90, rambut='#B9B7B4', nama='KACAB', kelopak='#CF9873', garis_mata='#8A4C36')
G_OB = dict(tokoh.GAYA['dio'], kulit='#B87B50', baju='#2FA59B', celana='#3C434D', jahit='#2C323A', lis='#F3C623', rambut='#120E0C', nama='OB')
lembar_ = lambda s, a0, a1, z0, z1, m, o, n=10, k=8: s.patch(lambda z: (a0, a1), z0, z1, m, o, n, k)

def telinga(s, kp, warna, besar=1):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.102*besar, kp(sg*91, -5, .005), k, H, 4, (.42, .74, 1.06)); ball(.059*besar, kp(sg*85, -4, .032), mat(warna, .7), H, 3, (.30, .55, 1.0)); ball(.032, kp(sg*90, -16, .02), k, H, 3, (.6, .8, 1))
        P = catmull([kp(sg*b, e*besar, .042*besar+h) for b, e, h in ((84, 1, -.012), (88, 9, .006), (94, 9, .012), (99, 1, .010), (99, -8, .006), (95, -17, .002), (89, -20, -.006))], 6); selang(P, [.0130*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H); tempel(oval(1.7, .75, 14), sg*3.7, -14.8, mat('#7E4632', .8), H, .002, .0005, 2)

def kerah(s, col, a0=.12):
    """kerah kemeja lipat, sama potongannya dengan spv.baju_"""
    B = s.badan; n = 48; A = [a0+(2*pi-2*a0)*i/n for i in range(n+1)]; atas = lambda a, r: Vector((r*1.02*S(a), -r*Co(a)+.004, 1.258+.012*(1-Co(a))/2)); m = kain(col); cyl(.088, .20, (0, .004, 1.18), s.k, B, 0, n=40)
    def helai(f0, f1, k=8, t=.008):
        vs = [f0(a).lerp(f1(a), j/k)+(f0(a)-Vector((0, .004, f0(a).z))).normalized()*.022*S(pi*j/k) for j in range(k+1) for a in A]; o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, B, 180); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = 0
    def bawah(a): d = min(a, 2*pi-a); g = 1 if a < pi else -1; u = cl((d-a0)/.80); return s.torso(g*(.47+(max(d, .47)-.47)*u if d < .90 else d), 1.090+.088*u**.85, .044-.022*u)
    helai(lambda a: atas(a, .114), bawah); helai(lambda a: atas(a, .110), lambda a: s.torso(a, 1.19, -.006), 4, .004)

def pinggang(s, cel, sabuk='#17110D', gesper='gold'):
    """celana di badan + sabuk (seperti spv.baju_)"""
    B = s.badan; c = kain(cel, .8, 500, .12); N = 72; f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.84, S(a)), -ry*math.copysign(abs(Co(a))**.84, Co(a)), z)); R = [(.236, .176, .622), (.240, .179, .59), (.242, .174, .54), (.232, .150, .49), (.19, .11, .455), (.10, .05, .44)]
    mesh([f(*r, 2*pi*i/N) for r in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], c, B, 180)
    if sabuk: o = mesh([f(.246, .186, .580+h*.052, 2*pi*i/N) for h in (0, 1) for i in range(N)], [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], mat(sabuk, .32, 0, .4), B, 60); o.modifiers.new('t', 'SOLIDIFY').thickness = .013; box((.082, .016, .060), (0, -.197, .576), mat(gesper, .22, .9), B, .008); box((.054, .018, .034), (0, -.199, .589), mat(sabuk, .32, 0, .4), B, .004)

def saku(s, m, sg):
    """saku dada bertutup dengan kancing"""
    lembar_(s, *sorted((sg*.40, sg*.90)), .855, .985, m, .007); lembar_(s, *sorted((sg*.37, sg*.93)), .955, .998, m, .013); ball(.0100, s.torso(sg*.65, .968, .016), mat('gold', .25, .85), s.badan, 3, (1, .5, 1))

# ---------------------------------------------------------------- polisi
BD_POL = [(.60, .246, .178), (.68, .248, .180), (.80, .262, .190), (.95, .276, .196), (1.06, .264, .180), (1.16, .196, .141), (1.215, .120, .112)]
def kp_pol(az, el, o=0):
    """rahang persegi kokoh, dagu maju, hidung tegas"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 3.0; A = (az+180) % 360-180; B = abs(A); lebar = .900+.045*g1_(z+.52, .26)-.03*ss(.35, .9, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.11)**p)**(1/p)+.055*g1_(A, 13)*g1_(el+53, 11)
    if B < 60: r += .026*g1_(B-17, 13)*g1_(el-14, 5.5)-.010*g1_(A, 5)*g1_(el-10, 6)+.135*g1_(A, 4.8)*g1_(el+10, 4.6)+.072*g1_(A, 3.6)*g1_(el-1, 9)+.056*g1_(B-7.4, 3)*g1_(el+12, 3.2)
    return Vector((x, y, z))*(.43*r+o)

def kepala_pol(s):
    telinga(s, kp_pol, '#9E6846'); H = s.kpl; lk = mat('#A06C48', .7)
    for sg in (1, -1): garis([(sg*12, -12), (sg*17, -19), (sg*18.5, -27)], .0055, lk, H, -.0012, .15)
    spv.rambut_(s, [(0, 38), (40, 34), (56, 8), (64, 0), (72, -6), (79, -6), (86, 3), (94, 3), (103, -14), (114, -27), (130, -32), (180, -34)], kp_pol, False, '#120E0C', (.55, 0, .05), .018)
    # topi pet putih, pita gelap, lidah hitam, lencana bintang polos
    T = empty((0, .012, .175), parent=H); T.rotation_euler[0] = math.radians(-7); N = 96; pt = mat('#F7F7F4', .5); hi = mat('#15171C', .22, 0, .8); em = mat('gold', .22, .9)
    def cincin(R, m, sm=50): return mesh([Vector((r*1.02*S(2*pi*i/N), -r*1.08*Co(2*pi*i/N), z+t*Co(2*pi*i/N))) for r, z, t in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], m, T, sm, 1e-5)
    cincin([(.415, -.005, 0), (.428, .0, 0), (.428, .105, 0), (.415, .11, 0)], mat('#1B1D24', .6)); cincin([(.430, .010, 0), (.434, .012, 0), (.434, .026, 0), (.430, .028, 0)], em); cincin([(.430, .078, 0), (.434, .080, 0), (.434, .094, 0), (.430, .096, 0)], em)
    cincin([(.424, .100, 0), (.455, .135, .010), (.520, .205, .030), (.535, .232, .036), (.520, .252, .036), (.40, .272, .030), (.20, .280, .015), (.0005, .282, 0)], pt, 180); cincin([(.532, .222, .034), (.542, .228, .036), (.542, .238, .036), (.532, .244, .036)], mat('#1B1D24', .5))
    V = []; n, k = 40, 8                                                       # lidah topi
    for j in range(k+1):
        for i in range(n+1): a = math.radians(-66+132*i/n); u = j/k; w = Co(a*1.32)**.8 if abs(a*1.32) < pi/2 else 0; r = .424+.165*u*w; V.append(Vector((r*1.02*S(a), -r*1.08*Co(a), .012-.085*u*w-.05*u*u*w)))
    mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], hi, T, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012
    P = [(Co(pi/2+pi*i/5)*(.056 if i % 2 == 0 else .025), S(pi/2+pi*i/5)*(.056 if i % 2 == 0 else .025)) for i in range(10)]; hull([(.072*Co(2*pi*i/24), -.520+.014*q, .172+.082*S(2*pi*i/24)) for i in range(24) for q in (0, 1)], em, T, .006); o = mesh([(x, -.531, .172+z) for x, z in P]+[(0, -.545, .172)], [(i, (i+1) % 10, 10) for i in range(10)], mat('#F4F6FA', .2, .8), T)

def baju_pol(s):
    """seragam cokelat polos: rompi pantul, pangkat, peluit, sabuk putih"""
    B = s.badan; bj = kain(G_POL['baju']); kerah(s, G_POL['baju']); s.patch(lambda z: (-.085, .085), .612, 1.12, bj, .005, 4)
    for z in (.70, .78, .86, .94, 1.02): ball(.0105, s.torso(0, z, .008), mat('gold', .25, .85), B, 3, (1, .5, 1))
    pinggang(s, G_POL['celana'], '#F2F2EE')
    rm, pk = mat('#D7F02B', .55, emit=.10), mat('#E9EDF1', .25, .35)                    # rompi hijau pantul terbuka di depan
    bk = lambda z: .26+.30*ss(.95, 1.16, z); s.patch(lambda z: (bk(z), 2*pi-bk(z)), .655, 1.150, rm, .016, 90, 24).modifiers.new('t', 'SOLIDIFY').thickness = .008
    for z in (.725, .845): s.patch(lambda q: (bk(q), 2*pi-bk(q)), z, z+.050, pk, .0185, 90, 3)
    for sg in (1, -1): lembar_(s, *sorted((sg*1.12, sg*1.32)), .66, 1.13, pk, .0190, 6, 20); selang([s.torso(sg*bk(z), z, .020) for z in (.655+.495*i/20 for i in range(21))], [.0065]*21, mat('#2B2F36', .7), B, 3)
    s.tulis('POLISI', .036, s.torso(-.74, .955, .02).x, .945, mat('#16202C', .5), .0200); 0
    for sg in (1, -1): q = Vector((sg*.170, .0, 1.176)); G = empty(q, 0, 1, B); G.rotation_euler = (0, math.radians(sg*24), 0); box((.115, .070, .014), (0, 0, .006), mat('#2A2F3A', .5), G, .004); [box((.010, .058, .006), (x, 0, .020), mat('gold', .25, .85), G, .001) for x in (-.02, .012)]
    P = [s.torso(-.98, 1.10, .026), s.torso(-.80, 1.02, .032), s.torso(-.60, .945, .032), s.torso(-.42, .915, .030)]; selang(catmull(P, 8), [.0065]*25, mat('#F4F4F0', .5), B, 4); G = empty(s.torso(-.42, .905, .040), parent=B); cyl(.022, .026, (0, .012, -.02), mat('#D5DAE2', .18, .95), G, .003, (90, 0, 0), 24); box((.040, .020, .016), (.024, 0, -.012), mat('#D5DAE2', .18, .95), G, .003)

def alis_pol(s, sg, y, miring, X=20.5):
    y -= 3.2; m = mat('#0F0C0A', .6); t = math.radians(miring*24-3); c, n = Co(t), S(t); P = [(-13.6, -2.8), (-13.4, 2.6), (0, 3.9), (12, 2.0), (14.6, -1.4), (6, -2.0), (-4, -2.8)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]; s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .020, 5))

def sepatu_gelap(s, E): spv.sepatu_(s, E)

# ---------------------------------------------------------------- kepala cabang
BD_KCB = [(.60, .262, .186), (.68, .258, .188), (.80, .256, .190), (.95, .274, .200), (1.06, .274, .188), (1.16, .204, .146), (1.215, .124, .115)]
def kp_kcb(az, el, o=0):
    """wajah lonjong berwibawa: pelipis lebar, pipi tirus, dagu panjang"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.45; A = (az+180) % 360-180; B = abs(A); lebar = .895-.075*ss(-.30, -.90, z)+.015*g1_(z-.1, .3)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/1.15)**p)**(1/p)+.045*g1_(A, 13)*g1_(el+58, 13)
    if B < 60: r += .020*g1_(B-17, 13)*g1_(el-14, 5.5)+.130*g1_(A, 4.4)*g1_(el+10.5, 4.6)+.080*g1_(A, 3.2)*g1_(el-1, 9)+.045*g1_(B-6.6, 2.7)*g1_(el+12.4, 3.0)-.010*g1_(B-(16+.2*max(0, -el-12)), 2.4)*ss(-10, -15, el)*ss(-36, -28, el)
    return Vector((x, y, z))*(.43*r+o)

def kepala_kcb(s):
    telinga(s, kp_kcb, '#C48A68'); H = s.kpl; lk = mat('#BE8462', .7); L = lambda P, r=.0060: garis(P, r, lk, H, -.0012, .15)
    for sg in (1, -1): L([(sg*11.5, -11.5), (sg*16.5, -18), (sg*18.5, -27)], .0070); L([(sg*12, -7), (sg*19, -9), (sg*27, -6.4)], .0055); L([(sg*33, 4), (sg*38, 5.5), (sg*42, 9)], .0045); L([(sg*33.5, 1), (sg*39, .3), (sg*43.5, 1.2)], .0045)
    for e, w in ((29, 16), (34, 11)): L([(-w, e+1.2), (0, e-1), (w, e+1.2)], .0050)
    T = [(0, 44), (10, 45), (20, 49), (30, 50), (40, 44), (50, 30), (57, 14), (64, 3), (71, -8), (79, -9), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)]
    spv.rambut_(s, T, kp_kcb, False, '#A3A19E', (.42, .05, .20), .050)
    f = mat('#C9A24A', .18, .95)                                                       # kacamata emas tipis berlensa bening
    for sg in (1, -1):
        P = [kp_kcb(sg*20.5+14.2*Co(t)*(1-.0*S(t)), 1.0+(11.6 if S(t) > 0 else 12.6)*math.copysign(abs(S(t))**.85, S(t)), .052) for t in (2*pi*i/48 for i in range(48))]; o = selang(P, [.0072]*48, f, H, 5); o.data.splines[0].use_cyclic_u = True
        garis([(sg*34, 4), (sg*50, 6), (sg*70, 4), (sg*88, 1)], .0070, f, H, .046, 1)
    garis([(-6.8, 3), (0, 5.2), (6.8, 3)], .0072, f, H, .050, 1)

def baju_kcb(s):
    """jas gelap dua kancing, kemeja putih, dasi emas-biru, sapu tangan, pin"""
    B = s.badan; put = kain('#FAFAF7'); js = kain(G_KCB['baju'], .62, 500, .09); lp = kain('#343B4E', .5, 500, .09); s.patch(lambda z: (-.62*ss(.78, 1.13, z)-.012, .62*ss(.78, 1.13, z)+.012), .79, 1.165, put, .006, 20, 24); kerah(s, '#FAFAF7')
    pinggang(s, G_KCB['celana'], None); v = lambda z: .02+.60*ss(.78, 1.13, z)
    # dasi
    d1, d2 = mat('#1F4FA8', .4, 0, .2), mat('#E8C46A', .4, 0, .2); y = lambda z, o: s.torso(0, z, o).y; hull([(sg*w, y(z, .014)-e, z) for w, z in ((.042, 1.172), (.026, 1.092)) for sg in (1, -1) for e in (0, .030)], d1, B, .009); V = []; W = lambda u: .024+.040*min(1, u/.80)
    for j in range(25): u = j/24; z = 1.098-.29*u; V += [Vector((x*W(u), y(z, .016)-.010*(1-x*x), z)) for x in (-1, -.5, 0, .5, 1)]
    o = mesh(V, [(5*j+i, 5*j+i+1, 5*j+i+6, 5*j+i+5) for j in range(24) for i in range(4)], d1, B, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .008
    for k in range(5): selang([Vector((x*W(.12+.16*k)*.94, y(1.098-.29*(.12+.16*k+.05*x), .016)-.010*(1-x*x)-.004, 1.098-.29*(.12+.16*k+.05*x))) for x in (-1, -.6, -.2, .2, .6, 1)], [.0050]*6, d2, B, 2)
    # badan jas: menutup baju mulai dari tepi v, ujung bawah melewati pinggul
    N, K = 96, 40; V = []
    for j in range(K+1):
        z = .50+(1.168-.50)*j/K; a0 = v(z) if z > .78 else .02+.20*ss(.70, .50, z)
        for i in range(N+1): a = a0+(2*pi-2*a0)*i/N; p = s.torso(a, max(z, .60), .020); q = ss(.62, .50, z); p.z = z; p.x *= 1+.055*q; p.y *= 1+.055*q; V.append(p)
    mesh(V, [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(K) for i in range(N)], js, B, 180).modifiers.new('t', 'SOLIDIFY').thickness = .010
    for sg in (1, -1):                                                                  # kerah jas
        L = []; n = 26
        for j in range(n+1):
            z = .775+(1.172-.775)*j/n; w = .30*ss(.775, 1.04, z)*(1-.42*ss(1.055, 1.085, z)); a = v(z); L += [s.torso(sg*(a-.012+w*i/6), z, .036+.010*S(pi*i/6)) for i in range(7)]
        mesh(L, [(7*j+i, 7*j+i+1, 7*j+i+8, 7*j+i+7) for j in range(n) for i in range(6)], lp, B, 180).modifiers.new('t', 'SOLIDIFY').thickness = .009; lembar_(s, *sorted((sg*.75, sg*1.32)), .655, .690, lp, .033)
    for z in (.735, .665): ball(.0160, s.torso(.05, z, .030), mat('#11141B', .25, .2, .6), B, 3, (1, .5, 1))
    lembar_(s, .72, 1.12, .985, 1.003, lp, .033); hull([s.torso(a, z, o) for a, z, o in ((.76, .995, .036), (1.06, .995, .036), (.80, 1.030, .036), (.90, 1.018, .036), (1.0, 1.036, .036), (.80, 1.0, .042), (1.0, 1.0, .042))], mat('#F7F7F4', .6), B, .003)
    q = s.torso(-.80, 1.045, .052); cyl(.017, .006, q, mat(('#D3122E'), .3, 0, .7), B, .002, (90, 0, 0), 28); lembar_(s, -1.36, -.90, .938, .990, mat('gold', .25, .85), .027); s.tulis('KACAB', .027, s.torso(-1.13, .96, .030).x, .954, mat('#1B1E26', .5), .0300)

def alis_kcb(s, sg, y, miring, X=20.5):
    y += .4; m = mat('#8E8B87', .7); t = math.radians(miring*24+5); c, n = Co(t), S(t); P = [(-13, -2.4), (-12, 2.0), (-2, 3.4), (7, 2.6), (14, -1.8), (6, -1.2), (-3, -1.6)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]; s.sementara.append(tempel([(sg*(x*c-z*n), z*c+x*n) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .017, 5))

# ---------------------------------------------------------------- office boy
BD_OB = [(.60, .218, .162), (.70, .212, .160), (.85, .216, .160), (1.0, .232, .170), (1.09, .230, .158), (1.16, .180, .132), (1.215, .108, .104)]
def kp_ob(az, el, o=0):
    """muda, kurus: kepala lonjong, dagu runcing, hidung pesek"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.2; A = (az+180) % 360-180; B = abs(A); lebar = .890-.17*ss(-.30, -.95, z)+.02*g1_(z+.12, .25)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.93)**p+(abs(z)/1.13)**p)**(1/p)+.050*g1_(A, 12)*g1_(el+60, 12)
    if B < 60: r += .024*g1_(B-36, 13)*g1_(el+12, 10)+.098*g1_(A, 6.2)*g1_(el+11, 4.4)+.030*g1_(A, 4)*g1_(el+2, 7)+.055*g1_(B-8.2, 3.2)*g1_(el+12.2, 3.2)
    return Vector((x, y, z))*(.43*r+o)

def kepala_ob(s):
    telinga(s, kp_ob, '#8F5A3A', 1.22); H = s.kpl; R = random.Random(7); hr = mat('#120E0C', .6)
    spv.rambut_(s, [(0, 34), (30, 35), (44, 28), (54, 14), (62, 2), (71, -12), (78, -13), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)], kp_ob, False, '#120E0C', (.6, 0, .05), .030)
    N, K = 96, 20; kn, br = kain('#F3C623', .7), kain('#2FA59B', .7)                      # topi kuning terbalik, jambul keluar di depan
    e0 = lambda az: 31-26*ss(30, 120, abs(az)); V = []
    for j in range(K+1):
        u = j/K
        for i in range(N): az = -180+360*i/N; el = e0(az)+(90-e0(az))*u; V.append(kp_ob(az, el, .062+.020*S(pi*min(1, u*1.2))))
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], kn, H, 180, 1e-5).modifiers.new('t', 'SOLIDIFY').thickness = .012
    P = [kp_ob(az, e0(az)+1.5, .070) for az in (-180+360*i/N for i in range(N))]; o = selang(P, [.024]*N, br, H, 5); o.data.splines[0].use_cyclic_u = True; ball(.026, kp_ob(0, 89, .075), br, H, 3, (1, 1, .6))
    V = [];                                                                              # lidah topi di belakang
    for j in range(7):
        for i in range(25): t = -60+120*i/24; u = j/6; b = kp_ob(180+t, e0(180)+1, .070); w = Co(math.radians(t)*1.45); V.append(b+Vector((0, .17*u*w, -.045*u*w)))
    mesh(V, [(25*j+i, 25*j+i+1, 25*j+i+26, 25*j+i+25) for j in range(6) for i in range(24)], br, H, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012
    for i in range(30):                                                                   # jambul
        az = -25+50*i/29+R.uniform(-2, 2); L = R.uniform(9, 15); lk = R.uniform(-5, 7); Q = catmull([kp_ob(az, 37, .052), kp_ob(az+lk*.4, 31, .074), kp_ob(az+lk, 35-L, .048), kp_ob(az+lk*1.5, 32-L, .026)], 5); selang(Q, [.024*(1-(k/(len(Q)-1))**2.2)+.001 for k in range(len(Q))], hr, H, 4)

def baju_ob(s):
    """seragam kebersihan toska berlis kuning, handuk kecil di bahu, celemek saku"""
    B = s.badan; bj = kain(G_OB['baju']); kn = mat('#F3C623', .6); tua = mat('#1C7A72', .7); kerah(s, '#F3C623'); s.patch(lambda z: (-.085, .085), .612, 1.12, bj, .005, 4); [selang([s.torso(a, .615+.50*i/20, .005) for i in range(21)], [.0020]*21, tua, B, 2) for a in (-.09, .09)]
    for z in (.68, .77, .86, .95, 1.04): ball(.0110, s.torso(0, z, .008), mat('#FDF6DC', .3, 0, .4), B, 3, (1, .5, 1))
    for z in (.612,): s.patch(lambda q: (0, 2*pi), z, z+.030, kn, .005, 90, 2)
    lembar_(s, .38, .95, .885, .985, bj, .009); lembar_(s, .38, .95, .968, .985, kn, .012); lembar_(s, -.74, -.22, .905, .975, mat('white', .4), .009); s.tulis('OB', .050, s.torso(-.48, .94, .012).x, .922, mat('#14213D', .5), .0115); tulis_belakang(s, 'KEBERSIHAN', .050, 1.0, mat('white', .5))
    hd = kain('#F6F3EC', .95, 160, .5); bi = mat('#E0504A', .8); Q = catmull([s.torso(-1.10, z, .024) for z in (.86, .95, 1.04, 1.12)]+[Vector((-.165, -.02, 1.205)), Vector((-.165, .05, 1.200))]+[s.torso(-2.15, z, .024) for z in (1.10, 1.0, .90)], 7); m = len(Q); V = []   # handuk di bahu
    for i, q in enumerate(Q):
        T = (Q[min(m-1, i+1)]-Q[max(0, i-1)]).normalized(); o = Vector((q.x, q.y, max(0, q.z-1.10)*3)).normalized(); o = (o-T*o.dot(T)).normalized(); b = T.cross(o); V += [q+b*.066*x+o*(.010*Co(x*2.8+i*.14)+.006) for x in (-1, -.6, -.2, .2, .6, 1)]
    o = mesh(V, [(6*i+j, 6*i+j+1, 6*i+j+7, 6*i+j+6) for i in range(m-1) for j in range(5)], hd, B, 180); o.data.materials.append(bi); o.modifiers.new('t', 'SOLIDIFY').thickness = .013
    for p in o.data.polygons: p.material_index = int(min(p.vertices)//6 in (3, 4, 7, m-6, m-5))

def boot_(s, E):
    """sepatu bot karet kuning"""
    a = s.sementara; kn = mat('#F2B81C', .22, 0, .7); lb = lambda t: (.074+.018*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.4)**(1/2.6); y0, y1 = .105, -.270; tg = lambda t: (.135-.062*ss(.34, .74, t))*max(0, 1-ss(.86, 1, t)**2*.75); V = []; n, k = 36, 24
    for j in range(k+1):
        for i in range(n+1): t = i/n; th = pi*j/k; c, q = Co(th), S(th); V.append(Vector((lb(t)*math.copysign(abs(c)**.72, c), y0+(y1-y0)*t, .030+tg(t)*q**.8)))
    a.append(mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], kn, E, 180)); R = [(lb(i/n)+.008, y0+.006+(y1-y0-.012)*i/n) for i in range(n+1)]; L = R+[(-w, y) for w, y in reversed(R)]; m = len(L)
    a.append(mesh([Vector((x, y, z)) for z in (0, .034) for x, y in L], [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)]+[tuple(range(m)), tuple(m+i for i in range(m))], mat('#6B4A1C', .6), E, 40)); a.append(selang([(0, .030, .06), (0, .026, .15), (0, .022, .235), (0, .021, .250)], [.086, .094, .104, .106], kn, E, 10)); a.append(selang([(0, .021, .236), (0, .021, .256)], [.112]*2, mat('#D99A0C', .3, 0, .5), E, 10))

def sarung_(s, E):
    """tanpa jam"""

# ---------------------------------------------------------------- kelas
class Figur(Tokoh):
    GY = None; ganti = {}; naik_k = 0; perut = 0
    @classmethod
    @contextlib.contextmanager
    def jadi(cls):
        lama = {k: getattr(dio, k) for k in cls.ganti}; g = tokoh.GAYA['dio']; [setattr(dio, k, v) for k, v in cls.ganti.items()]; tokoh.GAYA['dio'] = cls.GY
        try: yield
        finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with s.jadi(): super().__init__('dio', loc, rot, skala*s.TINGGI)
        if s.lepas_pinggul: bpy.data.objects.remove(s.pinggul)
    TINGGI = 1; lepas_pinggul = False
    def torso(s, a, z, o=0):
        with s.jadi(): p = super().torso(a, z, o)
        p.y -= s.perut*math.exp(-abs((z-.77)/.17)**2.4)*ss(.592, .70, z)*max(0, Co(a))**.9; return p
    def pose(s, **k):
        with s.jadi(): return super().pose(**{**dict(ki=(-.32, -.10, .67), siku_ki=(-1, .25, .1), ka=(.32, -.10, .67), siku_ka=(1, .25, .1), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)), **k})

class Polisi(Figur):
    GY = G_POL; TINGGI = 1.04; lepas_pinggul = True; perut = .035
    ganti = dict(bentuk_kepala=kp_pol, BADAN=BD_POL, lipatan=spv.lipatan_, baju=baju_pol, kepala_dio=kepala_pol, alis=alis_pol, sepatu=spv.sepatu_, jam=sarung_)
    def wajah(s, **k): super().wajah(**k); spv.kumis_(s)

class Kacab(Figur):
    GY = G_KCB; TINGGI = 1.075; lepas_pinggul = True; perut = .015
    ganti = dict(bentuk_kepala=kp_kcb, BADAN=BD_KCB, lipatan=lambda a, z: 0, baju=baju_kcb, kepala_dio=kepala_kcb, alis=alis_kcb, sepatu=spv.sepatu_)

class OB(Figur):
    GY = G_OB; TINGGI = .985
    ganti = dict(bentuk_kepala=kp_ob, BADAN=BD_OB, baju=baju_ob, kepala_dio=kepala_ob, sepatu=boot_, jam=sarung_)

# ---------------------------------------------------------------- alat kerja OB
def kain_pel(loc=(0, 0, 0), arah=(0, 0, 1), L=1.55, parent=None, s=1, seed=3, kibas=0):
    """tongkat pel; loc = titik kepala pel di lantai, arah = arah tongkat; kibas 0..1 = tali pel terlempar"""
    G = empty(loc, 0, s, parent); z = Vector(arah).normalized(); G.rotation_mode = 'QUATERNION'; G.rotation_quaternion = z.to_track_quat('Z', 'Y'); R = random.Random(seed); bi = mat('#2F6FD0', .3, 0, .5)
    selang([Vector((0, 0, .05)), Vector((0, 0, L))], [.021]*2, mat('#D9A15C', .45, 0, .2), G, 6); selang([Vector((0, 0, L-.16)), Vector((0, 0, L+.01))], [.026, .026], bi, G, 6); hull([(x, y, h) for x in (-.10, .10) for y in (-.035, .035) for h in (.02, .09)], bi, G, .015); w = [mat(c, .9) for c in ('#F3EEE2', '#E4DCCB', '#D9E6EE')]
    for i in range(64):
        a = 2*pi*i/64+R.uniform(-.1, .1); r0 = R.uniform(.02, .10); r1 = R.uniform(.15, .27); x0, y0 = r0*Co(a), .5*r0*S(a); h = R.uniform(-.02, .02); d = -.10+.16*kibas; P = catmull([Vector((x0, y0, .05)), Vector((x0*1.6+.4*r1*Co(a), y0+.4*r1*S(a), .05+.02*S(i)+d*.2)), Vector((r1*.85*Co(a), r1*.8*S(a), .02+h*.3+d*.6)), Vector((r1*Co(a+.15), r1*S(a+.15), .02+d))], 5); selang(P, [.0135]*len(P), w[i % 3], G, 3)
    return G

def ember(loc=(0, 0, 0), rot=0, s=1, warna='#D3222F', busa=True):
    """ember dengan air sabun"""
    G = empty(loc, rot, s); m = mat(warna, .35, 0, .5); N = 56; R = [(.17, 0), (.18, .01), (.225, .36), (.240, .365), (.240, .39), (.222, .39), (.215, .36), (.20, .27)]
    mesh([Vector((r*Co(2*pi*i/N), r*S(2*pi*i/N), z)) for r, z in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)]+[tuple(range(N))], m, G, 40); cyl(.206, .012, (0, 0, .315), mat('#8CCBE8', .08, 0, .8), G, 0, n=N); Q = random.Random(4)
    if busa:
        for i in range(34): a = Q.uniform(0, 6.28); r = .18*math.sqrt(Q.random()); ball(Q.uniform(.022, .05), (r*Co(a), r*S(a), .335+Q.uniform(0, .03)), mat('#FFFFFF', .25, 0, .4), G, 3)
    tube([(.238*Co(pi*i/20), -.03-.10*S(pi*i/20), .37-.20*S(pi*i/20)) for i in range(21)], .010, mat('#C8CDD6', .25, .9), G); return G

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); stage('#D9DCE1', power=1.35, fill=.5); B = dict(polisi=Polisi, kacab=Kacab, ob=OB)[n](rot=10); B.pose()
        if n == 'ob': ember((.55, .1, 0), 20, 1.0); kain_pel((-.55, -.05, 0), (.06, .02, 1))
        camera((0, 0, 1.20), 9, 0, 4, 112); render(os.path.abspath(f'{A[0]}/{n}.png'), round(800*k), round(1200*k), spp)
