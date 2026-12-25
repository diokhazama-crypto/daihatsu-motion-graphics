"""Video "Salah Siapa? Sales!" 64,67 dtk, 30 fps: pose 3D dihitung di setiap frame, latar digambar sekali per adegan.
python salah_gerak.py <folder> <a1,a2,...|semua> [skala] [sampel] [bagian/jumlah] [langkah]        # atau: uji <a1,...|semua> = lompatan pose tanpa render
Waktu t semua adegan = detik di video, jadi gerak langsung mengikuti src/salah/kalimat.json. Susun dengan scripts/salah_susun.py."""
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from salah_benda import *
import dio, spv_kambing, baru_satu_gerak as BG
from baru_satu_gerak import jalur, tambah, hidup, kedip, suku, langkah_, DASAR as DASAR_, DH as DH_, S2, lembut
from seri_sales import seg, io, lerp, cl
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); FPS, N, TT = 30, 1940, 1940/30; TUMPANG = 15
MULAI = dict(a1=0, a2=129, a3=270, a4=363, a5=486, a6=585, a7=735, a8=882, a9=996, a10=1125, a11=1242, a12=1337, a13=1398, a14=1530, a15=1647, a16=1747, a17=1855)
NAMA = list(MULAI); AKHIR = {n: (MULAI[NAMA[i+1]]+TUMPANG if i+1 < len(NAMA) else N) for i, n in enumerate(NAMA)}

# ---------------------------------------------------------------- mulut
KATA = [w for s in json.load(open(f'{AKAR}/src/salah/kalimat.json')) for w in s['kata']]
def ucap(a, b):
    """suku kata (mulai, lama, vokal) dari kata yang mulai di antara detik a dan b"""
    q = []
    for w in KATA:
        if not a <= w['a'] < b: continue
        s = w['t'].lower().replace('spk', 'espeka').replace('ac', 'ase'); L = [c for c in s if c in 'aiueo'] or ['e']; d = max(.10*len(L), w['b']-w['a'])/len(L)
        q += [(w['a']+d*i, d*1.12, v) for i, v in enumerate(L)]
    return q
BG.LEBAR |= dict(e=(13, 1.4, 8, 3.0, 4.4), u=(5.6, 3.6, 7.5, 0, 0), datar=(9, .5, .9, .3, 0), sedih=(10.5, .6, 1.0, -3.2, 0), marah=(11.5, .7, 1.1, -2.6, 0), kaget=(6.4, 4, 8, 0, 0), nganga=(8.8, 6, 16, 0, 0), geram=(14, 1.6, 6.5, -2.4, 5.5), protes=(12.5, 4, 12, -4, 4.6))
def bibir_(t, L):
    """bentuk dasar mulut dari daftar (detik, bentuk), berganti halus 0,22 detik"""
    q = [(L[0][1], 1.)]
    for a, b in L[1:]:
        u = io(seg(t, a, .22))
        if u > 0: q = [(n, w*(1-u)) for n, w in q if w*(1-u) > .004]+[(b, u)]
    return q

# ---------------------------------------------------------------- tokoh
DK = dict(kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12), jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0), bentuk_ki='kepal', bentuk_ka='kepal', mata='lebar', kelopak=.82, keringat=0)
D0 = {**DASAR_, **DK}; H0 = {**DH_, **{k: v for k, v in DK.items() if k[:4] not in ('kaki', 'arah', 'keri')}, 'urat': 0, 'kelopak': .85}; H0.pop('keringat', 0)
C0 = {**D0, 'ki': (-.32, -.10, .67), 'ka': (.32, -.10, .67)}; J0 = {**{k: v for k, v in H0.items() if k != 'urat'}, 'alis': -.2, 'naik': 1}
TERUS = dict(ki=(-.38, -.10, .68), ka=(.38, -.10, .68))
def badan_(T, k):
    """kebalikan matriks badan untuk pose k, dihitung langsung (tanpa menyegarkan seluruh adegan)"""
    from mathutils import Euler; p = k['pinggul']; G = T.G; return (Matrix.LocRotScale(G.location, G.rotation_euler, G.scale) @ Matrix.Translation((p[0], p[1], p[2]+.20)) @ Euler([math.radians(a) for a in k['condong']]).to_matrix().to_4x4()).inverted()
def tangan_di(T, k, titik, sisi='ki'): k[sisi] = tuple(badan_(T, k) @ Vector(titik))
def bersihkan(T):
    """hapus bagian lama sekaligus (jauh lebih cepat daripada satu per satu)"""
    O = [o for o in T.sementara]; D = {o.data for o in O if o.data}; bpy.data.batch_remove(O); bpy.data.batch_remove([d for d in D if d.users == 0]); T.sementara = []
def tunjuk(T, k, titik, sisi='ka', u=1, L=.50, bentuk='tunjuk'):
    """lengan lurus menunjuk titik dunia; u = 0..1 dari pose semula"""
    if u <= 0: return
    q = badan_(T, k) @ Vector(titik); sg = 1 if sisi == 'ka' else -1; A = Vector((sg*.205, 0, 1.095)); d = (q-A).normalized()
    if d.y > -.25 and abs(d.x) < .8: pass
    h = A+d*L; m = S(pi*min(1, u))*.10; k[sisi] = tuple(lerp(a, b, u) for a, b in zip(k[sisi], (h.x, h.y-m, h.z))); k['siku_'+sisi] = tuple(lerp(a, b, u) for a, b in zip(k['siku_'+sisi], (sg*.7, .2, -1)))
    if u > .35: k['bentuk_'+sisi] = bentuk
    k['jempol_'+sisi] = tuple(lerp(a, b, u) for a, b in zip(k['jempol_'+sisi], (-sg*.35, 0, 1)))
def lihat(T, k, titik, u=1, maks=62, mata_=2.6):
    """kepala dan mata menghadap titik dunia"""
    if u <= 0: return
    q = badan_(T, k) @ Vector(titik)-Vector((0, 0, 1.59)); y = math.degrees(math.atan2(q.x, -q.y)); o = T.G.matrix_basis.inverted() @ Vector(titik); y0 = math.degrees(math.atan2(o.x, -o.y)); y = y0+(y-y0+180) % 360-180; R_ = math.degrees(T.G.rotation_euler[2]); R_ = (R_+180) % 360-180; bt = 50 if maks <= 70 else 104; tot = R_+y; y = max(-bt, min(bt, tot))-R_ if abs(R_) < 95 else y; x = -math.degrees(math.atan2(q.z, math.hypot(q.x, q.y))); y = max(-maks, min(maks, y)); x = max(-20, min(22, x)); r = k['kepala_rot']; k['kepala_rot'] = (lerp(r[0], x+(r[0]*.4), u), r[1], lerp(r[2], y+r[2]*.12, u)); l = k['lirik']; k['lirik'] = (lerp(l[0], max(-1, min(1, y/25))*mata_, u), lerp(l[1], max(-1, min(1, -x/20))*1.6, u))
def lakon(T, t, awal, kunci=(), bibir=((0, 'senyum'),), kata=(), kd=(), p=0, g=1, tau=None, ubah=None, angguk=1):
    """satu tokoh pada detik t: jalur pose + napas + bibir + kedip"""
    k = jalur(t, awal, *kunci); hidup(k, t if tau is None else tau, p, g); q, w = suku(t, *kata) if kata else ([], 0); w = min(1, w); tambah(k, kepala_rot=(3*w*angguk, 0, 0), condong=(1.2*w*angguk, 0, 0))
    if ubah: ubah(k)
    if type(T) is not Hendra: k.pop('urat', None)
    if type(T) in (Hendra, Juragan): k.pop('keringat', None)
    if type(T) is Haris: k['brosur'] = False
    m = [(n, b*(1-w)+.001) for n, b in bibir_(t, bibir)]+[(n, b) for n, b in q if b > .004]; T.akhir = k
    k2 = dict(k); dio.KELOPAK[0] = max(.12, min(1.08, kedip(t, *kd)*k2.pop('kelopak', 1))); k2['mulut'] = ''; UJI is None and bersihkan(T); T.pose(**k2); dio.KELOPAK[0] = 1.; MULUT_(T, m); return k
def MULUT_(T, m):
    if UJI is not None: return
    BG.mulut(T, *m)
UJI = None
def kepala_dunia(T, z=1.62): return T.G.matrix_world @ Vector((0, -.1, z+.2))
def jalan(T, k, jarak, u, A=.18, angkat=1, lengan=.26, turun=.035, condong=5, lu=1):
    """berjalan: u = 0 diam .. 1 berjalan penuh; jarak dalam satuan dunia"""
    if u <= 0: return
    (ly, lz), (ry, rz), p = langkah_(jarak/K, A); a = S(2*pi*p); L, R = k['kaki_ki'], k['kaki_ka']; k['kaki_ki'] = (lerp(L[0], -.10, u), lerp(L[1], ly, u), lerp(L[2], lz*angkat, u)); k['kaki_ka'] = (lerp(R[0], .10, u), lerp(R[1], ry, u), lerp(R[2], rz*angkat, u))
    for n in ('arah_ki', 'arah_ka'): k[n] = tuple(x*(1-.8*u) for x in k[n])
    c = Co(2*pi*p); tambah(k, pinggul=(0, 0, u*(-turun+turun*.65*abs(c))), condong=(condong*u, 0, 6*a*u), kepala_rot=(-condong*.4*u, 0, -5*a*u))
    if lengan:
        for s_, sg, q in (('ki', -1, 1), ('ka', 1, -1)):
            if k.get('bebas_'+s_, 1): k[s_] = tuple(lerp(b, c_, u*lu) for b, c_ in zip(k[s_], (sg*.32, lengan*q*S(2*pi*p+pi/2), .74+.05*abs(a)))); k['siku_'+s_] = tuple(lerp(b, c_, u*lu) for b, c_ in zip(k['siku_'+s_], (sg*.4, 1, 0)))
def letak(T, x, y, rot): T.G.location = (x, y, 0); T.G.rotation_euler[2] = math.radians(rot)
def halus(t, a, d): return io(seg(t, a, d))
def bukit(t, a, d): return S(pi*seg(t, a, d))
def jalan_x(u):
    """jarak 0..1 dengan awal dan akhir pelan, tengah tetap"""
    a = .16; return 0 if u <= 0 else 1 if u >= 1 else (u*u/(2*a) if u < a else u-a/2 if u < 1-a else 1-a-(1-u)**2/(2*a))/(1-a)
def kamera(lensa=55, z=2.62, x=0, fok=(0, -.9, 2.3), f=2.4, el=2.5): kam((x, 0, z), lensa, el, fok=fok, f=f)
ROT = lambda **k: k
BUKA = lambda s: {'bentuk_'+s: 'buka'}
BAHU = dict(ki=(-.47, -.26, 1.02), ka=(.47, -.26, 1.02), siku_ki=(-.5, .4, -1), siku_ka=(.5, .4, -1), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(-1, .2, .4), jempol_ka=(1, .2, .4))
BENTUR = dict(ki=(-.14, -.34, .95), siku_ki=(-1, .3, -.3), ka=(.14, -.34, .95), siku_ka=(1, .3, -.3), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1))      # tangan bertemu di depan perut
LESU = dict(ki=(-.26, -.10, .66), ka=(.26, -.10, .66), siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), bentuk_ki='kepal', bentuk_ka='kepal', kepala_rot=(15, 0, 0), condong=(7, 0, 0), pinggul=(0, .02, -.05), alis=-1.0, naik=0, kelopak=.6, lirik=(0, -2), jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0))
def CM(P):
    """tukar tangan kiri dan kanan dalam satu pose"""
    return {(k[:-2]+('ka' if k.endswith('ki') else 'ki') if k.split('_')[0] in ('ki', 'ka', 'siku', 'bentuk', 'jempol') else k): ((-v[0], *v[1:]) if isinstance(v, tuple) and k.split('_')[0] in ('ki', 'ka', 'siku', 'jempol') else v) for k, v in P.items()}
R0 = []                                                                                 # akar benda yang bergerak di adegan ini
def gerak(*L):
    for o in L: R0.append(o.G if hasattr(o, 'badan') else o)

# ---------------------------------------------------------------- 1 dan 17: satu kantor menunjuk Dio (akhir menyambung ke awal)
def kantor():
    def isi(): T = layar_('MEETING PENJUALAN'); [box((.24, .004, q), (-1.05+.42*i, -.056, -.70), mat('#5FC3F0' if i < 5 else '#FFD23F', emit=.9), T, 0) for i, q in enumerate((.26, .42, .36, .62, .52, .92))]
    D_, A = ruang_rapat(isi); B = Bocor(); gerak(A, *B.semua())
    P = dict(D=Tokoh('dio', (0, -.95, 0), 0, K), H=Hendra((1.66, -.20, 0), -36, K), A=Aron((-1.64, -.25, 0), 38, K), C=Kacab((.92, 2.0, 0), -14, K), I=Ilham((-.92, 1.9, 0), 14, K)); gerak(*P.values()); kamera(f=3); return P, A, B
SISI = dict(H='ki', A='ka', C='ki', I='ka', R='ka', Q='ki')
DIO1 = dict(D0, **{**BAHU, 'ki': (-.40, -.28, .98), 'ka': (.40, -.28, .98)}, naik=2, alis=-.8, kelopak=1, keringat=2, kepala_rot=(-1, 0, 0), condong=(-3, 0, 0), pinggul=(0, .01, -.01))
ORANG1 = dict(H=dict(H0, alis=.55, urat=1, condong=(6, 0, 0)), A=dict(D0, alis=-.2, keringat=1), C=dict(C0, alis=.1, keringat=1), I=dict(D0, alis=.1, keringat=1), R=dict(D0, alis=.1), Q=dict(D0, alis=-.2, keringat=1))
BIB1 = dict(H='marah', A='datar', C='datar', I='datar', R='datar', Q='kaget'); FASE = dict(H=0, A=1.3, C=2.6, I=3.9, R=5.0, Q=.7)
def guncang(A, B, tau, k=.0): A.rotation_euler = (math.radians(.8*k*S(2*pi*11*tau)), math.radians(7+(.35+1.5*k)*S(2*pi*7*tau)), 0); B.ubah(tau, 1+.35*k)
def a1():
    P, A, B = kantor(); wajah = lambda: (P['D'].G.location.x, P['D'].G.location.y-.1, 2.45)
    def pose(t):
        guncang(A, B, t, seg(t, 2.95, .2)*(1-.6*seg(t, 3.9, .5)))
        lakon(P['D'], t, DIO1, ((1.30, .40, dict(condong=(-9, 0, 0), pinggul=(0, .05, -.03), ki=(-.34, -.30, 1.18), ka=(.34, -.30, 1.18), kepala_rot=(3, 0, 0), alis=-1), 'pegas'), (2.30, .45, dict(condong=(1, 3, 0), pinggul=(0, 0, 0), kepala_rot=(0, -4, -4), ki=(-.46, -.26, 1.0), alis=-.5), 'io')),
              ((0, 'kaget'), (1.25, 'nganga'), (1.95, 'sedih'), (3.95, 'sedih')), ucap(2.4, 4), (1.05, 2.25, 4.2), 0, ubah=lambda k: tunjuk(P['D'], k, (1.35, 4.4, 4.4), 'ka', halus(t, 2.62, .42), .52, 'tunjuk'))
        for n in 'HACI':
            def u(k, n=n):
                b = bukit(t, 1.26+.03*FASE[n], .45); tambah(k, condong=(6*b, 0, 0), kepala_rot=(3*b, 0, 0)); L = .50+.028*b+.010*S2(t, 2.2, FASE[n])*seg(t, .3, .4); tunjuk(P[n], k, wajah(), SISI[n], 1, L); lihat(P[n], k, wajah(), 1); lihat(P[n], k, (1.4, 4.4, 4.3), .85*halus(t, 3.10+.04*FASE[n], .3)*(1-halus(t, 3.86+.05*FASE[n], .4)), 75)
            lakon(P[n], t, ORANG1[n], (), ((0, BIB1[n]), (3.15+.03*FASE[n], 'kaget'), (4.05, BIB1[n])), (ucap(0, .9) if n == 'H' else [])+ucap(1.2, 1.5), (.9+.2*FASE[n], 2.9), FASE[n], ubah=u)
    return pose
def a17():
    P, A, B = kantor(); wajah = lambda: (P['D'].G.location.x, P['D'].G.location.y-.1, 2.45); T0 = dict(A=62.02, H=62.24, C=62.44, I=62.60, R=62.74, Q=62.88)
    def pose(t):
        tau = t-TT; guncang(A, B, tau, 0)
        lakon(P['D'], t, dict(D0, **LESU), ((61.9, .4, dict(kepala_rot=(4, 0, -4), kelopak=.9, condong=(2, 0, 0)), 'io'), (62.30, .38, dict(kepala_rot=(0, 0, -26), lirik=(-3, 0), kelopak=1, pinggul=(0, 0, 0), alis=-.7), 'io'), (62.92, .42, dict(kepala_rot=(0, 0, 26), lirik=(3, 0), naik=1), 'io'), (63.52, .60, {k: v for k, v in DIO1.items() if k in ('ki', 'ka', 'siku_ki', 'siku_ka', 'bentuk_ki', 'bentuk_ka', 'jempol_ki', 'jempol_ka', 'naik', 'alis', 'kelopak', 'kepala_rot', 'condong', 'pinggul', 'lirik', 'keringat')}, 'io')),
              ((61, 'sedih'), (63.6, 'kaget')), (), (62.72, 63.42), 0, tau=tau)
        for n in 'HACI':
            def u(k, n=n):
                a = halus(t, T0[n], .42); lihat(P[n], k, (.3, -3.5, 2.6), .75*(1-a)); lihat(P[n], k, wajah(), a); tunjuk(P[n], k, wajah(), SISI[n], halus(t, 63.50+.05*FASE[n], .42), .50+.010*S2(tau, 2.2, FASE[n])*0)
            aw = dict(ORANG1[n], condong=(0, 0, 0), urat=0) if n == 'H' else ORANG1[n]
            lakon(P[n], t, aw, ((63.45, .5, dict(condong=(6, 0, 0), urat=1), 'io'),) if n == 'H' else (), ((61, BIB1[n]),), ucap(63.6, 64.5) if n == 'H' else [], (61.95+.1*FASE[n], 63.25), FASE[n], tau=tau, ubah=u)
    return pose

# ---------------------------------------------------------------- 2: meeting tiap hari
def a2():
    def isi(): T = layar_('AGENDA MEETING'); [text(s, .27, (-1.32, -.056, z), mat(c, emit=1), T, depth=.002, bevel=0, align='LEFT') for s, z, c in (('1. Salah siapa?', .12, 'white'), ('2. Sales', -.22, '#FFD23F'), ('3. Selesai', -.56, 'white'))]
    ruang_rapat(isi); H, D, I, Q = Hendra((.98, -.70, 0), -22, K), Tokoh('dio', (-.98, -.85, 0), 20, K), Ilham((-.42, 1.45, 0), 8, K), Iqbal((.42, 1.55, 0), -4, K); gerak(H, D, I, Q); kamera(f=3); w = (-.98, -.95, 2.45); hw = (.98, -.8, 2.6)
    def pose(t):
        lakon(H, t, dict(H0, alis=.35, kepala_rot=(2, 0, -6)), ((4.75, .45, dict(ki=(-.36, -.38, 1.12), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(1, 0, .2)), 'pegas'), (5.75, .45, dict(ki=(-.46, -.30, 1.30), ka=(.40, -.32, 1.12), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(-1, 0, .2)), 'pegas'), (6.55, .45, dict(ka=(.30, -.13, .66), siku_ka=(1, .3, .2), bentuk_ka='kepal'), 'io'), (7.45, .5, dict(condong=(7, 0, 0), alis=.55, urat=1), 'pegas')),
              ((4, 'geram'), (5.3, 'marah'), (5.8, 'geram'), (6.6, 'marah'), (7.5, 'geram'), (8.7, 'marah')), (), (5.2, 6.9, 8.75), 0, ubah=lambda k: (tambah(k, ki=(0, 0, .05*S2(t, 1.6)*seg(t, 4.9, .3)*(1-seg(t, 7.2, .3)))), lihat(H, k, w, .8), tunjuk(H, k, w, 'ki', halus(t, 7.50, .36), .50+.015*S2(t, 2.4)*seg(t, 7.9, .2))))
        lakon(D, t, dict(D0, kepala_rot=(0, 0, -14), lirik=(-1, 0), naik=1), ((4.60, .5, dict(ka=(.30, -.40, 1.05), siku_ka=(1, .2, -.5), bentuk_ka='buka', jempol_ka=(0, 0, 1), kepala_rot=(-1, 3, -18)), 'pegas'), (6.05, .45, dict(ka=(.42, -.34, 1.20), kepala_rot=(1, -3, -16), alis=-.4), 'pegas'), (7.30, .45, dict(ka=(.27, -.12, .68), siku_ka=(1, .25, .1), bentuk_ka='kepal', jempol_ka=(0, -1, 0)), 'io'), (7.62, .5, dict(condong=(-8, 0, 0), pinggul=(0, .04, -.04), kepala_rot=(-2, 0, 14), lirik=(3, 1), alis=-.9, kelopak=1, keringat=1, ki=(-.18, -.30, .92), ka=(.18, -.30, .92), siku_ki=(-1, .4, -.3), siku_ka=(1, .4, -.3)), 'pegas')),
              ((4, 'senyum'), (7.2, 'datar'), (7.7, 'sedih')), ucap(4.6, 7.1), (4.55, 5.95, 7.35, 8.8), 1)
        for T, p in ((I, 2.2), (Q, 4.1)): lakon(T, t, dict(D0, kelopak=.8), ((8.0+.12*(T is Q), .4, dict(kelopak=1, naik=1), 'io'),), ((4, 'datar'),), (), (5.0+p*.2, 7.5+p*.1), p, ubah=lambda k: (lihat(T, k, hw, .9*(1-halus(t, 7.95+.03*p, .42))), lihat(T, k, w, halus(t, 7.95+.03*p, .42)), tambah(k, kepala_rot=(4*bukit(t, 5.9, .4)+4*bukit(t, 6.45, .4), 0, 0))))
    return pose

# ---------------------------------------------------------------- 3 dan 4: grafik turun, grafik naik
def layar_grafik(naik):
    q = (.22, .34, .46, .60, .78, .98) if naik else (.98, .80, .66, .48, .34, .18); J = {}
    def isi():
        T = J['T'] = layar_('PENJUALAN'); J['b'] = [box((.27, .004, 1), (-1.05+.42*i, -.056, -.74), mat('#5FC3F0', emit=.9), T, 0) for i in range(6)]
        J['g'], J['p'] = panah([(-1.18+.46*i, -.075, -.62+v*1.02) for i, v in enumerate(q)], .034, mat('#3FE07A' if naik else '#FF4B3E', emit=1.6), T)
    def ubah(t, a):
        for i, o in enumerate(J['b']): o.scale.z = max(.02, q[i]*lembut((t-a-.08*i)/.40))
        J['p'](halus(t, a+.10, .75))
    return isi, J, ubah
def a3():
    isi, J, ub = layar_grafik(0); ruang_rapat(isi); H, D, A = Hendra((-.95, -.70, 0), 20, K), Tokoh('dio', (.98, -.85, 0), -18, K), Aron((.18, 1.5, 0), 2, K); gerak(H, D, A, *J['g'], *J['b']); kamera(f=3); w = (.98, -.95, 2.45); ly = (-1.3, 4.5, 4.0)
    def pose(t):
        ub(t, 9.75)
        def uH(k): a, b = halus(t, 9.35, .40), halus(t, 10.62, .34); lihat(H, k, w, b); lihat(H, k, ly, a*(1-b), 80); tunjuk(H, k, (-2.6, 2.4, 4.4), 'ki', a*(1-halus(t, 10.45, .35)), .52); tunjuk(H, k, w, 'ka', b, .50+.02*bukit(t, 11.45, .4))
        lakon(H, t, dict(H0, alis=.35), ((10.60, .45, dict(condong=(7, 0, 0), alis=.6, urat=1), 'pegas'), (11.45, .4, dict(condong=(12, 0, 0)), 'pegas')), ((9, 'geram'), (10.6, 'marah'), (11.95, 'marah')), ucap(10.7, 11.9), (9.5, 11.3), 0, ubah=uH)
        lakon(D, t, dict(D0, naik=1), ((10.72, .4, dict(ka=(.12, -.34, 1.02), siku_ka=(1, .3, -.4), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), alis=-.6, naik=3, kelopak=1), 'pegas'), (11.50, .45, dict(BAHU, condong=(-8, 0, 0), pinggul=(0, .04, -.03), alis=-1, keringat=1), 'pegas')), ((9, 'senyum'), (10.2, 'kaget'), (10.75, 'kaget'), (11.5, 'nganga'), (12.0, 'sedih')), (), (9.65, 11.35), 2,
              ubah=lambda k: (lihat(D, k, ly, halus(t, 9.55, .4)*(1-halus(t, 10.70, .35)), 85), lihat(D, k, (-.95, -.8, 2.6), halus(t, 10.70, .35)*(1-.0))))
        lakon(A, t, dict(D0), (), ((9, 'datar'), (10.3, 'kaget'), (11.6, 'datar')), (), (9.9, 11.2), 4, ubah=lambda k: (lihat(A, k, ly, halus(t, 9.5, .4)*(1-halus(t, 11.0, .55)), 75), lihat(A, k, w, halus(t, 11.0, .55)), tunjuk(A, k, w, 'ka', halus(t, 11.42, .38))))
    return pose
def a4():
    isi, J, ub = layar_grafik(1); ruang_rapat(isi); H, D, R = Hendra((1.0, -.70, 0), -20, K), Tokoh('dio', (-.92, -.85, 0), 16, K), Haris((.02, 1.5, 0), 0, K); gerak(H, D, R, *J['g'], *J['b']); kamera(f=3); w = (-.92, -.95, 2.45); ly = (-1.3, 4.5, 4.0)
    def pose(t):
        ub(t, 12.95); n = seg(t, 13.72, .1)*(1-seg(t, 14.42, .12)); loncat = lambda a: max(0, bukit(t, a, .36))**.8
        def uD(k): k['angkat'] = .15*loncat(13.62)+.11*loncat(14.02); k['gepeng'] = 1-.05*bukit(t, 13.46, .18)-.04*bukit(t, 13.97, .10); lihat(D, k, ly, halus(t, 12.75, .45)*(1-halus(t, 13.45, .45)), 72); lihat(D, k, (1.0, -.8, 2.6), halus(t, 14.30, .35)*(1-halus(t, 15.35, .4))); tambah(k, ki=(0, 0, .05*n*S2(t, 2.6)), ka=(0, 0, -.05*n*S2(t, 2.6)))
        lakon(D, t, dict(D0, naik=1), ((13.42, .18, dict(pinggul=(0, 0, -.07), ki=(-.34, -.10, .80), ka=(.34, -.10, .80)), 'io'), (13.60, .40, dict(pinggul=(0, 0, 0), ki=(-.44, -.16, 1.50), ka=(.44, -.16, 1.50), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4), naik=4, alis=-.4, kelopak=1, kepala_rot=(-6, 0, 0)), 'pegas'), (14.42, .5, dict(ki=(-.40, -.22, 1.16), ka=(.40, -.22, 1.16), alis=-.7, kepala_rot=(0, 0, 0)), 'io'), (15.25, .75, LESU, 'io')),
              ((12, 'senyum'), (13.5, 'tawa'), (14.5, 'kaget'), (15.4, 'sedih')), (), (12.7, 14.35, 15.6), 1, ubah=uD)
        def uH(k): b = halus(t, 13.88, .35); lihat(H, k, ly, halus(t, 12.8, .4)*(1-b), 80); lihat(H, k, w, b); tunjuk(H, k, w, 'ki', halus(t, 15.36, .32), .50)
        lakon(H, t, dict(H0, alis=.3), ((13.90, .45, dict(ki=(-.44, -.34, 1.10), ka=(.44, -.34, 1.10), siku_ki=(-.6, .3, -1), siku_ka=(.6, .3, -1), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(-1, .2, .4), jempol_ka=(1, .2, .4), condong=(5, 0, 0), alis=.6, urat=1), 'pegas'), (15.30, .4, dict(ka=(.30, -.13, .66), siku_ka=(1, .3, .2), bentuk_ka='kepal', condong=(11, 0, 0)), 'pegas')), ((12, 'marah'), (13.3, 'kaget'), (13.95, 'marah')), ucap(14, 16), (13.1, 15.3), 0, ubah=uH)
        def uR(k): g = seg(t, 13.75, .2)*(1-seg(t, 15.0, .3)); d = .055*g*S2(t, 3.0); tambah(k, ki=(d, 0, 0), ka=(-d, 0, 0)); lihat(R, k, ly, halus(t, 12.8, .4)*(1-halus(t, 13.8, .4)), 80); lihat(R, k, w, halus(t, 13.8, .4)); tunjuk(R, k, w, 'ki', halus(t, 15.52, .36))
        lakon(R, t, D0, ((13.62, .4, dict(ki=(-.10, -.38, 1.08), ka=(.10, -.38, 1.08), siku_ki=(-1, .2, -.3), siku_ka=(1, .2, -.3), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)), 'pegas'), (15.15, .4, dict(ka=(.27, -.12, .68), siku_ka=(1, .25, .1), bentuk_ka='kepal', jempol_ka=(0, -1, 0)), 'io')), ((12, 'datar'), (13.6, 'tawa'), (15.2, 'datar')), (), (12.9, 14.9), 3.3, ubah=uR)
    return pose

# ---------------------------------------------------------------- 5: hujan
def a5():
    J = {}; ruang_rapat(lambda: J.update(h=Hujan())); H, D, I, A = Hendra((-1.62, -.15, 0), 34, K), Tokoh('dio', (.03, -.95, 0), 2, K), Ilham((1.64, -.25, 0), -36, K), Aron((.80, 2.0, 0), -14, K); gerak(H, D, I, A, *J['h'].semua()); kamera(f=3); w = (.06, -1.05, 2.45); ly = (-1.5, 4.5, 3.9); bpy.context.scene.view_settings.exposure = -.46
    def pose(t):
        J['h'].ubah(t); q = .17
        def org(T, sisi, p, a):
            def u(k): c, b = halus(t, 16.62+q*p*.4, .42), halus(t, a, .50); lihat(T, k, ly, c*(1-b), 80); lihat(T, k, w, b); tunjuk(T, k, w, sisi, halus(t, a+.12, .36), .50+.02*bukit(t, 18.80, .4)); tambah(k, condong=(5*bukit(t, 18.80, .45), 0, 0))
            return u
        lakon(H, t, dict(H0, alis=.3), ((18.0, .45, dict(alis=.6, urat=1, condong=(6, 0, 0)), 'pegas'),), ((16, 'marah'), (17.2, 'kaget'), (17.95, 'marah')), ucap(18, 19.3), (17.0, 18.6), 0, ubah=org(H, 'ka', 0, 17.92))
        lakon(I, t, dict(D0), (), ((16, 'datar'), (17.3, 'kaget'), (18.1, 'datar')), ucap(18.8, 19.3), (16.9, 18.4), 2, ubah=org(I, 'ki', 1, 18.10)); lakon(A, t, dict(D0), (), ((16, 'datar'), (17.35, 'kaget'), (18.2, 'datar')), ucap(18.8, 19.3), (17.5,), 4.4, ubah=org(A, 'ki', .5, 18.24))
        lakon(D, t, dict(D0, naik=1), ((17.98, .4, dict(kelopak=1, naik=3, alis=-.6, condong=(-4, 0, 0)), 'pegas'), (18.80, .5, dict(BAHU, ki=(-.48, -.24, 1.20), ka=(.48, -.24, 1.20), alis=-1, keringat=2, pinggul=(0, .02, -.02), kepala_rot=(-3, 6, 0)), 'pegas')), ((16, 'senyum'), (17.4, 'kaget'), (18.0, 'sedih'), (18.8, 'nganga')), (), (16.8, 18.55), 1,
              ubah=lambda k: (lihat(D, k, ly, halus(t, 16.70, .45)*(1-halus(t, 17.80, .5)), 62), lihat(D, k, (-1.6, -.9, 2.6), .8*halus(t, 17.95, .42)*(1-halus(t, 18.36, .46))), lihat(D, k, (1.6, -.9, 2.5), .8*halus(t, 18.36, .46)*(1-halus(t, 18.80, .45)))))
    return pose

# ---------------------------------------------------------------- 6: kucing kantor hamil
def a6():
    ruang_rapat(lambda: layar_('MEETING PENJUALAN')); meja_kecil((-.30, -.80, 0)); C = Kucing((-.30, -.80, .92), 6, 1.0); H, D, B, I = Hendra((-1.42, .10, 0), 34, K), Tokoh('dio', (1.12, -.85, 0), -16, K), Kacab((-.42, 1.35, 0), 2, K), Ilham((.55, 1.55, 0), -10, K); gerak(C.G, H, D, B, I); kamera(f=3, fok=(0, -.9, 2)); w = (1.12, -.95, 2.45); kc = (-.30, -.9, 1.75)
    def pose(t):
        a = 22.06; tk = bukit(t, 21.22, .30)+.7*bukit(t, 21.62, .26)+.6*bukit(t, 23.9, .3); C.pose(t, 6-14*halus(t, 20.5, .5)+44*lembut((t-22.62)/.42), 4*halus(t, 21.1, .3)*(1-halus(t, 22.5, .3)), 5*halus(t, 22.7, .4), (1.0*halus(t, 22.55, .2), .3), tk, kedip(t, 20.3, 21.95, 23.6), 1+.14*halus(t, 22.7, .25))
        for T, p, aw in ((H, 0, dict(H0, alis=.1, condong=(5, 0, 0))), (B, 2.5, dict(C0, condong=(6, 0, 0))), (I, 4.4, dict(D0, condong=(6, 0, 0)))):
            lakon(T, t, aw, ((21.30, .4, dict(naik=3, kelopak=1), 'io'), (a, .40, dict(condong=(0, 0, 0), alis=.55 if T is H else .15, naik=0), 'pegas')), ((19, 'senyum' if T is not H else 'datar'), (21.3, 'kaget'), (22.2, 'marah' if T is H else 'datar')), (), (20.4+.13*p, 22.85), p, ubah=lambda k: (lihat(T, k, kc, 1-halus(t, a, .30), 80), lihat(T, k, w, halus(t, a, .30), 85)))
        g = seg(t, 22.95, .15)*(1-seg(t, 24.35, .5))
        lakon(D, t, dict(D0, kepala_rot=(4, 0, -10)), ((20.2, .5, dict(BENTUR, naik=1), 'io'), (22.42, .30, dict(kelopak=1, naik=4, alis=-.6, condong=(-4, 0, 0)), 'pegas'), (22.92, .42, dict(ki=(-.27, -.44, 1.16), ka=(.27, -.44, 1.16), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, .1), jempol_ka=(-1, 0, .1), alis=-1.0, naik=2, keringat=3, condong=(-8, 0, 0), pinggul=(0, .05, -.03)), 'pegas')),
              ((19, 'senyum'), (21.3, 'tawa'), (22.45, 'kaget'), (22.95, 'protes'), (24.2, 'sedih')), ucap(23, 24.2), (20.7, 22.3, 24.3), 1, ubah=lambda k: (lihat(D, k, kc, .9*(1-halus(t, 22.40, .28)), 75), lihat(D, k, (-1.2, .1, 2.6), halus(t, 22.40, .28)*(1-.5*g)), tambah(k, ki=(.09*g*S2(t, 2.7), 0, .02*g*S2(t, 5.4)), ka=(.09*g*S2(t, 2.7), 0, -.02*g*S2(t, 5.4)), kepala_rot=(0, 0, 13*g*S2(t, 1.9, .5)))))
    return pose

# ---------------------------------------------------------------- 7: kenapa nggak ada customer
JUDUL = (('KENAPA', .36, .22, 28.02, 'white'), ('NGGAK ADA', .36, -.18, 28.42, 'white'), ('CUSTOMER?', .40, -.62, 28.78, '#FFD23F'))
def layar_judul(J=None):
    T = layar_(None, '#1A2140'); text('JUDUL MEETING HARI INI:', .15, (0, -.056, .62), mat('#9CD3F5', emit=1), T, depth=.002, bevel=0); L = [text(s, u, (0, -.056, z), mat(c, emit=1.2), T, depth=.002, bevel=0) for s, u, z, _, c in JUDUL]
    if J is not None: J['L'] = L
def a7():
    J = {}; ruang_rapat(lambda: layar_judul(J)); H, D, I, R = Hendra((1.05, -.60, 0), -18, K), Tokoh('dio', (-1.12, -.80, 0), 22, K), Ilham((-.62, 1.45, 0), 12, K), Haris((.30, 1.6, 0), -4, K); gerak(H, D, I, R, *J['L']); kamera(f=3); hw = (1.05, -.7, 2.6); ly = (-1.3, 4.5, 4.0)
    def pose(t):
        for o, q in zip(J['L'], JUDUL): s = max(.001, lembut((t-q[3]+.04)/.36)); o.scale = (s, s, 1)
        def uH(k): a = halus(t, 27.18, .45); tunjuk(H, k, (-.4, 3.2, 4.6), 'ki', a, .52); lihat(H, k, (-.5, -3, 2.4), .7*(1-a)); lihat(H, k, ly, a*(1-halus(t, 28.0, .4)), 80); lihat(H, k, (-.9, -.9, 2.4), halus(t, 28.0, .4)); tambah(k, ki=(0, 0, .05*S2(t, 1.8)*seg(t, 25.9, .2)*(1-seg(t, 27, .3))), ka=(0, 0, .05*S2(t, 1.8)*seg(t, 25.9, .2)*(1-seg(t, 27, .3))))
        lakon(H, t, dict(H0, alis=.2), ((24.98, .5, dict(ki=(-.34, -.36, 1.02), ka=(.34, -.36, 1.02), siku_ki=(-1, .3, -.5), siku_ka=(1, .3, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)), 'pegas'), (26.18, .5, dict(ki=(-.52, -.24, 1.24), ka=(.52, -.24, 1.24), condong=(-4, 0, 0), alis=.5, naik=2), 'pegas'), (27.15, .5, dict(ka=(.30, -.13, .66), siku_ka=(1, .3, .2), bentuk_ka='kepal', condong=(2, 0, 0), jempol_ka=(0, -1, 0)), 'io')), ((24, 'marah'), (27.9, 'marah')), ucap(27.2, 29.2), (25.4, 27.1, 29.2), 0, ubah=uH)
        lakon(D, t, D0, ((25.4, .5, dict(BENTUR), 'io'), (28.9, .5, dict(alis=-.7, kelopak=.72, naik=0), 'io')), ((24, 'senyum'), (27.6, 'kaget'), (28.95, 'datar')), (), (25.1, 26.6, 28.3), 2, ubah=lambda k: (lihat(D, k, hw, 1-halus(t, 27.4, .4)), lihat(D, k, ly, halus(t, 27.4, .4)*(1-halus(t, 28.95, .42)), 85), lihat(D, k, (-.3, -9, 2.6), halus(t, 28.95, .42)), tambah(k, kepala_rot=(5*bukit(t, 26.3, .4), 0, 0))))
        for T, p in ((I, 3.2), (R, 5.1)): lakon(T, t, D0, (), ((24, 'datar'), (28.4, 'kaget')), (), (25.2+.2*p, 28.0), p, ubah=lambda k: (lihat(T, k, hw, 1-halus(t, 27.45+.03*p, .4)), lihat(T, k, ly, halus(t, 27.45+.03*p, .4), 80), tambah(k, kepala_rot=(5*bukit(t, 26.2+.03*p, .4)+4*bukit(t, 26.7+.03*p, .4), 0, 0))))
    return pose

# ---------------------------------------------------------------- 8: pembeli mengetuk pintu
SDL = dict(ka=(.46, -.20, 1.42), siku_ka=(1, .1, -.5), bentuk_ka='buka', jempol_ka=(-1, 0, 0))
def a8():
    Dp, _ = ruang_rapat(layar_judul, pintu=1); B, H, D = Juragan((1.06, 6.0, 0), 0, K), Hendra((-1.20, -.55, 0), 16, K), Tokoh('dio', (-.28, .55, 0), 30, K); gerak(B, H, D, Dp); kamera(f=3.2, fok=(.4, .6, 2.3)); w = lambda: (B.G.location.x, B.G.location.y, 2.4)
    def pose(t):
        kt = sum(bukit(t, a, .10) for a in (30.40, 30.62, 30.84)); Dp.rotation_euler[2] = math.radians(1.2*kt+82*lembut((t-31.02)/.55)); u = jalan_x((t-31.10)/1.75); L = 5.0; letak(B, 1.06-.10*u, 6.0-L*u, -6*halus(t, 32.5, .4)); jl = halus(t, 31.05, .2)*(1-halus(t, 32.62, .3))
        def uB(k): jalan(B, k, L*u, jl, .20, 1, 0, .03, 3); k['ki'] = (-.36, -.10+.12*S(2*pi*L*u/K/.8)*jl, .70); tambah(k, ka=(.05*S2(t, 2.2)*seg(t, 31.4, .2)*(1-seg(t, 32.3, .3)), 0, 0))
        lakon(B, t, dict(J0, **{k: v for k, v in SDL.items()}), ((32.25, .5, dict(ka=(.24, -.36, 1.02), siku_ka=(1, .3, -.5), bentuk_ka='buka', jempol_ka=(0, 0, 1), naik=2), 'io'),), ((29, 'tawa'), (33.0, 'nyengir')), ucap(31.3, 33), (31.9, 33.2), 2, ubah=uB)
        lakon(H, t, dict(H0, alis=.25), ((30.55, .4, dict(naik=2, kelopak=1, condong=(-3, 0, 0)), 'pegas'), (31.95, .5, dict(alis=.6, naik=0, condong=(3, 0, 0)), 'io')), ((29, 'geram'), (30.4, 'kaget'), (31.9, 'marah')), (), (30.2, 31.7, 33.0), 0, ubah=lambda k: (lihat(H, k, (0, -4, 2.5), .7*(1-halus(t, 30.50, .36))), lihat(H, k, (1.05, 3.6, 2.5), halus(t, 30.50, .36), 88), tambah(k, condong=(0, 0, 22*halus(t, 30.55, .45)))))
        def uD(k): b = seg(t, 32.72, .12)*(1-seg(t, 33.5, .2)); lihat(D, k, (0, -4, 2.5), .6*(1-halus(t, 30.42, .34))); lihat(D, k, w() if t > 31.2 else (1.05, 3.8, 2.5), halus(t, 30.42, .34), 80); tambah(k, condong=(0, 0, 24*halus(t, 30.48, .45)), pinggul=(0, 0, -.02*b*(1+S2(t, 3.0)))); k['angkat'] = .06*bukit(t, 32.72, .28)
        lakon(D, t, dict(D0), ((30.46, .4, dict(naik=2, kelopak=1), 'pegas'), (32.50, .5, dict(BENTUR, naik=4, alis=-.5, ki=(-.10, -.36, 1.06), ka=(.10, -.36, 1.06)), 'pegas')), ((29, 'datar'), (30.45, 'kaget'), (32.45, 'tawa')), (), (30.1, 31.8, 33.1), 3, ubah=uD)
    return pose

# ---------------------------------------------------------------- 9: kami lagi meeting cari customer
def a9():
    ruang_rapat(layar_judul); H, B, D = Hendra((.92, -.70, 0), -26, K), Juragan((-.98, -.65, 0), 28, K), Tokoh('dio', (-.02, 1.35, 0), 0, K); gerak(H, B, D); kamera(f=2.6); wb, wh = (-.98, -.75, 2.4), (.92, -.8, 2.6)
    def pose(t):
        def uH(k): a = halus(t, 35.02, .32); lihat(H, k, wb, .95); tunjuk(H, k, (-.98, -.95, 2.15), 'ki', a*(1-halus(t, 36.42, .35)), .50, 'buka'); k['jempol_ki'] = tuple(lerp(x, y, a) for x, y in zip(k['jempol_ki'], (.6, 0, 1))) if t < 36.6 else k['jempol_ki']; tunjuk(H, k, (-.2, 3.2, 4.4), 'ka', halus(t, 36.40, .36), .52)
        lakon(H, t, dict(H0, alis=.4), ((33.75, .7, dict(condong=(-7, 0, 0), kepala_rot=(-5, 0, 0), pinggul=(.01, .03, .01), naik=2, kelopak=1), 'io'), (34.88, .45, dict(condong=(11, 0, 0), kepala_rot=(4, 0, 0), pinggul=(0, 0, -.02), alis=.65, naik=0, urat=1), 'pegas'), (35.86, .45, dict(condong=(6, 0, 0)), 'pegas'), (36.75, .4, dict(condong=(13, 0, 0)), 'pegas'), (37.3, .5, dict(condong=(4, 0, 0)), 'io')), ((33, 'marah'), (34.0, 'geram'), (35.8, 'marah')), [(a, d, {'a': 'teriak', 'e': 'a'}.get(v, v)) for a, d, v in ucap(35, 37.3)], (33.6, 34.75, 36.4), 0, ubah=uH, angguk=1.4)
        lakon(B, t, dict(J0, naik=1), ((33.55, .5, dict(ka=(.26, -.36, 1.00), siku_ka=(1, .3, -.5), bentuk_ka='buka', jempol_ka=(0, 0, 1)), 'io'), (35.00, .40, dict(condong=(-9, 0, 0), pinggul=(0, .05, -.03), naik=4, kelopak=1.05, alis=-.7, ki=(-.30, -.34, 1.14), ka=(.30, -.34, 1.14), siku_ki=(-1, .2, -.5), bentuk_ki='buka', jempol_ki=(1, 0, .2), jempol_ka=(-1, 0, .2)), 'pegas'), (37.0, .5, dict(ki=(-.32, -.14, .72), ka=(.32, -.14, .72), siku_ki=(-1, .3, .2), siku_ka=(1, .3, .2), condong=(-2, 0, 0), alis=-.5, naik=1), 'io')), ((33, 'nyengir'), (35.0, 'nganga'), (35.9, 'kaget'), (37.05, 'sedih')), (), (33.9, 35.85, 37.2), 2, ubah=lambda k: lihat(B, k, wh, .95))
        def uD(k): b = halus(t, 36.92, .42); lihat(D, k, wb, .9*(1-halus(t, 34.3, .4))); lihat(D, k, wh, halus(t, 34.3, .4)*(1-b), 70); tambah(k, kepala_rot=(10*b, 0, 0))
        lakon(D, t, dict(D0, naik=2, **{k: v for k, v in BENTUR.items()}), ((34.95, .4, dict(naik=3, alis=-.7, kelopak=1, ki=(-.27, -.12, .70), ka=(.27, -.12, .70)), 'pegas'), (36.90, .42, dict(ka=(.09, -.435, 1.56), siku_ka=(1, .1, -.5), bentuk_ka='buka', jempol_ka=(1, 0, .15), alis=-.9, naik=0, kelopak=.5), 'io')), ((33, 'tawa'), (34.95, 'nganga'), (36.95, 'sedih')), (), (33.8, 35.6), 4, ubah=uD)
    return pose

# ---------------------------------------------------------------- 10: customernya pulang
def a10():
    Dp, _ = ruang_rapat(layar_judul, pintu=1); B, D, H, I = Juragan((.98, 1.6, 0), 180, K), Tokoh('dio', (-.30, -.85, 0), 100, K), Hendra((-1.64, -.10, 0), 36, K), Ilham((1.74, .05, 0), -40, K); gerak(B, D, H, I, Dp); kamera(f=3.2, fok=(0, -.5, 2.3)); w = (-.30, -.95, 2.45)
    def pose(t):
        u = jalan_x((t-37.35)/2.35); L = 5.6; letak(B, .98+.08*u, 1.5+L*u, 180); lakon(B, t, dict(J0, **{k: v for k, v in LESU.items() if k[:4] not in ('ki', 'ka')}), (), ((37, 'sedih'),), (), (), 2, ubah=lambda k: jalan(B, k, L*u, 1-halus(t, 39.4, .3), .20, 1, .20, .03, 5)); Dp.rotation_euler[2] = math.radians(82*(1-halus(t, 39.62, .55))-1.5*bukit(t, 40.17, .2))
        v = halus(t, 38.98, .68); letak(D, -.30, -.85, lerp(112, 4, v)); g = halus(t, 37.75, .4)*(1-halus(t, 39.0, .4))
        def uD(k): k['arah_ki'] = (0, 0, -8); tunjuk(D, k, (1.0, 5, 2.6), 'ka', g, .50+.02*S2(t, 1.8), 'buka'); lihat(D, k, (1.0, 5, 2.4), .9*(1-halus(t, 38.58, .46))); lihat(D, k, (-1.5, -.8, 2.6), .8*halus(t, 39.55, .42)*(1-halus(t, 39.98, .46))); lihat(D, k, (1.6, -.8, 2.4), .8*halus(t, 39.98, .46)*(1-halus(t, 40.45, .42))); h = .07*bukit(t, 39.05, .28); q = k['kaki_ka']; k['kaki_ka'] = (q[0], q[1], h); q = k['kaki_ki']; k['kaki_ki'] = (q[0], q[1], .07*bukit(t, 39.30, .28))
        lakon(D, t, dict(D0, naik=2, alis=-.8, kelopak=1), ((40.40, .5, dict(LESU, keringat=1), 'io'),), ((37, 'nganga'), (38.9, 'sedih'), (39.7, 'kaget'), (40.4, 'sedih')), (), (38.4, 39.55, 40.4), 1, ubah=uD)
        for T, sisi, p, a in ((H, 'ka', 0, 39.24), (I, 'ki', 3, 39.44)): lakon(T, t, dict(H0, alis=.3) if T is H else D0, ((39.2, .45, dict(condong=(6, 0, 0), alis=.55, urat=1) if T is H else dict(condong=(3, 0, 0)), 'pegas'),), ((37, 'marah' if T is H else 'kaget'), (39.2, 'marah' if T is H else 'datar')), ucap(39.2, 41) if T is H else ucap(40.4, 41), (38.2+.1*p, 40.35), p, ubah=lambda k: (lihat(T, k, (1.0, 4.4, 2.4), 1-halus(t, a, .5), 80), lihat(T, k, w, halus(t, a, .5)), tunjuk(T, k, w, sisi, halus(t, a+.08, .36), .50+.02*bukit(t, 40.46, .4)), tambah(k, condong=(5*bukit(t, 40.46, .45), 0, 0))))
    return pose

# ---------------------------------------------------------------- 11: mengejar bapak itu di depan dealer
def a11():
    depan(False); cahaya_depan(); bpy.context.scene.view_settings.exposure = -.16; unit('sigra', (2.6, 5.0, .02), -30, 1.25); B, D = Juragan((-.6, -.35, 0), 80, K), Tokoh('dio', (-3, -.95, 0), 80, K); gerak(B, D); kamera(56, 2.55, f=3)
    def pose(t):
        ub = jalan_x((t-41.35)/2.70); xb = lerp(-.95, 1.18, ub); pt = halus(t, 43.84, .68); letak(B, xb, -.30, lerp(84, -34, pt)); jb = 1-halus(t, 43.80, .3)
        lakon(B, t, dict(J0, alis=-.4), ((44.02, .4, dict(naik=4, kelopak=1, ka=(.34, -.30, 1.02), siku_ka=(1, .3, -.5), bentuk_ka='buka', jempol_ka=(0, 0, 1)), 'pegas'),), ((41, 'sedih'), (44.05, 'kaget'), (44.45, 'senyum')), (), (42.3, 43.6), 2, ubah=lambda k: (jalan(B, k, 2.13*ub, jb, .20, 1, .20, .03, 4), lihat(B, k, (-.4, -1, 2.4), halus(t, 44.02, .55), 80)))
        u1 = jalan_x((t-40.75)/2.1); u2 = seg(t, 43.28, .98); u2 = u2*u2*(1.6-.6*u2) if u2 < 1 else 1; u2 = io(u2)*.5+u2*.5; x = -2.75+1.05*u1+1.42*u2; letak(D, x, -1.0, lerp(82, 44, halus(t, 44.08, .35))); js = 1-halus(t, 42.72, .2); jr = halus(t, 43.30, .18)*(1-halus(t, 44.10, .26))
        def uD(k):
            jalan(D, k, 1.05*u1, js, .10, 1.5, 0, .05, 3); s_ = js*(1-jr); tambah(k, condong=(9*s_, 0, 0), kepala_rot=(-6*s_, 0, 0)); jalan(D, k, 1.05+1.42*u2, jr, .20, 1.7, 0, .02, 13); a = S(2*pi*(1.42*u2/K/.8))
            for s, sg in (('ki', -1), ('ka', 1)): k[s] = tuple(lerp(p, q, jr) for p, q in zip(k[s], (sg*.28, -.12+sg*.22*a, .98+sg*.08*a)))
            z = halus(t, 43.70, .3); k['ka'] = tuple(lerp(p, q, z) for p, q in zip(k['ka'], (.40+.06*S2(t, 2.6), -.20, 1.50))); k['bentuk_ka'] = 'buka' if z > .4 else k['bentuk_ka']; k['jempol_ka'] = (-1, 0, .1) if z > .4 else k['jempol_ka']; lihat(D, k, (x-1.5, -4, 2.6), halus(t, 41.75, .3)*(1-halus(t, 42.35, .3))*.9, 75)
        lakon(D, t, dict(D0, ki=(-.24, -.36, 1.04), ka=(.24, -.36, 1.04), siku_ki=(-1, .2, -.5), siku_ka=(1, .2, -.5), kelopak=.9), ((42.45, .4, dict(naik=2, alis=.2), 'io'), (43.25, .4, dict(naik=3, alis=-.4, kelopak=1), 'pegas'), (44.05, .45, dict(ki=(-.30, -.14, .74), siku_ki=(-1, .25, .1)), 'io')), ((41, 'datar'), (42.4, 'nyengir'), (43.4, 'nganga'), (44.0, 'tawa')), (), (41.7, 42.95, 44.4), 1, ubah=uD)
    return pose

# ---------------------------------------------------------------- 12: dia beli lima
def a12():
    showroom(False); cahaya_showroom(); bpy.context.scene.view_settings.exposure = -.32; lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); box((5.6, 2.9, 1.15), (0, 7.0, 0), mat('#4A4C50', .5), None, .04); box((5.62, .04, .12), (0, 5.54, 1.0), mat(MERAH, .4), None, 0)
    for n, x, y, z, r in (('sigra', -2.25, 3.4, .0, -82), ('ayla', 0, 3.9, .0, -90), ('rocky', 2.25, 3.4, .0, -98), ('granmax', -1.25, 6.9, 1.16, -84), ('ayla', 1.25, 6.9, 1.16, -96)): unit(n, (x, y, z), r, 1.12)
    D, B = Tokoh('dio', (-.78, -1.0, 0), 32, K), Juragan((.78, -1.0, 0), -32, K); F = lima_spk(.62, 15); gerak(D, B, F); kamera(57, 2.55, f=3)
    def pose(t):
        a = 44.55; r = io(seg(t, a+.0, .34)); g = seg(t, a+.38, .2); M = Vector((0, -1.42, 1.50+.075*g*S2(t-a, 2.1))); T_ = lambda sg: Vector((sg*.42, -1.40, 1.18)).lerp(M+Vector((-sg*(-.035), 0, 0)), r); b = lembut((t-45.72)/.42)
        lakon(D, t, dict(D0, bentuk_ki='buka', siku_ki=(-.5, .3, -1), jempol_ki=(0, 0, 1), naik=2, kepala_rot=(0, 3, 0)), ((45.72, .45, dict(ka=(.42, -.12, 1.56), siku_ka=(1, .1, -.5), alis=-.6, naik=5, kelopak=1, kepala_rot=(-6, 5, 0)), 'pegas'),), ((44, 'senyum'), (45.1, 'tawa'), (45.75, 'teriak'), (46.4, 'tawa')), (), (44.95, 46.45), 1, ubah=lambda k: (lihat(D, k, (.8, -1.1, 2.5), .6), tangan_di(D, k, T_(-1)), k.__setitem__('angkat', .10*bukit(t, 45.86, .34)))); k = D.akhir
        def uB(k): lihat(B, k, (-.8, -1.1, 2.4), .6*(1-.5*halus(t, 45.6, .3))); tangan_di(B, k, T_(1)); tambah(k, kepala_rot=(1.5*g*S2(t-a, 2.1, .9), 0, 0))
        k = lakon(B, t, dict(J0, bentuk_ki='buka', siku_ki=(-.5, .3, -1), jempol_ki=(0, 0, 1), naik=1, ka=(.30, -.26, .92), siku_ka=(1, .2, 0), jempol_ka=(0, 0, 1)), ((45.62, .45, dict(ka=(.40, -.30, 1.24), siku_ka=(1, .1, -.6), naik=3), 'pegas'),), ((44, 'senyum'), (45.6, 'tawa')), (), (45.35, 46.3), 3, ubah=uB)
        h = k['ka']; F.parent = B.badan; F.location = (h[0]+.02, h[1]-.09, h[2]+.02); F.scale = (max(.001, b),)*3; F.rotation_euler = (0, math.radians(4+3*S2(t, 1.1)), 0)
    return pose

# ---------------------------------------------------------------- 13: pak, lima SPK!
def pegang(F, T, k, sisi='ka', putar=0, besar=1):
    h = k[sisi]; F.parent = T.badan; F.location = (h[0], h[1]-.075, h[2]+.03); F.rotation_euler = (math.radians(4), math.radians(putar), 0); F.scale = (besar,)*3
def a13():
    ruang_rapat(layar_judul); H, D, A, I = Hendra((1.16, -.60, 0), -26, K), Tokoh('dio', (-3.4, -.9, 0), 82, K), Aron((-.42, 2.0, 0), 0, K), Ilham((.55, 2.1, 0), -10, K); F = lima_spk(.66, 15); gerak(H, D, A, I, F); kamera(f=3); w = lambda: (D.G.location.x, -.95, 2.45); hw = (1.16, -.7, 2.6)
    def pose(t):
        u = seg(t, 46.58, 1.30); u = u if u < .6 else .6+.4*(1-(1-(u-.6)/.4)**1.5)*.78+.4*.22*io((u-.6)/.4); X = 2.42; letak(D, -3.35+X*u, -.90, lerp(82, 24, halus(t, 47.60, .5))); jr = 1-halus(t, 47.62, .28); a_ = S(2*pi*(X*u/K/.88))
        def uD(k):
            jalan(D, k, X*u, jr, .22, 1.6, 0, .02, 12); k['ka'] = tuple(lerp(p, q, jr) for p, q in zip(k['ka'], (.28, -.12-.22*a_, .98-.08*a_))); lihat(D, k, hw, .85*halus(t, 47.7, .3)*(1-0)); e = seg(t, 48.5, .15)*(1-seg(t, 49.6, .25)); tambah(k, ki=(0, 0, .035*e*S2(t, 2.8))); k['angkat'] = .10*bukit(t, 48.46, .32)
            if t < 47.62: tambah(k, pinggul=(0, 0, .02*abs(a_)*jr))
        k = lakon(D, t, CM(dict(D0, naik=3, alis=-.4, kelopak=1, ka=(.40, -.26, 1.22), siku_ka=(1, .1, -.6), jempol_ka=(0, 0, 1))), ((47.90, .40, CM(dict(ka=(.44, -.24, 1.26))), 'io'), (48.38, .45, CM(dict(ka=(.47, -.22, 1.46), condong=(-4, 0, 0), naik=4)), 'pegas'), (49.80, .6, CM(dict(ka=(.34, -.32, .98), siku_ka=(1, .2, -.5), alis=-.9, naik=2, condong=(-6, 0, 0), pinggul=(0, .03, -.03), keringat=1)), 'pegas')), ((46, 'tawa'), (49.3, 'tawa'), (49.75, 'nganga'), (50.7, 'sedih')), ucap(47.9, 49.3), (47.5, 49.55, 50.6), 1, ubah=uD); pegang(F, D, k, 'ki', -6+16*halus(t, 49.8, .5))
        def uH(k): lihat(H, k, w(), 1); tunjuk(H, k, w(), 'ki', halus(t, 49.52, .34), .50+.012*S2(t, 2.6)*seg(t, 49.9, .2))
        lakon(H, t, dict(H0, alis=.3), ((47.85, .45, dict(naik=2, condong=(-3, 0, 0), kelopak=1), 'pegas'), (49.42, .45, dict(condong=(9, 0, 0), alis=.65, naik=0, urat=1), 'pegas'), (50.5, .4, dict(condong=(13, 0, 0)), 'pegas')), ((46, 'marah'), (47.9, 'kaget'), (49.3, 'marah')), ucap(49.5, 50.8), (47.3, 49.2, 50.9), 0, ubah=uH, angguk=1.3)
        for T, p in ((A, 2.3), (I, 4.6)): lakon(T, t, D0, ((48.7+.05*p, .4, dict(naik=3, kelopak=1, alis=-.3), 'io'),), ((46, 'datar'), (48.7, 'kaget'), (50.4, 'sedih')), (), (47.2+.1*p, 49.4), p, ubah=lambda k: (lihat(T, k, hw, .8*(1-halus(t, 46.95+.03*p, .4))+.9*halus(t, 49.6+.03*p, .4)*0), lihat(T, k, w(), halus(t, 46.95+.03*p, .4)*(1-halus(t, 49.6+.03*p, .4))), lihat(T, k, hw, halus(t, 49.6+.03*p, .4))))
    return pose

# ---------------------------------------------------------------- 14: kepala cabang masuk
def a14():
    Dp, _ = ruang_rapat(layar_judul, pintu=1); C, D, H = Kacab((1.05, 5.4, 0), 0, K), Tokoh('dio', (-1.16, -.80, 0), 46, K), Hendra((1.55, -.10, 0), -40, K); F = lima_spk(.66, 15); gerak(C, D, H, F, Dp); kamera(f=3.2, fok=(0, 0, 2.3)); w = lambda: (C.G.location.x, C.G.location.y-.1, 2.6)
    def pose(t):
        Dp.rotation_euler[2] = math.radians(82*lembut((t-50.98)/.5)); u = jalan_x((t-51.25)/1.85); L = Vector((-1.0, -5.05)); n = L.length; letak(C, 1.08+L.x*u, 5.4+L.y*u, lerp(-10, 2, halus(t, 52.7, .4))); jl = halus(t, 51.2, .2)*(1-halus(t, 52.86, .28))
        def uC(k): jalan(C, k, n*u, jl, .21, 1, .24, .03, 4, 1-halus(t, 52.55, .35)); e = seg(t, 53.0, .2)*(1-seg(t, 53.75, .2)); tambah(k, ki=(0, 0, .04*e*S2(t, 2.2)), ka=(0, 0, .04*e*S2(t, 2.2))); q = halus(t, 53.9, .35); lihat(C, k, (1.5, -.2, 2.6), .5*q*(1-halus(t, 54.35, .3))); lihat(C, k, (-1.1, -.8, 2.4), .5*halus(t, 54.35, .3))
        lakon(C, t, dict(C0, naik=1, alis=-.3), ((52.62, .5, dict(ki=(-.50, -.20, 1.40), ka=(.50, -.20, 1.40), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, .2), jempol_ka=(-1, 0, .2), naik=4, kelopak=1, condong=(-3, 0, 0)), 'pegas'), (53.82, .45, dict(BAHU, condong=(3, 0, 0), naik=2), 'pegas')), ((50, 'senyum'), (52.6, 'tawa'), (53.8, 'senyum'), (54.75, 'senyum')), ucap(52.8, 54.8), (52.2, 53.75), 2, ubah=uC)
        k = lakon(D, t, CM(dict(D0, ka=(.34, -.32, .98), siku_ka=(1, .2, -.5), jempol_ka=(0, 0, 1), kelopak=.9)), ((52.8, .45, dict(naik=3, alis=-.3, kelopak=1), 'pegas'), (54.0, .5, CM(dict(ka=(.50, -.24, 1.12), siku_ka=(1, .1, -.6), naik=4)), 'pegas')), ((50, 'sedih'), (52.7, 'senyum'), (53.95, 'tawa')), (), (51.6, 53.6), 1, ubah=lambda k: (lihat(D, k, w(), halus(t, 51.1, .4), 80), k.__setitem__('angkat', .07*bukit(t, 54.10, .3)))); pegang(F, D, k, 'ki', 8-14*halus(t, 54.0, .5))
        lakon(H, t, dict(H0, alis=.3), ((52.9, .5, dict(ki=(-.16, -.36, .98), ka=(.12, -.38, .96), siku_ki=(-1, .3, -.4), siku_ka=(1, .3, -.4), alis=-1.2, naik=2), 'io'), (54.2, .45, dict(condong=(-5, 0, 0), naik=3), 'pegas')), ((50, 'marah'), (51.5, 'kaget'), (52.9, 'senyum'), (54.2, 'nyengir')), (), (51.9, 53.9), 0, ubah=lambda k: lihat(H, k, w(), halus(t, 51.15, .4), 85))
    return pose

# ---------------------------------------------------------------- 15: berkat meeting, Pak!
def a15():
    ruang_rapat(layar_judul); H, C, D = Hendra((1.1, .6, 0), -10, K), Kacab((1.60, .15, 0), -34, K), Tokoh('dio', (-1.42, .20, 0), 26, K); F = lima_spk(.66, 15); gerak(H, C, D, F); kamera(f=2.6, fok=(0, -.9, 2.5)); w = lambda: (H.G.location.x, H.G.location.y-.1, 2.6)
    def pose(t):
        u = jalan_x((t-55.02)/1.45); P0, P1 = Vector((-.10, 1.35)), Vector((.16, -1.05)); d = P1-P0; letak(H, P0.x+d.x*u, P0.y+d.y*u, lerp(6, 14, halus(t, 56.4, .4))); jl = halus(t, 55.0, .2)*(1-halus(t, 56.26, .26))
        def uH(k): jalan(H, k, d.length*u, jl, .18, 1.1, .20, .03, -2); lihat(H, k, (1.60, -.1, 2.6), .75*halus(t, 56.55, .35), 60); tambah(k, ka=(0, -.03*bukit(t, 57.52, .2)-.03*bukit(t, 57.9, .2), 0))
        lakon(H, t, dict(H0, alis=-1, naik=2, kepala_rot=(-6, 0, 0), condong=(-4, 0, 0)), ((56.38, .5, dict(ka=(.03, -.40, .99), siku_ka=(1, .1, -.4), bentuk_ka='buka', jempol_ka=(0, 0, 1), condong=(-7, 0, 0), kepala_rot=(-7, 4, 0), alis=-2.2, naik=3), 'pegas'), (57.50, .45, dict(condong=(-10, 0, 0), kepala_rot=(-9, 5, 0), naik=5, ki=(-.42, -.24, 1.16), siku_ki=(-1, .2, -.6), bentuk_ki='jempol', jempol_ki=(0, 0, 1)), 'pegas')), ((54, 'senyum'), (56.3, 'nyengir'), (58.0, 'nyengir')), ucap(56.9, 58.25), (55.5, 56.85, 58.4), 0, ubah=uH)
        lakon(C, t, dict(C0, naik=1), ((56.95, .5, dict(BENTUR, naik=2), 'io'), (57.95, .5, dict(naik=4, kelopak=1), 'pegas')), ((54, 'senyum'), (57.6, 'tawa')), (), (55.9, 57.45), 2, ubah=lambda k: (lihat(C, k, w(), .9, 70), tambah(k, kepala_rot=(6*bukit(t, 57.95, .35)+5*bukit(t, 58.35, .35), 0, 0))))
        k = lakon(D, t, CM(dict(D0, ka=(.50, -.24, 1.12), siku_ka=(1, .1, -.6), jempol_ka=(0, 0, 1), naik=3, kelopak=1)), ((55.6, .5, CM(dict(naik=2, alis=-.4, ka=(.38, -.30, 1.10))), 'io'), (57.52, .50, CM(dict(ka=(.30, -.16, .74), siku_ka=(1, .25, .1), alis=-1, naik=4, condong=(4, 0, 0), kepala_rot=(3, 0, 0), kelopak=1.05, pinggul=(0, 0, -.03))), 'pegas')), ((54, 'tawa'), (55.7, 'kaget'), (57.5, 'nganga')), (), (55.3, 56.9), 1, ubah=lambda k: (lihat(D, k, w(), 1-halus(t, 57.95, .4), 75), lihat(D, k, (-.9, -9, 2.6), halus(t, 57.95, .4)))); pegang(F, D, k, 'ki', -6-46*lembut((t-57.55)/.5))
    return pose

# ---------------------------------------------------------------- 16: meeting dua kali sehari
def a16():
    ruang_rapat(layar_judul); C, H, D, A, I = Kacab((.02, -.95, 0), 0, K), Hendra((1.62, -.10, 0), -32, K), Tokoh('dio', (-1.50, -.25, 0), 30, K), Aron((-.80, 2.1, 0), 10, K), Ilham((.86, 2.2, 0), -10, K); dua_jari(C, 1); F = lima_spk(.66, 15); gerak(C, H, D, A, I, F); kamera(f=3); w = (.02, -1.05, 2.6)
    def pose(t):
        def uC(k): lihat(C, k, (1.4, -.3, 2.6), .6*halus(t, 58.3, .2)*(1-halus(t, 59.35, .35))); e = seg(t, 60.75, .2)*(1-seg(t, 61.6, .2)); tambah(k, ka=(.03*e*S2(t, 2.0), 0, .02*e*S2(t, 4.0)))
        lakon(C, t, dict(C0, naik=2), ((58.36, .45, dict(ka=(.36, -.34, 1.18), siku_ka=(1, .1, -.7), bentuk_ka='jempol', jempol_ka=(0, 0, 1), naik=3), 'pegas'), (59.42, .4, dict(ka=(.32, -.34, .98), bentuk_ka='kepal', ki=(-.36, -.30, .98), siku_ki=(-1, .2, -.4), bentuk_ki='buka', jempol_ki=(0, 0, 1)), 'io'), (60.52, .42, dict(ka=(.40, -.26, 1.44), siku_ka=(1, 0, -.6), bentuk_ka='dua', jempol_ka=(-1, 0, 0), naik=5, kelopak=1, condong=(3, 0, 0)), 'pegas')), ((58, 'tawa'), (59.3, 'senyum'), (61.75, 'nyengir')), ucap(58.2, 61.8), (59.3, 60.45, 61.85), 2, ubah=uC)
        def uH(k): g = seg(t, 58.75, .2)*(1-seg(t, 60.2, .3))+seg(t, 60.95, .2); d = .05*g*S2(t, 3.2); tambah(k, ki=(d, 0, 0), ka=(-d, 0, 0)); lihat(H, k, w, .95)
        lakon(H, t, dict(H0, alis=-1.6, naik=2), ((58.45, .4, dict(ki=(-.09, -.42, 1.02), ka=(.09, -.42, 1.02), siku_ki=(-1, .2, -.3), siku_ka=(1, .2, -.3), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)), 'pegas'),), ((58, 'nyengir'),), (), (59.1, 60.8), 0, ubah=uH)
        k = lakon(D, t, CM(dict(D0, ka=(.30, -.16, .74), alis=-.8, naik=3, kelopak=1)), ((60.62, .4, dict(naik=5, alis=-1, condong=(-6, 0, 0), kelopak=1.05), 'pegas'), (61.20, .65, CM({**LESU, 'ka': (.28, -.12, .70)}), 'io')), ((58, 'nganga'), (59.4, 'sedih'), (60.6, 'nganga'), (61.3, 'sedih')), (), (58.9, 60.3, 61.2), 1, ubah=lambda k: lihat(D, k, w, 1-halus(t, 61.15, .4), 80)); pegang(F, D, k, 'ki', -52)
        for T, p in ((A, 2.6), (I, 4.8)): lakon(T, t, D0, ((60.66+.03*p, .4, dict(naik=4, kelopak=1, alis=-.5), 'pegas'), (61.18+.05*p, .6, LESU, 'io')), ((58, 'senyum'), (60.65, 'nganga'), (61.35, 'sedih')), (), (59.0+.1*p, 60.4), p, ubah=lambda k: lihat(T, k, w, .8*(1-halus(t, 61.1, .4))))
    return pose

# ---------------------------------------------------------------- render
def bergerak():
    P = set(R0)
    for o in R0: P |= set(o.children_recursive)
    return [o for o in P if o.type in ('MESH', 'CURVE', 'FONT', 'SURFACE')]
def kotak(w, h):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene; X, Y = [], []
    for o in bergerak():
        if o.name.startswith('jh'): continue
        e = o.evaluated_get(dg)
        for c in e.bound_box: p = w2c(sc, sc.camera, e.matrix_world @ Vector(c)); X.append(max(-.2, min(1.2, p.x))); Y.append(max(-.2, min(1.2, p.y)))
    return max(0, int(min(X)*w)-30), max(0, int(min(Y)*h)-40), min(w, int(max(X)*w)+30), min(h, int(max(Y)*h)+26)
def tempel_(latar_, potong, x0, y0, x1, y1, w, h, p=22):
    n, m = y1-y0, x1-x0; a = lambda k, awal, akhir: np.minimum(np.clip((np.arange(k)+.5)/p, 0, 1) if awal else 1, np.clip((k-np.arange(k)-.5)/p, 0, 1) if akhir else 1)*np.ones(k)
    A = (a(n, y1 < h, y0 > 0)[:, None]*a(m, x0 > 0, x1 < w)[None])[..., None]; o = latar_.copy(); t = h-y1; o[t:t+n, x0:x1] = np.clip(potong[..., :3]*A+latar_[t:t+n, x0:x1]*(1-A)+.5, 0, 255).astype(np.uint8); return o
def siap(n): reset(); R0.clear(); return globals()[n]()
def uji(L):
    """jejak semua angka pose di setiap frame; lapor lompatan percepatan terbesar"""
    global UJI; UJI = {}; asli = {}
    import numpy as np
    for C in {Tokoh, *Tokoh.__subclasses__(), juragan.Spv, *juragan.Spv.__subclasses__(), figuran.Figur, *figuran.Figur.__subclasses__()}:
        if 'pose' in C.__dict__: C.pose = lambda s, **k: UJI['x'].append((type(s).__name__, dict(k, _x=tuple(s.G.location)+(s.G.rotation_euler[2]*6,), _kel=dio.KELOPAK[0])))
    for n in L:
        p = siap(n); D = {}
        for f in range(MULAI[n], AKHIR[n]):
            UJI['x'] = []; p(f/FPS)
            for i, (T, k) in enumerate(UJI['x']):
                for q, v in k.items():
                    if q in ('_kel', 'kelopak') or q.startswith('jempol'): continue
                    v = v if isinstance(v, tuple) else (v,)
                    for j, x in enumerate(v):
                        if isinstance(x, (int, float)): D.setdefault((i, T, q, j), []).append(float(x))
        H = []
        for (i, T, q, j), v in D.items():
            if q in ('urat', 'keringat'): continue
            v = np.array(v); sk = {'condong': 30, 'kepala_rot': 40, 'lirik': 8, 'alis': 4, 'naik': 12, 'arah': 60}.get(q.split('_k')[0] if not q.startswith('kepala') else q, 1); a = np.abs(np.diff(v, 2))/sk
            if len(a): m = int(a.argmax()); H.append((round(float(a[m]), 3), T, q, j, MULAI[n]+m+1, round((MULAI[n]+m+1)/FPS, 2), round(float(np.abs(np.diff(v)).max()/sk), 3)))
        print(n, *sorted(H, reverse=True)[:7], sep='\n   ', flush=True)
def main():
    global np; import numpy as np, cv2
    if sys.argv[1] == 'uji': return uji(NAMA if sys.argv[2] == 'semua' else sys.argv[2].split(','))
    A = sys.argv[1:]; sk = float(A[2]) if len(A) > 2 else .6667; spp = int(A[3]) if len(A) > 3 else 6; bag, jml = map(int, (A[4] if len(A) > 4 else '0/1').split('/')); lg = int(A[5]) if len(A) > 5 else 1; satu = len(A) > 6; w, h = round(1080*sk), round(1920*sk)
    for n in (NAMA if A[1] == 'semua' else A[1].split(',')):
        e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True); L = list(range(MULAI[n], AKHIR[n], lg)); L = L[len(L)*bag//jml:len(L)*(bag+1)//jml]; L = [f for f in L if not os.path.exists(f'{e}/{f:04d}.jpg')]
        if not L: continue
        t = time.time(); pose = siap(n); sc = bpy.context.scene; R = sc.render; R.use_persistent_data = True; R.threads_mode = 'FIXED'; R.threads = 1 if jml >= 4 or satu else 4; c = sc.cycles; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transmission_bounces = 3; c.use_light_tree = False; c.light_sampling_threshold = .05; c.denoising_prefilter = 'FAST'; c.caustics_reflective = c.caustics_refractive = False; c.adaptive_threshold = .05; c.seed = 1; c.denoising_quality = 'BALANCED'; tmp = f'{e}/tmp{bag}.png'; lp = f'{e}/latar.png'; la = None
        for f in L:
            t0 = time.time(); pose(f/FPS); t1 = time.time()
            if la is None:
                while not os.path.exists(lp):
                    try: fd = os.open(lp+'.kunci', os.O_CREAT | os.O_EXCL)
                    except FileExistsError: time.sleep(1); continue
                    B = bergerak(); [setattr(o, 'hide_render', True) for o in B]; R.use_border = False; render(tmp, w, h, 24 if sk > .5 else 6); [setattr(o, 'hide_render', False) for o in B]; os.replace(tmp, lp); os.close(fd)
                la = cv2.imread(lp); R.use_border = False; render(tmp, 36, 64, 1); print(n, 'siap', round(time.time()-t), flush=True)
            t1 = time.time(); x0, y0, x1, y1 = kotak(w, h); R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = (x0+.01)/w, (x1+.01)/w, (y0+.01)/h, (y1+.01)/h
            render(tmp, w, h, spp); q = cv2.imread(tmp); assert q.shape[:2] == (y1-y0, x1-x0), (q.shape, y1-y0, x1-x0); cv2.imwrite(f'{e}/{bag}_.jpg', tempel_(la, q, x0, y0, x1, y1, w, h), [cv2.IMWRITE_JPEG_QUALITY, 98]); os.replace(f'{e}/{bag}_.jpg', f'{e}/{f:04d}.jpg'); print(n, f, 'pose', round(t1-t0, 1), 'render', round(time.time()-t1, 1), 'luas', round((x1-x0)*(y1-y0)/w/h, 2), flush=True)
if __name__ == '__main__': main()
