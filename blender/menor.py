"""Bang Menor: pelawak pria berriasan tebal, calon pembeli heboh (tokoh orisinal): ciput krem, alis tipis tinggi, mata berasap, pipi pink, lipstik hitam, syal pink.
  from menor import Menor;  M = Menor(loc, rot, skala);  M.pose(mulut='datar'|'kaget'|'senyum', ...)
python menor.py <folder> badan,wajah,kaget,senyum,studio [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh; from dio import *
from mathutils import noise
from ruang import lampu_area, dunia_
MEN = dict(kulit='#D99B73', baju='#7A2340', celana='#1D1A22', sol='#0C0E13', sepatu='#E2447F', rambut='#17130F', lengan='panjang', nama='MENOR', uj=.97, lis='#7A2340', jahit='#2A1A24', manset='#E2447F')
BADAN_ = [(.60, .232, .180), (.70, .240, .190), (.85, .256, .196), (1.0, .274, .194), (1.09, .270, .178), (1.16, .206, .146), (1.215, .124, .114)]
g1_ = lambda x, w: math.exp(-(x/w)**2)
def kepala_(az, el, o=0):
    """wajah pria: rahang lebar, dagu tegas, tulang alis, hidung besar membulat"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.6; A = (az+180) % 360-180; B = abs(A)
    r = 1/((abs(x)/(.93+.03*g1_(z+.45, .25)-.05*ss(-.65, -1, z)))**p+(abs(y)/.95)**p+(abs(z)/1.10)**p)**(1/p)+.050*g1_(A, 17)*g1_(el+55, 12)
    if B < 70: r += .026*g1_(B-37, 14)*g1_(el+13, 11)+.026*g1_(B-18, 13)*g1_(el-15, 6)+.135*g1_(A, 6.4)*g1_(el+10, 5.4)+.060*g1_(A, 4.4)*g1_(el-1, 9)+.062*g1_(B-8.2, 3.3)*g1_(el+12, 3.8)-.020*g1_(B-20, 12)*g1_(el-2, 8)
    return Vector((x, y, z))*(.43*r+o)
KR = '#EBDDB4'
def kepala_men(s):
    """ciput krem ketat + penyuara telinga"""
    H = s.kpl; m = kain(KR, .72, 260, .16); T = [(0, 34), (20, 33.5), (38, 30), (52, 21), (64, 6), (74, -14), (84, -30), (100, -42), (180, -48)]; bt = lambda az: kurva(T, abs((az+180) % 360-180)); N, K = 320, 70; vs = []
    def th(az, el, u): a = math.radians(az); return .026+.030*g1_(el-70, 40)+.05*ss(120, 180, abs(az))*g1_(el-10, 40)+.0045*S(el*.55+5*S(a*1.3+.4))*ss(.03, .25, u)+.010*g1_(u-.955, .03)
    for j in range(K+1):
        u = j/K
        for i in range(N): az = -180+360*i/N; e0 = bt(az); el = 90-(90-e0)*u; vs.append(kepala_(az, el, th(az, el, u)*max(0, 1-u**24)**.5-.004*u**30))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    hit, ab = mat('#15161B', .38, 0, .3), mat('#3A3D47', .5); P = [Vector((.505*S(t), .02, .06+.505*Co(t))) for t in (-1.62+3.24*i/40 for i in range(41))]
    for w in (-.022, .022): selang([p+Vector((0, w, 0)) for p in P], [.026]*41, hit, H, 6)
    selang([p*.985 for p in P[10:31]], [.034]*21, ab, H, 6)
    for sg in (1, -1):
        cyl(.142, .070, (sg*.415, .015, -.02), ab, H, .025, (0, sg*90, 0)); cyl(.150, .055, (sg*.475, .015, -.02), hit, H, .022, (0, sg*90, 0)); cyl(.085, .012, (sg*.528, .015, -.02), mat('#E2447F', .3, 0, .5), H, .004, (0, sg*90, 0))
    L = lambda P: garis(P, .0055, mat('#B8744F', .7), H, -.0014, .15); [L([(sg*11, -13), (sg*14, -16.5), (sg*15.8, -20.5)]) for sg in (1, -1)]; [tempel(oval(2.1, .9, 14), sg*4.2, -15.6, mat('#7A4030', .8), H, .002, .0005, 2) for sg in (1, -1)]
    ball(.0085, kepala_(24, -33, .001), mat('#2A1712', .5), H, 3)                                             # tahi lalat gambar
    a, b = [int(MEN['kulit'][i:i+2], 16) for i in (1, 3, 5)], (232, 84, 122)
    R = random.Random(9); bk = mat('#8A5B44', .8)
    for _ in range(1100):                                                                            # bayangan cukuran kumis dan dagu
        az, el = R.uniform(-50, 50), R.uniform(-66, -20)
        if (el > -27 and (abs(az) > 17 or el > -21)) or (abs(az) < 19 and -43 < el < -26.5) or (abs(az) > 17 and el > -36+.0*az): continue
        ball(.0022, kepala_(az, el, .0003), bk, H, 1)
    for sg in (1, -1):                                                                               # perona pipi dan riasan mata, berlapis supaya halus
        for i in range(12): t = (i+1)/12; tempel(oval(12.5*(1-.72*i/11), 9.0*(1-.72*i/11), 36), sg*38, -14.5, mat('#%02X%02X%02X' % tuple(round(p+(q-p)*t**1.7*.85) for p, q in zip(a, b)), .6), H, .0012+.00022*i, 0, 3)
        for i in range(12):
            t = (i+1)/12; k = 1-.42*i/11; P = [(x*k*sg, z*k) for x, z in ((-13, -3), (-9, 7), (0, 13.5), (10, 15), (18, 11.5), (16, 3), (10, -7), (0, -10.5), (-9, -8.5))]; Q = [(p.x, p.y) for p in catmull([Vector((*p, 0)) for p in P+P[:1]], 5)][:-1]; tempel(Q[::-sg], sg*20.5, 2.5, mat('#%02X%02X%02X' % tuple(round(p+(q-p)*t*.96) for p, q in zip(a, (38, 26, 34))), .5), H, .0012+.00022*i, 0, 4)
def mata_(s, sg, jenis, lirik):
    dio_mata(s, sg, jenis, lirik)
def alis_(s, sg, y, miring, X=20):
    """alis pensil tipis melengkung tinggi"""
    y -= 19; P = catmull([kepala_(sg*a, y+e, .004) for a, e in ((6.5, 14.5-miring*4), (12, 18), (20, 21.5), (28, 22), (35, 18.5), (41, 13+miring*3))], 7); n = len(P); s.sementara.append(selang(P, [.0145*min(1, .55+i/8)*max(.07, 1-(i/(n-1))**3)**.7 for i in range(n)], mat('#0F0A0B', .5), s.kpl, 5))
def baju_(s):
    """kemeja marun, celana panjang hitam, syal pink bersimpul"""
    B = s.badan; em = mat('#E9B949', .25, .85); mr = kain('#7A2340', .62, 420, .12); cyl(.104, .22, (0, .004, 1.13), s.k, B, 0, n=40)
    s.patch(lambda z: (-.13, .13), .60, 1.15, mr, .006, 4)
    for sg in (1, -1): selang([s.torso(sg*.14, .60+.54*i/24, .007) for i in range(25)], [.0042]*25, em, B, 3)
    for z in (.66, .75, .84, .93): ball(.0145, s.torso(0, z, .012), em, B, 3, (1, .5, 1))
    cel = kain(MEN['celana'], .8, 500, .12); N = 72; f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.84, S(a)), -ry*math.copysign(abs(Co(a))**.84, Co(a)), z)); R = [(.236, .184, .650), (.240, .184, .59), (.242, .176, .54), (.232, .150, .49), (.19, .11, .455), (.10, .05, .44)]; vs = [f(*q, 2*pi*i/N) for q in R for i in range(N)]
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], cel, B, 180)
    Q = [s.torso(2*pi*i/60, .655, .012) for i in range(61)]; selang(Q, [.021]*61, mat('#E2447F', .4, 0, .2), B, 6); G = cyl(.042, .018, s.torso(0, .655, .040), em, B, .004, (90, 0, 0))
    pk, pk2 = kain('#EE3F83', .60, 300, .16), kain('#D92E70', .60, 300, .16)
    def lipit(P, R, m, n=9, d=.16, seg=22):                                                                 # gulungan kain berlipit
        vs = []; L = len(P)
        for i, p in enumerate(P):
            t = (P[1]-P[-2] if (P[0]-P[-1]).length < 1e-4 and i in (0, L-1) else P[min(L-1, i+1)]-P[max(0, i-1)]).normalized(); u = Vector((0, 0, 1)); q = t.cross(u).normalized(); u = q.cross(t)
            for j in range(seg*3): b = 2*pi*j/(seg*3); r = R[i]*(1+d*S(b*n+2*pi*i/60)); vs.append(p+q*r*Co(b)+u*r*S(b)*1.05)
        M = seg*3; return mesh(vs, [(i*M+j, i*M+(j+1) % M, (i+1)*M+(j+1) % M, (i+1)*M+j) for i in range(L-1) for j in range(M)], m, B, 180)
    for z, rx, ry, r, m, t0 in ((1.165, .205, .165, .070, pk, .3), (1.235, .180, .152, .066, pk2, .8)): lipit([Vector((rx*S(a), -ry*Co(a)-.004, z-.030*Co(a+t0))) for a in (2*pi*i/60 for i in range(61))], [r]*61, m)
    c = Vector((.07, -.262, 1.105))
    for sg, rt, w in ((1, 12, 1), (-1, -16, .92)):                                                              # pita simpul
        P = [c+Vector((sg*(.02+.17*u), -.022*S(pi*u), sg*math.tan(math.radians(rt))*.15*u*sg)) for u in (i/16 for i in range(17))]; lipit(P, [w*(.030+.060*S(pi*min(1, .12+.72*(i/16)))**.8)*(1 if i < 14 else (1-(i-13)/3.4)**.5) for i in range(17)], pk, 8, .13)
    o = ball(.050, c+Vector((0, -.020, 0)), pk2, B, 4, (.95, .9, 1.15))
    for sg, l, w, x in ((1, .40, .085, .055), (-1, .30, .075, -.045)):                                           # ujung syal menjuntai
        n, K = 24, 26; vs = []
        for k in range(K+1):
            u = k/K; z = c.z-.02-l*u; f = s.torso(0, max(.62, z), 0).y
            for i in range(n+1): t = i/n*2-1; vs.append(Vector((c.x+x*u*1.3+t*w*(.35+.85*u), min(c.y+.01, f-.030)-.014*S(t*8+u*2)*(.4+u)+.004*k/K, z-.012*S(t*8+1)*u)))
        o = mesh(vs, [(k*(n+1)+i, k*(n+1)+i+1, (k+1)*(n+1)+i+1, (k+1)*(n+1)+i) for k in range(K) for i in range(n)], pk if sg > 0 else pk2, B, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .010
dio_mata = dio.mata
@contextlib.contextmanager
def jadi():
    ganti = dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lambda a, z: 0, baju=baju_, kepala_dio=kepala_men, mata=mata_, alis=alis_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']; [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = MEN
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g
class Menor(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with jadi(): super().__init__('dio', loc, rot, skala*.97)
        s.kpl.scale = (.80,)*3; s.kpl.location.z = 1.62
    def torso(s, a, z, o=0):
        with jadi(): return super().torso(a, z, o)
    def pose(s, **k):
        with jadi(): return super().pose(**{**dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.30, -.30, .98), siku_ka=(.8, .3, -.8), bentuk_ka='buka', jempol_ka=(1, 0, .4), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10), kaki_ki=(-.15, -.03, 0), kaki_ka=(.15, -.03, 0)), **k})
    def wajah(s, mata='buka', mulut='datar', alis=0, naik=0, lirik=(0, 0), **k):
        super().wajah(mata=mata, mulut='', alis=alis, naik=naik, lirik=lirik); H, a = s.kpl, s.sementara; m, dl, gg = mat('#1C1218', .30, 0, .5), mat('#3A0A14', .5), mat('#FFF9EE', .25, 0, .4); Y = -32
        if mulut == 'kaget': a.append(tempel(oval(8.2, 10.2, 36), 0, Y-2, m, H, .001, .012, 6)); a.append(tempel(oval(5.2, 7.0, 32), 0, Y-2, dl, H, .0135)); a.append(tempel(oval(3.8, 2.6, 24), 0, Y-6, mat('#D9606A', .45), H, .015, .004))
        elif mulut == 'senyum':
            n = 24; f = lambda x: .042*x*x; w = 14; X = [-w+2*w*i/n for i in range(n+1)]; h = lambda x: max(0, 1-abs(x/w)**2.2)**.7; P = lambda u, d, o=0: [(x*u, f(x)+o+1.6*h(x)*u) for x in X]+[(x*u, f(x)+o-d*h(x)) for x in X[-2:0:-1]]
            a.append(tempel(P(1.12, 12.5), 0, Y-1, m, H, .001, .010, 5)); a.append(tempel(P(.90, 9.3), 0, Y-1, dl, H, .0118)); a.append(tempel([(x*.86, f(x)+1.0*h(x)) for x in X]+[(x*.86, f(x)-3.6*h(x)) for x in X[-2:0:-1]], 0, Y-1, gg, H, .0132, .004)); a.append(tempel(oval(6, 2.1, 24), 0, Y-7.6, mat('#D9606A', .45), H, .0132, .004))
        else:
            a.append(tempel([(1.55*x, 1.12*y) for x, y in ((-10.5, -.4), (-6, 1.8), (-2.2, 3.7), (0, 2.8), (2.2, 3.7), (6, 1.8), (10.5, -.4), (5, -.2), (0, -.8), (-5, -.2))][::-1], 0, Y, m, H, .001, .013, 5)); a.append(tempel([(1.55*x, 1.12*y) for x, y in ((-9.5, -.5), (-4, -.5), (0, -1.0), (4, -.5), (9.5, -.5), (6, -3.6), (0, -5.2), (-6, -3.6))][::-1], 0, Y, m, H, .001, .017, 5)); a.append(garis([(-17, Y-.6), (-8, Y-.4), (0, Y-1.2), (8, Y-.4), (17, Y-.6)], .0045, mat('#000000', .6), H, .013, .4))
def studio():
    """studio siniar kecil: bata putih, tirai merah, papan lampu, mikrofon"""
    pt = mat('#EDEAE6', .75); mesh([(-6, 2.6, -1), (6, 2.6, -1), (6, 2.6, 7), (-6, 2.6, 7)], [(0, 1, 2, 3)], mat('#C9C4C0', .9)); R = random.Random(1)
    for j in range(24): [box((.60, .07, .215), (-3.2+.64*i+(.32 if j % 2 else 0), 2.58-R.uniform(0, .015), -.1+.245*j), pt, None, .02) for i in range(7)]
    N = 90; vs = [(.55+3.2*i/N, 2.25+.12*S(i*.85)+.03*S(i*.31), z) for z in (-.5, 6.5) for i in range(N+1)]; mesh(vs, [(i, i+1, N+2+i, N+1+i) for i in range(N)], kain('#A3122E', .8, 120, .2), None, 180)
    G = empty((.86, 1.75, 2.86), -6, .92); box((2.0, .16, 1.15), (0, 0, 0), mat('#17181D', .4, 0, .3), G, .06); hull([(x, y, z) for y in (-.09, -.13) for x, z in ((-.80, .57), (0, .16), (.80, .57), (0, .98))], mat('#D3222F', .35, 0, .4), G, .02); text('OBROL', .30, (0, -.15, .55), mat('#FFFFFF', .4, emit=.6), G, depth=.012, bevel=.002); box((1.0, .04, .20), (0, -.15, .30), mat('#FFFFFF', .4, emit=.5), G, .01); text('MOBIL', .155, (0, -.18, .345), mat('#17181D', .5), G, depth=.006, bevel=.001)
    for i in range(44): t = i/44*6.3; p = (-.92+t, .07) if t < 1.84 else (.92, .07+t-1.84) if t < 2.85 else (.92-(t-2.85), 1.08) if t < 4.69 else (-.92, 1.08-(t-4.69)) if t < 5.70 else None; p and ball(.033, (p[0], -.10, p[1]), mat('#FFC43D', emit=3.5), G, 3)
    box((5, 1.0, .10), (0, -1.05, 1.02), mat('#5A3626', .45, 0, .3), None, .03); h = mat('#16171B', .35, .3, .4); M = empty((.78, -1.05, 1.12)); cyl(.17, .035, (0, 0, 0), h, M, .01); cyl(.022, .55, (0, 0, .03), h, M, 0); tube([(0, 0, .55), (-.03, -.02, .68), (-.10, -.02, .74)], .020, h, M); g = empty((-.10, -.02, .74), parent=M); cyl(.085, .20, (0, 0, 0), h, g, .015); cyl(.088, .20, (0, 0, .20), mat('#4A4D57', .5, .8), g, .06); [cyl(.092, .016, (0, 0, z), mat('#D3222F', .3, 0, .5), g, .004) for z in (.185,)]; tube([(.13*Co(2*pi*i/24), .13*S(2*pi*i/24), .08) for i in range(24)], .010, h, g, True)
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); ex = dict(kaget=dict(mata='lebar', mulut='kaget', naik=3), senyum=dict(mata='buka', mulut='senyum')).get(n, dict(mata='buka', mulut='datar')); w, h = 800, 1000
        if n == 'studio':
            studio(); dunia_('#D9D4E8', .45); t = (0, 0, 2.2); lampu_area((-3.6, -3.2, 5.0), 1.6, 300, '#FFEBD9', t); lampu_area((4.0, -2.2, 3.4), 1.6, 110, '#FF9AC8', t); lampu_area((-2.4, 1.6, 4), 1, 120, '#7A8CFF', t); M = Menor((-.20, 0, .02), 4, 1.5); M.pose(**ex, ka=(.34, -.30, 1.10), kepala_rot=(0, -4, 0), lirik=(1, 0)); camera((.12, 0, 2.28), 10, 0, 1, 112); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((-.2, -.5, 2.4)); c.dof.aperture_fstop = 1.4; w, h = 1080, 1350
        else:
            stage('#D9C6D2', power=1.5, fill=.5); M = Menor(rot=8 if n == 'badan' else 0); M.pose(**ex); camera((0, 0, 1.10), 10, 0, 4, 135)
            if n != 'badan': bpy.context.scene.camera.data.lens = 285; aim(bpy.context.scene.camera, (0, 0, 1.76), 10, 3, 2)
        render(os.path.abspath(f'{A[0]}/menor_{n}.png'), round(w*k), round(h*k), spp)
