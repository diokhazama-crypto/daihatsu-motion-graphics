"""Gerak bersama untuk video perpisahan: Pak Wisnu dan Pak Muhajir (dan staf untuk lambai/idle). Skala 1.5, 30 fps, t = detik, u = 0..1.
  from pisah_gerak import *
  (pm, rm), (pw, rw) = posisi_salaman((0, 0, 0), arah=0);  M = Muhajir(pm, rm, 1.5);  W = Wisnu(pw, rw, 1.5)
  salaman(M, W, t)                         # 9 detik: ulur, genggam, goyang 2x, tepuk bahu 3x, tahan, lepas
  jalan(T, (0, 0, 0), (3, 0, 0), u)        # lama yang wajar: lama_jalan(dari, ke) detik; tokoh otomatis menghadap arah jalan
  putar(T, (3, 0, 0), 90, 0, u)            # berbalik di tempat sambil melangkah kecil (rot awal -> rot akhir, derajat)
  naik(T, u, dari=(0, 0, 0), tinggi=.52, maju=.62, arah=0, tunduk=0);  turun(T, u, dari=(0, 0, .52), tinggi=.52, maju=.62, arah=0)      # satu pijakan, satuan dunia, sekitar 1,6 detik; tunduk = derajat membungkuk di pintu, angka tetap atau (awal, akhir)
  ajak(B, t, *posisi_mukti())              # Bu Mukti di belakang tengah, t sama dengan salaman; pakai posisi_salaman(jarak=1.12) supaya wajahnya terlihat
  lambai(T, t, tangan='ki', lama=None)     # juga untuk staf (Iqbal, Ilham, Haris, Aron, ...); lama = detik saat tangan sudah turun lagi
  duduk(T, t, u=1);  idle(T, t, p=0)       # u 0 berdiri di depan kursi .. 1 duduk; T.G = titik lantai di bawah pinggul saat duduk. p = fase, beda tiap tokoh
Semua menerima kata kunci pose tambahan (mulut=, lirik=, kepala_rot=, ...). Arah: rot 0 = menghadap -Y, 90 = +X.
Tiap fungsi mengatur pose satu frame. render.use_persistent_data harus False."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dio, tokoh, wisnu, muhajir; from dio import *
from wisnu import Wisnu; from muhajir import Muhajir; from mukti import Mukti; import mukti
from mathutils.bvhtree import BVHTree
V = Vector; LAMA = 9.0; BOS = (Wisnu, Muhajir, Mukti)
cl01 = lambda x: max(0., min(1., x))
hal = lambda x: (lambda u: u*u*u*(u*(6*u-15)+10))(cl01(x))                       # percepatan & perlambatan lembut
seg_ = lambda t, a, d: hal((t-a)/d)
mix = lambda a, b, u: tuple(x+(y-x)*u for x, y in zip(a, b))
KEDIP = lambda t, *T: 1-.88*max([0]+[S(pi*cl01((t-a)/.20))**.8 for a in T])

# ------------------------------------------------------------ bentuk tangan (x = arah jari, y = arah jempol, p = arah telapak)
YY = (.042, .0145, -.0135, -.040); LL = (.95, 1.05, 1.0, .82)
def rata(P, n=6):
    """titik dibagi rata menurut panjang, supaya dua bentuk bisa dicampur"""
    P = [V(p) for p in P]; L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+(b-a).length)
    return [di_(P, L, L[-1]*i/(n-1)) for i in range(n)]
def ruas_(y, sd, pj, buka=0):
    q = V((.092, y, .004)); P = [q.copy()]; c = math.radians(buka)
    for t, l in zip(sd, pj): t = math.radians(t); q = q+V((Co(t)*Co(c), Co(t)*S(c), S(t)))*l; P.append(q.copy())
    return P
bentuk_ = lambda J, K: [rata(p) for p in J]+[rata(K)]
SANTAI_ = bentuk_([ruas_(y, (16+4*i, 44+5*i, 72+5*i), (.042*l, .036*l, .024*l)) for i, (y, l) in enumerate(zip(YY, LL))], [(.028, .044, .012), (.064, .066, .026), (.100, .066, .040)])
BUKA_ = bentuk_([ruas_(y, (2, 8, 14), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (13, 3, -7, -19))], [(.030, .045, .010), (.062, .086, .014), (.092, .118, .014)])
ULUR_ = bentuk_([ruas_(y, (0, 4, 8), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (3, 1, -1, -4))], [(.030, .045, .010), (.055, .088, .010), (.082, .118, .010)])
BAHU_ = bentuk_([ruas_(y, (12, 34, 52), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (7, 2, -3, -9))], [(.030, .045, .010), (.066, .080, .018), (.094, .098, .036)])
PAHA_ = bentuk_([ruas_(y, (6, 14, 24), (.044*l, .036*l, .026*l), b) for y, l, b in zip(YY, LL, (7, 2, -3, -9))], [(.030, .045, .010), (.064, .080, .012), (.094, .096, .018)])
JARAK_P, JARAK_X = .096, .200                                                    # tebal dua telapak, jarak dua pergelangan saat menggenggam
def penampang(x):
    """setengah tinggi dan tebal tangan pada x dari pergelangan"""
    e = lambda c, a: math.sqrt(max(0, 1-((x-c)/a)**2)); return max(.0725*e(.052, .080), .0545*e(.004, .068), .030), max(.049*e(.052, .080), .0545*e(.004, .068), .030)
def genggam_(h):
    """jari melilit tangan lawan; h 0 = jari turun di depan telapak lawan, 1 = memeluk sampai punggung tangannya"""
    J = []
    for y, X, l in zip(YY, (.193, .170, .148, .127), (.172, .168, .160, .150)):
        r = .025; H, T = penampang(JARAK_X-X); H += r; T += r; f0 = math.pi-math.asin(max(-.9, min(.9, y/H))); P = [V((.088, y, .006)), V((X-.022, y*.92, max(-.002, JARAK_P-T*abs(Co(f0))-.002)))]; f, q, sisa = f0, None, l; q = V((X, H*S(f), JARAK_P+T*Co(f))); P.append(q.copy()); batas = f0+(math.radians(318)-f0)*h
        while sisa > 0:
            if f < batas: f += .12; n = V((X, H*S(f), JARAK_P+T*Co(f)))
            else: d = V((0, H*Co(f), -T*S(f))).normalized(); n = q+d*.009
            sisa -= (n-q).length; q = n; P.append(q.copy())
        J.append(P)
    return bentuk_(J, [(.036, .050, .006), (.060, .086, .024), (.088, .096, .064), (.110, .087, .104), (.118, .066, .140)])
campur_ = lambda A, B, u: [[a.lerp(b, u) for a, b in zip(p, q)] for p, q in zip(A, B)]
def genggaman(g):
    """g 0 = terulur lurus, .5 = jari turun, 1 = menggenggam"""
    if g < .5: A = campur_(ULUR_, genggam_(0), hal(g/.5)); A[4] = ULUR_[4]; return A
    h = hal((g-.5)/.5); A = genggam_(h); A[4] = [a.lerp(b, h)+V((0, .030*S(pi*h), 0)) for a, b in zip(ULUR_[4], A[4])]; return A

def tangan_(s, p, d, up, bt, sg):
    """pengganti Tokoh.tangan bila bentuk berupa dict(jari=..., d=arah tangan, jempol=...) dalam ruang badan"""
    if isinstance(bt, str): return type(s).tangan(s, p, d, up, bt, sg)
    a, k = s.sementara, s.k; dl = V(d).normalized(); f = 1 if sg > 0 else -1; W = hasattr(s, 'manset_')
    def rangka(d, up, c, nm='tangan'): up = V(up); up = (up-d*up.dot(d)).normalized(); E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, up, d.cross(up)*c)).transposed().to_4x4(); E['bag'] = nm+('_ki' if sg < 0 else '_ka'); a.append(E); return E
    dt = V(bt['d']).normalized() if bt.get('d') else dl; E = rangka(dt, bt.get('jempol', up), f); ku = mat('#F8DCC8' if W else '#F8D5BC', .3, 0, .4) if not isinstance(s, Mukti) else mat('#F7D3CC', .25, 0, .5); add = a.append
    add(ball(.0530, (0, 0, 0), k, E, 4, (1.15, 1, 1))); add(ball(.074, (.052, 0, 0), k, E, 4, (1.08, .98, .66))); add(ball(.032, (.040, .036, .010), k, E, 3, (1.25, .9, .9))); [add(ball(.0205, (.094, y, -.010), k, E, 3)) for y in YY]
    for i, P in enumerate(bt['jari']):
        r0, r1 = ((.0218, .0188), (.0222, .0190), (.0218, .0188), (.0200, .0174), (.0262, .0216))[i]; C = catmull(P, 5); m = len(C); T = (C[-1]-C[-2]).normalized(); add(selang(C+[C[-1]+T*r1*S(pi/2*j/6) for j in range(1, 7)], [r0+(r1-r0)*j/(m-1) for j in range(m)]+[max(.0008, r1*Co(pi/2*j/6)) for j in range(1, 7)], k, E, 6))
        b = -((P[-1]-P[-2]).normalized()-(P[-3]-P[-4]).normalized())+V((0, .05, -.12) if i < 4 else (0, .25, -.45)); b = (b-T*b.dot(T)).normalized(); o = ball(r1*.80, (0, 0, 0), ku, E, 3); o.matrix_local = Matrix.Translation(C[-1]+b*r1*.74+T*r1*.10) @ Matrix((T, b.cross(T), b)).transposed().to_4x4() @ Matrix.Diagonal((1.05, .82, .42, 1)); add(o)
    if W: s.manset_(rangka(dl, up, 1, 'manset'), f, sg)
    elif isinstance(s, Muhajir) and sg > 0: dio.jam(s, rangka(dl, up, 1, 'jam'))
    return E

# ------------------------------------------------------------ pose dasar
TEGAK = dict(ki=(-.415, -.07, .665), siku_ki=(-1, .25, .1), jempol_ki=(.62, -.80, 0), ka=(.415, -.07, .665), siku_ka=(1, .25, .1), jempol_ka=(-.62, -.80, 0), kaki_ki=(-.150, 0, 0), kaki_ka=(.150, 0, 0), arah_ki=(0, 0, -14), arah_ka=(0, 0, 14), condong=(-2, 0, 0), kepala_rot=(-2.5, 0, 0), pinggul=(0, 0, 0), gepeng=1)
def lebar_(T): return .60 if isinstance(T, Mukti) else 1                          # rok: kedua kaki lebih rapat
def tegak(T):
    if isinstance(T, Mukti): return dict(TEGAK, ki=mukti.SANTAI['ki'], ka=mukti.SANTAI['ka'], kaki_ki=(-.090, 0, 0), kaki_ka=(.090, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10), mulut='senyum', bentuk_ki=dict(jari=SANTAI_), bentuk_ka=dict(jari=SANTAI_))
    return dict(TEGAK, mulut='senyum' if isinstance(T, Wisnu) else 'gigi', bentuk_ki=dict(jari=SANTAI_), bentuk_ka=dict(jari=SANTAI_)) if isinstance(T, BOS) else dict({k: v for k, v in TEGAK.items() if 'jempol' not in k}, mulut='senyum')
def matriks(T, k):
    """ruang badan -> dunia untuk pose k, tanpa perlu membangun posenya"""
    g = k.get('gepeng', 1); G = Matrix.Translation(T.G.location) @ T.G.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*T.G.scale, 1)); q = V(k['pinggul'])+V((0, 0, .20)); w = 1/math.sqrt(g)
    from mathutils import Euler; return G @ Matrix.Translation((0, 0, k.get('angkat', 0))) @ Matrix.Translation(q) @ Euler([math.radians(x) for x in k['condong']]).to_matrix().to_4x4() @ Matrix.Diagonal((w, w, g, 1))
def senyum_halus(T, u, haru, kelopak):
    """mulut dari senyum tertutup (u 0) sampai senyum sederet gigi (u 1) dan mata berkaca-kaca; hanya Pak Wisnu dan Pak Muhajir"""
    W = isinstance(T, Wisnu); Y = -30.5; q = (11.8+3.2*u, 4.2+1.3*u, 1.0+6.8*u); tokoh.AKTIF[0] = True
    try:
        with (wisnu.jadi_wisnu if W else muhajir.jadi_muhajir)():
            if u < .04: (wisnu.tenang_ if W else muhajir.bibir_)(T, -30 if W else Y)
            elif W:
                Y = -30.3; sb = lambda *a: wisnu.sabit(T, *q, *a); sb(1.07, 1.0+.8*(1-u), 1.17+1.6/q[2]*(1-u), Y, mat(wisnu.BIBIR, .5, 0, .05), .001, .008); sb(1, 0, 1, Y, mat('#54181A', .5), .0088); sb(.95, -.3*u, .80, Y, mat('#FFFBF4', .25, 0, .4), .0102, .002); u > .45 and wisnu.gigi_(T, q, Y, -.4, .74, .0128); wisnu.lesung(T, Y, 17.5+3*u)
            else: muhajir.terbuka(T, *q, Y-.6, 0, .80)
            if haru > .02 and kelopak > .55:
                rx, lo = (11.4, 3.2) if W else (10.2, 3.7); X = 20.5 if W else 20; air = mat('#D3EEFF', .05, 0, 1, .22); lw = lambda x, sg: -lo*kelopak*max(0, 1-abs(x/rx)**2.5)**.7+.6*sg*x/rx
                for sg in (1, -1): T.sementara.append(garis([(sg*X+x, .5+lw(x, sg)+.8) for x in (-rx*.86, -rx*.45, 0, rx*.45, rx*.86)], .0062*haru, air, T.kpl, .0140, .35)); T.sementara.append(ball(.0042*haru, tokoh.kepala(sg*X-1.2, .5+lw(-1.2, sg)+1.1, .0165), mat('#FFFFFF', .2, emit=.8), T.kpl, 2))
    finally: tokoh.AKTIF[0] = False
def pasang(T, k, kelopak=1):
    """T.pose dengan lengan yang memanjang halus bila sasaran jauh, tangan bentuk sendiri, dan kedip"""
    if 'tangan' not in T.__dict__: T.tangan = lambda *a: tangan_(T, *a)
    L = T.sementara; D = {o.data for o in L if o.data}; bpy.data.batch_remove(L); bpy.data.batch_remove([d for d in D if d.users == 0]); T.sementara = []
    if type(T).__name__ == 'Haris': k.setdefault('brosur', False)                  # tangan bebas
    asli = tokoh.sendi
    def sendi_(a, b, l1, l2, n): r = max(1, (V(b)-V(a)).length/.525) if l1 == .27 else 1; return asli(a, b, l1*r, l2*r, n)
    k = dict(k); sn, hr = k.pop('senyum', None), k.pop('haru', 0)
    if sn is not None: k['mulut'] = 'kosong'
    tokoh.sendi = muhajir.sendi = sendi_; dio.KELOPAK[0] = kelopak
    try: T.pose(**k); sn is None or senyum_halus(T, sn, hr, kelopak)
    finally: tokoh.sendi = muhajir.sendi = asli; dio.KELOPAK[0] = 1.
    return T
def napas(k, t, p=0, g=1):
    """napas dan ayunan berat badan yang sangat halus; telapak tetap di lantai"""
    n = S(2*pi*t/3.6+p); k['gepeng'] = k.get('gepeng', 1)*(1+.004*g*n); a, b = S(2*pi*t/5.3+p*1.7), S(2*pi*t/4.4+p+1)
    k['pinggul'] = tuple(V(k['pinggul'])+V((.006*g*a, 0, -.002*g))); k['condong'] = tuple(V(k['condong'])+V((.4*g*n, .5*g*a, 0))); k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((.7*g*b, .6*g*a, 1.0*g*S(2*pi*t/6.1+p)))); return k

# ------------------------------------------------------------ 2. salaman
JARAK = .96                                                                      # jarak dua tokoh dalam satuan tokoh (dikali skala)
def jarak_salaman(skala=1.5, jarak=JARAK): return jarak*skala
def posisi_salaman(pusat=(0, 0, 0), arah=0, skala=1.5, serong=44, jarak=JARAK):
    """((tempat, putar) Pak Muhajir di kiri layar, (tempat, putar) Pak Wisnu di kanan layar); arah = putaran pasangan (derajat)"""
    a = math.radians(arah); d = V((Co(a), S(a), 0))*jarak_salaman(skala, jarak)/2; c = V(pusat); return (tuple(c-d), arah+serong), (tuple(c+d), arah-serong)
def posisi_mukti(pusat=(0, 0, 0), arah=0, skala=1.5): d, x = hadap(arah); return tuple(V(pusat)-d*.78*skala), arah
def ajak(B, t, dari, arah=0, mundur=.30, **wj):
    """Bu Mukti di tengah belakang selama salaman (t sama): 0-2 membuka kedua tangan mengajak, 2-3 mundur setengah langkah, lalu tangan terlipat dan tersenyum"""
    A = V(dari); sk = B.G.scale[0]; d, x = hadap(arah); h = mundur*sk; k = napas(tegak(B), t, 4, .8); a = seg_(t, 0, .7); l = seg_(t, 1.85, 1.0); tp = lambda s, g: (A-d*s+x*sk*.09*(1 if g else -1), arah+(10 if g else -10))
    kaki_(k, melangkah(B, [tp(0, 0), tp(0, 1), tp(h, 0), tp(h, 1)], [(A, arah), (A-d*h*.5, arah), (A-d*h, arah)], 2*laju((t-2.0)/1.15, .3), .035), 0); b = seg_(t, .55, .8); P = dict(mukti.POSE, ajak=dict(ki=(-.14-.11*b, -.37, 1.0+.03*b), ka=(.14+.11*b, -.37, 1.0+.03*b), siku_ki=(-1, .2, -.9), siku_ka=(1, .2, -.9), jempol_ki=(-1, 0, .35), jempol_ka=(1, 0, .35))); g = 0      # telapak terbuka ke atas, membuka ke samping di celah antara keduanya
    for n, sg in (('ki', -1), ('ka', 1)):
        v = V(k[n]).lerp(V(P['ajak'][n])+V((-sg*g, 0, abs(g)*.5)), a).lerp(V(P['lipat'][n]), l); k[n] = tuple(v); [k.update({q+n: tuple(V(k[q+n]).lerp(V(P['ajak'][q+n]), a).lerp(V(P['lipat'][q+n]), l))}) for q in ('siku_', 'jempol_')]; k['bentuk_'+n] = dict(jari=campur_(SANTAI_, BUKA_, a*(1-l)))
    k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((0, 0, (-9*S(pi*cl01((t-.35)/.8))+9*S(pi*cl01((t-1.15)/.8)))))); 
    if t >= 5.8: k.update(mulut='haru', mata='haru', alis=-.42*seg_(t, 5.8, .7), naik=1.6*seg_(t, 5.8, .7))                 # berganti saat berkedip
    k.update(wj); return pasang(B, k, KEDIP(t, .2, 3.4, 5.7, 8.5))
def salaman(M, W, t):
    """9 detik. 0-1.3 mengulurkan tangan, 1.3-1.9 menggenggam, 2.0-4.2 goyang pelan 2 kali, 3.2-7.0 tangan kiri Pak Muhajir di bahu (tepuk 3 kali), 7.2-7.9 genggaman dilepas, 9.0 kembali tegak"""
    sk = M.G.scale[0]; ulur = seg_(t, .15, 1.15)*(1-seg_(t, 7.75, 1.15)); rapat = seg_(t, .95, .50)*(1-seg_(t, 7.62, .45)); g = cl01((t-1.35)/.60)*(1-cl01((t-7.05)/.62)); bahu = seg_(t, 2.7, 1.05)*(1-seg_(t, 6.2, 1.05))
    goyang = S(2*pi*(t-2.05)/1.15)*seg_(t, 2.05, .3)*(1-seg_(t, 4.0, .35)) if 2.05 < t < 4.35 else 0
    km, kw = tegak(M), tegak(W); napas(km, t, 0, .8); napas(kw, t, 2, .8); hor = seg_(t, .2, 1.1)*(1-seg_(t, 7.9, 1.0))
    km['condong'] = tuple(V(km['condong'])+V((2*hor+1.5*bahu, 0, -9*bahu))); kw['condong'] = tuple(V(kw['condong'])+V((2*hor, 0, 0))); km['kepala_rot'] = tuple(V(km['kepala_rot'])+V((-1*hor-2*bahu, 0, -6+7*bahu))); kw['kepala_rot'] = tuple(V(kw['kepala_rot'])+V((-1*hor+2*S(pi*seg_(t, 4.6, 1.2)), 0, 6))); km['lirik'], kw['lirik'] = (5.0, 0), (-5.0, 0)
    lebar = seg_(t, 1.25, .95)-.50*seg_(t, 5.5, 1.1); haru = seg_(t, 5.6, 1.1)                                     # senyum tertutup -> melebar saat menggenggam -> haru
    for k in (km, kw): k.update(senyum=lebar, haru=haru, alis=(.05 if k is kw else 0)-.36*haru, naik=.5*lebar+1.3*haru)
    Bm, Bw = matriks(M, km), matriks(W, kw); Am, Aw = Bm @ V((-.205, 0, 1.095)), Bw @ V((-.205, 0, 1.095)); C = (M.G.location+W.G.location)/2; C = C.lerp((Am+Aw)/2, .25); C += (M.G.location-W.G.location).normalized().cross(V((0, 0, 1)))*(-.05*sk); C.z = M.G.location.z+sk*(1.085+.040*goyang); a = Aw-Am; a.z = 0; a.normalize(); z = V((0, 0, 1)); N = z.cross(a)      # N = arah telapak Pak Muhajir
    for B, k, sg, i in ((Bm, km, 1, 0), (Bw, kw, -1, 1)):
        R = B.inverted().to_3x3(); d, n = a*sg, N*sg; jauh = 1-rapat; tk = d*Co(.10*goyang)+z*S(.10*goyang)*sg; w = C-tk*sk*(JARAK_X/2+.075*jauh)-n*sk*(JARAK_P/2+.050*jauh); w = B.inverted() @ w; r = V(k['ki']); u = ulur; p = r.lerp(w, u)+V((-.05, -.10, .03))*S(pi*u)*.8
        D = (R @ tk).normalized(); lr = (w-V((-.30, -.02, .84))).normalized(); D = V((0, -.2, -1)).lerp(D, hal(u*1.15)).normalized(); jp = V(k['jempol_ki']).lerp(R @ z, hal(u*1.3)).normalized()
        k.update(ki=tuple(p), siku_ki=tuple(V(k['siku_ki']).lerp(V((-.8, .35, -.75)), u)), jempol_ki=tuple(jp), bentuk_ki=dict(jari=campur_(SANTAI_, genggaman(g), hal(u*1.2)), d=tuple(D), jempol=tuple(jp)))
    if bahu > 0:                                                                 # tangan kiri Pak Muhajir ke bahu kanan Pak Wisnu
        R = Bm.inverted().to_3x3(); A = Bm @ V((.205, 0, 1.095)); h = Aw-A; h.z = 0; h.normalize(); lu = Bw.to_3x3() @ V((-1, 0, 0)); lu.normalize(); n = (z*.86+lu*.42-h*.12).normalized(); d = (h-n*h.dot(n)).normalized(); tepuk = sum(S(pi*cl01((t-x)/.52)) for x in (4.05, 4.70, 5.35)) if t < 6 else 0
        c = Aw+lu*sk*.030+n*sk*(.0912+.0475+.040*tepuk+.045*(1-bahu))+lu*sk*.10*S(pi*bahu); w = Bm.inverted() @ (c-d*sk*.055); r = V(km['ka']); m = V((.46, -.13, 1.21)); u = bahu; p = r*(1-u)**2+(m*2-(r+w)/2)*2*u*(1-u)+w*u*u; e = hal(u*1.1); jp = R @ (-(d.cross(n))); jp = jp if (R @ d).cross(jp).dot(R @ -n) > 0 else -jp
        km.update(ka=tuple(p), siku_ka=tuple(V(km['siku_ka']).lerp(V((.8, .1, -.8)), u)), jempol_ka=tuple(V(km['jempol_ka']).lerp(jp, e))); km['bentuk_ka'] = dict(jari=campur_(SANTAI_, BAHU_, e), d=tuple(V((0, -.2, -1)).lerp(R @ d, e).normalized()), jempol=km['jempol_ka'])
    pasang(M, km, KEDIP(t, .5, 3.1, 6.05)); pasang(W, kw, KEDIP(t, .7, 4.4, 8.1))

# ------------------------------------------------------------ langkah: telapak yang menapak diam di dunia
def kedip_(t, p=0): n = math.floor((t+p)/3.3); return KEDIP(t, *[3.3*i-p+1.2+1.1*S(i*12.9+p*7) for i in (n-1, n, n+1)])
def hadap(yaw): a = math.radians(yaw); return V((S(a), -Co(a), 0)), V((Co(a), S(a), 0))                     # depan, kanan layar (+X tokoh)
def melangkah(T, tapak, badan, f, angkat=.055, mode='datar'):
    """tapak[i] = (titik dunia, yaw): 0 dan 1 = posisi awal kaki ki dan ka, berikutnya bergantian ki, ka, ...; badan[i] = (titik, yaw) saat langkah ke-i mulai. f = kemajuan 0..banyak langkah"""
    n = len(tapak)-2; f = max(0, min(n-1e-6, f)); i = int(f); w = f-i; sk = T.G.scale[0]; B = [badan[max(0, min(n, j))] for j in range(i-1, i+3)]
    cr = lambda a, b, c, d: b+((c-a)*w+(2*a-5*b+4*c-d)*w*w+(3*b-a-3*c+d)*w**3)*.5; C = cr(*[V(b[0]) for b in B]); yaw = cr(*[b[1] for b in B]); q = cl01((w-.07)/.86); K = {}
    for g in (0, 1):                                                              # g 0 = ki
        j = i if i%2 == g else i+1; kini = tapak[i] if i%2 == g else tapak[i+1]; P, y = V(kini[0]), kini[1]; pt = 0
        if i%2 == g and 0 < q < 1:
            Q, y2 = V(tapak[i+2][0]), tapak[i+2][1]; h = Q.z-P.z; e = q*q*(3-2*q)
            if abs(h) < .02: xy, z = e, angkat*sk*S(pi*q)**1.3; pt = 0 if (Q-P).dot(hadap(yaw)[0]) < 0 else (20*S(2*pi*q) if q < .5 else 11*S(2*pi*q))*min(1, (Q-P).length/(.4*sk))
            elif h > 0: xy, z = hal((q-.40)/.60), h*hal(q/.50)+angkat*sk*S(pi*q)**1.3
            else: xy, z = hal(q/.60), h*hal((q-.50)/.50)+angkat*sk*S(pi*q)**1.3
            P = V((P.x+(Q.x-P.x)*xy, P.y+(Q.y-P.y)*xy, P.z+z)); y += (y2-y)*e
        elif i%2 == g and q >= 1: P, y = V(tapak[i+2][0]), tapak[i+2][1]
        P.z += sk*(.262*S(math.radians(pt)) if pt > 0 else .098*S(math.radians(-pt))); K[g] = (P, y, pt)
    T.G.location = C; T.G.rotation_euler = (0, 0, math.radians(yaw)); d, x = hadap(yaw); L = []
    for g in (0, 1): P, y, pt = K[g]; v = (P-C)/sk; L.append(((v.dot(x), -v.dot(d), v.z), (pt, 0, y-yaw), v.dot(d)))
    return L
def kaki_(k, L, ayun=.42):
    """pasang kaki ke pose, turunkan pinggul secukupnya supaya kaki sampai, lengan berayun berlawanan"""
    (a, ra, da), (b, rb, db) = L; k.update(kaki_ki=a, kaki_ka=b, arah_ki=ra, arah_ka=rb); q = V(k['pinggul']); j = [v.z+.11+math.sqrt(max(.04, .686**2-(v.y-q.y)**2-(abs(v.x)-.112)**2))-.80 for v in (V(a), V(b))]; m = min(0, *j); q.z += m; k['pinggul'] = tuple(q)
    beda = max(-.42, min(.42, da-db)); k['ki'] = tuple(V(k['ki'])+V((0, ayun*beda*.62, .05*abs(beda)))); k['ka'] = tuple(V(k['ka'])+V((0, -ayun*beda*.62, .05*abs(beda)))); k['condong'] = tuple(V(k['condong'])+V((0, 0, -9*beda))); k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((0, 0, 8*beda))); return k
def laju(u, r=.22):
    """kecepatan naik lembut di awal, tetap di tengah, turun lembut di akhir"""
    u = cl01(u); g = lambda x: x**3/r**2-x**4/(2*r**3) if x < r else x-r/2; return g(u)/(1-r) if u < 1-r else 1-g(1-u)/(1-r)
def akhir_(T, k, t, wj): k.update(wj); return pasang(T, k, kedip_(t, T.G.scale[0]*.7+len(T.__class__.__name__)*.37))
def banyak_langkah(dari, ke, skala=1.5, pj=.40): return max(1, round((V(ke)-V(dari)).length/skala/pj))
def lama_jalan(dari, ke, skala=1.5): return .56*(banyak_langkah(dari, ke, skala)+1)+.35
def jalan(T, dari, ke, u, langkah=.40, **wj):
    """berjalan lurus, badan tegak; panjang langkah menyesuaikan jarak sehingga berakhir tepat di 'ke' dengan kedua kaki sejajar"""
    A, B = V(dari), V(ke); sk = T.G.scale[0]; d = (B-A); L = d.length; langkah = min(langkah, .30) if isinstance(T, Mukti) else langkah; n = max(1, round(L/sk/langkah)); lb_ = lebar_(T); h = L/n; yaw = math.degrees(math.atan2(d.x, -d.y)); f, x = hadap(yaw)
    tp = lambda s, g, lb: (A+f*s+x*sk*lb*lb_*(1 if g else -1), yaw+(14 if g else -14)*((lb-.10)/.05*.75+.25)); tapak = [tp(0, 0, .15), tp(0, 1, .15)]+[tp((i+1)*h, i%2, .15 if i == n-1 else .10) for i in range(n)]+[tp(L, n%2, .15)]; badan = [(A, yaw)]+[(A+f*(i+.5)*h, yaw) for i in range(n)]+[(B, yaw)]
    k = tegak(T); fz = (n+1)*laju(u, min(.3, 1.1/(n+1))); g = S(pi*cl01(u))**.5; kaki_(k, melangkah(T, tapak, badan, fz)); k['condong'] = tuple(V(k['condong'])+V((3.0*g, 0, 0))); T.G.location.z = A.z; return akhir_(T, k, u*lama_jalan(dari, ke, sk), wj)
def putar(T, di, arah0, arah1, u, **wj):
    """berbalik di tempat dengan langkah kecil"""
    A = V(di); sk = T.G.scale[0]; D = arah1-arah0; n = max(1, math.ceil(abs(D)/38)); mulai = 1 if D > 0 else 0
    def tp(y, g): return (A+hadap(y)[1]*sk*.15*lebar_(T)*(1 if g else -1), y+(14 if g else -14))
    tapak = [tp(arah0, 0), tp(arah0, 1)]+[tp(arah0+D*(i+1)/n, i%2) for i in range(n)]+[tp(arah1, n%2)]; badan = [(A, arah0)]+[(A, arah0+D*(i+.5)/n) for i in range(n)]+[(A, arah1)]
    k = tegak(T); fz = (n+1)*laju(u, .3); kaki_(k, melangkah(T, tapak, badan, fz, .035)); k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((0, 0, max(-22, min(22, D*.35))*S(pi*cl01(u*1.15))))); return akhir_(T, k, u*(n+1)*.5, wj)
def pijak_(T, u, dari, dz, maju, arah, tunduk, wj):
    A = V(dari); sk = T.G.scale[0]; f, x = hadap(arah); B = A+f*maju+V((0, 0, dz)); tp = lambda P, g: (P+x*sk*.125*(1 if g else -1), arah+(9 if g else -9)); M = A+f*maju*(.44 if dz > 0 else .50)+V((0, 0, dz*(.16 if dz > 0 else .70)))
    tapak = [tp(A, 0), tp(A, 1), tp(B, 0), tp(B, 1)]; badan = [(A, arah), (M, arah), (B, arah)]; k = tegak(T); u = cl01(u); g = S(pi*u); tunduk = tunduk if isinstance(tunduk, (int, float)) else mix(tunduk[:1], tunduk[1:], hal(u))[0]; fz = 2*laju(u, .3)
    k['condong'] = tuple(V(k['condong'])+V(((9 if dz > 0 else 3)*g+tunduk, 0, 0))); k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((6*g-tunduk*.55, 0, 0))); kaki_(k, melangkah(T, tapak, badan, fz, .045), .30); return akhir_(T, k, u*1.6, wj)
def naik(T, u, dari=(0, 0, 0), tinggi=.52, maju=.62, arah=0, tunduk=0, **wj): return pijak_(T, u, dari, tinggi, maju, arah, tunduk, wj)
def turun(T, u, dari=(0, 0, .52), tinggi=.52, maju=.62, arah=0, tunduk=0, **wj): return pijak_(T, u, dari, -tinggi, maju, arah, tunduk, wj)

# ------------------------------------------------------------ lambai, duduk, idle
def lambai(T, t, tangan='ki', lama=None, p=0, **wj):
    """melambai pelan (sekali ayun 1,25 detik); kaki diam"""
    k = napas(tegak(T), t, p, .8); a = seg_(t, .05, .75)*(1 if lama is None else 1-seg_(t, lama-.8, .8)); g = 1 if tangan == 'ka' else -1; y = S(2*pi*(t-.65)/1.25)*seg_(t, .5, .5)*a; w = V((g*(.525+.075*y), -.13, 1.285-.02*abs(y))); r = V(k[tangan]); m = V((g*.52, -.30, .90)); q = r*(1-a)**2+(m*2-(r+w)/2)*2*a*(1-a)+w*a*a
    khusus = isinstance(T, BOS); jp = V(k.get('jempol_'+tangan, (0, -1, 0))).lerp(V((-g, -.1, 0)), hal(a*1.2)); k.update({tangan: tuple(q), 'siku_'+tangan: tuple(V((g, .25, .1)).lerp(V((g*.9, .15, -1)), a)), 'jempol_'+tangan: tuple(jp), 'bentuk_'+tangan: dict(jari=campur_(SANTAI_, BUKA_, hal(a*1.3))) if khusus else 'buka' if a > .3 else 'kepal'})
    k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((0, g*2.2*a, 0))); k.update(wj); return pasang(T, k, kedip_(t, p+len(T.__class__.__name__)*.37))
def duduk(T, t=0, u=1, p=0, **wj):
    """pose sama dengan DUDUK di helikopter.py (bantalan setinggi .338 satuan tokoh), tangan di paha, napas halus; u untuk gerak duduk"""
    a = tegak(T); u = hal(u); khusus = isinstance(T, BOS); L = lambda x, y: tuple(V(x).lerp(V(y), u)); lk = S(pi*u)
    k = dict(a, pinggul=(0, -.40*(1-hal(u*1.15)), -.335*u), kaki_ki=L((-.15, -.40, 0), (-.12, -.40, 0)), kaki_ka=L((.15, -.40, 0), (.12, -.40, 0)), arah_ki=L((0, 0, -14), (0, 0, -4)), arah_ka=L((0, 0, 14), (0, 0, 4)), lutut=L((0, -1, 0), (0, -.3, 1)), ki=L(a['ki'], (-.135, -.30, .765)), ka=L(a['ka'], (.135, -.30, .765)), siku_ki=L(a['siku_ki'], (-1, .55, -.5)), siku_ka=L(a['siku_ka'], (1, .55, -.5)), condong=(-2+18*lk-1*u, 0, 0), kepala_rot=(-2.5-9*lk, 0, 0))
    if khusus: k.update(ki=L(a['ki'], (-.150, -.27, .732 if isinstance(T, Wisnu) else .718)), ka=L(a['ka'], (.150, -.27, .732 if isinstance(T, Wisnu) else .718)), jempol_ki=L(a['jempol_ki'], (1, 0, .1)), jempol_ka=L(a['jempol_ka'], (-1, 0, .1))); [k.update({'bentuk_'+n: dict(jari=campur_(SANTAI_, PAHA_, u), d=L((0, -.2, -1), (0, -1, -.10)))}) for n in ('ki', 'ka')]
    n = S(2*pi*t/3.6+p); k['gepeng'] = 1+.003*n; k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((.6*n, .7*S(2*pi*t/5.3+p), 1.2*S(2*pi*t/6.1+p)))); k.update(wj); return pasang(T, k, kedip_(t, p+len(T.__class__.__name__)*.37))
def idle(T, t, p=0, **wj): k = napas(tegak(T), t, p); k.update(wj); return pasang(T, k, kedip_(t, p+len(T.__class__.__name__)*.37))

# ------------------------------------------------------------ pemeriksaan
def jala(T, saring=lambda o: True):
    """(objek, titik dunia, BVH) semua bagian tokoh"""
    dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in (T.G if isinstance(T, tokoh.Tokoh) else T).children_recursive:
        if o.type not in ('MESH', 'CURVE') or not saring(o): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); Mw = o.matrix_world; P = [Mw @ v.co for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear()
        if len(P) > 60: L.append((o, P, BVHTree.FromPolygons(P, F), [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]))
    return L
ARAH = [V(v).normalized() for v in ((.31, .87, .38), (-.71, .22, .67), (.12, -.55, -.83))]
def silang(T, p, a):
    n = 0; q = p
    while n < 40:
        h = T.ray_cast(q, a)
        if h[0] is None: break
        n += 1; q = h[0]+a*1e-5
    return n
def tembus(A, B, skala=1.5):
    """kedalaman tembus terbesar dan jarak terdekat antara dua tokoh/benda (satuan tokoh)"""
    A, B = jala(A), jala(B); dekat, C = 9, {}
    for X, Y in ((A, B), (B, A)):
        for o, P, _, lo, hi in X:
            for q, _p, T, l2, h2 in Y:
                if any(lo[i] > h2[i]+.03 or l2[i] > hi[i]+.03 for i in range(3)): continue
                for p in P[::2]:
                    if any(p[i] > h2[i]+.03 or p[i] < l2[i]-.03 for i in range(3)): continue
                    x, n, _i, d = T.find_nearest(p)
                    if x is None: continue
                    kk = (jenis(o), jenis(q)); di = d > .002 and d > C.get(kk, (0,))[0] and all(silang(T, p, a)%2 for a in ARAH)
                    if di: C[kk] = (d, o.name, q.name, tuple(round(v, 3) for v in p))
                    else: dekat = min(dekat, d)
    return round(dekat/skala, 4), {k: (round(v[0]/skala, 4), *v[1:]) for k, v in sorted(C.items(), key=lambda x: -x[1][0])[:5]}
def jenis(o):
    p = o.parent; n = p.get('bag'); return n or ('badan' if o.type == 'MESH' else 'lengan')

def kotak_(p, ukuran, induk): return box(ukuran, p, mat('#6B7280', .6), induk, .01)
def wajah_(T, sisi='ki'):
    """tembus tangan yang terangkat ke kepala/kerah tokoh itu sendiri"""
    E = [o for o in T.sementara if o.type == 'EMPTY' and o.parent == T.badan and (o.matrix_world.translation-T.G.location).dot(hadap(math.degrees(T.G.rotation_euler[2]))[1])*(1 if sisi == 'ka' else -1) > 0]; return min(((p-x).length/T.G.scale[0] for e in E for o, P, *_ in jala(e) for q, _P, B, *_r in jala(T.kpl) for p in P[::3] for x in [B.find_nearest(p)[0]] if x), default=9)
def lantai_(T): return min(p.z for o, P, *_ in jala(T, lambda o: o.parent.parent == T.akar or o.parent == T.akar) for p in P)
def uji(n):
    """adegan polos kecil: (tokoh/benda untuk hitungan tembus, fungsi(t), kamera)"""
    reset(); bpy.context.scene.render.use_persistent_data = False; stage('#B9C0CB', power=1.55, fill=.42); nm, _, siapa = n.partition(':'); K = dict(w=Wisnu, m=Muhajir, b=Mukti); siapa_ = siapa if nm == 'tiga' else ''; siapa = '' if siapa_ else siapa
    if siapa and siapa not in K: import importlib; K[siapa] = getattr(importlib.import_module(siapa), siapa.capitalize())
    T = K[siapa or 'w']((0, 0, 0), 0, 1.5) if nm not in ('salaman', 'tiga') else None
    if nm == 'salaman': (pm, rm), (pw, rw) = posisi_salaman((0, 0, 0)); M, W = Muhajir(pm, rm, 1.5), Wisnu(pw, rw, 1.5); return [M, W], lambda t: salaman(M, W, t), ((0, 0, 1.62), 14, 0, 4, 128)
    if nm == 'tiga': jr = float(siapa_ or JARAK); (pm, rm), (pw, rw) = posisi_salaman((0, 0, 0), jarak=jr); M, W = Muhajir(pm, rm, 1.5), Wisnu(pw, rw, 1.5); pb, rb = posisi_mukti(); B = Mukti(pb, rb, 1.5); return [B, M, W], lambda t: (salaman(M, W, t), ajak(B, t, pb, rb)), ((0, 0, 1.75), 14, 0, 7, 118)
    if nm == 'jalan': return [T], lambda u: jalan(T, (-1.6, 0, 0), (1.6, 0, 0), u), ((0, 0, 1.62), 14, -20, 5, 118)
    if nm == 'putar': return [T], lambda u: putar(T, (0, 0, 0), 90, -30, u), ((0, 0, 1.62), 14, 0, 5, 128)
    if nm in ('naik', 'turun'):
        G = empty(); kotak_((0, -.62, 0), (1.6, .46, .52), G); kotak_((0, -1.98, 0), (1.6, 1.0, .95), G) if nm == 'naik' else None
        return [T, G], (lambda u: naik(T, u*2, (0, .06, 0)) if u < .5 else naik(T, u*2-1, (0, -.56, .52), .43, 1.10, tunduk=(0, 18))) if nm == 'naik' else (lambda u: turun(T, u, (0, -.56, .52))), ((0, -.5, 1.9), 14, 62, 5, 108)
    if nm == 'duduk': G = empty(); kotak_((0, .02, 0), (.9, .75, .505), G); return [T, G], lambda u: duduk(T, u*3, u), ((0, -.2, 1.5), 14, 40, 6, 122)
    if nm == 'lambai': return [T], lambda t: lambai(T, t, mulut='senyum'), ((0, 0, 1.75), 14, 0, 3, 128)
    return [T], lambda t: idle(T, t), ((0, 0, 1.62), 14, 0, 3, 128)

if __name__ == '__main__':                                                       # python pisah_gerak.py <folder> <gerak[:w|m|iqbal|ilham|...]> <t1,t2,...> [0 biasa | 1 depan dekat | 2 belakang | 3 atas | v tanpa hitungan | - tanpa gambar] [lebar]
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); n = A[1]; TT, f, km = uji(n); lebar = int(A[4]) if len(A) > 4 else 480; dk = A[3] if len(A) > 3 else '0'
    camera(*{'1': ((-.05, 0, 1.62), 9, 0, 6, 300), '2': ((-.05, 0, 1.62), 9, 180, 6, 300), '3': ((.2, 0, 1.75), 9, 20, 60, 260)}.get(dk, km))
    for q in A[2].split(','):
        f(float(q)); bpy.context.view_layer.update(); print('KAKI', n, q, round(lantai_(TT[0]), 4), [tuple(round(v, 3) for v in o.matrix_world.translation) for o in TT[0].sementara if o.type == 'EMPTY' and o.parent == TT[0].akar], flush=True)
        if n.startswith('lambai'): print('KEPALA', n, q, round(wajah_(TT[0]), 4), flush=True)
        if n.startswith('duduk') and float(q) == 1: P_ = [o for o in TT[0].sementara if o.type == 'EMPTY' and o.parent == TT[0].badan]; K_ = jala(TT[0], lambda o: o.parent == TT[0].akar); print('PAHA', n, [round(min((p-x).length/1.5*(-1 if all(silang(B, p, a)%2 for a in ARAH) else 1) for o, P, *_ in jala(e) for _o, _P, B, *_r in K_ for p in P[::3] for x in [B.find_nearest(p)[0]]), 4) for e in P_])
        for a in range(len(TT) if dk != 'v' else 0):
            for b in range(a+1, len(TT)): print('TEMBUS', n, q, a, b, *tembus(TT[a], TT[b]), flush=True)
        if dk != '-': render(os.path.abspath(f'{A[0]}/{n.replace(":", "_")}{dk}_{float(q):05.2f}.png'), lebar, lebar if dk not in '0v' else round(lebar*1.25), 10)
