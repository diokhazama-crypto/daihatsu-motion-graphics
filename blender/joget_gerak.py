"""Gerak "Joget Closing": memakai adegan joget.py (tata letak yang sudah disetujui) lalu menganimasikannya di setiap frame (30 fps).
Latar digambar sekali per adegan; tiap frame hanya kotak di sekitar tokoh yang dirender.
python joget_gerak.py <folder> <f0,f120,...> [skala] [sampel] [bagian/jumlah] [langkah]
Gambar yang keadaannya sama (fase joget, mulut, posisi) hanya digambar sekali; <folder>/peta.json = frame video -> nama gambar."""
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
URUT = [0, 120, 255, 300, 390, 480, 555, 645, 690, 735, 810, 870, 960, 990, 1050, 1125, 1140, 1215, 1240, 1560]
SIKLUS = 26

# ---------------------------------------------------------------- mulut dari suara
def jalur_mulut():
    """vokal per frame: vokal tiap kata dibagi rata di bagian kata yang bersuara; None = diam"""
    v, sr = sf.read(f'{AKAR}/public/joget-closing/vo-joget-closing.wav'); n = sr//30; e = np.sqrt((v[:len(v)//n*n].reshape(-1, n)**2).mean(1)); M = [None]*1260
    W = [w for s in json.load(open(f'{AKAR}/src/joget/transkrip.json'))['segments'] for w in s['words']]
    for i, w in enumerate(W):
        a = round(w['start']*30); b = min(round(W[i+1]['start']*30) if i+1 < len(W) else 1260, round(w['end']*30)+6); F = [f for f in range(max(0, a), min(b, 1260)) if e[f] > .022]
        t = w['word'].strip().lower().replace('spk', 'espeka').replace('10', 'sepuluh'); L = [c for c in t if c in 'aiueo']; bibir = t[0] in 'mbp'
        for j, f in enumerate(F): k = min(len(L)-1, j*len(L)//max(1, len(F))); awal = j*len(L)/max(1, len(F))-k; M[f] = 'm' if (bibir and j < 2 and len(F) > 6) or (len(L) > 1 and k and awal < .12) else L[k]
    return M
# kamera lebih jauh dari gambar persetujuan (permintaan pemilik): badan utuh sampai sepatu, ruang teks di atas kepala; (lensa, tinggi titik pandang, geser x)
KAMERA = {0: (53, 2.65, 0), 120: (57, 2.5, 0), 555: (52, 2.45, 0, 7), 1050: (52, 2.45, 0, 8), 255: (55, 2.6, 0), 300: (55, 2.6, 0), 390: (58, 2.45, 0), 480: (55, 2.6, 0), 645: (55, 2.6, 0), 690: (72, 2.25, 0), 735: (54, 2.6, 0), 810: (55, 2.6, 0), 870: (58, 2.45, 0), 960: (72, 2.25, 0), 990: (55, 2.6, 0), 1125: (53, 2.65, 0), 1140: (64, 1.9, 0), 1215: (64, 1.9, 0)}
PEMBICARA = {0: ('dio', 'tawa'), 255: ('Polisi', 'm'), 300: ('dio', 'tawa'), 390: ('Hendra', 'geram'), 480: ('Hendra', 'nyengir'), 645: ('Kacab', 'm'), 690: ('Hendra', 'm'), 810: ('Kacab', 'm'), 960: ('Kacab', 'nganga'), 990: ('OB', 'nyengir')}
KERAS = {0: 'teriak', 390: 'teriak', 960: 'teriak'}                          # adegan berteriak: vokal a dan e dibuka lebar

# kedip: adegan -> [(frame mulai, siapa)]; lamanya 4 frame. 1 = pembicara, 2 = tokoh lain
KEDIP = {0: [(84, 1)], 255: [(281, 1)], 300: [(326, 2), (370, 1), (374, 2)], 390: [(412, 2), (450, 1), (466, 2)], 480: [(498, 2), (514, 1), (536, 2), (548, 1)], 645: [(675, 1)], 690: [(726, 1)], 735: [(761, 2), (793, 2)], 810: [(836, 2), (862, 1)], 990: [(1044, 1)]}
def keadaan(f, M):
    """(adegan, fase, mulut, langkah): satu-satunya masukan gambar"""
    a = [x for x in URUT[:-1] if x <= f][-1]; ad = a; k = (f-a)/2; fm = a+(f-a)//2*2
    jk = 1260 if ad == 1240 else max(x for x in (0, 555, 870, 1050) if x <= f); P = (f-jk) % SIKLUS; m = '-'
    if ad in PEMBICARA:
        m = M[fm]; m = PEMBICARA[ad][1] if m is None else KERAS[ad] if ad in KERAS and m in 'ae' else m
        if f == 0: m = 'teriak'
    X = 0
    if ad == 120: X = min(k, 28)
    elif ad in (390, 960): X = min(k, 6)
    elif ad == 870: X = k
    elif ad == 1125: P = 0; X = min(k, 3)
    elif ad == 1140: P = (f-1140) % SIKLUS; X = min(max(0, (f-1146)/2), 12)+(20 if 1190 <= f < 1193 else 0)
    elif ad == 1215: P = (f-1215) % SIKLUS; X = min(k, 12)
    if ad == 1140 and X >= 20: X = 20
    if ad == 1240: X = min(f-1240, 180)                                     # sesudah 180 frame semua sudah masuk: tinggal siklus joget
    else: X += next((100*w for a_, w in KEDIP.get(ad, ()) if a_ <= f < a_+4), 0)
    return ad, P, m, X
nama = lambda q: f'f{q[0]:04d}_{q[1]:02d}_{q[2].replace("-", "x")}_{int(q[3]):02d}'+('' if q[3] == int(q[3]) else 'h')      # h = setengah langkah

def rencana(ad):
    M = jalur_mulut(); return {f: keadaan(f, M) for i, a in enumerate(URUT[:-1]) if a == ad for f in range(a, URUT[i+1])}

# ---------------------------------------------------------------- panggung: benda dibuat sekali, sesudahnya hanya digerakkan
def pasang():
    global J, bpy, math, Vector, Q, pi, si
    import joget as J, bpy, math; from mathutils import Vector; pi = math.pi; si = math.sin
    asli = {n: getattr(J, n) for n in ('pose', 'joget', 'spk_', 'ponsel', 'ember', 'kain_pel', 'kipas', 'kam', 'pegang_pel', 'set_kantor', 'set_rapat', 'set_jalan', 'hendra_kaku', 'bicara')}; J._asli = asli
    class Q_: pass
    Q = Q_(); Q.simpan = {}; Q.n = {}; Q.st = None
    def ingat(n, buat, ubah=None):
        i = Q.n[n] = Q.n.get(n, -1)+1; k = (n, i)
        if k not in Q.simpan: Q.simpan[k] = buat()
        elif ubah: ubah(Q.simpan[k])
        return Q.simpan[k]
    u_ = lambda: Q.st[1]/13
    J.joget = lambda u, *a, **k: asli['joget'](u+u_(), *a, **k)
    def atur(G, loc, rot):
        G.location = loc; G.rotation_euler = [math.radians(a) for a in rot]
    def spk_(parent, loc, rot=(0, 0, 0), s=1, unit='1 UNIT'):
        if parent is not None and s > .8: g = goyang(); loc = (loc[0], loc[1], loc[2]+g[0]); rot = (rot[0], rot[1]+g[1], rot[2])
        return ingat('spk', lambda: asli['spk_'](parent, loc, rot, s, unit), lambda G: atur(G, loc, rot))
    def goyang():
        """tangan pemegang SPK ikut naik turun"""
        if Q.st[0] in (1125,): return 0, 0
        u = .5+u_(); return .045*(si(2*pi*u)), 6*(si(pi*u)-1)
    J.spk_ = spk_; J.ponsel = lambda parent, loc, rot=(0, 0, 0), s=1: ingat('hp', lambda: asli['ponsel'](parent, loc, rot, s), lambda G: atur(G, loc, rot))
    J.ember = lambda *a, **k: ingat('ember', lambda: asli['ember'](*a, **k)); J.kipas = lambda *a, **k: ingat('kipas', lambda: asli['kipas'](*a, **k)); J.kain_pel = lambda *a, **k: ingat('pel', lambda: asli['kain_pel'](*a, **k))
    for n in ('set_kantor', 'set_rapat', 'set_jalan'): setattr(J, n, lambda n=n, **k: ingat(n, lambda: (asli[n](**k), 1)[1]))
    def kam(t, *a, fok=None, **k):
        if Q.st[0] in KAMERA: lensa, z, x, *el = KAMERA[Q.st[0]]; t = (t[0]+x, t[1], z); a = (lensa, *(el or a[1:2]), *a[2:])
        def buat(): asli['kam'](t, *a, fok=fok, **k); return bpy.context.scene.camera.data.dof.focus_object
        def ubah(o): o.location = fok
        ingat('kam', buat, ubah)
    J.kam = kam
    for n in ('Tokoh', 'Aron', 'Haris', 'Ilham', 'Iqbal', 'Hendra', 'Polisi', 'Kacab', 'OB'):
        C = getattr(J, n)
        def buat(*a, C=C, n=n, **k):
            loc, rot = a[1:3] if n == 'Tokoh' else a[:2]; loc = geser(n, loc)
            a2 = (a[0], loc, *a[2:]) if n == 'Tokoh' else (loc, *a[1:]); return ingat(n, lambda: C(*a2, **k), lambda T: letak(T, loc))
        setattr(J, '_'+n, C); BUAT[n] = buat
    J.pegang_pel = pegang_pel; J.kertas_terbang = kertas; J.pose = pose; J.bicara = lambda *a, **k: None                       # bicara dipasang oleh pose()
BUAT = {}
def letak(T, loc): T.G.location = loc
def jenis(T): n = type(T).__name__; return 'dio' if n == 'Tokoh' else n
hal = lambda t: max(0, min(1, t))**2*(3-2*max(0, min(1, t)))
def geser(n, loc):
    ad, P, m, X = Q.st; X = X if ad == 1240 else X % 100
    if ad == 1240 and n in MASUK: e, sisi = MASUK[n]; return loc[0]+sisi*3.4*(1-hal((X-e)/42)), loc[1], 0
    if ad == 120 and n == 'OB': return (loc[0]+1.75*(1-X/28), loc[1], 0)
    if ad == 870 and n == 'OB': return (loc[0]-.10*hal(X/40), 2.7+3.9*(1-hal((X-1)/22))-.9*hal((X-20)/25), 0)
    return loc

def pegang_pel(B, bawah, atas, kibas=0):
    """tongkat pel mengikuti tangan; dibuat sekali lalu dipindah"""
    bpy.context.view_layer.update(); M = B.badan.matrix_world; a, b = M @ bawah, M @ atas; d = (b-a).normalized(); p = a-d*(a.z/d.z)
    if 'pel_' not in Q.simpan: G = J._asli['kain_pel'](p, d, 1.62, s=1.45, kibas=kibas); Q.simpan['pel_'] = (G, d.copy(), G.rotation_euler.to_matrix(), p.copy()); return G
    G, d0, R0, p0 = Q.simpan['pel_']; G.rotation_euler = (d0.rotation_difference(d).to_matrix() @ R0).to_euler(); G.location = p; return G

def kertas(n=9, seed=2, x=1.7, z=(3.0, 4.3)):
    """hujan SPK yang berulang tiap satu siklus joget"""
    import random; R = random.Random(seed)
    for i in range(7):
        ending = Q.st[0] == 1240; px, py, h, r = -x+2*x*(i+.5)/7+R.uniform(-.15, .15), R.choice((1.0, 2.0, 2.6)), R.random(), [R.uniform(-60, 60) for _ in range(3)]; a = R.choice((-1, 1))
        for c in range(4): t = (c+(h+Q.st[1]/SIKLUS) % 1)/4; G = J.spk_(None, (px+.16*si(4*2*pi*t+i), py, 5.4-5.8*t), (r[0]+360*t*a, r[1]+25*si(8*pi*t), r[2]+360*t), .62, f'{1+i % 3} UNIT'); G.scale = (.62 if not ending or t*104 <= Q.st[3]-76 else 1e-4,)*3; G.location = G.location if G.scale[0] > .1 else (0, -1, 1.5)      # di ending: baru terlihat kalau sudah jatuh dari atas

campur = lambda A, B, t: {k: (tuple(x+(y-x)*t for x, y in zip(A[k], B[k])) if isinstance(A[k], tuple) else A[k]) for k in A}
def cermin(d):
    """tukar kiri dan kanan"""
    q = {}; tk = lambda v: (-v[0], *v[1:])
    for k, v in d.items(): b = k[:-2]+('ka' if k.endswith('_ki') else 'ki') if k.endswith(('_ki', '_ka')) else {'ki': 'ka', 'ka': 'ki'}.get(k, k); q[b] = (v[0], -v[1], -v[2]) if k in ('condong', 'kepala_rot') or k.startswith('arah') else tk(v) if isinstance(v, tuple) and k != 'lirik' else v
    return q
plus = lambda k, n, v, d0=(0, 0, 0): k.__setitem__(n, tuple(a+b for a, b in zip(k.get(n, d0), v)))

def pose(T, v=None, **k):
    ad, P, m, X = Q.st; kd, X = divmod(X, 100) if ad != 1240 else (0, X); n = jenis(T); s = si(pi*(.5+P/13)); s2 = si(2*pi*(.5+P/13)); joged = 'arah_ki' in k and 'pinggul' in k
    if ad in PEMBICARA and PEMBICARA[ad][0] == n:
        v, w = (None, m) if m == 'geram' else (m, None)
        if w: k['mulut'] = w
        buka = m not in ('m', 'geram', 'nyengir', 'tawa', 'nganga'); plus(k, 'kepala_rot', (-3 if buka else 0, 0, 0))
        if m in ('m', 'geram', 'nyengir') and ad in (480, 690): plus(k, 'kepala_rot', (2, 0, 0))
    diam = (ad == 555 and n == 'Hendra') or ad in (1125, 1140, 1215) or (ad == 735 and n == 'Hendra') or (ad == 810 and n == 'Hendra')
    hidup = 1 if ad == 120 else 1.8                       # tokoh yang mendengarkan tetap bergerak
    if hidup > 1 and not joged and not diam: plus(k, 'kepala_rot', (2.2*s2, 0, 0))
    if not joged and not diam: plus(k, 'condong', (0, 1.3*s*hidup, 0)); plus(k, 'kepala_rot', (0, -1.2*s*hidup, 2.0*s*hidup)); plus(k, 'pinggul', (0, 0, -.008*(1+s2)*hidup))
    for t in ('ki', 'ka'):
        if n == 'dio' and ad in (0, 120, 300, 1240) and k.get(t, (0, 0, 0))[2] > 1.30: plus(k, t, (0, 0, .045*s2))
    if ad == 120 and n == 'OB' and X < 28:                                     # berjalan dari kanan
        q = pi*X/3.5; k['kaki_ki'] = (-.13, -.16*si(q), .07*max(0, math.cos(q))); k['kaki_ka'] = (.13, .16*si(q), .07*max(0, -math.cos(q))); plus(k, 'condong', (0, 0, -22*hal((28-X)/6))); plus(k, 'kepala_rot', (0, 0, 14*hal((28-X)/6)))
    if ad == 1240 and n in MASUK and X < MASUK[n][0]+42:                       # masuk dari samping sambil melangkah, lalu menyatu dengan joget
        e, sisi = MASUK[n]; c = hal((MASUK[n][0]+42-X)/12); q = pi*(X-e)/7; J_ = {'kaki_ki': (-.17, -.17*si(q), .08*max(0, math.cos(q))), 'kaki_ka': (.17, .17*si(q), .08*max(0, -math.cos(q)))}
        for a_, b_ in J_.items(): k[a_] = tuple(x+(y-x)*c for x, y in zip(k[a_], b_))
        plus(k, 'condong', (0, 0, -sisi*24*c)); plus(k, 'kepala_rot', (0, 0, sisi*10*c))
    if ad == 390 and n == 'Hendra':                                            # gebrak meja di awal, lalu telunjuk menggoyang
        t = hal(X/4); k['condong'] = (7+7*(1-t), 0, 0); g = 0 if X < 3 else .05*s2; plus(k, 'ki', (0, 0, -.30*(1-t)+g)); plus(k, 'kepala_rot', (4*(1-t), 0, 0))
    if ad in (480,) and n == 'Hendra': plus(k, 'ki', (0, -.02*s2, .08*s)); plus(k, 'ka', (0, -.02*s2, -.08*s))
    if ad == 255 and n == 'Polisi': plus(k, 'ki', (0, -.03*s2, .03*s2))
    if ad == 690 and n == 'Hendra': plus(k, 'ka', (0, -.05*max(0, s2), 0))     # menepuk dada
    if n == 'Hendra' and ad in (735, 810):                                     # senam kaku: patah-patah ke kiri dan kanan
        gerak = {q: k.pop(q) for q in list(k) if q in ('ki', 'ka', 'siku_ki', 'siku_ka', 'jempol_ki', 'jempol_ka', 'condong', 'pinggul', 'kaki_ki', 'kaki_ka', 'arah_ki', 'arah_ka', 'kepala_rot')}; gerak = {**dict(arah_ki=(0, 0, -12), arah_ka=(0, 0, 12), kepala_rot=(0, 0, 0)), **gerak}
        b = P/13; t = hal((b % 1)/.88); t = t if b < 1 else 1-t; t = 1-t; k |= campur(cermin(gerak), gerak, t); k['pinggul'] = (k['pinggul'][0], 0, -.03-.05*si(pi*t))
    if ad == 960 and n == 'Kacab': t = hal(X/3); plus(k, 'condong', (-10*(1-t), 0, 0)); plus(k, 'pinggul', (0, 0, .05*si(pi*min(1, X/5))))
    if ad == 960: k['naik'] = k.get('naik', 0)*hal((X+1)/3)
    if ad == 870 and n == 'Hendra': k['kepala_rot'] = (0, 0, 20*hal((X+2)/5)); k['naik'] = 3*hal(X/5)
    if ad == 1125: k['lirik'] = (0, 0) if X < 2 else (-3, -3)
    if ad == 1140:
        if X == 20: k['mata'] = 'sipit'
        else: t = hal(X/12); k['kepala_rot'] = (2+12*t, 0, 5*t); k['condong'] = (1+7*t, 0, 0); k['pinggul'] = (0, 0, -.05*t); k['alis'] = -.3-.7*t; k['ki'] = (-.12, -.42, .98-.02*t); v = 'nganga' if X < 4 else 'protes'
        if X == 20: k['kepala_rot'] = (14, 0, 5); k['condong'] = (8, 0, 0); k['pinggul'] = (0, 0, -.05); v = 'protes'
    if ad == 1140: plus(k, 'kepala_rot', (1.2*s2, 1.5*s, 2.5*s)); plus(k, 'condong', (.8*s2, 1.6*s, 0)); plus(k, 'pinggul', (.012*s, 0, -.006*(1+s2)))      # napas dan goyang lemas
    if ad == 1215:                                                             # kaget, lalu melompat senang
        t = hal((X-2)/4); k['ka'] = tuple(a+(b-a)*t for a, b in zip((.20, -.40, .98), k['ka'])); k['naik'] = 5*hal(X/2); v = 'nganga' if X < 3 else 'tawa'; k['angkat'] = .16*max(0, si(pi*(X-2)/5)) if 2 < X < 7 else 0; k['kepala_rot'] = (10-9*hal(X/3)+2*s2*hal(X/6), 4*s*hal(X/6), 3*s*hal(X/6)); plus(k, 'condong', (0, 3*s*hal(X/6), 0)); plus(k, 'ka', (0, 0, .05*s2*hal(X/6)))
    if kd and kd == (1 if ad in PEMBICARA and PEMBICARA[ad][0] == n else 2) and k.get('mata', 'buka') in ('buka', 'lebar', 'sipit') and not (ad == 735 and n == 'Hendra'): k['mata'] = 'senang'
    if v: k['mulut'] = ''
    if isinstance(T, J._Haris): k.setdefault('brosur', False)
    T.pose(**{**J.KK, **J.LEPAS, **k}); v and J._asli['bicara'](T, v, J.MULUT_Y.get(type(T))); return T

# ending: siapa masuk, mulai frame ke berapa sesudah 1240, dari sisi mana
MASUK = {'Aron': (34, -1), 'OB': (48, 1), 'Haris': (74, -1), 'Iqbal': (84, 1), 'Kacab': (108, 1), 'Hendra': (134, -1)}
def f1240():
    """ending: Dio lanjut joget, teman-teman masuk satu per satu, SPK berjatuhan"""
    X = Q.st[3]; ada = lambda n: X >= MASUK[n][0]; j = J.joget; J.set_kantor(); J.dio_awal(J.Tokoh('dio', (0, -1.45, 0), 2, J.K), 'tawa', mata='lebar' if X < 30 else 'senang')
    if ada('Aron'): J.pose(J.Aron((-1.42, -.55, 0), 8, J.K), 'tawa', **j(1.5, 'angkat', 1.1, mata='senang'))
    if ada('OB'): J.ob_pel(J.OB((1.50, -.60, 0), -8, J.K), .5)
    if ada('Haris'): J.pose(J.Haris((-2.25, 1.0, 0), 10, J.K), 'tawa', **j(.5, 'angkat', 1.1, mata='sipit'))
    if ada('Iqbal'): J.pose(J.Iqbal((2.30, 1.0, 0), -10, J.K), 'tawa', **j(1.5, 'angkat', 1.1, mata='senang'))
    if ada('Kacab'): J.pose(J.Kacab((.80, 1.55, 0), -4, J.K), 'tawa', **j(1.5, 'gantian', 1.1, mata='sipit', alis=-.4))
    if ada('Hendra'): J.pose(J.Hendra((-.78, 1.55, 0), 4, J.K), 'nyengir', **j(.5, 'angkat', .9, mata='sipit', alis=-5))
    if X >= 76: J.kertas_terbang(7, 5)
    J.kam((0, 0, 2.35), 47, 9, fok=(0, -.6, 2.3), f=1.6)

def pintu(X):
    """daun pintu: berayun terbuka di delapan frame pertama"""
    D = Q.simpan.setdefault('pintu', next((o for o in bpy.data.objects if o.type == 'EMPTY' and abs(o.location.x-(J.PX_-.72)) < 1e-4 and abs(o.location.y-4.62) < 1e-3), None)); D.rotation_euler[2] = math.radians(84*hal(X/5)-6*si(pi*hal((X-5)/5)))

def bergerak():
    """semua benda yang bergerak: tokoh beserta bawaannya, kertas, pel, daun pintu"""
    P = [v.G if hasattr(v, 'badan') else v for (k, v) in Q.simpan.items() if k != 'pel_' and k[0] not in ('kam', 'ember', 'set_kantor', 'set_rapat', 'set_jalan')]+([Q.simpan['pel_'][0]] if 'pel_' in Q.simpan else []); P = [o for o in P if isinstance(o, bpy.types.Object)]; O = set(P)
    for o in P: O |= set(o.children_recursive)
    return [o for o in O if o.type in ('MESH', 'CURVE', 'FONT', 'SURFACE')]
def kotak(w, h):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene; X, Y = [], []
    for o in bergerak():
        if o.name.startswith('jh'): continue                                    # jahitan: batasnya jauh lebih besar dari bentuknya
        e = o.evaluated_get(dg)
        for c in e.bound_box: p = w2c(sc, sc.camera, e.matrix_world @ Vector(c)); X.append(p.x); Y.append(p.y)
    return max(0, int(min(X)*w)-34), max(0, int(min(Y)*h)-46), min(w, int(max(X)*w)+34), min(h, int(max(Y)*h)+30)
def tempel_(latar, potong, x0, y0, x1, y1, w, h, p=26):
    """potongan (y dari bawah) di atas latar, tepinya dibaurkan"""
    n, m = y1-y0, x1-x0; a = lambda k, awal, akhir: np.minimum(np.clip((np.arange(k)+.5)/p, 0, 1) if awal else 1, np.clip((k-np.arange(k)-.5)/p, 0, 1) if akhir else 1)*np.ones(k)
    A = (a(n, y1 < h, y0 > 0)[:, None]*a(m, x0 > 0, x1 < w)[None])[..., None]; o = latar.copy(); t = h-y1; o[t:t+n, x0:x1] = np.clip(potong[..., :3]*A+latar[t:t+n, x0:x1]*(1-A)+.5, 0, 255).astype(np.uint8); return o

def main():
    import cv2
    A = sys.argv[1:]; sk = float(A[2]) if len(A) > 2 else .6667; spp = int(A[3]) if len(A) > 3 else 6; bag, jml = map(int, (A[4] if len(A) > 4 else '0/1').split('/')); lg = int(A[5]) if len(A) > 5 else 1; os.makedirs(A[0], exist_ok=True); pasang(); w, h = round(1080*sk), round(1920*sk)
    for n in ('Tokoh', 'Aron', 'Haris', 'Ilham', 'Iqbal', 'Hendra', 'Polisi', 'Kacab', 'OB'): setattr(J, n, BUAT[n])
    for ad in (int(x.strip('f')) for x in A[1].split(',')):
        L = sorted(set(rencana(ad).values()), key=lambda q: (q[3], q[1], q[2]))[::lg]; L = L[len(L)*bag//jml:len(L)*(bag+1)//jml]; L = [q for q in L if not os.path.exists(f'{A[0]}/{nama(q)}.png')]
        if not L: continue
        J.reset(); Q.simpan.clear(); sc = bpy.context.scene; sc.render.use_persistent_data = True; latar = None; isi = -1; lp = os.path.abspath(f'{A[0]}/latar_{ad:04d}.png')
        for q in L:
            t = time.time(); Q.st = q; Q.n.clear(); (f1240 if ad == 1240 else getattr(J, f'f{ad}'))()
            if ad == 870: pintu(q[3] % 100)
            sc.cycles.adaptive_threshold = .05; sc.cycles.seed = 1; tmp = os.path.abspath(f'{A[0]}/tmp_{nama(q)}.png')
            if latar is None:
                if not os.path.exists(lp):
                    B = bergerak(); [setattr(o, 'hide_render', True) for o in B]; sc.render.use_border = False; J.render(tmp, w, h, 12); os.replace(tmp, lp); [setattr(o, 'hide_render', False) for o in B]
                latar = cv2.imread(lp)
            if len(Q.simpan) != isi: isi = len(Q.simpan); sc.render.use_border = False; J.render(tmp, 36, 64, 1)       # pancing: batas benda baru benar sesudah satu render
            t1 = time.time(); x0, y0, x1, y1 = kotak(w, h); R = sc.render; R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = (x0+.01)/w, (x1+.01)/w, (y0+.01)/h, (y1+.01)/h
            J.render(tmp, w, h, spp); c = cv2.imread(tmp); assert c.shape[:2] == (y1-y0, x1-x0), (c.shape, (y1-y0, x1-x0)); cv2.imwrite(tmp, tempel_(latar, c, x0, y0, x1, y1, w, h)); os.replace(tmp, f'{A[0]}/{nama(q)}.png'); print('SELESAI', nama(q), 'bangun', round(t1-t, 1), 'render', round(time.time()-t1, 1), 'luas', round((x1-x0)*(y1-y0)/w/h, 2), flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'rencana':
        N = 0
        for a in URUT[:-1]: D = rencana(a); u = len(set(D.values())); N += u; print(a, u)
        print('jumlah gambar', N); json.dump({f: nama(q) for a in URUT[:-1] for f, q in rencana(a).items()}, open(sys.argv[2], 'w')); print(''.join(((x or '.')[0]) for x in jalur_mulut()[0:350]))
    else: main()
