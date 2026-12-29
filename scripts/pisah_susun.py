"""Gabungkan video perpisahan: 1800 frame, 30 fps, 1080x1920.
  python scripts/pisah_susun.py <folder kerja> <keluar.mp4> [suara.wav] [awal] [akhir]      # video (rentang boleh dipotong untuk uji)
  python scripts/pisah_susun.py <folder kerja> gambar <f> <keluar.png>
Folder kerja: bpp/ (0-269), peta/ (1_ 270-509, 2a_ 1080-1238, 2b_ 1221-1379), heli/ (510-629, 900-1079), salaman/ (630-899), mks/ (1380-1499 dan bawah 1500-1709), atas/ (1500-1709). Frame yang belum ada diganti frame terdekat dan dilaporkan."""
import sys, os, re, subprocess, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from warna_akhir import warnai
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender', 'fonts'); W, H = 1080, 1920; kurang = set()
# folder, awalan nama, awal, akhir, gaya warna (None = sudah diwarnai di adegannya)
ADEGAN = [('bpp', '', 0, 269, None), ('peta', '1_', 270, 509, 'siang'), ('heli', '', 510, 629, None), ('salaman', '', 630, 899, None), ('heli', '', 900, 1079, None), ('peta', '2a_', 1080, 1229, 'senja'), ('peta', '2b_', 1230, 1379, 'senja'), ('mks', '', 1380, 1499, None), ('tutup', '', 1500, 1709, None), ('hitam', '', 1710, 1799, None)]
LARUT = {270: 14, 510: 14, 630: 12, 900: 14, 1080: 14, 1230: 18, 1380: 14, 1500: 18, 1710: 30}      # panjang larut, berpusat di batas adegan
POTONG = {120: 12, 222: 12}      # potongan di dalam satu adegan, dihaluskan dengan menahan gambar terakhir dan pertama
TEKS = [(.7, 3.9, 'Hari ini, dua pemimpin\nberpamitan.', 66, 330), (10.6, 16.4, 'Balikpapan  >  Pontianak', 58, 1500), (17.6, 20.6, 'PONTIANAK', 58, 330),
        (32.7, 35.9, 'Bukan akhir.\nHanya tugas baru.', 70, 330), (37.0, 45.4, 'Pontianak  >  Makassar', 58, 1500), (46.4, 49.6, 'MAKASSAR', 58, 330), (50.8, 56.3, 'Selamat bertugas, Pak Muhajir.', 56, 112), (51.6, 56.3, 'Selamat bertugas, Pak Wisnu.', 56, 1040), (57.4, 59.7, 'Terima kasih, Pak.', 78, 960)]
hal = lambda u: (lambda v: v*v*(3-2*v))(max(0, min(1, u)))
@functools.lru_cache(8)
def daftar(d): r = {}; [r.setdefault(m[1] or '', {}).__setitem__(int(m[2]), os.path.join(d, n)) for n in (os.listdir(d) if os.path.isdir(d) else []) for m in [re.match(r'^(.*?)(\d{4})\.png$', n)] if m]; return r
def cari(K, d, aw, f):
    r = daftar(os.path.join(K, d)); r = r.get(aw) or (next(iter(r.values())) if r and not aw else {})
    if not r: kurang.add((d, aw, 'kosong')); return None
    if f not in r: kurang.add((d, aw, f)); f = min(r, key=lambda q: abs(q-f))
    return r[f]
def besar(p, w, h): im = Image.open(p).convert('RGB'); return im if im.size == (w, h) else im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 45, 2))
@functools.lru_cache(40)
def ambil(K, i, f):
    d, aw, a, z, g = ADEGAN[i]
    if d == 'hitam': return np.zeros((H, W, 3), 'f4')
    if d == 'tutup':
        f = max(1500, min(1709, f))
        A = [cari(K, q, '', f) for q in ('atas', 'mks')]; o = np.zeros((H, W, 3), 'f4')
        for j, p in enumerate(A):
            if p: o[j*960:(j+1)*960] = np.asarray(besar(p, W, 960))
        o[955:965] = 255; return o
    if d != 'peta': f = max(a, min(z, f))
    elif aw == '1_': f = max(270, min(509, f))
    else: f = max(1080, min(1238, f)) if aw == '2a_' else max(1221, min(1379, f))
    p = cari(K, d, aw, f); x = np.asarray(besar(p, W, H)) if p else np.full((H, W, 3), 60, 'u1'); return (warnai(x, g, .8) if g else x).astype('f4')
@functools.lru_cache(20)
def cap(t, uk):
    ft = ImageFont.truetype(f'{F}/Nunito-800.ttf', uk); L = t.split('\n'); h = int(uk*1.28); im = Image.new('RGBA', (W, h*len(L)+80), (0, 0, 0, 0)); sh = Image.new('L', im.size); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    for i, s in enumerate(L):
        if '>' in s:
            a, b = [q.strip() for q in s.split('>')]; wa, wb = ft.getlength(a), ft.getlength(b); n = 96; x = (W-wa-wb-n)/2; y = 40+i*h; ym = y+uk*.70; P = [(x+wa+22, ym), (x+wa+n-24, ym)]; K = [(x+wa+n-40, ym-15), (x+wa+n-20, ym), (x+wa+n-40, ym+15)]
            for q, c in ((d, (255, 255, 255, 255)), (e, 255)): q.text((x, y), a, c, ft); q.text((x+wa+n, y), b, c, ft); q.line(P, c, 7); q.line(K, c, 7, 'curve')
        else:
            x = (W-ft.getlength(s))/2; y = 40+i*h; d.text((x, y), s, (255, 255, 255, 255), ft); e.text((x, y), s, 255, ft)
    a = np.asarray(im).astype('f4')/255; b = np.maximum(np.asarray(sh.filter(ImageFilter.GaussianBlur(5))).astype('f4')*1.3, np.asarray(sh.filter(ImageFilter.GaussianBlur(18))).astype('f4')*1.1)/255; return a[..., 3:], np.clip(b*.62, 0, .72)[..., None]
def bingkai(K, f):
    i = next(j for j, q in enumerate(ADEGAN) if q[2] <= f <= q[3]); x = ambil(K, i, f)
    for b, n in LARUT.items():
        if b-n/2 <= f < b+n/2: j = next(j for j, q in enumerate(ADEGAN) if q[2] == b); u = hal((f-b+n/2+.5)/n); x = ambil(K, j-1, f)*(1-u)+ambil(K, j, f)*u; break
    for b, n in POTONG.items():
        if b-n/2 <= f < b+n/2: u = hal((f-b+n/2+.5)/n); x = ambil(K, i, min(f, b-1))*(1-u)+ambil(K, i, max(f, b))*u
    t = f/30; x = x.copy()
    if t < .5: x *= hal(t/.5)*.35+.65
    for a, z, s, uk, y in TEKS:
        if a <= t <= z:
            v = min(hal((t-a)/.6), hal((z-t)/.5)); g, b = cap(s, uk); y0 = int(y-g.shape[0]/2+10*(1-hal((t-a)/.7))); p = x[y0:y0+g.shape[0]]
            p *= 1-b*v; p += (255-p)*g*v
    return x.clip(0, 255).astype('u1')
if __name__ == '__main__':
    K = sys.argv[1]
    if sys.argv[2] == 'gambar': Image.fromarray(bingkai(K, int(sys.argv[3]))).save(sys.argv[4])
    else:
        su = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None; a, z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1799)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-']+(['-ss', str(a/30), '-i', su, '-c:a', 'aac', '-b:a', '256k', '-t', str((z-a+1)/30)] if su else [])+['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(a, z+1): p.stdin.write(bingkai(K, f).tobytes())
        p.stdin.close(); p.wait()
    if kurang: print('BELUM LENGKAP:', len(kurang), sorted(map(str, kurang))[:12])
