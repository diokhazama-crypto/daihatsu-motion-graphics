"""Latar tiap adegan Seri Sales: semuanya di dalam kantor dealer. Warna latar satu keluarga dengan warna adegan supaya tokoh tetap menonjol.
Semua isi di bawah z ~4,9 (garis mata kamera) supaya area judul tetap bersih."""
from tokoh import *
import random

def ubin(col, x=(-6, 6), y=(-5, 6), s=1.0, celah=.03, z=.004, selang_=False):
    """ubin lantai; selang_ = pola papan catur"""
    vs, fs = [], []
    nx, ny = round((x[1]-x[0])/s), round((y[1]-y[0])/s)
    for i in range(nx):
        for j in range(ny):
            if selang_ and (i+j) % 2: continue
            a, b = x[0]+i*s+celah/2, y[0]+j*s+celah/2; k = len(vs); vs += [(a, b, z), (a+s-celah, b, z), (a+s-celah, b+s-celah, z), (a, b+s-celah, z)]; fs.append((k, k+1, k+2, k+3))
    return mesh(vs, fs, mat(col, .75))

def pot(loc, s=1, col='white', daun='leaf'):
    G = empty(loc, 0, s); cyl(.24, .46, (0, 0, 0), mat(col, .5), G, .03, r2=.32); m = mat(daun, .6)
    for i in range(13):
        a = 2.4*i; t = .35+.055*(i % 7); L = []
        for u in (k/6 for k in range(7)): r = (.12+.62*t)*u; L.append(Vector((r*Co(a), r*S(a), .44+(1.25-.09*(i % 7))*u-.55*t*u*u)))
        n = Vector((-S(a), Co(a), 0)); vs = []
        for k, p in enumerate(L): w = .085*S(pi*(.12+.88*k/6))**.8+.004; vs += [p-n*w, p+Vector((0, 0, -.02)), p+n*w]
        mesh(vs, [(3*k+j, 3*k+j+1, 3*k+j+4, 3*k+j+3) for k in range(6) for j in range(2)], m, G, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012
    return G

def bingkai(loc, w, h, isi, tepi='white'):
    G = empty(loc); box((w, .08, h), (0, 0, -h/2), mat(tepi, .5), G, .02); box((w-.14, .02, h-.14), (0, -.045, -h/2+.07), mat(isi, .7), G, 0); return G

def jam(loc, jam_, menit, r=.42, tepi='ink'):
    G = empty(loc); cyl(r, .1, (0, 0, 0), mat(tepi, .4), G, .02, (90, 0, 0)); cyl(r*.86, .02, (0, -.09, 0), mat('white', .5), G, 0, (90, 0, 0))
    for i in range(12): a = pi/6*i; box((.02, .01, .06), (r*.72*S(a), -.115, r*.72*Co(a)-.03), mat('ink'), G, 0)
    J = [];
    for L, w, a in ((r*.45, .045, 30*jam_+menit/2), (r*.66, .03, 6*menit)): J.append(box((w, .015, L), (0, -.125, 0), mat('ink'), G, .004, (0, a, 0)))
    ball(.035, (0, -.13, 0), mat('red'), G, 2); G['m'] = 1; return J

def bendera(a, b, turun, n, warna):
    """untaian bendera segitiga"""
    a, b = Vector(a), Vector(b); P = [a.lerp(b, i/40)-Vector((0, 0, turun*4*(i/40)*(1-i/40))) for i in range(41)]; tube(P, .014, mat('white', .6), None, False, False); O = []
    for i in range(n):
        u = (i+.5)/n; p = a.lerp(b, u)-Vector((0, 0, turun*4*u*(1-u))); E = empty(p); w = .17
        mesh([(-w, 0, 0), (w, 0, 0), (0, 0, -.42)], [(0, 1, 2)], mat(warna[i % len(warna)], .6), E).modifiers.new('t', 'SOLIDIFY').thickness = .015; O.append(E)
    return O

def dinding(col, panel, list_, y=6.6, bawah=None):
    mesh([(-12, y, 0), (12, y, 0), (12, y, 14), (-12, y, 14)], [(0, 1, 2, 3)], mat(col, .9))
    for i in range(16): box((.045, .05, 14), (-9.4+1.25*i, y-.02, 0), mat(panel, .9), None, 0)
    box((24, .14, .3), (0, y-.08, 0), mat(list_, .6), None, .02)

def jendela(loc, w, h, malam=False, langit='#BFE6F7', kota=('#8FC7E3', '#A9D6EC'), seed=2, kerai=False):
    """jendela kantor dengan pemandangan kota; loc = pusat"""
    G = empty(loc); R = random.Random(seed); box((w, .14, h), (0, 0, -h/2), mat('white', .5), G, .03); a, b = w-.22, h-.22; lg = '#16204A' if malam else langit; box((a, .04, b), (0, -.07, -b/2), mat(lg, .5, emit=0 if malam else .3), G, 0); B = []
    if malam:
        ball(.26, (a*.24, -.10, b*.27), mat('#FFF0B8', .5, emit=1), G, 4, (1, .15, 1)); ball(.22, (a*.24+.11, -.135, b*.27+.07), mat(lg, .5), G, 4, (1, .1, 1))
        B = [ball(R.uniform(.014, .028), (R.uniform(-.44, .44)*a, -.09, R.uniform(.02, .46)*b), mat('white', emit=1.5), G, 2) for _ in range(16)]
    n = max(4, round(a/.34)); m = [mat(c, .7) for c in (('#0E1533', '#1B2654') if malam else kota)]
    for i in range(n):
        x = -a/2+a*(i+.5)/n; q = b*R.uniform(.25, .58); box((a/n-.02, .02, q), (x, -.09, -b/2), m[i % 2], G, 0)
        for k in range(int(q/.17)-1):
            for e in (-.07, .07):
                if R.random() < (.45 if malam else .8): box((.05, .01, .06), (x+e, -.105, -b/2+.12+k*.17), mat('yellow', emit=1) if malam else mat('white', .5), G, 0)
    for i in range(1, round(w/.95)): box((.07, .08, b), (-w/2+w*i/round(w/.95), -.09, -b/2), mat('white', .5), G, 0)
    box((a, .08, .07), (0, -.09, b*.02), mat('white', .5), G, 0); box((w+.16, .3, .08), (0, -.1, -h/2-.08), mat('white', .5), G, .02)
    if kerai:
        for i in range(4): box((w-.1, .12, .05), (0, -.16, h/2-.10-.10*i), mat('white', .6), G, .004, (-20, 0, 0))
    return B

def meja(loc, rot=0, s=1, kayu='#E0A565', layar='#2F6FD0', kursi='ink', isi=0):
    """meja kerja: monitor, keyboard, map, gelas pensil, kursi"""
    G = empty(loc, rot, s); box((2.1, 1.0, .09), (0, 0, 1.12), mat(kayu, .5), G, .03); k = mat('white', .5)
    for x in (-.95, .95): box((.08, .85, 1.12), (x, 0, 0), k, G, .01)
    box((1.8, .05, .7), (0, .38, .38), k, G, .01); box((.62, .8, .98), (.6, 0, .06), mat('#D9DEE6', .5), G, .02)
    for z in (.14, .46, .78): box((.54, .05, .26), (.6, -.41, z), k, G, .015); box((.2, .05, .04), (.6, -.45, z+.12), mat('grey', .3, .6), G, .01)
    box((.36, .24, .03), (-.15, .12, 1.21), mat('ink', .4), G, .01); box((.07, .05, .3), (-.15, .18, 1.22), mat('ink', .4), G, .01)
    kotak_(1.05, .66, .06, mat('ink', .35, 0, .4), G, (-.15, .12, 1.42)); box((.95, .01, .55), (-.15, .083, 1.475), mat(layar, .4, emit=.55), G, 0)
    if isi == 0:
        for i, h in enumerate((.12, .2, .28, .4)): box((.11, .01, h), (-.45+.18*i, .073, 1.53), mat(('yellow', '#35C26A', 'white', 'red')[i], .4, emit=.4), G, 0)
    else:
        for i in range(4): box(((.6, .42, .52, .3)[i], .01, .05), (-.15-(.6-(.6, .42, .52, .3)[i])/2, .073, 1.90-.11*i), mat('white', .4, emit=.4), G, 0)
    box((.62, .2, .03), (-.15, -.25, 1.21), mat('white', .5), G, .01); cyl(.08, .2, (.62, .1, 1.21), mat('red', .4), G, .01)
    for i, c in enumerate(('yellow', '#35C26A', '#4AA8E8')): cyl(.014, .3, (.60+.03*i, .1, 1.25), mat(c), G, 0, (0, 12*(i-1), 0), 8)
    for i in range(4): box((.36, .28, .035), (-.82+.02*(i % 2), 0, 1.21+.038*i), mat(('#4AA8E8', 'white', 'red', 'white')[i], .6), G, .004, (0, 0, 8*(i % 3)))
    return G

def kotak_(w, h, d, m, G, loc): box((w, d, h), loc, m, G, .02)

def rak(loc, w, tingkat, s=1, kayu='white', seed=1):
    """rak arsip penuh map"""
    G = empty(loc, 0, s); R = random.Random(seed); h = .82; m = mat(kayu, .5)
    for x in (-w/2, w/2): box((.07, .55, h*tingkat+.07), (x, 0, 0), m, G, .01)
    box((w, .05, h*tingkat), (0, .25, 0), m, G, 0)
    for j in range(tingkat+1): box((w, .55, .07), (0, 0, h*j), m, G, .01)
    for j in range(tingkat):
        x = -w/2+.08
        while x < w/2-.2:
            if R.random() < .16: x += .22; continue
            q = R.uniform(.11, .16); u = R.uniform(.5, .64); c = R.choice(('red', '#1E3A8A', 'yellow', '#4AA8E8', 'white', 'ink', '#35C26A')); box((q-.015, .4, u), (x+q/2, -.03, h*j+.07), mat(c, .6), G, .01); box((q*.5, .01, u*.3), (x+q/2, -.235, h*j+.07+u*.5), mat('white', .6), G, 0); x += q
    return G

def papan_nama(loc, w=3.7):
    G = empty(loc); box((w, .12, .98), (0, 0, -.49), mat('white', .5), G, .04); box((w, .14, .1), (0, -.01, -.49), mat('red', .4), G, .02); text('DAIHATSU', .60, (0, -.07, -.17), mat('red', .35, 0, .4), G, depth=.04, bevel=.006)

# ------------------------------------------------------------------ lima ruangan; mengembalikan gerak(t)
def l1():
    """showroom, siang"""
    dinding('#FFBE2E', '#F5AE1C', '#FFF3D6', 8); ubin('#FFCB45', (-9, 9), (-5, 8), 1.0, .05)
    jendela((-2.95, 7.95, 3.0), 2.3, 3.3, langit='#FFF0C4', kota=('#F7C55A', '#FBD583')); papan_nama((.55, 7.9, 4.1), 3.5); rak((3.35, 7.6, 0), 1.7, 5, 1, 'white', 4)
    meja((1.1, 6.9, 0), 0, 1.15); pot((-3.6, 5.6, 0), 1.35, 'white', 'leaf'); pot((3.45, 4.6, 0), 1.2, 'white', 'leaf')
    return lambda t: None

def l2():
    """kantor malam hari, lembur"""
    dinding('#146F75', '#126168', '#E9F3EE'); ubin('#2C979B', (-7.2, 7.2), (-5, 6.5), .9, .04)
    B = jendela((-2.45, 6.5, 3.85), 2.3, 2.1, True); J = jam((2.35, 6.5, 4.42), 2, 10, .44)
    for z in (2.75,): box((2.1, .5, .08), (2.65, 6.3, z), mat('#C98A4E', .5), None, .02)
    for i, (h, c) in enumerate(((.55, 'red'), (.62, 'yellow'), (.5, '#4AA8E8'), (.58, 'white'), (.52, 'orange'))): box((.14, .36, h), (1.95+.16*i, 6.25, 2.83), mat(c, .6), None, .015)
    car((3.2, 6.2, 2.83), -12, .24, 'red')
    meja((-2.75, 4.9, 0), 10, 1.12, '#C98A4E', '#4AA8E8', isi=1); meja((2.75, 4.9, 0), -10, 1.12, '#C98A4E', '#35C26A')
    for x, y, r in ((-1.9, -3.2, 20), (1.6, -3.3, -35), (.9, -.6, 65), (2.1, -2.6, 15)): kertas(x, y, r)
    def g(t):
        J[1].rotation_euler[1] = math.radians(60+300*t); J[0].rotation_euler[1] = math.radians(65+25*t)      # waktu melaju
        for i, o in enumerate(B): o.scale = (.7+.5*S(3*t+i*1.9)**2,)*3
    return g

def kertas(x, y, r): box((.34, .46, .01), (x, y, .012), mat('white', .7), None, 0, (0, 0, r)); box((.22, .03, .004), (x, y, .023), mat('#C9CED6'), None, 0, (0, 0, r))

def l3():
    """kantor SPV"""
    mesh([(-12, 6.6, 0), (12, 6.6, 0), (12, 6.6, 14), (-12, 6.6, 14)], [(0, 1, 2, 3)], mat('#EE5B45', .9)); box((24, .08, 1.75), (0, 6.55, 0), mat('#C93E2C', .8), None, 0); box((24, .16, .10), (0, 6.5, 1.75), mat('#FFD9C9', .6), None, .02); box((24, .14, .3), (0, 6.5, 0), mat('#FFD9C9', .6), None, .02)
    for i in range(16): box((1.2, .05, 1.1), (-11+1.5*i, 6.5, .45), mat('#D84C38', .8), None, .02)
    ubin('#FF8A72', (-7, 7), (-5, 6.5), 1.0, 0, .004, True)
    G = empty((-2.2, 6.5, 3.65)); box((2.1, .1, 2.2), (0, 0, -1.1), mat('white', .5), G, .03); box((1.86, .04, 1.96), (0, -.05, -.98), mat('#FFE2A6', .5, emit=.35), G, 0)
    for i in range(13): box((1.9, .10, .085), (0, -.10, -.94+.152*i), mat('#FFF6EC', .6), G, .004, (-28, 0, 0))
    F = bingkai((2.62, 6.5, 4.15), 1.35, 1.0, '#FFF3D6', '#8A4A2A'); text('SALES', .21, (0, -.07, .10), mat('red'), F, depth=.006, bevel=0); text('TERBAIK', .21, (0, -.07, -.12), mat('red'), F, depth=.006, bevel=0); text('? ? ?', .2, (0, -.07, -.36), mat('ink'), F, depth=.006, bevel=0)
    J = jam((-.42, 6.5, 4.5), 4, 45, .36)
    for x, h in ((-3.3, 2.2), (-2.42, 1.6)):
        box((.84, .8, h), (x, 5.7, 0), mat('#8C93A3', .45, .2), None, .03)
        for j in range(int(h/.55)): box((.74, .05, .46), (x, 5.29, .08+.54*j), mat('#A7AEBD', .45, .2), None, .02); box((.24, .06, .05), (x, 5.25, .36+.54*j), mat('ink', .4), None, .01)
    for i in range(5): box((.55, .42, .045), (-2.42+.02*(i % 3), 5.65, 1.6+.05*i), mat('white', .7), None, .004, (0, 0, 7*(i % 3)-6))
    pot((3.05, 4.9, 0), 1.45, 'white', 'leaf')
    for x, y, r in ((-2.1, -.4, 20), (-.35, -2.4, -35), (.35, -.2, 65), (-2.0, -3.0, 50)): box((.34, .46, .01), (x, y, .012), mat('white', .7), None, 0, (0, 0, r)); box((.22, .03, .004), (x, y, .023), mat('#C9CED6'), None, 0, (0, 0, r))
    def g(t): J[1].rotation_euler[1] = math.radians(270+60*t)
    return g

def l4():
    """kantor merayakan DEAL; dinding bersinar"""
    box((24, .14, .3), (0, 5.45, 0), mat('#B9B4FF', .6), None, .02); ubin('#4B47A6', (-7, 7), (-5, 5.5), 1.0, .04)
    meja((-2.75, 3.4, 0), 14, 1.12, '#E0A565', '#4AA8E8'); rak((3.35, 5.0, 0), 1.5, 4, .98, '#E9E6FF', 7); pot((-3.2, 1.7, 0), 1.0, 'white', '#3FB58A')
    F = empty((-2.62, 5.35, 3.35)); box((1.75, .08, 1.3), (0, 0, -.65), mat('grey', .4, .5), F, .02); box((1.62, .02, 1.17), (0, -.045, -.585), mat('white', .4), F, 0); text('TARGET', .2, (0, -.06, .33), mat('ink'), F, depth=.004, bevel=0)
    Q = [box((.2, .03, h), (-.5+i*.33, -.06, -.48), mat(('red', 'orange', 'yellow', '#35C26A')[i], .4), F, .01) for i, h in enumerate((.18, .32, .5, .72))]
    O = bendera((-4.2, 4.4, 5.0), (4.2, 4.4, 5.0), .5, 15, ('yellow', 'red', 'white', '#4AA8E8', '#35C26A'))
    H = Tokoh('hendra', (1.95, 2.2, 0), -14, 1.42)
    A = dict(ki=(-.29, -.12, .70), siku_ki=(-1, .25, .1), ka=(.29, -.12, .70), siku_ka=(1, .25, .1), alis=1, naik=-3, mulut='datar', lirik=(-3, 0)); Z = dict(ki=(-.55, -.12, 1.45), ka=(.55, -.12, 1.45), siku_ki=(-.3, 0, -1), siku_ka=(.3, 0, -1), jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), mata='senang', mulut='tawa', naik=4, alis=0)
    def g(t, campur, pegas, seg, back):
        k = campur(A, dict(A, mata='lebar', mulut='o', naik=4, alis=-.3), seg(t, .42, .1)) if t < .66 else campur(A, Z, pegas((t-.66)/.45))
        h = sum(.24*4*seg(t, a, .4)*(1-seg(t, a, .4)) for a in (.76, 1.3)); k['angkat'] = h; k['gepeng'] = 1+.03*h/.24-.05*sum(S(pi*seg(t, a, .16)) for a in (.62, 1.15, 1.69)); H.pose(**k)
        for i, o in enumerate(Q): o.scale[2] = max(.01, back(seg(t, .5+.09*i, .3)))
        for i, o in enumerate(O): o.rotation_euler[0] = .28*S(3.2*t+i*.6)
    return g

def l5():
    """showroom, hari serah terima"""
    dinding('#A5DCC0', '#95D0B2', '#FFFFFF', 8); ubin('#C4EBD5', (-9, 9), (-5, 8), 1.0, .05)
    jendela((-2.95, 7.95, 3.0), 2.3, 3.3, langit='#D8F3FB', kota=('#9ACFE0', '#B5E0EC'), seed=5); papan_nama((.45, 7.9, 3.75), 3.5); rak((3.35, 7.6, 0), 1.7, 5, 1, 'white', 9)
    pot((-3.5, 5.4, 0), 1.3, 'white', 'leaf'); pot((3.5, 5.2, 0), 1.25, 'white', 'leaf')
    box((3.5, 7.4, .02), (0, .6, 0), mat('red', .8), None, 0); [box((.12, 7.4, .024), (x, .6, 0), mat('gold', .5), None, 0) for x in (-1.62, 1.62)]
    for sg in (-1, 1):
        for y in (-2.9, -.6): x = sg*2.15; cyl(.17, .05, (x, y, 0), mat('gold', .25, .8), None, .01); cyl(.04, .95, (x, y, .04), mat('gold', .25, .8), None, 0); ball(.085, (x, y, 1.02), mat('gold', .25, .8), None, 3)
        tube([(sg*2.15, -2.9, .92), (sg*2.15, -1.75, .60), (sg*2.15, -.6, .92)], .045, mat('#A3121B', .6))
    O = bendera((-4.6, 4.6, 5.0), (4.6, 4.6, 5.0), .5, 17, ('red', 'yellow', 'blue', 'white', 'orange'))
    def g(t):
        for i, o in enumerate(O): o.rotation_euler[0] = .28*S(3.2*t+i*.6)
    return g
