"""Dasbor Sigra Improvement gaya kartun, dibentuk mengikuti garis foto. X = kanan dilihat dari kursi, dunia x = -X.
python dasbor_sigra.py <keluar.png> <0|1 dengan Dio> [skala] [sampel]"""
import sys, os
if __name__ == '__main__': ARG = sys.argv[1:]; sys.argv = ['x']
from mobil_dalam import *
import mobil_dalam as MDL
XS = 1.16                                                                       # letak setir
def hal(a, b, x): u = max(0, min(1, (x-a)/(b-a))); return u*u*(3-2*u)
def lengkung(X, y): return y+.34*(abs(X)/2.05)**2.6
def loft(baris, m, G=None): n = len(baris[0]); V = [p for b in baris for p in b]; return mesh(V, [(r*n+i, r*n+i+1, r*n+n+i+1, r*n+n+i) for r in range(len(baris)-1) for i in range(n-1)], m, G, True)
def pita_(zt, zb, y, tebal, X0, X1, m, n=110, k=16, p=5):
    """pita melengkung dengan tepi membulat"""
    B = []
    for j in range(k+1):
        a = pi*j/k; v = .5-.5*Co(a); d = (1-abs(2*v-1)**p)**(1/p); B.append([(-X, lengkung(X, y)+tebal*d, lerp(zb(X), zt(X), v)) for X in (lerp(X0, X1, i/n) for i in range(n+1))])
    return loft(B, m)
def tumpul(P, r=.06, k=7):
    """poligon bersudut bulat"""
    O = []; n = len(P)
    for i in range(n):
        a, b, c = (Vector(P[q % n]) for q in (i-1, i, i+1)); u, v = (a-b), (c-b); q = min(r, u.length*.45, v.length*.45); s_, e_ = b+u.normalized()*q, b+v.normalized()*q
        for j in range(k): t = j/(k-1); O.append((1-t)**2*s_+2*t*(1-t)*b+t*t*e_)
    return O
def kubah(P, y, tebal, m, G=None, r=.06, bulat=.05, isi=0, lekuk=True):
    """pelat berbentuk poligon, tepi membulat ke arah penonton; isi = cembung muka"""
    O = tumpul(P, r); c = sum(O, Vector((0, 0)))/len(O); n = len(O); R = []
    for d, h in ((0, 0), (0, 1-min(1, bulat/tebal)), (.10, 1-.62*min(1, bulat/tebal)), (.34, 1-.22*min(1, bulat/tebal)), (.7, 1-.04*min(1, bulat/tebal)), (1, 1)): R.append([(p-(p-c).normalized()*bulat*d, h*tebal) for p in O])
    for f in (.7, .4, .12): R.append([(c+(q[0]-c)*f, tebal+isi*(1-f*f)) for q in R[5]])
    V = [(-q.x, (lengkung(q.x, y) if lekuk else y)+h, q.y) for b in R for q, h in b]; nr = len(R); return mesh(V, [(i*n+j, i*n+(j+1) % n, i*n+n+(j+1) % n, i*n+n+j) for i in range(nr-1) for j in range(n)]+[tuple((nr-1)*n+j for j in range(n))], m, G, True)
def kain(): return mat('#121316', .8)                                          # jok hitam polos, tanpa tekstur
def bingkai_kaca(ab, hi, kaca):
    """bingkai kaca depan pipih yang utuh: pilar miring + lis atas, rangka jendela pintu, spion luar"""
    O = tumpul([(-2.14, 1.60), (2.14, 1.60), (1.28, 3.93), (-1.28, 3.93)], .24, 12); n = len(O); yb = lambda z: -2.32+(z-1.60)*.50; N = []
    for i in range(n): t = (O[(i+1) % n]-O[i-1]).normalized(); N.append(Vector((t.y, -t.x)))
    def cincin(L, m): V = [(-(o.x+q.x*d*lb(o)), yb(o.y)+h, o.y+q.y*d) for d, h in L for o, q in zip(O, N)]; mesh(V, [(r*n+i, r*n+(i+1) % n, r*n+n+(i+1) % n, r*n+n+i) for r in range(len(L)-1) for i in range(n)], m, None, True)
    lb = lambda o: 1+.55*max(0, (2.9-o.y)/1.3)                                   # pilar melebar ke bawah
    cincin([(-.035, -.10), (-.035, .0), (.0, .015)], hi); cincin([(.0, .015), (.02, .035), (.10, .050), (.17, .045), (.20, .02), (.205, -.10)], ab); cincin([(.20, -.02), (.21, .02), (.25, .03), (.265, .0), (.27, -.10)], hi)
    for sg in (-1, 1):
        kubah([(sg*x, z) for x, z in ([(2.20, 1.80), (2.62, 1.80), (2.62, 2.06), (2.24, 2.52)] if sg < 0 else [(2.24, 2.52), (2.62, 2.06), (2.62, 1.80), (2.20, 1.80)])], -1.98, .10, hi, None, .05, .03, 0, False)
        P = [(2.36, -1.55, 2.00), (2.90, -1.62, 2.02), (2.94, -1.62, 2.30), (2.80, -1.62, 2.42), (2.46, -1.58, 2.40), (2.36, -1.55, 2.26)]; Q = [(x, z) for x, _, z in P]; kubah([(sg*x, z) for x, z in (Q if sg < 0 else Q[::-1])], -1.72, .12, hi, None, .08, .05, .0, False)
        c = (2.64, 2.21); kubah([(sg*(c[0]+(x-c[0])*.86), c[1]+(z-c[1])*.80) for x, z in (Q if sg < 0 else Q[::-1])], -1.595, .006, mat('#8FA0BC', .06, 1), None, .06, .004, 0, False)
def setir_sigra(G, hi, h2, pr):
    o = selang([Vector((.64*Co(a), 0, .64*S(a))) for a in (2*pi*i/96 for i in range(96))], [.070]*96, hi, G, 16); o.data.splines[0].use_cyclic_u = True
    for sg in (-1, 1):
        kubah([(sg*.20, .15), (sg*.40, .13), (sg*.62, .13), (sg*.63, -.04), (sg*.44, -.06), (sg*.24, -.17)], -.045, .11, pr, G, .05, .035, .01, False); selang([Vector((-sg*.12, .01, -.20)), Vector((-sg*.17, .01, -.40)), Vector((-sg*.24, 0, -.60))], [.062, .055, .06], hi, G, 12)
    kubah([(-.31, .17), (-.18, .235), (.18, .235), (.31, .17), (.27, -.10), (.15, -.31), (-.15, -.31), (-.27, -.10)], -.05, .19, h2, G, .10, .07, .035, False)
    E = empty((0, .165, .045), 0, 1, G); E.rotation_euler[0] = math.radians(4); o = selang([Vector((.150*Co(a), .024, .108*S(a))) for a in (2*pi*i/64 for i in range(64))], [.0135]*64, pr, E, 12); o.data.splines[0].use_cyclic_u = True; mesh([(.150*Co(a), .012, .108*S(a)) for a in (2*pi*i/64 for i in range(64))], [tuple(range(64))], h2, E)      # emblem: cincin oval + D
    import ruang; ruang.logo((0, .022, 0), .205, E, 180, None, '#E6E9EE', .25)
KV = -1.36                                                                      # kisi kiri digeser ke tengah supaya masuk bingkai tegak
def dasbor(dio_=True, x_dio=-XS):
    dunia_('#2A3C66', .7); bpy.context.scene.view_settings.exposure = .1
    hi, h2, mr, pr, ab, pf, kl = mat('#2A2D32', .62), mat('#15171B', .42, .05, .2), mat('#B8322F', .50, 0, .12), mat('#B9BEC5', .32, .75), mat('#767B83', .75), mat('#2B2D32', .95), mat('#05070A', .12, 0, .6); kr = kain()
    bidang('jalandepan', jalan_depan, 8.6, -8.6, -9, -1.9, 10.4, 1.25)
    punuk = lambda X: .17*math.exp(-(abs(X-XS)/.47)**4)+.07*math.exp(-(abs(X+.06)/.80)**4); atas = lambda X: 1.90-.10*(abs(X)/2.05)**2+punuk(X)
    # muka atas dasbor: dari kaca turun membulat ke bibir depan
    X_ = [lerp(-2.15, 2.15, i/120) for i in range(121)]; B = []
    for v, w in ((0, 0), (.35, .0), (.62, .0), (.80, .02), (.90, .10), (.96, .26), (1.0, .55), (1.0, 1.0)): B.append([(-X, lerp(-3.1, lengkung(X, -1.40), v), lerp(2.0, atas(X), hal(0, .75, v))-w*.17) for X in X_])
    loft(B, hi)
    pita_(lambda X: atas(X)-.12, lambda X: 1.50, -1.70, .16, -2.12, 2.12, h2)
    # panel merah: tebal di ujung, menipis dan turun di bawah layar tengah
    rt = lambda X: 1.79-.17*hal(-.90, -.45, X)*(1-hal(.45, .85, X)); rb = lambda X: 1.36-.24*hal(-1.75, -.55, X)+.20*hal(.55, 1.7, X); pita_(rt, rb, -1.56, .24, -2.12, 2.12, mr, p=6)
    pita_(lambda X: rb(X)+.05, lambda X: .96+.10*(abs(X)/2.05)**2, -1.72, .26, -2.12, 2.12, hi); pita_(lambda X: 1.08, lambda X: -.1, -1.95, .22, -2.12, 2.12, h2); kubah([(-1.65, 1.02), (-.85, .98), (-.85, .80), (-1.65, .84)], -1.70, .10, h2, None, .03, .02)
    # gugus tengah: kisi udara, layar, kisi udara
    kubah([(-.74, 1.95), (-.40, 2.0), (.34, 2.0), (.62, 1.95), (.47, 1.46), (.40, 1.42), (-.50, 1.42), (-.58, 1.46)], -1.45, .32, h2, None, .07, .045); kubah([(-.37, 1.90), (.27, 1.90), (.27, 1.50), (-.37, 1.50)], -1.14, .03, kl, None, .025, .012)
    p = bidang('layarsigra', layar_, .335, -.235, -1.102, 1.535, 1.865, 1.0)
    for A_ in ([(-.655, 1.875), (-.425, 1.905), (-.425, 1.505), (-.525, 1.495)], [(.325, 1.905), (.535, 1.875), (.415, 1.495), (.325, 1.505)]):
        kubah(A_, -1.14, .012, kl, None, .03, .006); O = tumpul(A_, .03); o = selang([Vector((-q.x, lengkung(q.x, -1.122), q.y)) for q in O], [.0065]*len(O), pr, None, 6); o.data.splines[0].use_cyclic_u = True
        for i in range(6):
            z = 1.545+.058*i; xs = [a.x+(b.x-a.x)*(z-a.y)/(b.y-a.y) for a, b in zip(O, O[1:]+O[:1]) if (a.y-z)*(b.y-z) < 0]
            if len(xs) > 1: a, b = min(xs)+.018, max(xs)-.018; box((b-a, .03, .015), (-(a+b)/2, -1.105, z), hi, None, .004)
    # konsol perak mengecil ke bawah
    kubah([(-.70, 1.27), (.44, 1.27), (.41, 1.02), (.27, .60), (.12, .50), (-.40, .50), (-.55, .60), (-.67, 1.02)], -1.46, .30, pr, None, .10, .06); kubah([(-.60, 1.19), (-.065, 1.19), (-.065, .86), (-.555, .86)], -1.175, .035, h2, None, .04, .015); kubah([(-.525, .79), (-.075, .79), (-.075, .62), (-.43, .62)], -1.175, .025, kl, None, .04, .012); kubah([(.0, 1.19), (.355, 1.19), (.34, 1.02), (.22, .62), (.0, .62)], -1.175, .030, kl, None, .05, .012)
    for x in (-.46, -.20): cyl(.105, .05, (-x, -1.13, 1.035), pr, None, .012, (90, 0, 0)); cyl(.092, .055, (-x, -1.125, 1.035), mat('#2E7BD6', .4, emit=.9), None, .004, (90, 0, 0)); cyl(.078, .09, (-x, -1.115, 1.035), h2, None, .018, (90, 0, 0)); box((.014, .012, .06), (-x, -1.065, 1.045), mat('#EDF0F4', .5), None, 0)
    selang([Vector((-.17, -1.12, .92)), Vector((-.165, -.98, 1.10))], [.030, .026], pr, None, 10); G = empty((-.162, -.93, 1.10)); G.rotation_euler[0] = math.radians(-18); kubah([(-.075, 0), (.075, 0), (.10, .16), (.085, .27), (-.085, .27), (-.10, .16)], -.07, .15, h2, G, .06, .06, .02, False); [text(c, .052, (-.285, -1.140, 1.11-.075*i), mat('#EDF0F4', .5, emit=.5), None, (90, 0, 180), .001, 900, bevel=0) for i, c in enumerate('PRND')]
    # kisi bulat di ujung
    for X in (KV, 1.92):
        y = lengkung(X, -1.33)+(.15 if abs(X) > 1.5 else .10); cyl(.165, .26, (-X, y-.012, 1.585), pr, None, .02, (90, 0, 0)); cyl(.135, .08, (-X, y+.004, 1.585), kl, None, .01, (90, 0, 0)); [box((2*math.sqrt(.128**2-q*q), .02, .017), (-X, y+.045, 1.577+q), hi, None, .005) for q in (-.075, -.025, .025, .075)]
    # panel jarum
    YG = lengkung(XS, -1.215); kubah([(.66, 2.10), (.92, 2.18), (1.44, 2.18), (1.70, 2.08), (1.62, 1.42), (.72, 1.42)], -1.50, .21, h2, None, .12, .06)
    for X, r in ((XS, .215), (XS-.30, .12), (XS+.30, .12)):
        cyl(r, .03, (-X, YG, 1.91), pr, None, .006, (90, 0, 0)); cyl(r-.016, .034, (-X, YG+.002, 1.91), kl, None, .004, (90, 0, 0)); n = 11 if r > .2 else 7
        for i in range(n): a = math.radians(-125+250*i/(n-1)); q = r-.045; G = empty((-X-q*S(a), YG+.024, 1.91+q*Co(a))); G.rotation_euler[1] = -a; box((.011, .006, .034 if r > .2 else .02), (0, 0, -.017), mat('#F2F5FA', .4, emit=1.4), G, 0)
        selang([Vector((-X, YG+.030, 1.91)), Vector((-X+.55*r, YG+.030, 1.91+.45*r))], [.010, .004], mat('#FF4A3D', .4, emit=1.8), None, 6)
    ST = empty((-XS, -.88, 1.64)); ST.rotation_euler = (math.radians(-22), 0, 0); setir_sigra(ST, hi, h2, pr); selang([Vector((-XS, -1.45, 1.36)), Vector((-XS, -.98, 1.60))], [.17, .13], h2, None, 16)
    bingkai_kaca(mat('#4B4F56', .8), h2, pr)
    # pilar, plafon, pelindung matahari, spion
    for sg in (-1, 1): box((.2, 6, 1.7), (sg*2.28, 1.4, .1), hi, None, .06); box((.14, 2.2, .50), (sg*2.18, .1, .72), mr, None, .06); box((.17, 2.4, .10), (sg*2.15, .1, 1.24), pr, None, .03)
    box((5.6, 5.6, .16), (0, 1.35, 4.03), pf, None, .05); box((5.6, .30, .20), (0, -1.02, 3.93), pf, None, .08)
    for sg in (-1, 1): G = empty((sg*.74, -.92, 3.93)); G.rotation_euler[0] = math.radians(24); kubah([(-.52, 0), (.52, 0), (.52, -.24), (.42, -.34), (-.42, -.34), (-.52, -.24)], -.03, .07, mat('#3A3D43', .9), G, .09, .03, 0, False)
    kubah([(-.17, 4.0), (.17, 4.0), (.14, 3.78), (-.14, 3.78)], -1.02, .12, mat('#7D828A', .6), None, .05, .04, 0, False); M = Vector((0, -1.0, 3.44)); a = (MDL.KM5-M).normalized(); b = (Vector((x_dio-.05, -.20, 2.66))-M).normalized(); G = empty(M); G.rotation_mode = 'QUATERNION'; G.rotation_quaternion = (a+b).to_track_quat('Y', 'Z'); Q = [(-.50, .13), (-.44, .185), (.44, .185), (.50, .13), (.46, -.14), (.40, -.185), (-.40, -.185), (-.46, -.14)]; kubah(Q, -.10, .10, h2, G, .05, .04, 0, False); kubah([(x*.92, z*.84) for x, z in Q], -.004, .008, mat('#FFFFFF', .02, 1), G, .05, .004, 0, False); selang([Vector((0, -1.12, 3.52)), Vector((0, -1.0, 3.85))], [.03, .035], h2, None, 8)
    # jok kain
    for x in (-XS, XS+.02):
        o = box((1.30, 1.45, .55), (x, .10, .42), kr, None, .20); [box((.26, 1.40, .30), (x+q*.55, .12, .84), kr, None, .12) for q in (-1, 1)]
        if x < 0 and dio_: jok(x, .86, 1.22, 1.05, .55, False, kr, kr)
    box((.52, 1.2, .74), (.0, .55, .30), hi, None, .14); box((6, 8, .1), (0, 0, .0), mat('#101114', .95), None, 0); selang([Vector((-.02, -.50, .55)), Vector((-.02, .02, .92))], [.05, .055], h2, None, 12)
    lampu_area((.3, 2.6, 3.7), 1.4, 150, '#FFF0DA', (.0, -1.4, 1.3)); lampu_area((-.2, -.2, 3.85), 1.2, 45, '#FFF4E4', (0, -1.6, 1.4)); lampu_area((1.6, .2, 3.6), .8, 40, '#C4D6FF', (.5, -1.4, 1.4)); lampu_area((-1.9, -.7, 3.5), .5, 26, '#FFB765', (-XS, .2, 2.6))
def kamera_lebar(): t = Vector((0, -1.3, 2.32)); v = Vector((0, 2.9, 2.85))-t; kam(tuple(t), 4.0, math.degrees(math.atan2(v.z, v.y)), 180, v.length)
def kamera5(): t = Vector((.06, -1.3, 2.08)); v = MDL.KM5-t; h = math.hypot(v.x, v.y); kam(tuple(t), 5.7, math.degrees(math.atan2(v.z, h)), 180-math.degrees(math.atan2(v.x, v.y)), v.length)
MDL.KM5 = Vector((.30, 5.2, 3.35))
def dio_nyetir():
    D = Tokoh('dio', (-XS, .10, 0), 0, K); k = dict(SET, kepala_rot=(0, 0, 8), mata='lebar', lirik=(3, 2)); q = dict(k)
    for s_, a in (('ki', 160), ('ka', 20)): r = math.radians(a); tangan_di(D, q, Vector((-XS+.66*Co(r), -.86, 1.66+.62*S(r))), s_); k[s_] = q[s_]
    pasang_pose(D, k, 1, [('kaget', .8)]); return D
if __name__ == '__main__':
    L = ARG[1] == '0'; reset(); KV = -1.80 if L else KV; dasbor(not L); sk = float(ARG[2]) if len(ARG) > 2 else 1; sp = int(ARG[3]) if len(ARG) > 3 else 64
    if L: kamera_lebar(); render(os.path.abspath(ARG[0]), round(1600*sk), round(1100*sk), sp)
    else: dio_nyetir(); kamera5(); render(os.path.abspath(ARG[0]), round(1080*sk), round(1920*sk), sp)
