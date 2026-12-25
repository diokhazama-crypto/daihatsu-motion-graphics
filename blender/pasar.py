"""Set pasar tradisional pagi hari: lorong kios sayur, buah, ikan, sembako, bumbu, baju; gerobak bakso, Gran Max bongkar muatan, gapura.
python pasar.py <folder> [lebar] [sampel] [tegak|lebar|kosong]      (0,0,0) = tempat tokoh berdiri, kamera dari -Y
from pasar import pasar, cahaya_pasar, KAM_PASAR"""
from ruang import *
from gulita import kain, g1_, kabut
from math import asin
from mathutils import noise
KAM_PASAR = dict(tegak=((0, 0, 2.55), 14.5, 0, 5, 50), lebar=((0, 2, 2.75), 13.6, -2, 6, 43), kosong=((0, 0, 2.9), 14.5, 0, 5, 40))
_P = {}
_teks = text
def text(*a, **k): o = _teks(*a, **k); o.data.space_character = 1.06; return o
def contoh(n):
    """barang dagangan dibuat sekali, lalu disalin"""
    if n in _P: return _P[n]
    G = empty((0, 0, -60)); H = mat('#3E8E3A', .6); Ht = mat('#2C6B2E', .6); f = lambda *a: [Vector(p) for p in a]
    bola = lambda r, c, s=(1, 1, 1), ro=.35: ball(r, (0, 0, 0), mat(c, ro, 0, .3), G, 3, s)
    if n == 'tomat': bola(.085, '#D8301E', (1, 1, .86)); [selang(f((0, 0, .066), (.05*Co(a), .05*S(a), .072)), [.012, .003], H, G, 3) for a in (0, 1.26, 2.5, 3.8, 5)]
    elif n == 'jeruk': bola(.095, '#F08A1C', (1, 1, .95), .5); ball(.014, (0, 0, .09), Ht, G, 2)
    elif n == 'apel': bola(.095, '#C9202B', (1, 1, .92), .25); selang(f((0, 0, .07), (.01, 0, .125)), [.007, .007], mat('#5A3A20', .8), G, 3)
    elif n == 'mangga': bola(.115, '#8FB936', (.82, 1.2, .8), .45); ball(.085, (.03, -.04, .015), mat('#E8B62E', .45, 0, .2), G, 3, (.9, 1.15, .85))
    elif n == 'terong': selang(f((-.2, 0, 0), (-.1, 0, 0), (0, 0, .005), (.1, 0, .02), (.19, 0, .04)), [.03, .062, .058, .045, .03], mat('#4B2163', .2, 0, .6), G, 7); ball(.04, (.2, 0, .045), Ht, G, 2, (1.2, 1, 1))
    elif n == 'timun': selang(f((-.19, 0, 0), (-.13, 0, 0), (0, 0, .015), (.13, 0, 0), (.19, 0, -.01)), [.018, .044, .05, .044, .018], mat('#4C9A3C', .4, 0, .2), G, 6)
    elif n == 'wortel': selang(f((-.2, 0, 0), (-.05, 0, .003), (.12, 0, .006), (.16, 0, .006)), [.006, .034, .052, .035], mat('#EE7A1E', .5), G, 6); [selang(f((.15, 0, .01), (.25, .04*k, .03), (.31, .09*k, .02)), [.010, .012, .003], H, G, 3) for k in (-1, 0, 1)]
    elif n == 'cabai': c = mat('#D4181C', .22, 0, .6); [selang(f((x, y, z), (x+.05*Co(a), y+.05*S(a), z+.012), (x+.115*Co(a), y+.115*S(a), z)), [.014, .012, .002], c, G, 4) for x, y, z, a in ((0, 0, 0, .3), (.02, .03, .015, 2.2), (-.03, .01, .012, 3.9), (.01, -.04, .01, 5.3), (0, .02, .03, 1.2))]
    elif n == 'bawang': bola(.058, '#9B2E55', (1, 1, .95), .3); selang(f((0, 0, .04), (.004, 0, .10)), [.018, .004], mat('#C98A6A', .7), G, 4)
    elif n == 'bawangputih': bola(.062, '#F3EBDD', (1, 1, .82), .6); selang(f((0, 0, .035), (.004, 0, .10)), [.020, .007], mat('#E6D9C0', .7), G, 4)
    elif n == 'kol':
        o = bola(.165, '#A9CF74', (1, 1, .9), .6)
        for i in range(7): a = 2*pi*i/7; N = 9; vs = [(lambda d, r: d*r)(Vector((S(a+u)*Co(e), -Co(a+u)*Co(e), S(e))), .172+.018*(i % 2)+.012*S(u*14)*(e+1)) for e in (-.9+1.7*q/N for q in range(N+1)) for u in (-.6+1.2*q/N for q in range(N+1))]; mesh(vs, [(j*(N+1)+k, j*(N+1)+k+1, (j+1)*(N+1)+k+1, (j+1)*(N+1)+k) for j in range(N) for k in range(N)], mat('#7DB552' if i % 2 else '#93C566', .6), G, 180)
    elif n == 'sawi':
        for i in range(11):
            a = -.8+1.6*i/10; t = Vector((S(a)*.24, (.03 if i % 2 else -.03), .10+.30*Co(a))); selang(f((0, 0, 0), t*.5, t), [.020, .016, .006], mat('#DDEBC0', .5), G, 4); p = [t+Vector((S(a)*.10*v+Co(a)*.085*u*(1-v*v)**.5, .02*S(u*3+i), Co(a)*.13*v-S(a)*.085*u*(1-v*v)**.5)) for v in (-.98+1.96*q/6 for q in range(7)) for u in (-1, -.5, 0, .5, 1)]; mesh(p, [(j*5+k, j*5+k+1, j*5+k+6, j*5+k+5) for j in range(6) for k in range(4)], H if i % 2 else mat('#57A544', .6), G, 180)
        cyl(.045, .03, (0, 0, .06), mat('#D3222F', .5), G, 0, n=14)
    elif n == 'pisang':
        for q in range(2):
            for i in range(7): a = -1.05+.35*i; c = Vector((S(a), -Co(a)*.75, 0)); P = [Vector((0, 0, -.16*q))+c*(.05+.13*S(u*2.2))+Vector((0, 0, -.02-.23*u)) for u in (k/7 for k in range(8))]; selang(P, [.014, .034, .040, .042, .040, .034, .022, .010], mat('#F2C62B', .45, 0, .2), G, 5)
        selang(f((0, 0, .16), (0, 0, -.2)), [.028, .022], mat('#8A9A3A', .7), G, 5)
    elif n == 'nanas':
        o = ball(.13, (0, 0, .16), mat('#D9912B', .6), G, 4, (1, 1, 1.3))
        for i in range(70): e = asin(-.92+1.8*i/69); a = i*2.4; d = Vector((Co(e)*Co(a), Co(e)*S(a), S(e))); ball(.024, Vector((0, 0, .16))+Vector((d.x*.128, d.y*.128, d.z*.166)), mat('#B8741F' if i % 2 else '#E3A53A', .6), G, 1)
        for i in range(16): a = i*2.4; t = .3+.5*(i/16); selang(f((0, 0, .31), (.07*Co(a)*(1.2-t), .07*S(a)*(1.2-t), .42+.10*t), (.17*Co(a)*(1.2-t), .17*S(a)*(1.2-t), .47+.20*t)), [.020, .016, .002], H, G, 3)
    elif n == 'durian':
        o = ball(.17, (0, 0, .16), mat('#7E8A35', .7), G, 3, (1, 1, 1.15))
        for i in range(120): e = asin(-.96+1.92*i/119); a = i*2.39996; d = Vector((Co(e)*Co(a), Co(e)*S(a), S(e))); p = Vector((0, 0, .16))+Vector((d.x*.165, d.y*.165, d.z*.19)); selang([p, p+d*.052], [.026, .002], mat('#93A03F', .7), G, 4)
        selang(f((0, 0, .34), (.01, 0, .46)), [.022, .026], mat('#6B5A2A', .8), G, 5)
    elif n == 'semangka':
        N, K = 48, 20; vs = [(.24*Co(t)*Co(a), .24*S(t), .24*Co(t)*S(a)) for t in (-pi/2+pi*k/K for k in range(K+1)) for a in (2*pi*i/N for i in range(N))]; o = mesh([(x, y*1.2, z+.23) for x, y, z in vs], [(k*N+i, k*N+(i+1) % N, (k+1)*N+(i+1) % N, (k+1)*N+i) for k in range(K) for i in range(N)], mat('#2F7A36', .3, 0, .4), G, 180); o.data.materials.append(mat('#1B4A24', .3, 0, .4))
        for q in o.data.polygons: q.material_index = int((q.index % N) % 6 < 2)
    elif n == 'potongan': cyl(.24, .05, (0, .025, .0), mat('#2F7A36', .4), G, 0, (90, 0, 0), 40); cyl(.222, .008, (0, -.022, 0), mat('#F3F0DC', .5), G, 0, (90, 0, 0), 40); cyl(.205, .008, (0, -.028, 0), mat('#E63A40', .35, 0, .3), G, 0, (90, 0, 0), 40); [ball(.012, (.11*Co(a)*(1+.4*(i % 2)), -.037, .11*S(a)*(1+.4*(i % 2))), mat('#1A1210', .3), G, 2, (.7, .5, 1.2)) for i, a in enumerate(2*pi*i/14 for i in range(14))]
    elif n in ('ikan', 'ikanmerah'):
        c, c2 = ('#8FA6B8', '#4E6880') if n == 'ikan' else ('#E2685A', '#B8392F'); P = f(*[(-.30+.6*u, 0, 0) for u in (i/16 for i in range(17))]); R = [.095*max(.10, S(pi*min(1, u*.93+.06)))**.8 for u in (i/16 for i in range(17))]
        o = selang(P, R, mat(c, .18, .35, .8), G, 8); o.scale = (1, .55, 1); o2 = selang([p+Vector((0, 0, .018)) for p in P], [r*.93 for r in R], mat(c2, .2, .35, .8), G, 8); o2.scale = (1, .5, 1)
        for z in (1, -1): hull([(.27, .008*k, 0) for k in (1, -1)]+[(.42, 0, .11*z), (.36, 0, .02*z)], mat(c2, .4), G, 0)
        hull([(-.08, 0, .07), (.12, 0, .06), (.06, 0, .15), (.0, .01, .08)], mat(c2, .4), G, 0); [(ball(.020, (-.225, s*.036, .02), mat('#FFFFFF', .2), G, 2), ball(.011, (-.230, s*.050, .022), mat('#111111', .2), G, 2)) for s in (1, -1)]
    elif n == 'telur': bola(.062, '#D9A074', (1, 1, 1.25), .5)
    elif n == 'minyak': cyl(.075, .27, (0, 0, 0), mat('#F2B92C', .12, 0, .6, 0, .35), G, 0, n=20); cyl(.03, .07, (0, 0, .27), mat('#F2B92C', .2), G, 0, n=14); cyl(.034, .035, (0, 0, .33), mat('#C8202B', .4), G, 0, n=14); cyl(.0765, .12, (0, 0, .07), mat('#C8202B', .5), G, 0, n=20)
    elif n == 'mi': box((.20, .06, .24), (0, 0, 0), mat('#E9B52C', .3, 0, .5), G, .015); box((.202, .064, .08), (0, 0, .08), mat('#C8202B', .3, 0, .5), G, 0)
    elif n == 'kaleng': cyl(.07, .19, (0, 0, 0), mat('#D9DDE2', .25, .8), G, .004, n=20); cyl(.0715, .15, (0, 0, .02), mat('#2F6FD0', .4, 0, .3), G, 0, n=20)
    elif n == 'saset':
        for i in range(9): box((.11, .012, .105), (0, .004*(i % 2), -.12*(i+1)), mat(('#2E9B5B', '#D3222F', '#2F6FD0', '#F0A020')[i//3 % 4], .3, .3, .4), G, .004)
    for o in G.children: o.hide_render = True
    _P[n] = list(G.children); return _P[n]
def taruh(n, loc, parent=None, rot=(0, 0, 0), s=1):
    g = empty(loc, 0, s, parent); g.rotation_euler = [math.radians(a) for a in rot]
    for o in contoh(n): c = o.copy(); bpy.context.scene.collection.objects.link(c); c.parent = g; c.hide_render = False
    return g
R_ = random.Random(21)
def peti(G, x, y, z, n, kol=6, bar=4, lapis=2, s=1, w=.92, d=.66, miring=20, plastik=None, acak=360):
    """peti kayu miring berisi barang"""
    g = empty((x, y, z), parent=G); g.rotation_euler[0] = math.radians(miring); m = mat(plastik or '#B98A56', .75 if not plastik else .4); box((w, d, .03), (0, 0, 0), m, g, 0)
    for sy in (1, -1): [box((w, .025, .075), (0, sy*(d/2-.012), .03+.095*k), m, g, .006) for k in (0, 1)]
    for sx in (1, -1): box((.03, d, .17), (sx*(w/2-.015), 0, .03), m, g, .006)
    for k in range(lapis):
        for i in range(kol-k):
            for j in range(bar-k): taruh(n, ((i-(kol-k-1)/2)*(w-.14)/kol+R_.uniform(-.012, .012), (j-(bar-k-1)/2)*(d-.10)/bar+R_.uniform(-.012, .012), .10+.10*k+R_.uniform(0, .015)), g, (R_.uniform(-12, 12), R_.uniform(-12, 12), R_.uniform(-acak/2, acak/2)), s*R_.uniform(.92, 1.08))
    return g
def tag(G, x, y, z, t):
    g = empty((x, y, z), R_.uniform(-6, 6), 1, G); box((.30, .015, .19), (0, 0, 0), mat('#FFF6D8', .7), g, .006); text(t, .115, (0, -.012, .055), mat('#C8202B', .6), g, depth=.003, bevel=0); cyl(.008, .2, (0, .01, -.19), mat('#8A5A34', .8), g, 0, n=8)
def tenda(G, w, d, z, c1, c2='#F7F1E4', turun=.55):
    """atap kain bergaris melengkung + rumbai"""
    N, K = 9, 10
    for i in range(N):
        x0, x1 = -w/2+w*i/N, -w/2+w*(i+1)/N; f = lambda u: (d/2-d*u, z-turun*u-.09*S(pi*u)); vs = []
        for k in range(K+1): y, q = f(k/K); vs += [(x0, y, q), ((x0+x1)/2, y, q+.014), (x1, y, q)]
        y, q = f(1); [vs.extend([(x0, y-.004*k, q-.05*k), ((x0+x1)/2, y-.012*k, q-.05*k-.006*k*k), (x1, y-.004*k, q-.05*k)]) for k in range(1, 5)]
        o = mesh(vs, [(3*k+j, 3*k+j+1, 3*k+j+4, 3*k+j+3) for k in range(K+4) for j in (0, 1)], kain(c1 if i % 2 == 0 else c2, .8, 200, .12), G, 60); o.modifiers.new('t', 'SOLIDIFY').thickness = .018
def lampu_gantung(G, x, y, z):
    selang([Vector((x, y, z+.5)), Vector((x, y, z+.1))], [.008]*2, mat('#17181D', .6), G, 4); cyl(.05, .07, (x, y, z+.05), mat('#17181D', .5), G, 0, n=12); ball(.075, (x, y, z), mat('#FFD98A', emit=5), G, 3)
def timbangan(G, x, y, z):
    g = empty((x, y, z), 0, 1, G); h = mat('#2E8B57', .35, 0, .5); hull([(a*.17, b*.13, 0) for a in (1, -1) for b in (1, -1)]+[(a*.11, b*.08, .22) for a in (1, -1) for b in (1, -1)], h, g, .015); cyl(.085, .02, (0, -.125, .12), mat('#FAFAFA', .3), g, 0, (76, 0, 0), 28); cyl(.21, .02, (0, 0, .27), mat('#D9DDE2', .25, .9), g, .006, n=32, r2=.24)
def kios(loc, rot, jenis, warna, judul):
    """kios: meja pajang bertingkat, tiang, tenda, papan nama"""
    G = empty(loc, rot); ky, kt = mat('#9A6B40', .8), mat('#6E4A2C', .8); W = 3.2
    for x in (-W/2+.08, W/2-.08): box((.10, .10, 3.55), (x, -.80, 0), kt, G, .01); box((.10, .10, 4.1), (x, .95, 0), kt, G, .01)
    tenda(G, W+.35, 2.6, 4.2, warna); box((W, 1.0, .06), (0, -.32, .92), ky, G, .01); box((W-.1, .05, .90), (0, -.78, .02), kt, G, .01); [box((.34, .03, .84), (-W/2+.28+.38*i, -.815, .05), mat(('#A67748', '#936238')[i % 2], .8), G, .008) for i in range(8)]
    box((W, .5, .06), (0, .42, 1.34), ky, G, .01); box((W-.2, .05, .40), (0, .20, .96), kt, G, 0); box((W+.1, .06, 2.6), (0, 1.02, .6), mat('#7A5A3E', .85), G, 0)
    box((2.46, .07, .62), (0, -.62, 4.22), mat('#F7F1E4', .6), G, .03); box((2.34, .07, .50), (0, -.66, 4.28), mat(warna, .5, 0, .2), G, .02); text(judul, .27, (0, -.705, 4.435), mat('#FFFFFF', .5, emit=.15), G, depth=.012, bevel=.001); [box((.07, .07, .95), (x, -.55, 3.55), kt, G, .005) for x in (-.9, .9)]; lampu_gantung(G, -.75, -.25, 2.72); lampu_gantung(G, .75, -.25, 2.72)
    X = (-1.05, 0, 1.05); ps = lambda i, n, **k: peti(G, X[i], -.42, .99, n, **k); pb = lambda i, n, **k: peti(G, X[i], .40, 1.42, n, **k)
    if jenis == 'sayur':
        ps(0, 'tomat'); ps(1, 'wortel', kol=3, bar=5, acak=24); ps(2, 'cabai', kol=6, bar=4); pb(0, 'kol', kol=3, bar=2, lapis=1, s=.86); pb(2, 'terong', kol=2, bar=5, acak=24)
        for i in range(5): taruh('sawi', (-.42+.21*i, .36+.05*(i % 2), 1.42), G, (-12, 0, R_.uniform(-20, 20)), 1.05)
        for x, t in ((-1.05, '8rb'), (0, '10rb'), (1.05, '35rb')): tag(G, x, -.80, 1.22, t)
    elif jenis == 'buah':
        ps(0, 'jeruk', kol=5, bar=3); ps(1, 'apel', kol=5, bar=3); ps(2, 'mangga', kol=4, bar=2, acak=40); [taruh('nanas', (-1.35+.30*i, .38, 1.40), G, (0, 0, 60*i), 1) for i in range(4)]; [taruh('durian', (.12+.40*i, .40, 1.40), G, (0, 0, 70*i), .95) for i in range(4)]; [taruh('pisang', (x, -.62, 2.92), G, (0, 0, 20*x), 1.05) for x in (-1.25, -.35, .35, 1.25)]
        for i, (x, y) in enumerate(((-1.2, -1.35), (-.68, -1.42), (-.94, -1.30))): taruh('semangka', (x, y, .0 if i < 2 else .36), G, (0, 0, 60+40*i), 1)
        g = taruh('potongan', (-.10, -1.30, .24), G, (-14, 0, 10), 1); [tag(G, x, -.80, 1.22, t) for x, t in ((-1.05, '20rb'), (0, '30rb'), (1.05, '15rb'))]
    elif jenis == 'ikan':
        es = mat('#E6F3FA', .15, 0, .6); g = empty((0, -.36, .98), parent=G); g.rotation_euler[0] = math.radians(12); box((W-.12, .92, .10), (0, 0, 0), mat('#D9DDE2', .25, .8), g, .01)
        for i in range(420): o = box((.055, .055, .05), (R_.uniform(-1.48, 1.48), R_.uniform(-.42, .42), .09+R_.uniform(0, .03)), es, g, 0, [R_.uniform(0, 90) for _ in range(3)])
        for i in range(13): [taruh('ikan' if (i//4+j) % 2 else 'ikanmerah', (-1.30+.215*i, -.20+.40*j, .19), g, (80, 0, 78+R_.uniform(-7, 7)), .86) for j in (0, 1)]
        [box((.85, .5, .42), (x, .42, 1.40), mat('#F4F6F7', .8), G, .03) for x in (-.95, .05, 1.05)]; [taruh('ikan', (x, -.72, 2.62), G, (0, -82, 90), 1.0) for x in (-1.1, -.8, .8, 1.1)]
    elif jenis == 'bumbu': ps(0, 'bawang', kol=8, bar=5); ps(1, 'bawangputih', kol=7, bar=5); ps(2, 'cabai', kol=6, bar=4); pb(0, 'timun', kol=2, bar=5, acak=20); pb(1, 'tomat'); pb(2, 'telur', kol=7, bar=5); [tag(G, x, -.80, 1.22, t) for x, t in ((-1.05, '30rb'), (0, '28rb'), (1.05, '35rb'))]
    elif jenis == 'sembako':
        for i in range(12): taruh('minyak', (-1.42+.19*i, .42+.02*(i % 2), 1.40), G); 
        for i in range(3): taruh('kaleng', (.98+.17*i, .42, 1.40), G); taruh('kaleng', (.98+.17*i, .42, 1.59), G)
        for i in range(12): [taruh('mi', (-1.40+.235*i, -.55+.22*j, .98), G, (-10, 0, 0)) for j in (0, 1)]
        for i in range(13): i in (5, 6, 7) or taruh('saset', (-1.44+.24*i, -.78, 2.86), G, (0, 0, R_.uniform(-14, 14)))
        for i, (c, x) in enumerate((('#F6F1E3', -1.05), ('#8A5A34', -.30), ('#E9C46A', .45), ('#F6F1E3', 1.18))):                # karung terbuka
            g = empty((x, -1.32, 0), R_.uniform(-20, 20), 1, G); N = 36; kr = kain('#E4D7B8', .9, 90, .3); C_ = [(.27, 0), (.31, .10), (.32, .32), (.29, .52), (.33, .58), (.30, .62), (.26, .54)]; vs = [(r*Co(2*pi*q/N)*(1+.03*S(q)), r*S(2*pi*q/N)*(1+.03*Co(q*1.7)), z) for r, z in C_ for q in range(N)]; mesh(vs, [(j*N+q, j*N+(q+1) % N, (j+1)*N+(q+1) % N, (j+1)*N+q) for j in range(6) for q in range(N)], kr, g, 180); ball(.28, (0, 0, .52), kain(c, .9, 40, .8), g, 4, (1, 1, .42))
    elif jenis == 'baju':
        for i in range(9):
            c = ('#D3222F', '#2F6FD0', '#F0A020', '#2E9B5B', '#8C4BE0', '#F3EBDD', '#E2447F', '#0F7F83', '#EE7A1E')[i]; x = -1.36+.34*i; g = empty((x, -.62 if i % 2 else -.50, 2.80), R_.uniform(-14, 14), .72, G); m = kain(c, .8, 200, .2); o = hull([(a*.20, b*.03, z) for a in (1, -1) for b in (1, -1) for z in (-.95, -.30)]+[(a*.24, b*.03, -.12) for a in (1, -1) for b in (1, -1)]+[(a*.09, b*.02, -.05) for a in (1, -1) for b in (1, -1)], m, g, .02); [hull([(a*.20, b*.03, -.13) for b in (1, -1)]+[(a*.38, b*.025, -.42) for b in (1, -1)]+[(a*.27, b*.025, -.48) for b in (1, -1)]+[(a*.18, b*.03, -.34) for b in (1, -1)], m, g, .015) for a in (1, -1)]; selang([Vector((0, 0, -.06)), Vector((0, 0, .10))], [.01]*2, mat('#D9DDE2', .3, .8), g, 4)
        selang([Vector((-1.55, -.56, 2.88)), Vector((1.55, -.56, 2.88))], [.02]*2, mat('#D9DDE2', .3, .8), G, 6)
        for i in range(18): x, k = -1.3+.52*(i % 6), i//6; box((.46, .34, .075), (x, -.42, .98+.08*k), mat(('#D3222F', '#F3EBDD', '#2F6FD0', '#F0A020', '#2E9B5B', '#E2447F')[(i+k*2) % 6], .85), G, .025)
        [box((.60, .36, .09), (-1.2+.8*(i % 4), .42, 1.40+.095*(i//4)), mat(('#7A2340', '#33415E', '#C98A4A', '#0F7F83')[(i*3+i//4) % 4], .85), G, .03) for i in range(12)]
    if jenis in ('sayur', 'buah', 'ikan', 'bumbu'): timbangan(G, 1.32 if jenis != 'ikan' else -.45, .40, 1.40 if jenis != 'ikan' else 1.82) if jenis == 'ikan' else None
    return G
def gerobak(loc, rot):
    G = empty(loc, rot); b, p = mat('#2F6FD0', .4, 0, .3), mat('#F7F1E4', .5); box((1.9, .95, .85), (0, 0, .55), b, G, .03); box((1.96, 1.0, .08), (0, 0, 1.38), p, G, .02); [box((.06, .06, 1.35), (sx*.90, sy*.43, 1.42), p, G, 0) for sx in (1, -1) for sy in (1, -1)]; box((2.3, 1.3, .08), (0, 0, 2.75), mat('#D3222F', .45), G, .03); box((1.7, .03, .38), (0, -.485, .80), p, G, .02); text('BAKSO', .27, (0, -.51, .90), mat('#D3222F', .5), G, depth=.008, bevel=.001); tegak_ = box((1.74, .02, .75), (0, -.44, 1.46), mat('#DCEBF2', .05, 0, .5, 0, .9), G, 0)
    cyl(.30, .42, (.45, .05, 1.46), mat('#C9CED6', .22, .9), G, .01, n=36); cyl(.31, .04, (.45, .05, 1.88), mat('#C9CED6', .22, .9), G, .01, n=36); ball(.05, (.45, .05, 1.95), mat('#17181D', .4), G, 3); [cyl(.10, .06, (-.55+.02*(i % 2), .0, 1.46+.055*i), mat('#F4F6F7', .25, 0, .6), G, 0, n=24, r2=.13) for i in range(7)]; [cyl(.05, .26, (-.15+.14*i, -.18, 1.46), mat(('#C8202B', '#2A1712', '#EE7A1E')[i], .3, 0, .4), G, .01, n=16) for i in range(3)]
    for sx in (1, -1): g = empty((sx*.99, .1, .42), parent=G); tube([(0, .38*Co(2*pi*i/24), .38*S(2*pi*i/24)) for i in range(24)], .035, mat('#17181D', .8), g, True); [selang([Vector((0, 0, 0)), Vector((0, .36*Co(a), .36*S(a)))], [.010]*2, mat('#D9DDE2', .3, .8), g, 4) for a in (pi/6*i for i in range(12))]
    asap((.45, -.05, 2.45), .45, .55, '#FFFFFF', G, .55)
def asap(loc, w, h, col, G, k): o = mesh([(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], kabut(col, k, 2.2, .55, 2), G); o.location = loc; o.scale = (w, 1, h); o.visible_shadow = False
def kucing(loc, rot):
    """kucing oren menunggu ikan"""
    G = empty(loc, rot, 1.15); o, p, h = mat('#E8903A', .85), mat('#FBF1E0', .85), mat('#1A1210', .3); ball(.20, (0, .06, .22), o, G, 4, (.85, 1, 1.15)); ball(.12, (0, -.09, .24), p, G, 3, (.8, .6, 1.2)); ball(.155, (0, -.06, .54), o, G, 4, (1.08, .95, .92)); ball(.06, (0, -.19, .50), p, G, 3, (1.2, .7, .8)); ball(.016, (0, -.235, .525), mat('#E0707A', .4), G, 2)
    for s in (1, -1): hull([(s*.05, -.05, .64), (s*.15, -.05, .60), (s*.10, .0, .62), (s*.125, -.06, .76)], o, G, .008); ball(.030, (s*.062, -.188, .565), h, G, 3, (.8, .5, 1.1)); ball(.009, (s*.054, -.205, .578), mat('#FFFFFF', .2, emit=1), G, 2); ball(.055, (s*.08, -.17, .045), p, G, 3, (.9, 1.3, .8))
    selang(catmull([(.08, .2, .07), (.28, .22, .06), (.36, .06, .10), (.32, -.05, .22)], 6), [.042]*19, o, G, 6); [tube([(.15*Co(a)*1.05, -.06+.0, .54+.142*S(a)), (.13*Co(a), .04, .54+.13*S(a))], .012, mat('#B8641F', .85), G) for a in (1.2, 1.57, 1.94)]
def langit_pagi():
    m = bpy.data.materials.new('langit'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); L = t.links.new; g = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); n = N.new('ShaderNodeTexNoise'); mp = N.new('ShaderNodeMapping'); r2 = N.new('ShaderNodeMapRange'); mx = N.new('ShaderNodeMixRGB'); e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); L(g.outputs['Generated'], sx.inputs[0]); L(sx.outputs[2], r.inputs[0]); c = r.color_ramp; c.elements[0].color = (*lin('#FFE2B0'), 1); c.elements[1].color = (*lin('#4C9BE0'), 1); c.elements.new(.35).color = (*lin('#A9D6F2'), 1)
    mp.inputs['Scale'].default_value = (5, 1, 7); n.inputs['Scale'].default_value = 1.4; n.inputs['Detail'].default_value = 7; L(g.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); L(n.outputs[0], r2.inputs[0])
    for i, q in ((1, .50), (2, .66), (3, 0), (4, .9)): r2.inputs[i].default_value = q
    L(r2.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[1]); mx.inputs[2].default_value = (1, .97, .92, 1); L(mx.outputs[0], e.inputs[0]); L(e.outputs[0], o.inputs[0]); q = mesh([(-95, 60, -4), (95, 60, -4), (95, 60, 46), (-95, 60, 46)], [(0, 1, 2, 3)], m); q.visible_shadow = False
def ruko(x, y, w, h, c, sg):
    G = empty((x, y, 0)); box((w, 5, h), (0, 2.5, 0), mat(c, .85), G, .03); box((w+.3, .5, .2), (0, 0, h), mat('#F7F1E4', .7), G, .03)
    for i in range(int(w//1.3)): X = -w/2+.75+1.3*i; [(box((.86, .06, 1.1), (X, -.02, z), mat('#F7F1E4', .6), G, .01), box((.72, .06, .96), (X, -.05, z+.07), mat('#4B6B82', .15, 0, .6), G, 0)) for z in (4.0, 6.0) if z+1.3 < h]
    pg = mat('#8C949E', .45, .6)                                                             # lantai dasar: pintu gulung, papan toko, AC, pipa
    for X, L_ in ((-w*.24, w*.40), (w*.24, w*.40)): box((L_+.14, .05, 2.62), (X, -.02, 0), mat('#5B636D', .6), G, .01); [box((L_, .05, .105), (X, -.06, .04+.125*q), pg, G, .012) for q in range(20)]
    box((w*.7, .10, .62), (0, -.06, 3.52), mat(('#2F6FD0', '#D3222F')[sg], .45, 0, .3), G, .03); text(('TOKO JAYA', 'WARUNG KITA')[sg], .34, (0, -.125, 3.72), mat('#FFFFFF', .4, emit=.2), G, depth=.01, bevel=.001)
    for X, z in ((-w*.30, 5.45), (w*.30, 5.45)): box((.62, .32, .44), (X, -.18, z), mat('#E9ECEF', .5), G, .03); cyl(.16, .01, (X-.08, -.345, z+.22), mat('#6F7780', .6), G, 0, (90, 0, 0), 24)
    cyl(.05, h-.2, (w/2-.18, -.06, 0), mat('#C9B79A', .7), G, 0, n=12); box((w, .06, .5), (0, -.02, 0), mat('#8A6F5C', .9), G, .01)
    hull([(a*w/2, b, z) for a in (1, -1) for b, z in ((-1.1, 3.0), (.1, 3.45), (.1, 3.35), (-1.1, 2.92))], mat(('#C6492F', '#2E8B57')[sg], .6, .2), G, .01)
def pohon(loc, s=1, seed=0):
    G = empty(loc, seed*50, s); R = random.Random(seed); cyl(.28, 3.4, (0, 0, 0), mat('#6B4A30', .9), G, 0, n=16, r2=.18)
    for i in range(16):
        a, e = i*2.4, asin(-.35+1.3*i/15); r = R.uniform(1.0, 1.45); o = ball(r, (1.5*Co(e)*Co(a), 1.5*Co(e)*S(a), 4.7+1.35*S(e)), mat(('#3F8F45', '#57A54A', '#6FB653')[i % 3], .85), G, 5)
        for v in o.data.vertices: d = v.co.normalized(); v.co = d*r*(1+.16*noise.noise(d*3+Vector((seed, i, 0)))+.13*noise.noise(d*8+Vector((i, 0, seed)))+.07*noise.noise(d*19))
def pasar(mobil=True, penjual=True):
    langit_pagi(); _P.clear(); R = random.Random(8)
    lt = bpy.data.materials.new('lantai'); lt.use_nodes = True; t = lt.node_tree; b = t.nodes['Principled BSDF'].inputs; g = t.nodes.new('ShaderNodeTexCoord'); n = t.nodes.new('ShaderNodeTexNoise'); r = t.nodes.new('ShaderNodeValToRGB'); mr = t.nodes.new('ShaderNodeMapRange'); n.inputs['Scale'].default_value = .45; n.inputs['Detail'].default_value = 6; L = t.links.new; L(g.outputs['Object'], n.inputs['Vector']); L(n.outputs[0], r.inputs[0]); L(n.outputs[0], mr.inputs[0]); r.color_ramp.elements[0].position = .40; r.color_ramp.elements[0].color = (*lin('#6F665C'), 1); r.color_ramp.elements[1].position = .56; r.color_ramp.elements[1].color = (*lin('#B3A797'), 1); L(r.outputs[0], b['Base Color'])
    for i, q in ((1, .40), (2, .50), (3, .06), (4, .75)): mr.inputs[i].default_value = q
    L(mr.outputs[0], b['Roughness']); bidang(-40, 40, -20, 60, 0, lt); [box((.03, 60, .004), (x, 15, 0), mat('#7E7468', .9), None, 0) for x in (-3.2, -1.6, 0, 1.6, 3.2)]; [box((12, .03, .004), (0, y, 0), mat('#7E7468', .9), None, 0) for y in range(-8, 40, 2)]
    K = (('sayur', '#2E9B5B', 'SAYUR SEGAR'), ('buah', '#EE7A1E', 'BUAH MANIS'), ('bumbu', '#D3222F', 'BUMBU DAPUR'), ('ikan', '#2F6FD0', 'IKAN SEGAR'), ('sembako', '#F0A020', 'SEMBAKO'), ('baju', '#E2447F', 'BAJU MURAH'))
    for i, (j, c, t_) in enumerate(K): sg = -1 if i % 2 == 0 else 1; kios((sg*(3.75+.12*(i//2)), .9+3.5*(i//2), 0), -sg*44, j, c, t_)
    for i, (j, c, t_) in enumerate((('buah', '#8C4BE0', 'BUAH LOKAL'), ('sayur', '#0F7F83', 'SAYUR BU TINI'))): sg = -1 if i % 2 == 0 else 1; kios((sg*4.2, 11.6, 0), -sg*44, j, c, t_)
    if penjual:
        for x, y, rt, gy, m, p in ((-4.42, 1.55, 40, 'rahmat', 'tawa', dict(ki=(-.45, -.3, 1.25), siku_ki=(-.6, 0, -1), bentuk_ki='buka')), (4.42, 1.55, -40, 'menor', 'senyum', dict(mata='buka')), (4.55, 5.05, -40, 'hendra', 'senyum', dict())): (Tokoh(gy, (x, y, .10), rt, 1.32) if gy != 'menor' else __import__('menor').Menor((x, y, .10), rt, 1.36)).pose(mulut=m, **p)
    gerobak((-1.9, 15.2, 0), 8); kucing((2.35, -.35, 0), 28)
    if mobil:
        unit('granmax', (1.9, 17.5, .02), -28, 1.38)
        for i in range(9): g = peti(None, 1.3+.35*(i % 3), 19.2+.7*(i//3), 1.75, ('jeruk', 'tomat', 'apel')[i % 3], kol=5, bar=3, lapis=1, miring=0) if i < 0 else None
    for i, (x, y, c) in enumerate(((3.1, -1.7, '#2F6FD0'), (-3.2, -1.9, '#D3222F'), (3.0, 9.8, '#2E9B5B'))): peti(None, x, y, .0, ('jeruk', 'tomat', 'kol')[i], kol=(5, 6, 3)[i], bar=(3, 4, 2)[i], lapis=1, miring=0, plastik=c, s=(1, 1, .86)[i]); i < 2 and peti(None, x+(.12 if x > 0 else -.12), y+.72, .0, ('mangga', 'terong')[i], kol=(4, 2)[i], bar=(2, 5)[i], lapis=1, miring=0, plastik=c, acak=30)
    # gapura
    m = mat('#2E8B57', .5, 0, .2); em = mat('#F0A020', .4, 0, .3); [(box((.7, .7, 5.6), (sg*4.6, 19, 0), m, None, .04), box((.86, .86, .22), (sg*4.6, 19, 5.6), em, None, .03), hull([(sg*4.6+a*.42, 19+b*.42, 5.82) for a in (1, -1) for b in (1, -1)]+[(sg*4.6, 19, 6.7)], m, None, .02)) for sg in (1, -1)]
    box((9.0, .4, 1.5), (0, 19, 5.0), m, None, .05); box((8.6, .1, 1.2), (0, 18.8, 5.15), mat('#F7F1E4', .5), None, .03); text('PASAR RAKYAT', .86, (0, 18.72, 5.46), mat('#D3222F', .5, emit=.1), None, depth=.03, bevel=.004); hull([(a*3.2, 19+b*.2, 6.5) for a in (1, -1) for b in (1, -1)]+[(0, 19+b*.2, 7.5) for b in (1, -1)], em, None, .03)
    for i, (x, w, h, c) in enumerate(((-9.0, 5.5, 8.2, '#E9C99A'), (9.0, 5.5, 9.0, '#B9D6C4'), (-9.6, 5, 7.4, '#D9A79A'), (9.6, 5, 7.8, '#EAD9A8'))): ruko(x, 3+9*(i//2), w, h, c, i % 2)
    for i in range(7): ruko(-15+5*i, 32+(i % 2), 5, 6.5+(i*2.3) % 3, ('#E9C99A', '#B9D6C4', '#D9A79A', '#EAD9A8', '#C7CFE0')[i % 5], i % 2)
    for i in range(6): pohon((-13+5.2*i, 29, 0), 1.0+.12*(i % 3), i)
    # bendera segitiga dan lampu melintang
    for q, (y, z) in enumerate(((3.4, 6.5), (9.0, 7.6))):
        P = [Vector((-6+12*i/24, y+(.8 if q % 2 else -.8)*(i/24-.5), z-.75*S(pi*i/24)+(.4 if q % 2 else 0)*i/24)) for i in range(25)]; selang(P, [.012]*25, mat('#3A3D47', .6), None, 4)
        for i in range(1, 24): p = P[i]; c = ('#D3222F', '#F0A020', '#2E9B5B', '#2F6FD0', '#E2447F')[i % 5]; mesh([p+Vector((-.17, 0, 0)), p+Vector((.17, 0, 0)), p+Vector((0, .03*(-1)**i, -.40))], [(0, 1, 2)], mat(c, .8), None)
    for x, y in ((-.9, 1.6), (1.2, 4.4), (-1.6, 6.0), (.8, 8.8), (2.0, 2.6), (-2.2, 3.4)): p = [(x+R.uniform(-.12, .12), y+R.uniform(-.1, .1), .012+.004*k) for k in range(5)]; mesh(p, [(0, 1, 2, 3, 4)], mat(('#5E9A45', '#C9B27A')[int(x > 0)], .8), None)
    return lambda t: None
def cahaya_pasar():
    dunia_('#CFE3F7', .60); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.6; l.color = lin('#FFD9A0'); l.angle = math.radians(2.5); o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector((4.2, 4.6, -7.5)).to_track_quat('-Z', 'Y').to_euler(); lampu_area((-2, -8, 5), 5, 220, '#FFF1DE', (0, 1, 1.8)); bpy.context.scene.view_settings.exposure = -.15
def brosur(G, p, rot, s=1):
    g = empty(p, 0, s, G); g.rotation_euler = [math.radians(a) for a in rot]; [box((.36, .008, .50), (.006*i, .010*i, .004*i), mat('#FFFFFF', .5), g, 0, (0, 1.5*i, 0)) for i in range(4)]; box((.345, .004, .485), (0, -.007, .008), mat('#2F9BE0', .4, 0, .3), g, 0); box((.345, .004, .13), (0, -.010, .34), mat('#F0A020', .4, 0, .3), g, 0); text('PROMO', .085, (0, -.014, .375), mat('#D3222F', .4), g, depth=.002, bevel=0); [box((.10, .004, .055), (-.11+.11*i, -.010, .06), mat(('#D3222F', '#FFFFFF', '#17181D')[i], .4), g, .01) for i in range(3)]; hull([(x*.13, -.012+y, z) for y in (0, .004) for x, z in ((-1, .17), (1, .17), (1, .21), (.5, .27), (-.4, .27), (-1, .22))], mat('#D3222F', .3, 0, .6), g, 0)
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[1]) if len(A) > 1 else 1080; spp = int(A[2]) if len(A) > 2 else 40; v = A[3] if len(A) > 3 else 'lebar'; os.makedirs(A[0], exist_ok=True); reset(); pasar(); cahaya_pasar(); camera(*KAM_PASAR[v])
    if v == 'tegak':
        D = Tokoh('dio', (0, -1.0, 0), 4, 1.5); D.pose(ki=(-.56, -.16, 1.42), siku_ki=(-.4, 0, -1), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.30, -.42, 1.00), siku_ka=(1, .25, -.4), mulut='tawa', kepala_rot=(0, -4, 6), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); brosur(D.badan, (.33, -.53, .80), (-14, 0, -6), .86); lampu_area((-4, -6, 5), 2.2, 240, '#FFE2BC', (0, -1, 2)); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((0, -1.3, 2)); c.dof.aperture_fstop = .7
    render(os.path.abspath(f'{A[0]}/pasar_{v}.png'), w, w*9//16 if v == 'lebar' else w*16//9, spp)
