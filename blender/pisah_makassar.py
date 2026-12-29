"""Video perpisahan, adegan Makassar (30 fps, nomor frame video 0..1799).
  python pisah_makassar.py <folder> <awal> <akhir> [skala] [sampel]      # f0001.png dst; file yang sudah ada dilewati
f 1380-1499  tiba      senja keemasan, helikopter turun, Pak Wisnu tiba, empat staf menyambut. 1080x1920.
f 1500-1709  berdiri   setengah layar bawah: Pak Wisnu berwibawa di depan dealer. 1080x960.
bingkai(f) menyiapkan satu frame (adegan dibangun sekali lalu dipakai ulang); ukuran(f) = lebar, tinggi asli.
Ruang tulisan: adegan tiba = langit di sepertiga atas; adegan berdiri = sisi kiri atas."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dealer_makassar as DM; from dealer_makassar import *
from figuran import Kacab, OB; from ilham import Ilham; from iqbal import Iqbal; from wisnu import Wisnu
A0, A1, B0, B1 = 1380, 1499, 1500, 1709; FPS = 30
halus = lambda u: (lambda u: u*u*u*(u*(6*u-15)+10))(max(0, min(1, u))); seg = lambda t, a, d: halus((t-a)/d); campur = lambda a, b, u: a+(b-a)*u
HELI = (-6.4, -1.4); TURUN = 1.7; ADEGAN = {}
def ukuran(f): return (1080, 1920) if f <= A1 else (1080, 960)
def kedip(t, fase=0): return (t+fase) % 2.9 < .11

def kotak_heli():
    """pengganti sementara sampai helikopter.py ada: ukuran dan letak saja"""
    G = empty((*HELI, 0), 205); m = mat('#F3F4F6', .25, 0, .8); g = mat('#10202C', .05, 0, .8); hull([(x, y, z) for x, w, a, b in ((3.4, .5, 1.2, 1.9), (2.2, 1.25, .75, 3.2), (-1.8, 1.25, .75, 3.6), (-3.0, .5, 1.9, 3.2)) for y in (-w, w) for z in (a, b)], m, G, .15); hull([(x, y, z) for x, y0, z0 in ((-2.4, .42, 2.4), (-8.2, .14, 3.0)) for y in (-y0, y0) for z in (z0, z0+.7 if x > -3 else z0+.35)], m, G, .06)
    hull([(x, y, z) for x in (-7.4, -8.4) for y in (-.06, .06) for z in ((2.9, 3.4) if x > -8 else (3.3, 4.7))], mat(RED, .3, 0, .6), G, .02); box((4.4, 2.56, .30), (.1, 0, 1.35), mat(RED, .3, 0, .6), G, .02)
    for sg in (-1, 1): box((1.3, .04, 1.0), (1.0, sg*1.26, 1.95), g, G, .02); box((1.3, .04, 1.0), (-.7, sg*1.26, 1.95), g, G, .02); tube([(2.6, sg*1.25, .22), (2.2, sg*1.25, .10), (-2.0, sg*1.25, .10)], .08, mat('#30353C', .4, .5), G); [tube([(x, sg*1.0, .9), (x, sg*1.25, .12)], .05, mat('#30353C', .4, .5), G) for x in (1.3, -1.2)]
    cyl(.10, .8, (0, 0, 3.4), mat('#30353C', .4), G, 0); R = empty((0, 0, 4.2), 0, 1, G); [box((11.4, .26, .04), (0, 0, 0), mat('#23272E', .5), R, 0, (0, 0, a)) for a in (0, 90)]
    def gerak(t, tinggi): G.location = (HELI[0]+.10*S(2.1*t)*min(1, tinggi), HELI[1], tinggi); R.rotation_euler[2] = 19*t
    return G, gerak

LAMBAI = lambda t, sg, z=1.40, k=9: dict(zip(('ki', 'siku_ki', 'bentuk_ki', 'jempol_ki') if sg < 0 else ('ka', 'siku_ka', 'bentuk_ka', 'jempol_ka'), ((sg*(.50+.075*S(k*t)), -.20, z), (sg*.5, 0, -1), 'buka', (-sg, 0, 0))))
SANTAI = dict(ki=(-.36, -.10, .66), siku_ki=(-1, .3, -.2), ka=(.36, -.10, .66), siku_ka=(1, .3, -.2), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -11), arah_ka=(0, 0, 11))
def lampu_wajah(ke, dari, e=420, col='#FFC58C', uk=3): o = lampu_area(dari, uk, e, col, ke); o.visible_glossy = False; o.visible_camera = False; return o

def bangun_tiba():
    muka('emas', heli=True, kabel=False, panah=False); H, gh = kotak_heli()
    W = Wisnu((-4.6, -9.0, 0), 12, 1.5)
    ST = [(Ilham((-9.0, -11.7, 0), 50, 1.5, songkok=True), 50, -1, 'tawa', .0), (Kacab((-7.85, -9.9, 0), 40, 1.5), 40, 1, 'senyum', .7), (Iqbal((-3.75, -9.9, 0), -40, 1.5, tas=False, songkok=True), -40, -1, 'senyum', 1.5), (OB((-2.6, -11.7, 0), -50, 1.5), -50, 1, 'tawa', 2.2)]
    K = kamera((-5.4, -23.6, 3.1), (-6.0, 0, 3.1), 24, .13); lampu_wajah((-5.8, -10, 2.6), (-11, -20, 7), 750)
    def g(t):
        u = seg(t, 0, TURUN); gh(t, 7.0*(1-u)**1.25); W.G.hide_render = False
        n = S(2*pi*t/3.4); j = seg(t, TURUN+.1, 1.5); W.G.location = (campur(-6.2, -5.8, j), campur(-5.0, -9.6, j), 0); W.pose(mulut='tawa' if t > TURUN+.9 else 'senyum', mata='sipit' if kedip(t, .4) else 'buka', naik=.8, kepala_rot=(-2+1.0*n, 0, 6*S(.9*t)), **(LAMBAI(t, 1, 1.30, 6.5) if t > TURUN+1.0 else {}))
        for o in [W.G, *W.G.children_recursive]: o.hide_render = t < TURUN+.05
        for T, r, sg, m, q in ST:
            b = S(2*pi*(t+q)/3.0); k = dict(SANTAI, **LAMBAI(t+q, sg, 1.42, 9+q*.4)); T.pose(mulut=m, mata='sipit' if kedip(t, q) else 'buka', angkat=.035*max(0, S(5.2*(t+q))), condong=(-1.5, 2*b*sg, 0), kepala_rot=(1.2*b-9*(1-u), 0, -r*.25), **k)
        e = seg(t, 0, 4); K.location = (campur(-5.6, -5.3, e), campur(-23.2, -22.3, e), 3.0)
    return g
def bangun_berdiri():
    muka('emas', heli=True, kabel=False); W = Wisnu((0, -4.0, 0), -10, 1.5); K = kamera((-1.3, -9.4, 2.1), (-1.3, 0, 2.1), 30, .045); lampu_wajah((0, -4, 2.6), (-5.0, -10, 5.0), 260)
    def g(t):
        n = S(2*pi*t/3.6); W.pose(**dict(POSE_JAM, mulut='senyum' if t > .6 else 'tenang', mata='sipit' if kedip(t, .9) else 'buka', naik=.5+.2*n, gepeng=1+.004*n, kepala_rot=(-3+.8*n, 0, 7*S(.55*t)))); e = seg(t, 0, 7); K.location = (campur(-1.40, -1.20, e), campur(-9.65, -9.2, e), 2.1)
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
