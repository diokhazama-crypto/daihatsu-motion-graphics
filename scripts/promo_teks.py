"""Teks promo yang ikut kejadian adegan: tiap huruf bergerak sendiri (terlempar, jatuh memantul, melesat dari jari, dihitung naik, pecah saat ditabrak).
python scripts/promo_teks.py <gambar> <adegan> <detik> <hasil>"""
import sys, os, math, random, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W, H = 1080, 1920; K, P, M = (255, 214, 74), (255, 252, 242), (255, 92, 74); S, C, pi = math.sin, math.cos, math.pi
# (muncul, hilang, teks, ukuran, warna, masuk, keluar); waktu dalam adegan, mengikuti suara
TEKS = dict(p1=[(0, 2.86, 'Nunggu', 128, P, 'ada', 'pecah'), (0, 2.86, 'tahun depan?', 128, K, 'ada', 'pecah'), (2.90, 9, 'SALAH', 200, K, 'hantam', ''), (3.30, 9, 'BESAR!', 200, P, 'hantam', '')],
            p2=[(.12, 9, 'Saya Dio,', 104, P, 'lompat', ''), (.75, 9, 'sales Daihatsu', 104, K, 'lompat', '')],
            p3=[(.2, 2.95, 'Dealer lagi', 100, P, 'geser', 'terbang'), (2.0, 2.95, 'kejar target!', 116, K, 'kejar', 'terbang'), (3.1, 9, 'PROMO', 186, K, 'jatuh', ''), (3.45, 9, 'keluar semua', 100, P, 'lompat', '')],
            p4=[(.15, 9, 'Yang untung?', 104, P, 'geser', ''), (1.05, 9, 'KAMU!', 210, K, 'tunjuk', '')],
            p5=[(.25, 9, 'Potongan', 100, P, 'lompat', ''), (.55, 9, '#Rp10 juta', 150, K, 'hitung', ''), (1.75, 9, 'Simulasi, bukan harga resmi', 40, P, 'pudar', '')],
            p6=[(.3, 2.35, 'Cicilan', 104, P, 'geser', 'terbang'), (.9, 2.35, '2,5 juta', 150, K, 'lompat', 'terbang'), (2.4, 4.92, '= 4 bulan cicilan', 108, K, 'lompat', 'pecah'), (2.8, 4.92, 'Simulasi: 10 juta ÷ 2,5 juta', 40, P, 'pudar', 'pudar'), *((a, b, c, 250, P, 'hantam', '', 400) for a, b, c in ((3.0, 3.64, '1'), (3.64, 4.28, '2'), (4.28, 4.92, '3'))), (4.92, 9, '4 BULAN!', 190, K, 'hantam', '')],
            p7=[(.25, 3.1, 'Bayangin...', 104, P, 'lompat', 'luntur'), (2.2, 3.1, 'hujan deras', 116, K, 'tetes', 'luntur'), (3.4, 9, 'Yang lain', 100, P, 'geser', ''), (3.75, 9, 'neduh', 150, K, 'tetes', '')],
            p8=[(.15, 2.45, 'Kamu?', 150, K, 'hantam', 'terbang'), (.85, 2.45, 'Di mobil baru', 100, P, 'geser', 'terbang'), (2.7, 5.05, 'Adem.', 130, K, 'pudar', 'pudar'), (3.5, 5.05, 'Musik nyala.', 104, P, 'joget', 'pudar'), (5.2, 9, 'Anak tidur', 104, P, 'pudar', ''), (5.7, 9, 'pulas', 140, K, 'napas', '')],
            p9=[(.2, 2.35, 'Tahun depan', 104, P, 'geser', 'terbang'), (1.2, 2.35, 'masih ada promo?', 104, K, 'lompat', 'terbang'), (2.5, 9, 'BELUM', 186, K, 'hantam', ''), (2.75, 9, 'TENTU', 186, P, 'hantam', '')],
            p10=[(.3, 2.35, 'Tinggal', 104, P, 'geser', 'terbang'), (1.2, 2.35, 'hitungan hari', 124, K, 'lompat', 'terbang'), (5.24, 9, 'SELESAI!', 186, K, 'ledak', '')],
            p11=[(.35, 9, 'Kamu mau', 76, P, 'geser', ''), (1.2, 9, 'Ayla, Sigra,', 110, P, 'kejar', ''), (2.35, 9, 'atau Rocky?', 124, K, 'kejar', ''), (3.55, 9, 'Tulis di komentar', 76, P, 'joget', '')],
            p12=[(1.45, 3.5, '“Mas, saya ambil', 88, P, 'lompat', 'terbang'), (2.3, 3.5, 'yang ini!”', 112, K, 'tunjuk', 'terbang'), (3.62, 9, 'Lah... Ibu', 110, P, 'gemetar', ''), (4.4, 9, 'dari tadi di situ?', 104, K, 'gemetar', '')])
ASAL = dict(p4=(760, 1360), p12=(800, 1180))                                              # titik jari di layar
@lru_cache(64)
def f(u, w=800): return ImageFont.truetype(f'{A}/blender/fonts/Inter-{w}.ttf', u)
@lru_cache(1)
def gradasi():
    y = np.linspace(0, 1, H)[:, None]; a = np.clip(1-y/.40, 0, 1)**1.3*.52; b = np.clip((y-.80)/.20, 0, 1)*.12; x = np.zeros((H, W, 4), 'u1'); x[..., :3] = (10, 36, 44); x[..., 3] = ((a+b)*255*np.ones((1, W))).astype('u1'); return Image.fromarray(x, 'RGBA')
@lru_cache(600)
def huruf(c, u, w, warna):
    F = f(u, w); s = max(2, u//22); q = int(u*1.7); im = Image.new('RGBA', (q, q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); g = (8, 28, 36, 255); o = max(2, u//18)
    d.text((q/2+o*.4, q/2+o), c, g, F, anchor='mm' if False else 'ms', stroke_width=s, stroke_fill=g); d.text((q/2, q/2), c, (*warna, 255), F, anchor='ms', stroke_width=s, stroke_fill=g); return im
def pegas(u): return 1-math.exp(-6.5*u)*C(11*u) if u > 0 else 0                                  # masuk lalu memantul kecil
def pantul(u):
    if u < .55: return (u/.55)**2
    if u < .82: return 1-.16*(1-((u-.685)/.135)**2)
    return 1-.04*max(0, 1-((u-.91)/.09)**2) if u < 1 else 1
def pasang(im, n, t):
    im = im.convert('RGBA'); im.alpha_composite(gradasi()); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); kel = {}
    for q in TEKS.get(n, []): kel.setdefault((q[1], len(q) > 7), []).append(q)
    for akhir, Q in kel.items():
        y = Q[0][7] if len(Q[0]) > 7 else 205
        for a, b, s, u, c, msk, klr in (q[:7] for q in Q):
            y0 = y+u*.86; y += u*1.13 if u > 60 else u*1.5
            if t < a or t > b+.75 or (t > b and not klr): continue
            w = 900 if u >= 110 else 800; F = f(u, w)
            if s[0] == '#': v = min(1, (t-a)/.87); s = f'Rp{round(10*(1-(1-v)**2.2), 1 if v < 1 else 0):g} juta'.replace('.', ','); u_ = 1+.10*max(0, 1-abs(t-a-.92)/.14)
            x = 70; R = random.Random(s); N = len(s); klr_ = t > b
            for i, h in enumerate(s):
                l = F.getlength(s[:i+1])-F.getlength(s[:i]); cx, cy = x+l/2, y0; x += l
                r1, r2, r3 = (R.uniform(-1, 1) for _ in range(3)); k, rot, al = 1.0, 0.0, 1.0
                if h == ' ': continue
                e = t-a-i*.030; v = max(0, e)
                if msk != 'ada' and e < 0 and msk not in ('hantam', 'hitung', 'tunjuk', 'ledak', 'kejar', 'pudar'): continue
                if msk == 'lompat': q = pegas(v/.62); cy += (1-q)*u*1.1; k = .35+.65*q; rot = (1-q)*r1*30; al = min(1, v/.07)
                elif msk == 'geser': q = 1-(1-min(1, v/.34))**3; cx -= (1-q)*300; al = min(1, v/.12); rot = (1-q)*12
                elif msk == 'kejar': v = t-a-i*.012; q = pegas(max(0, v)/.75); cx += -(1-q)*900; rot = -(1-min(1, max(0, v)/.4))*20; al = 1 if v > 0 else 0
                elif msk == 'jatuh': v = t-a-i*.055; q = pantul(min(1, max(0, v)/.55)); cy -= (1-q)*620; rot = (1-q)*r1*50; al = 1 if v > 0 else 0
                elif msk == 'hantam':
                    v = t-a; q = min(1, v/.11); k = 1+2.0*(1-q)**2; cx = 70+(cx-70)*k; al = min(1, v/.05); g_ = 20*math.exp(-9*max(0, v-.11))*(v > .10); cx += g_*S(70*v+i); cy += g_*C(83*v+2*i); rot = g_*.35*S(60*v+i*2)
                elif msk == 'tunjuk': v = t-a-i*.035; q = 1-(1-min(1, max(0, v)/.26))**2.4; ox, oy = ASAL.get(n, (540, 1200)); d_ = pegas(max(0, v-.24)/.5) if v > .24 else 0; cx = ox+(cx-ox)*q; cy = oy+(cy-oy)*q-120*S(pi*q); k = .10+.90*q+(.10*(1-d_) if v > .24 else 0); rot = (1-q)*-160; al = 1 if v > 0 else 0
                elif msk == 'ledak': v = t-a; q = pegas(v/.55); mx, my = 70+F.getlength(s)/2, y0-u*.3; cx = mx+(cx-mx)*q; cy = my+(cy-my)*q; k = .1+.9*q; rot = (1-min(1, v/.3))*r1*160; k *= 1+.03*S(9*v+i)
                elif msk == 'hitung': k = u_; al = min(1, (t-a)/.1); cy += (6*S(t*55+i*2) if t-a < .87 else 0); cx = 70+(cx-70)*k
                elif msk == 'tetes': q = pegas(v/.6); cy -= (1-q)*260; al = min(1, v/.06); cy += 5*S(4.5*t+i*.9)
                elif msk == 'pudar': al = min(1, max(0, v)/.35); cy += 14*(1-al)
                elif msk == 'napas': al = min(1, v/.3); k = 1+.045*S(2.4*t-i*.35); cy += 7*S(2.4*t-i*.35)
                elif msk == 'joget': q = pegas(v/.5); al = min(1, v/.08); k = .4+.6*q; cy -= abs(S(6.6*t+i*.55))*u*.10; rot = 6*S(6.6*t+i*.55)
                elif msk == 'gemetar': q = pegas(v/.45); al = min(1, v/.06); k = .5+.5*q; g_ = max(0, 1-v/.9)*7; cx += g_*S(61*t+i*3); cy += g_*C(53*t+i*2)
                if klr_ and klr:
                    z = t-b
                    if klr == 'pecah': cx += r1*520*z+(cx-540)*1.5*z; cy += -(520+260*r2)*z+1900*z*z; rot += r3*520*z; al = max(0, 1-max(0, z-.5)/.25)
                    elif klr == 'terbang': z = max(0, z-i*.008); q = min(1, z/.24); cy -= 170*q*q; al = 1-q; rot += 10*q*r1
                    elif klr == 'luntur': z = max(0, z-.05*abs(r1)); q = min(1, z/.30); cy += 260*q*q; al = 1-q
                    else: al = max(0, 1-z/.2)
                if al <= .01 or k < .03: continue
                g = huruf(h, u, w, c)
                if abs(k-1) > .004: g = g.resize((max(2, round(g.width*k)),)*2, Image.BICUBIC)
                if abs(rot) > .25: g = g.rotate(rot, Image.BICUBIC)
                if al < .995: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda p: int(p*al)))
                px, py = round(cx-g.width/2), round(cy-g.height/2); lx, ly = max(0, -px), max(0, -py)
                if px < W and py < H and lx < g.width and ly < g.height: L.alpha_composite(g, (px+lx, py+ly), (lx, ly))
    im.alpha_composite(L); return im.convert('RGB')
if __name__ == '__main__': pasang(Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS), sys.argv[2], float(sys.argv[3])).save(sys.argv[4], quality=93)
