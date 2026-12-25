"""Mengisi gambar tokoh di antara dua gambar hasil render (arus optik dua arah) supaya gerak menjadi 60 fps.
python scripts/emak_halus.py <folder_render> <folder_keluar> [no,...] ; nama berkas: pNN_FFFF.webp (F = frame 60 fps di dalam pandangan)"""
import glob, os, re, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
cv2.setNumThreads(1)
def baca(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32); h = a.shape[0]
    r = np.clip((h*.918-np.arange(h))/(h*.105), 0, 1)[:, None]; r = r*r*(3-2*r); l = np.clip((a[..., 3]-90)/60, 0, 1); a[..., 3] *= r+(1-r)*l  # bayangan lantai memudar sebelum batas bawah kotak render
    a[..., :3] *= a[..., 3:]/255
    t = cv2.dilate(a[..., 3], np.ones((3, 3)))-cv2.erode(a[..., 3], np.ones((3, 3))); m = np.clip((t-90)/80, 0, 1)[..., None]; return a*(1-m)+cv2.GaussianBlur(a, (3, 3), .7)*m  # haluskan tepi bergerigi
def tulis(k, c):
    al = np.maximum(c[..., 3:], 1e-3); o = np.dstack([np.clip(c[..., :3]*255/al, 0, 255), c[..., 3]]).round().astype(np.uint8); o[o[..., 3] == 0] = 0
    cv2.imwrite(k+'.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 88]); os.rename(k+'.webp', k)
def asli(q): p, k = q; os.path.exists(k) or tulis(k, baca(p))
def arus(a, b):
    f = lambda q: cv2.cvtColor(cv2.resize(np.clip(q[..., :3]+(255-q[..., 3:])*.55, 0, 255).astype(np.uint8), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); return cv2.resize(d.calc(f(a), f(b), None), (a.shape[1], a.shape[0]))*2
def antara(q):
    p0, p1, keluar = q
    if all(os.path.exists(k) for _, k in keluar): return 0
    a, b = baca(p0), baca(p1); F, G = arus(a, b), arus(b, a); h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    for t, k in keluar:
        u = cv2.remap(a, X-t*F[..., 0], Y-t*F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); v = cv2.remap(b, X-(1-t)*G[..., 0], Y-(1-t)*G[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        e = cv2.GaussianBlur(np.abs(u-v).max(2), (0, 0), 4); m = np.clip((e-14)/22, 0, 1)[..., None]  # bagian yang tidak cocok: ambil gambar terdekat, jangan dicampur
        c = (1-t)*u+t*v; c = c*(1-m)+(u if t < .5 else v)*m
        r = e[a[..., 3]+b[..., 3] > 0].mean()
        if r > 9 and k == keluar[len(keluar)//2][1]: print('CEPAT', os.path.basename(p0), os.path.basename(p1), round(float(r), 1), flush=True)
        if r > 26: c = a if t < .5 else b  # pose melompat (ganti adegan kecil)
        tulis(k, c)
    return len(keluar)
if __name__ == '__main__':
    A, B = sys.argv[1:3]; pilih = sys.argv[3].split(',') if len(sys.argv) > 3 else None; os.makedirs(B, exist_ok=True); d = {}; J, N = [], []
    for p in sorted(glob.glob(f'{A}/p*_*.webp')):
        n, f = re.search(r'p(\d+)_(\d+)\.webp', p).groups()
        if not pilih or str(int(n)) in pilih: d.setdefault(n, []).append((int(f), p))
    for n, L in d.items():
        for f, p in L:
            N.append((p, f'{B}/p{n}_{f:04d}.webp'))
        J += [(p, q, [((x-f)/(g-f), f'{B}/p{n}_{x:04d}.webp') for x in range(f+1, g)]) for (f, p), (g, q) in zip(L, L[1:]) if g-f > 1]
    with ProcessPoolExecutor(int(os.environ.get('INTI', 4))) as E: list(E.map(asli, N, chunksize=4)); print('gambar antara:', sum(E.map(antara, J, chunksize=2)))
