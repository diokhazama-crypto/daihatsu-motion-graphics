"""Animasi 30 detik. python anim.py <folder> <adegan,adegan> [lebar] [spp] [langkah] [mulai/total]
Tiap adegan membangun objek lalu mengembalikan pose(t), t = detik lokal."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
FPS = 30
DUR = [3, 3.5, 3.5, 3, 3.5, 3.5, 4, 3, 3]      # total 30 detik
cl = lambda x: max(0., min(1., x))
def seg(t, a, d): return cl((t-a)/d)
def out(x): return 1-(1-x)**3
def io(x): return x*x*(3-2*x)
def back(x): return 0 if x <= 0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def bounce(x):
    if x >= 1: return 1
    if x < .5: return (x/.5)**2
    u = (x-.5)/.5; return 1-.16*4*u*(1-u) if u < .6 else 1-.05*4*(u-.6)/.4*(1-(u-.6)/.4)
def lerp(a, b, u): return a+(b-a)*u
def pop(o, t, a, d=.4, s=1): o.scale = (max(.001, back(seg(t, a, d)))*s,)*3
rib = lambda v: f'{v:,.0f}'.replace(',', '.')
Z = (0, 0, 0)

def f1():
    stage('yellow'); P = pump((.2, 2.0, 0), -8, 1.95, price='Rp0')
    price = next(o for o in P.children if o.type == 'FONT' and o.data.body == 'Rp0')
    c = car((0, -1.6, 0), -28, 1.12)
    h = tube([(1.6, 1.4, 3.3), (2.9, .6, 2.1), (3.0, -1.4, .3), (1.7, -4.1, .16), (-1.3, -4.3, .16), (-3.0, -2.2, .16), (-2.7, .2, .9), (-1.3, -.2, 2.5), (.2, -1.0, 2.62), (1.35, -1.9, 2.15)], .12, mat('ink', .45))
    n = nozzle((1.5, -2.0, 1.98), (0, 25, -30), 1.3); cam = camera((.1, -.6, 2.95), 25, 14, 17, 60)
    def pose(t):
        h.data.bevel_factor_end = lerp(.22, 1, io(seg(t, .1, 1.5))); pop(n, t, 1.5, .35, 1.3)
        price.data.body = 'Rp'+rib(round(10000+6500*io(seg(t, 0, 2.6)), -1))
        P.scale = (1.95, 1.95, 1.95*(1+.018*math.sin(t*2*math.pi*2)*(1-seg(t, 2, 1))))
        u = seg(t, 1.5, .45); c.location.y = -1.6-.25*math.sin(math.pi*u); c.scale = (1.12, 1.12, 1.12*(1-.07*math.sin(math.pi*u)))
        aim(cam, (.1, -.6, 2.95), lerp(27, 24.6, out(t/3)), lerp(4, 15, io(t/3)), 17)
    return pose

def f2():
    stage('teal'); road([(-14, -1.2, 0), (-5, -1.0, 0), (0, -1.0, 0), (5, -1.2, 0), (14, -2.2, 0)], 2.9)
    box((5.2, 1.5, 1.35), (0, 2.1, 0), mat('ink', .4), None, .12)
    rb = text('RIBU', 1.3, (.35, 2.0, 1.36), mat('white', .4), depth=.3, bevel=.03); rp = text('Rp', 1.25, (-2.15, 2.1, 1.36), mat('white', .4), depth=.3, bevel=.03)
    b = text('18', 3.9, (.35, 2.1, 2.42), mat('yellow', .35, 0, .6, .22), depth=.42, bevel=.05); c = car((.1, -1.05, .06), -2, 1); cs = []
    for x, y, n in ((2.75, 1.5, 5), (3.3, .75, 3), (-3.1, .7, 2)):
        for k in range(n): cs.append((coin((x+.03*math.sin(k*3), y, k*.14), .42), k*.14))
    tree((-3.5, 2.9, 0), 1.2); tree((3.9, 3.6, 0), 1.5, seed=2); bush((-2.2, -3.3, 0)); bush((2.4, -3.7, 0), 1.2)
    cam = camera((0, .1, 2.15), 25, 8, 17, 64)
    def pose(t):
        b.location.z = lerp(11, 2.42, bounce(seg(t, .15, .75))); pop(rp, t, .75); pop(rb, t, .9)
        for i, (o, z) in enumerate(cs): o.location.z = lerp(z+9, z, bounce(seg(t, .95+i*.09, .5)))
        d = 9*(1-out(seg(t, 0, 1.5)))-.35*max(0, t-1.5); c.location.x = .1-d; drive(c, -d)
        aim(cam, (0, .1, 2.15), lerp(26.2, 24.2, io(t/3.5)), lerp(13, 5, io(t/3.5)), 17)
    return pose

def f3():
    stage('cream'); road([(x, 0, 0) for x in range(-30, 31, 6)], 3.6, dash=False)
    for i in range(22):
        if not 1.6 < -20+i*1.7 < 4.6: box((.9, .09, .01), (-20+i*1.7, 0, .06), mat('white', .6), None, 0)
    for i, (x, a, w, sg) in enumerate(((-12.7, 'red', 'mint', 'BAKSO'), (-9.15, 'teal', 'white', 'LAUNDRY'), (-5.6, 'teal', 'orange', 'TOKO'), (-2.05, 'red', 'white', 'WARUNG'), (1.5, 'teal', 'mint', 'KOPI'), (5.0, 'red', 'orange', 'SALON'))):
        shop((x, 4.6, 0), 0, 3.2, 3.0 if i % 2 else 2.6, 2, w, a, sg)
    for x in (-10.9, -7.4, -3.9, -.3, 3.3): tree((x, 2.7, 0), .8, seed=int(x*3))
    for x in (1.5, -2.2, -6, -9.6): bulb((x, 2.3, 0))
    for i in range(6): box((1.3, .3, .012), (3.0, -1.45+i*.58, .062), mat('white', .7), None, 0)
    c = car((-.35, -.75, .06), 0, 1); w = car((-4.6, .85, .06), 180, .98, 'white', plate='')
    ps = [(person((1.1, 2.55, 0), 90, 1.05, 'orange', 'ink'), 1.1, .5), (person((-1.3, 2.65, 0), -90, 1.05, 'teal', 'ink', None, 'red'), -1.3, -.45), (person((-5, 2.6, 0), 90, 1.05, 'yellow', 'ink'), -5, .5)]
    for x, y, s, k in ((-2.6, -3.9, .85, 5), (3.3, -4.4, .95, 6), (-6.8, -4.2, .9, 7), (-9.5, -3.9, .9, 8)): tree((x, y, 0), s, col='leaf2' if k % 2 == 0 else 'leaf', seed=k)
    bush((-.3, -3.2, 0)); bush((-5, -3.2, 0)); cam = camera(Z, 25, 24, 26, 70)
    def pose(t):
        u = t/3.5; x = lerp(-8.2, -.1, u+.06*math.sin(math.pi*u)); c.location.x = x; drive(c, x)
        w.location.x = lerp(2.5, -5.2, u); drive(w, -w.location.x)
        for o, x0, v in ps: o.location.x = x0+v*(t-1.7); o.location.z = .05*abs(math.sin(t*9))
        aim(cam, (x+.35-.1*u, .3, 1.95), 25, lerp(16, 24, io(u)), 26)
    return pose

def f4():
    stage('#7CC47F'); road([(x, 0, 0) for x in range(-50, 51, 10)], 5.4)
    for y in (2.95, -2.95):
        for i in range(34): box((.09, .09, .55), (-36+i*1.5, y, 0), mat('white', .5), None, .01)
        for z in (.3, .48): box((52, .06, .1), (-10, y, z), mat('grey', .35, .7), None, .01)
    c = car((.5, -1.35, .06), 0, 1.05); w = car((-3.6, 1.35, .06), 0, 1, 'blue', plate=''); G = empty((0, 4.6, 0))
    for x in (-3.0, 3.0): cyl(.11, 4.6, (x, 0, 0), mat('grey', .35, .7), G)
    box((6.6, .22, 2.0), (0, -.1, 2.9), mat('#0E6B45', .5), G, .08); box((6.4, .02, 1.8), (0, -.215, 3.0), mat('white', .5), G, 0); box((6.3, .03, 1.7), (0, -.22, 3.05), mat('#0E6B45', .5), G, 0)
    a = text('23,5', 1.35, (-.95, -.25, 3.42), mat('yellow', .4, emit=.25), G, depth=.04, bevel=.01); text('km/liter', .62, (1.75, -.25, 3.45), mat('white', .4), G, depth=.03, bevel=.006)
    L = [(-4.6, 6.2, 1.9), (-2.4, 7.2, 2.1), (.4, 7.6, 1.8), (2.6, 6.8, 2.2), (4.9, 6.2, 1.7), (-2.9, -5.6, 1.1), (-.4, -6.6, 1.15), (2.2, -6.2, 1.0), (4.2, -5.0, 1.0)]
    L += [(-7-i*2.3, 6+1.3*((i*7) % 3)/2, 1.7+.2*(i % 3)) for i in range(10)]+[(-6-i*2.8, -5.3-(i % 2), 1.0+.1*(i % 3)) for i in range(8)]
    for i, (x, y, s) in enumerate(L): tree((x, y, 0), s, col='leaf' if i % 3 else 'leaf2', seed=i)
    cam = camera(Z, 25, 14, 23.5, 62)
    def pose(t):
        u = t/3; e = 1-(1-u)**2.4; x = lerp(-19, .5, e); c.location.x = x; drive(c, x)
        w.location.x = lerp(-15, -3.6, e); drive(w, w.location.x); a.data.body = f'{lerp(16.7, 23.5, out(seg(t, 1.45, .8))):.1f}'.replace('.', ',')
        aim(cam, (x-.4, 1.0, 2.45), 25, 14, 23.5)
    return pose

def f5():
    stage('sky'); R = empty(); box((8.2, 10.6, .5), (0, 0, 0), mat('#8ED081', .85), R, .35); T = empty((0, 0, .5), parent=R)
    pts = [(-2.3, -2.9, 0), (.4, -3.5, 0), (2.6, -2.2, 0), (2.5, .5, 0), (1.9, 2.4, 0), (-.4, 2.9, 0), (-2.5, 1.9, 0), (-2.75, .2, 0), (-3.0, -1.5, 0)][::-1]
    p = road(pts, 1.15, T, True, False); p = p+[p[0]]
    tr = tube([(q.x, q.y, 0) for q in p], .13, mat('yellow', .4, emit=.25), T, smooth=False); tr.scale = (1, 1, .2); tr.location.z = .07
    B = [empty((-1.0, -1.5, 0), 0, 1, T), empty((-1.2, 4.25, 0), 0, 1, T), empty((.75, .55, 0), 0, 1, T)]
    house(Z, 14, B[0], .78); shop(Z, 0, 3.6, 1.9, 1.6, 'orange', 'red', 'SEKOLAH', B[1], .85); office(Z, 5, B[2], .62, floors=2)
    cyl(.03, 1.9, (1.35, 3.7, 0), mat('white'), T, 0, n=12); box((.55, .03, .18), (1.64, 3.7, 1.7), mat('red'), T, 0); box((.55, .03, .18), (1.64, 3.7, 1.52), mat('white'), T, 0)
    pins = []
    for i, (x, y, c, z) in enumerate(((-1.0, -1.5, 'red', 1.95), (-1.2, 4.25, 'orange', 1.8), (.75, .55, 'ink', 1.75))):
        G = empty((x, y, z), 12, .95, T); hull([Z]+[(.38*math.cos(a/12*math.pi), .38*math.sin(a/12*math.pi), 1.0) for a in range(24)], mat(c, .3, 0, .6), G); ball(.42, (0, 0, 1.12), mat(c, .3, 0, .6), G); text(str(i+1), .5, (0, -.40, .95), mat('white'), G, depth=.03, bevel=.004); pins.append((G, z))
    c = car((0, 0, .07), 0, .52, parent=T)
    for i, (x, y, s) in enumerate(((3.3, -4.0, .7), (-3.4, -4.4, .8), (3.5, 2.6, .75), (-3.5, 3.6, .85), (3.0, 4.4, .8), (-.2, -4.7, .55), (1.0, -1.6, .55), (-3.5, .5, .6), (-.8, 1.0, .5), (2.0, -4.7, .5))): tree((x, y, 0), s, T, 'leaf' if i % 2 else 'leaf2', i)
    D = [0]
    for a, b in zip(p, p[1:]): D.append(D[-1]+(b-a).length)
    def at(d):
        d = max(0, min(D[-1]-1e-4, d)); i = next(k for k in range(len(D)-1) if D[k+1] > d); return p[i].lerp(p[i+1], (d-D[i])/(D[i+1]-D[i]))
    cam = camera((0, .45, 1.3), 34, 12, 40, 66)
    def pose(t):
        R.scale = (lerp(.82, 1, back(seg(t, 0, .45))),)*3; d = D[-1]*io(seg(t, .45, 2.75)); q = at(d); a, b = at(d-.25), at(d+.25)
        c.location = (q.x, q.y, .09); c.rotation_euler[2] = math.atan2(b.y-a.y, b.x-a.x); drive(c, d); tr.data.bevel_factor_end = max(.0005, d/D[-1])
        for g, a0 in zip(B, (0, .12, .24)): pop(g, t, a0, .4)
        for (g, z), a0 in zip(pins, (.35, 1.35, 2.0)): g.location.z = lerp(z+4, z, bounce(seg(t, a0, .5))); g.scale = (max(.001, .95*seg(t, a0, .1)),)*3
        aim(cam, (0, .45, 1.3), lerp(36, 33.5, io(t/3.5)), lerp(2, 16, io(t/3.5)), 40)
    return pose

def f6():
    stage('orange'); fuel = mat('#FFC21F', .12, 0, .5, .12); gl = mat('#F2FBFF', .03, 0, 0, 0, 1); F = []
    for x, k in ((-1.25, 1), (1.25, .8)):
        box((2.1, 1.7, .22), (x, 0, 0), mat('ink', .4), None, .08); f = box((1.62, 1.22, 2.9*k), (x, 0, .26), fuel, None, .1)
        o = box((1.86, 1.46, 3.15), (x, 0, .22), gl, None, .1); o.visible_shadow = False
        for i in range(1, 11): box((.5 if i % 5 == 0 else .28, .02, .035), (x-.6+(.11 if i % 5 == 0 else 0), -.755, .24+.29*i), mat('ink'), None, 0)
        box((2.0, 1.6, .2), (x, 0, 3.4), mat('red', .35, 0, .8), None, .08); cyl(.3, .28, (x+.45, 0, 3.6), mat('ink', .4), None, .05)
        l = text('0 L', .52, (x+.18, -.78, 1.35), mat('ink'), depth=.01, bevel=0); l.visible_shadow = False; F.append((f, l, k))
    c = car((0, -3.7, 0), -14, .9)
    cs = [(coin((x, y, .42), .42, None, (78, 0, 15-20*i)), x) for i, (x, y) in enumerate(((2.75, -1.6), (3.1, -2.2), (-2.9, -1.6)))]; cam = camera((0, -1.1, 1.75), 25, 10, 16.5, 64)
    def pose(t):
        for (f, l, k), a in zip(F, (.35, 1.25)):
            u = io(seg(t, a, .9)); f.scale.z = max(.004, u); v = u*k; l.data.body = '1 L' if v > .995 else '0 L' if v < .05 else f'{v:.1f} L'.replace('.', ',')
        d = 7*(1-out(seg(t, 0, 1.0))); a = math.radians(-14); c.location = (-d*math.cos(a), -3.7-d*math.sin(a), 0); drive(c, -d)
        for i, (o, x) in enumerate(cs):
            g = 5*(1-out(seg(t, 2.1+i*.1, .7))); s = 1 if x > 0 else -1; o.location.x = x+s*g; o.rotation_euler[1] = s*g/.42
        aim(cam, (0, -1.1, 1.75), lerp(26.5, 24.5, io(t/3.5)), lerp(16, 7, io(t/3.5)), 16.5)
    return pose

def f7():
    stage('ink', fill=.7); S = []
    for x, n, c, a, v in ((-1.45, 22, 'green', 'PERTALITE', 539), (1.45, 36, 'blue', 'PERTAMAX', 889)):
        cyl(1.25, .75, (x, 0, 0), mat(c, .4, 0, .5), None, .06, n=96); random.seed(4)
        q = [coin((x+random.uniform(-.03, .03), random.uniform(-.03, .03), .75+k*.137), .92, s=None, t=.128) for k in range(n)]
        box((2.1, .12, .5), (x, -1.25, .13), mat('white', .5), None, .05); text(a, .29, (x, -1.32, .28), mat('ink'), depth=.01, bevel=.002, rot=(80, 0, 0))
        S.append((q, v, text('0', 1.05, (x, 0, 0), mat('white', .4), depth=.16, bevel=.02), text('RIBU', .5, (x, 0, 0), mat('yellow', .4), depth=.08, bevel=.01)))
    c = car((0, -4.1, 0), 12, .9); coin((2.6, -2.4, 0), .4); coin((-2.7, -2.2, 0), .4); coin((-2.45, -2.4, .13), .4); cam = camera((0, -.9, 2.75), 25, 0, 19, 53)
    def pose(t):
        for q, v, a, b in S:
            h = 0
            for k, o in enumerate(q):
                u = seg(t, .3+k*.062, .22); z = .75+k*.137; o.location.z = z+2.2*(1-u*u) if u > 0 else -5; h += u
            a.data.body = str(round(v*h/len(q))); z = .75+h*.137; done = seg(t, .3+len(q)*.062+.2, .3); y = lerp(-1.1, 0, io(done)); a.location.y = b.location.y = y; a.location.z = z+.62; b.location.z = z+.13
            a.scale = (1+.22*math.sin(math.pi*done),)*3
        d = 7*(1-out(seg(t, 0, 1.0))); a = math.radians(12); c.location = (-d*math.cos(a), -4.1-d*math.sin(a), 0); drive(c, -d)
        aim(cam, (0, -.9, lerp(2.55, 2.75, io(t/4))), 25, lerp(-7, 5, io(t/4)), 19)
    return pose

def f8():
    stage('#F06B4F'); K = empty((.6, 3.4, 1.6))
    base = empty((-.6, -3.4, -1.6), parent=K)
    box((3.0, 5.2, .28), (.6, 1.3, .75), mat('ink', .45), base, .16, (24, 0, 0))
    for i in range(7): box((2.4, .2, .1), (.6, -.75+i*.62, .30+i*.276), mat('grey', .3, .8), base, .04, (24, 0, 0))
    S = empty((.6, 1.35, 1.72)); S.rotation_euler = (math.radians(20), 0, 0)
    def sec(y, w, h, z0=0): return [(w*math.cos(a/16*math.pi), y, z0+(h if a <= 16 else .02)*abs(math.sin(a/16*math.pi))**.7) for a in range(33)]
    secs = [(-2.35, .35, .3), (-2.15, .72, .55), (-1.6, .95, .78), (-.8, .98, .98), (.0, .86, 1.35), (.7, .8, 1.75), (1.5, .8, 1.8), (1.85, .55, 1.5)]; n = 33; vs = [p for q in secs for p in sec(*q, .18)]
    mesh(vs, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(secs)-1) for j in range(n-1)]+[tuple(range(n-1)), tuple((len(secs)-1)*n+j for j in range(n-1))], mat('white', .55), S, 50).modifiers.new('s', 'SUBSURF').render_levels = 2
    hull([(w*x*1.06, y, z) for y, w, h in secs for x in (-1, 1) for z in (0, .3)]+[(0, -2.5, 0), (0, -2.5, .3)], mat('red', .5), S, .06, 50)
    for i in range(4): tube([(-.5, -1.05+i*.32, 1.03+i*.13), (0, -1.12+i*.32, 1.27+i*.13), (.5, -1.05+i*.32, 1.03+i*.13)], .06, mat('red', .6), S)
    cyl(.62, 14, (0, 1.05, 1.7), mat('#24447A', .85), S, .05, (-20, 0, 0), r2=1.2); cyl(.72, .3, (0, 1.05, 1.68), mat('#1B3560', .85), S, .08, (-20, 0, 0))
    c = car((-.3, -3.4, 0), 24, .72); h = math.radians(24)
    L = empty((-.3, -3.4, 0), 24); [tube([(-2.9-.3*i, y, z), (-1.75, y, z)], .035, mat('white'), L, smooth=False) for i, (y, z) in enumerate(((.4, .32), (0, .75), (-.4, .5)))]
    cam = camera((-.35, -.8, 2.2), 25, 24, 21, 60)
    def pose(t):
        lift = 1-seg(t, .12, .38)**2.5+.55*io(seg(t, 1.75, .6)); press = seg(t, .46, .1)*(1-io(seg(t, 1.75, .5)))
        S.location = (.6, 1.35, 1.72+2.4*lift-.12*press); K.rotation_euler[0] = math.radians(5*press-5)*1
        if t < 1.75: d = 16*seg(t, .5, 1.1)**2.2; pit = 7*math.sin(math.pi*seg(t, .46, .5))
        else: d = -6*(1-out(seg(t, 1.75, 1.15))); pit = 0
        c.location = (-.3+d*math.cos(h), -3.4+d*math.sin(h), .06*pit/7); c.rotation_euler = (0, -math.radians(pit), h); drive(c, d)
        L.location = c.location; L.scale = (max(.001, seg(t, .55, .15) if t < 1.75 else 0),)*3
        aim(cam, (-.35, -.8, 2.2), lerp(26, 24.8, io(t/3)), 24, 21)
    return pose

def f9():
    stage('mint'); road([(0, -24, 0), (0, -18, 0), (0, -12, 0), (0, -7, 0), (0, -2.5, 0), (-1.0, .2, 0), (-2.6, 3, 0), (-6, 7, 0), (-13, 12, 0)], 2.6); road([(0, -24, 0), (0, -18, 0), (0, -12, 0), (0, -7, 0), (0, -2.5, 0), (1.0, .2, 0), (2.6, 3, 0), (6, 7, 0), (13, 12, 0)], 2.6, z=.064); g = []
    for sg, c, l, n in ((-1, 'green', 'A', 'PERTALITE'), (1, 'blue', 'B', 'PERTAMAX')):
        G = empty((sg*1.62, 3.4, 0), -sg*4); g.append(G)
        for x in (-1.0, 1.0): cyl(.07, 3.4, (x, .1, 0), mat('white', .4), G)
        box((2.75, .26, 2.0), (0, 0, 2.5), mat(c, .35, 0, .6), G, .16); text(l, 1.25, (0, -.14, 3.32), mat('white', .4), G, depth=.06, bevel=.01); text(n, .36, (0, -.14, 2.75), mat('yellow', .4), G, depth=.03, bevel=.004)
    c = car((0, -3.4, .07), 90, 1.0)
    for i, (x, y, s) in enumerate(((0, 1.9, .8), (-2.9, -1.2, 1), (2.9, -1.0, 1.1), (-2.5, -4.6, .9), (2.6, -4.9, .85), (0, 6.6, 1.5), (-.9, 7.6, 1.2), (1.1, 7.8, 1.3))): tree((x, y, 0), s, col='leaf' if i % 2 else 'leaf2', seed=i)
    bush((-1.9, -2.6, 0)); bush((1.95, -3, 0)); cam = camera((0, .2, 1.7), 25, 0, 24, 62)
    def pose(t):
        d = 8*(1-out(seg(t, 0, 1.3))); c.location.y = -3.4-d; drive(c, -d)
        for i, G in enumerate(g):
            k = max(.001, back(seg(t, .2+.15*i, .45))); b = seg((t-1.0-.5*i) % 1.0, 0, .4) if t > 1.0+.5*i else 0; s = k*(1+.09*math.sin(math.pi*b)); G.scale = (s, s, s)
        c.rotation_euler[2] = math.radians(90+5*math.sin(2*math.pi*(t-1.3))*seg(t, 1.3, .3)*(1-seg(t, 2.6, .3)))
        aim(cam, (0, .2, 1.7), lerp(26.5, 24.5, io(t/3)), 0, 24)
    return pose

if __name__ == '__main__':
    out_, ids = sys.argv[1], [int(i) for i in sys.argv[2].split(',')]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 720; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    for i in ids:
        reset(); pose = globals()[f'f{i}'](); s = bpy.context.scene; s.render.use_persistent_data = True; d = os.path.abspath(f'{out_}/s{i}'); os.makedirs(d, exist_ok=True)
        s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.seed = 1; s.cycles.denoising_quality = 'FAST'; s.cycles.denoising_prefilter = 'FAST'
        for f in range(0, round(DUR[i-1]*FPS), step):
            fn = f'{d}/{f:04d}.png'
            if os.path.exists(fn): continue
            pose(f/FPS); render(fn+'.tmp.png', w, w*16//9, spp); os.replace(fn+'.tmp.png', fn)
