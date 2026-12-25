"""Render "SPV Baru Kami" sebagai lapisan boneka: latar, meja, efek, dan tiap bagian tokoh (badan, kepala, tangan, kaki, rahang, telinga) dengan latar transparan,
supaya semua tokoh bisa bergerak terus di Remotion.   python spv_lapis.py <folder> <a1,a3,...> [skala] [sampel] [bulu]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
A_ = sys.argv[:]; sys.argv = A_[:1]
import json, time, spv_kambing as m, tokoh, jenderal
from spv_kambing import *
from bpy_extras.object_utils import world_to_camera_view as wc
LEBIH = 1.148; W0, H0 = 1240, 2204                                                    # kanvas dilebihkan supaya tepi tidak kelihatan saat bergerak
BINGKAI = dict(a1=(6.9, 0), a1b=(4.3, -.05), a2=(6.9, 0), a3=(5.9, -.25), a4a=(5.0, 1.0), a4b=(6.1, .05), a4c=(5.9, -.20), a5=(5.8, 0), a6a=(4.7, 0), a6b=(5.8, 0), a7=(7.1, -.05), a8a=(6.6, 0), a8b=(4.5, -.35), a9a=(3.5, .1), a9b=(6.2, 0), a10a=(6.0, -.1), a10b=(5.0, -.15), a10c=(5.0, -.2))      # tinggi bidang, geser sasaran z
TAG = {}; TOKOH_ = {}; SEBELUM = {}; TANDA = {}; NAMA = ['']
def tandai(nama, f):
    def g(*a, **k):
        ada = set(bpy.data.objects); r = f(*a, **k)
        for o in bpy.data.objects:
            if o not in ada and o not in TAG: TAG[o] = nama
        return r
    return g
for f in ('meja_spv', 'laptop', 'kresek_uang'): setattr(m, f, tandai('depan', getattr(m, f)))
for f in ('pancar', 'ledak', 'gerak', 'meja_gebrak'): setattr(m, f, tandai('efek', getattr(m, f)))
m.spk = tandai('spk', m.spk); m.tarik_dasi = tandai('dasi', m.tarik_dasi); m.kursi_spv = tandai('kursi', m.kursi_spv)
_gepok, _rumput, _grup, _selang = m.gepok, m.rumput, m.grup, tokoh.selang
m.gepok = lambda parent, *a, **k: (tandai('depan', _gepok) if parent is None else _gepok)(parent, *a, **k)
def rumput_(n, parent, *a, **k): return (tandai('jatuh' if n == 1 else 'genggam', _rumput) if parent is None else _rumput)(n, parent, *a, **k)
m.rumput = rumput_
def kam_(t, tinggi, el=2.5, az=0, d=13, fok=None, f=.5):
    T, dz = BINGKAI[NAMA[0].split('_')[0]]; _kam((t[0], t[1], t[2]+dz), T*LEBIH, el, az, d, fok, f)
_kam = m.kam; m.kam = kam_
# batas anggota badan di dalam pose(): sendi() dipanggil berurutan tangan kiri, tangan kanan, kaki kiri, kaki kanan
KINI = [None]; _sendi = tokoh.sendi
def sendi_(*a):
    if KINI[0] is not None: TANDA.setdefault(KINI[0], []).append(len(KINI[0].sementara))
    return _sendi(*a)
tokoh.sendi = sendi_
def bungkus(kelas):
    asli = kelas.pose
    def pose(s, **k):
        luar = KINI[0] is None
        if luar: KINI[0] = s; TANDA[s] = []
        try: r = asli(s, **k)
        finally:
            if luar: KINI[0] = None
        if luar: TOKOH_[type(s).__name__.replace('Tokoh', 'Dio').lower()] = s
        return r
    kelas.pose = pose
for k_ in (Juragan, Hendra, Aron, Haris, Ilham, Tokoh): bungkus(k_)
_P = m.P
def P_(T, v=None, **k): r = _P(T, v, **k); SEBELUM[T] = set(bpy.data.objects); return r
m.P = P_
_init = Jenderal.__init__
def init_(s, *a, **k): _init(s, *a, **k); TOKOH_['jenderal'] = s
Jenderal.__init__ = init_
PEGANG = dict(juragan='ki', hendra='ka')

def seling(n, f):
    """Jenderal di antara dua pose: gebrak (a1b), cap (a9a), buang muka (a10a)"""
    l = lambda a, b: tuple(x+(y-x)*f for x, y in zip(a, b)); J_ = m.Jenderal
    if n == 'a10a':
        def J(loc, rot, sk, pose, buka, kep, lirik, *a): return J_(loc, rot, sk, pose, buka, l((2, 0, 16), (-8, 0, -34)), .5-.8*f, *a)
    else:
        p, q = (jenderal.POSE[x] for x in (('angkat', 'gebrak_spv') if n == 'a1b' else ('cap_turun', 'cap_spk'))); jenderal.POSE['seling'] = {s: tuple(l(p[s][i], q[s][i]) for i in range(3)) for s in (-1, 1)}
        def J(loc, rot, sk, pose, buka, *a): return J_(loc, rot, sk, 'seling', f if n == 'a1b' else buka, *a)
    m.Jenderal = J; spk_ = m.spk; m.spk = (lambda *a: spk_(*a[:-1], False)) if n == 'a9a' else spk_                  # cap belum menempel di SPK
    try: getattr(m, n)()
    finally: m.Jenderal, m.spk = J_, spk_
def pilah():
    """bagi semua benda ke lapisan"""
    L = {}; arti = {}
    for nm, T in TOKOH_.items():
        arti[T.G if nm == 'jenderal' else T.akar] = (nm, 'badan'); arti[T.badan] = (nm, 'badan'); arti[T.kpl] = (nm, 'kepala')
        if nm == 'jenderal':
            for e in T.kpl.children:
                if e.type != 'EMPTY': continue
                p = e.location
                if (p-Vector((0, -.03, -.05))).length < .004: arti[e] = (nm, 'rahang')
                for sx, q in ((-1, 'telki'), (1, 'telka')):
                    if (p-Vector((sx*.118, .03, .115))).length < .004: arti[e] = (nm, q)
            continue
        t = TANDA[T][-4:]; S_ = T.sementara
        for a, b, q in ((t[0], t[1], 'ki'), (t[1], t[2], 'ka')):
            for o in S_[a:b]: arti[o] = (nm, q)
        if NAMA[0] == 'a4a':                                                          # kaki dipisah untuk berjalan: benda akar kiri/kanan
            for o in S_[t[2]:]:
                pts = [o.matrix_world @ Vector(c) for c in o.bound_box] if o.type != 'EMPTY' else [o.matrix_world.translation]; x = sum((T.akar.matrix_world.inverted() @ p).x for p in pts)/len(pts); arti[o] = (nm, 'kakiki' if x < 0 else 'kakika')
        for o in T.badan.children:
            if o not in SEBELUM[T] and o not in arti: arti[o] = (nm, PEGANG.get(nm, 'ka'))
    for o in bpy.data.objects:
        if o.type in ('EMPTY', 'CAMERA', 'LIGHT') and o not in arti and o not in TAG: continue
        q, h = o, None
        while q is not None and h is None: h = arti.get(q); q = q.parent
        if h: L.setdefault('.'.join(h), []).append(o); continue
        q = o
        while q is not None and h is None: h = TAG.get(q); q = q.parent
        if h is None and o.type != 'LIGHT':                                          # benda di atas meja dan garis hentakan yang tidak lewat fungsi bertanda
            B = [o.matrix_world @ Vector(c) for c in o.bound_box]; c = sum(B, Vector())/8; h = 'efek' if o.data and getattr(o.data, 'materials', None) and o.data.materials and o.data.materials[0] and 'FFC21F' in o.data.materials[0].name else 'depan' if NAMA[0] in ('a5', 'a9a', 'a9b') and -1.7 < c.y < -.6 and .8 < c.z < 2 and abs(c.x) < 1.2 and o.dimensions.length < 1.5 else None
        if h == 'spk' and NAMA[0] == 'a9a': h = 'depan'
        L.setdefault(h or 'latar', []).append(o)
    return L

def px(p): s = bpy.context.scene; q = wc(s, s.camera, Vector(p)); return [q.x*W_, (1-q.y)*H_]
def kotak(obs, tepi):
    P = []
    dg = bpy.context.evaluated_depsgraph_get()
    for o in obs:
        if o.type in ('EMPTY', 'LIGHT', 'CAMERA'): continue
        P += [px(o.matrix_world @ Vector(c)) for c in o.evaluated_get(dg).bound_box]
    x0, x1 = max(0, int(min(p[0] for p in P)-tepi)), min(W_, int(max(p[0] for p in P)+tepi)); y0, y1 = max(0, int(min(p[1] for p in P)-tepi)), min(H_, int(max(p[1] for p in P)+tepi)); return x0, y0, x1-x0, y1-y0
def potret(path, tampak, k, tahan=(), spp=20, alfa=True, buang=(), skl=1):
    """render hanya benda `tampak`; benda `tahan` melubangi gambar"""
    s = bpy.context.scene; r = s.render; tampak, tahan = set(tampak), set(tahan)
    for o in bpy.data.objects:
        if o.type in ('EMPTY', 'CAMERA', 'LIGHT'): continue
        v = o in tampak or o in tahan
        if o.visible_camera != v: o.visible_camera = v
        h = o in tahan
        if o.is_holdout != h: o.is_holdout = h
    buang = set(buang)-tampak-tahan
    for o in bpy.data.objects:
        if o.type not in ('EMPTY', 'CAMERA', 'LIGHT') and o.hide_render != (o in buang): o.hide_render = o in buang
    x, y, w, h = k; r.film_transparent = alfa; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x = (x+.02)/W_, (x+w+.02)/W_; r.border_min_y, r.border_max_y = (H_-y-h+.02)/H_, (H_-y+.02)/H_; r.image_settings.color_mode = 'RGBA' if alfa else 'RGB'; render(os.path.abspath(path), round(W_*skl), round(H_*skl), spp); return k

def induk(o, a):
    while o is not None:
        if o == a: return True
        o = o.parent
    return False
def titik_mata(T, az, el, o=0):
    with konteks(T):
        tokoh.AKTIF[0] = True
        try: return tokoh.kepala(az, el, o)
        finally: tokoh.AKTIF[0] = False
def kedip(T):
    """tutup mata: buang bola mata, pasang lengkung kelopak"""
    pusat = [titik_mata(T, sg*20.5, 1.5) for sg in (1, -1)]
    for o in list(T.sementara):
        if o.parent != T.kpl or o.type == 'EMPTY' or o.name not in bpy.data.objects: continue
        B = [Vector(c) for c in o.bound_box]; c = sum(B, Vector())/8
        if min((c-p).length for p in pusat) < .062: T.sementara.remove(o); bpy.data.objects.remove(o)
    with konteks(T):
        tokoh.AKTIF[0] = True
        try:
            for sg in (1, -1): T.sementara.append(garis([(sg*20.5+x, 1.5-3.6*(1-(x/10)**2)) for x in (-10, -6, -2, 2, 6, 10)], .0095, mat('#20140F', .5), T.kpl, .006, .5))
        finally: tokoh.AKTIF[0] = False

if __name__ == '__main__':
    A = A_[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 20; jenderal.PADAT = float(A[4]) if len(A) > 4 else 1; W_, H_ = round(W0*k), round(H0*k); os.makedirs(A[0], exist_ok=True)
    LTR = float(A[5]) if len(A) > 5 else .7
    for n_ in A[1].split(','):
        n, _, f_ = n_.partition('@'); antara = float(f_) if f_ else None
        t0 = time.time(); reset(); [d.clear() for d in (TAG, TOKOH_, SEBELUM, TANDA, BICARA)]; NAMA[0] = n; seling(n, antara) if f_ else getattr(m, n)(); s = bpy.context.scene; s.cycles_curves.shape = 'RIBBONS'; s.cycles.adaptive_threshold = .05; s.render.use_persistent_data = True; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W_, H_, 100; bpy.context.view_layer.update(); L = pilah(); D = {}; F = f'{A[0]}/{n_}_'; print(n_, 'bangun', round(time.time()-t0), {q: len(v) for q, v in L.items()}, flush=True)
        depan = L.get('depan', [])+L.get('spk', [])*(n == 'a9a'); orang = {nm: [o for q, v in L.items() if q.startswith(nm+'.') for o in v] for nm in TOKOH_}; duduk = 'jenderal' in TOKOH_; dilatar = n in ('a1', 'a1b', 'a2', 'a9a', 'a9b')
        def singkir(q):
            """benda yang tidak boleh menggelapkan lapisan ini (tertanam di dalamnya)"""
            nm, _, bag = q.partition('.'); B = [o for x, v in orang.items() if x != nm for o in v]
            if bag in ('badan', 'badanmeja'): B += L.get(nm+'.ki', [])+L.get(nm+'.ka', [])+L.get(nm+'.kakiki', [])+L.get(nm+'.kakika', [])
            if nm == 'jenderal': B += L.get('kursi', [])
            if bag in ('kakiki', 'kakika'): B += L[nm+'.badan']
            return B+L.get('dasi', [])*(q != 'dasi')
        def simpan(q, obs, tepi=26, tahan=(), kk=None):
            t = time.time(); D[q] = dict(k=potret(F+q+'.png', obs, kk or kotak(obs, round(tepi*k)), tahan, spp, True, singkir(q))); print(n_, q, D[q]['k'], round(time.time()-t), 'dtk', flush=True)
        if antara is None: t = time.time(); potret(F+'latar.png', L['latar']+(L.get('kursi', []) if dilatar else []), (0, 0, W_, H_), (), max(12, spp*2//3), False, [o for v in orang.values() for o in v]+([] if dilatar else L.get('kursi', []))+[o for q in ('dasi', 'jatuh', 'genggam', 'spk', 'efek') for o in L.get(q, [])], LTR); D['latar'] = dict(k=[0, 0, W_, H_]); print(n_, 'latar', round(time.time()-t), 'dtk', flush=True)
        if n == 'a10a' and antara is not None: q = [o for x in ('kepala', 'rahang', 'telki', 'telka') for o in L['jenderal.'+x]]; simpan('jenderal.kepala', q); L = {}
        for q, obs in L.items():
            nm, _, bag = q.partition('.')
            if q == 'latar' or (q == 'kursi' and dilatar) or (antara is not None and nm not in ('jenderal', 'depan', 'efek')): continue
            simpan(q, obs, 26, L['latar'] if n in ('a6a', 'a6b') and q == 'juragan.badan' else L[nm+'.badan']+depan+L.get('spk', [])+L.get('genggam', []) if bag in ('ki', 'ka') else ())
        if 'jenderal.badan' in L and depan: simpan('jenderal.badanmeja', L['jenderal.badan'], 26, depan, D['jenderal.badan']['k'])
        for nm, T in TOKOH_.items():
            M = T.badan.matrix_world; u = lambda q, p, O=M: D[q].__setitem__('p', px(O @ Vector(p))) if q in D else None
            u(nm+'.badan', (0, 0, 0), (T.G if nm == 'jenderal' else T.akar).matrix_world); u(nm+'.kepala', (0, 0, 0), T.kpl.matrix_world); u(nm+'.ki', (-.205, 0, 1.095)); u(nm+'.ka', (.205, 0, 1.095)); u(nm+'.kakiki', (-.112, 0, .78)); u(nm+'.kakika', (.112, 0, .78)); u(nm+'.badanmeja', (0, 0, 0), M)
            if nm == 'jenderal': u(nm+'.rahang', (0, -.03, -.05), T.kpl.matrix_world); u(nm+'.telki', (-.118, .03, .115), T.kpl.matrix_world); u(nm+'.telka', (.118, .03, .115), T.kpl.matrix_world)
        if antara is None:
            VOKAL.update(m.RAUT.get(n, {}))
            for nm, T in TOKOH_.items():
                if nm == 'jenderal' or nm+'.kepala' not in D: continue
                M = T.kpl.matrix_world
                def kk(X, Y, e): P = [px(M @ titik_mata(T, x, y, .02)) for x in X for y in Y]; x0, y0 = int(max(0, min(p[0] for p in P)-e)), int(max(0, min(p[1] for p in P)-e)); return x0, y0, int(min(W_, max(p[0] for p in P)+e))-x0, int(min(H_, max(p[1] for p in P)+e))-y0
                if nm in m.SUARA.get(n, ()) and T in BICARA:
                    SG = set(singkir(nm+'.kepala')); q = kk((-34, 0, 34), (-60, -34, -6), 8*k)
                    for v in ('m', 'a', 'e', 'o', 'u'):
                        for o in BICARA[T]: T.sementara.remove(o); bpy.data.objects.remove(o)
                        bicara(T, v); simpan(f'{nm}.mulut_{v}', [o for o in bpy.data.objects if o.type != 'EMPTY' and induk(o, T.kpl)], 0, (), q)
                kedip(T); simpan(nm+'.kedip', [o for o in bpy.data.objects if o.type != 'EMPTY' and induk(o, T.kpl)], 0, (), kk((-36, 0, 36), (-11, 1, 15), 6*k))
        json.dump(dict(w=W_, h=H_, lapis=D), open(f'{A[0]}/{n_}.json', 'w')); print(n_, 'SELESAI', round(time.time()-t0), 'dtk', flush=True)
