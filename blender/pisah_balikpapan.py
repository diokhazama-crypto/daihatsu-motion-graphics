"""Video perpisahan, bagian Balikpapan (dtk 0-9, frame 0..269, 30 fps): pagi keemasan, hening, hanya Pak Muhajir di depan dealer.
  python pisah_balikpapan.py <folder> <awal> <akhir> [skala] [sampel]     # awal..akhir ikut dirender; skala 1 = 1080x1920, 0.5 = 540x960; berkas yang sudah ada dilewati
  from pisah_balikpapan import bingkai, simpan;  bingkai(f)               # f = nomor frame video; set dibangun sekali
f 0-119   helikopter menapak di halaman, umbul-umbul tertiup, Pak Muhajir menatap dealernya lalu mulai mengangkat tangan
f 120-211 lebih dekat: ia berpamitan ke gedung, berbalik, melangkah ke pijakan
f 212-269 ia sudah duduk di dekat jendela, helikopter terangkat
Butuh: dealer_balikpapan, helikopter, muhajir, wisnu, pisah_gerak."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subprocess, time, random, math
import numpy as np, dealer_balikpapan as DB, pisah_gerak as PG
from dealer_balikpapan import muka, bidik, ke, mutu, GRADE, SET, reset, mat, mesh, bpy, Vector, S, Co, pi
from muhajir import Muhajir; from helikopter import Helikopter, DUDUK
FPS, GANTI, POTONG, AKHIR = 30, 120, 212, 270
HX, HY, ARAH = -1.0, .15, -112                         # tempat menapak (satuan adegan) dan arah moncong; bebas rintangan 8 satuan. Pintu kiri menghadap kanan layar
TATAP = 168                                            # arah badan saat menatap gedung
D = {}
mul = lambda a, b, u: a+(b-a)*u
hal = lambda t, a, d: PG.hal((t-a)/d)

# ================================================================ angin
def siap_angin():
    """umbul-umbul dan bendera: titik kain di mesh halaman, digeser menurut jarak dari tiang"""
    o = next(o for o in SET['grup']['halaman'] if o.name.startswith('halaman')); me = o.data; i0 = [i for i, m in enumerate(me.materials) if m == DB.bahan('spanduk')][0]
    v = np.unique([k for p in me.polygons if p.material_index == i0 for k in p.vertices]); C = np.empty(len(me.vertices)*3, 'f'); me.vertices.foreach_get('co', C); C = C.reshape(-1, 3); T = np.array((-37.6, -36.0, -34.4, -31.5, -28.2, -24.9, -21.6, -18.3, -15.0, -11.7, 15.2, 18.3, 21.4, 24.5, 27.6, 30.7)); x = C[v, 0]; j = np.searchsorted(T, x+.001)-1; D['angin'] = (me, v, C, np.clip(x-T[j]-.04, 0, 3), T[j])
def angin(t, kuat=1):
    me, v, C, u, p = D['angin']; Q = C.copy(); z = C[v, 2]; g = np.minimum(u/.86, 1.6)
    Q[v, 1] += kuat*g*(.15*np.sin(9.5*t-4.6*u+1.1*z+p)+.06*np.sin(15.7*t-7*u+2.3*z+2*p)); Q[v, 0] -= kuat*.05*g*(1+np.sin(9.5*t+p)); Q[v, 2] += kuat*.03*g*np.sin(8*t+p); me.vertices.foreach_set('co', Q.ravel()); me.update()
def siap_daun(n=26):
    R = random.Random(5); D['daun'] = []
    for i in range(n):
        o = mesh([(-.10, 0, 0), (0, -.045, .012), (.12, 0, 0), (0, .045, .012)], [(0, 1, 2, 3)], mat(R.choice(('#5E9A2E', '#8DB33A', '#D9A62A', '#C9772A')), .6)); D['daun'].append((o, R.uniform(0, 2*pi), R.uniform(0, 1), R.uniform(2.2, 3.4), R.uniform(1.0, 1.7), R.uniform(.05, .55), R.random()*6))
def daun(t, kuat=1):
    """daun kering terdorong angin baling, menjauh dari helikopter"""
    for o, a, f, r0, v, h, p in D['daun']:
        q = (t/2.6+f) % 1; r = r0+(1-(1-q)**1.7)*5.2*v*kuat; o.location = (HX+r*Co(a), HY-1+r*S(a)*.75, .05+h*S(pi*q)*(1+.4*S(7*t+p))); o.rotation_euler = (5*t+p, 3.7*t+p, a+2*t); o.scale = (min(1, 6*q, 6*(1-q)),)*3; o.hide_render = o.location.y > 4.5 or o.location.y < -6.6

# ================================================================ adegan
def bangun():
    reset(); D.clear(); muka('pagi', heli='halaman'); siap_angin(); siap_daun(); D['H'] = Helikopter((HX, HY, 0), ARAH); D['M'] = Muhajir((0, 0, 0), TATAP, 1.5); mutu()
def heli(t, z=0, arah=0, angguk=0, miring=0, pintu=1, geser=0):
    H = D['H']; a = math.radians(ARAH); H.letak((HX+geser*Co(a), HY+geser*S(a), z), ARAH+arah, angguk, miring); H.baling(t, 1); H.pintu(pintu); H.lampu(t, kabin=1 if pintu else 2.6); return H
def berdiri(): M, H = D['M'], D['H']; M.G.parent = None; M.G.scale = (1.5,)*3; return M
def tanah(): return Vector(D['tanah'])
def adegan1(t):
    """0-4 dtk: badan helikopter turun pelan di atas kakinya, kamera mendekat sangat pelan"""
    g = 1-hal(t, .2, 1.6); heli(t, .55*(1-hal(t, -.9, 2.1)), 0, .9*g*S(2.6*t), 1.0*g*Co(2.1*t)); M = berdiri(); M.G.location = tanah(); M.G.rotation_euler = (0, 0, math.radians(TATAP)); angin(t, 1.1); daun(t); pamit(t)
    u = t/4; bidik((mul(4.0, 3.4, u), mul(-2.0, -.9, u), mul(2.7, 2.6, u)), (-7.6, 23, mul(7.6, 7.2, u)), 24.5)
def pamit(t): PG.lambai(D['M'], t-2.5, 'ki', 2.3, mulut='senyum', kepala_rot=(-9, 0, -8)) if t > 2.5 else PG.idle(D['M'], t-2.5, mulut='senyum', kepala_rot=(-9, 0, -8))
def adegan2(t):
    """0-3 dtk: tangan turun (sampai .8), berbalik (.65-1.6), satu pijakan (1.5-3.05)"""
    heli(t+4); M = berdiri(); A = tanah(); n = math.degrees(math.atan2(D['pijak'].x-A.x, -(D['pijak'].y-A.y))) % 360; angin(t+4, 1.1); daun(t+4); M.G.location = A; M.G.rotation_euler = (0, 0, math.radians(TATAP)); k = 1-hal(t, .55, .5); kp = dict(mulut='senyum')
    if t < .65: pamit(t+4)
    elif t < 1.5: PG.putar(M, A, TATAP, n, (t-.65)/.85, **kp)
    else: d = D['pijak']-A; PG.naik(M, (t-1.5)/1.55, A, D['pijak'].z, math.hypot(d.x, d.y), n, 0, **kp)
    u = PG.hal(t/5+.0); bidik((mul(.9, .6, u), mul(8.3, 8.1, u), 2.0), (-7.5, 23, mul(5.7, 5.9, u)), 20)
def adegan3(t):
    """0-1.93 dtk: terangkat; Pak Muhajir duduk di jendela, menoleh ke dealernya"""
    z = .25+1.05*t*t*.62+.55*t; H = heli(t+7.07, z, 0, -2.5*hal(t, .3, 1.6), 1.2*S(1.3*t), 0, .10*t*t); M = D['M']; angin(t+7.07, 1.35); daun(t+7.07, 1.15)
    H.duduk(M, 'bos_ki', kepala_rot=(-2, 0, 34+4*hal(t, .2, 1.3)), mulut='senyum')
    bidik((mul(2.0, 2.3, t/2), 10.2, 2.2), (-4.7, 15.7, mul(3.3, 5.0, hal(t, 0, 2.6))), 27)
def bingkai(f):
    if not 0 <= f < AKHIR: raise ValueError('frame Balikpapan: 0..269')
    if 'M' not in D: bangun(); heli(0); D['tanah'], D['pijak'] = D['H'].titik('tanah').copy(), D['H'].titik('pijakan').copy(); D['tanah'].z = 0
    if f < GANTI: adegan1(f/FPS)
    elif f < POTONG: adegan2((f-GANTI)/FPS)
    else: adegan3((f-POTONG)/FPS)
def simpan(f, folder, skala=1, spp=24):
    p = f'{folder}/{f:04d}.png'
    if os.path.exists(p): return 0
    t = time.time(); bingkai(f); t1 = time.time(); mutu(spp); r = bpy.context.scene.render; r.resolution_x, r.resolution_y, r.resolution_percentage = round(1080*skala/2)*2, round(1920*skala/2)*2, 100; r.image_settings.file_format = 'PNG'; a, b = f'{folder}/_{f:04d}.png', f'{folder}/_{f:04d}g.png'; r.filepath = a; bpy.ops.render.render(write_still=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-vf', GRADE['pagi'], '-frames:v', '1', b], check=True); os.remove(a); os.replace(b, p); print(f'frame {f}: susun {t1-t:.1f} dtk, render {time.time()-t1:.1f} dtk', flush=True); return 1
if __name__ == '__main__':
    d = os.path.abspath(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3]); sk = float(sys.argv[4]) if len(sys.argv) > 4 else 1; spp = int(sys.argv[5]) if len(sys.argv) > 5 else 24; os.makedirs(d, exist_ok=True)
    for f in range(max(a, 0), min(b, AKHIR-1)+1): simpan(f, d, sk, spp)
