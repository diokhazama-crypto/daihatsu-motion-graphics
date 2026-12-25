"""Mengisi gambar tokoh di antara dua gambar hasil render (arus optik dua arah) supaya gerak menjadi 60 fps.
python scripts/emak_halus.py <folder_render> <folder_keluar> [no,...] ; nama berkas: aNN_FFFF.webp (F = frame 60 fps di dalam adegan)"""
import glob, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
cv2.setNumThreads(1)
def baca(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32); a[..., :3] *= a[..., 3:]/255; return a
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
        if e[a[..., 3]+b[..., 3] > 0].mean() > 26: c = a if t < .5 else b  # pose melompat (ganti adegan kecil)
        al = np.maximum(c[..., 3:], 1e-3); o = np.dstack([np.clip(c[..., :3]*255/al, 0, 255), c[..., 3]]).round().astype(np.uint8); o[o[..., 3] == 0] = 0
        cv2.imwrite(k+'.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 88]); os.rename(k+'.webp', k)
    return len(keluar)
if __name__ == '__main__':
    A, B = sys.argv[1:3]; pilih = sys.argv[3].split(',') if len(sys.argv) > 3 else None; os.makedirs(B, exist_ok=True); d = {}; J = []
    for p in sorted(glob.glob(f'{A}/a*_*.webp')):
        n, f = re.search(r'a(\d+)_(\d+)\.webp', p).groups()
        if not pilih or str(int(n)) in pilih: d.setdefault(n, []).append((int(f), p))
    for n, L in d.items():
        for f, p in L:
            k = f'{B}/a{n}_{f:04d}.webp'; os.path.exists(k) or shutil.copy(p, k)
        if n != '18': J += [(p, q, [((x-f)/(g-f), f'{B}/a{n}_{x:04d}.webp') for x in range(f+1, g)]) for (f, p), (g, q) in zip(L, L[1:]) if g-f > 1]
    with ProcessPoolExecutor(4) as E: print('gambar antara:', sum(E.map(antara, J, chunksize=2)))
