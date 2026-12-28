"""Animasi "Baru Satu?!": pose dihitung tiap frame, 30 fps. Kamera diam (dorongan pelan dibuat saat menyusun), jadi hanya kotak di sekitar tokoh yang digambar ulang.
python baru_satu_gerak.py <folder> <s1..s4> [skala] [sampel] [langkah] [mulai] [selesai]
<folder>/<adegan>/latar.png = gambar penuh frame 0; 0000.png ... = isi KOTAK. Bisa dilanjutkan. Susun dengan scripts/baru_satu_susun.py."""
from baru_satu import *
import spv_kambing, dio, time
from seri_sales import seg, io, out, pegas, lerp, cl
FPS = 30; LAMA = dict(s1=108, s2=108, s3=108, s4=96)
KOTAK = dict(s1=(.10, .36, .92, .90), s2=(0, .38, .72, .90), s3=(.14, .36, .86, .90), s4=(.17, .37, .86, .90))         # x0, y0 (atas), x1, y1 (bawah) dalam bagian layar
S2 = lambda t, f, p=0: S(2*pi*f*t+p)
IKUT = dict(condong=0, pinggul=0, kepala_rot=.05, siku_ki=.03, siku_ka=.06, ki=.03, ka=.06, alis=-.03, naik=-.03, lirik=-.08, kelopak=-.05)                        # anggota badan menyusul badan, mata mendahului
def lembut(x):
    """pegas yang berangkat dari diam: ada percepatan dulu, lalu sedikit lewat dan kembali"""
    if x <= 0: return 0
    x *= .82; return pegas(x-.30*(1-math.exp(-x/.30)))
def jalur(t, awal, *L):
    """rangkaian pose: L = (mulai, lama, pose, 'io'|'pegas'|'out'); nilai mengalir dari satu ke berikutnya tanpa lompatan"""
    K = dict(awal)
    for t0, d, P, cara in L:
        for k, v in P.items():
            x = (t-t0-IKUT.get(k, 0))/d; u = {'io': io(cl(x)), 'out': out(cl(x)), 'pegas': lembut(x)}[cara]
            if isinstance(v, tuple) and all(isinstance(q, (int, float)) for q in v): K[k] = tuple(lerp(a, b, u) for a, b in zip(K[k], v))
            elif isinstance(v, (int, float)) and not isinstance(v, bool) and k not in ('urat', 'keringat'): K[k] = lerp(K[k], v, u)
            elif x > .35: K[k] = v
    return K
def tambah(k, **v):
    for n, a in v.items(): k[n] = tuple(x+y for x, y in zip(k[n], a)) if isinstance(a, tuple) else k[n]+a
def hidup(k, t, p=0, g=1):
    """napas, ayunan berat badan, kepala dan tangan yang tidak pernah berhenti total"""
    tambah(k, pinggul=(.010*g*S2(t, .38, p), 0, .006*S2(t, .62, p)-.004), condong=(.9*g*S2(t, .45, p+1), 1.0*g*S2(t, .38, p), 0), kepala_rot=(1.3*g*S2(t, .53, p+2), 1.4*g*S2(t, .41, p+.6), 2.2*g*S2(t, .33, p+3)),
           ki=(0, .008*g*S2(t, .62, p+.5), .010*g*S2(t, .62, p)), ka=(0, .008*g*S2(t, .57, p+2), .010*g*S2(t, .57, p+1.4)))
def kedip(t, *T): return 1-.88*max([0]+[S(pi*seg(t, a, .20))**.8 for a in T])
LEBAR = dict(diam=(9, .5, .9, 0, 0), teriak=(14, 4, 20, -1.5, 5), a=(11.5, 3.0, 14, 1.2, 4.6), tawa=(16, 1.2, 15, 5.2, 5), i=(14.5, .8, 6, 3.6, 3.8), o=(8, 5, 12, 0, 1), senyum=(13, .5, 1.2, 4.2, 0), nyengir=(16, .8, 8, 5.6, 6), panik=(13.5, 2.2, 7, -2.6, 6.5))
def mulut(T, *L):
    """L = (bentuk, berat); campuran angka bentuk mulut, jadi berubah halus"""
    w = sum(b for _, b in L); v = [sum(LEBAR[n][i]*b for n, b in L)/w for i in range(5)]; spv_kambing.VOKAL['_'] = (*v, 1 if v[2] > 7 else 0); bicara(T, '_')
def suku(t, *L):
    """bukaan mulut 0..1 dari daftar suku kata (mulai, lama, bentuk) -> [(bentuk, berat)]"""
    q = [(b, S(pi*seg(t, a, d))**1.4) for a, d, b in L]; return q, sum(x for _, x in q)
def pasang_pose(T, k, kel=1, m=None):
    k = dict(k); dio.KELOPAK[0] = max(.12, min(1.05, kel*k.pop('kelopak', 1))); T.pose(**{**k, 'mulut': '' if m else k.get('mulut', 'senyum')}); dio.KELOPAK[0] = 1.
    if m: mulut(T, *m)
def tangan_di(T, k, titik, sisi='ki'):
    """tangan tepat di titik dunia untuk pose k (badan boleh bergerak)"""
    p = k['pinggul']; T.akar.location.z = 0; T.badan.location = (p[0], p[1], p[2]+.20); T.badan.rotation_euler = [math.radians(a) for a in k['condong']]; T.badan.scale = (1, 1, 1); bpy.context.view_layer.update()
    k[sisi] = tuple(T.badan.matrix_world.inverted() @ Vector(titik))
DASAR = dict(condong=(0, 0, 0), kepala_rot=(0, 0, 0), pinggul=(0, 0, 0), lirik=(0, 0), alis=0, naik=0, kelopak=1, siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), ki=(-.27, -.12, .68), ka=(.27, -.12, .68), **BIASA)
DH = dict(DASAR, ki=(-.30, -.13, .66), ka=(.30, -.13, .66), siku_ki=(-1, .3, .2), siku_ka=(1, .3, .2), mata='lebar', alis=.3, kaki_ki=(-.16, 0, 0), kaki_ka=(.16, 0, 0), arah_ki=(0, 0, -16), arah_ka=(0, 0, 16))
SUKU1 = [(.72, .22, 'i'), (.90, .24, 'o'), (1.20, .22, 'a'), (1.38, .24, 'a'), (1.62, .20, 'o'), (1.80, .20, 'i'), (1.98, .42, 'teriak')]
SUKU2 = [(2.02, .24, 'i'), (2.22, .26, 'a'), (2.50, .40, 'a')]
SUKU3 = [(.72, .20, 'a'), (.90, .22, 'a'), (1.12, .20, 'a'), (1.28, .24, 'i'), (1.54, .20, 'a'), (1.72, .40, 'teriak')]
SUKU4 = [(1.62, .20, 'a'), (1.80, .24, 'teriak'), (2.04, .20, 'a'), (2.22, .50, 'teriak')]

def g1():
    siapkan('marketing'); lampu3(); H = Hendra((.86, -1, 0), -30, 1.5); D = Tokoh('dio', (-.92, -1, 0), 24, 1.5); kamera((-.05, 0, 2.75), 8.9, 6, f=1)
    TJ = dict(ki=(-.50, .06, 1.60), siku_ki=(-1, .1, -.6), bentuk_ki='tunjuk', condong=(5, 0, 0), kepala_rot=(3, 0, -4), alis=.55, pinggul=(-.02, 0, 0), urat=1)
    CD = dict(ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), bentuk_ki='kepal', condong=(11, 0, 0), kepala_rot=(7, 0, -8), alis=.6, lirik=(-3, -2))
    TKT = dict(ki=(-.16, -.27, .90), ka=(.16, -.27, .90), siku_ki=(-1, .5, -.3), siku_ka=(1, .5, -.3), alis=-.9, naik=1, lirik=(3, 1.5), condong=(-5, 0, 0), kepala_rot=(-3, 0, 4), kelopak=1, keringat=2)
    def pose(t):
        k = jalur(t, dict(DH, kepala_rot=(4, 0, -10), lirik=(-2, -1), kelopak=.8), (.30, .32, dict(condong=(-5, 0, 0), kepala_rot=(-4, 0, -6), pinggul=(.02, .02, -.02), kelopak=1), 'io'), (.62, .42, TJ, 'pegas'), (2.45, .55, CD, 'io')); hidup(k, t, 0)
        q, w = suku(t, *SUKU1); g = seg(t, .8, .2)*(1-seg(t, 2.35, .2)); tambah(k, ki=(.02*g*S2(t, 3.2), 0, .045*g*S2(t, 3.2)), kepala_rot=(3.2*w, 0, 1.5*S2(t, 2.4)*w), condong=(1.6*w, 0, 0)); tambah(k, kepala_rot=(0, 0, 9*S(pi*seg(t, 1.05, .7))))
        k['jempol_ki'] = (0, -1, 0); pasang_pose(H, k, kedip(t, .18, 2.75), [('diam', max(0, 1-w)+.02)]+q if w > .04 else None or [('diam', 1)])
        k = jalur(t, dict(DASAR, mata='lebar', kelopak=.78, lirik=(1, 0), kepala_rot=(0, 0, 8)), (.70, .16, dict(pinggul=(0, 0, -.05), naik=2), 'io'), (.84, .50, dict(TKT, pinggul=(0, .02, 0)), 'pegas'), (1.42, .35, dict(lirik=(-3, 3), kepala_rot=(-6, 0, -14)), 'io'), (2.05, .32, dict(lirik=(3, 2), kepala_rot=(-2, 0, 6)), 'io'), (2.55, .5, dict(condong=(-9, 0, 0), kepala_rot=(4, 0, 2), pinggul=(0, .03, -.04), lirik=(3, 3)), 'io')); hidup(k, t, 2)
        g = seg(t, 1.0, .4); r = .008*g; tambah(k, ki=(r*S2(t, 5.1), 0, r*S2(t, 4.3)), ka=(r*S2(t, 4.7, 1), 0, r*S2(t, 5.3, 2)), kepala_rot=(0, 0, .7*g*S2(t, 5.6))); lompat = .10*S(pi*seg(t, .80, .26)); k['angkat'] = lompat; k['gepeng'] = 1-.05*S(pi*seg(t, 1.06, .22))
        k['mulut'] = 'senyum' if t < .82 else 'gelombang'; pasang_pose(D, k, kedip(t, .30, 1.80, 2.95))
    return pose

def langkah_(jarak, A=.18):
    """kaki dari jarak tempuh (satuan tokoh): telapak yang menapak diam di lantai"""
    def satu(p):
        p %= 1
        if p < .5: return -A+4*A*p, 0
        u = (p-.5)/.5; return A-2*A*io(u), .10*S(pi*u)
    p = jarak/(4*A); return satu(p), satu(p+.5), p
def g2():
    siapkan('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (-.4, -1, 2)); D = Tokoh('dio', (-.35, -1.4, 0), 10, 1.5); kamera((0, 0, 2.75), 9.0, 6, fok=(-.35, -1.8, 2.3), f=1); X0, X1 = -3.25, -.35
    def pose(t):
        u = seg(t, .10, 1.45); e = u if u < .6 else .6+.4*(1-(1-(u-.6)/.4)**1.5)*.78+.4*.22*io((u-.6)/.4); x = lerp(X0, X1, e); D.G.location.x = x; putar = io(seg(t, 1.18, .42)); D.G.rotation_euler[2] = math.radians(lerp(76, 10, putar)); jln = 1-putar
        (ly, lz), (ry, rz), p = langkah_((x-X0)/1.5); y = lambda a: a*jln
        k = jalur(t, dict(DASAR, mata='buka', naik=1, alis=-.1), (1.40, .34, dict(ka=(.345, -.20, 1.74), siku_ka=(1, .1, .1), bentuk_ka='buka', kepala_rot=(4, 8, -8), condong=(0, 4, 0), lirik=(2, 2)), 'io'), (2.02, .45, dict(ka=(.46, -.30, 1.34), siku_ka=(.9, .1, -.9), bentuk_ka='jempol', kepala_rot=(-2, 6, -4), condong=(-3, 3, 0), lirik=(0, 0), naik=3, alis=-.3), 'pegas'))
        a = S(2*pi*p)*jln; hidup(k, t, 1, .4+.6*putar); tambah(k, pinggul=(0, 0, jln*(-.035+.022*abs(Co(2*pi*p)))), condong=(5*jln, 0, 7*a), kepala_rot=(-2*jln, 0, -6*a))
        k['ki'] = tuple(lerp(b, c, jln) for b, c in zip(k['ki'], (-.30, .26*S(2*pi*p+pi/2), .72))); s_ = 1-seg(t, 1.36, .15)
        k['ka'] = tuple(lerp(b, c, jln*s_) for b, c in zip(k['ka'], (.30, -.26*S(2*pi*p+pi/2), .72))); k['siku_ki'] = tuple(lerp(b, c, jln) for b, c in zip(k['siku_ki'], (-.4, 1, 0))); k['siku_ka'] = tuple(lerp(b, c, jln*s_) for b, c in zip(k['siku_ka'], (.4, 1, 0)))
        L, R = k['kaki_ki'], k['kaki_ka']; k['kaki_ki'] = (lerp(-.14, -.10, jln), y(ly), lz*jln+.05*S(pi*seg(t, 1.30, .20))); k['kaki_ka'] = (lerp(.15, .10, jln), y(ry), rz*jln+.05*S(pi*seg(t, 1.46, .20))); k['arah_ki'] = (0, 0, -12*putar); k['arah_ka'] = (0, 0, 14*putar)
        g = seg(t, 1.66, .12)*(1-seg(t, 1.98, .12)); tambah(k, ka=(-.02*g*S2(t, 2.6), .10*g*S2(t, 2.6), .05*g*S2(t, 2.6, 1)), kepala_rot=(0, 2*g*S2(t, 2.6), 0)); tambah(k, ka=(0, 0, .03*S(pi*seg(t, 2.65, .25)))); k['jempol_ka'] = (-.2, -1, .3) if k.get('bentuk_ka') == 'buka' else (0, 0, 1); k['gepeng'] = 1-.03*S(pi*seg(t, 2.0, .2))
        q, w = suku(t, *SUKU2); pasang_pose(D, k, kedip(t, .75, 1.62, 3.1), [('senyum', max(0, 1-w)*(1-seg(t, 2.8, .2))+.02), ('tawa', .9*seg(t, 2.8, .2))]+q)
    return pose

def g3():
    siapkan('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); D = Tokoh('dio', (-.70, -1.2, 0), 32, 1.5); B = Juragan((.70, -1.2, 0), -32, 1.5); kamera((0, 0, 2.75), 9.0, 6, f=1)
    def pose(t):
        r = io(seg(t, .15, .40)); g = seg(t, .50, .2)*(1-.55*seg(t, 1.6, .8)); M = Vector((0, -1.62, 1.50+.075*g*S2(t-.5, 2.1))); T_ = lambda sg: Vector((sg*.42, -1.55, 1.18)).lerp(M+Vector((-sg*.035, 0, 0)), r)
        k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(0, 3, 4), jempol_ki=(0, 0, 1), bentuk_ki='buka', siku_ki=(-.5, .3, -1), naik=1), (1.45, .16, dict(pinggul=(0, 0, -.05), ka=(.32, -.10, .80)), 'io'), (1.62, .45, dict(ka=(.42, -.12, 1.62), siku_ka=(1, .1, -.5), alis=-.6, naik=4, kepala_rot=(-6, 5, 6), pinggul=(0, 0, 0)), 'pegas'))
        hidup(k, t, 1); e = seg(t, 1.8, .2); tambah(k, ka=(0, 0, .07*e*S2(t-1.8, 2.1)), pinggul=(0, 0, -.022*e*(1+S2(t-1.8, 2.1, 1.5))), kepala_rot=(2*g*S2(t-.5, 2.1, .6), 0, 0)); tangan_di(D, k, T_(-1)); pasang_pose(D, k, kedip(t, 1.15, 2.9), [('senyum', 1-seg(t, 1.5, .15)+.01), ('tawa', seg(t, 1.5, .15))])
        q, w = suku(t, *SUKU3); s_ = seg(t, 2.15, .2)
        k = jalur(t, dict(DH, mata='buka', alis=-.35, naik=1, kepala_rot=(0, -3, -4), bentuk_ki='buka', jempol_ki=(0, 0, 1), siku_ki=(-.5, .3, -1)), (1.50, .3, dict(naik=3, kepala_rot=(-4, -4, -2)), 'io'), (2.2, .5, dict(kepala_rot=(3, -5, -6), naik=1), 'io')); hidup(k, t, 3.4)
        tambah(k, kepala_rot=(3*w+1.5*g*S2(t-.5, 2.1, .9), 0, 0), condong=(1.5*w, 0, 0), pinggul=(0, 0, -.012*(1+S2(t, 2.1))*s_)); tangan_di(B, k, T_(1)); pasang_pose(B, k, kedip(t, .55, 2.35), [('senyum', max(0, 1-w)*(1-s_)+.02), ('tawa', .9*s_)]+q)
    return pose

def g4():
    siapkan('marketing'); lampu3(); H = Hendra((.62, -.35, 0), -16, 1.5); D = Tokoh('dio', (-.62, -1.5, 0), 10, 1.5); kamera((-.05, 0, 2.75), 8.9, 6, fok=(0, -1.0, 2.4), f=1); P = spk(D.badan, (0, -.43, .92), (-6, 0, 0), .80, False, ('1 AYLA', 'MERAH'))
    def pose(t):
        k = jalur(t, dict(DH, kelopak=.85, lirik=(-2, 0), kepala_rot=(0, 0, 4)), (.50, .55, dict(condong=(9, -3, 0), kepala_rot=(8, 0, -8), lirik=(-3, -3), kelopak=.62), 'io'), (1.22, .32, dict(condong=(-4, 0, 0), kepala_rot=(-6, 0, -4), pinggul=(0, .02, -.02), kelopak=1, lirik=(-3, -1)), 'io'), (1.56, .45, dict(condong=(12, 0, 0), kepala_rot=(6, 0, -10), pinggul=(0, 0, 0), alis=.6, lirik=(-3, -1.5), urat=1), 'pegas')); hidup(k, t, 0)
        q, w = suku(t, *SUKU4); tambah(k, kepala_rot=(3*w, 0, 1.5*S2(t, 2.6)*w), condong=(1.5*w, 0, 0)); pasang_pose(H, k, kedip(t, .30, 1.12, 2.95), [('diam', max(0, 1-w)+.02)]+q)
        z = 1.02; k = jalur(t, dict(DASAR, ki=(-.22, -.42, z), ka=(.22, -.42, z), siku_ki=(-1, .3, -.4), siku_ka=(1, .3, -.4), mata='lebar', kelopak=.78, naik=2, alis=-.3, kepala_rot=(-3, 3, 0)), (.35, .40, dict(ki=(-.22, -.42, z+.10), ka=(.22, -.42, z+.10), kepala_rot=(-6, 5, 4), condong=(-4, 0, 0)), 'pegas'), (1.00, .35, dict(lirik=(3, 1), kepala_rot=(0, 2, 10), condong=(0, 0, 0)), 'io'),
              (1.62, .14, dict(pinggul=(0, 0, -.04)), 'io'), (1.72, .5, dict(ki=(-.22, -.40, z-.03), ka=(.22, -.40, z-.03), condong=(4, -5, 0), kepala_rot=(5, -5, 6), lirik=(4, 2), alis=-.9, naik=1, kelopak=1, pinggul=(-.03, 0, -.03), keringat=2), 'pegas')); hidup(k, t, 2, .8)
        g = seg(t, 1.8, .3); r = .007*g; h = .5*(k['ki'][2]+k['ka'][2]); k['ki'] = (-.22, k['ki'][1], h+r*S2(t, 5.2)); k['ka'] = (.22, k['ka'][1], h+r*S2(t, 5.2, 2.4)); y = .5*(k['ki'][1]+k['ka'][1]); P.location = (0, y-.012, h-.10); P.rotation_euler = (math.radians(-6), math.radians(1.8*g*S2(t, 5.2)), 0)
        k['angkat'] = .07*S(pi*seg(t, 1.74, .24)); s_ = 1-seg(t, 1.0, .25); pasang_pose(D, k, kedip(t, .22, 1.35, 2.70), [('tawa', s_+.001), ('senyum', 1-s_)] if t < 1.66 else None) if t < 1.66 else pasang_pose(D, dict(k, mulut='gelombang'), kedip(t, 2.70))
    return pose

if __name__ == '__main__':
    A = sys.argv[1:]; n = A[1]; sk = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 12; lk = int(A[4]) if len(A) > 4 else 1; a = int(A[5]) if len(A) > 5 else 0; b = int(A[6]) if len(A) > 6 else LAMA[n]; e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True)
    t0 = time.time(); pose = globals()['g'+n[1]](); s = bpy.context.scene; s.render.use_persistent_data = True; c = s.cycles; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = False; c.adaptive_threshold = .06; c.denoising_quality = 'BALANCED'; c.seed = 1; W, Hh = round(1080*sk), round(1920*sk); print('siap', time.time()-t0, flush=True)
    if not os.path.exists(e+'/latar.png') and a == 0: pose(0); render(e+'/latar.tmp.png', W, Hh, spp*2); os.replace(e+'/latar.tmp.png', e+'/latar.png')
    x0, y0, x1, y1 = KOTAK[n]; r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1-y1, 1-y0
    for f in range(a, b, lk):
        fn = f'{e}/{f:04d}.png'
        if os.path.exists(fn): continue
        t1 = time.time(); pose(f/FPS); t2 = time.time(); render(fn+'.tmp.png', W, Hh, spp); os.replace(fn+'.tmp.png', fn); print(f, round(t2-t1, 2), round(time.time()-t2, 2), flush=True)
