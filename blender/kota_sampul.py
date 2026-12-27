"""Gambar sampul TikTok "Kota Tanpa Mobil Bensin".  python kota_sampul.py <keluar.png> [skala] [sampel]"""
import sys, os; K_ = sys.argv[1:]; sys.argv = ['x']
from kota_gerak import *
mulai('jln'); isi(0, -2)
D = Tokoh('dio', (0, -3.1, 0), 6, K); B = pasang_toa(D)
k = dict(HH, **TURUN, mata='lebar', alis=-.9, naik=8, kepala_rot=(-3, 6, 8), lirik=(5, 1), condong=(-3, 0, -3), keringat=3, ki=(-.36, -.36, 1.12), siku_ki=(-1, .1, -.6), bentuk_ki='buka')
aksi(D, k, 0, [('i', 1)], mata=False); ikut_toa(B, k)
for i, (c, x, y, r) in enumerate((('rol', -1.55, -1.5, 32), ('sopir', 1.55, -1.5, -32), ('kakek', -.98, .1, 14), ('wali', .85, -.1, -14), ('keriting', -2.35, .4, 32), ('peci', 2.35, .4, -32))):
    T = Sopir((x, y, 0), r, K) if c == 'sopir' else Kakek((x, y, 0), r, K) if c in ('kakek', 'peci') else walikota((x, y, 0), r, K) if c == 'wali' else Emak(c, (x, y, 0), r, K)
    G = pasang_toa(T) if i < 2 else None; s = -1 if x < 0 else 1
    q = dict(HH, alis=-1, condong=(7, 0, 0), kepala_rot=(-2, 0, 0), ki=(-.42, -.16, 1.76), siku_ki=(-1, .1, .1), ka=(.42, -.16, 1.70), siku_ka=(1, .1, .1), bentuk_ki='kepal', bentuk_ka='kepal')
    if G: q.update(PEGANG)
    aksi(T, q, 0, [('teriak', 1)], i, mata=False); G and ikut_toa(G, q)
sk = float(K_[1]) if len(K_) > 1 else 1; kam((0, 0, 2.85), 7.4, 8)
render(os.path.abspath(K_[0]), round(1080*sk), round(1920*sk), int(K_[2]) if len(K_) > 2 else 48)
