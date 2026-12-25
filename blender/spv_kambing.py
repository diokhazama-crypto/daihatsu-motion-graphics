"""Video komedi "SPV Baru Kami": sepuluh adegan (18 shot) di ruang marketing.
python spv_kambing.py <folder> <a1,a1b,a2,a3,a4a,...,a10c> [skala 1=1080x1920] [sampel] [kepadatan bulu]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh, ruang, jenderal, aron, haris, hendra, ilham, iqbal, juragan
from ruang import *; from tokoh import Tokoh, S, Co, pi; from dio import *
from jenderal import Jenderal, kursi, meja, jejak, cangkir, MJ
from aron import Aron; from haris import Haris; from hendra import Hendra; from ilham import Ilham; from iqbal import Iqbal; from juragan import Juragan
import seri_sales
from mathutils import Matrix, Vector
VARIAN = 'varian' in sys.argv                                                          # mode mulut: tambahkan kata varian di akhir perintah
K = 1.5; MEJA_Z = MJ*K+.03                                                            # skala adegan, tinggi muka meja SPV
MATA_BULAT = dio.mata; ilham.ransel = lambda s: None                                                          # di kantor tanpa ransel
jenderal.POSE['gebrak_spv'] = {-1: ((-.430, -.26, 1.04), (-.29, -.70, .915), (.03, -.10, -1)), 1: ((.43, -.18, 1.00), (.32, -.66, .915), (-.05, -.15, -1))}

def grup(f, *a, loc=(0, 0, 0), rot=0, s=1, **k):
    """panggil f, lalu satukan semua benda barunya di bawah satu induk"""
    ada = set(bpy.data.objects); f(*a, **k); G = empty(loc, rot, s)
    for o in bpy.data.objects:
        if o not in ada and o is not G and not o.parent: o.parent = G
    return G

# ---------------------------------------------------------------- mulut bicara
_wajah_spv = juragan.Spv.wajah
def _wajah(s, mulut='cemberut', urat=0, **k):
    """mulut='' pada Hendra dan juragan: tanpa mulut bawaan, supaya bicara() bisa memasang mulutnya sendiri"""
    if mulut: return _wajah_spv(s, mulut=mulut, urat=urat, **k)
    Tokoh.wajah(s, mulut='', **k)
juragan.Spv.wajah = _wajah
def konteks(T): return {Hendra: hendra.jadi_hendra, Juragan: juragan.jadi_juragan, Aron: aron.jadi_aron, Haris: haris.jadi, Ilham: ilham.jadi_ilham, Iqbal: iqbal.jadi_iqbal}.get(type(T), contextlib.nullcontext)()
BIBIR = {Hendra: '#A9604A', Juragan: '#8E4B38', Ilham: '#A85F4A', Iqbal: '#C67E66', Haris: '#C67E66', Aron: '#DB8478'}
VOKAL = dict(     # w, tepi atas, kedalaman, lengkung sudut, tinggi gigi, lidah
    a=(11.5, 3.0, 14, 1.2, 4.6, 1), e=(14, 1.2, 8, 3.2, 4.4, 1), i=(14.5, .8, 5.6, 3.6, 3.8, 0), o=(7.2, 5.0, 11, 0, 0, 1), u=(5.2, 3.6, 7, 0, 0, 0), teriak=(14, 4, 20, -1.5, 5, 1), protes=(13, 4.5, 13, -4.5, 4.6, 1), nganga=(8.5, 6, 17, 0, 0, 1), tawa=(16, 1.2, 15, 5.2, 5, 1), nyengir=(16.5, .8, 8, 5.6, 7.0, 0), datar=(8.5, 1.2, 5.5, -.5, 2.6, 0))
BICARA = {}                                                                            # tokoh -> benda mulut yang sedang terpasang
def bicara(T, v, Y=None):
    """pasang bentuk mulut v (panggil sesudah T.pose(mulut=''))"""
    n0 = len(T.sementara); _bicara(T, v, Y); BICARA[T] = T.sementara[n0:]
def _bicara(T, v, Y):
    a, H = T.sementara, T.kpl; Y = (-35.5 if type(T) is Juragan else -30) if Y is None else Y; bb = mat(BIBIR.get(type(T), '#DE9C84'), .5, 0, .05); gl, gg, lid = mat('#47101A', .5), mat('#FCF8F0', .22, 0, .4), mat('#E0656E', .45)
    with konteks(T):
        tokoh.AKTIF[0] = True
        try:
            if v == 'm': a.append(garis([(-9, Y+.6), (-4, Y-.2), (0, Y-.5), (4, Y-.2), (9, Y+.8)], .0085, mat('#7E4232', .5), H, .008, .4)); return
            w, at, bw, lg, gigi, lidah = VOKAL[v]; w *= 1.28 if type(T) is Juragan and w > 10 else 1; n = 28; X = [-w+2*w*i/n for i in range(n+1)]; f = lambda x: lg*(x/w)**2; h = lambda x: max(0, 1-abs(x/w)**2.3)**.7; my = -bw*.35
            def isi(u, x1, x0, m, o, t=0): P = [(x*u, f(x)+x1*h(x)-my) for x in X]+[(x*u, f(x)-x0*h(x)-my) for x in X[-2:0:-1]]; a.append(tempel(P, 0, Y+my, m, H, o, t, 14))
            isi(1.10, at+1.4, bw+1.7, bb, .001, .006); isi(1, at, bw, gl, .0135)
            if lidah: a.append(tempel(oval(w*.56, bw*.25), 0, Y-bw*.70, lid, H, .0150, .005))
            if gigi:                                                                   # deret gigi atas: pita mengikuti tepi bibir
                L = X[1:-1]; m = len(L); g = lambda x: min(gigi, .62*(at+bw))*h(x); V = [tokoh.kepala(x*.95, Y+f(x)+(at-.4)*h(x)-g(x)*j/8, .0165+.0035*S(pi*(.15+.7*j/8))) for j in range(9) for x in L]
                a.append(mesh(V, [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(8) for i in range(m-1)], gg, H, 180))
        finally: tokoh.AKTIF[0] = False

def dua_jari(T, sg):
    """ubah tangan 'tunjuk' sisi sg menjadi dua jari"""
    def tangan(p, d, up, bentuk, s_, asli=type(T).tangan):
        if bentuk != 'dua': return asli(T, p, d, up, bentuk, s_)
        n0 = len(T.sementara); E = asli(T, p, d, up, 'tunjuk', s_); a, k = T.sementara, T.k; [bpy.data.objects.remove(q) for q in a[n0+2:n0+8]]; del a[n0+2:n0+8]
        for y in (-.014, -.040): a.append(tokoh.kapsul((.115, y, .012), (.075, y, .058), .0225, k, E, .021))
        for y, an, L in ((.044, 15, .128), (.010, -9, .136)): t = math.radians(an); q = Vector((.095, y, 0)); a.append(tokoh.kapsul(q, q+Vector((Co(t), S(t), 0))*L, .0235, k, E, .021))
        a.append(tokoh.kapsul((.045, .050, .034), (.092, .002, .076), .0245, k, E)); return E
    T.tangan = tangan

# ---------------------------------------------------------------- properti
def rumput(n, parent, r=.16, h=.30, loc=(0, 0, 0), seed=1, miring=.6, rx=1):
    """segenggam rumput segar"""
    R = random.Random(seed); V, F, W = [], [], []
    for i in range(n):
        a = R.uniform(0, 2*pi); q = r*math.sqrt(R.random()); x, y = q*Co(a)*rx, q*S(a); L = h*R.uniform(.6, 1.15); ln = miring*(q/r)*R.uniform(.5, 1.3)+R.uniform(-.1, .2); b = a+R.uniform(-.7, .7); d = Vector((Co(b), S(b), 0)); sp = Vector((-S(b), Co(b), 0))*R.uniform(.006, .011); m = 7; k0 = len(V)
        for j in range(m+1): u = j/m; p = Vector((x, y, 0))+d*L*(ln*u+.55*ln*u*u)+Vector((0, 0, L*(u-.42*ln*u*u*u))); w = (1-u**1.8)+.03; V += [p-sp*w, p+Vector((0, 0, .0))+d*.003*w, p+sp*w]
        c = R.randrange(3)
        for j in range(m): F += [(k0+3*j, k0+3*j+1, k0+3*j+4, k0+3*j+3), (k0+3*j+1, k0+3*j+2, k0+3*j+5, k0+3*j+4)]; W += [c, c]
    o = mesh(V, F, mat('#4E9A2C', .5), parent, 180); o.location = loc
    for c in ('#77BE3C', '#2F7A24'): o.data.materials.append(mat(c, .5))
    for p, c in zip(o.data.polygons, W): p.material_index = c
    return o

def kresek(parent, loc=(0, 0, 0), w=.30, h=.42, seed=2, buka=1, col='#1A1C22', gagang=True):
    """kantong plastik belanja, mulut terbuka dan kusut"""
    R = random.Random(seed); ph = [R.uniform(0, 6.3) for _ in range(6)]; N, M = 120, 34; vs = []; G = empty(loc, parent=parent); m = mat(col, .22, 0, .35).copy(); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value = .18; b['Subsurface Weight'].default_value = .25; b['Subsurface Radius'].default_value = (.06, .03, .03)
    for j in range(M+1):
        u = j/M; r = w*(.80+.34*S(pi*min(1, u*1.05))**.8-(.16 if not buka else .05)*u**3)*(min(1, .25+u*9)**.5)
        for i in range(N):
            t = 2*pi*i/N; k = .035*S(5*t+ph[0]+3*u)+.028*S(9*t+ph[1]-5*u)*u+.020*S(17*t+ph[2]+7*u)*u+.014*S(3*t+14*u+ph[3]); z = h*u+(.045*S(4*t+ph[4])+.03*S(7*t+ph[5]))*u**4; vs.append((r*(1+k)*Co(t), r*.80*(1+k)*S(t), z))
    o = mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(M) for i in range(N)]+[tuple(range(N))[::-1]], m, G, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .004
    if gagang:
        for sg in (1, -1):                                                        # dua tali jinjing terkulai / terangkat
            P = [(-.13, sg*w*.78, h*.96), (-.12, sg*w*.90, h*1.18), (0, sg*w*(.95 if buka else .30), h*(1.32 if buka else 1.62)), (.12, sg*w*.90, h*1.18), (.13, sg*w*.78, h*.96)]; Q = tokoh.catmull(P, 10); V = []
            for i, q in enumerate(Q): T = (Q[min(len(Q)-1, i+1)]-Q[max(0, i-1)]).normalized(); n = Vector((0, 1, .2)); bt = T.cross(n).normalized(); e = .034-.014*S(pi*i/(len(Q)-1)); V += [q+bt*e*x+n*.006*S(x*5+i*.6) for x in (-1, -.4, .4, 1)]
            mesh(V, [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(len(Q)-1) for j in range(3)], m, G, 180).modifiers.new('t', 'SOLIDIFY').thickness = .004
    return G

def gepok(parent, loc, rot=(0, 0, 0), s=1):
    """segepok uang merah mainan"""
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; m = mat('#D9536A', .65); R = random.Random(int(abs(loc[0]*991+loc[1]*77+loc[2]*313)))
    for i in range(9): box((.30+R.uniform(-.004, .004), .135+R.uniform(-.004, .004), .0068), (R.uniform(-.003, .003), R.uniform(-.003, .003), .0074*i), mat('#D9536A' if i % 2 else '#C94259', .7), G, 0, (0, 0, R.uniform(-.8, .8)))
    box((.052, .142, .072), (0, 0, -.002), mat('#FAF6EA', .7), G, .003); box((.27, .108, .002), (0, 0, .0664), mat('#EC8C99', .7), G, 0); box((.052, .142, .003), (0, 0, .068), mat('#FAF6EA', .7), G, 0); cyl(.030, .002, (.085, 0, .068), mat('#F8D4D4', .7), G, 0, n=24); text('Rp', .045, (-.085, -.016, .0692), mat('#8E1C30', .6), G, (0, 0, 0), .0008, bevel=0); return G

def spk(parent, loc, rot, s=1, cap=True):
    """lembar SPK; muka = -Y lokal"""
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; box((.46, .006, .62), (0, 0, -.31), mat('#FDFDFB', .6), G, 0); y = -.0045; g = mat('#AEB5BF', .7); t = lambda q, z, x, h, c='#1A2230', a='CENTER', w=900: text(q, z, (x, y, h), mat(c, .5), G, (90, 0, 0), .0006, w=w, align=a, bevel=0)
    box((.46, .002, .075), (0, y+.001, .235), mat(MERAH, .5), G, 0); text('SPK', .070, (0, y-.0015, .248), mat('white', .5), G, (90, 0, 0), .0006, bevel=0); t('SURAT PESANAN KENDARAAN', .0225, 0, .195)
    for i, (q, v) in enumerate((('Unit', '2 PIKAP'), ('Pemesan', 'JENDERAL'))): t(q, .030, -.205, .132-.056*i, '#5B6470', 'LEFT', 800); t(v, .043, -.055, .128-.056*i, '#1F4FA8', 'LEFT')
    for i in range(4): box((.40 if i % 2 else .34, .001, .008), (-.0 if i % 2 else -.03, y, .035-.032*i), g, G, 0)
    if cap: E = empty((.09, y-.002, -.185), parent=G); E.rotation_euler = (pi/2, math.radians(12), 0); jejak(E, (0, 0, 0), 1.75)
    return G

def laptop(loc, rot, s=1, buka=105):
    """laptop mati: layar hitam"""
    G = empty(loc, rot, s); a = mat('#B7BCC4', .3, .7); h = mat('#15171B', .5); box((.62, .42, .022), (0, 0, 0), a, G, .008); box((.54, .20, .003), (0, .06, .022), h, G, 0)
    for j in range(4): [box((.036, .036, .004), (-.235+.047*i, -.015+.046*j, .024), mat('#2C3037', .5), G, .002) for i in range(11)]
    box((.17, .10, .002), (0, -.13, .022), mat('#9BA1AA', .3, .6), G, 0); L = empty((0, .21, .018), parent=G); L.rotation_euler[0] = math.radians(90-buka); box((.62, .016, .42), (0, .008, 0), a, L, .008); box((.58, .003, .375), (0, -.002, .024), mat('#050608', .06, 0, 1), L, 0); return G

def papan_kosong(loc, w=4.0, h=2.25, kaki=False):
    """papan target tanpa satu pun angka penjualan"""
    G = empty(loc); box((w, .06, h), (0, 0, -h/2), mat(PERAK, .3, .8), G, .015); box((w-.12, .02, h-.12), (0, -.03, -h/2+.06), mat('#FDFDFB', .16, 0, .4), G, 0); me, it, bi = mat('#D3122E', .6), mat('#22262D', .6), mat('#1F4FA8', .6); t = lambda s, z, x, y, m, a='CENTER', f=900: text(s, z, (x, -.045, y), m, G, depth=.001, bevel=0, align=a, w=f)
    L = w-.36; x0 = -L/2; t('TARGET BULAN INI', L*.092, 0, h/2-.30, me); box((L*.92, .004, .022), (0, -.044, h/2-.38), me, G, 0); z0 = h/2-.50; n = 5; dz = (h-.72)/(n+1); kol = (0, .46, 1)
    for q, x in zip(('NAMA', 'TERJUAL'), kol): t(q, dz*.40, x0+L*x+.06, z0-dz*.66, it, 'LEFT', 800)
    for i in range(n+2): box((L, .003, .010), (0, -.043, z0-dz*i), it, G, 0)
    for x in kol: box((.010, .003, dz*(n+1)), (x0+L*x, -.043, z0-dz*(n+1)), it, G, 0)
    for i, (a, b) in enumerate((('DIO', 10), ('ILHAM', 9), ('ARON', 9), ('HARIS', 8), ('IQBAL', 8))): z = z0-dz*(i+1.70); t(a, dz*.52, x0+.06, z, bi, 'LEFT', 800)
    box((w*.5, .12, .035), (0, -.07, -h/2-.02), mat(PERAK, .3, .8), G, .005); [cyl(.02, .15, (-.3+.2*i, -.08, -h/2+.035), mat(c, .4), G, 0, (0, 90, 0), 12) for i, c in enumerate((MERAH, '#1F4FA8'))]
    if kaki:
        for sg in (1, -1): box((.06, .06, loc[2]+h/2), (sg*(w/2+.03), .02, -loc[2]), mat('#8D949C', .3, .8), G, .01); box((.08, .9, .06), (sg*(w/2+.03), .02, -loc[2]+.05), mat('#8D949C', .3, .8), G, .01)
    return G
ruang.papan_target = lambda loc, w=4.0, h=2.25: papan_kosong(loc, w, h)

def meja_spv(y=-.90, x=0, nama=-.52):
    grup(meja, y/K, MJ+.02, 1.40, loc=(x, 0, 0), s=K); box((1.95, .04, 1.02), (x, y-.36, .04), mat('#2B2E33', .4, .3), None, .008); z = MEJA_Z; G = empty((x+nama, y-.30, z)); hull([(a, b, c) for a in (-.24, .24) for b, c in ((-.05, 0), (.05, 0), (.035, .13), (.015, .13))], mat('#22262E', .3, 0, .5), G, .006)
    q = empty((0, -.036, .035), parent=G); q.rotation_euler[0] = math.radians(-27); text('SPV', .085, (0, -.006, 0), mat('gold', .25, .8), q, (90, 0, 0), .003, bevel=0)
    return z
def kursi_spv(x=0, y=0, rot=0): grup(kursi, .685, loc=(x, y, 0), rot=rot, s=K)

# ---------------------------------------------------------------- pose berulang
KK = dict(kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)); LEPAS = dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1))
HORMAT = dict(ka=(.26, -.10, .66), siku_ka=(1, .25, .1), ki=(-.500, -.17, 1.455), siku_ki=(-1, .1, -.25), bentuk_ki='rapat', jempol_ki=(.55, -.45, -.7))
def jari(T, ki=None, ka=None):
    """arah jari per tangan (ki/ka), plus bentuk 'rapat' (telapak lurus) dan 'jepit' (kertas di antara jempol dan jari)"""
    asli = T.tangan
    def tangan(p, d, up, bentuk, sg):
        d = (ki if sg < 0 else ka) or d
        if bentuk not in ('rapat', 'jepit'): return asli(p, d, up, bentuk, sg)
        n0 = len(T.sementara); E = asli(p, d, up, 'buka', sg); a, k = T.sementara, T.k; [bpy.data.objects.remove(q) for q in a[n0+2:n0+7]]; del a[n0+2:n0+7]; C_ = lambda q, r, w=.0235, w2=.021: a.append(tokoh.kapsul(q, r, w, k, E, w2))
        if bentuk == 'rapat': [C_((.09, y, 0), (.09+L, y*.92, 0)) for y, L in ((.050, .098), (.017, .118), (-.017, .112), (-.050, .088))]; C_((.03, .052, .020), (.105, .060, .036), .024)
        else: [C_((.08, y, -.040), (.17, y, -.034)) for y in (.045, .014, -.017, -.048)]; C_((.05, .020, .040), (.155, .010, .036), .026, .024)
        return E
    T.tangan = tangan; return T
HORMAT_KA = dict(ki=(-.26, -.10, .66), siku_ki=(-1, .25, .1), ka=(.500, -.17, 1.455), siku_ka=(1, .1, -.25), bentuk_ka='rapat', jempol_ka=(-.55, -.45, -.7))
def hormat(T): return jari(T, ki=(.80, -.10, .62))
def hormat_ka(T): return jari(T, ka=(-.80, -.10, .62))
def P(T, v=None, **k):
    if v: k['mulut'] = ''
    if isinstance(T, Haris): k.setdefault('brosur', False)
    T.pose(**{**KK, **LEPAS, **k}); v and bicara(T, v); return T
def panik(T):
    """mata bulat ketakutan untuk Hendra (mata bawaannya selalu galak)"""
    def jadi(asli=type(T).jadi):
        @contextlib.contextmanager
        def f():
            with asli():
                m = dio.mata; dio.mata = MATA_BULAT
                try: yield
                finally: dio.mata = m
        return f()
    T.jadi = jadi; return T
def set_(plafon=True): marketing(plafon); cahaya_marketing(); bpy.context.scene.view_settings.exposure = -.22
def cahaya_(x=0, y=-1, z=2.2): lampu_area((-3.5, -6.4, 5), 2, 215, '#FFE0B8', (x, y, z)); lampu_area((3.2, 1.6, 4.8), 1.2, 190, '#FFC68F', (x, y, z+.3)); lampu_area((3.4, -6.5, 3.4), 2.4, 60, '#DCE9FF', (x, y, z))
def kam(t, tinggi, el=2.5, az=0, d=13, fok=None, f=.5):
    """tinggi = tinggi bidang gambar (satuan adegan) di titik t"""
    camera(t, d, az, el, 36*d/tinggi); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty(fok or t); c.dof.aperture_fstop = f
def pancar(p, n=9, r=(.26, .46), t0=1.0, t1=2.0, w=.022, datar=.7, naik=.3):
    """garis hentakan ala komik"""
    p = Vector(p)
    for a in range(n): t = pi*(t0+(t1-t0)*a/max(1, n-1)); d = Vector((Co(t), S(t)*datar, naik)); tokoh.selang([p+d*r[0], p+d*r[1]*(1 if a % 2 else .82)], [w, .003], mat('#FFC21F', .5, emit=.6), None, 6)
def ledak(p, a0, a1, n=5, r=(.24, .50), w=.024):
    """garis hentakan menyebar ke atas, menghadap kamera"""
    for a in range(n): t = math.radians(a0+(a1-a0)*a/(n-1)); d = Vector((Co(t), -.25, S(t))); q = Vector(p); tokoh.selang([q+d*r[0], q+d*r[1]*(1 if a % 2 else .84)], [w, .003], mat('#FFC21F', .5, emit=.6), None, 6)
def gerak(c, r, a0, a1, n=2, w=.012):
    """busur gerak di sekitar tangan, menghadap kamera"""
    for i in range(n): q = r*(1+.32*i); L = [Vector(c)+Vector((q*Co(math.radians(a0+(a1-a0)*k/16)), 0, q*S(math.radians(a0+(a1-a0)*k/16)))) for k in range(17)]; tokoh.selang(L, [w*S(pi*(.06+.88*k/16)) for k in range(17)], mat('white', .5, emit=.8), None, 5)
def dunia(T, q): bpy.context.view_layer.update(); return T.badan.matrix_world @ Vector(q)

# ---------------------------------------------------------------- adegan
def meja_gebrak(z):
    ledak((-.44, -1.10, z+.02), 105, 200); ledak((.48, -1.06, z+.02), -20, 75)
    for i, (x, y, h, r) in enumerate(((-.86, -1.02, .10, 14), (-.98, -.86, .34, -22), (-.66, -.95, .56, 30))): box((.34, .46, .006), (x, y, z+h), mat('white', .7), None, 0, (24-30*i, 16*i-8, r))
    grup(cangkir, (0, 0, 0), (22, -24, 20), loc=(.90, -.92, z+.26), s=1.5)
    for x, h, r in ((.78, .50, .030), (.86, .62, .022), (.70, .58, .016), (.98, .54, .018)): ball(r, (x, -.92, z+h), mat('#3A2114', .15, 0, .6), None, 3)
    o = cyl(.012, .30, (.22, -1.05, z+.30), mat('#1F4FA8', .3), None, .002, n=12); o.rotation_euler = (.5, 1.0, .4)
def a1():
    """Jenderal gebrak meja; semua berdiri memberi hormat"""
    set_(); cahaya_(); kursi_spv(0, .05); z = meja_spv(nama=.06); Jenderal((0, 0, 0), 0, K, 'gebrak_spv', 1, (-7, 0, 0), 0, 1); meja_gebrak(z); H = HORMAT
    P(hormat(Tokoh('dio', (-.90, 1.0, 0), 8, K)), 'teriak', mata='lebar', alis=.15, **H); P(hormat_ka(Ilham((.98, 1.0, 0), -8, K)), mulut='tawa', mata='lebar', **HORMAT_KA); P(hormat(Aron((-.44, 3.6, 0), 2, K)), mulut='gol', mata='lebar', **H); P(hormat_ka(Haris((.52, 3.6, 0), -2, K)), 'teriak', mata='lebar', **HORMAT_KA); kam((.02, 0, 1.76), 6.0, 13, fok=(0, -.3, 2.4), f=.8)
jenderal.POSE['angkat'] = {-1: ((-.44, -.12, 1.10), (-.42, -.40, 1.36), (.05, -.35, -1)), 1: ((.44, -.12, 1.10), (.42, -.38, 1.33), (-.05, -.35, -1))}
def a1b(f=1):
    """close-up Jenderal murka"""
    set_(); cahaya_(); kursi_spv(0, .05); z = meja_spv(nama=.06); Jenderal((0, 0, 0), 0, K, 'gebrak_spv' if f else 'angkat', f, (-4, 0, 7), 0, 1); f and meja_gebrak(z); kam((0, 0, 1.92), 2.85, 3, fok=(0, -.45, 2.3), f=.6)
def a2():
    """kursi SPV kosong, tiga jam sebelumnya"""
    set_(); cahaya_(); kursi_spv(0, .05); meja_spv(nama=.06); kam((.02, 0, 1.76), 6.0, 13, fok=(0, -.3, 2), f=.5)
def a3(f=1):
    """Pak Hendra gebrak papan target yang kosong"""
    set_(); cahaya_(); papan_kosong((-.45, .30, 2.72), 2.45, 2.05, True); H = Hendra((.92, -.42, 0), -20, K); P(H, 'teriak' if VARIAN else None, mulut='bentak', mata='lebar', alis=.5, urat=1, ki=(-.60, .16, 1.24) if f else (-.46, -.22, 1.42), siku_ki=(-.4, -.6, -1) if f else (-1, .1, -.4), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.30, -.13, .66), siku_ka=(1, .3, .2), condong=(4, -5, 0), kepala_rot=(3, 0, 4)); p = Vector((-.26, .20, 2.20))
    for a in range(9*f): t = 2*pi*a/9+.2; d = Vector((Co(t), -.15, S(t))); tokoh.selang([p+d*.30, p+d*.50], [.022, .003], mat('#FFC21F', .5, emit=.6), None, 5)
    kam((.12, 0, 2.10), 4.8, 1.5, fok=(.5, -.6, 2.6))
def bapak_kresek(loc, rot, **k):
    B = P(Juragan(loc, rot, K), **{**dict(mulut='senyum', ki=(-.36, -.16, .80), siku_ki=(-1, .3, -.2), jempol_ki=(1, -.3, 0)), **k}); q = k.get('ki', (-.36, -.16, .80)); G = empty((q[0]-.02, q[1]-.03, q[2]-.43), parent=B.badan); kresek(G, (0, 0, 0), .17, .30, 3, 0); rumput(110, G, .10, .19, (0, 0, .23)); return B
def a4a(f=1):
    """sorot sandal jepit: langkah pertama bapak, wajah belum kelihatan"""
    set_(False); cahaya_(z=1); langkah = dict(kaki_ki=(-.13, -.20, .06), kaki_ka=(.13, .16, 0), arah_ki=(-16, 0, -10)) if f else dict(kaki_ki=(-.13, .14, 0), kaki_ka=(.13, -.20, .06), arah_ka=(-16, 0, 10)); bapak_kresek((.08, -.6, 0), 8, **langkah, ka=(.36, .05, .72), siku_ka=(1, .3, 0)); kam((-.04, -.6, .80), 2.25, 5, 8, fok=(0, -.95, .35), f=.45)
def a4b():
    """sales pura-pura sibuk; bapak bengong di tengah"""
    set_(); cahaya_(); z = meja_spv(-1.0, .20, -.68); bapak_kresek((.02, 2.3, 0), -2, ka=(.44, -.18, 1.38), siku_ka=(1, .1, -.5), bentuk_ka='buka', jempol_ka=(-1, 0, 0), kepala_rot=(-2, 0, 0))
    P(Aron((1.02, -.52, 0), -30, K), mulut='gol', mata='lebar', naik=3, lirik=(3, 3), alis=-.3, ki=(-.17, -.42, .98), ka=(.10, -.44, .98), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), kepala_rot=(-3, 0, 22), condong=(4, 0, 0)); laptop((.40, -1.06, z), 48, 1.12, 108)
    I = P(Ilham((-.94, -.30, 0), 14, K), mulut='', mata='buka', lirik=(-3, 3), naik=2, ka=(.14, -.42, 1.13), siku_ka=(1, .1, -.5), bentuk_ka='ponsel', jempol_ka=(0, 0, -1), kepala_rot=(-2, 0, -6)); bicara(I, 'u'); kam((.05, 0, 1.70), 5.25, 8, fok=(0, -.8, 2.4), f=.75)
def a4c():
    """Hendra menunjuk Dio: Dio, urus."""
    set_(); cahaya_(); bapak_kresek((.16, 3.4, 0), 0, ka=(.27, -.12, .68)); H = P(Hendra((-.80, -.50, 0), 26, K), mulut='', mata='lebar', alis=.2, lirik=(2, 0), ka=(.38, -.40, .96), siku_ka=(.8, .2, -1), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), ki=(-.31, -.13, .70), siku_ki=(-1, .3, .2), kepala_rot=(2, 0, 10)); bicara(H, 'u')
    P(Tokoh('dio', (.92, -.40, 0), -16, K), 'm', mata='lebar', alis=-.7, naik=3, lirik=(-3, 0), ki=(-.10, -.32, .98), siku_ki=(-1, .2, -.5), bentuk_ki='tunjuk', jempol_ki=(0, -.2, 1), kepala_rot=(0, 5, -4), keringat=1); kam((.05, 0, 1.96), 4.85, 6, fok=(0, -.8, 2.4), f=.6)
def a5():
    """isi kresek: rumput; Dio bingung"""
    set_(); cahaya_(); z = meja_spv(-1.0, nama=-.70); G = empty((.02, -1.02, z)); kresek(G, w=.33, h=.36); rumput(620, G, .25, .56, (0, 0, .20), 4, .5)
    B = P(Juragan((-.74, -.05, 0), 20, K), mulut='', ka=(.20, -.42, 1.02), siku_ka=(1, .3, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.28, -.34, .92), siku_ki=(-1, .3, -.3), bentuk_ki='buka', jempol_ki=(1, 0, .4), lirik=(2, -1), kepala_rot=(3, 0, 6)); bicara(B, 'nyengir')
    P(Tokoh('dio', (.76, -.05, 0), -20, K), 'o', mata='lebar', alis=-.5, naik=2, lirik=(-3, -2), ka=(.34, -.20, 1.50), siku_ka=(1, 0, -.5), bentuk_ka='tunjuk', jempol_ka=(-1, 0, 0), ki=(-.24, -.36, 1.00), siku_ki=(-1, .3, -.4), bentuk_ki='buka', jempol_ki=(-1, 0, .2), kepala_rot=(6, 9, -4), keringat=1); kam((.05, 0, 1.76), 4.75, 4, fok=(0, -.7, 2.0), f=.8)
def kresek_uang(z, x=0, y=-1.02, s=1, tumpah=True):
    """kresek tegak penuh uang, sisa rumput di bibirnya"""
    G = empty((x, y, z), 0, s); kresek(G, w=.36, h=.46, gagang=False, seed=5)
    for i, (px, py, h, r) in enumerate(((-.19, .13, .40, (76, 12, 12)), (.19, .14, .41, (76, -13, -12)), (.0, .18, .50, (78, 2, 3)), (-.11, .0, .35, (70, 9, 8)), (.13, .0, .37, (70, -10, -9)), (.0, -.13, .31, (62, 2, 2)))): gepok(G, (px, py, h), r, 1.18)
    for a in range(7): t = 2*pi*a/7+.3; rumput(9, G, .05, .15, (.34*Co(t), .26*S(t), .36), 20+a, 1.5)
    return G
def a6a():
    """rumput diangkat, di bawahnya uang"""
    set_(False); cahaya_(); z = meja_spv(-1.0, nama=-.76); kresek_uang(z, .0, -1.02, 1.25)
    for x, h, r in ((-.72, 0, 12), (.70, 0, -10), (.68, .108, 8)): gepok(None, (x, -1.12, z+h), (0, 0, r), 1.3)
    B = P(jari(Juragan((-.42, .10, -.18), 10, K), ka=(.5, -.5, .1)), mulut='', mata='sipit', ka=(.40, -.40, 1.335), siku_ka=(1, .2, -.5), bentuk_ka='kepal', jempol_ka=(-.5, 0, 1), ki=(-.33, -.36, .95), siku_ki=(-1, .3, -.3), bentuk_ki='buka', jempol_ki=(1, 0, .4), lirik=(1, -2), kepala_rot=(3, -3, 0)); bicara(B, 'nyengir')
    q = dunia(B, (.45, -.45, 1.36)); g = rumput(240, None, .10, .52, q+Vector((0, -.02, -.02)), 5, .85); g2 = rumput(110, None, .09, .24, q, 6, .7); g2.rotation_euler[0] = pi
    R = random.Random(3)
    for i in range(16): l = rumput(1, None, .001, .17, (q.x+R.uniform(-.42, .25), q.y-.05+R.uniform(-.1, .1), q.z-R.uniform(.15, .62)), 40+i, .4); l.rotation_euler = (R.uniform(0, 6), R.uniform(0, 6), 0)
    kam((.0, -.5, 1.66), 3.6, 19, fok=(0, -1.0, 1.8), f=.8)
def a6b(f=1):
    """Aron langsung memijat: Ayah!"""
    set_(); cahaya_(); z = meja_spv(-1.05, nama=.0); kresek_uang(z, .66, -.98, .86)
    for x, y, h, r in ((-.62, -1.05, 0, 10), (-.60, -1.05, .108, -6), (-.63, -1.05, .216, 9)): gepok(None, (x, y, z+h), (0, 0, r), 1.45)
    B = P(Juragan((-.14, -.10, -.36), 0, K), mulut='', mata='sipit', ki=(-.40, -.30, .97), siku_ki=(-1, .2, 0), ka=(.40, -.30, .97), siku_ka=(1, .2, 0), kepala_rot=(-1, -7, -8)); bicara(B, 'nyengir')
    A_ = P(jari(Aron((.50, .36, 0), -10, K), ki=(-.25, -.75, -.62), ka=(-.10, -.75, -.66)), 'tawa', mata='sipit', ki=(-.50, -.36, 1.075 if f else 1.11), ka=(-.09, -.42, 1.055 if f else 1.025), siku_ki=(-1, .1, .6), siku_ka=(1, .1, .5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), kepala_rot=(4, 11, 4), condong=(2, 4, 0))
    for q, a0, a1 in ((dunia(A_, (-.50, -.45, 1.05)), 110, 200), (dunia(A_, (-.09, -.51, 1.03)), -30, 60)): gerak(q, .20, a0, a1)
    P(Tokoh('dio', (-1.02, .50, 0), 20, K), 'nganga', mata='lebar', naik=4, alis=-.5, lirik=(3, -2), kepala_rot=(4, 0, 4)); kam((-.08, 0, 1.70), 4.75, 6, fok=(0, -.4, 2.2), f=.8)
def a7():
    """dua pikap; Hendra menggeser Dio"""
    set_(); cahaya_(); B = Juragan((-.98, -.62, 0), 14, K); dua_jari(B, -1); jari(B, ki=(-.10, -.15, 1)); P(B, mulut='', ka=(.30, -.13, .68), ki=(-.26, -.44, 1.02), siku_ki=(-1, .1, -.6), bentuk_ki='dua', jempol_ki=(1, 0, 0), kepala_rot=(0, 0, 6)); bicara(B, 'a')
    H = P(Hendra((.16, -.30, 0), -22, K), mulut='', mata='lebar', alis=-6, naik=2, lirik=(-3, 0), ki=(-.24, -.34, .98), siku_ki=(-1, .2, -.4), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.50, -.02, 1.16), siku_ka=(.3, -.5, -.8), bentuk_ka='buka', jempol_ka=(0, 0, 1), kepala_rot=(3, 0, -6), condong=(0, -4, 0)); bicara(H, 'nyengir')
    P(Tokoh('dio', (.92, -.30, 0), -14, K), 'protes', mata='lebar', alis=-.6, naik=1, lirik=(-3, 1), ki=(-.40, -.26, .86), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.40, -.20, 1.40), siku_ka=(1, 0, -.5), bentuk_ka='buka', jempol_ka=(-1, 0, 0), condong=(0, 10, 0), kepala_rot=(0, 5, -8), kaki_ki=(-.02, -.02, .10), kaki_ka=(.26, 0, 0), keringat=1); kam((.06, 0, 1.92), 5.6, 2.5, fok=(0, -.6, 2.4))
def a8a():
    """Pikapnya buat Jenderal: bapak menunjuk; semua menoleh"""
    set_(); cahaya_(); kursi_spv(.06, -1.0, 0); Jenderal((.06, -1.05, 0), 0, K, 'duduk', 0, (-5, 0, 0), 0); K_ = dict(mata='lebar', naik=4)
    B = P(jari(Juragan((-1.10, -1.55, 0), 22, K), ka=(1, .1, .25)), mulut='', ka=(.42, -.30, 1.10), siku_ka=(.8, .3, -.9), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), lirik=(1, 0), kepala_rot=(0, 0, 0)); bicara(B, 'a')
    H = P(panik(Hendra((1.16, -.10, 0), -20, K)), mulut='', **K_, alis=-8, ki=(-.16, -.30, 1.02), ka=(.16, -.30, 1.02), siku_ki=(-1, .3, -.4), siku_ka=(1, .3, -.4), lirik=(-3, -2), kepala_rot=(5, 0, -4), keringat=2); bicara(H, 'nganga')
    P(Tokoh('dio', (-.50, 3.1, 0), 4, K), 'nganga', **K_, alis=-.6, lirik=(1, -3), kepala_rot=(5, 0, 0)); P(Aron((.66, 3.1, 0), -4, K), mulut='kaget', **K_, alis=-.6, lirik=(-1, -3), kepala_rot=(5, 0, 0)); kam((.04, 0, 1.78), 5.6, 13, fok=(0, -.8, 2.2), f=.9)
def a8b():
    """close-up Jenderal: tenang, sangat bos"""
    set_(); cahaya_(); kursi_spv(0, -.50, 0); Jenderal((0, -.55, 0), 0, K, 'duduk', 0, (-9, 0, 9), .15); kam((0, -.5, 2.28), 2.15, -3, fok=(0, -1.0, 2.5), f=.45)
jenderal.POSE['cap_spk'] = {-1: ((-.42, -.24, 1.02), (.0, -.70, 1.045), (.06, -.12, -1)), 1: ((.42, -.18, .98), (.42, -.50, .915), (-.05, -.15, -1))}
jenderal.POSE['cap_turun'] = {-1: ((-.40, -.30, 1.02), (.055, -.80, .915), (.0, -.02, -1)), 1: jenderal.POSE['cap_spk'][1]}
def a9a(f=1):
    """close-up cap kuku di SPK"""
    set_(False); cahaya_(); kursi_spv(0, .05); z = meja_spv(x=0, nama=-.72); Jenderal((0, 0, 0), 0, K, 'cap_spk' if f else 'cap_turun', 0, (16, 0, -4), 0, .4); spk(None, (-.02, -1.02, z+.008), (-90, 0, 0), 1.18, bool(f)); E = empty((-.12, -.80, z), 0, 1)
    box((.27, .19, .033), (.50, -1.08, z), mat('#22252A', .4), None, .008); box((.23, .15, .008), (.50, -1.08, z+.033), mat('#C01523', .8), None, .002); f and pancar((.08, -1.24, z+.02), 9, (.13, .26), 0, 2-2/9, .013, 1, .12); kam((0, -.75, 1.42), 2.5, 28, fok=(0, -1.0, 1.35), f=.8)
jenderal.POSE['sodor'] = {-1: ((-.40, -.24, 1.02), (-.27, -.62, .915), (0, -.10, -1)), 1: ((.40, -.22, .98), (.34, -.62, 1.08), (.9, -.25, .10))}
def a9b():
    """SPK bercap kuku disodorkan ke Dio"""
    set_(); cahaya_(); kursi_spv(-.46, .05); z = meja_spv(x=-.40, nama=-.46); Jenderal((-.46, 0, 0), 10, K, 'sodor', 0, (0, 0, 18), .8)
    grup(lambda: (cyl(.075, .045, (0, 0, .0), mat('#8E1420', .5), None, .006, n=32), tokoh.selang([(0, 0, .04), (0, 0, .10), (0, 0, .16), (0, 0, .19)], [.040, .026, .032, .037], mat('#9A5A2C', .35, 0, .5), None, 10)), loc=(-.30, -1.12, z)); box((.27, .19, .033), (.10, -1.12, z), mat('#22252A', .4), None, .008); box((.23, .15, .008), (.10, -1.12, z+.033), mat('#C01523', .8), None, .002)
    spk(None, (.54, -.87, 1.70), (-6, 4, -2), 1.22)
    P(jari(Tokoh('dio', (1.10, -.27, 0), -14, K), ki=(-1, -.10, .05)), 'm', mata='lebar', alis=-.3, naik=1, lirik=(-3, -2), ki=(-.010, -.415, 1.00), siku_ki=(-1, .2, -.8), bentuk_ki='jepit', jempol_ki=(0, 0, 1), ka=(.27, -.12, .68), kepala_rot=(5, 0, -4)); kam((.20, 0, 1.74), 5.25, 4, fok=(0, -.8, 2.2), f=.8)

def tarik_dasi(H, ujung):
    """lepaskan dasi dari badan lalu tarik ke mulut Jenderal (titik dunia)"""
    bpy.context.view_layer.update(); nama = ('#B3101F', '#8E0A17', '#E8C46A', 'gold')
    for o in list(H.badan.children):
        if not o.data or not getattr(o.data, 'materials', None) or not o.data.materials or not any(w in o.data.materials[0].name for w in nama): continue
        if o.type == 'MESH': V = [o.matrix_local @ v.co for v in o.data.vertices]
        else: V = [Vector(p.co[:3]) for sp in o.data.splines for p in sp.points]
        x0, x1, z0, z1 = min(v.x for v in V), max(v.x for v in V), min(v.z for v in V), max(v.z for v in V)
        if -.075 < x0 and x1 < .075 and z0 > .60 and z1 < 1.115: bpy.data.objects.remove(o)
    M = H.badan.matrix_world; a = M @ Vector((0, H.torso(0, 1.10, .02).y, 1.105)); b = Vector(ujung); m = mat('#B3101F', .42, 0, .15); N, V, W = 40, [], []; d = (b-a); up = Vector((0, 0, 1)); sp = d.cross(Vector((0, 1, 0))).normalized()
    for i in range(N+1):
        u = i/N; p = a.lerp(b, u)+Vector((0, -.10*S(pi*u), -.10*S(pi*u))); w = .036+.075*min(1, u/.8); V += [p+sp*w*x+Vector((0, -.018*(1-x*x)+.012*S(u*16+x*2), 0)) for x in (-1, -.5, 0, .5, 1)]
    o = mesh(V, [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(N) for j in range(4)], m, None, 180); o.data.materials.append(mat('#E8C46A', .5)); o.modifiers.new('t', 'SOLIDIFY').thickness = .012
    for f in o.data.polygons:
        i = min(f.vertices)//5
        if i % 6 == 3: f.material_index = 1

def a10a(f=1):
    """Hendra menyogok dengan rumput; Jenderal buang muka"""
    set_(); cahaya_(); kursi_spv(-.62, -.55, -8); Jenderal((-.62, -.60, 0), -8, K, 'duduk', 0, (-8, 0, -34) if f else (2, 0, 16), -.3 if f else .5)
    H = P(Hendra((.88, -.30, 0), -34, K), mulut='', mata='sipit', alis=-7, naik=3, lirik=(-3, -1), ki=(-.10, -.45, 1.02), siku_ki=(-1, .2, -.5), ka=(.10, -.45, 1.02), siku_ka=(1, .2, -.5), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), condong=(12, -4, 0), kepala_rot=(-6, 0, -4)); bicara(H, 'nyengir')
    G = empty((0, -.55, 1.03), parent=H.badan); rumput(200, G, .055, .34, (0, 0, .02), 5, .75); g2 = rumput(70, G, .045, .16, (0, 0, -.02), 6, .6); g2.rotation_euler[0] = pi; kam((.05, 0, 1.90), 5.0, 4, fok=(0, -.8, 2.3), f=.7)
def makan_dasi(buka=.30):
    set_(); cahaya_(); kursi_spv(-.72, -.62, 30); J = Jenderal((-.72, -.67, 0), 30, K, 'duduk', buka, (0, 0, 14), .5)
    H = P(panik(Hendra((.66, -.42, 0), -20, K)), mulut='', mata='lebar', alis=-9, naik=5, lirik=(-3, -3), ka=(.42, -.30, 1.16), siku_ka=(1, .1, -.7), ki=(-.40, -.02, 1.36), siku_ki=(-1, .3, -.6), bentuk_ki='buka', jempol_ki=(1, 0, 0), condong=(5, -7, 0), kepala_rot=(-6, 8, -2), keringat=3); bicara(H, 'protes')
    G = empty((.43, -.38, 1.16), parent=H.badan); rumput(170, G, .045, .30, (0, 0, .02), 5, .75); g2 = rumput(60, G, .035, .14, (0, 0, -.02), 6, .6); g2.rotation_euler[0] = pi
    bpy.context.view_layer.update(); tarik_dasi(H, J.kpl.matrix_world @ Vector((.03, -.275, -.090))); return J, H
def a10b(f=1):
    """dasi Hendra dikunyah, dari dekat"""
    makan_dasi(.30 if f else .10); kam((-.06, -.5, 2.24), 3.95, 1, fok=(0, -.75, 2.3), f=.7)
def a10c():
    """Dio datar: Dia nggak bisa disogok, Pak."""
    makan_dasi(); lampu_area((-1.5, -8, 3.6), 1.6, 60, '#FFE6C8', (.5, -3, 2.3))
    P(Tokoh('dio', (.60, -3.1, 0), -8, K), 'datar', mata='sipit', alis=0, lirik=(0, 0), ki=(-.12, -.30, .92), ka=(.12, -.30, .86), siku_ki=(-1, .2, -.3), siku_ka=(1, .2, -.3), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), kepala_rot=(2, 0, 4)); kam((.10, -3, 2.05), 3.7, 3, fok=(.6, -3.5, 2.4), f=.42)

# pose kedua: nama shot + '_0'
for q_ in ('a1b', 'a3', 'a4a', 'a6b', 'a9a', 'a10a', 'a10b'): globals()[q_+'_0'] = lambda f=globals()[q_]: f(0)
SUARA = dict(a3=['hendra'], a4c=['hendra'], a5=['dio'], a6a=['juragan'], a6b=['aron', 'juragan'], a7=['juragan', 'hendra', 'dio'], a8a=['juragan'], a9b=['dio'], a10a=['hendra'], a10b=['hendra'], a10c=['dio'])
RAUT = dict(a3=dict(e=(13, 2.5, 8, -2, 4.4, 1)), a4c=dict(e=(13, 2.5, 8, -2, 4.4, 1)), a10b=dict(e=(12, 3, 8.5, -3.2, 4.4, 1), a=(12.5, 4.2, 13, -3.8, 4.6, 1)), a10c=dict(e=(8.5, 1.2, 5.5, -.5, 2.6, 0), a=(8.5, 2.2, 9, -.3, 3, 1)))      # raut marah, panik, datar: sudut mulut tidak naik
def varian(folder, n, w, h, spp):
    """render hanya kotak wajah untuk tiap bentuk mulut -> n_<tokoh>_<vokal>.png dan n_varian.json"""
    import json, time
    from bpy_extras.object_utils import world_to_camera_view as wc
    VOKAL.update(RAUT.get(n, {}))
    s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; kotak = {}
    for T, lama in list(BICARA.items()):
        nm = type(T).__name__.replace('Tokoh', 'Dio').lower()
        if nm not in SUARA.get(n, ()): continue
        bpy.context.view_layer.update(); M = T.kpl.matrix_world; P_ = [wc(s, s.camera, M @ (tokoh_titik(T, x, y))) for x in (-34, 0, 34) for y in (-60, -34, -6)]; X = [p.x for p in P_]; Y = [p.y for p in P_]
        x0, x1, y0, y1 = max(0, min(X)-.012), min(1, max(X)+.012), max(0, min(Y)-.006), min(1, max(Y)+.004)
        if x1-x0 < .03: continue
        r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, y0, y1; kotak[nm] = [x0, 1-y1, x1-x0, y1-y0]
        for v in ('m', 'a', 'e', 'o', 'u'):
            q = time.time()
            for o in BICARA[T]: T.sementara.remove(o); bpy.data.objects.remove(o)
            bicara(T, v); render(os.path.abspath(f'{folder}/{n}_{nm}_{v}.png'), w, h, spp); print(n, nm, v, round(time.time()-q), 'dtk', flush=True)
        r.use_border = False
    json.dump(kotak, open(f'{folder}/{n}_varian.json', 'w'))
def tokoh_titik(T, az, el):
    with konteks(T):
        tokoh.AKTIF[0] = True
        try: return tokoh.kepala(az, el, .02)
        finally: tokoh.AKTIF[0] = False

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 48; jenderal.PADAT = float(A[4]) if len(A) > 4 else 1; os.makedirs(A[0], exist_ok=True)
    import time
    for n in A[1].split(','):
        t = time.time(); reset(); BICARA.clear(); globals()[n](); s = bpy.context.scene; s.cycles_curves.shape = 'RIBBONS'; s.cycles.adaptive_threshold = .03
        if VARIAN: varian(A[0], n, round(1080*k), round(1920*k), spp); continue
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); print(n, round(time.time()-t), 'dtk', flush=True)
