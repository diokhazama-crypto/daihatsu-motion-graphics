"""Seri Sales, 10 detik: 5 adegan x 2 detik. python seri_sales.py <folder> <1,2,3,4,5> [lebar] [sampel]  -> raw1..5.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokoh import *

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
    import random; R = random.Random(seed); K = ('#FFD23F', '#E3170F', '#FFFFFF', '#35C26A', '#4AA8E8', '#F0609A')
    for i in range(n):
        while 1:
            p = [pusat[j]+R.uniform(-1, 1)*sebar[j] for j in range(3)]
            if not any(abs(p[0]-x) < a and abs(p[2]-z) < b for x, z, a, b in hindar): break
        m = mat(K[i % 6], .45); q = [R.uniform(0, 360) for _ in range(3)]; u = ukuran*R.uniform(.8, 1.4)
        if i % 3 == 0: o = cyl(u*.55, .012, p, m, None, 0, q, 20)
        elif i % 3 == 1: o = box((u, u*.6, .012), p, m, None, 0, q)
        else:
            P = [(u*.42*S(j*.75), (j-9)*u*.16, u*.42*Co(j*.75)) for j in range(19)]; o = selang([Vector(v) for v in P], [.016]*19, m, None, 3); o.location = p; o.rotation_euler = q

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
    ball(.17, (0, -.05, .04), m, G, 4, (1, 1, .9))

def balon(loc, col, s=1, tali=2.2):
    G = empty(loc, 0, s); m = mat(col, .12, 0, 1); ball(.42, (0, 0, 0), m, G, 5, (1, 1, 1.18)); cyl(.07, .09, (0, 0, -.57), m, G, .01, n=20, r2=.02)
    tube([(0, 0, -.56), (.06, 0, -.56-tali*.35), (-.05, 0, -.56-tali*.7), (0, 0, -.56-tali)], .012, mat('white', .6), G)

def kunci(loc, rot, s=1, parent=None):
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; e = mat('gold', .22, .75, .4)
    kotak(.66, .92, .24, .24, mat('ink', .3, 0, .8), G, (0, 0, 0), bevel=.05); kotak(.44, .22, .03, .08, mat('red', .3, 0, .8), G, (0, -.125, .18), bevel=.01); text('AYLA', .14, (0, -.142, .13), mat('white'), G, depth=.004, bevel=0)
    ball(.08, (0, -.12, -.16), mat('grey', .3, .6), G, 3, (1, .3, 1)); kotak(.17, .86, .09, .04, e, G, (0, 0, -.84), bevel=.02)
    for z in (-.78, -.94, -1.1): box((.1, .09, .09), (.12, 0, z), e, G, .015)
    c = selang([Vector((.17*Co(2*pi*i/40), 0, .58+.17*S(2*pi*i/40))) for i in range(40)], [.032]*40, mat('grey', .2, .95), G); c.data.splines[0].use_cyclic_u = True; return G

# ------------------------------------------------------------------ adegan
def f1():
    stage('yellow', power=1.9, fill=.5); cahaya(jarak=9, t=(0, 0, 1.5))
    car((.2, 2.6, 0), -38, 1.38)
    D = Tokoh('dio', (-.62, -.9, 0), 6, 1.55)
    D.pose(ka=(.50, -.42, 1.10), siku_ka=(.8, 0, -1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), kacamata=True, mulut='tawa', alis=-.2, naik=3,
           condong=(-3, 3, 0), kepala_rot=(0, 5, 8), kaki_ki=(-.15, 0, 0), kaki_ka=(.18, -.1, 0), arah_ka=(0, 0, 22), arah_ki=(0, 0, -14))
    for p, r, q in (((-1.9, .6, 3.55), .30, (72, 18, 20)), ((1.75, -.3, 3.35), .34, (75, -15, -25)), ((-2.0, -.6, 1.7), .24, (60, 30, 30)), ((1.55, -1.6, .02), .34, (0, 0, 20)), ((1.6, -1.62, .13), .34, (0, 0, -15)), ((1.52, -1.58, .24), .34, (0, 0, 40)), ((.95, 1.2, 4.3), .22, (70, 20, -30))): coin(p, r, None, q, .1)
    camera((0, 0, 2.62), 15.2, 0, 9, 60)

def f2():
    stage('teal', power=1.9, fill=.6); cahaya(jarak=9, t=(0, -1, 1.6), kuat=1.25)
    hp((0, 1.7, 2.62), (-6, 0, -9), .98)
    D = Tokoh('dio', (0, -1.9, 0), 0, 1.4)
    D.pose(ki=(-.56, -.16, 1.42), ka=(.56, -.16, 1.42), siku_ki=(-.4, 0, -1), siku_ka=(.4, 0, -1), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), mata='lebar', mulut='teriak', naik=2, alis=-.6,
           keringat=3, kepala_rot=(-4, 5, 0), kaki_ki=(-.17, 0, 0), kaki_ka=(.17, 0, 0), arah_ki=(0, 0, 14), arah_ka=(0, 0, -14))
    for t, p, w, r, s in (('Harga nett?', (-.98, -.2, 4.3), 2.2, (0, -7, 10), .82), ('Bisa kurang?', (1.02, -.5, 3.72), 2.4, (0, 6, -10), .80), ('DP 0 bisa?', (-1.45, -.7, 2.78), 2.1, (0, 6, 12), .74), ('Cuma tanya', (1.38, -1.0, 2.35), 2.2, (0, -7, -14), .68),
                          ('P', (-1.72, -1.5, 1.62), .72, (0, -9, 8), .82), ('P', (1.72, -1.6, 1.36), .72, (0, 9, -8), .9), ('P', (-1.55, -2.1, .62), .72, (0, 7, 8), .95)): chat(t, p, w, False, r, s)
    B = empty((1.28, 1.2, 5.0), 0, 1); kotak(1.02, .62, .22, .3, mat('red', .6), B, bevel=.06); text('99+', .36, (0, -.115, -.13), mat('white'), B, depth=.012, bevel=.002)
    camera((0, 0, 3.0), 16.2, 0, 8, 60)

def f3():
    stage('#F0563F', power=1.9, fill=.45); cahaya(jarak=9, t=(0, 0, 1.6))
    H = Tokoh('hendra', (.62, 1.6, 0), -14, 2.35)
    H.pose(ki=(-.44, -.50, .86), siku_ki=(-1, 0, .2), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), ka=(.29, -.12, .70), siku_ka=(1, .25, .1), alis=1.25, naik=-4, mata='buka', lirik=(-3, -5), mulut='teriak', condong=(13, -5, 0), kepala_rot=(7, -4, 6))
    D = Tokoh('dio', (-1.12, -1.7, 0), 16, .92)
    D.pose(ki=(-.10, -.30, .80), ka=(.10, -.30, .80), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), mata='lebar', lirik=(3, 5), mulut='gelombang', alis=-1, naik=1, keringat=3, kepala_rot=(-9, -4, 8), gepeng=.95, arah_ki=(0, 0, 12), arah_ka=(0, 0, -12))
    P = empty((1.36, -1.5, 0), -13, .96)
    for sg in (-1, 1): hull([(sg*.62+a, b, 0) for a in (-.04, .04) for b in (-.25, -.17)]+[(sg*.5+a, b, 1.9) for a in (-.04, .04) for b in (-.02, .06)], mat('wood', .6), P, .01)
    K = empty((0, -.17, 1.16), 0, 1, P); K.rotation_euler[0] = math.radians(-7); kotak(1.6, 1.36, .1, .08, mat('wood', .55), K, bevel=.02); kotak(1.46, 1.22, .03, .05, mat('white', .35, 0, .5), K, (0, -.05, 0), bevel=0)
    text('TARGET', .2, (0, -.07, .34), mat('ink'), K, depth=.008, bevel=.001)
    for i, h in enumerate((.62, .44, .28, .12)): box((.17, .03, h), (-.48+i*.26, -.08, -.48), mat(('#35C26A', 'yellow', 'orange', 'red')[i], .4), K, .015)
    selang([Vector(p) for p in ((-.52, -.11, .24), (-.24, -.11, .06), (.0, -.11, -.04), (.46, -.11, -.28))], [.028]*4, mat('red', .4), K); hull([(.62, y, -.38) for y in (-.13, -.09)]+[(.36, y, -.36) for y in (-.13, -.09)]+[(.48, y, -.16) for y in (-.13, -.09)], mat('red', .4), K, .01)
    camera((0, 0, 2.85), 15.8, 0, 8, 60)

def f4():
    stage('#2B2A6B', power=1.5, fill=.5); cahaya(jarak=9, t=(0, 0, 2), kuat=1.25)
    # sinar di belakang
    for i in range(16):
        a, b = 2*pi*i/16, 2*pi*(i+.5)/16; mesh([(0, 5.6, 2.5), (14*Co(a), 5.6, 2.5+14*S(a)), (14*Co(b), 5.6, 2.5+14*S(b))], [(0, 1, 2)], mat('#4340A8', .8, emit=.25))
    g = mat('gold', .28, .15, .8)
    for i, (h, x, z, r) in enumerate((('D', -1.46, 3.78, 9), ('E', -.60, 3.98, 4), ('A', .18, 4.02, 0), ('L', .98, 3.94, -5), ('!', 1.62, 3.80, -10))):
        text(h, 1.42, (x, 1.0, z), g, None, (90, r, 0), .2, bevel=.05)
    D = Tokoh('dio', (0, -.9, 0), 0, 1.42)
    D.pose(ki=(-.58, -.12, 1.42), ka=(.58, -.12, 1.42), siku_ki=(-.3, 0, -1), siku_ka=(.3, 0, -1), bentuk_ki='kepal', bentuk_ka='kepal', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), mata='senang', mulut='tawa', naik=4, angkat=.40,
           kaki_ki=(-.27, .22, .16), kaki_ka=(.24, .10, .02), arah_ki=(55, 0, -16), arah_ka=(38, 0, 16), kepala_rot=(-6, -5, 0), condong=(-3, 0, 0), gepeng=1.03)
    chat('Jadi ambil, Mas!', (.66, -1.9, .36), 2.75, True, (0, 3, -6), .74)
    konfeti(120, (0, -.2, 3.3), (2.8, 2.2, 3.2), 4, hindar=((0, 2.1, .95, 1.3), (0, 4.1, 1.9, .75), (.6, .5, 1.2, .4), (-.7, 6.1, 2.6, 1.35))); konfeti(26, (0, -.8, .02), (2.2, 1.6, .01), 8)
    camera((0, 0, 2.85), 15.8, 0, 8, 60)

def f5():
    stage('mint', power=1.9, fill=.5); cahaya(jarak=9, t=(0, 0, 1.5))
    car((.05, 2.9, 0), -34, 1.42); pita_mobil((-.25, 2.3, 2.12), 38, 1.2)
    D = Tokoh('dio', (-1.02, -.75, 0), 22, 1.28); R = Tokoh('rahmat', (1.02, -.75, 0), -22, 1.28)
    D.pose(ka=(.42, -.40, 1.02), siku_ka=(.4, 0, -1), ki=(-.44, -.10, 1.40), siku_ki=(-.6, 0, -1), bentuk_ki='jempol', jempol_ki=(.6, 0, 1), jempol_ka=(0, 0, 1), mata='senang', mulut='tawa', naik=3, kepala_rot=(0, 5, 4))
    R.pose(ki=(-.42, -.40, 1.02), siku_ki=(-.4, 0, -1), ka=(.52, -.10, 1.55), siku_ka=(.6, 0, -1), bentuk_ka='kepal', jempol_ki=(0, 0, 1), mata='senang', mulut='tawa', naik=2, kepala_rot=(0, -5, -4))
    kunci((0, -1.52, 1.56), (0, 0, 0), .78)
    for p, col, s in (((-2.05, 1.9, 3.75), 'red', 1), ((-1.5, 2.3, 4.3), 'yellow', .95), ((2.0, 1.9, 3.8), 'blue', 1), ((1.45, 2.3, 4.3), 'orange', .9)): balon(p, col, s)
    konfeti(60, (0, -.4, 3.6), (2.7, 1.6, 2.0), 3, .075, ((-1.0, 1.6, .75, 1.35), (1.0, 1.7, .75, 1.45), (0, 1.5, .5, 1), (0, 6.0, 9, 1.0))); konfeti(24, (0, -1.2, .02), (2.2, 1.4, .01), 5, .075)
    camera((0, 0, 2.75), 15.4, 0, 8, 60)

if __name__ == '__main__':
    d, w, spp = sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 1080, int(sys.argv[4]) if len(sys.argv) > 4 else 64
    os.makedirs(d, exist_ok=True)
    for i in sys.argv[2].split(','): reset(); globals()['f'+i](); render(os.path.abspath(f'{d}/raw{i}.png'), w, w*16//9, spp)
