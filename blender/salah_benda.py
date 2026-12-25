"""Benda khusus "Salah Siapa? Sales!": ruang rapat dengan layar besar, AC rusak, jendela hujan, kucing kantor hamil, kipas lima SPK."""
from joget import *
import joget
YL = 4.6                                                                                # dinding belakang ruang rapat

# ---------------------------------------------------------------- ruang
def ruang_rapat(layar=None, pintu=0, meja=True, ac=True):
    """ruang rapat Joget Closing, layar lama diganti; hasil: empty daun pintu"""
    ada = set(bpy.data.objects); rapat_set(pintu=78 if pintu else 0); baru = [o for o in bpy.data.objects if o not in ada]
    T = next(o for o in baru if o.type == 'EMPTY' and abs(o.location.x+1.65) < 1e-3 and abs(o.location.z-2.95) < 1e-3)
    for o in list(T.children)+[T]: bpy.data.objects.remove(o)
    for o in list(bpy.data.objects):
        if o.type == 'FONT' and o.data.body == 'RUANG RAPAT': bpy.data.objects.remove(o)
    D = next(o for o in bpy.data.objects if o.type == 'EMPTY' and abs(o.location.x-(PX_-.72)) < 1e-4 and abs(o.location.y-(YL+.02)) < 1e-3)
    if meja: grup(meja_rapat, 2.75, loc=(-2.75, 0, 0))
    dunia_('#EFEAE4', .36); lampu_area((0, -7.0, 5.2), 5, 330, '#FFF6EC', (0, 0, 1.6)); [lampu_area((x, y, 5.3), 2, 62, '#FFF6EC') for x in (-2.4, 2.4) for y in (-.5, 2.6)]; cahaya_(); bpy.context.scene.view_settings.exposure = -.34
    A = ac_rusak() if ac else None
    if layar: layar()
    return D, A
LX, LZ, LW, LH = -1.50, 4.42, 3.10, 1.80
def layar_(judul=None, col='#16335F'):
    T = empty((LX, YL-.08, LZ)); box((LW, .08, LH), (0, 0, -LH/2), mat('#15171C', .25, 0, .6), T, .02); box((LW-.13, .01, LH-.13), (0, -.045, -LH/2+.065), mat(col, .3, emit=.55), T, 0)
    if judul: text(judul, .21, (0, -.056, .55), mat('white', emit=1), T, depth=.002, bevel=0)
    return T
def panah(P, w, m, parent):
    """garis tebal bertumbuh; hasil: fungsi ubah(u)"""
    o = tokoh.selang([Vector(p) for p in P], [w]*len(P), m, parent, 3); o.data.use_fill_caps = True
    L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+(Vector(b)-Vector(a)).length)
    h = mesh([(-w*3.4, 0, -w*3.0), (w*3.4, 0, -w*3.0), (0, 0, w*4.2), (-w*3.4, -.012, -w*3.0), (w*3.4, -.012, -w*3.0), (0, -.012, w*4.2)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m, parent)
    def ubah(u):
        u = max(.004, min(1, u)); l = u*L[-1]; i = next((i for i in range(1, len(L)) if L[i] >= l-1e-9), len(L)-1); a, b = Vector(P[i-1]), Vector(P[i]); q = a.lerp(b, (l-L[i-1])/(L[i]-L[i-1]))
        for j, p in enumerate(o.data.splines[0].points): r = Vector(P[j]) if L[j] <= l else q; p.co = (*r, 1)
        d = b-a; h.location = q; h.rotation_euler = (0, math.atan2(d.x, d.z), 0)
    return [o, h], ubah

def ac_rusak():
    """AC dinding miring di atas pintu, sirip menggantung, kabel lepas; hasil: grup yang bisa diguncang"""
    ada = set(bpy.data.objects); ac_split((0, 0, 0)); g = next(o for o in bpy.data.objects if o not in ada and o.type == 'EMPTY'); G = empty((1.42, YL-.02, 4.16)); G.rotation_euler[1] = math.radians(7); g.parent = G
    for o in list(g.children):
        if any('35C26A' in m.name for m in o.data.materials): o.data.materials.clear(); o.data.materials.append(mat('#FF3B30', emit=2.5))
    s = empty((-.85, -.34, .05), parent=G); s.rotation_euler = (math.radians(20), math.radians(17), 0); box((1.35, .02, .15), (.67, 0, -.15), mat('#E4E8EB', .4), s, .006)
    box((.34, .006, .20), (.30, -.375, .24), mat('#2B3038', .5), G, .0)
    for x, c, d in ((.20, '#D3122E', .10), (.30, '#F2C21E', -.05), (.40, '#2F6FD0', .06)): tokoh.selang(tokoh.catmull([(x, -.37, .34), (x+d*.5, -.46, .24), (x+d, -.47, .06), (x+d*.6, -.44, -.10)], 6), [.014]*19, mat(c, .4), G, 3)
    [box((.012, .004, h), (x, -.392, z), mat('#59616B', .6), G, 0, (0, r, 0)) for x, z, h, r in ((-.45, .20, .20, 28), (-.40, .33, .13, -30), (-.52, .14, .10, -24))]
    return G
class Bocor:
    """tetes air dan kepul asap dari AC; semuanya fungsi berulang dari waktu tau"""
    def __init__(s, n=5, kepul=10):
        air = mat('#8FD4F5', .06, 0, 1); s.t = []
        for i in range(n): E = empty(); ball(.042, (0, 0, 0), air, E, 3, (1, 1, 1.15)); cyl(.036, .085, (0, 0, .018), air, E, 0, n=16, r2=.001); s.t.append(E)
        m = mat('#A9AFB8', .95, emit=.10); s.a = [ball(.20, (0, 0, 0), m, None, 3) for _ in range(kepul)]; s.x = [.62, 1.02, .82, 1.55, 1.22][:n]
        s.e = ember((1.02, 4.05, 0), 10, 1.15, '#2F6FD0', False)
    def semua(s): return s.t+s.a
    def ubah(s, tau, kuat=1):
        for i, E in enumerate(s.t):
            u = (tau/1.1+i*.37) % 1; jatuh = max(0, (u-.30)/.70); g = min(1, u/.28); z = 4.10-.05*g-3.55*jatuh**2; E.location = (s.x[i], 4.17, max(.40, z)); E.scale = (max(.001, g*(1 if z > .42 else .001)),)*3
        for i, o in enumerate(s.a):
            u = (tau/2.1+i/len(s.a)) % 1; r = S(pi*u)**.8*(.42+.62*u)*kuat*(.8+.3*(i % 3)/2); o.location = (1.60+.13*S(5*u+i*2.1)+.13*(i % 3-1), 4.10-.10*u, 4.64+.95*u); o.scale = (max(.001, r),)*3

class Hujan:
    """jendela besar pengganti layar, garis hujan yang jatuh, dan titik air di kaca"""
    def __init__(s, n=46):
        ada = set(bpy.data.objects); latar.jendela((LX, YL, LZ), LW, 2.05, langit='#7F93A6', kota=('#5E7284', '#6E8294'), seed=5); R = random.Random(3); m = mat('#E6F3FB', .3, emit=.5); s.g = []
        for i in range(n): o = box((.012, .004, R.uniform(.16, .34)), (0, 0, 0), m, None, 0); s.g.append((o, R.uniform(-LW/2+.18, LW/2-.18), R.random(), R.uniform(.45, .62)))
    def semua(s): return [q[0] for q in s.g]
    def ubah(s, t):
        for o, x, p, v in s.g: u = (t/v+p) % 1; o.location = (LX+x-.18*u, YL-.155, LZ+.86-1.66*u-.12); o.rotation_euler = (0, math.radians(6), 0); o.scale = (1, 1, max(.001, min(1, u*6, (1-u)*6)))

# ---------------------------------------------------------------- kucing kantor
class Kucing:
    """kucing oranye duduk, perut besar; pose(): napas, tendangan, kepala, ekor, kedip"""
    def __init__(s, loc, rot=0, sk=1):
        s.G = empty(loc, rot, sk); o_, pt, gl, pk = mat('#E9943A', .8), mat('#FBF3E6', .8), mat('#C06B1E', .8), mat('#F08FA0', .5); hit = mat('#17130F', .25, 0, .5)
        s.b = empty(parent=s.G); ball(.40, (0, .08, .40), o_, s.b, 4, (1, .86, 1.05)); s.perut = empty((0, -.16, .36), parent=s.b); ball(.40, (0, 0, 0), pt, s.perut, 5, (1.02, .84, .92)); ball(.018, (0, -.336, -.03), mat('#E8B7A0', .6), s.perut, 2, (1.3, .5, 1))
        for sg in (-1, 1):
            tokoh.kapsul((sg*.30, -.16, .09), (sg*.36, -.46, .075), .092, o_, s.b, .085); ball(.088, (sg*.365, -.49, .085), pt, s.b, 3, (1, .9, 1.05)); [ball(.022, (sg*.365+d, -.565, .105), pk, s.b, 2, (1, .5, 1)) for d in (-.04, 0, .04)]; ball(.034, (sg*.365, -.566, .062), pk, s.b, 2, (1.3, .4, 1))
        s.tg = []
        for sg in (-1, 1): E = empty((sg*.30, -.08, .66), parent=s.b); tokoh.kapsul((0, 0, 0), (-sg*.02, -.36, -.17), .078, o_, E, .068); ball(.080, (-sg*.03, -.40, -.19), pt, E, 3, (1.05, 1, .9)); s.tg.append(E)
        s.k = empty((0, -.02, .80), parent=s.b); H = s.k; ball(.33, (0, 0, .16), o_, H, 5, (1.10, .92, .93)); ball(.13, (-.085, -.262, .075), pt, H, 4, (1, .62, .78)); ball(.13, (.085, -.262, .075), pt, H, 4, (1, .62, .78)); ball(.034, (0, -.358, .135), pk, H, 3, (1.35, .7, .85))
        for sg in (-1, 1):
            hull([(sg*x, y, z) for x, y, z in ((.08, -.05, .40), (.32, -.05, .30), (.08, .06, .40), (.32, .06, .30), (.27, .0, .62))], o_, H, .025); hull([(sg*x, y, z) for x, y, z in ((.13, -.072, .41), (.285, -.072, .345), (.255, -.045, .55), (.2, -.03, .38))], pk, H, .01)
            for d in (-.035, .03): tokoh.selang([Vector((sg*.17, -.30, .075+d*.6)), Vector((sg*.36, -.31, .085+d*1.6))], [.0055, .002], mat('#FFFFFF', .5), H, 2)
        for x, r in ((-.075, 10), (0, 0), (.075, -10)): tokoh.selang([Vector((x, -.250-.03*(x == 0), .345)), Vector((x*1.15, -.20, .43)), Vector((x*1.2, -.10, .472))], [.013, .022, .012], gl, H, 3)
        for sg in (-1, 1): [tokoh.selang([Vector((sg*.355, -.05, z)), Vector((sg*.30, -.185, z-.02))], [.022, .008], gl, H, 3) for z in (.20, .11)]; [tokoh.selang([Vector((sg*.40, .06, z)), Vector((sg*.355, -.13, z-.03))], [.026, .008], gl, s.b, 3) for z in (.50, .38)]
        s.mata = []
        for sg in (-1, 1): E = empty((sg*.135, -.272, .215), parent=H); E.rotation_euler[2] = math.radians(sg*22); ball(.068, (0, 0, 0), mat('#FFFFFF', .2, 0, .5), E, 4, (1, .45, 1.12)); q = empty((0, -.019, 0), parent=E); ball(.049, (0, 0, 0), hit, q, 4, (1, .42, 1.15)); ball(.016, (.016, -.018, .022), mat('#FFFFFF', .2, emit=.8), q, 2); s.mata.append((E, q))
        tokoh.selang(tokoh.catmull([(-.07, -.345, .062), (-.035, -.362, .045), (0, -.366, .075), (.035, -.362, .045), (.07, -.345, .062)], 5), [.0075]*21, mat('#5A2E1A', .5), H, 3)
        s.ek = empty((.20, .32, .10), parent=s.G); P = tokoh.catmull([(0, 0, 0), (.28, .06, .02), (.46, .0, .18), (.44, -.03, .42), (.56, -.03, .58)], 8); tokoh.selang(P, [.066-.012*i/(len(P)-1) for i in range(len(P))], o_, s.ek, 5); ball(.056, P[-1], pt, s.ek, 3)
    def pose(s, t, yaw=0, pitch=0, roll=0, lirik=(0, 0), tendang=0, kedip=1, besar=1):
        n = .5+.5*S(2*pi*.42*t); q = 1+.022*n+.05*tendang; s.perut.scale = (q, q*(1+.05*tendang), 1+.016*n); s.perut.location.x = .035*tendang; s.b.scale = (1+.006*n, 1, 1+.010*n); s.k.rotation_euler = [math.radians(a) for a in (pitch+1.5*S(2*pi*.31*t), roll+1.5*S(2*pi*.24*t+1), yaw)]; s.ek.rotation_euler = (0, math.radians(7*S(2*pi*.45*t)), math.radians(16*S(2*pi*.45*t+.6)))
        for sg, E in zip((-1, 1), s.tg): E.rotation_euler = (math.radians(4*n), 0, 0)
        for E, p in s.mata: E.scale = (besar, 1, max(.10, kedip)*besar); p.location = (.018*lirik[0], -.019, .018*lirik[1])

def meja_kecil(loc, h=.92, r=.62): k = mat('#B9814F', .32, 0, .4); G = empty(loc); cyl(r, .07, (0, 0, h-.07), k, G, .02, n=64); cyl(.07, h-.07, (0, 0, 0), mat('#3A3F47', .4, .5), G, 0, n=24); cyl(.36, .04, (0, 0, 0), mat('#3A3F47', .4, .5), G, .012, n=48); return G
def lima_spk(s=.74, buka=17):
    """kipas lima SPK; titik nol = genggaman"""
    G = empty(); [kipas(G, (0, -.05-.006*i, 0), -2*buka+buka*i, s) for i in range(5)]; return G
