"""Video perpisahan, adegan Makassar (30 fps, nomor frame video 0..1799).
  python pisah_makassar.py <folder> <awal> <akhir> [skala] [sampel]      # f0001.png dst; file yang sudah ada dilewati
f 1380-1499  tiba      senja keemasan, Pak Wisnu turun dari helikopter, memandang dealer, lalu menoleh tersenyum. 1080x1920.
f 1500-1709  berdiri   setengah layar bawah: Pak Wisnu berwibawa di depan dealer. 1080x960.
bingkai(f) menyiapkan satu frame (adegan dibangun sekali lalu dipakai ulang); ukuran(f) = lebar, tinggi asli.
Ruang tulisan: adegan tiba = langit di sepertiga atas; adegan berdiri = kiri dan kanan atas."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pisah_gerak as PG
import dealer_makassar as DM; from dealer_makassar import *; import lib, tokoh, numpy as np
from helikopter import Helikopter
from wisnu import Wisnu
A0, A1, B0, B1 = 1380, 1499, 1500, 1709; FPS = 30
halus = lambda u: (lambda u: u*u*u*(u*(6*u-15)+10))(max(0, min(1, u))); seg = lambda t, a, d: halus((t-a)/d); campur = lambda a, b, u: a+(b-a)*u
HELI = (-3.9, -7.97); ARAH = -28; ADEGAN = {}
def ukuran(f): return (1080, 1920) if f <= A1 else (1080, 960)
def kedip(t, fase=0): return (t+fase) % 2.9 < .11

def lampu_wajah(ke, dari, e=420, col='#FFC58C', uk=3): o = lampu_area(dari, uk, e, col, ke); o.visible_glossy = False; o.visible_camera = False; return o

def siap_pilot(H):
    """Dio di kursi pilot: tangan di kemudi, headset hitam. Badannya dibuat sekali; sesudah itu hanya kepalanya yang digerakkan"""
    P = tokoh.Tokoh('dio', (0, 0, 0), 0, 1.5); H.duduk(P, 'pilot', mulut='senyum', mata='buka', ki=(-.12, -.40, .86), ka=(.14, -.40, .84), bentuk_ki='kepal', bentuk_ka='kepal'); bpy.context.view_layer.update(); inv = P.kpl.matrix_world.inverted(); V = []
    for o in P.kpl.children_recursive:
        if o.type == 'MESH' and len(o.data.vertices): V.append(np.array([(inv @ o.matrix_world @ v.co)[:] for v in o.data.vertices]))
    V = np.concatenate(V); tgh = V[np.abs(V[:, 1]) < .10]; w = float(tgh[np.abs(tgh[:, 2]) < .12][:, 0].max()); h = float(tgh[np.abs(tgh[:, 0]) < .08][:, 2].max()); hit, abu = mat('#17191E', .4), mat('#8A9099', .3, .7)
    tokoh.selang([Vector(((w+.02)*Co(a), .02, max(0, S(a))*(h+.02))) for a in np.linspace(0, pi, 33)], [.024]*33, hit, P.kpl)
    for sg in (-1, 1): lib.ball(.105, (sg*(w+.015), .02, -.01), hit, P.kpl, 4, (.50, 1, 1.15)); lib.ball(.06, (sg*(w+.055), .02, -.01), abu, P.kpl, 3, (.35, 1, 1.1))
    y0 = float(V[(np.abs(V[:, 0]) < .1) & (np.abs(V[:, 2]+.18) < .06)][:, 1].min()); tokoh.selang([Vector((-(w+.03), -.03, -.06)), Vector((-w*.92, y0*.62, -.20)), Vector((-w*.52, y0*1.02, -.25))], [.010]*3, hit, P.kpl); lib.ball(.026, (-w*.50, y0*1.03, -.25), hit, P.kpl, 3)
    return P
def turun_(T, u, A, dz, maju, arah, tunduk, **wj):
    """PG.turun, tetapi mendarat persis pada tapak awal PG.jalan supaya telapak tidak bergeser saat berganti gerak"""
    A = Vector(A); sk = T.G.scale[0]; f, x = PG.hadap(arah); B = A+f*maju-Vector((0, 0, dz)); M = A+f*maju*.5-Vector((0, 0, dz*.7)); tp = lambda P, g, lb, s: (P+x*sk*lb*(1 if g else -1), arah+(s if g else -s)); lb = .15*PG.lebar_(T)
    k = PG.tegak(T); g = S(pi*u); q = tunduk*(1-PG.hal(u)); k['condong'] = tuple(Vector(k['condong'])+Vector((3*g+q, 0, 0))); PG.kaki_(k, PG.melangkah(T, [tp(A, 0, .125, 9), tp(A, 1, .125, 9), tp(B, 0, lb, 14), tp(B, 1, lb, 14)], [(A, arah), (M, arah), (B, arah)], 2*PG.laju(u, .3), .045), .30); return PG.akhir_(T, k, u*1.6, wj)
def bangun_tiba():
    """0-0,8 kaki turun ke tanah; 0,8-2,8 dua langkah serong ke kamera; 1,3-2,7 memandang dealer; lalu menoleh ke kamera dan tersenyum"""
    muka('emas', heli=True, kabel=False, panah=False, nama=False); H = Helikopter(pilot=False); H.letak((*HELI, 0), ARAH); PL = siap_pilot(H); r0 = PL.kpl.rotation_euler.copy(); H.pintu(1, 'kanan'); W = Wisnu((0, 0, 0), ARAH, 1.5)
    P0 = H.titik('pijakan', 'kanan'); P0.z = .52; a = rad(ARAH); d = Vector((S(a), -Co(a), 0)); P1 = P0+d*.62; P1.z = 0; P2 = P1+d*1.2; L = PG.lama_jalan(P1, P2)
    K = kamera((-6, -18, 3.2), (-6, 0, 3.2), 30, .037); lampu_wajah((-6.2, -10, 2.6), (-10, -18, 6), 480)
    def g(t):
        H.baling(0, .5, sudut=66-22*(1-t/4.2)**2); H.lampu(t); PL.kpl.rotation_euler = (r0.x, r0.y, r0.z+rad(-34-16*seg(t, .2, 1.4)+2*S(.9*t))); lihat = seg(t, 1.2, .7)*(1-seg(t, 2.35, .75)); kam = seg(t, 2.35, .75)
        k = dict(mulut='senyum', naik=.8+.5*kam, kepala_rot=(-3-6*lihat, 0, -22*lihat+24*kam+1.5*S(1.3*t)*kam))
        if t < .8: turun_(W, (t+.8)/1.6, P0, .52, .62, ARAH, 12, **k)
        elif t < .8+L: PG.jalan(W, tuple(P1), tuple(P2), (t-.8)/L, **k)
        else: W.G.location = P2; W.G.rotation_euler = (0, 0, a); PG.idle(W, t-.8-L, **k)
        K.location = (-5.65, campur(-18.2, -17.65, seg(t, 0, 4)), 3.2)
    return g
def bangun_berdiri():
    muka('emas', heli=True, kabel=False, panah=False, nama=False); W = Wisnu((0, -4.0, 0), -4, 1.5); K = kamera((0, -9.2, 2.6), (0, 0, 2.6), 30, -.005); lampu_wajah((0, -4, 2.6), (-4.6, -9.6, 4.4), 420, '#FFB673')
    def g(t):
        n = S(2*pi*t/3.6); W.pose(**dict(POSE_JAM, mulut='senyum' if t > .6 else 'tenang', mata='sipit' if kedip(t, .9) else 'buka', naik=.5+.2*n, gepeng=1+.004*n, kepala_rot=(-3+.8*n, 0, 7*S(.55*t)))); e = seg(t, 0, 7); K.location = (campur(-.08, .08, e), campur(-9.25, -8.85, e), 2.6)
    return g
from wisnu import POSE; POSE_JAM = POSE['jam']
def bingkai(f):
    n = 'tiba' if f <= A1 else 'berdiri'
    if ADEGAN.get('n') != n: ADEGAN.update(n=n, g=(bangun_tiba if n == 'tiba' else bangun_berdiri)())
    ADEGAN['g']((f-(A0 if n == 'tiba' else B0))/FPS); bpy.context.view_layer.update()
if __name__ == '__main__':
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); sk = float(A[3]) if len(A) > 3 else 1; spp = int(A[4]) if len(A) > 4 else 24
    for f in range(int(A[1]), int(A[2])+1):
        p = f'{A[0]}/f{f:04d}.png'
        if os.path.exists(p) or not A0 <= f <= B1: continue
        bingkai(f); w, h = ukuran(f); gambar(p, round(w*sk/2)*2, round(h*sk/2)*2, spp)
