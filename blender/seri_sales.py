"""Seri Sales, 10 detik: 5 adegan x 2 detik.
Frame diam : python seri_sales.py <folder> 1,2,3,4,5 [lebar] [sampel]            -> raw1..5.png
Animasi    : python seri_sales.py anim <folder> 1,2,3,4,5 [lebar] [sampel] [langkah]  -> s1/0000.png ... (bisa dilanjut)
Tiap adegan membangun objek lalu mengembalikan pose(t), t = detik lokal. Ketukan musik tiap 0,5 detik."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from latar import *

def kotak(w, h, d, r, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.03):
    """papan bersudut bulat, tegak menghadap -Y, pusat di loc"""
    n = 10; P = [(sx*(w/2-r)+r*Co(a0+i*pi/2/n), sz*(h/2-r)+r*S(a0+i*pi/2/n)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for i in range(n+1)]; N = len(P)
    o = mesh([(x, -d/2, z) for x, z in P]+[(x, d/2, z) for x, z in P], [tuple(range(N)), tuple(range(2*N-1, N-1, -1))]+[(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], m, parent)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return bev(o, bevel)

def chat(t, loc, w, hijau=False, rot=(0, 0, 0), s=1, parent=None, warna=None):
    """gelembung chat 3D"""
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; m = mat(warna or ('#35C26A' if hijau else '#FFFFFF'), .4, 0, .4)
    kotak(w, .62, .2, .26, m, G, bevel=.05); k = 1 if hijau else -1
    hull([(k*(w/2-.42), y, -.24) for y in (-.09, .09)]+[(k*(w/2-.12), y, -.2) for y in (-.09, .09)]+[(k*(w/2-.06), y, -.5) for y in (-.06, .06)], m, G, .03)
    text(t, .34, (0, -.105, -.115), mat('white' if hijau or warna else 'ink', .5), G, depth=.012, bevel=.002, w=800); return G

def hp(loc, rot=(0, 0, 0), s=1):
    G = empty(loc, 0, s); G.rotation_euler = [math.radians(a) for a in rot]
    kotak(2.5, 4.9, .3, .36, mat('#141B2E', .25, .3, 1), G, bevel=.07); kotak(2.28, 4.68, .02, .27, mat('#E9DFD2', .5, emit=.25), G, (0, -.152, 0), bevel=0)
    hull([(x, y, z) for x in (-1.14, 1.14) for y in (-.170, -.160) for z in (1.62, 2.02)], mat('#128C5E', .5), G); kotak(2.28, .56, .012, .27, mat('#128C5E', .5), G, (0, -.164, 2.06), bevel=0)
    kotak(.7, .15, .02, .07, mat('black', .2), G, (0, -.172, 2.16), bevel=0); ball(.17, (-.82, -.17, 1.84), mat('#F2BE98'), G, 3, (1, .2, 1)); text('Calon pembeli', .2, (-.55, -.175, 1.78), mat('white', emit=.2), G, depth=.003, bevel=0, align='LEFT', w=800)
    for z, w, k in ((1.2, 1.2, -1), (.72, .9, -1), (.2, 1.3, 1), (-.32, 1.4, -1), (-.8, 1.0, -1), (-1.3, 1.2, 1)):
        kotak(w, .36, .03, .14, mat('white' if k < 0 else '#CDEFC0', .5, emit=.15), G, (k*(1.03-w/2), -.172, z), bevel=.008)
        kotak(w*.62, .07, .01, .034, mat('#B9BFC9' if k < 0 else '#86BE82', .5), G, (k*(1.03-w/2)-w*.08, -.192, z), bevel=0)
    kotak(1.8, .3, .03, .14, mat('white', .5, emit=.2), G, (-.18, -.17, -2.0), bevel=.008); ball(.17, (.93, -.17, -2.0), mat('#128C5E', .4), G, 3, (1, .25, 1)); return G

def konfeti(n, pusat, sebar, seed=1, ukuran=.09, hindar=()):
    import random; L = []; R = random.Random(seed); K = ('#FFD23F', '#E3170F', '#FFFFFF', '#35C26A', '#4AA8E8', '#F0609A')
    for i in range(n):
        while 1:
            p = [pusat[j]+R.uniform(-1, 1)*sebar[j] for j in range(3)]
            if not any(abs(p[0]-x) < a and abs(p[2]-z) < b for x, z, a, b in hindar): break
        m = mat(K[i % 6], .45); q = [R.uniform(0, 360) for _ in range(3)]; u = ukuran*R.uniform(.8, 1.4)
        if i % 3 == 0: o = cyl(u*.55, .012, p, m, None, 0, q, 20)
        elif i % 3 == 1: o = box((u, u*.6, .012), p, m, None, 0, q)
        else:
            P = [(u*.42*S(j*.75), (j-9)*u*.16, u*.42*Co(j*.75)) for j in range(19)]; o = selang([Vector(v) for v in P], [.016]*19, m, None, 3); o.location = p; o.rotation_euler = q
        L.append((o, Vector(p), [math.radians(a) for a in q], [R.uniform(-1, 1) for _ in range(3)]))
    return L

def pita_mobil(loc, rot, s=1):
    """pita kado besar di atap mobil, menghadap kamera"""
    G = empty(loc, rot, s); m = mat('gold', .3, .1, .8); d = mat('#D98F0C', .4, .1, .5)
    def lembar(P, W, m):
        vs = [];
        for p, w in zip(P, W): vs += [p+Vector((0, y*w, 0)) for y in (-1, -.5, 0, .5, 1)]
        n = len(P); o = mesh(vs, [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(n-1) for j in range(4)], m, G, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .05; return o
    for sg in (1, -1):
        for k, ro in ((1, 24), (.78, 62)):
            P = []; c, q = Co(math.radians(ro)), S(math.radians(ro))
            for i in range(29):
                a = 2*pi*i/28; x = .52*k*(1-Co(a)); z = .24*k*S(a)*(1-.35*Co(a)); P.append(Vector((sg*(x*c-z*q), 0, x*q+z*c)))
            lembar(P, [.10+.17*k*S(pi*i/28) for i in range(29)], m if k == 1 else d)
        lembar([Vector((sg*(.08+.95*u), 0, -.02-.42*u*u+.10*S(u*7))) for u in (i/14 for i in range(15))], [.10+.12*i/14 for i in range(15)], m)
    ball(.17, (0, -.05, .04), m, G, 4, (1, 1, .9)); return G

def balon(loc, col, s=1, tali=2.2):
    G = empty(loc, 0, s); m = mat(col, .12, 0, 1); ball(.42, (0, 0, 0), m, G, 5, (1, 1, 1.18)); cyl(.07, .09, (0, 0, -.57), m, G, .01, n=20, r2=.02)
    tube([(0, 0, -.56), (.06, 0, -.56-tali*.35), (-.05, 0, -.56-tali*.7), (0, 0, -.56-tali)], .012, mat('white', .6), G); return G

def kunci(loc, rot, s=1, parent=None):
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; e = mat('gold', .22, .75, .4)
    kotak(.66, .92, .24, .24, mat('ink', .3, 0, .8), G, (0, 0, 0), bevel=.05); kotak(.44, .22, .03, .08, mat('red', .3, 0, .8), G, (0, -.125, .18), bevel=.01); text('AYLA', .14, (0, -.142, .13), mat('white'), G, depth=.004, bevel=0)
    ball(.08, (0, -.12, -.16), mat('grey', .3, .6), G, 3, (1, .3, 1)); kotak(.17, .86, .09, .04, e, G, (0, 0, -.84), bevel=.02)
    for z in (-.78, -.94, -1.1): box((.1, .09, .09), (.12, 0, z), e, G, .015)
    c = selang([Vector((.17*Co(2*pi*i/40), 0, .58+.17*S(2*pi*i/40))) for i in range(40)], [.032]*40, mat('grey', .2, .95), G); c.data.splines[0].use_cyclic_u = True; return G

# ------------------------------------------------------------------ gerak
cl = lambda x: max(0., min(1., x))
def seg(t, a, d): return cl((t-a)/d)
def out(x): return 1-(1-x)**3
def io(x): return x*x*(3-2*x)
def back(x): return 0 if x <= 0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def pegas(x, k=1): return 0 if x <= 0 else 1-math.exp(-6.5*x)*math.cos(9.5*x)*k      # x detik/durasi, boleh > 1
def pantul(x):
    if x >= 1: return 1
    if x < .5: return (x/.5)**2
    u = (x-.5)/.5; return 1-.16*4*u*(1-u) if u < .6 else 1-.05*4*(u-.6)/.4*(1-(u-.6)/.4)
def lerp(a, b, u): return a+(b-a)*u
def pop(o, t, a, d=.32, s=1): o.scale = (max(.001, back(seg(t, a, d)))*s,)*3
def campur(A, B, u):
    """campuran dua pose; angka dihaluskan, bentuk wajah/tangan berganti di tengah"""
    K = {}
    for k in {**A, **B}:
        a, b = A.get(k, BAKU.get(k)), B.get(k, BAKU.get(k))
        if isinstance(a, tuple) and isinstance(b, tuple): K[k] = tuple(lerp(x, y, u) for x, y in zip(a, b))
        elif isinstance(a, (int, float)) and not isinstance(a, bool) and k != 'keringat': K[k] = lerp(a, b, u)
        else: K[k] = b if u > .5 else a
    return K
import inspect
BAKU = {k: v.default for f in (Tokoh.pose, Tokoh.wajah) for k, v in inspect.signature(f).parameters.items() if v.default is not inspect._empty}
def sebar(L, t, asal, t0, jatuh=.35, d=.55):
    """konfeti meledak dari 'asal' lalu melayang turun"""
    for o, p, q, v in L:
        u = seg(t, t0, d*(1+.3*v[0])); e = out(u); w = max(0, t-t0-.35); P = Vector(asal).lerp(p, e); P.z += .9*S(pi*e)*(1-e)-jatuh*w; P.x += .10*S(3*w+6*v[1])*min(1, w*3); P.z = max(.02, P.z)
        o.location = P; o.scale = (max(.001, min(1, u*4)),)*3; o.rotation_euler = [a+b*5*(t-t0) for a, b in zip(q, v)]
SANTAI = dict(kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10))

# ------------------------------------------------------------------ adegan
def f1():
    stage('yellow', power=1.9, fill=.5); cahaya(jarak=9, t=(0, 0, 1.5))
    c = car((.2, 2.6, 0), -38, 1.38); D = Tokoh('dio', (-.62, -.9, 0), 6, 1.55)
    A = dict(SANTAI, ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), kacamata=True, mulut='senyum', alis=0, naik=0, kepala_rot=(4, 0, -10))
    B = dict(ka=(.50, -.42, 1.10), siku_ka=(.8, 0, -1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), kacamata=True, mulut='tawa', alis=-.2, naik=3,
             condong=(-3, 3, 0), kepala_rot=(0, 5, 8), kaki_ki=(-.15, 0, 0), kaki_ka=(.18, -.1, 0), arah_ka=(0, 0, 22), arah_ki=(0, 0, -14))
    U = [(coin(p, r, None, q, .1), p, w) for p, r, q, w in (((-1.9, .6, 3.55), .30, (72, 18, 20), .1), ((1.75, -.3, 3.35), .34, (75, -15, -25), .35), ((-2.0, -.6, 1.7), .24, (60, 30, 30), .6), ((-.95, 1.2, 4.45), .22, (70, 20, -30), .8))]
    T = [(coin(p, .34, None, q, .1), p[2]) for p, q in (((1.55, -1.6, .02), (0, 0, 20)), ((1.6, -1.62, .13), (0, 0, -15)), ((1.52, -1.58, .24), (0, 0, 40)))]
    cam = camera((0, 0, 2.62), 15.2, 0, 9, 60); h = math.radians(-38)
    gerak = l1()
    def pose(t):
        gerak(t)
        d = 11*(1-out(seg(t, 0, .85))); c.location = (.2-d*Co(h), 2.6-d*S(h), 0); drive(c, -d); c.rotation_euler[1] = math.radians(2.6*S(pi*seg(t, .45, .3))-1.2*S(pi*seg(t, .75, .3)))
        u = pegas((t-.80)/.55) if t > .80 else -.12*S(pi/2*seg(t, .55, .25)); k = campur(A, B, u); k['gepeng'] = 1-.05*S(pi*seg(t, .62, .28))+.035*S(pi*seg(t, .90, .25))+.012*S(2*pi*t); D.pose(**k)
        for G, p, w in U: G.location = (p[0], p[1], p[2]+3.4*(1-out(seg(t, w-.25, .7)))-.16*t+.12); G.rotation_euler[2] = 1.1*(t-1.5)+w*3*(1-seg(t, w, .9))
        for i, (G, z) in enumerate(T): G.location.z = z+9*(1-pantul(seg(t, .75+.16*i, .42)))
        aim(cam, (0, 0, 2.62), lerp(16.3, 14.9, io(t/2.2)), lerp(-5, 2, io(t/2.2)), 9)
    return pose

def f2():
    stage('teal', power=1.9, fill=.6); cahaya(jarak=9, t=(0, -1, 1.6), kuat=1.25)
    H = hp((0, 1.7, 2.62), (-6, 0, -9), .98); D = Tokoh('dio', (0, -1.9, 0), 0, 1.4)
    A = dict(SANTAI, mulut='senyum', mata='buka', lirik=(0, 0)); A2 = dict(A, mata='lebar', mulut='o', naik=2, lirik=(-3, 3), kepala_rot=(-3, 0, -16)); A3 = dict(A2, lirik=(3, 3), kepala_rot=(-3, 0, 16))
    B = dict(ki=(-.56, -.16, 1.42), ka=(.56, -.16, 1.42), siku_ki=(-.4, 0, -1), siku_ka=(.4, 0, -1), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), mata='lebar', mulut='teriak', naik=2, alis=-.6,
           keringat=3, kepala_rot=(-4, 5, 0), kaki_ki=(-.17, 0, 0), kaki_ka=(.17, 0, 0), arah_ki=(0, 0, 14), arah_ka=(0, 0, -14))
    C_ = [(chat(t, p, w, False, r, s), s, p) for t, p, w, r, s in (('Harga nett?', (-.98, -.2, 4.3), 2.2, (0, -7, 10), .82), ('Bisa kurang?', (1.02, -.5, 3.72), 2.4, (0, 6, -10), .80), ('DP 0 bisa?', (-1.45, -.7, 2.78), 2.1, (0, 6, 12), .74), ('Cuma tanya', (1.38, -1.0, 2.35), 2.2, (0, -7, -14), .68),
                          ('P', (-1.72, -1.5, 1.62), .72, (0, -9, 8), .82), ('P', (1.72, -1.6, 1.36), .72, (0, 9, -8), .9), ('P', (-1.55, -2.1, .62), .72, (0, 7, 8), .95))]
    W = (.25, .50, .75, 1.0, 1.25, 1.375, 1.5)
    N = empty((1.28, 1.2, 5.0), 0, 1); kotak(1.02, .62, .22, .3, mat('red', .6), N, bevel=.06); n = text('1', .36, (0, -.115, -.13), mat('white'), N, depth=.012, bevel=.002); cam = camera((0, 0, 3.0), 16.2, 0, 8, 60)
    gerak = l2()
    def pose(t):
        gerak(t)
        u = back(seg(t, -.1, .42)); H.location.z = 2.62-1.6*(1-u); H.scale = (.98*max(.05, u),)*3; H.rotation_euler[2] = math.radians(-9+30*(1-out(seg(t, 0, .5))))
        for (G, s, p), a in zip(C_, W): pop(G, t, a-.03, .28, s); q = max(0, t-a); G.location = (p[0], p[1], p[2]+.05*S(2.6*q)); 
        i = sum(t >= a for a in W); n.data.body = ('1', '3', '9', '24', '48', '71', '86', '99+')[i]; b = max(S(pi*seg(t, a, .16)) for a in W); N.scale = (max(.001, back(seg(t, .12, .28)))*(1+.2*b),)*3
        k = campur(A, A2, io(seg(t, .27, .16))) if t < .52 else campur(A2, A3, io(seg(t, .52, .2))) if t < .95 else campur(A3, B, pegas((t-.95)/.5))
        k['gepeng'] = 1-.05*S(pi*seg(t, .80, .24))+.03*S(pi*seg(t, 1.04, .3)); D.pose(**k)
        aim(cam, (0, 0, 3.0), lerp(17.0, 15.9, io(t/2.2)), lerp(4, -3, io(t/2.2)), 8)
    return pose

def f3():
    stage('#F0563F', power=1.9, fill=.45); cahaya(jarak=9, t=(0, 0, 1.6))
    H = Tokoh('hendra', (.62, 1.6, 0), -14, 2.35); D = Tokoh('dio', (-1.12, -1.7, 0), 16, .92)
    HA = dict(SANTAI, ki=(-.29, -.12, .70), siku_ki=(-1, .25, .1), ka=(.29, -.12, .70), siku_ka=(1, .25, .1), alis=1, naik=-3, lirik=(-3, -5), mulut='cemberut', condong=(0, 0, 0), kepala_rot=(4, 0, 0))
    HB = dict(ki=(-.44, -.50, .86), siku_ki=(-1, 0, .2), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), ka=(.29, -.12, .70), siku_ka=(1, .25, .1), alis=1.25, naik=-4, mata='buka', lirik=(-3, -5), mulut='teriak', condong=(13, -5, 0), kepala_rot=(7, -4, 6))
    HC = dict(HB, ki=(-.46, -.34, 1.16), condong=(8, -3, 0), kepala_rot=(3, -4, 6))
    DA = dict(SANTAI, mata='buka', lirik=(3, 3), mulut='datar', kepala_rot=(-4, -2, 6))
    DB = dict(ki=(-.10, -.30, .80), ka=(.10, -.30, .80), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), mata='lebar', lirik=(3, 5), mulut='gelombang', alis=-1, naik=1, keringat=3, kepala_rot=(-9, -4, 8), gepeng=.95, arah_ki=(0, 0, 12), arah_ka=(0, 0, -12))
    P = empty((1.36, -1.5, 0), -13, .96)
    for sg in (-1, 1): hull([(sg*.62+a, b, 0) for a in (-.04, .04) for b in (-.25, -.17)]+[(sg*.5+a, b, 1.9) for a in (-.04, .04) for b in (-.02, .06)], mat('wood', .6), P, .01)
    K = empty((0, -.17, 1.16), 0, 1, P); K.rotation_euler[0] = math.radians(-7); kotak(1.6, 1.36, .1, .08, mat('wood', .55), K, bevel=.02); kotak(1.46, 1.22, .03, .05, mat('white', .35, 0, .5), K, (0, -.05, 0), bevel=0)
    text('TARGET', .2, (0, -.07, .34), mat('ink'), K, depth=.008, bevel=.001)
    Q = [box((.17, .03, h), (-.48+i*.26, -.08, -.48), mat(('#35C26A', 'yellow', 'orange', 'red')[i], .4), K, .015) for i, h in enumerate((.62, .44, .28, .12))]
    J = [Vector(p) for p in ((-.52, -.11, .24), (-.24, -.11, .06), (.0, -.11, -.04), (.46, -.11, -.28))]; g = selang(J, [.028]*4, mat('red', .4), K); g.data.bevel_factor_mapping_end = 'SPLINE'
    m = empty((.48, 0, -.29), 0, 1, K); hull([(.14, y, -.09) for y in (-.13, -.09)]+[(-.12, y, -.07) for y in (-.13, -.09)]+[(0, y, .13) for y in (-.13, -.09)], mat('red', .4), m, .01)
    cam = camera((0, 0, 2.85), 15.8, 0, 8, 60)
    gerak = l3()
    def pose(t):
        gerak(t)
        if t < .25: k = campur(HA, HB, -.10*S(pi/2*seg(t, .05, .2)))
        elif t < .95: k = campur(HA, HB, pegas((t-.25)/.5))
        elif t < 1.25: k = campur(HB, HC, io(seg(t, .95, .28)))
        else: k = campur(HC, HB, pegas((t-1.25)/.45))
        b = int(t/.1); k['mulut'] = 'cemberut' if t < .25 else ('teriak', 'o', 'teriak', 'teriak', 'datar')[b % 5]; H.pose(**k)
        u = pegas((t-.30)/.45); k = campur(DA, DB, u); k['gepeng'] = lerp(1, .95, cl(u))-.05*S(pi*seg(t, .28, .2))-.05*S(pi*seg(t, 1.27, .28)); D.pose(**k)
        P.scale = (.96*max(.001, back(seg(t, -.05, .35))),)*3
        for i, o in enumerate(Q): o.scale[2] = max(.01, back(seg(t, .50+.125*i, .25)))
        e = io(seg(t, 1.0, .5)); g.data.bevel_factor_end = max(.001, e); L = [(b-a).length for a, b in zip(J, J[1:])]; r = e*sum(L); i = 0
        while i < 2 and r > L[i]: r -= L[i]; i += 1
        p = J[i].lerp(J[i+1], min(1, r/L[i])); m.location = (p.x+.02*e, 0, p.z-.01*e); m.scale = (max(.001, min(1, e*5)),)*3; g.scale = (1 if e > 0 else .001,)*3
        aim(cam, (0, 0, 2.85), lerp(16.6, 15.4, io(t/2.2)), lerp(-4, 3, io(t/2.2)), 8)
    return pose

def f4():
    stage('#2B2A6B', power=1.5, fill=.5); cahaya(jarak=9, t=(0, 0, 2), kuat=1.25)
    R = empty((0, 5.6, 2.5))
    for i in range(16):
        a, b = 2*pi*i/16, 2*pi*(i+.5)/16; mesh([(0, 0, 0), (14*Co(a), 0, 14*S(a)), (14*Co(b), 0, 14*S(b))], [(0, 1, 2)], mat('#4340A8', .8, emit=.25), R)
    g = mat('gold', .28, .15, .8)
    X = [(text(h, 1.42, (x, 1.0, z), g, None, (90, r, 0), .2, bevel=.05), z, r) for h, x, z, r in (('D', -1.46, 3.78, 9), ('E', -.60, 3.98, 4), ('A', .18, 4.02, 0), ('L', .98, 3.94, -5), ('!', 1.62, 3.80, -10))]
    D = Tokoh('dio', (0, -.9, 0), 0, 1.42)
    A = dict(SANTAI, mata='lebar', mulut='o', naik=3, lirik=(1, -4), kepala_rot=(6, 0, 6))
    J = dict(SANTAI, ki=(-.40, .10, .72), ka=(.40, .10, .72), siku_ki=(-1, .6, 0), siku_ka=(1, .6, 0), mata='senang', mulut='tawa', naik=2, pinggul=(0, .02, -.14), condong=(14, 0, 0), kepala_rot=(-6, 0, 0), kaki_ki=(-.17, 0, 0), kaki_ka=(.17, 0, 0))
    B = dict(ki=(-.58, -.12, 1.42), ka=(.58, -.12, 1.42), siku_ki=(-.3, 0, -1), siku_ka=(.3, 0, -1), jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), mata='senang', mulut='tawa', naik=4,
           kaki_ki=(-.27, .22, .16), kaki_ka=(.24, .10, .02), arah_ki=(55, 0, -16), arah_ka=(38, 0, 16), kepala_rot=(-6, -5, 0), condong=(-3, 0, 0))
    B2 = dict(B, kaki_ka=(.27, .22, .16), kaki_ki=(-.24, .10, .02), arah_ka=(55, 0, 16), arah_ki=(38, 0, -16), kepala_rot=(-6, 5, 0))
    L_ = dict(J, ki=B['ki'], ka=B['ka'], siku_ki=B['siku_ki'], siku_ka=B['siku_ka'], jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), condong=(4, 0, 0))
    G = chat('Jadi ambil, Mas!', (1.0, -2.0, .22), 2.75, True, (0, 3, -6), .74)
    K1 = konfeti(120, (0, -.2, 3.3), (2.8, 2.2, 3.2), 4, hindar=((0, 2.1, .95, 1.3), (0, 4.1, 1.9, .75), (.6, .5, 1.2, .4), (-.7, 6.1, 2.6, 1.35), (1.65, 2.1, .6, .65))); K2 = konfeti(26, (0, -.8, .02), (2.2, 1.6, .01), 8); cam = camera((0, 0, 2.85), 15.8, 0, 8, 60)
    gerak = l4()
    def pose(t):
        gerak(t, campur, pegas, seg, back)
        pop(G, t, .02, .3, .74); R.rotation_euler[1] = .22*t
        for i, (o, z, r) in enumerate(X):
            a = .36+.055*i; u = seg(t, a, .42); o.location.z = z+4.5*(1-pantul(u)); q = S(pi*seg(t, a+.20, .14)); b = S(pi*seg(t, 1.0+.05*i, .24))+S(pi*seg(t, 1.5+.05*i, .24)); o.scale = (1+.10*q+.08*b, 1-.14*q+.08*b, 1); o.location.z += .10*b
        lompat = lambda a, d, h: h*4*seg(t, a, d)*(1-seg(t, a, d))
        if t < .24: k = campur(A, dict(A, naik=5), seg(t, 0, .1))
        elif t < .46: k = campur(A, J, io(seg(t, .24, .18)))
        elif t < .98: k = campur(J, B, back(seg(t, .46, .26))); k = campur(k, L_, io(seg(t, .90, .08))) if t > .90 else k
        elif t < 1.12: k = campur(L_, L_, 0)
        elif t < 1.62: k = campur(L_, B2, back(seg(t, 1.12, .2))); k = campur(k, L_, io(seg(t, 1.54, .08))) if t > 1.54 else k
        else: k = campur(L_, dict(SANTAI, **{x: B[x] for x in ('ki', 'ka', 'siku_ki', 'siku_ka', 'jempol_ki', 'jempol_ka', 'mata', 'mulut', 'naik')}), pegas((t-1.62)/.4))
        k['angkat'] = lompat(.46, .50, .62)+lompat(1.12, .48, .52); k['gepeng'] = 1-.09*S(pi*seg(t, .28, .20))+.05*S(pi*seg(t, .46, .3))-.08*S(pi*seg(t, .95, .19))+.04*S(pi*seg(t, 1.13, .3))-.07*S(pi*seg(t, 1.59, .2)); D.pose(**k)
        sebar(K1, t, (0, -.2, 2.4), .50); sebar(K2, t, (0, -.8, 1.4), .50, .9, .8)
        aim(cam, (0, 0, 2.85), 16.4-1.1*out(seg(t, .46, .5))+.3*seg(t, 1, 1.2), lerp(3, -3, io(t/2.2)), 8)
    return pose

def f5():
    stage('mint', power=1.9, fill=.5); cahaya(jarak=9, t=(0, 0, 1.5))
    car((.05, 2.9, 0), -34, 1.42); Z = pita_mobil((-.25, 2.3, 2.12), 38, 1.2)
    D = Tokoh('dio', (-1.02, -.75, 0), 22, 1.28); R = Tokoh('rahmat', (1.02, -.75, 0), -22, 1.28)
    DA = dict(SANTAI, ka=(.30, -.34, .86), siku_ka=(.8, .3, -1), mata='buka', mulut='tawa', lirik=(3, 0), kepala_rot=(0, 0, 8))
    DB = dict(ka=(.42, -.40, 1.02), siku_ka=(.4, 0, -1), ki=(-.44, -.10, 1.40), siku_ki=(-.6, 0, -1), bentuk_ki='jempol', jempol_ki=(.6, 0, 1), jempol_ka=(0, 0, 1), mata='senang', mulut='tawa', naik=3, kepala_rot=(0, 5, 4))
    RA = dict(SANTAI, mata='lebar', mulut='o', lirik=(-3, -2), naik=2, kepala_rot=(4, 0, -8))
    RB = dict(ki=(-.42, -.40, 1.02), siku_ki=(-.4, 0, -1), ka=(.52, -.10, 1.55), siku_ka=(.6, 0, -1), jempol_ki=(0, 0, 1), mata='senang', mulut='tawa', naik=2, kepala_rot=(0, -5, -4))
    RM = dict(RB, ka=(.42, -.08, .66), siku_ka=(1, .4, -.3), mata='lebar')
    Y = kunci((0, -1.52, 1.56), (0, 0, 0), .78)
    N = [(balon(p, col, s), p, i) for i, (p, col, s) in enumerate((((-2.05, 1.9, 3.75), 'red', 1), ((-1.5, 2.3, 4.3), 'yellow', .95), ((2.0, 1.9, 3.8), 'blue', 1), ((1.45, 2.3, 4.3), 'orange', .9)))]
    K1 = konfeti(60, (0, -.4, 3.6), (2.7, 1.6, 2.0), 3, .075, ((-1.0, 1.6, .75, 1.35), (1.0, 1.7, .75, 1.45), (0, 1.5, .5, 1), (0, 6.0, 9, 1.0))); K2 = konfeti(24, (0, -1.2, .02), (2.2, 1.4, .01), 5, .075); cam = camera((0, 0, 2.75), 15.4, 0, 8, 60)
    gerak = l5()
    def pose(t):
        gerak(t)
        s = 1.2*max(.001, pegas((t-.10)/.5)); Z.scale = (s, s, s)
        for G, p, i in N: u = out(seg(t, .05+.07*i, .9)); G.location = (p[0]+.05*S(2*t+i*1.7), p[1], p[2]-4.2*(1-u)+.06*S(2.3*t+i)); G.rotation_euler[1] = .05*S(2*t+i)
        u = pegas((t-.18)/.45); v = pegas((t-.45)/.45); w = pegas((t-.98)/.45)
        hop = lambda a: 4*seg(t, a, .36)*(1-seg(t, a, .36))
        k = campur(DA, DB, u); k['angkat'] = .10*hop(1.0); k['gepeng'] = 1-.04*S(pi*seg(t, .86, .16))+.02*hop(1.0)-.04*S(pi*seg(t, 1.35, .18)); D.pose(**k)
        k = campur(RA, RM, v) if t < .98 else campur(RM, RB, w); k['angkat'] = .12*hop(1.0); k['gepeng'] = 1-.04*S(pi*seg(t, .86, .16))+.02*hop(1.0)-.04*S(pi*seg(t, 1.35, .18)); R.pose(**k)
        Y.location = (lerp(-.42, 0, u), -1.52, lerp(1.30, 1.56, u)+.14*hop(1.0)); Y.rotation_euler = (0, .22*(1-u)+.10*S(pi*seg(t, .5, .3)), 0); a = 1+.10*S(pi*seg(t, .5, .25)); Y.scale = (.78*a,)*3
        sebar(K1, t, (0, .5, 2.6), .98, .3); sebar(K2, t, (0, -1.2, 1.6), .98, .9, .7)
        aim(cam, (0, 0, 2.75), lerp(16.3, 15.2, out(t/2.2)), lerp(-4, 2, io(t/2.2)), 8)
    return pose

DIAM = {'1': 1.6, '2': 1.85, '3': 1.8, '4': 1.36, '5': 1.6}
FPS = 60; PANJANG = 132          # 2 detik + 0,2 detik untuk transisi
def jalan(A, G):
    anim = A[0] == 'anim'; A = A[1:] if anim else A
    d, w, spp = A[0], int(A[2]) if len(A) > 2 else 1080, int(A[3]) if len(A) > 3 else 64; os.makedirs(d, exist_ok=True)
    for i in A[1].split(','):
        reset(); pose = G['f'+i]()
        if not anim: pose(DIAM[i]); render(os.path.abspath(f'{d}/raw{i}.png'), w, w*16//9, spp); continue
        s = bpy.context.scene; s.render.use_persistent_data = True; s.cycles.max_bounces = 4; c = s.cycles; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = False; c.adaptive_threshold = .1; c.denoising_quality = 'FAST'; c.denoising_prefilter = 'FAST'; c.seed = 1; e = os.path.abspath(f'{d}/s{i}'); os.makedirs(e, exist_ok=True)
        for f in range(0, PANJANG, int(A[4]) if len(A) > 4 else 1):
            fn = f'{e}/{f:04d}.png'
            if os.path.exists(fn): continue
            pose(f/FPS); render(fn+'.tmp.png', w, w*16//9, spp); os.replace(fn+'.tmp.png', fn)
if __name__ == '__main__': jalan(sys.argv[1:], globals())
