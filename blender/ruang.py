"""Set detail dealer Daihatsu: showroom (dalam), marketing (ruang tim sales), depan (muka gedung).
Acuan: foto showroom Astra Daihatsu Balikpapan (pita merah + logo, kaca berbingkai perak, balok kaca dengan jendela merah,
plafon putih berlampu bulat + lekuk cahaya kuning, lantai granit abu + kayu, tangga). Ruang marketing: isi umum ruang tim sales dealer.
python ruang.py <folder> showroom,marketing,depan [lebar] [sampel] [tegak|lebar]
Titik (0,0,0) = tempat tokoh berdiri, kamera dari -Y, sama dengan adegan seri_sales.py. Semua fungsi set mengembalikan gerak(t)."""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from latar import *
def unit(nama, loc, rot=0, s=1.38):
    """mobil detail dari mobil_<nama>.py; kalau belum ada, pakai car() sederhana"""
    try: return getattr(__import__('mobil_'+nama), nama)(loc, rot, s)
    except ModuleNotFoundError: return car(loc, rot, s, dict(ayla='red', sigra='white', granmax='#1B1D21', rocky='#EDB81C')[nama], plate=nama.upper())
MERAH, PERAK, GRANIT, PUTIH = '#D3122E', '#C3C9D0', '#CFCEC9', '#F4F3EF'
D_ = 'M40.3,25c22.8,0,54.8,2.2,70,8.3c1.4,0.6,2.5,1.1,2.5,2.1c0,1.4-3.1,2.4-6,3.3c-11.2,3.5-31.3,7.6-60.7,9.7L18.8,21.3c-2.7,0.1-4.9,0.1-6.5,0.2l28.2,28.2l-7.6,11.1c45.5-7.2,66.1-14.4,75.3-18.6c2-0.9,7.6-3.4,7.6-6.7c0-2-1.9-3.2-4.4-4.3c-9.4-4-25.1-6.7-40.7-8c-16.1-1.6-37.7-2-49.6-1.9l25.4,25.4c5-0.4,9.7-0.8,14.2-1.3L40.3,25z'
def _jalur(d, n=10):
    """jalur logo -> titik"""
    P = []; x = y = 0
    for c, a in re.findall(r'([McLlCz])([^McLlCz]*)', d):
        v = [float(q) for q in re.findall(r'-?\d*\.?\d+', a)]
        if c in 'ML': x, y = v; P.append((x, y))
        elif c == 'l': x += v[0]; y += v[1]; P.append((x, y))
        elif c == 'c':
            for i in range(0, len(v), 6):
                q = [(x, y)]+[(x+v[i+k], y+v[i+k+1]) for k in (0, 2, 4)]
                for j in range(1, n+1): t = j/n; w = ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3); P.append(tuple(sum(a*b[e] for a, b in zip(w, q)) for e in (0, 1)))
                x, y = q[3]
    return P
def logo(loc, h, parent=None, rot=0, latar=MERAH, isi='white', nyala=0):
    """lambang D pada kotak merah, menghadap -Y; h = tinggi kotak"""
    G = empty(loc, rot, h/70, parent)
    if latar: box((119, 3, 70), (0, 0, -35), mat(latar, .35, 0, .5), G, 0)
    cu = bpy.data.curves.new('logo', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = 1.2; P = _jalur(D_); P = P[:-1] if P[0] == P[-1] else P
    sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u = True
    for q, (x, y) in zip(sp.points, P): q.co = (x-63.8, 39.4-y, 0, 1)
    o = link('logo', cu, mat(isi, .4, emit=nyala), G); o.location = (0, -2.2, 0); o.rotation_euler = (pi/2, 0, 0); return G
def tanda(loc, h, parent=None, rot=0, isi='white', nyala=0):
    """lambang + tulisan DAIHATSU, mulai dari kiri"""
    G = empty(loc, rot, h, parent); logo((.85, -.03, 0), 1, G, 0, MERAH, isi, nyala); box((1.76, .03, 1.06), (.85, .0, -.53), mat('white', .4), G, 0)
    text('DAIHATSU', .92, (1.95, -.02, -.33), mat(isi, .4, emit=nyala), G, depth=.03, bevel=.004, align='LEFT'); return G
def bidang(x0, x1, y0, y1, z, m): return mesh([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m)
def tegak(x0, x1, z0, z1, y, m): return mesh([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)], m)
def kayu_(x0, x1, y0, y1, z, seed=3, lebar=.3, warna=('#A9805A', '#B58C66', '#9C744F', '#C09A74')):
    """lantai papan kayu"""
    R = random.Random(seed); y = y0
    while y < y1-.01:
        x = x0-R.uniform(0, 1.6)
        while x < x1:
            p = R.uniform(1.3, 2.2); a, b = max(x, x0), min(x+p, x1)
            if b-a > .05: box((b-a-.012, lebar-.012, .02), ((a+b)/2, y+lebar/2, z), mat(R.choice(warna), .42, 0, .25), None, 0)
            x += p
        y += lebar
def kaca(x0, x1, z0, z1, y, n, palang=(), sisi=None, tebal=.09):
    """dinding kaca berbingkai perak; sisi = x bila dinding samping (x0..x1 lalu dibaca sebagai y)"""
    r = mat(PERAK, .3, .6, .3); g = mat('#E3F1F6', .03, 0, 0, 0, .96)
    def b(a0, a1, h0, h1, t):
        c = ((a0+a1)/2, y) if sisi is None else (sisi, (a0+a1)/2); s = (a1-a0, t) if sisi is None else (t, a1-a0); box((*s, h1-h0), (*c, h0), r, None, .008)
    v = [(a, y, z) if sisi is None else (sisi, a, z) for a, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]; o = mesh(v, [(0, 1, 2, 3)], g); o.visible_shadow = False
    for i in range(n+1): a = x0+(x1-x0)*i/n; b(a-tebal/2, a+tebal/2, z0, z1, .20)
    for z in (z0, z1-tebal, *palang): b(x0, x1, z, z+tebal, .14)
def lampu_bulat(P, z, r=.17, kuat=5):
    for x, y in P: cyl(r*1.18, .03, (x, y, z-.03), mat('white', .4), None, .008, n=32); cyl(r, .012, (x, y, z-.042), mat('#FFF6E4', .5, emit=kuat), None, 0, n=32)
def lampu_area(loc, ukuran, e, warna='#FFF4E2', ke=None):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.color = lin(warna); l.size = ukuran; o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc
    if ke: o.rotation_euler = (Vector(ke)-o.location).to_track_quat('-Z', 'Y').to_euler()
    return o
def ac_kaset(x, y, z):
    G = empty((x, y, z)); box((1.5, 1.5, .06), (0, 0, -.06), mat('white', .5), G, .02); box((.86, .86, .02), (0, 0, -.075), mat('#DADDE0', .6), G, 0)
    for i in range(9): box((.8, .03, .02), (0, -.36+.09*i, -.09), mat('#B9BEC4', .6), G, 0)
    for a in range(4): q = empty((0, 0, 0), 90*a, 1, G); box((1.0, .11, .015), (0, -.58, -.072), mat('#8D949C', .6), q, 0); box((1.0, .07, .02), (0, -.60, -.085), mat('white', .5), q, 0, (18, 0, 0))
def ac_split(loc): G = empty(loc); hull([(x, y, z) for x in (-.95, .95) for y, z in ((0, 0), (0, .56), (-.36, .52), (-.40, .16), (-.24, 0))], mat('white', .35, 0, .3), G, .03); box((1.7, .02, .05), (0, -.33, .06), mat('#6F7780', .5), G, 0, (38, 0, 0)); box((.10, .01, .03), (.72, -.415, .26), mat('#35C26A', emit=1.5), G, 0)
def gantung(x, y, z, p=1.3):
    """lampu gantung sangkar hitam"""
    G = empty((x, y, z-p)); k = mat('#15171B', .4, .4); cyl(.012, p-.3, (0, 0, .3), k, G, 0, n=8); cyl(.07, .12, (0, 0, .2), k, G, .01, n=20); ball(.10, (0, 0, .06), mat('#FFCF80', .4, emit=7), G, 3, (1, 1, 1.25))
    for i in range(8): a = pi*i/4; tube([(.05*Co(a), .05*S(a), .22), (.19*Co(a), .19*S(a), .02), (.13*Co(a), .13*S(a), -.16)], .007, k, G)
    for q, h in ((.19, .02), (.13, -.16)): tube([(q*Co(pi*i/8), q*S(pi*i/8), h) for i in range(16)], .008, k, G, True)
def sofa(loc, rot=0, w=1.9, col='#9A9D9F'):
    G = empty(loc, rot); m = mat(col, .85); box((w, .85, .30), (0, 0, .16), m, G, .06); box((w, .26, .78), (0, .33, .18), m, G, .08)
    for sg in (-1, 1): box((.20, .85, .52), (sg*(w/2-.02), 0, .16), m, G, .07); [cyl(.03, .16, (sg*(w/2-.12), y, 0), mat('#8A5F38', .5), G, 0, n=14, r2=.04) for y in (-.32, .32)]
    n = round((w-.3)/.75)
    for i in range(n): x = -(w-.42)/2+(w-.42)*(i+.5)/n; box(((w-.42)/n-.03, .60, .17), (x, -.10, .44), mat(col, .85), G, .06)
    box((.40, .14, .38), (-w/2+.42, .10, .62), mat(MERAH, .8), G, .06, (-16, 0, 8)); return G
def kursi_kantor(loc, rot=0, col='#23272F', s=1):
    G = empty(loc, rot, s); k = mat(col, .8); h = mat('#15171B', .5)
    for i in range(5): a = 2*pi*i/5; selang([Vector((0, 0, .13)), Vector((.17*Co(a), .17*S(a), .11)), Vector((.32*Co(a), .32*S(a), .07))], [.032, .028, .020], h, G); ball(.045, (.32*Co(a), .32*S(a), .045), h, G, 2)
    cyl(.035, .42, (0, 0, .12), mat('grey', .2, .9), G, 0, n=16); box((.62, .60, .12), (0, 0, .54), k, G, .05); hull([(x, y, z) for x in (-.27, .27) for y, z in ((.27, .78), (.33, .78), (.37, 1.42), (.31, 1.42))], k, G, .05); box((.10, .04, .3), (0, .31, .58), h, G, .01)
    for sg in (-1, 1): box((.04, .05, .22), (sg*.33, .02, .60), h, G, .01); box((.07, .34, .04), (sg*.33, .0, .82), h, G, .015)
    return G
def bendera_lantai(loc, rot, judul, sub, warna=MERAH, gambar=None):
    """x-banner"""
    G = empty(loc, rot); box((.86, .30, .08), (0, 0, 0), mat(PERAK, .3, .8), G, .02); box((.80, .012, 1.95), (0, 0, .08), mat('white', .55), G, 0); box((.80, .014, 1.05), (0, -.004, .98), mat(warna, .55), G, 0); box((.86, .04, .04), (0, 0, 2.02), mat(PERAK, .3, .8), G, .01)
    for i, t in enumerate(judul): text(t, .185 if len(t) < 7 else .15, (0, -.016, 1.70-.21*i), mat('white', .5), G, depth=.002, bevel=0)
    for i, t in enumerate(sub): text(t, .085, (0, -.016, .30-.12*i), mat('ink', .5), G, depth=.002, bevel=0)
    if gambar: siluet((0, -.02, .52), .62, gambar, G)
    logo((0, -.012, 1.90), .13, G, 0, 'white', MERAH); return G
def siluet(loc, w, warna, parent, bak=False):
    """gambar mobil datar untuk poster"""
    G = empty(loc, 0, w, parent); P = [(-.5, .0), (-.5, .17), (-.47, .24), (-.40, .355), (-.33, .375), (.06, .375), (.24, .235), (.44, .185), (.5, .12), (.5, .0)] if not bak else [(-.5, .02), (-.5, .19), (.10, .19), (.10, .40), (.36, .40), (.47, .20), (.5, .16), (.5, .02)]
    mesh([(x, 0, z) for x, z in P], [tuple(range(len(P)))], mat(warna, .5), G); J = [(-.42, .235), (-.36, .335), (-.13, .345), (-.13, .235)], [(-.10, .235), (-.10, .345), (.045, .345), (.18, .235)]
    for q in (J if not bak else [[(.15, .22), (.15, .37), (.33, .37), (.41, .22)]]): mesh([(x, -.004, z) for x, z in q], [tuple(range(len(q)))], mat('#26313F', .2, 0, .5), G)
    for x in (-.30, .31): cyl(.088, .006, (x, -.004, 0), mat('#1B1D21', .6), G, 0, (90, 0, 0), 28); cyl(.05, .006, (x, -.010, 0), mat('#C9CFD6', .4), G, 0, (90, 0, 0), 20)
    box((.05, .004, .035), (.46, -.006, .12), mat('white', emit=.5), G, 0); return G
def poster(loc, nama, warna, latar, w=1.1, h=1.5, bak=False, rot=0, parent=None):
    G = empty(loc, rot, 1, parent); box((w, .05, h), (0, 0, -h/2), mat('#2A2D33', .4), G, .01); box((w-.08, .02, h-.08), (0, -.02, -h/2+.04), mat(latar, .6), G, 0)
    text(nama, min(.26, 1.25*w/len(nama)), (0, -.034, h*.24), mat('white', .5), G, depth=.003, bevel=0); siluet((0, -.036, -h*.20), w*.80, warna, G, bak); box((w-.08, .006, .10), (0, -.032, -h/2+.04), mat('white', .5), G, 0); text('DAIHATSU', .062, (0, -.037, -h/2+.068), mat(MERAH), G, depth=.002, bevel=0); return G
def dispenser(loc):
    G = empty(loc); box((.46, .44, 1.05), (0, 0, 0), mat('white', .4, 0, .3), G, .04); box((.34, .02, .24), (0, -.22, .66), mat('#3A414B', .5), G, .01)
    for x, c in ((-.08, 'red'), (.08, '#2F6FD0')): cyl(.022, .07, (x, -.23, .80), mat(c, .4), G, 0, n=12)
    a = mat('#8CC8F0', .08, 0, .6, 0, .55); cyl(.10, .12, (0, 0, 1.05), a, G, 0, n=24, r2=.17); cyl(.185, .46, (0, 0, 1.17), a, G, .03); [cyl(.192, .03, (0, 0, 1.24+.12*i), a, G, .01) for i in range(3)]
def rak_brosur(loc, rot=0):
    G = empty(loc, rot); k = mat(PERAK, .3, .7)
    for sg in (-1, 1): box((.04, .30, 1.65), (sg*.40, 0, 0), k, G, .01)
    for j in range(4):
        box((.80, .16, .03), (0, -.04-.03*(3-j), .25+.36*j), k, G, .005)
        for i in range(3): c = ('red', '#F2C21E', '#2E3640', '#3975BB', 'white', '#35A05F')[(i+2*j) % 6]; box((.22, .05, .30), (-.255+.255*i, -.05-.03*(3-j), .28+.36*j), mat(c, .5), G, .004, (-14, 0, 0)); box((.16, .01, .06), (-.255+.255*i, -.135-.03*(3-j)+.05, .48+.36*j), mat('white', .5), G, 0, (-14, 0, 0))
def papan_mobil(loc, rot, nama):
    """papan nama model di samping mobil"""
    G = empty(loc, rot); cyl(.20, .03, (0, 0, 0), mat(PERAK, .25, .9), G, .008); cyl(.022, .92, (0, 0, .03), mat(PERAK, .25, .9), G, 0, n=16); P = empty((0, 0, .98), 0, 1, G); P.rotation_euler[0] = math.radians(-28)
    box((.66, .03, .46), (0, 0, -.12), mat('white', .4), P, .015); box((.66, .034, .14), (0, -.001, .20), mat(MERAH, .4), P, .01); text(nama, .11, (0, -.02, .23), mat('white', .4), P, depth=.002, bevel=0)
    for i, w in enumerate((.5, .42, .46, .3)): box((w, .004, .022), ((w-.5)/2, -.018, .13-.062*i), mat('#8C939D', .6), P, 0)
def tangga(x, y, n=11, w=1.7, z=0):
    """tangga naik ke arah +x dengan pegangan kayu"""
    for i in range(n): box((.36, w, .20*(i+1)), (x+.36*i, y, z), mat('#D9D7D1', .6), None, .01); box((.38, w+.02, .035), (x+.36*i-.01, y, z+.20*(i+1)), mat('#A9A59C', .5), None, .005)
    a = lambda i, h: (x+.36*i, y-w/2+.06, z+.20*(i+1)+h); tube([a(0, .95), a(n-1, .95)], .035, mat('#8A5A34', .4), None, False, False)
    for i in range(0, n, 2): cyl(.018, .95, a(i, 0), mat('#1D2026', .4, .5), None, 0, n=10)
def bunga(loc, s=1, parent=None, col=('#F4F0E6', '#E05A78', '#D3122E')):
    G = empty(loc, 0, s, parent); cyl(.10, .26, (0, 0, 0), mat('white', .2, 0, .6), G, .01, r2=.13); R = random.Random(5)
    for i in range(26): a = 2.4*i; q = .24*math.sqrt(i/26); ball(.055+.02*R.random(), (q*Co(a), q*S(a), .42+.14*(1-(q/.24)**2)), mat(col[i % 3] if i % 4 else '#4E9A57', .6), G, 2)

# ------------------------------------------------------------------ SHOWROOM
def showroom(mobil=True, plafon=True):
    X, Y0, Y1, H = 9, -9, 9, 6.7; put = mat(PUTIH, .8)
    # lantai granit besar mengilap + panggung kayu tempat mobil
    bidang(-30, 30, -30, 60, -.02, mat('#8E8D89', .8)); ubin(GRANIT, (-X, X), (Y0, Y1), 1.2, .018, .004); g = mat(GRANIT, .75).node_tree.nodes['Principled BSDF'].inputs; g['Roughness'].default_value = .14; g['Coat Weight'].default_value = .3
    kayu_(-3.0, 4.2, 1.0, 5.2, .005); [box((7.3, .05, .035), (.6, y, .0), mat(PERAK, .3, .8), None, .005) for y in (.98, 5.22)]; [box((.05, 4.3, .035), (x, 3.1, .0), mat(PERAK, .3, .8), None, .005) for x in (-3.03, 4.23)]
    # dinding belakang: kiri kaca, kanan dinding putih; samping kiri kaca, kanan putih + tangga
    kaca(-X, -1.35, .35, 4.0, Y1, 6, (2.55,)); box((X-1.35, .3, .35), (-(X+1.35)/2, Y1, 0), mat('#4A4C50', .7), None, .01); kaca(Y0, Y1, .35, 5.2, 0, 13, (2.55,), -X); box((.3, Y1-Y0, .35), (-X, 0, 0), mat('#4A4C50', .7), None, .01)
    box((X+1.35, .2, H), ((X-1.35)/2, Y1+.05, 0), put, None, 0); box((.2, Y1-Y0, H), (X, 0, 0), put, None, 0); box((.3, Y1-Y0, H-5.2), (-X, 0, 5.2), put, None, 0); box((2*X, .3, H-4.0), (0, Y1+.02, 4.0), put, None, 0)
    for x in (-1.2, 5.9): box((.62, .62, H), (x, Y1-.35, 0), mat('white', .7), None, .02); box((.66, .66, .16), (x, Y1-.35, 0), mat('#4A4C50', .6), None, .01)
    # pita merah + lambang, seperti di muka gedung
    box((2*X, .16, 1.02), (0, Y1-.22, 4.12), mat(MERAH, .35, 0, .5), None, .01); [box((2*X, .20, .09), (0, Y1-.22, z), mat('white', .4), None, .01) for z in (4.03, 5.14)]; tanda((.15, Y1-.36, 4.63), .66, nyala=.35)
    # plafon: panel putih, lampu bulat, lekuk cahaya kuning, AC kaset, lampu gantung
    if plafon:
        o = bidang(-X, X, Y0, Y1, H, mat('#F6F5F2', .9)); lampu_bulat([(x, y) for x in (-6.6, -4.2, -1.8, .6, 3.0, 5.4, 7.6) for y in (-3, -.4, 2.2, 4.8, 7.2) if not (abs(x-3) < .5 and y == 2.2)], H, .16, 6)
        L = [Vector((-X+18*u, 5.9-2.9*u-1.4*S(pi*u)*(1-u), H-.012)) for u in (i/60 for i in range(61))]; vs = []
        for i, p in enumerate(L): q = (L[min(60, i+1)]-L[max(0, i-1)]).normalized(); n = Vector((-q.y, q.x, 0)); w = .22+.42*S(pi*i/60); vs += [p-n*w, p+n*w]
        mesh(vs, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(60)], mat('#FFC65C', .6, emit=2.6)); ac_kaset(3.0, 2.2, H); ac_kaset(-5.4, 3.5, H)
        for x, y, p in ((2.1, 7.3, 1.9), (2.9, 7.3, 1.6), (3.7, 7.3, 1.9), (-6.3, .4, 2.0), (-5.3, .8, 2.3)): gantung(x, y, H, p)
    # resepsionis
    R = empty((2.95, 7.2, 0)); kotak_(3.0, 1.05, .75, mat('white', .3, 0, .4), R, (0, 0, 0)); box((3.12, .87, .07), (0, 0, 1.05), mat('#8A5F3C', .35, 0, .4), R, .02); box((3.02, .03, .20), (0, -.385, .12), mat(MERAH, .35, 0, .4), R, .005); [box((.012, .02, .78), (-1.4+.14*i, -.382, .32), mat('#DDD9D0', .5), R, 0) for i in range(21)]; tanda((-.86, -.42, .68), .28, R, isi='#20252C')
    box((.58, .05, .38), (-.7, .1, 1.24), mat('#1A1D22', .3), R, .015); box((.10, .10, .13), (-.7, .1, 1.12), mat('#1A1D22', .3), R, .01); logo((-.7, .07, 1.44), .14, R, 0, None, '#9AA2AC'); bunga((1.15, 0, 1.12), .85, R)
    box((.30, .22, .02), (.2, -.12, 1.12), mat('white', .5), R, 0, (0, 0, 12)); G = empty((.62, -.1, 1.12), 0, 1, R); box((.34, .03, .22), (0, 0, 0), mat('white', .3), G, .01, (-14, 0, 0)); text('INFO', .10, (0, -.045, .07), mat(MERAH), G, (76, 0, 0), .002, bevel=0)
    # dinding kanan belakang: TV promosi, poster, jam, rak brosur
    T = empty((3.0, Y1-.12, 2.95)); box((2.5, .08, 1.45), (0, 0, -.72), mat('#101216', .25, 0, .6), T, .02); box((2.38, .01, 1.33), (0, -.045, -.66), mat('#1F62B5', .3, emit=.7), T, 0); text('TEST DRIVE', .30, (0, -.056, .26), mat('white', emit=1), T, depth=.002, bevel=0); text('GRATIS, HARI INI!', .15, (0, -.056, .06), mat('#FFD23F', emit=1), T, depth=.002, bevel=0); siluet((0, -.056, -.50), 1.0, 'red', T)
    poster((7.4, Y1-.10, 2.35), 'SIGRA', '#EDEFF1', '#2E6FB5', 1.35, 1.9)
    rak_brosur((4.95, 8.25, 0), 0); pot((5.95, 7.6, 0), 1.25, 'white'); pot((-1.25, 7.55, 0), 1.15, 'white'); bendera_lantai((.45, 7.75, 0), -4, ('TUKAR', 'TAMBAH'), ('mobil lama jadi', 'mobil baru'), gambar='#E9B71A')
    # ruang tunggu ala kafe di kiri
    kayu_(-8.7, -4.4, -1.2, 2.4, .005, 8); sofa((-6.9, 1.95, .03), 0, 2.3); sofa((-8.2, .1, .03), 90, 1.7); sofa((-4.95, .1, .03), -90, 1.0, MERAH)
    cyl(.48, .05, (-6.5, .2, .44), mat('#A9805A', .4, 0, .3), None, .015); cyl(.04, .42, (-6.5, .2, .03), mat('#1D2026', .4, .5), None, 0); cyl(.26, .03, (-6.5, .2, .025), mat('#1D2026', .4, .5), None, .01)
    for x, y in ((-6.65, .12), (-6.3, .32)): cyl(.055, .09, (x, y, .49), mat('white', .3, 0, .5), None, .006, n=24, r2=.065); cyl(.055, .004, (x, y, .57), mat('#4A2A18', .3), None, 0, n=24)
    pot((-8.3, 2.9, 0), 1.3, 'white'); tangga(6.7, 6.2, 11); G = empty((7.9, Y1-.10, 3.6)); box((.62, .05, .24), (0, 0, 0), mat('#12A150', .5, emit=1.2), G, .01); text('EXIT', .17, (0, -.03, .06), mat('white', emit=1.5), G, depth=.002, bevel=0)
    # pemandangan luar: langit, pohon, gedung, pagar motif Dayak
    tegak(-34, 10, -2, 16, 26, mat('#BFDDF0', .9, emit=.75)); mesh([(-26, -14, -2), (-26, 28, -2), (-26, 28, 16), (-26, -14, 16)], [(0, 1, 2, 3)], mat('#BFDDF0', .9, emit=.75)); q = random.Random(4)
    for i in range(9): h = q.uniform(2.5, 5.5); box((1.9, 1.5, h), (-17+2.2*i, 22, 0), mat(('#A9BCCB', '#C2CFD9', '#93AABD')[i % 3], .8), None, 0)
    for x, y in ((-3.0, 13), (-5.6, 14.5), (-8.2, 13), (-12, 6), (-12.5, 1.5), (-12, -3)): tree((x, y, 0), 1.25)
    for i in range(5): box((1.3, 1.0, .5), (-15, -5+3.4*i, .05), mat(('white', 'grey', 'red')[i % 3], .3, 0, .5), None, .1)
    if mobil:
        unit('ayla', (.35, 3.1, .03), -38); papan_mobil((-2.6, 1.7, .02), 14, 'AYLA')
        unit('sigra', (-4.7, 5.9, .01), -24); papan_mobil((-2.35, 5.5, .01), 10, 'SIGRA'); unit('granmax', (6.3, 2.7, .01), -138); papan_mobil((4.75, .2, .01), -14, 'GRAN MAX')
    # dinding kanan: jalur merah, poster besar, tulisan
    box((.05, Y1-Y0, .34), (X-.12, 0, 4.4), mat(MERAH, .4, 0, .4), None, 0)
    for y, n, c, l, b in ((3.2, 'ROCKY', '#EDB81C', '#26303C', 0), (.6, 'AYLA', 'red', '#3F6E8C', 0), (-2.0, 'GRAN MAX', '#1B1D21', '#C9512F', 1)): poster((X-.13, y, 2.75), n, c, l, 1.7, 2.3, b, -90)
    return lambda t: None
def cahaya_showroom():
    dunia_('#DCE8F5', .42); l = bpy.data.lights.new('s', 'SUN'); l.energy = 2.6; l.color = lin('#FFD9A6'); l.angle = math.radians(2); o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = (Vector((9, -4, -5.2))).to_track_quat('-Z', 'Y').to_euler()
    lampu_area((0, -7.5, 6.2), 5, 420, '#FFF1DE', (0, 0, 1.6)); lampu_area((-4, 3, 6.4), 4, 160); lampu_area((4, 4, 6.4), 4, 160); lampu_area((3.2, 5.8, 5.4), 1.4, 150, '#FFDCA8', (-.3, -.6, 2)); lampu_area((-8.6, 0, 3), 4, 180, '#DDEBFF', (0, 0, 1.5))

# ------------------------------------------------------------------ RUANG MARKETING
def meja_sales(loc, rot=0, nama='DIO', seed=1, layar='#2F6FD0', sisi=1):
    """meja sales bersekat: monitor, telepon, map, catatan tempel, mobil mini, papan nama"""
    G = empty(loc, rot); R = random.Random(seed); k = mat('#C9A47C', .45, 0, .2); pt = mat('white', .5); hi = mat('#1A1D22', .35)
    box((1.9, .95, .06), (0, 0, .98), k, G, .015); box((1.9, .04, .06), (0, -.475, .98), mat('#A07C56', .5), G, 0); [box((.05, .85, .98), (x, 0, 0), pt, G, .008) for x in (-.92, .92)]; box((1.8, .03, .60), (0, .40, .34), pt, G, .005)
    box((.44, .72, .82), (.64, .02, .06), mat('#D7DBE0', .5), G, .012)
    for z in (.11, .37, .63): box((.40, .02, .23), (.64, -.35, z), pt, G, .008); box((.16, .03, .02), (.64, -.37, z+.16), mat('grey', .3, .8), G, 0)
    box((1.96, .05, .62), (0, .48, 1.0), mat('#39517C', .9), G, .012); box((1.98, .07, .04), (0, .48, 1.61), mat(PERAK, .3, .8), G, .008)                # sekat kain
    for i in range(7): c = ('#FFE066', '#FF9FB5', '#9FE0B0', '#9CD3F5')[R.randrange(4)]; box((.115, .006, .115), (-.82+.17*i+R.uniform(-.02, .02), .45, 1.40+R.uniform(-.06, .05)), mat(c, .7), G, 0, (0, R.uniform(-9, 9), 0)); box((.075, .004, .008), (-.82+.17*i, .444, 1.45), mat('#5A606A', .7), G, 0)
    box((.78, .04, .47), (-.18, .22, 1.17), hi, G, .012); box((.72, .008, .41), (-.18, .197, 1.20), mat(layar, .3, emit=.8), G, 0); box((.07, .05, .16), (-.18, .25, 1.03), hi, G, .005); box((.30, .20, .015), (-.18, .22, 1.04), hi, G, .005)
    for i in range(4): box((.30-.05*(i % 3), .003, .025), (-.34-.025*(i % 3), .191, 1.52-.06*i), mat('white', emit=.8), G, 0)
    for i, h in enumerate((.07, .12, .17, .24)): box((.045, .003, h), (.0+.07*i, .191, 1.24), mat(('#FFD23F', '#35C26A', 'white', '#FF5A4D')[i], emit=.8), G, 0)
    box((.50, .16, .02), (-.18, -.10, 1.04), mat('#2A2E35', .5), G, .006); [box((.46, .022, .006), (-.18, -.155+.036*i, 1.058), mat('#555C66', .6), G, 0) for i in range(4)]; box((.07, .11, .025), (.20, -.10, 1.04), hi, G, .012)
    box((.20, .22, .05), (.66, .22, 1.04), mat('#30353D', .5), G, .015, (0, 0, -10)); selang([Vector((.57, .15, 1.13)), Vector((.60, .22, 1.145)), Vector((.60, .30, 1.13))], [.028, .02, .028], hi, G)
    cyl(.045, .10, (.42, .02, 1.04), mat((MERAH, 'white', '#F2C21E')[seed % 3], .3, 0, .5), G, .006, n=24); cyl(.05, .11, (.42, .30, 1.04), mat('#5F6771', .5), G, .004, n=20)
    for i, c in enumerate((MERAH, '#2F6FD0', '#15171B')): cyl(.008, .18, (.40+.02*i, .30, 1.09), mat(c), G, 0, (0, 10*(i-1), 0), 8)
    for i in range(3+seed % 3): box((.30, .22, .022), (-.76+.012*(i % 2), -.12, 1.04+.023*i), mat(('white', '#4AA8E8', 'white', MERAH, '#FFE9A8', 'white')[(i+seed) % 6], .6), G, .002, (0, 0, R.uniform(-9, 9)))
    box((.34, .07, .10), (-.70, -.40, 1.04), mat(MERAH, .4, 0, .3), G, .008, (-12, 0, 0)); text(nama, .072, (-.70, -.448, 1.065), mat('white', .5), G, (78, 0, 0), .002, bevel=0)
    kursi_kantor((.0+.1*sisi, -.85, 0), 180+14*sisi, s=.98, col=('#23272F', '#8E1626')[seed % 2]).parent = G; return G
def papan_target(loc, w=4.0, h=2.25):
    """papan tulis target penjualan"""
    G = empty(loc); box((w, .06, h), (0, 0, -h/2), mat(PERAK, .3, .8), G, .015); box((w-.12, .02, h-.12), (0, -.03, -h/2+.06), mat('#FDFDFB', .16, 0, .4), G, 0); bi, me, hj, it = (mat(c, .6) for c in ('#1F4FA8', '#D3122E', '#1E8E4E', '#22262D')); t = lambda s, z, x, y, m, a='CENTER', f=800: text(s, z, (x, -.045, y), m, G, depth=.001, bevel=0, align=a, w=f)
    t('TARGET BULAN INI', .19, -w/2+.16, h/2-.33, me, 'LEFT', 900); box((1.95, .004, .018), (-w/2+1.13, -.044, h/2-.40), me, G, 0)
    B = ('DIO', 'SARI', 'BAYU', 'RINA', 'AGUS'); T = (10, 9, 9, 8, 8); C_ = (9, 7, 5, 6, 3); x0, z0, dz = -w/2+.16, h/2-.60, .235; kol = (0, .78, 1.32, 1.84)
    for s, x in zip(('NAMA', 'TARGET', 'SPK', 'DO'), kol): t(s, .085, x0+x+(.06 if x == 0 else .10), z0, it, 'LEFT')
    for i in range(7): box((2.32, .003, .008), (x0+1.16, -.043, z0+.12-.03-dz*i-(.035 if i else -.03)), it, G, 0)
    for x in (0, .72, 1.28, 1.76, 2.32): box((.008, .003, dz*6+.03), (x0+x, -.043, z0+.055-dz*6), it, G, 0)
    for i, (n, a, c) in enumerate(zip(B, T, C_)):
        z = z0-.245-dz*i; t(n, .13, x0+.06, z, bi, 'LEFT'); t(str(a), .13, x0+1.0, z, it); t(str(c), .13, x0+1.52, z, bi); t(str(max(0, c-1-i % 2)), .13, x0+2.04, z, hj if i == 0 else me)
    x1 = w/2-.75; t('SEMANGAT', .13, x1, h/2-.36, hj, f=900); t('CLOSING!', .19, x1, h/2-.58, me, f=900); g = [box((.13, .004, q), (x1-.42+.21*i, -.044, -.62), mat(('#D3122E', '#F08A1D', '#F2C21E', '#35A05F', '#1F4FA8')[i], .6), G, 0) for i, q in enumerate((.22, .36, .30, .55, .78))]; box((1.2, .004, .014), (x1, -.044, -.635), it, G, 0); t('Sen  Sel  Rab  Kam  Jum', .062, x1, -.74, it)
    for x, z, c in ((x1-.45, -.96, '#FFE066'), (x1-.12, -.98, '#FF9FB5'), (x1+.22, -.95, '#9FE0B0')): box((.24, .008, .22), (x, -.045, z), mat(c, .7), G, 0, (0, 5*(x-x1)*4, 0)); [box((.16, .003, .012), (x, -.052, z+.14-.045*k), mat('#5A606A', .7), G, 0) for k in range(3)]
    box((w*.5, .12, .035), (0, -.07, -h/2-.02), mat(PERAK, .3, .8), G, .005); [cyl(.02, .15, (-.5+.2*i, -.08, -h/2+.035), mat(c, .4), G, 0, (0, 90, 0), 12) for i, c in enumerate((MERAH, '#1F4FA8', '#15171B'))]; box((.18, .07, .06), (.6, -.08, -h/2+.015), mat('#2A2E35', .6), G, .01); return g
def piala(loc, s=1):
    G = empty(loc, 0, s); e = mat('gold', .2, .85, .4); box((.20, .20, .09), (0, 0, 0), mat('#23262B', .3), G, .01); cyl(.03, .12, (0, 0, .09), e, G, 0, n=16); cyl(.05, .20, (0, 0, .20), e, G, .008, n=28, r2=.12)
    for sg in (-1, 1): tube([(sg*.07, 0, .26), (sg*.17, 0, .30), (sg*.16, 0, .37), (sg*.11, 0, .38)], .012, e, G)
def marketing(plafon=True):
    X, Y0, Y1, H = 7.2, -9, 7.6, 5.75; put = mat(PUTIH, .85)
    # karpet ubin dua nada, jalur merah
    bidang(-30, 30, -30, 40, -.02, mat('#4A5160', .95)); ubin('#5B6474', (-X, X), (Y0, Y1), .8, .008, .004); ubin('#6A7486', (-X, X), (Y0, Y1), .8, .008, .005, True); box((.5, Y1-Y0-1, .008), (0, -1.2, .002), mat('#A61C30', .95), None, 0)
    box((2*X, .2, H), (0, Y1+.1, 0), put, None, 0); [box((.2, Y1-Y0, H), (sg*(X+.1), (Y0+Y1)/2, 0), put, None, 0) for sg in (-1, 1)]
    box((2*X, .06, .16), (0, Y1-.03, 0), mat('#3A3F47', .6), None, .005); box((2*X, .05, .30), (0, Y1-.02, 4.42), mat(MERAH, .5), None, .005); box((2*X, .06, .05), (0, Y1-.02, 4.34), mat('white', .5), None, 0); tanda((1.02, Y1-.12, 4.98), .44, isi='#1E232A')
    if plafon:
        bidang(-X, X, Y0, Y1, H, mat('#F3F2EE', .95))
        for i in range(19): box((.025, Y1-Y0, .02), (-X+.8*i, (Y0+Y1)/2, H-.02), mat('#D5D4CE', .8), None, 0)
        for j in range(21): box((2*X, .025, .02), (0, Y0+.8*j, H-.02), mat('#D5D4CE', .8), None, 0)
        for x in (-4.4, 0, 4.4):
            for y in (-3.0, 1.0, 5.0): box((1.55, .75, .03), (x, y+.0, H-.045), mat('#FFFBF0', .6, emit=3.2), None, .005); box((1.62, .82, .02), (x, y, H-.03), mat('white', .5), None, 0)
    P = papan_target((-.95, Y1-.06, 2.98))
    # jendela kerai, AC, jam, TV grafik
    jendela((-4.7, Y1, 2.95), 2.5, 2.3, seed=7, kerai=True); ac_split((-4.7, Y1, 4.75)); J = jam((1.55, Y1, 3.86), 9, 10, .30)
    T = empty((2.75, Y1-.06, 3.22)); box((1.9, .08, 1.12), (0, 0, -.56), mat('#101216', .25, 0, .6), T, .015); box((1.80, .01, 1.02), (0, -.045, -.51), mat('#13294B', .3, emit=.6), T, 0); text('PENJUALAN CABANG', .11, (-.82, -.055, .34), mat('white', emit=1), T, depth=.001, bevel=0, align='LEFT')
    for i, q in enumerate((.18, .26, .22, .36, .44, .56)): box((.17, .004, q), (-.70+.27*i, -.055, -.42), mat('#4AA8E8' if i < 5 else '#FFD23F', emit=.9), T, 0)
    selang([Vector((-.70+.27*i, -.062, -.34+q)) for i, q in enumerate((.18, .26, .22, .36, .44, .56))], [.011]*6, mat('#FF5A4D', emit=1.2), T, 2)
    # poster model + rak piala
    for x, n, c, l, b in ((4.55, 'ROCKY', '#EDB81C', '#26303C', 0), (5.95, 'GRAN MAX', '#1B1D21', '#C9512F', 1)): poster((x, Y1-.05, 2.95), n, c, l, 1.15, 1.6, b)
    box((2.0, .42, .06), (2.75, Y1-.24, 1.92), mat('#A07C56', .5), None, .01); [box((.05, .34, .2), (x, Y1-.2, 1.74), mat('#1D2026', .4, .4), None, .005) for x in (1.95, 3.55)]; [piala((2.0+.36*i, Y1-.26, 1.98), s) for i, s in enumerate((.9, 1.15, .95))]; car((3.38, Y1-.26, 1.985), -20, .16, 'red')
    # lemari arsip, dispenser, tanaman, x-banner
    rak((5.1, Y1-.36, 0), 1.9, 2, 1, 'white', 6); dispenser((3.35, Y1-.35, 0)); pot((6.45, 5.9, 0), 1.25, 'white'); pot((-6.4, 6.5, 0), 1.35, 'white'); bendera_lantai((-3.05, 6.75, 0), 8, ('KEJAR', 'TARGET!'), ('satu tim,', 'satu tujuan'), '#1F4FA8', 'red')
    # tiga baris meja; gang di tengah
    for i, (x, y, r, n, c) in enumerate(((-2.35, 4.5, 5, 'SARI', '#35A05F'), (2.35, 4.5, -5, 'BAYU', '#2F6FD0'), (-4.75, 4.3, 9, 'RINA', '#2F6FD0'), (4.75, 4.3, -9, 'AGUS', '#C9512F'), (-3.1, 1.5, 10, 'DIO', '#2F6FD0'), (3.1, 1.5, -10, 'NITA', '#35A05F'), (-5.4, 1.1, 14, 'TONO', '#C9512F'), (5.4, 1.1, -14, 'WULAN', '#2F6FD0'))): meja_sales((x, y, 0), r, n, i, c, 1 if x < 0 else -1)
    car((-2.52, 1.62, 1.04), 40, .085, 'red'); cyl(.17, .42, (-1.75, 3.9, 0), mat('#30353D', .5), None, .01, r2=.21); [ball(.07, (-1.75+a, 3.9+b, .42), mat('white', .9), None, 1) for a, b in ((-.05, .03), (.06, -.02), (0, .07))]
    # mading di dinding kiri, untuk pandangan lebar
    M = empty((-X+.02, 2.2, 2.7), 90); box((3.2, .05, 1.7), (0, 0, -.85), mat('#A07C56', .6), M, .01); box((3.05, .02, 1.55), (0, -.03, -.775), mat('#C89B6C', .9), M, 0); q = random.Random(2)
    for i in range(14): box((.34, .008, .44), (-1.25+.42*(i % 7), -.045, .12-.72*(i//7)), mat(('white', '#FFE9A8', '#DCEBFA', '#FBD9D9')[q.randrange(4)], .7), M, 0, (0, q.uniform(-6, 6), 0)); ball(.022, (-1.25+.42*(i % 7), -.06, .52-.72*(i//7)), mat(MERAH), M, 2)
    text('SENYUM, SAPA, SOLUSI', .30, (-X+.03, 2.2, 3.95), mat(MERAH, .5), None, (90, 0, 90), .015, bevel=0); poster((-X+.03, 5.2, 2.8), 'AYLA', 'red', '#3F6E8C', 1.15, 1.6, 0, 90)
    D = empty((X-.02, 4.9, 0), -90); box((1.5, .10, 2.95), (0, 0, 0), mat('#8A5F3C', .5), D, .01); box((1.3, .12, 2.82), (0, -.01, 0), mat('#B98B60', .45, 0, .2), D, .01); box((.34, .14, 1.5), (.30, -.01, 1.0), mat('#BFDDE8', .1, 0, .6), D, .01); cyl(.03, .3, (-.48, -.13, 1.25), mat(PERAK, .2, .9), D, 0, n=14); box((.8, .03, .22), (0, -.04, 3.08), mat(MERAH, .4), D, .01); text('RUANG SPV', .12, (0, -.06, 3.14), mat('white', .5), D, depth=.002, bevel=0)
    for y, n, c, l, b in ((2.5, 'SIGRA', '#EDEFF1', '#2E6FB5', 0), (.9, 'AYLA', 'red', '#26303C', 0)): poster((X-.03, y, 2.85), n, c, l, 1.25, 1.75, b, -90)
    def g(t): J[1].rotation_euler[1] = math.radians(60+6*t)
    return g
def cahaya_marketing():
    dunia_('#E8EEF7', .34); lampu_area((0, -7.0, 5.4), 5, 420, '#FFF1DE', (0, 0, 1.6)); [lampu_area((x, y, 5.6), 2.2, 85, '#FFF6E8') for x in (-4.4, 0, 4.4) for y in (1.0, 5.0)]; lampu_area((-6.8, 2.5, 4.2), 2.5, 260, '#FFD9A6', (0, 0, 1.5)); lampu_area((3.6, 3.2, 5.2), 1.4, 130, '#FFE2B8', (0, -.4, 2))

# ------------------------------------------------------------------ MUKA GEDUNG
def depan(mobil=True):
    Y = 7.5; pt = mat('#EDEEEE', .45); pr = mat('#D5D9DD', .35, .35)
    # paving, jalur kayu landai, trotoar
    bidang(-60, 60, -40, 80, -.02, mat('#6E7276', .9)); R = random.Random(6); n = 0
    for i in range(-16, 17):
        for j in range(-22, 14): box((.485, .235, .02), (.5*i+(.25 if j % 2 else 0), -2.3+.25*j, -.012), mat(('#8A8D90', '#7E8184', '#94979A')[R.randrange(3)], .9), None, 0)
    kayu_(-5.4, 3.4, 1.6, Y-.4, .012, 5, .34, ('#A58A70', '#B0967C', '#9A7F66', '#BAA189')); box((8.9, .10, .06), (-1, 1.55, 0), mat('#5C5F63', .7), None, .01)
    # badan gedung: kaca bawah, pita merah, kaca atas, lis perak miring
    box((16, .4, .75), (.0, Y+.15, 0), mat('#55585D', .7), None, .01); kaca(-6.2, 3.5, .75, 3.7, Y, 9, (), None, .08); box((10.2, .7, .34), (-1.35, Y+.05, 3.66), pt, None, .02); box((10.2, .5, 1.15), (-1.35, Y-.05, 4.0), mat(MERAH, .32, 0, .6), None, .01); box((10.4, .9, .26), (-1.35, Y, 5.15), pt, None, .02)
    tanda((-4.9, Y-.36, 4.58), .74, nyala=.25); kaca(-6.2, 3.5, 5.4, 7.6, Y, 9, (), None, .08); hull([(x, y, z) for x in (-6.8, 3.8) for y, z in ((Y-.9, 7.75), (Y-.9, 8.15), (Y+.8, 9.0), (Y+.8, 7.6))], pr, None, .03)
    # isi di balik kaca: lantai, plafon terang, mobil pajangan, tirai
    bidang(-6.4, 3.6, Y, 15, .74, mat(GRANIT, .3)); bidang(-6.4, 3.6, Y, 15, 3.66, mat('#F4F2EC', .9)); tegak(-6.4, 3.6, .7, 3.7, 14, mat('#F0EDE4', .9)); lampu_bulat([(x, y) for x in (-5, -3, -1, 1, 3) for y in (8.6, 10.6, 12.6)], 3.66, .15, 9); lampu_area((-1.5, 10.5, 3.5), 5, 260, '#FFE9C8')
    bidang(-6.4, 3.6, Y, 15, 7.7, mat('#F4F2EC', .9)); tegak(-6.4, 3.6, 5.3, 7.7, 12, mat('#DDE3E8', .9)); lampu_bulat([(x, 9.3) for x in (-5, -3, -1, 1, 3)], 7.7, .15, 8); lampu_area((-1.5, 9.5, 7.5), 4, 90, '#FFE9C8')
    if mobil: unit('granmax', (-3.3, 10.6, .75), -28, 1.1); unit('ayla', (1.2, 10.4, .75), -150, 1.1)
    # menara balok kaca + jendela berbingkai merah
    A = 6.35; box((5.4, 4, .75), (A, Y+1.2, 0), mat('#3E4146', .7), None, .02); box((5.3, 3.8, 9.2), (A, Y+1.35, .75), mat('#8FA0AC', .5), None, 0); vs, fs = [], []; b = .30
    for i in range(17):
        for j in range(30):
            x, z = 3.82+b*i, .85+b*j
            if 4.35 < x+.15 < 6.75 and 1.2 < z+.15 < 4.05: continue
            k = len(vs); y = Y-.62; vs += [(x+.02, y, z+.02), (x+b-.02, y, z+.02), (x+b-.02, y, z+b-.02), (x+.02, y, z+b-.02), (x+.07, y-.05, z+.07), (x+b-.07, y-.05, z+.07), (x+b-.07, y-.05, z+b-.07), (x+.07, y-.05, z+b-.07)]; fs += [(k+4, k+5, k+6, k+7)]+[(k+q, k+(q+1) % 4, k+4+(q+1) % 4, k+4+q) for q in range(4)]
    mesh(vs, fs, mat('#C6D8E2', .10, .15, .8)); G = empty((5.55, Y-.72, 2.62)); [box(s, l, mat(MERAH, .35, 0, .5), G, .02) for s, l in (((2.62, .34, .22), (0, 0, 1.22)), ((2.62, .34, .22), (0, 0, -1.44)), ((.22, .335, 2.86), (-1.20, 0, -1.43)), ((.22, .335, 2.86), (1.20, 0, -1.43)))]; box((2.2, .05, 2.5), (0, .12, -1.25), mat('#3E5366', .08, 0, .8), G, 0); box((.05, .08, 2.5), (0, .08, -1.25), mat(PERAK, .3, .7), G, 0); gantung(5.2, Y-.75, 3.8, .7)
    # kanopi pintu masuk
    box((3.6, 2.6, .26), (-7.2, Y-1.0, 3.35), pr, None, .03); [box((.42, .42, 3.36), (x, Y-1.9, 0), pt, None, .02) for x in (-6.1,)]; lampu_bulat([(-6.8, Y-.8), (-6.8, Y-1.6)], 3.35, .12, 7)
    # taman, pagar landai, umbul-umbul, papan bunga
    for x in (-5.9, -5.0): bush((x, 6.7, 0), .8)
    for x, y in ((3.6, 5.6), (4.5, 5.9), (5.4, 5.7), (6.3, 5.9)): bush((x, y, 0), .75)
    box((4.2, .9, .34), (5.1, 5.75, 0), mat('#C9CCCF', .7), None, .03); O = []
    for i, x in enumerate((-4.5, -3.55, 3.55)): c = (MERAH, '#2F6FD0', MERAH)[i]; cyl(.025, 3.4, (x, 3.4+.3*i, 0), mat(PERAK, .3, .8), None, 0, n=12); cyl(.18, .08, (x, 3.4+.3*i, 0), mat('#3E4146', .6), None, .01); F = empty((x, 3.4+.3*i, 1.25)); N = [(.02+(.52-.10*S(pi*u))*w, .06*S(5*u+3*w), 2.1*u) for u in (k/10 for k in range(11)) for w in (0, .5, 1)]; mesh(N, [(3*k+j, 3*k+j+1, 3*k+j+4, 3*k+j+3) for k in range(10) for j in range(2)], mat(c, .7), F, 180).modifiers.new('t', 'SOLIDIFY').thickness = .01; logo((.27, -.09, 1.72), .20, F, 0, None); O.append(F)
    tegak(-90, 90, -5, 70, 60, mat('#8FC4EA', .95, emit=.42)).visible_shadow = False
    for x, y, z, s in ((-9, 50, 24, 2.6), (6, 52, 30, 3.2), (17, 50, 21, 2.2)): [setattr(ball(s*q, (x+a*s, y, z+e*s), mat('white', .9, emit=.55), None, 4, (1, .4, .75)), 'visible_shadow', False) for q, a, e in ((1, 0, 0), (.75, 1.1, -.15), (.7, -1.05, -.2), (.6, .5, .45))]
    if mobil: unit('sigra', (.75, 3.0, .03), -38)
    # sayap kiri: rangka putih + ukiran motif, di belakang kanopi; jalan, tembok, pohon, gedung tetangga
    W = empty((-9.6, Y+1.4, 0)); [box((.22, .25, 7.4), (x, 0, 0), pt, W, .01) for x in (-2.9, -1.0, .95, 2.9)]; [box((6.0, .3, .28), (0, 0, z), pt, W, .01) for z in (3.3, 5.2, 7.2)]; box((6.0, .2, 7.2), (0, 1.2, 0), mat('#596470', .6), W, 0)
    for x in (-1.95, 0, 1.92):
        for z in (3.7, 5.6):
            box((1.15, .05, 1.4), (x, -.05, z), mat('#C9CED3', .5), W, 0)
            for k in range(3):
                a = z+.25+.45*k; [tube([(x, -.10, a-.18), (x+q*.42, -.10, a-.06), (x+q*.34, -.10, a+.16), (x+q*.12, -.10, a+.08), (x+q*.20, -.10, a-.03)], .030, mat('white', .5), W) for q in (-1, 1)]; ball(.07, (x, -.10, a+.10), mat('white', .5), W, 2, (1, .4, 1.5))
    bidang(-60, 60, -40, -5.6, .0, mat('#54585E', .9)); box((60, .22, .16), (0, -5.5, 0), mat('#C9CBC8', .7), None, .02); [box((1.6, .16, .012), (-12+3.4*i, -8.2, .0), mat('white', .7), None, 0) for i in range(8)]
    box((60, .2, 1.7), (0, 17, 0), mat('#D9D6CC', .8), None, 0)
    for i in range(14): x = -21+3.3*i; tree((x, 19+R.uniform(-1, 1.5), 0), 1.7+R.uniform(-.2, .4)); h = R.uniform(4, 9); box((2.9, 2, h), (x+1.5, 30, 0), mat(('#B9CBD9', '#CBD8E1', '#A9BFD0')[i % 3], .9), None, 0)
    for x in (9.9, 11.3): bush((x, 6.4, 0), 1.0)
    def g(t):
        for i, F in enumerate(O): F.rotation_euler[2] = math.radians(7*S(2.2*t+i))
    return g
def cahaya_depan():
    dunia_('#BFDCF5', .62); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.4; l.color = lin('#FFE0B2'); l.angle = math.radians(2); o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector((5, 6, -6)).to_track_quat('-Z', 'Y').to_euler(); lampu_area((3, -7, 4), 5, 160, '#FFF1DE', (0, 0, 1.6))

def dunia_(col, k):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = (*lin(col), 1); b[1].default_value = k
KAM = dict(showroom=dict(tegak=((0, 0, 2.75), 15.5, 0, 5, 50), lebar=((-.2, 2.0, 2.35), 15.5, -4, 6, 50)), marketing=dict(tegak=((0, 0, 2.65), 13.5, 0, 6, 46), lebar=((0, 2.4, 2.35), 13.4, 3, 9, 50)), depan=dict(tegak=((0, 0, 3.3), 16.5, 3, 3, 46), lebar=((.2, 3, 3.9), 21.5, 7, 2, 60)))
def dio_(n):
    """Dio di dalam ruangan (frame tegak) + latar sedikit blur"""
    import gaya; P = dict(showroom=dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.50, -.42, 1.10), siku_ka=(.8, 0, -1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='tawa', condong=(-3, 3, 0), kepala_rot=(0, 5, 8)),
                         marketing=dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), mulut='senyum', kepala_rot=(0, 4, -8)), depan=dict(ki=(-.56, -.16, 1.42), siku_ki=(-.4, 0, -1), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), mulut='tawa', kepala_rot=(0, -4, 6)))[n]
    x = -.75 if n != 'marketing' else 0; Tokoh('dio', (x, -1.0, 0), 6, 1.5).pose(kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14), **P); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (x, -1, 2))
    c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((x, -1.3, 2)); c.dof.aperture_fstop = .55

def siapkan(nama): reset(); g = globals()[nama](); globals()['cahaya_'+nama](); bpy.context.scene.view_settings.exposure = dict(showroom=-.32, marketing=-.14, depan=-.05)[nama]; return g
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[2]) if len(A) > 2 else 1080; spp = int(A[3]) if len(A) > 3 else 40; v = A[4] if len(A) > 4 else 'lebar'; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','): siapkan(n)(1.); camera(*KAM[n][v]); v == 'tegak' and dio_(n); render(os.path.abspath(f'{A[0]}/{n}_{v}.png'), w, w*16//9 if v == 'tegak' else w*9//16, spp)
