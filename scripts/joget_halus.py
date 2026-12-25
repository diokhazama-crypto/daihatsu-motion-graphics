"""Rangkai gambar blender/joget_gerak.py menjadi gerak 30 fps (public/joget-closing/gerak.mp4, tanpa suara).
Gambar 3D dibuat tiap 2 frame; satu gambar di antaranya diisi dengan aliran optik dua arah. Antaradegan dilarutkan pelan.
python scripts/joget_halus.py <folder gambar> [dari-ke] [keluar.mp4]      # butuh <folder>/peta.json (joget_gerak.py rencana)"""
import sys, os, json, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; W, H = 1080, 1920; cv2.setNumThreads(1)
URUT = [0, 120, 255, 300, 390, 480, 555, 645, 690, 735, 810, 870, 960, 990, 1050, 1125, 1140, 1215, 1240, 1260]
peta = {int(k): v for k, v in json.load(open(f'{D}/peta.json')).items()}
baca = lambda n: cv2.resize(cv2.imread(f'{D}/{n}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def aliran(a, b):
    k = .5; g = [cv2.cvtColor(cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for i in (a, b)]; d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(12); d.setPatchStride(4); d.setVariationalRefinementIterations(8); d.setGradientDescentIterations(40)
    return cv2.resize(d.calc(*g, None), (W, H), interpolation=cv2.INTER_LINEAR)/k
def rapikan(f, a, b):
    """di tempat yang bentuknya berubah (mulut, benda tertutup) pakai gerak daerah sekitarnya, jangan ditarik-tarik"""
    e = np.abs(a.astype(np.float32)-geser(b, f, 1)).max(2); c = np.exp(-(cv2.dilate(cv2.GaussianBlur(e, (0, 0), 3), np.ones((15, 15)))/22)**2)+1e-3; k = .25; K = lambda x: cv2.resize(cv2.GaussianBlur(cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H))
    h = K(f*c[..., None])/K(c)[..., None]; c = cv2.GaussianBlur(c, (0, 0), 3)[..., None]; c = np.clip(c, 0, 1); return f*c+h*(1-c), 1-c
geser = lambda i, f, t: cv2.remap(i, xx+f[..., 0]*t, yy+f[..., 1]*t, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def antara(na, nb):
    """gambar di tengah a dan b"""
    if na == nb: return [baca(na)]
    a, b = baca(na), baca(nb); fab, ca = rapikan(aliran(a, b), a, b); fba, cb = rapikan(aliran(b, a), b, a); out = []
    diam = cv2.GaussianBlur(cv2.dilate(np.abs(a.astype(np.int16)-b).max(2).astype(np.uint8), np.ones((9, 9))), (0, 0), 4).astype(np.float32); diam = np.clip((diam-5)/8, 0, 1)[..., None]         # latar yang tidak berubah tidak ikut digeser
    for t in (.5,):
        # aliran di titik antara: perkiraan dari kedua arah, dirapikan sekali
        f0 = -(1-t)*t*fab+t*t*fba; f1 = (1-t)**2*fab-t*(1-t)*fba; A = geser(a, f0, 1).astype(np.float32); B = geser(b, f1, 1).astype(np.float32)
        ea = np.linalg.norm(geser(fab, f0, 1)+geser(fba, f0+geser(fab, f0, 1), 1), axis=2); eb = np.linalg.norm(geser(fba, f1, 1)+geser(fab, f1+geser(fba, f1, 1), 1), axis=2)
        wa, wb = (1-t)*np.exp(-ea/6)+1e-3*(1-t), t*np.exp(-eb/6)+1e-3*t; w = cv2.GaussianBlur(wa/(wa+wb), (0, 0), 2)[..., None]; r = np.maximum(geser(ca, f0, 1), geser(cb, f1, 1)); r = np.clip(r*1.6-.3, 0, 1)[..., None]; w = w*(1-r)+(t < .5)*r; M = A*w+B*(1-w); L = a*(1-t)+b.astype(np.float32)*t; out.append(np.clip(M*diam+L*(1-diam), 0, 255).astype(np.uint8))
    return out

LARUT = {1125: 10, 1140: 20, 1215: 14, 1240: 20}                             # lama larut antaradegan dalam frame 60 fps (lainnya 28 = 0,47 dtk)
SEKALI = {870, 960, 1125, 1140, 1215}                                       # adegan yang geraknya tidak berulang: gambar akhirnya ditahan selama larut
adegan = lambda F: max(x for x in URUT[:-1] if 2*x <= F)
def pasangan(F, a):
    """gambar kiri, gambar kanan, dan posisi (0-3) untuk frame 60 fps F di adegan a; di luar adegan: gerak diulang satu siklus atau ditahan"""
    z = URUT[URUT.index(a)+1]
    if F >= 2*z: F = 2*z-1 if a in SEKALI else F-52*(1+(F-2*z)//52)
    k, q = divmod(F-2*a, 4); f = a+2*k; g = f+2; n = peta[f]; m = peta[g] if g < z else peta[0] if z == 1260 else n if a in SEKALI else peta[g-26]; return n, m, q
def dorong(i, F, a):
    """kamera mendekat sangat pelan (paling banyak 3%); diam di awal dan akhir video supaya sambungannya sama"""
    z = URUT[URUT.index(a)+1]; s = 1+.03*min(1.2, (F-2*a)/(2*max(60, z-a))) if a not in (0, 1125, 1240) else 1
    return i if s == 1 else cv2.warpAffine(i, np.float32([[s, 0, W/2*(1-s)], [0, s, H*.6*(1-s)]]), (W, H), flags=cv2.INTER_CUBIC)

def main():
    dari, ke = (int(x) for x in sys.argv[2].split('-')) if len(sys.argv) > 2 else (0, 1260); keluar = sys.argv[3] if len(sys.argv) > 3 else f'{AKAR}/public/joget-closing/gerak.mp4'; R = []
    for F in range(2*dari, 2*ke, 2):                                       # F dihitung dalam 60 fps; ambil tiap frame genap
        a = adegan(F); L = [(1, F, a)]; n = LARUT.get(a, 28)
        if a and F-2*a < n: t = (F-2*a+1)/(n+1); t = t*t*(3-2*t); L = [(1-t, F, URUT[URUT.index(a)-1]), (t, F, a)]
        R.append([(w, F_, a_, *pasangan(F_, a_)) for w, F_, a_ in L])
    hilang = {x for r in R for l in r for x in l[3:5] if not os.path.exists(f'{D}/{x}.png')}; assert not hilang, (len(hilang), sorted(hilang)[:5])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-g', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', keluar], stdin=subprocess.PIPE)
    akhir = {l[3:5]: i for i, r in enumerate(R) for l in r}; C = {}; kode = lambda g: cv2.imencode('.png', g, [cv2.IMWRITE_PNG_COMPRESSION, 1])[1]
    def gambar(r):
        o = 0
        for w, F, a, n, m, q in r: g = dorong(cv2.imdecode(C[(n, m)][q//2], 1), F, a); o = g if w == 1 else o+g.astype(np.float32)*w
        return np.clip(o+.5, 0, 255).astype(np.uint8) if o.dtype != np.uint8 else o
    with ThreadPoolExecutor(4) as X:
        for i0 in range(0, len(R), 24):
            blok = R[i0:i0+24]; perlu = [k for k in dict.fromkeys(l[3:5] for r in blok for l in r) if k not in C]
            for k, v in zip(perlu, X.map(lambda k: [kode(baca(k[0]))]+[kode(g) for g in antara(*k)], perlu)): C[k] = v
            for g in X.map(gambar, blok): p.stdin.write(g.tobytes())
            for k in [k for k in C if akhir[k] < i0+24]: del C[k]
    p.stdin.close(); assert p.wait() == 0; print('frame', len(R), '->', keluar)
if __name__ == '__main__': main()
