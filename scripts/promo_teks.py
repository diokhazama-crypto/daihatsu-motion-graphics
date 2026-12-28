"""Teks besar gaya acuan untuk promo: rata kiri, putih dan kuning, di atas gradasi gelap.
python scripts/promo_teks.py <gambar> <adegan> <detik> <hasil>"""
import sys, os, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W, H = 1080, 1920; K, P = (255, 214, 74), (255, 252, 242)
# adegan: [(muncul, hilang, teks, ukuran, warna)] waktu dalam adegan; baris bertumpuk dari atas
TEKS = dict(p1=[(0, 2.75, 'Nunggu', 128, P), (0, 2.75, 'tahun depan?', 128, K), (2.86, 9, 'SALAH', 196, K), (3.30, 9, 'BESAR!', 196, P)],
            p2=[(.12, 9, 'Saya Dio,', 104, P), (.75, 9, 'sales Daihatsu', 104, K)],
            p3=[(.2, 2.95, 'Dealer lagi', 100, P), (2.0, 2.95, 'kejar target!', 116, K), (3.1, 9, 'PROMO', 176, K), (3.45, 9, 'keluar semua', 100, P)],
            p4=[(.15, 9, 'Yang untung?', 104, P), (1.15, 9, 'KAMU!', 190, K)],
            p5=[(.25, 9, 'Potongan', 100, P), (1.42, 9, 'Rp10 juta', 150, K), (1.75, 9, 'Simulasi, bukan harga resmi', 40, P)],
            p6=[(.3, 4.55, 'Cicilan 2,5 juta', 100, P), (2.4, 4.55, '= 4 bulan cicilan', 108, K), (2.8, 4.55, 'Simulasi: 10 juta ÷ 2,5 juta', 40, P), (4.85, 9, '4 BULAN!', 184, K)],
            p7=[(.25, 3.1, 'Bayangin...', 104, P), (2.2, 3.1, 'hujan deras', 116, K), (3.4, 9, 'Yang lain', 100, P), (3.75, 9, 'neduh', 150, K)],
            p8=[(.15, 2.45, 'Kamu?', 150, K), (.85, 2.45, 'Di mobil baru', 100, P), (2.7, 5.05, 'Adem.', 130, K), (3.5, 5.05, 'Musik nyala.', 104, P), (5.2, 9, 'Anak tidur', 104, P), (5.7, 9, 'pulas', 140, K)],
            p9=[(.2, 2.35, 'Tahun depan', 104, P), (1.2, 2.35, 'masih ada promo?', 104, K), (2.5, 9, 'BELUM', 176, K), (2.75, 9, 'TENTU', 176, P)],
            p10=[(.3, 2.35, 'Tinggal', 104, P), (1.2, 2.35, 'hitungan hari', 124, K), (5.24, 9, 'SELESAI!', 176, K)],
            p11=[(.1, 9, 'Ayla, Sigra,', 110, P), (.8, 9, 'atau Rocky?', 124, K), (2.4, 9, 'Tulis di komentar', 72, P)],
            p12=[(1.5, 3.55, '“Mas, saya ambil', 88, P), (1.8, 3.55, 'yang ini!”', 112, K), (3.75, 9, 'Lah... Ibu', 110, P), (4.4, 9, 'dari tadi di situ?', 104, K)])
@lru_cache(64)
def f(u, w=800): return ImageFont.truetype(f'{A}/blender/fonts/Inter-{w}.ttf', u)
@lru_cache(1)
def gradasi():
    y = np.linspace(0, 1, H)[:, None]; a = np.clip(1-y/.40, 0, 1)**1.15*.80; b = np.clip((y-.80)/.20, 0, 1)*.30; x = np.zeros((H, W, 4), 'u1'); x[..., :3] = (10, 36, 44); x[..., 3] = ((a+b)*255*np.ones((1, W))).astype('u1'); return Image.fromarray(x, 'RGBA')
@lru_cache(1)
def lencana():
    im = Image.new('RGBA', (430, 76), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a, b = 'Dio', 'Daihatsu'; F = f(38); wa, wb = d.textlength(a, F), d.textlength(b, F); d.rounded_rectangle((0, 0, 30+wa+14+wb+34, 70), 18, (12, 12, 14, 255)); d.rounded_rectangle((30+wa+10, 7, 30+wa+14+wb+26, 63), 13, (222, 18, 44, 255)); d.text((22, 12), a, P, F); d.text((30+wa+18, 12), b, P, F); return im
def pasang(im, n, t):
    im = im.convert('RGBA'); im.alpha_composite(gradasi()); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); B = [q for q in TEKS.get(n, []) if q[0] <= t < q[1]+.18]; kel = {}
    for q in TEKS.get(n, []): kel.setdefault(q[1], []).append(q)
    for akhir, Q in kel.items():
        y = 205
        for a, b, s, u, c in Q:
            if a <= t < b+.18:
                m = min(1, (t-a)/.16); k = min(1, max(0, 1-(t-b)/.18)); z = 1+.22*(1-m)**2 if u >= 140 else 1; F = f(max(8, round(u*z)), 900 if u >= 110 else 800); al = int(255*m*k); dy = 0 if u >= 140 else 18*(1-m)**2
                d.text((70, y+dy+u*.5), s, (*c, al), F, anchor='lm', stroke_width=max(2, u//26), stroke_fill=(8, 28, 36, int(al*.85)))
            y += u*1.13 if u > 60 else u*1.5
    im.alpha_composite(L); im.alpha_composite(lencana(), (70, 1492)); return im.convert('RGB')
if __name__ == '__main__': pasang(Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS), sys.argv[2], float(sys.argv[3])).save(sys.argv[4], quality=93)
