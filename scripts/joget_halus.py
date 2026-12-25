"""Rangkai gambar blender/joget_gerak.py menjadi gerak 60 fps (public/joget-closing/gerak.mp4, tanpa suara).
Gambar 3D dibuat tiap 2 frame (15 pose per detik); tiga gambar di antaranya diisi dengan aliran optik dua arah. Tidak pernah mencampur dua adegan.
python scripts/joget_halus.py <folder gambar> [adegan,...]      # butuh <folder>/peta.json (joget_gerak.py rencana)"""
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
    """tiga gambar di antara a dan b"""
    if na == nb: return [baca(na)]*3
    a, b = baca(na), baca(nb); fab, ca = rapikan(aliran(a, b), a, b); fba, cb = rapikan(aliran(b, a), b, a); out = []
    diam = cv2.GaussianBlur(cv2.dilate(np.abs(a.astype(np.int16)-b).max(2).astype(np.uint8), np.ones((9, 9))), (0, 0), 4).astype(np.float32); diam = np.clip((diam-5)/8, 0, 1)[..., None]         # latar yang tidak berubah tidak ikut digeser
    for t in (.25, .5, .75):
        # aliran di titik antara: perkiraan dari kedua arah, dirapikan sekali
        f0 = -(1-t)*t*fab+t*t*fba; f1 = (1-t)**2*fab-t*(1-t)*fba; A = geser(a, f0, 1).astype(np.float32); B = geser(b, f1, 1).astype(np.float32)
        ea = np.linalg.norm(geser(fab, f0, 1)+geser(fba, f0+geser(fab, f0, 1), 1), axis=2); eb = np.linalg.norm(geser(fba, f1, 1)+geser(fab, f1+geser(fba, f1, 1), 1), axis=2)
        wa, wb = (1-t)*np.exp(-ea/6)+1e-3*(1-t), t*np.exp(-eb/6)+1e-3*t; w = cv2.GaussianBlur(wa/(wa+wb), (0, 0), 2)[..., None]; r = np.maximum(geser(ca, f0, 1), geser(cb, f1, 1)); r = np.clip(r*1.6-.3, 0, 1)[..., None]; w = w*(1-r)+(t < .5)*r; M = A*w+B*(1-w); L = a*(1-t)+b.astype(np.float32)*t; out.append(np.clip(M*diam+L*(1-diam), 0, 255).astype(np.uint8))
    return out

def main():
    pilih = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None; keluar = f'{D}/uji.mp4' if pilih else f'{AKAR}/public/joget-closing/gerak.mp4'
    J = []                                                                  # (gambar, gambar berikut) untuk tiap langkah 2 frame
    for a, z in zip(URUT, URUT[1:]):
        if pilih and a not in pilih: continue
        for f in range(a, z, 2): J.append((peta[f], peta[f+2] if f+2 < z else peta[0] if z == 1260 else peta[f], min(2, z-f)*2))
    hilang = {x for j in J for x in j[:2] if not os.path.exists(f'{D}/{x}.png')}; assert not hilang, (len(hilang), sorted(hilang)[:5])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-g', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', keluar], stdin=subprocess.PIPE); n = 0; simpan = {}
    akhir = {(a, b): i for i, (a, b, _) in enumerate(J)}
    with ThreadPoolExecutor(4) as X:
        for i0 in range(0, len(J), 8):
            blok = J[i0:i0+8]; perlu = [k for k in dict.fromkeys((a, b) for a, b, _ in blok) if k not in simpan]
            for k, v in zip(perlu, X.map(lambda k: [cv2.imencode('.png', g, [cv2.IMWRITE_PNG_COMPRESSION, 1])[1] for g in antara(*k)], perlu)): simpan[k] = v
            for i, (a, b, m) in enumerate(blok, i0):
                for g in ([baca(a)]+[cv2.imdecode(q, 1) for q in simpan[(a, b)]])[:m]: p.stdin.write(g.tobytes()); n += 1
                if akhir[(a, b)] == i: del simpan[(a, b)]
    p.stdin.close(); assert p.wait() == 0; print('frame', n, '->', keluar)
if __name__ == '__main__': main()
