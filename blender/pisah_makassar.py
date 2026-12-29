"""Video perpisahan, adegan Makassar (30 fps, nomor frame video 0..1799).
  python pisah_makassar.py <folder> <awal> <akhir> [skala] [sampel]      # f0001.png dst; file yang sudah ada dilewati
f 1380-1499  tiba      senja keemasan, helikopter mendarat, Pak Wisnu turun lalu melambai, tiga staf menyambut. 1080x1920.
f 1500-1709  berdiri   setengah layar bawah: Pak Wisnu berwibawa di depan dealer. 1080x960.
bingkai(f) menyiapkan satu frame (adegan dibangun sekali lalu dipakai ulang); ukuran(f) = lebar, tinggi asli.
Ruang tulisan: adegan tiba = langit di sepertiga atas; adegan berdiri = kiri dan kanan atas."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerak_umum import berjalan, pose_cepat
import dealer_makassar as DM; from dealer_makassar import *; import lib, helikopter
from helikopter import Helikopter
helikopter.KURSI.pop('bos_ka', None)          # kursi di balik pintu kanan ditiadakan: jalan keluar Pak Wisnu
from figuran import OB; from ilham import Ilham; from iqbal import Iqbal; from wisnu import Wisnu
A0, A1, B0, B1 = 1380, 1499, 1500, 1709; FPS = 30
halus = lambda u: (lambda u: u*u*u*(u*(6*u-15)+10))(max(0, min(1, u))); seg = lambda t, a, d: halus((t-a)/d); campur = lambda a, b, u: a+(b-a)*u
HELI = (-4.35, -5.0); HADAP_H = -38; TURUN = 1.1; ADEGAN = {}
def ukuran(f): return (1080, 1920) if f <= A1 else (1080, 960)
def kedip(t, fase=0): return (t+fase) % 2.9 < .11

LAMBAI = lambda t, sg, z=1.40, k=9, x=.50: dict(zip(('ki', 'siku_ki', 'bentuk_ki', 'jempol_ki') if sg < 0 else ('ka', 'siku_ka', 'bentuk_ka', 'jempol_ka'), ((sg*(x+.075*S(k*t)), -.20, z), (sg*.5, 0, -1), 'buka', (-sg, 0, 0))))
SANTAI = dict(ki=(-.36, -.10, .66), siku_ki=(-1, .3, -.2), ka=(.36, -.10, .66), siku_ka=(1, .3, -.2), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -11), arah_ka=(0, 0, 11))
def lampu_wajah(ke, dari, e=420, col='#FFC58C', uk=3): o = lampu_area(dari, uk, e, col, ke); o.visible_glossy = False; o.visible_camera = False; return o

MAJU = .25; TAPAK = 2.34-MAJU; SAMPAI = 3.65; AKHIR = (-6.6, -11.2)       # detik: melangkah dari ambang, dua kaki di tanah, sampai di depan
def turun_tangga(t, q0, k):
    """ambang -> anak tangga -> tanah. Telapak yang menapak diam di tempatnya; mengembalikan (jarak ke luar, tinggi) akar badan"""
    t += MAJU; Z = (.95, .524, 0); D = (0, 1.0, 2.06); ay = lambda a, d, i, j: (lambda u: (campur(D[i], D[j], u), campur(Z[i], Z[j], u**1.5)+.26*S(pi*u)))(seg(t, a, d))
    ka = ay(1.5, .30, 0, 1) if t < 2.06 else ay(2.06, .28, 1, 2); ki = ay(1.76, .32, 0, 2); s = campur(0, 2.06, seg(t, 1.45, .92)); z = min(campur(.95, .524, seg(t, 1.5, .28)) if t < 1.76 else campur(.524, 0, seg(t, 1.76, .32)), ka[1], ki[1])
    k.update(kaki_ki=(-.13, -(ki[0]-s)/1.5, (ki[1]-z)/1.5), kaki_ka=(.13, -(ka[0]-s)/1.5, (ka[1]-z)/1.5), condong=(campur(12, 0, seg(t, 1.8, .5)), 0, 0), pinggul=(0, 0, campur(-.28, 0, seg(t, 1.8, .5)))); return s, z
def bangun_tiba():
    muka('emas', heli=True, kabel=False, panah=False, nama=False); H = Helikopter(); W = Wisnu((0, 0, 0), 0, 1.5)
    ST = [(Ilham((-8.2, -9.8, 0), 38, 1.5), 38, -1, 'tawa', .0), (Iqbal((-4.95, -9.1, 0), 6, 1.5, tas=False), -14, 1, 'senyum', 1.5), (OB((-3.88, -10.0, 0), -38, 1.5), -38, 1, 'tawa', 2.2)]
    K = kamera((-6, -18, 3.2), (-6, 0, 3.2), 30, .037); lampu_wajah((-6.2, -10, 2.6), (-10, -18, 6), 480)
    def g(t):
        u = seg(t, -.5, TURUN+.5); z = 9.5*(1-u); H.letak((HELI[0]+.10*S(2.1*t)*min(1, z), HELI[1], z), HADAP_H, 3*S(pi*u), 1.2*S(1.7*t)*min(1, z)); H.baling(t, 1-.35*seg(t, TURUN, 2)); H.pintu(seg(t, .1, .8), 'kanan'); H.lampu(t)
        n = S(2*pi*t/3.4); k = dict(pinggul=(0, 0, 0), mulut='tawa' if t > 2.3 else 'senyum', naik=.8, mata='sipit' if kedip(t, .4) else 'buka', kepala_rot=(-3+n, 0, 5*S(.9*t)), ki=(-.415, -.07, .665), ka=(.415, -.07, .665), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10), condong=(12, 0, 0)); h = H.arah_keluar('kanan')
        q0 = H.titik('ambang', 'kanan'); a = rad(h); ke = lambda s: (q0.x+s*S(a), q0.y-s*Co(a))
        if t < TAPAK: k['pinggul'] = (0, 0, -.28); v = seg(t, 1.6, .5); k.update(ki=(campur(-.27, -.415, v), campur(-.24, -.07, v), .665), ka=(campur(.27, .415, v), campur(-.24, -.07, v), .665)); s, z = turun_tangga(t, q0, k) if t > 1.2 else (campur(-.7, 0, seg(t, .75, .45)), q0.z); W.G.location = (*ke(s), z); W.G.rotation_euler = (0, 0, a)
        else:
            P = ke(2.06); hj = math.degrees(math.atan2(AKHIR[0]-P[0], P[1]-AKHIR[1])); berjalan(W, k, t, (P, AKHIR), TAPAK, SAMPAI-TAPAK, campur(h, hj, seg(t, TAPAK-.05, .4)), 5)
        w = seg(t, 2.95, .4)
        if w > 0: L = LAMBAI(t, 1, 1.30, 6.5); k.update({m: v for m, v in L.items() if m != 'ka'}, ka=tuple(campur(x, y, w) for x, y in zip(k['ka'], L['ka'])))
        W.pose(**k)
        for T, r, sg, m, q in ST:
            b = S(2*pi*(t+q)/3.0); d = dict(SANTAI, **LAMBAI(t+q, sg, 1.42, 9+q*.4, .40)); T.pose(mulut=m, mata='sipit' if kedip(t, q) else 'buka', angkat=.035*max(0, S(5.2*(t+q))), condong=(-1.5, 2*b*sg, 0), kepala_rot=(1.2*b-9*(1-u), 0, -r*.25), **d)
        K.location = (-6.0, campur(-18.9, -18.4, seg(t, 0, 4)), 3.2)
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
