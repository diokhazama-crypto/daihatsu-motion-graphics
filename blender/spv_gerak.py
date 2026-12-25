"""Animasi "SPV Baru Kami": pose 3D dihitung tiap frame, 30 fps, kamera diam (geseran pelan dibuat saat menyusun).
python spv_gerak.py <folder> <b1,b3..b10> [skala] [sampel] [langkah] [frame mulai] [frame selesai]     frame = detik video x 30
<folder>/<adegan>/latar.png = gambar penuh; 0000.png ... = isi KOTAK. Bisa dilanjutkan. Susun dengan scripts/spv_susun.py."""
from baru_satu_gerak import *
import json, jenderal, ruang
from spv_kambing import *
from baru_satu_gerak import kedip, mulut, hidup, jalur, tambah, tangan_di, lembut, LEBAR, S2, langkah_
J_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../src/spv/jadwal.json')))
AWAL = {s['nama']: s['a'] for s in J_['shot']}; AKHIR = {s['nama']: s['b'] for s in J_['shot']}; PINDAH = .55; jenderal.PADAT = .30
KOTAK = dict(b1=(.02, .34, .98, .88), b3=(.28, .34, 1, .88), b4=(.08, .37, 1, .88), b5=(.08, .33, 1, .88), b6=(0, .38, 1, .87), b7=(.06, .33, 1, .88), b8=(.04, .33, 1, .89), b9=(.12, .39, 1, .87), b10=(.06, .34, 1, .88))
_pose = tokoh.Tokoh.pose
def pose_cepat(s, *a, **k):
    """hapus bagian lama sekaligus (jauh lebih cepat daripada satu per satu)"""
    L = [o for o in s.sementara]; D = {o.data for o in L if o.data}; bpy.data.batch_remove(L); bpy.data.batch_remove([d for d in D if d.users == 0]); s.sementara = []; return _pose(s, *a, **k)
tokoh.Tokoh.pose = pose_cepat
SUARA_ = ['dio', '', 'hendra', '', 'hendra', 'hendra', 'dio', 'juragan', 'aron', 'juragan', 'juragan', 'hendra', 'hendra', 'dio', 'juragan', '', 'dio', 'dio', 'hendra', 'hendra', 'dio']
LEBAR.update(e=(14, 1.2, 8, 3.2, 4.4), u=(5.6, 3.6, 7, 0, 0), nganga=(8.5, 6, 17, 0, 0), datar=(8.5, .9, 2.4, -.5, 1.4), protes=(12, 3, 7, -4, 4), kaget=(6.5, 5, 9, 0, 0))
EJA_ = {'spk': 'espeka', 'spv': 'espeve', 'ac': 'ase', 'dp-nya': 'depenya', 'spv-nya': 'espevenya'}
SK = {}
for s_, k_ in zip(SUARA_, J_['kalimat']):
    for w_ in k_['kata']:
        q_ = re.sub('[^a-z-]', '', w_['t'].lower()) if 're' in globals() else ''.join(c for c in w_['t'].lower() if c.isalpha() or c == '-'); V_ = [c for c in EJA_.get(q_, q_) if c in 'aiueo'] or ['e']; d_ = max(.14, w_['b']-w_['a'])/len(V_)
        SK.setdefault(s_, []).extend((w_['a']+d_*i-.03, max(.15, d_*1.15), v) for i, v in enumerate(V_))
def ucap(siapa, t): q = [(b, S(pi*seg(t, a, d))**1.1) for a, d, b in SK.get(siapa, ()) if a <= t <= a+d]; return q, min(1, sum(x for _, x in q))
FASE = dict(dio=.3, hendra=1.7, juragan=3.1, aron=4.4, ilham=5.2, haris=2.4)
def kd(siapa, t): f = FASE[siapa]; return kedip(t, *[f*.4+i*2.35+.5*S(i*2.1+f) for i in range(16)])
def atur(T, k, t, siapa, diam='senyum', g=1, anggun=1):
    """napas dan ayunan, gerak bicara, kedip, lalu pasang pose dan mulut. diam = bentuk mulut saat tidak bicara, atau daftar (bentuk, berat)"""
    hidup(k, t, FASE[siapa], g); q, w = ucap(siapa, t); tambah(k, kepala_rot=(3.4*w*anggun, 0, 1.8*S2(t, 1.5, FASE[siapa])*w), condong=(1.4*w*anggun, 0, 0)); D_ = diam if isinstance(diam, list) else [(diam, 1)]
    pasang_pose(T, k, kd(siapa, t), [(n, b*max(0, 1-w)+.004) for n, b in D_]+q)
HADAP = dict(DASAR, mata='buka'); HH = dict(DH, mata='buka')
def bentuk(k, t, *L):
    """ganti bentuk tangan/mata pada waktu tertentu"""
    for t0, d in L:
        if t >= t0: k.update(d)
    return k
def lompat(t, a, d=.32, h=.12):
    """(angkat, gepeng, turun ancang-ancang)"""
    u = seg(t, a, d); return h*S(pi*u), 1-.05*S(pi*seg(t, a+d, .20)), -.05*S(pi*seg(t, a-.16, .20))
def hop(k, t, a, d=.32, h=.12): x, g, z = lompat(t, a, d, h); k['angkat'] = k.get('angkat', 0)+x; k['gepeng'] = k.get('gepeng', 1)*g; tambah(k, pinggul=(0, 0, z))
def berjalan(T, k, t, titik, a, d, arah0, arah1, putar=.38, tas=False):
    """jalan dari titik[0] ke titik[1]; telapak yang menapak tidak meluncur. arah1 = hadap akhir (derajat)"""
    A, B = Vector((*titik[0], 0)), Vector((*titik[1], 0)); u = seg(t, a, d); e = u*(1+.0) if u < .7 else .7+.3*(1-max(0, 1-(u-.7)/.3)**1.6)*.72+.3*.28*io((u-.7)/.3)
    T.G.location = A.lerp(B, e); pt = io(seg(t, a+d-putar*.75, putar)); T.G.rotation_euler[2] = math.radians(lerp(arah0, arah1, pt)); j = (1-pt)*seg(t, a-.01, .02) if t >= a else 1
    (ly, lz), (ry, rz), p = langkah_((B-A).length*e/T.G.scale[0]); x = S(2*pi*p)*j; tambah(k, pinggul=(0, 0, j*(-.035+.022*abs(Co(2*pi*p)))), condong=(4*j, 0, 7*x), kepala_rot=(-2*j, 0, -6*x))
    L, R = k['kaki_ki'], k['kaki_ka']; k['kaki_ki'] = (lerp(L[0], -.10, j), lerp(L[1], ly, j), lerp(L[2], lz, j)+.05*S(pi*seg(t, a+d-.10, .20))); k['kaki_ka'] = (lerp(R[0], .10, j), lerp(R[1], ry, j), lerp(R[2], rz, j)+.05*S(pi*seg(t, a+d+.06, .20))); k['arah_ki'] = tuple(v*(1-j) for v in k['arah_ki']); k['arah_ka'] = tuple(v*(1-j) for v in k['arah_ka'])
    q = lambda s, z: (s*.30, -s*.26*S(2*pi*p+pi/2), z)
    if not tas: k['ki'] = tuple(lerp(m, n, j) for m, n in zip(k['ki'], q(-1, .72)))
    if tas != 'dua': k['ka'] = tuple(lerp(m, n, j) for m, n in zip(k['ka'], q(1, .72)))
    return j, x

class Kambing:
    """Jenderal yang bisa digerakkan: kepala, telinga, rahang, kartu lewat sendi; lengan dibangun ulang hanya saat berubah"""
    def __init__(s, loc, rot, pose='duduk', marah=0, lirik=0): s.loc, s.rot, s.dasar, s.marah, s.lirik, s.kunci, s.benda = loc, rot, pose, marah, lirik, None, []; s.J = None
    def bangun(s, lengan, buka):
        kunci = (tuple(round(x, 3) for e in (-1, 1) for v in lengan[e] for x in v), bool(buka), round(s.lirik, 2))
        if kunci == s.kunci: return
        for o in s.benda:
            if o.name in bpy.data.objects: d = o.data; bpy.data.objects.remove(o); d and d.users == 0 and (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.hair_curves if hasattr(bpy.data, 'hair_curves') and isinstance(d, bpy.types.Curves) else bpy.data.curves).remove(d)
        ada = set(bpy.data.objects); nm = 'duduk' if s.dasar == 'duduk' else 'gerak_'; simpan = jenderal.POSE.get(nm); jenderal.POSE[nm] = lengan; s.J = Jenderal(s.loc, s.rot, K, nm, 1 if buka else 0, (0, 0, 0), s.lirik, s.marah)
        if simpan: jenderal.POSE[nm] = simpan
        s.kunci = kunci; s.benda = [o for o in bpy.data.objects if o not in ada]; dekat = lambda p: next(o for o in s.J.kpl.children if o.type == 'EMPTY' and (o.location-Vector(p)).length < .004); s.rahang = dekat((0, -.03, -.05)); s.tel = {q: dekat((q*.118, .03, .115)) for q in (-1, 1)}; s.krt = next((o for o in s.J.badan.children if o.type == 'EMPTY' and abs(o.location.z-.795) < .002), None); s.dsr = s.J.badan.location.copy()
    def pose(s, t, lengan=None, buka=None, kepala=(0, 0, 0), telinga=(0, 0), geser=(0, 0, 0), condong=(0, 0, 0), kunyah=0, g=1):
        s.bangun(lengan or jenderal.POSE[s.dasar], buka is not None); A = s.J.badan; s.J.G.location = Vector(s.loc)+Vector(geser); A.rotation_euler = [math.radians(x+y) for x, y in zip(condong, (.7*g*S2(t, .4), .6*g*S2(t, .33, 1), 0))]; n = 1+.010*S2(t, .5); A.scale = (1/math.sqrt(n), 1/math.sqrt(n), n)
        s.J.kpl.rotation_euler = [math.radians(x+y) for x, y in zip(kepala, (1.6*g*S2(t, .47, 2), 1.4*g*S2(t, .37), 2.4*g*S2(t, .31, 1)))]; s.rahang.rotation_euler = (math.radians(31*(buka or 0)+5*kunyah), math.radians(3*S2(t, 1.85)*min(1, kunyah)), math.radians(5*S2(t, 1.85, 1)*min(1, kunyah)))
        kb = sum(S(pi*seg((t+p) % 3.1, .3, .28))*S2(t, 5.5) for p in (0, 1.4)); s.tel[-1].rotation_euler = (math.radians(3*S2(t, .6)+telinga[1]), math.radians(3*S2(t, .52, 1)+telinga[0]+5*kb), 0); s.tel[1].rotation_euler = (math.radians(3*S2(t, .6, .7)+telinga[1]), math.radians(3*S2(t, .52, 1.8)+telinga[0]-5*kb), 0)
        if s.krt: s.krt.rotation_euler = (0, math.radians(3*S2(t, .8)+.5*condong[2]+.35*telinga[0]), 0)
def seling(a, b, u): return {s: tuple(tuple(lerp(x, y, u) for x, y in zip(p, q)) for p, q in zip(a[s], b[s])) for s in (-1, 1)}
def getar(t, a, f=4, r=6): return math.exp(-r*(t-a))*S(2*pi*f*(t-a)) if t > a else 0
def tampil(o, v):
    for q in [o, *o.children_recursive]: q.hide_render = not v
def panggung(fok=(0, -1, 2.3), z=2.80, tinggi=9.1, x=0): set_(); cahaya_(); kam((x, 0, z), tinggi, 6, 0, 14.5, fok, 1.1)

# ---------------------------------------------------------------- adegan; t = detik video
HANTAM = 1.10
def b1():
    """Jenderal menggebrak meja, semua sales melompat memberi hormat"""
    panggung(); kursi_spv(0, .05); z = meja_spv(nama=.06); G = Kambing((0, 0, 0), 0, 'gebrak_spv', 1); P_ = jenderal.POSE; X = []
    for x, y, r, v, w in ((-.80, -1.00, 14, (-1.0, .3, 3.3), 220), (-.62, -.92, -20, (-.5, .5, 4.1), -160), (.72, -1.0, 24, (.9, .2, 3.6), 190)): o = box((.34, .46, .006), (x, y, z+.006), mat('white', .7), None, 0, (0, 0, r)); X.append((o, Vector((x, y, z+.006+.009*len(X))), Vector(v), w, r))
    C = grup(cangkir, (0, 0, 0), loc=(.88, -.80, z), s=1.4); L = grup(lambda: (ledak((-.44, -1.10, z+.02), 105, 200), ledak((.48, -1.06, z+.02), -20, 75)))
    O = {'dio': hormat(Tokoh('dio', (-1.30, .65, 0), 12, K)), 'ilham': hormat_ka(Ilham((1.36, .65, 0), -12, K)), 'aron': hormat(Aron((-.72, 2.7, 0), 5, K)), 'haris': hormat_ka(Haris((.80, 2.7, 0), -5, K))}
    def pose(t):
        u = io(seg(t, .30, .46)); h = seg(t, HANTAM-.11, .11)**2; lg = seling(P_['gebrak_spv'], P_['angkat'], u) if t < HANTAM-.11 else seling(P_['angkat'], P_['gebrak_spv'], h); g = getar(t, HANTAM, 5, 6); buka = .15+.85*seg(t, .3, .25)*(1-.55*seg(t, .9, .12)) if t < HANTAM else lerp(1, .25, io(seg(t, 1.45, .5)))
        G.pose(t, lg, buka, (-6*u*(1-h)+12*S(pi*seg(t, HANTAM-.04, .26))-4, 3*S2(t, 5)*u*(1-h), 7*S2(t, .5)*seg(t, 1.3, .3)), (14*g, -10*u*(1-h)+9*g), (0, 0, -.02*g), (-6*u*(1-h)+7*S(pi*seg(t, HANTAM-.05, .3)), 0, 0))
        q = max(0, t-HANTAM)
        for o, p, v, w, r in X:
            d = p+v*q+Vector((.12*S(5*q), 0, -4.4*q*q)); lt = d.z < z+.006 and q > .1 and abs(d.x) < 1.0; o.location = d if not lt else Vector((d.x, d.y, z+.006)); o.location.z = max(.01, o.location.z); f = min(q, .9); o.rotation_euler = [math.radians(a) for a in (w*f*.5*(1-seg(q, .7, .3)), w*f*.4*(1-seg(q, .7, .3)), r+w*f)]
        C.location.z = z+.22*S(pi*seg(t, HANTAM, .30))+.05*S(pi*seg(t, HANTAM+.30, .16)); C.rotation_euler = (0, math.radians(12*getar(t, HANTAM, 3.4, 4)), 0); s = .7+.45*out(seg(t, HANTAM, .22)); tampil(L, HANTAM <= t < HANTAM+.30); L.location = ((0, -1.06*(1-s), (z)*(1-s))); L.scale = (s, 1, s)
        for i, (n, T) in enumerate(O.items()):
            ki = n in ('dio', 'aron'); a = HANTAM+.05+.05*i; H_ = HORMAT if ki else HORMAT_KA; sd = 'ki' if ki else 'ka'
            k = jalur(t, dict(HADAP, alis=0, lirik=((2, -1) if ki else (-2, -1)), kepala_rot=(4, 0, -4 if ki else 4)), (a, .22, dict(naik=4, alis=-.6, kepala_rot=(-5, 0, 0), lirik=(0, 0)), 'io'), (a+.14, .40, {sd: H_[sd], 'siku_'+sd: H_['siku_'+sd], 'condong': (-3, 0, 0), 'alis': .1}, 'pegas'))
            bentuk(k, t, (a+.02, dict(mata='lebar')), (a+.22, {'bentuk_'+sd: 'rapat', 'jempol_'+sd: H_['jempol_'+sd]})); hop(k, t, a+.04, .32, .16); atur(T, k, t, n, [('senyum', 1-seg(t, a, .1)), ('kaget', seg(t, a, .1)*(1-seg(t, a+.3, .1))), ('teriak', seg(t, a+.3, .1)*(1-seg(t, 1.98, .15))), ('diam', seg(t, 1.98, .15))], .8)
    return pose

def b2(): panggung(); kursi_spv(0, .05); meja_spv(nama=.06); return lambda t: None

def b3():
    """Pak Hendra menggebrak papan target kosong, Dio terlonjak"""
    panggung(); papan_kosong((-.92, .45, 2.95), 2.55, 2.15, True); H = Hendra((.52, -.18, 0), -14, K); D = Tokoh('dio', (1.62, -.75, 0), -26, K); L = grup(lambda: pancar_papan(Vector((-.42, .28, 1.92)))); P0 = Vector((-.42, .26, 1.92)); GB = (4.62, 5.43, 5.90)
    def pose(t):
        m = 0
        for g in GB: m = max(m, io(seg(t, g-.36, .21))*(1-seg(t, g-.13, .13)**2) if t < g else 0)
        k = jalur(t, dict(HH, mata='lebar', alis=.45, kepala_rot=(3, 0, 4), lirik=(1, 0), siku_ki=(-.4, -.6, -1), jempol_ki=(0, 0, 1), bentuk_ki='buka', condong=(2, -4, 0)), (4.95, .45, dict(kepala_rot=(5, 0, 14), lirik=(3, -1)), 'io'), (6.12, .4, dict(condong=(6, 0, 0), kepala_rot=(6, 0, 16), alis=.6), 'io'))
        k['urat'] = 1 if t > 4.6 else 0; tambah(k, condong=(-4*m, 7*m, 0), pinggul=(.03*m, 0, 0)); gt = sum(getar(t, g, 6, 9) for g in GB); tambah(k, kepala_rot=(3*gt, 0, 0)); tangan_di(H, k, P0+Vector((.10*m, -.55*m, .42*m))); atur(H, k, t, 'hendra', 'diam')
        g = max([a for a in GB if a <= t] or [0]); s = .65+.45*out(seg(t, g, .18)); tampil(L, 0 < t-g < .28); L.scale = (s,)*3; L.location = P0*(1-s)
        k = jalur(t, dict(HADAP, mata='buka', lirik=(-3, 1), kepala_rot=(0, 0, -6)), (4.64, .40, dict(ki=(-.17, -.27, .95), ka=(.17, -.27, .95), siku_ki=(-1, .5, -.3), siku_ka=(1, .5, -.3), alis=-.9, naik=3, condong=(-7, 4, 0)), 'pegas'), (5.45, .4, dict(condong=(-9, 6, 0), kepala_rot=(-3, 0, -10)), 'pegas'), (5.92, .4, dict(condong=(-5, 2, 0), kepala_rot=(8, 0, -2), lirik=(-2, -2)), 'pegas'))
        bentuk(k, t, (4.62, dict(mata='lebar', keringat=1))); [hop(k, t, g+.04, .26, h) for g, h in zip(GB, (.13, .06, .06))]; r = .006*seg(t, 4.8, .3); tambah(k, ki=(r*S2(t, 5.1), 0, r*S2(t, 4.3)), ka=(r*S2(t, 4.7, 1), 0, r*S2(t, 5.3))); atur(D, k, t, 'dio', [('senyum', 1-seg(t, 4.6, .1)), ('protes', seg(t, 4.6, .1))])
    return pose
def pancar_papan(p):
    for a in range(9): u = 2*pi*a/9+.2; d = Vector((Co(u), -.15, S(u))); tokoh.selang([p+d*.30, p+d*.52], [.024, .003], mat('#FFC21F', .5, emit=.6), None, 5)

def tas_bapak(B):
    G = empty((0, 0, 0), parent=B.badan); kresek(G, (0, 0, 0), .17, .30, 3, 0); rumput(110, G, .10, .19, (0, 0, .23)); return G
def bawa(B, G, k, t, x=0): q = k['ki']; G.location = (q[0]-.02, q[1]-.03, q[2]-.43); G.rotation_euler = (math.radians(6*S2(t, 1.3)), math.radians(5*S2(t, .9, 1)+6*x), 0)
BAPAK = dict(HH, alis=-.15, ki=(-.36, -.16, .80), siku_ki=(-1, .3, -.2), jempol_ki=(1, -.3, 0))

def b4():
    """sales pura-pura sibuk (laptop mati, HP terbalik); bapak masuk membawa kresek"""
    panggung(); z = meja_spv(-1.0, .28, -.70); laptop((.52, -1.06, z), 48, 1.12, 108); B = Juragan((3.4, 1.7, 0), 0, K); G = tas_bapak(B); A = Aron((1.12, -.42, 0), -26, K); I = Ilham((-1.22, -.35, 0), 16, K)
    def pose(t):
        k = jalur(t, dict(BAPAK), (7.55, .35, dict(kepala_rot=(0, 0, 18), lirik=(2, 0)), 'io'), (7.95, .40, dict(kepala_rot=(-2, 0, -14), lirik=(-3, 0), ka=(.42, -.18, 1.36), siku_ka=(1, .1, -.5), naik=2), 'pegas')); bentuk(k, t, (8.0, dict(bentuk_ka='buka', jempol_ka=(-1, 0, 0)))); j, x = berjalan(B, k, t, ((3.1, 1.75), (-.02, 1.75)), 5.75, 1.85, -84, -2, tas=True); bawa(B, G, k, t, x); atur(B, k, t, 'juragan', 'senyum', 1-.6*j)
        q = lambda f, p: .030*max(0, S2(t, f, p)); k = jalur(t, dict(HADAP, mata='lebar', ki=(-.17, -.42, 1.00), ka=(.10, -.44, 1.00), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), kepala_rot=(4, 0, 10), condong=(5, 0, 0), alis=-.2, naik=2, lirik=(-1, -3)), (7.05, .30, dict(lirik=(-3, 2), kepala_rot=(-2, 0, -10)), 'io'), (7.60, .28, dict(lirik=(-1, -3), kepala_rot=(5, 0, 12), alis=-.5), 'io'))
        tambah(k, ki=(.012*S2(t, 2.1), 0, q(3.7, 0)), ka=(.012*S2(t, 1.7), 0, q(4.1, 2.6)), kepala_rot=(1.6*S2(t, 2.6), 0, 0)); atur(A, k, t, 'aron', [('senyum', .3), ('nyengir', .7*seg(t, 7.5, .2)+.01)])
        k = jalur(t, dict(HADAP, ka=(.14, -.42, 1.13), siku_ka=(1, .1, -.5), bentuk_ka='ponsel', jempol_ka=(0, 0, -1), kepala_rot=(4, 0, -4), lirik=(-1, -3), alis=-.1), (7.20, .3, dict(lirik=(3, 1), kepala_rot=(0, 0, 14), naik=3), 'io'), (7.80, .28, dict(lirik=(-2, -2), kepala_rot=(5, 0, -8), naik=2), 'io')); bentuk(k, t, (7.2, dict(mata='lebar')))
        tambah(k, ka=(.010*S2(t, 1.9), 0, .016*S2(t, 2.8)), kepala_rot=(1.5*S2(t, 2.2), 0, 0)); atur(I, k, t, 'ilham', [('diam', .5), ('u', .5)])
    return pose

def b5():
    """Hendra menunjuk Dio untuk mengurus bapak"""
    panggung(); B = Juragan((.10, 2.5, 0), 0, K); G = tas_bapak(B); H = Hendra((-1.06, -.50, 0), 24, K); D = Tokoh('dio', (1.10, -.40, 0), -18, K)
    def pose(t):
        k = jalur(t, dict(BAPAK, kepala_rot=(0, 0, 14)), (9.1, .5, dict(kepala_rot=(-8, 0, -16), lirik=(-2, 3)), 'io'), (10.1, .5, dict(kepala_rot=(2, 0, 4), lirik=(0, 0)), 'io')); x = S2(t, .55); tambah(k, pinggul=(.02*x, 0, 0), condong=(0, 2*x, 0)); bawa(B, G, k, t); atur(B, k, t, 'juragan', 'senyum')
        TJ = dict(ka=(.42, -.38, 1.16), siku_ka=(.8, .2, -1)); k = jalur(t, dict(HH, mata='lebar', alis=.2, lirik=(2, 0), kepala_rot=(2, 0, -14)), (8.42, .30, dict(ka=(.24, -.20, 1.05), siku_ka=(1, .2, -.7), condong=(-3, 0, 0), kepala_rot=(0, 0, 6)), 'io'), (8.66, .42, dict(TJ, condong=(5, 3, 0), kepala_rot=(4, 0, 12)), 'pegas'), (9.62, .40, dict(ka=(.36, -.28, .98), kepala_rot=(-2, 0, -20), lirik=(-3, 1), condong=(0, 0, 0)), 'io'), (10.02, .45, dict(ka=(.46, -.26, .92), siku_ka=(1, .2, -.4), naik=2, kepala_rot=(0, 6, 8), lirik=(2, 0)), 'pegas'))
        bentuk(k, t, (8.55, dict(bentuk_ka='tunjuk', jempol_ka=(0, 0, 1))), (10.0, dict(bentuk_ka='buka', jempol_ka=(1, 0, .4)))); tambah(k, ka=(.05*S(pi*seg(t, 9.20, .30)), -.03*S(pi*seg(t, 9.20, .30)), .02*S(pi*seg(t, 9.2, .3)))); atur(H, k, t, 'hendra', 'diam')
        k = jalur(t, dict(HADAP, lirik=(-3, 0), kepala_rot=(0, 3, -6)), (8.72, .20, dict(naik=4, alis=-.6), 'io'), (9.00, .45, dict(ki=(-.10, -.32, .98), siku_ki=(-1, .2, -.5), kepala_rot=(-2, 5, 4), condong=(-4, 0, 0)), 'pegas'), (9.75, .45, dict(kepala_rot=(0, 0, 22), lirik=(-3, 2), condong=(0, -3, 0)), 'io'), (10.35, .45, dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), kepala_rot=(8, 0, -4), lirik=(-2, -2), alis=-.3, naik=1, condong=(4, 0, 0)), 'io'))
        bentuk(k, t, (8.75, dict(mata='lebar')), (9.05, dict(bentuk_ki='tunjuk', jempol_ki=(0, -.2, 1))), (10.45, dict(bentuk_ki='kepal', jempol_ki=(0, -1, 0)))); hop(k, t, 8.80, .28, .11); tambah(k, ki=(.03*S(pi*seg(t, 9.35, .22)), 0, 0)); atur(D, k, t, 'dio', [('senyum', 1-seg(t, 8.7, .1)), ('kaget', seg(t, 8.7, .1)*(1-seg(t, 9.6, .2))), ('diam', seg(t, 9.6, .2))])
    return pose

def b6():
    """rumput di kresek, ternyata uang di bawahnya, Aron memijat: Ayah!"""
    panggung(); z = meja_spv(-1.0, nama=-.74); U = kresek_uang(z, .30, -1.02, 1.12); g_ = empty((0, 0, 0)); rumput(330, g_, .24, .52, (0, 0, 0), 5, .75); g2 = rumput(130, g_, .10, .24, (0, 0, .02), 6, .5); g2.rotation_euler[0] = pi
    B = jari(Juragan((-.42, .02, 0), 8, K)); D = Tokoh('dio', (1.36, .02, 0), -20, K); A = Aron((-4.1, .62, 0), 60, K); R = random.Random(3); H0 = Vector((.30, -1.02, z+.50)); H1 = Vector((.34, -.62, 2.42)); X = []
    for i in range(16): o = rumput(1, None, .001, .17, (0, 0, -5), 40+i, .4); X.append((o, Vector((R.uniform(-.25, .3), R.uniform(-.1, .1), R.uniform(-.1, .1))), Vector((R.uniform(-.5, .5), R.uniform(-.2, .1), R.uniform(.2, 1.1))), R.uniform(-6, 6), 12.95+R.uniform(0, .30)))
    def pose(t):
        u = 0 if t < 12.80 else lembut((t-12.86)/.50); ambil = io(seg(t, 12.40, .34)); ln = io(seg(t, 14.15, .5)); titik = H0.lerp(H1, u); titik.x += .25*S(pi*min(1, u))*.4; titik += Vector((.02*S2(t, 1.1), 0, .035*S2(t, 1.5))); 
        k = jalur(t, dict(HH, alis=-.2, ki=(-.30, -.36, 1.02), siku_ki=(-1, .3, -.3), bentuk_ki='buka', jempol_ki=(1, 0, .4), ka=(.24, -.40, 1.10), siku_ka=(1, .2, -.5), bentuk_ka='buka', lirik=(2, -1), kepala_rot=(3, 0, 12), naik=1), (12.40, .4, dict(kepala_rot=(9, 0, 8), lirik=(2, -3), condong=(8, 3, 0)), 'io'), (12.88, .5, dict(kepala_rot=(-3, -4, 14), lirik=(3, 0), condong=(-3, -2, 0), naik=3), 'pegas'), (13.90, .4, dict(kepala_rot=(-2, -8, -14), lirik=(-3, 1), naik=2), 'io'), (14.75, .4, dict(kepala_rot=(0, 0, 4), lirik=(0, 0), naik=1), 'io'))
        pj = seg(t, 14.0, .3); tambah(k, ki=(0, 0, .02*S2(t, 1.4)), kepala_rot=(2.5*pj*S2(t, 3.2), 2*pj*S2(t, 1.6), 0), pinggul=(0, 0, .012*pj*S2(t, 3.2))); e = io(seg(t, 14.85, .35))*(1-seg(t, 16.0, .3)); tambah(k, ki=(.12*e, .06*e, .22*e)); ist = Vector((.10, -.72, z+.52)); tangan_di(B, k, ist.lerp(H0+Vector((-.02, .06, .10)), ambil) if t < 12.80 else titik+Vector((0, .02, .02)), 'ka'); bentuk(k, t, (12.70, dict(bentuk_ka='kepal', jempol_ka=(-.5, 0, 1))))
        s_ = seg(t, 12.9, .3); atur(B, k, t, 'juragan', [('senyum', 1-s_), ('nyengir', s_)]); g_.location = titik if t >= 12.80 else H0; g_.rotation_euler = (math.radians(5*S2(t, 1.5)*u), math.radians(12*S2(t, 1.1)*u*.5), 0)
        for o, p, v, w, a in X:
            q = t-a; tampil(o, 0 < q < 1.1); o.location = H0.lerp(H1, .8)+p+v*max(0, q)+Vector((.10*S(6*q), 0, -2.2*q*q)); o.location.z = max(z+.03, o.location.z) if o.location.y < -.6 else o.location.z; o.rotation_euler = (w*q, w*q*.7, 0)
        k = jalur(t, dict(HADAP, lirik=(-3, -2), kepala_rot=(6, 4, -4), naik=1), (11.15, .5, dict(ka=(.33, -.16, 1.60), siku_ka=(1, 0, -.5), alis=-.5, naik=2, kepala_rot=(4, 10, -6), condong=(3, 0, 0)), 'pegas'), (11.55, .4, dict(ki=(-.26, -.40, 1.04), siku_ki=(-1, .3, -.4), kepala_rot=(2, 6, -10), lirik=(-3, 1)), 'pegas'), (12.95, .16, dict(pinggul=(0, 0, -.04)), 'io'), (13.05, .45, dict(ki=(-.36, -.18, 1.16), ka=(.36, -.18, 1.16), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), naik=5, kepala_rot=(8, 0, -8), lirik=(-3, -3), condong=(-6, 0, 0), pinggul=(0, 0, 0)), 'pegas'), (13.95, .4, dict(lirik=(-3, 2), kepala_rot=(0, 0, -14), alis=-.2), 'io'), (14.7, .5, dict(ki=(-.27, -.14, .72), ka=(.27, -.14, .72), siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), condong=(0, 0, 0), naik=3, kepala_rot=(0, 7, -10)), 'io'))
        bentuk(k, t, (11.2, dict(bentuk_ka='tunjuk', jempol_ka=(-1, 0, 0), keringat=1)), (11.6, dict(bentuk_ki='buka', jempol_ki=(-1, 0, .2))), (12.98, dict(mata='lebar', bentuk_ka='buka', jempol_ka=(0, -1, 0))), (14.85, dict(bentuk_ki='kepal', bentuk_ka='kepal', jempol_ki=(0, -1, 0)))); g = seg(t, 11.5, .2)*(1-seg(t, 12.8, .15)); tambah(k, ka=(.012*g*S2(t, 3), 0, .014*g*S2(t, 3, 1))); hop(k, t, 13.06, .30, .13); n = seg(t, 13.0, .12); atur(D, k, t, 'dio', [('datar', 1-n), ('nganga', n*(1-.6*seg(t, 14.9, .3))), ('kaget', .6*seg(t, 14.9, .3))])
        k = jalur(t, dict(HADAP, mata='sipit', alis=-.2, naik=1), (13.98, .35, dict(kepala_rot=(3, 5, 4), condong=(4, 5, 0)), 'pegas')); j, x = berjalan(A, k, t, ((-4.1, .62), (-1.50, .16)), 13.02, .80, 80, 28, .30); pg = seg(t, 13.70, .20); p = S2(t, 3.2); tambah(k, pinggul=(0, 0, .014*pg*S2(t, 3.2, 1)), kepala_rot=(3*pg*S2(t, 1.6), 4*pg*S2(t, 1.6, 1), 0))
        if pg > 0:
            M_ = B.badan.matrix_world; k0 = dict(k); q = {}
            for sd, l, f in (('ki', (-.13, -.10, 1.20), p), ('ka', (-.24, .02, 1.17), -p)): kk = dict(k0); tangan_di(A, kk, M_ @ Vector(l)+Vector((0, 0, .035*f+.02)), sd); q[sd] = tuple(lerp(a, b, io(pg)) for a, b in zip(k0[sd], kk[sd]))
            k.update(q); bentuk(k, t, (13.8, dict(bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), siku_ki=(-.6, .2, .5), siku_ka=(1, .1, .4))))
        atur(A, k, t, 'aron', 'tawa', 1-.6*j)
    return pose

def b7():
    """dua pikap; Hendra menyelip dan menggeser Dio, Dio protes"""
    panggung(); B = Juragan((-1.34, -.55, 0), 16, K); dua_jari(B, -1); jari(B, ki=(-.10, -.15, 1)); H = Hendra((3.2, .95, 0), -80, K); D = Tokoh('dio', (.10, -.55, 0), -16, K); X0, X1 = .10, 1.42
    def pose(t):
        k = jalur(t, dict(HH, alis=-.2, lirik=(2, 0), kepala_rot=(0, 0, 10)), (16.42, .45, dict(ki=(-.26, -.40, 1.16), siku_ki=(-1, .1, -.6), kepala_rot=(-2, 0, 12), naik=2), 'pegas'), (17.55, .45, dict(kepala_rot=(-3, 0, 20), lirik=(3, 2), condong=(-4, 0, 0), naik=4), 'pegas'), (18.9, .5, dict(ki=(-.30, -.13, .70), condong=(0, 0, 0), naik=1), 'io'), (20.95, .5, dict(kepala_rot=(0, 5, 26), lirik=(3, 0), naik=3), 'io')); bentuk(k, t, (16.5, dict(bentuk_ki='dua', jempol_ki=(1, 0, 0))), (19.05, dict(bentuk_ki='kepal', jempol_ki=(0, -1, 0)))); tambah(k, ki=(0, 0, .03*S2(t, 2.0)*seg(t, 16.7, .2)*(1-seg(t, 18.9, .2)))); atur(B, k, t, 'juragan', 'senyum')
        k = jalur(t, dict(HH, mata='lebar', alis=-5, naik=1, lirik=(-3, 0)), (17.28, .42, dict(ka=(.46, -.05, 1.12), siku_ka=(.6, -.3, -.8), condong=(0, 9, 0), kepala_rot=(0, 0, -10)), 'pegas'), (17.70, .5, dict(ki=(-.14, -.26, 1.06), siku_ki=(-1, .2, -.6), condong=(-3, -3, 0), kepala_rot=(-3, 0, -18), ka=(.32, -.16, .72), siku_ka=(1, .3, .2)), 'pegas'), (18.55, .45, dict(ki=(-.36, -.36, 1.02), kepala_rot=(4, 0, -20), condong=(6, 0, 0)), 'pegas'), (19.42, .45, dict(ka=(.46, -.12, 1.24), siku_ka=(1, .1, -.6), kepala_rot=(0, 6, 8), lirik=(3, 0), condong=(0, 5, 0), ki=(-.30, -.13, .70)), 'pegas'), (20.10, .45, dict(kepala_rot=(3, -4, -20), lirik=(-3, 0), condong=(2, -3, 0)), 'io'), (20.95, .45, dict(ka=(.32, -.13, .70), siku_ka=(1, .3, .2), kepala_rot=(-6, 0, -8), lirik=(1, 3), condong=(-3, 0, 0), alis=-3), 'io'))
        bentuk(k, t, (17.3, dict(bentuk_ka='buka', jempol_ka=(0, 0, 1))), (17.8, dict(bentuk_ki='buka', jempol_ki=(0, 0, 1))), (18.0, dict(bentuk_ka='kepal', jempol_ka=(0, -1, 0))), (19.5, dict(bentuk_ka='buka', jempol_ka=(0, 0, 1), bentuk_ki='kepal', jempol_ki=(0, -1, 0))), (21.1, dict(bentuk_ka='kepal', jempol_ka=(0, -1, 0))))
        j, x = berjalan(H, k, t, ((3.2, .95), (-.06, .78)), 15.92, 1.34, -84, -8, .34); m = io(seg(t, 17.42, .50)); H.G.location = H.G.location+Vector((.14*m-.22*S(pi*m), -1.16*m, 0)); lk = S(pi*seg(t, 17.42, .24)); lk2 = S(pi*seg(t, 17.66, .24)); k['kaki_ki'] = (k['kaki_ki'][0], k['kaki_ki'][1], k['kaki_ki'][2]+.07*lk); k['kaki_ka'] = (k['kaki_ka'][0], k['kaki_ka'][1], k['kaki_ka'][2]+.07*lk2); tambah(k, ka=(.05*S(pi*seg(t, 19.62, .22))+.04*S(pi*seg(t, 19.95, .22)), 0, 0)); s_ = seg(t, 17.2, .3); atur(H, k, t, 'hendra', [('nyengir', .85), ('senyum', .15)], 1-.5*j)
        d = lembut((t-17.24)/.78); D.G.location.x = lerp(X0, X1, d)+.05*S(pi*seg(t, 19.64, .3)); D.G.rotation_euler[2] = math.radians(-16-4*d)
        k = jalur(t, dict(HADAP, lirik=(-3, 0), kepala_rot=(0, 3, -8), ki=(-.20, -.30, 1.0), siku_ki=(-1, .3, -.4), ka=(.20, -.30, 1.0), siku_ka=(1, .3, -.4), naik=1), (16.95, .35, dict(kepala_rot=(-2, 0, 16), lirik=(3, 1)), 'io'), (17.28, .40, dict(condong=(0, 15, 0), ki=(-.42, -.14, 1.12), ka=(.42, -.10, 1.34), siku_ki=(-1, .2, -.5), siku_ka=(1, 0, -.5), alis=-.6, naik=4, kepala_rot=(0, -6, -10), lirik=(-3, 0)), 'pegas'), (18.15, .5, dict(condong=(0, 0, 0), ki=(-.27, -.12, .72), ka=(.27, -.12, .72), siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), kepala_rot=(0, 5, -14), alis=-.3, naik=2), 'io'), (19.62, .4, dict(condong=(-3, 5, 0), kepala_rot=(-4, 0, -12), alis=.5, naik=2), 'pegas'), (20.80, .45, dict(ki=(-.30, -.34, 1.10), ka=(.40, -.24, 1.20), siku_ki=(-1, .2, -.6), siku_ka=(1, .1, -.6), condong=(7, -4, 0), kepala_rot=(3, 0, -14), alis=.6, naik=3), 'pegas'), (22.42, .5, dict(condong=(5, 0, 0), kepala_rot=(12, 0, -2), ki=(-.27, -.12, .70), ka=(.27, -.12, .70), siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), lirik=(0, -3), alis=-.5), 'io'))
        bentuk(k, t, (17.28, dict(mata='lebar', bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(-1, 0, 0))), (18.3, dict(bentuk_ki='kepal', bentuk_ka='kepal', jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0))), (20.85, dict(bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)))); g = seg(t, 21.0, .2)*(1-seg(t, 22.35, .2)); tambah(k, ki=(.03*g*S2(t, 1.9), 0, .08*g*S2(t, 1.9)), ka=(.03*g*S2(t, 1.9, 1), 0, .08*g*S2(t, 1.9, 1)), pinggul=(0, 0, -.02*g*abs(S2(t, 1.0)))); hop(k, t, 17.31, .34, .12); hop(k, t, 20.88, .26, .07); k['kaki_ki'] = (-.14, 0, .06*S(pi*seg(t, 17.58, .16))); n = seg(t, 17.26, .08)*(1-seg(t, 18.2, .3)); atur(D, k, t, 'dio', [('tawa', 1-seg(t, 17.21, .1)), ('nganga', n+.01), ('protes', seg(t, 17.26, .08)-n+.01)])
    return pose

def b8():
    """Jenderal meluncur masuk di kursi SPV; semua tersentak lalu memberi hormat"""
    panggung(); ku = grup(lambda: kursi_spv(0, 0, 0)); G = Kambing((.10, -1.10, 0), 0, 'duduk'); B = jari(Juragan((-1.42, -1.05, 0), 26, K), ka=(1, .1, .25)); H = panik(Hendra((1.68, .05, 0), -20, K)); D = hormat(Tokoh('dio', (-.72, 2.5, 0), 5, K)); A = hormat_ka(Aron((.80, 2.5, 0), -4, K))
    def pose(t):
        e = seg(t, 22.60, 1.12); e = 1-(1-e)**2.4; x = 3.3*(1-e); r = -16*(1-io(seg(t, 23.0, .7))); g = getar(t, 23.62, 1.5, 3.2); G.pose(t, None, None, (-4-3*io(seg(t, 24.65, .4)), 7*io(seg(t, 24.9, .4))-4*io(seg(t, 25.4, .35)), 5*g+10*io(seg(t, 24.0, .4))-14*io(seg(t, 24.72, .45))), (-20*(e-e*e)*2+9*g, 0), (x, 0, 0), (0, -3*(e-e*e)*2+3*g, 0), .6*seg(t, 24.5, .2)); G.J.G.rotation_euler[2] = math.radians(r); ku.location = (.10+x, -1.05, 0); ku.rotation_euler[2] = math.radians(r)
        k = jalur(t, dict(HH, alis=-.2, lirik=(2, 0), kepala_rot=(0, 0, 8)), (22.90, .5, dict(ka=(.44, -.30, 1.12), siku_ka=(.8, .3, -.9), kepala_rot=(-2, 0, 14), lirik=(3, 0), naik=2), 'pegas'), (24.75, .5, dict(ka=(.32, -.24, 1.02), kepala_rot=(3, 5, 4), naik=1), 'io')); bentuk(k, t, (22.98, dict(bentuk_ka='tunjuk', jempol_ka=(0, 0, 1))), (24.9, dict(bentuk_ka='buka', jempol_ka=(1, 0, .4)))); tambah(k, ka=(.05*S(pi*seg(t, 23.9, .3)), 0, .03*S(pi*seg(t, 23.9, .3)))); atur(B, k, t, 'juragan', 'senyum')
        k = jalur(t, dict(HH, mata='lebar', alis=-3, lirik=(2, -1), kepala_rot=(0, 0, 14)), (22.95, .5, dict(naik=4, alis=-8, kepala_rot=(4, 0, 0), lirik=(0, -2), condong=(-6, 0, 0)), 'pegas'), (23.45, .45, dict(ki=(-.16, -.30, 1.04), ka=(.16, -.30, 1.04), siku_ki=(-1, .3, -.4), siku_ka=(1, .3, -.4), kepala_rot=(5, 0, -6), lirik=(-3, -2)), 'pegas'), (24.85, .4, dict(kepala_rot=(3, 0, -22), lirik=(-3, 0), condong=(-3, 0, 0)), 'io')); bentuk(k, t, (23.0, dict(keringat=2))); hop(k, t, 23.02, .30, .13); r_ = .008*seg(t, 23.6, .2); tambah(k, ki=(r_*S2(t, 5), 0, r_*S2(t, 4.4)), ka=(r_*S2(t, 4.6), 0, r_*S2(t, 5.2))); n = seg(t, 22.9, .15); atur(H, k, t, 'hendra', [('senyum', 1-n), ('nganga', n)])
        for T, n_, sd, H_, a in ((D, 'dio', 'ki', HORMAT, 23.10), (A, 'aron', 'ka', HORMAT_KA, 23.18)):
            k = jalur(t, dict(HADAP, lirik=(2, -1), kepala_rot=(3, 0, 8)), (a, .3, dict(naik=4, alis=-.6, kepala_rot=(4, 0, 0), lirik=(0, -2)), 'io'), (a+.75, .45, {sd: H_[sd], 'siku_'+sd: H_['siku_'+sd], 'condong': (-3, 0, 0), 'kepala_rot': (-3, 0, 0)}, 'pegas')); bentuk(k, t, (a, dict(mata='lebar')), (a+.86, {'bentuk_'+sd: 'rapat', 'jempol_'+sd: H_['jempol_'+sd]})); hop(k, t, a+.05, .28, .12); hop(k, t, a+.80, .24, .08); m = seg(t, a, .1); atur(T, k, t, n_, [('senyum', 1-m), ('nganga', m*(1-seg(t, a+.8, .15))+.01), ('diam', seg(t, a+.8, .15))])
    return pose

jenderal.POSE['siaga'] = {-1: jenderal.POSE['cap_spk'][-1], 1: ((.40, -.22, .98), (.26, -.56, .930), (0, -.10, -1))}
def b9():
    """Jenderal mengecap SPK dengan kuku lalu menyodorkannya ke Dio"""
    panggung(); kursi_spv(-.62, .05); z = meja_spv(x=-.52, nama=-.52); P_ = jenderal.POSE; G = Kambing((-.62, 0, 0), 10, 'siaga', .4); D = Tokoh('dio', (1.22, -.32, 0), -18, K)
    KR = empty((0, 0, 0)); spk(KR, (0, 0, 0), (0, 0, 0), 1.22, True); cp = [o for o in KR.children_recursive if o.type == 'EMPTY' and abs(o.location.z+.185) < .002][0]; box((.27, .19, .033), (.10, -1.14, z), mat('#22252A', .4), None, .008); box((.23, .15, .008), (.10, -1.14, z+.033), mat('#C01523', .8), None, .002); L = grup(lambda: pancar((-.52, -1.22, z+.03), 9, (.15, .30), 0, 2-2/9, .014, 1, .12))
    P0, P1 = Vector((-.55, -1.10, z+.010)), Vector((.50, -.90, 1.72)); R0, R1 = (-90, 0, 0), (-8, 4, -4)
    def pose(t):
        a, b = P_['siaga'], P_['cap_turun']; tr = seling(a, b, 1); tr[1] = a[1]; so = dict(a); so[1] = P_['sodor'][1]; so[-1] = P_['sodor'][-1]
        an = jenderal.POSE['siaga']; naik = {-1: tuple(tuple(x+(0, 0, .16)[i] if j < 2 else x for i, x in enumerate(v)) for j, v in enumerate(an[-1])), 1: an[1]}
        u = io(seg(t, 25.80, .34)); h = seg(t, 26.20, .10)**2; bk = io(seg(t, 26.42, .26)); s_ = io(seg(t, 26.66, .42)); lg = seling(a, naik, u) if t <= 26.20 else seling(naik, tr, h) if t <= 26.42 else seling(tr, a, bk) if s_ == 0 else seling(seling(tr, a, bk), so, s_)
        G.pose(t, lg, None, (6*u*(1-s_)+9*S(pi*seg(t, 26.18, .3))-3*s_, 5*io(seg(t, 27.2, .4)), 20*s_-4), (9*getar(t, 26.30, 4, 5), 0), (0, 0, 0), (5*S(pi*seg(t, 26.16, .32)), 0, 4*s_), .5*seg(t, 27.2, .2)); tampil(cp, t >= 26.30); tampil(L, 26.30 <= t < 26.56); s = .7+.4*out(seg(t, 26.30, .18)); q = Vector((-.52, -1.22, z)); L.location = q*(1-s); L.scale = (s,)*3
        gb = io(seg(t, 27.25, .40)); P2 = P1+Vector((.10*gb, .02*gb, .02*S2(t, .9))); KR.location = P0.lerp(P2, s_)+Vector((0, -.10*S(pi*s_), .10*S(pi*s_))); KR.rotation_euler = [math.radians(lerp(x, y, s_)) for x, y in zip(R0, R1)]
        k = jalur(t, dict(HADAP, lirik=(-3, -2), kepala_rot=(5, 0, -6), naik=1), (26.02, .35, dict(ki=(-.27, -.12, .70), condong=(-4, 0, 0), kepala_rot=(-3, 0, -6), alis=.1, naik=2), 'pegas'), (26.75, .4, dict(kepala_rot=(4, 0, -8), condong=(5, 0, 0), alis=-.3), 'io'), (27.02, .35, dict(kepala_rot=(14, 0, -8), condong=(9, 0, 0), lirik=(-2, -2)), 'pegas'), (27.42, .45, dict(kepala_rot=(3, 0, -4), condong=(0, 0, 0), alis=-.5, lirik=(-3, -2)), 'pegas')); bentuk(k, t, (26.25, dict(mata='lebar')), (26.92, dict(bentuk_ki='buka', jempol_ki=(0, 0, 1), siku_ki=(-1, .2, -.8))))
        hop(k, t, 26.32, .24, .07); r = io(seg(t, 26.72, .32))
        if r > 0: kk = dict(k); tangan_di(D, kk, KR.matrix_world @ Vector((.27, -.02, .02)) if 0 else P2+Vector((.30, .02, .02))); k['ki'] = tuple(lerp(x, y, r) for x, y in zip(k['ki'], kk['ki']))
        atur(D, k, t, 'dio', 'senyum')
    return pose

def dasi_tarik(H, ujung):
    """dasi dari kerah Hendra ke mulut Jenderal, dibangun ulang tiap frame"""
    M = H.badan.matrix_world; a = M @ Vector((0, H.torso(0, 1.10, .02).y, 1.105)); b = Vector(ujung); m = mat('#B3101F', .42, 0, .15); N, V = 40, []; d = b-a; sp = d.cross(Vector((0, 1, 0))).normalized(); kd_ = max(0, .75-d.length)
    for i in range(N+1): u = i/N; p = a.lerp(b, u)+Vector((0, -.10*S(pi*u), -(.05+.5*kd_)*S(pi*u))); w = .036+.075*min(1, u/.8); V += [p+sp*w*x+Vector((0, -.018*(1-x*x)+.012*S(u*16+x*2), 0)) for x in (-1, -.5, 0, .5, 1)]
    o = mesh(V, [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(N) for j in range(4)], m, None, 180); o.data.materials.append(mat('#E8C46A', .5)); o.modifiers.new('t', 'SOLIDIFY').thickness = .012
    for f in o.data.polygons:
        if min(f.vertices)//5 % 6 == 3: f.material_index = 1
    return o
def dasi_badan(H):
    bpy.context.view_layer.update(); nama = ('#B3101F', '#8E0A17', '#E8C46A', 'gold'); L = []
    for o in list(H.badan.children):
        if not o.data or not getattr(o.data, 'materials', None) or not o.data.materials or not any(w in o.data.materials[0].name for w in nama): continue
        V = [o.matrix_local @ v.co for v in o.data.vertices] if o.type == 'MESH' else [Vector(p.co[:3]) for sp in o.data.splines for p in sp.points]
        if -.075 < min(v.x for v in V) and max(v.x for v in V) < .075 and min(v.z for v in V) > .60 and max(v.z for v in V) < 1.115: L.append(o)
    return L
CAPLOK = 30.32
def b10():
    """Hendra menyogok dengan rumput, Jenderal buang muka lalu menarik dasinya; Dio datar memegang SPK"""
    panggung(x=.04); kursi_spv(-1.12, -.55, 18); G = Kambing((-1.12, -.60, 0), 18, 'duduk', 0, -.1); H = panik(Hendra((2.9, -.42, 0), -84, K)); D = Tokoh('dio', (1.72, -.95, 0), -14, K); DS = dasi_badan(H); sem = [None]
    R_ = empty((0, 0, 0), parent=H.badan); rumput(200, R_, .055, .34, (0, 0, .02), 5, .75); g2 = rumput(70, R_, .045, .16, (0, 0, -.02), 6, .6); g2.rotation_euler[0] = pi; KR = spk(D.badan, (0, -.40, .92), (-6, 0, 0), .80, True)
    def pose(t):
        # Jenderal
        buang = io(seg(t, 28.92, .42))*(1-io(seg(t, 30.02, .26))); gigit = t >= CAPLOK; nyam = seg(t, CAPLOK, .1)*(1-seg(t, 33.70, .1)); trk = sum(S(pi*seg(t, a, .42)) for a in (30.70, 31.35, 32.15, 32.95)); cap_ = S(pi*seg(t, 30.10, .30)); emb = S(pi*seg(t, 33.75, .85))**.6; bk = max(.75*cap_, .13*nyam*(1+S2(t, 3.7, 1.5)), .9*emb); terbuka = t > 30.02
        G.pose(t, None, bk if terbuka else None, (-7*buang+7*cap_+3*trk-12*emb, 6*nyam*S2(t, 1.85)*.35, -50*buang+20-6*cap_*0-14*trk), (12*getar(t, 29.2, 1.8, 3)+6*nyam*S2(t, 1.85)+8*emb*S2(t, 8), 0), (0, 0, 0), (2*emb, 0, 5*cap_-4*trk), .5*seg(t, 29.4, .2)*(1-seg(t, 30.0, .1)))
        # Hendra
        dk = io(seg(t, 28.60, .5)); mj = .11*S(pi*seg(t, 29.35, .5)); q = S2(t, 1.6)
        k = jalur(t, dict(HH, mata='sipit', alis=-7, naik=3, lirik=(-3, -1), ki=(-.10, -.45, 1.02), siku_ki=(-1, .2, -.5), ka=(.10, -.45, 1.02), siku_ka=(1, .2, -.5), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)), (28.50, .5, dict(condong=(12, -3, 0), kepala_rot=(-6, 0, -4)), 'pegas'), (29.30, .45, dict(ki=(-.16, -.50, 1.12), ka=(.04, -.50, 1.12), condong=(15, -5, 0), kepala_rot=(-8, -5, -8)), 'pegas'), (CAPLOK-.02, .40, dict(ka=(.48, -.22, .98), siku_ka=(1, .1, -.7), ki=(-.40, -.10, 1.30), siku_ki=(-1, .3, -.6), condong=(4, -7, 0), kepala_rot=(-6, 6, -2), alis=-9, naik=5, lirik=(-3, -3)), 'pegas'), (31.35, .4, dict(kepala_rot=(4, 8, 6), lirik=(-3, -2)), 'io'), (33.0, .5, dict(kepala_rot=(-4, -4, 20), lirik=(3, 0)), 'io'))
        bentuk(k, t, (CAPLOK, dict(mata='lebar', keringat=3, bentuk_ki='buka', jempol_ki=(1, 0, 0), jempol_ka=(0, -1, 0)))); j, x = berjalan(H, k, t, ((2.9, -.42), (.24, -.42)), 27.45, 1.12, -84, -30, .34, tas='dua')
        if t < CAPLOK: tambah(k, ki=(.02*q*dk, 0, .02*S2(t, 2.1)*dk), ka=(.02*q*dk, 0, .02*S2(t, 2.1)*dk))
        g = seg(t, CAPLOK, .15); w_ = .05*g; tambah(k, ki=(0, w_*S2(t, 2.2), w_*S2(t, 2.6)), ka=(0, 0, w_*S2(t, 2.4, 1)), condong=(4*trk, -5*trk, 0), pinggul=(-.05*trk, 0, 0)); H.G.location.x += .10-.10*io(seg(t, 28.9, .4))+.22*lembut((t-CAPLOK)/.45); m_ = seg(t, CAPLOK, .08); atur(H, k, t, 'hendra', [('nyengir', 1-m_), ('protes', .5*m_), ('nganga', .5*m_*(1-seg(t, 31.4, .3))+.01)], 1-.5*j)
        u = io(seg(t, CAPLOK, .28)); Q = [Vector(k['ki']), Vector(k['ka'])]; tg = (Q[0]+Q[1])/2+Vector((0, -.09, .01)); kn = Vector(k['ka'])+Vector((.01, -.08, 0)); R_.location = tg.lerp(kn, u); R_.rotation_euler = (math.radians(6*S2(t, 1.6)), math.radians(-10*(1-u)+14*g*S2(t, 2.4)), 0)
        if sem[0]: d_ = sem[0].data; bpy.data.objects.remove(sem[0]); bpy.data.meshes.remove(d_); sem[0] = None
        for o in DS: o.hide_render = gigit
        if gigit: bpy.context.view_layer.update(); sem[0] = dasi_tarik(H, G.J.kpl.matrix_world @ Vector((.03, -.275, -.090)))
        # Dio
        zt = .98; k = jalur(t, dict(HADAP, ki=(-.21, -.40, zt), ka=(.21, -.40, zt), siku_ki=(-1, .3, -.4), siku_ka=(1, .3, -.4), lirik=(-3, 0), kepala_rot=(0, 0, -16), naik=1), (28.95, .4, dict(naik=3, kepala_rot=(-2, 0, -18)), 'io'), (CAPLOK+.05, .35, dict(naik=5, alis=-.5, kepala_rot=(-4, 0, -20), condong=(-5, 3, 0)), 'pegas'), (31.18, .5, dict(naik=0, alis=0, kepala_rot=(2, 0, 10), lirik=(0, 0), condong=(0, 0, 0)), 'io'), (32.98, .5, dict(kepala_rot=(3, -6, -14), lirik=(-3, 0)), 'io'), (33.62, .45, dict(kepala_rot=(3, 0, 10), lirik=(0, 0)), 'io')); bentuk(k, t, (CAPLOK, dict(mata='lebar')), (31.30, dict(mata='buka')))
        hop(k, t, CAPLOK+.08, .24, .07); b_ = S(pi*seg(t, 32.0, .5)); tambah(k, ki=(0, 0, .03*b_), ka=(0, 0, .03*b_), pinggul=(0, 0, .015*b_)); n = seg(t, CAPLOK, .1)*(1-seg(t, 31.2, .2)); atur(D, k, t, 'dio', [('senyum', .8*(1-seg(t, CAPLOK, .1))), ('kaget', n), ('diam', seg(t, 31.2, .2))], .8, .6); KR.location = (0, .5*(k['ki'][1]+k['ka'][1])-.012, .5*(k['ki'][2]+k['ka'][2])-.10)
    return pose

def rentang(n): a, b = AWAL[n], AKHIR[n]; return max(0, round((a-PINDAH/2)*30)), min(round(J_['durasi']*30), round((b+PINDAH/2)*30)+1)
if __name__ == '__main__':
    A = sys.argv[1:]; sk = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 7; lk = int(A[4]) if len(A) > 4 else 1; W, Hh = round(1080*sk), round(1920*sk)
    for n in A[1].split(','):
        a, b = rentang(n); a1 = max(a, int(A[5])) if len(A) > 5 else a; b1_ = min(b, int(A[6])) if len(A) > 6 else b; e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True); t0 = time.time(); reset(); BICARA.clear(); pose = globals()[n](); s = bpy.context.scene; s.cycles_curves.shape = 'RIBBONS'; s.render.use_persistent_data = True; c = s.cycles; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = False; c.light_sampling_threshold = .05; c.max_bounces = 3; c.adaptive_threshold = .06; c.denoising_quality = 'BALANCED'; c.seed = 1
        pose(a1/30); print(n, 'siap', round(time.time()-t0, 1), 'frame', a1, b1_, flush=True)
        if not os.path.exists(e+'/latar.png') and (len(A) <= 7 or A[7] == 'latar'): render(e+'/latar.tmp.png', W, Hh, spp*2); os.replace(e+'/latar.tmp.png', e+'/latar.png')
        if n == 'b2': continue
        x0, y0, x1, y1 = KOTAK[n]; r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1-y1, 1-y0
        for f in range(a1, b1_, lk):
            fn = f'{e}/{f:04d}.png'
            if os.path.exists(fn): continue
            t1 = time.time(); pose(f/30); t2 = time.time(); render(f'{e}/{f:04d}.tmp{os.getpid()}.png', W, Hh, spp); os.replace(f'{e}/{f:04d}.tmp{os.getpid()}.png', fn); print(n, f, round(t2-t1, 2), round(time.time()-t2, 2), flush=True)
