"""Bahan video "Seratus Brosur": brosur, stempel, senter, kampung malam, kuburan, kamar SPV, meja teman kantor.
Nomor telepon pada brosur sengaja disamarkan. Pocong diambil dari pocong.py.
python brosur_set.py <folder> <kampung,kuburan,nisan,kamar,brosur> [skala] [sampel]   = gambar uji"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rice import *
BIRU = ('#0A1730', '#4A6E92')

# ---------------------------------------------------------------- barang
def brosur(p=None, s=1, col='#D3122E', stempel=True):
    """selembar brosur, muka ke -Y, titik pegang di tengah bawah; lebar .30 tinggi .42"""
    G = empty((0, 0, 0), 0, s, p); pt = mat('#F6F1E6', .6); W, H = .30, .42; kt = lambda w, h, x, z, m, y=-.0042: box((w, .001, h), (x, y, z), m, G, 0)
    box((W, .006, H), (0, 0, 0), pt, G, 0); kt(W, .12, 0, .30, mat(col, .5)); text('PROMO', .072, (0, -.0055, .362), mat('white', .5), G, depth=.0006, bevel=0)
    o = hull([(x, y, .17+z) for y in (-.0045, -.0065) for x, z in ((-.105, 0), (.105, 0), (.112, .022), (.102, .040), (.055, .047), (.026, .078), (-.048, .078), (-.083, .047), (-.112, .036))], mat(col, .4, 0, .3), G, 0); [ball(.021, (sg*.062, -.006, .172), mat('#15171C', .6), G, 3, (1, .12, 1)) for sg in (1, -1)]
    [kt(w, .010, x, z, mat('#A9A294', .7)) for w, x, z in ((.23, 0, .125), (.19, -.02, .104))]
    if stempel: kt(.24, .052, 0, .030, mat('#2B4FA8', .6)); kt(.228, .042, 0, .035, pt, -.0048); text('HUB. 08XX', .036, (0, -.0062, .056), mat('#2B4FA8', .6), G, depth=.0006, bevel=0)
    return G
def tumpukan(p=None, n=10, s=1):
    G = empty((0, 0, 0), 0, s, p); R = random.Random(2)
    for i in range(n-1): o = box((.30, .010, .42), (R.uniform(-.006, .006), .010*(n-1-i), R.uniform(-.004, .004)), mat('#F6F1E6' if i % 2 else '#E4DCCB', .7), G, 0)
    brosur(G); return G
def stempel_(p=None, s=1):
    G = empty((0, 0, 0), 0, s, p); ky = mat('#7A3F22', .35, 0, .5); box((.26, .10, .035), (0, 0, 0), mat('#A8202C', .6), G, .006); box((.27, .11, .05), (0, 0, .035), ky, G, .012); cyl(.022, .10, (0, 0, .08), ky, G, .004, n=24); ball(.046, (0, 0, .20), ky, G, 4); return G
def senter(p=None, s=1, daya=900):
    """senter; menyorot ke -Y"""
    G = empty((0, 0, 0), 0, s, p); ht = mat('#22262E', .4, .3); cyl(.030, .20, (0, .10, 0), ht, G, .005, (90, 0, 0), 28); cyl(.032, .07, (0, -.09, 0), ht, G, .005, (90, 0, 0), 28, .052); cyl(.045, .006, (0, -.165, 0), mat('#FFF3CE', .2, emit=14), G, 0, (90, 0, 0), 28)
    l = bpy.data.lights.new('senter', 'SPOT'); l.energy = daya; l.color = lib.lin('#FFE9B8'); l.spot_size = math.radians(34); l.spot_blend = .55; l.shadow_soft_size = .03; o = bpy.data.objects.new('senter', l); bpy.context.scene.collection.objects.link(o); o.parent = G; o.location = (0, -.19, 0); o.rotation_euler = (math.radians(-90), 0, 0); return G, o

# ---------------------------------------------------------------- malam angker
def bulan(loc=(3.4, 32, 12.4), r=1.5):
    o = ball(r, loc, mat('#DCE6F2', .9, emit=1.5), None, 5); o.visible_shadow = False
    for a, b, q in ((-.4, .3, .5), (.5, -.2, .35), (.1, -.6, .28)): k = ball(r*q, (loc[0]+a*r, loc[1]-r*.80, loc[2]+b*r), mat('#B9C6D8', .9, emit=1.1), None, 4, (1, .12, 1)); k.visible_shadow = False
def malam_angker(kuat=1, x=0):
    langit(*BIRU, 36, .62); bulan(); dunia_('#17305A', .55*kuat); lampu_area((x+7, 9, 12), 4, 3400*kuat, '#8FB6F2', (x, 0, 0)); lampu_area((x-7, 5, 7), 3, 1100*kuat, '#5E86C8', (x, 0, 1)); lampu_area((x+1, -12, 4), 5, 260*kuat, '#A9C2EA', (x, 0, 2)); bpy.context.scene.view_settings.exposure = 0
def tanah(warna='#262C28'):
    N = 70; R = random.Random(1); vs = [((i/N-.5)*56, (j/N)*50-16, .05*S(i*.9)*Co(j*.7)+R.uniform(-.03, .03)-.06) for j in range(N+1) for i in range(N+1)]; mesh(vs, [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(N) for i in range(N)], mat(warna, .95), None, 180)
def rumput(titik, seed=0, m=None):
    R = random.Random(seed); m = m or mat('#33463A', .9); V, F = [], []
    for x, y, r in titik:
        for _ in range(16):
            a, q = R.uniform(0, 6.28), R.uniform(0, r); px, py, h = x+q*Co(a), y+q*S(a), R.uniform(.10, .30); d = R.uniform(-.10, .10); n = len(V); V += [(px-.014, py, -.04), (px+.014, py, -.04), (px+d, py+R.uniform(-.05, .05), h)]; F.append((n, n+1, n+2))
    mesh(V, F, m, None)
def kamboja(loc, s=1, seed=0, bunga=True):
    """pohon kamboja: batang gemuk bercabang, daun di ujung"""
    R = random.Random(seed); G = empty(loc, R.uniform(0, 360), s); bt = mat('#3E3A3C', .9); dn = mat('#223A30', .85); bg = mat('#E9E3D2', .7)
    def cab(p, d, L, r, n):
        q = p+d*L; m_ = (p+q)/2+Vector((R.uniform(-.1, .1), R.uniform(-.1, .1), 0))*L; selang(catmull([p, m_, q], 4), [r+(r*.68-r)*i/8 for i in range(9)], bt, G, 4)
        if n == 0:
            for i in range(7): a = 6.28*i/7+R.uniform(-.3, .3); e = q+Vector((Co(a)*.40, S(a)*.40, R.uniform(-.06, .22))); selang([q, (q+e)/2+Vector((0, 0, .07)), e], [.012, .075, .004], dn, G, 2)
            if bunga and R.random() < .7: [ball(.05, q+Vector((R.uniform(-.12, .12), R.uniform(-.12, .12), .14)), bg, G, 2, (1, 1, .5)) for _ in range(3)]
            return
        a0 = R.uniform(0, 6.28); k = 3 if n > 1 else 2
        for i in range(k): a = a0+6.28*i/k; cab(q, (d*.55+Vector((Co(a)*.75, S(a)*.75, .30))).normalized(), L*.72, r*.68, n-1)
    cab(Vector((0, 0, -.1)), Vector((.12, 0, 1)).normalized(), 1.45, .20, 3); return G
def nisan(loc, rot=0, s=1, jenis=0, tulis=None, seed=0):
    """batu nisan; muka ke -Y. tulis = (nama, lahir, wafat)"""
    R = random.Random(seed); G = empty(loc, rot, s); G.rotation_euler[1] = math.radians(R.uniform(-7, 7) if not tulis else 0); bt = mat(('#7F8A93', '#6C757C', '#8C9096')[seed % 3], .9); lm = mat('#4A5F4C', .95); w, h = (.88, 1.32) if jenis == 0 else (.62, 1.05)
    P = [(-w/2, -.15), (w/2, -.15), (w/2, h*.68)]+[(w/2*Co(a), h*.68+(h*.32)*S(a)**(1 if jenis == 0 else .6)) for a in [pi*i/16 for i in range(1, 16)]]+[(-w/2, h*.68)]; hull([(x, y, z) for x, z in P for y in (-.08, .08)], bt, G, .025)
    box((w+.24, .34, .14), (0, 0, -.02), bt, G, .03); box((w+.10, 1.7, .20), (0, 1.0, -.06), mat('#3A332C', .95), G, .08)
    [ball(R.uniform(.05, .11), (R.uniform(-w/2, w/2), -.07, R.uniform(.02, .25)), lm, G, 2, (1.4, .35, .7)) for _ in range(5)]
    if tulis:
        ht = mat('#20262C', .8)
        for t, sz, z in ((tulis[0], .150, .94), (tulis[1], .098, .66), (tulis[2], .098, .47)): text(t, sz, (0, -.086, z), ht, G, depth=.004, bevel=0)
        box((w*.62, .006, .012), (0, -.084, .80), ht, G, 0)
    return G
def rumah_gelap(loc, rot=0, s=1, seed=0):
    """gubuk kampung: pintu terbuka, di dalam gelap gulita. pintu di x=0, muka ke -Y"""
    R = random.Random(seed); G = empty(loc, rot, s); ky = mat(('#4A4038', '#403B3A', '#50463A')[seed % 3], .9); gl = mat('#231F1F', .9); hit = mat('#020306', 1)
    for a, b, z0, z1 in ((-1.9, -.55, 0, 2.9), (.55, 1.9, 0, 2.9), (-.55, .55, 2.35, 2.9)): box((b-a, .12, z1-z0), ((a+b)/2, 0, z0), ky, G, 0)
    [box((.025, .02, 2.9), (x, -.065, 0), gl, G, 0) for x in [-1.8+.28*i for i in range(14)] if abs(x) > .60]
    for x in (-.60, .60): box((.12, .20, 2.42), (x, -.02, 0), gl, G, .01)
    box((1.34, .20, .12), (0, -.02, 2.36), gl, G, .01); box((1.3, .02, 2.6), (0, .95, 0), hit, G, 0); [box((.02, 1.0, 2.6), (sg*.62, .48, 0), hit, G, 0) for sg in (1, -1)]; box((1.3, 1, .02), (0, .48, 2.5), hit, G, 0); box((1.3, 1, .02), (0, .48, .01), hit, G, 0)
    E_ = empty((-.55, -.03, 0), -100+R.uniform(-14, 14), 1, G); box((1.06, .06, 2.30), (.53, 0, .02), mat('#3B302A', .9), E_, .01)                         # daun pintu terbuka ke luar
    hull([(x, y, z) for x in (-2.35, 2.35) for y, z in ((-1.0, 2.62), (-1.0, 2.74), (1.4, 4.2), (3.6, 2.7))], mat('#2A2626', .95), G, .02)
    for i in range(16): x = -2.3+.306*i; selang([Vector((x, -1.05+R.uniform(-.1, .03), 2.66)), Vector((x, 1.4, 4.24))], [.07, .05], mat('#332E2C', .95), G, 2)
    return G
JAJAR = [(-3.0, 4.6, 34), (3.1, 5.6, -34), (-3.5, 11, 30), (3.7, 12.5, -30), (-3.6, 19, 24), (4.0, 21, -24)]
def kampung():
    malam_angker(); tanah(); H = [rumah_gelap((x, y, 0), r, .98, i) for i, (x, y, r) in enumerate(JAJAR)]
    mesh([(x, y, .015) for y, w in ((-12, 2.2), (0, 1.5), (10, 1.1), (30, .8)) for x in (-w, w)], [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], mat('#3B3A38', .95), None)
    for i, (x, y, r) in enumerate(JAJAR): nisan((x*.42, y-1.6, 0), r*.6, .62, 1, seed=i)                 # dari jauh tampak seperti papan nama
    kamboja((-5.2, 9, 0), 1.9, 3); kamboja((5.6, 17, 0), 2.3, 8); rumput([(random.Random(i).uniform(-6, 6), random.Random(i+50).uniform(-2, 9), .4) for i in range(70)]); return H
def kuburan(kosong=1.7, seed=3):
    """barisan nisan; lorong tengah selebar 2 x kosong"""
    malam_angker(); tanah(); R = random.Random(seed); n = 0
    for j, y in enumerate((1.6, 4.6, 7.8, 11.2, 15)):
        for i in range(-3, 4):
            x = i*2.15+R.uniform(-.3, .3)+(1.07 if j % 2 else 0)
            if abs(x) < kosong: continue
            nisan((x, y+R.uniform(-.4, .4), 0), R.uniform(-14, 14), R.uniform(.8, 1.12), n % 2, seed=n); n += 1
    kamboja((-3.3, 5.6, 0), 1.45, 3); kamboja((3.9, 9.4, 0), 1.55, 8); kamboja((-1.6, 17, 0), 1.7, 5, False); rumput([(R.uniform(-7, 7), R.uniform(-2.5, 10), .5) for i in range(110)])

# ---------------------------------------------------------------- dalam ruangan
def ponsel(loc, rot=0, s=1):
    G = empty(loc, rot, s); box((.24, .47, .026), (0, 0, 0), mat('#15181F', .3, 0, .5), G, .02); L = box((.215, .43, .004), (0, 0, .026), mat('#BFE3FF', .3, emit=2.2), G, .002); ball(.032, (-.05, -.13, .031), mat('#2FB457', .4, emit=1.2), G, 3, (1, 1, .1)); ball(.032, (.05, -.13, .031), mat('#E03A3A', .4, emit=1.2), G, 3, (1, 1, .1)); return G, L
def kamar():
    """kamar tidur SPV tengah malam: ranjang, nakas dengan ponsel, jendela. Hasil (ponsel, lampu ponsel)"""
    dinding(-6, 6, 7, 2.4, mat('#5F6C86', .9), [(1.35, 3.15, 2.9, 5.1)]); box((14, 12, .1), (0, -3, -.1), mat('#5A4436', .7), None, 0); ky = mat('#6A4128', .5, 0, .2)
    langit(*BIRU, 14, .6); bulan((3.6, 13, 6.4), .55); [box((w, .16, h), (2.25+dx, 2.38, z), mat('#D9D4C8', .6), None, .01) for dx, w, z, h in ((-.94, .12, 2.8, 2.4), (.94, .12, 2.8, 2.4), (0, .07, 2.8, 2.4), (0, 2.1, 2.76, .12), (0, 2.1, 5.1, .12))]
    for sg in (1, -1): [selang([Vector((2.25+sg*(.86+.10*i), 2.18+.04*(i % 2), z)) for z in (2.3, 5.4)], [.07, .07], mat('#7C3B46', .9), None, 4) for i in range(4)]
    box((3.5, .20, 2.5), (-.6, 2.15, 0), ky, None, .06); box((3.3, 4.4, .55), (-.6, 0, .12), ky, None, .04); box((3.2, 4.3, .42), (-.6, 0, .62), mat('#D9DCE6', .9), None, .14); [ball(.55, (-.6+sg*.78, 1.62, 1.22), mat('#EEF0F5', .9), None, 4, (1.25, .55, .52)) for sg in (1, -1)]
    box((1.15, 1.0, 1.15), (1.85, 1.45, 0), ky, None, .03); box((.95, .03, .36), (1.85, .94, .62), mat('#7C5034', .5), None, .01); ball(.04, (1.85, .90, .80), mat('gold', .3, .9), None, 3)
    P, L = ponsel((1.72, 1.12, 1.17), 8, 1.35); dunia_('#1C2D55', .6); lampu_area((3.6, 1.8, 5), 1.2, 260, '#8FB2FF', (-.4, 0, 1)); lampu_area((-4, -8, 5), 4, 420, '#9DB4E6', (0, 0, 1.6)); q = lampu_titik((1.72, .95, 1.62), 30, '#BFE3FF', .15); bpy.context.scene.view_settings.exposure = 0; return P, q

if __name__ == '__main__':
    A = sys.argv; k = float(A[3]) if len(A) > 3 else .4; spp = int(A[4]) if len(A) > 4 else 10
    for n in A[2].split(','):
        reset()
        if n == 'kampung': kampung(); D = Tokoh('dio', (0, -1.2, 0), 180, K); D.pose(); kam((0, 0, 3.3), 9.6, 4)
        if n == 'kuburan': kuburan(); D = Tokoh('dio', (0, -1.6, 0), 0, K); D.pose(mata='lebar', mulut='o'); tumpukan(D.badan).location = (-.30, -.34, .72); lampu_area((-.4, -5, .8), .5, 50, '#FFE2B0', (0, -1.6, 2.4)); kam((0, 0, 3.0), 9.0, 4)
        if n == 'nisan': kuburan(.2); nisan((0, -1.2, 0), 0, 2.1, 0, ('ALM. UDIN', 'LAHIR 1901', 'WAFAT 1945')); g, l = senter(None, 1.5, 420); g.location = (-1.1, -7, 2.0); aim_ = Vector((0, -1.2, 1.5))-g.location; g.rotation_euler = (aim_.to_track_quat('-Y', 'Z')).to_euler(); kam((0, 0, 2.0), 7.0, 3)
        if n == 'kamar': kamar(); kam((.3, 0, 2.8), 8.6, 9)
        if n == 'brosur': stage('#D9DCE1', power=1.65, fill=.65); brosur().location = (-.35, 0, .3); tumpukan().location = (.1, 0, .3); q = stempel_(); q.location = (.55, 0, .3); kam((.05, 0, .5), 1.7, 6)
        render(os.path.abspath(f'{A[1]}/{n}.png'), round(1080*k), round(1920*k), spp)
