"""9 frame kunci. Pakai: python frames.py <folder_out> [nomor,nomor] [lebar] [spp]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
V = Vector

def f1():  # hook: mobil dililit selang pompa raksasa
    stage('yellow'); pump((.2, 2.0, 0), -8, 1.95, price='Rp ? ? ?')
    car((0, -1.6, 0), -28, 1.12)
    tube([(1.6, 1.4, 3.3), (2.9, .6, 2.1), (3.0, -1.4, .3), (1.7, -4.1, .16), (-1.3, -4.3, .16), (-3.0, -2.2, .16), (-2.7, .2, .9), (-1.3, -.2, 2.5), (.2, -1.0, 2.62), (1.35, -1.9, 2.15)], .12, mat('ink', .45))
    nozzle((1.5, -2.0, 1.98), (0, 25, -30), 1.3)
    camera((.1, -.6, 2.95), 25, 14, 17, 60)

def f2():  # jawaban: angka 3D raksasa di pinggir jalan
    stage('teal'); road([(-14, -1.2, 0), (-5, -1.0, 0), (0, -1.0, 0), (5, -1.2, 0), (14, -2.2, 0)], 2.9)
    box((5.2, 1.5, 1.35), (0, 2.1, 0), mat('ink', .4), None, .12); text('RIBU', 1.3, (.35, 2.0, 1.36), mat('white', .4), depth=.3, bevel=.03); text('18', 3.9, (.35, 2.1, 2.42), mat('yellow', .35, 0, .6, .22), depth=.42, bevel=.05)
    text('Rp', 1.25, (-2.15, 2.1, 1.36), mat('white', .4), depth=.3, bevel=.03); car((.1, -1.05, .06), -2, 1)
    for i, (x, y, n) in enumerate(((2.75, 1.5, 5), (3.3, .75, 3), (-3.1, .7, 2))):
        for k in range(n): coin((x+.03*math.sin(k*3), y, k*.14), .42)
    tree((-3.5, 2.9, 0), 1.2); tree((3.9, 3.6, 0), 1.5, seed=2); bush((-2.2, -3.3, 0)); bush((2.4, -3.7, 0), 1.2)
    camera((0, .1, 2.15), 25, 8, 17, 64)

def f3():  # dalam kota
    stage('cream'); road([(-16, 0, 0), (-5, 0, 0), (0, 0, 0), (6, 0, 0), (16, 0, 0)], 3.6, dash=False)
    for i in range(14):
        if not 1.6 < -10+i*1.7 < 4.4: box((.9, .09, .01), (-10+i*1.7, 0, .06), mat('white', .6), None, 0)
    for x, a, w, sg in ((-5.6, 'teal', 'orange', 'TOKO'), (-2.05, 'red', 'white', 'WARUNG'), (1.5, 'teal', 'mint', 'KOPI'), (5.0, 'red', 'orange', 'SALON')):
        shop((x, 4.6, 0), 0, 3.2, 3.0 if x in (-2.05, 5.0) else 2.6, 2, w, a, sg)
    for x in (-3.9, -.3, 3.3): tree((x, 2.7, 0), .8, seed=int(x*3))
    bulb((1.5, 2.3, 0)); bulb((-2.2, 2.3, 0))
    for i in range(6): box((1.3, .3, .012), (3.0, -1.45+i*.58, .062), mat('white', .7), None, 0)
    car((-.35, -.75, .06), 0, 1); car((-4.6, .85, .06), 180, .98, 'white', plate='')
    G = empty((1.1, 2.55, 0), 0); person((0, 0, 0), 10, 1.05, 'orange', 'ink', G); person((-2.4, .1, 0), -15, 1.05, 'teal', 'ink', G, 'red')
    tree((-2.6, -3.9, 0), .85, seed=5); tree((3.3, -4.4, 0), .95, seed=6, col='leaf2'); bush((-.3, -3.2, 0))
    camera((-.1, .3, 1.95), 25, 24, 26, 70)

def f4():  # tol + perbandingan jarak 1 liter (panjang batang proporsional 16,7 : 23,5)
    stage('#7CC47F'); road([(-20, 0, 0), (-6, 0, 0), (0, 0, 0), (7, 0, 0), (20, 0, 0)], 5.4)
    for y in (2.95, -2.95):
        for i in range(17): box((.09, .09, .55), (-12+i*1.5, y, 0), mat('white', .5), None, .01)
        for z in (.3, .48): box((26, .06, .1), (0, y, z), mat('grey', .35, .7), None, .01)
    car((.5, -1.35, .06), 0, 1.05); car((-3.6, 1.35, .06), 0, 1, 'blue', plate='')
    G = empty((0, 4.6, 0)); 
    for x in (-3.0, 3.0): cyl(.11, 4.6, (x, 0, 0), mat('grey', .35, .7), G)
    box((6.6, .22, 2.0), (0, -.1, 2.9), mat('#0E6B45', .5), G, .08); box((6.4, .02, 1.8), (0, -.215, 3.0), mat('white', .5), G, 0); box((6.3, .03, 1.7), (0, -.22, 3.05), mat('#0E6B45', .5), G, 0)
    text('23,5', 1.35, (-.95, -.25, 3.42), mat('yellow', .4, emit=.25), G, depth=.04, bevel=.01); text('km/liter', .62, (1.75, -.25, 3.45), mat('white', .4), G, depth=.03, bevel=.006)
    for i, (x, y, s) in enumerate(((-4.6, 6.2, 1.9), (-2.4, 7.2, 2.1), (.4, 7.6, 1.8), (2.6, 6.8, 2.2), (4.9, 6.2, 1.7), (-2.9, -5.6, 1.1), (-.4, -6.6, 1.15), (2.2, -6.2, 1.0), (4.2, -5.0, 1.0))): tree((x, y, 0), s, col='leaf' if i % 3 else 'leaf2', seed=i)
    camera((.1, 1.0, 2.45), 25, 14, 23.5, 62)

def f5():  # peta rute 30 km
    stage('sky'); 
    box((8.2, 10.6, .5), (0, 0, 0), mat('#8ED081', .85), None, .35); T = empty((0, 0, .5))
    p = road([(-2.3, -2.9, 0), (.4, -3.5, 0), (2.6, -2.2, 0), (2.5, .5, 0), (1.9, 2.4, 0), (-.4, 2.9, 0), (-2.5, 1.9, 0), (-1.7, .1, 0), (-2.9, -1.3, 0)], 1.15, T, True, False)
    ribbon(p, .3, .075, mat('yellow', .4, emit=.25), h=.01, parent=T, closed=True)
    house((-1.0, -1.5, 0), 14, T, .78); office((.75, .55, 0), 5, T, .62, floors=2)
    s = shop((-1.2, 4.25, 0), 0, 3.6, 1.9, 1.6, 'orange', 'red', 'SEKOLAH', T, .85)
    cyl(.03, 1.9, (1.35, 3.7, 0), mat('white'), T, 0, n=12); box((.55, .03, .18), (1.64, 3.7, 1.7), mat('red'), T, 0); box((.55, .03, .18), (1.64, 3.7, 1.52), mat('white'), T, 0)
    for i, (x, y, c, z) in enumerate(((-1.0, -1.5, 'red', 1.95), (-1.2, 4.25, 'orange', 1.8), (.75, .55, 'ink', 1.75))):
        G = empty((x, y, z), 12, .95, T); hull([(0, 0, 0)]+[(.38*math.cos(a/12*math.pi), .38*math.sin(a/12*math.pi), 1.0) for a in range(24)], mat(c, .3, 0, .6), G); ball(.42, (0, 0, 1.12), mat(c, .3, 0, .6), G); text(str(i+1), .5, (0, -.40, .95), mat('white'), G, depth=.03, bevel=.004)
    car((1.35, -3.15, .57), 27, .52)
    for i, (x, y, s) in enumerate(((3.3, -4.0, .7), (-3.4, -4.4, .8), (3.5, 2.6, .75), (-3.5, 3.6, .85), (3.0, 4.4, .8), (-.2, -4.7, .55), (1.0, -1.6, .55), (-3.5, .5, .6), (-.8, 1.0, .5), (2.0, -4.7, .5))): tree((x, y, 0), s, T, 'leaf' if i % 2 else 'leaf2', i)
    camera((0, .45, 1.3), 34, 12, 40, 66)

def f6():  # 1,8 liter = gelas ukur, satu penuh satu 80%
    stage('orange')
    fuel = mat('#FFC21F', .12, 0, .5, .12); gl = mat('#F2FBFF', .03, 0, 0, 0, 1)
    for x, k in ((-1.25, 1), (1.25, .8)):
        box((2.1, 1.7, .22), (x, 0, 0), mat('ink', .4), None, .08); box((1.62, 1.22, 2.9*k), (x, 0, .26), fuel, None, .1)
        o = box((1.86, 1.46, 3.15), (x, 0, .22), gl, None, .1); o.visible_shadow = False
        for i in range(1, 11): box((.5 if i % 5 == 0 else .28, .02, .035), (x-.6+(.11 if i % 5 == 0 else 0), -.755, .24+.29*i), mat('ink'), None, 0)
        box((2.0, 1.6, .2), (x, 0, 3.4), mat('red', .35, 0, .8), None, .08); cyl(.3, .28, (x+.45, 0, 3.6), mat('ink', .4), None, .05)
        text('1 L' if k == 1 else '0,8 L', .52, (x+.18, -.78, 1.35), mat('ink'), depth=.01, bevel=0).visible_shadow = False
    car((0, -3.7, 0), -14, .9)
    for i, (x, y) in enumerate(((2.75, -1.6), (3.1, -2.2), (-2.9, -1.6))): coin((x, y, .42), .42, None, (78, 0, 15-20*i))
    camera((0, -1.1, 1.75), 25, 10, 16.5, 64)

def f7():  # sebulan: tinggi tumpukan proporsional (539 : 889)
    stage('ink', fill=.7)
    for x, n, c, a, b in ((-1.45, 22, 'green', 'PERTALITE', '539'), (1.45, 36, 'blue', 'PERTAMAX', '889')):
        cyl(1.25, .75, (x, 0, 0), mat(c, .4, 0, .5), None, .06, n=96); random.seed(4)
        for k in range(n): coin((x+random.uniform(-.03, .03), random.uniform(-.03, .03), .75+k*.137), .92, s='Rp' if k == n-1 else None, t=.128)
        box((2.1, .12, .5), (x, -1.25, .13), mat('white', .5), None, .05); text(a, .29, (x, -1.32, .28), mat('ink'), depth=.01, bevel=.002)
        z = .75+n*.137; text(b, 1.05, (x, 0, z+.62), mat('white', .4), depth=.16, bevel=.02); text('RIBU', .5, (x, 0, z+.13), mat('yellow', .4), depth=.08, bevel=.01)
    car((0, -4.1, 0), 12, .9); coin((2.6, -2.4, 0), .4); coin((-2.7, -2.2, 0), .4); coin((-2.45, -2.4, .13), .4)
    camera((0, -.9, 2.75), 25, 0, 19, 53)

def f8():  # kaki kanan: sepatu raksasa nginjak pedal
    stage('#F06B4F')
    box((3.0, 5.2, .28), (.6, 1.3, .75), mat('ink', .45), None, .16, (24, 0, 0)); 
    for i in range(7): box((2.4, .2, .1), (.6, -.75+i*.62, .30+i*.276), mat('grey', .3, .8), None, .04, (24, 0, 0))
    S = empty((.6, 1.35, 1.72)); S.rotation_euler = (math.radians(20), 0, 0)
    def sec(y, w, h, z0=0): return [(w*math.cos(a/16*math.pi), y, z0+(h if a <= 16 else .02)*abs(math.sin(a/16*math.pi))**.7) for a in range(33)]
    secs = [(-2.35, .35, .3), (-2.15, .72, .55), (-1.6, .95, .78), (-.8, .98, .98), (.0, .86, 1.35), (.7, .8, 1.75), (1.5, .8, 1.8), (1.85, .55, 1.5)]
    n = 33; vs = [p for q in secs for p in sec(*q, .18)]
    mesh(vs, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(secs)-1) for j in range(n-1)]+[tuple(range(n-1)), tuple((len(secs)-1)*n+j for j in range(n-1))], mat('white', .55), S, 50).modifiers.new('s', 'SUBSURF').render_levels = 2
    hull([(w*x*1.06, y, z) for y, w, h in secs for x in (-1, 1) for z in (0, .3)]+[(0, -2.5, 0), (0, -2.5, .3)], mat('red', .5), S, .06, 50)
    for i in range(4): tube([(-.5, -1.05+i*.32, 1.03+i*.13), (0, -1.12+i*.32, 1.27+i*.13), (.5, -1.05+i*.32, 1.03+i*.13)], .06, mat('red', .6), S)
    cyl(.62, 14, (0, 1.05, 1.7), mat('#24447A', .85), S, .05, (-20, 0, 0), r2=1.2); cyl(.72, .3, (0, 1.05, 1.68), mat('#1B3560', .85), S, .08, (-20, 0, 0))
    car((-.3, -3.4, 0), 24, .72)
    for y, z in ((-2.75, .32), (-2.35, .65), (-3.0, .75)): tube([(-2.9, y-.6, z), (-2.05, y-.27, z)], .035, mat('white'), smooth=False)
    camera((-.35, -.8, 2.2), 25, 24, 21, 60)

def f9():  # pilihan: jalan bercabang A / B
    stage('mint'); road([(0, -14, 0), (0, -6, 0), (0, -2.5, 0), (-1.0, .2, 0), (-2.6, 3, 0), (-6, 7, 0), (-13, 12, 0)], 2.6); road([(0, -14, 0), (0, -6, 0), (0, -2.5, 0), (1.0, .2, 0), (2.6, 3, 0), (6, 7, 0), (13, 12, 0)], 2.6, z=.064)
    for sg, c, l, n in ((-1, 'green', 'A', 'PERTALITE'), (1, 'blue', 'B', 'PERTAMAX')):
        G = empty((sg*1.62, 3.4, 0), -sg*4)
        for x in (-1.0, 1.0): cyl(.07, 3.4, (x, .1, 0), mat('white', .4), G)
        box((2.75, .26, 2.0), (0, 0, 2.5), mat(c, .35, 0, .6), G, .16); text(l, 1.25, (0, -.14, 3.32), mat('white', .4), G, depth=.06, bevel=.01); text(n, .36, (0, -.14, 2.75), mat('yellow', .4), G, depth=.03, bevel=.004)
    car((0, -3.4, .07), 90, 1.0)
    for i, (x, y, s) in enumerate(((0, 1.9, .8), (-2.9, -1.2, 1), (2.9, -1.0, 1.1), (-2.5, -4.6, .9), (2.6, -4.9, .85), (0, 6.6, 1.5), (-.9, 7.6, 1.2), (1.1, 7.8, 1.3))): tree((x, y, 0), s, col='leaf' if i % 2 else 'leaf2', seed=i)
    bush((-1.9, -2.6, 0)); bush((1.95, -3, 0))
    camera((0, .2, 1.7), 25, 0, 24, 62)

if __name__ == '__main__':
    out = sys.argv[1]; ids = [int(i) for i in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(1, 10)
    w = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 96
    os.makedirs(out, exist_ok=True)
    for i in ids: reset(); globals()[f'f{i}'](); render(os.path.abspath(f'{out}/raw{i}.png'), w, w*16//9, spp)
