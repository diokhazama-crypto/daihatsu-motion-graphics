"""Daihatsu Gran Max Pick Up kartun HALUS (vektor kode, gaya DIO SERIES, dijiplak dari gambar referensi pengguna, tanpa logo).
    from aset_granmax2 import granmax
    granmax(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0, warna='putih', muatan=None)
x, y = titik tanah di bawah pusat mobil. s=1 -> 245 px per meter (sama dengan aset_ayla2 / aset_terios).
Dimensi asli: panjang 4,195 m, sumbu roda 2,65 m. arah=1 moncong ke KANAN, -1 ke KIRI.
muatan: None | 'kardus' (tumpukan kardus sembako) | fungsi f(c) digambar di bak (koordinat jiplakan, lantai bak y 318)."""
import math
import cairo
import aset_dasar as lib
from aset_dasar import hx, OUT
from aset_ayla2 import _p, _isi, _garis, _lg, _rg, _ars, _sopir, _teks, KACA, HIT, _tekan

WARNA = dict(putih=('#FFFFFF', '#F1F3F6', '#C6CCD5', '#8A929E'), silver=('#F7F8FA', '#CDD2D9', '#959CA7', '#5E646E'),
             hitam=('#6A707A', '#30343B', '#191B1F', '#0A0B0D'), merah=('#FF6A5E', '#E3161F', '#B00C14', '#6E050B'))
RD_D, RD_B, RY, RB, RV = 195, 1128, 628, 123, 76
KABIN = ([(12, 640, 1), (8, 520), (10, 450), (24, 392), (46, 330), (82, 290), (132, 256), (152, 248, 1), (240, 142), (330, 56),
          (382, 30), (480, 18), (604, 12, 1), (628, 14, 1), (632, 630, 1), (600, 638), (345, 642, 1)]
         + [q + (1,) if i in (0, 10) else q for i, q in enumerate(_ars(RD_D, RY, 160, 5, -185, 11))]
         + [(40, 642, 1)])
KACA_P = [(240, 254, 1), (300, 150), (352, 82), (380, 66), (556, 64, 1), (562, 80), (552, 206), (528, 232, 1), (262, 254, 1)]

def _velg_baja(c, cx, cy, sudut, lw):
    c.save(); c.translate(cx, cy)
    c.arc(0, 0, RB, 0, 2 * math.pi); c.set_source(_rg(0, 0, RB, [(0, hx('#2C2E33')), (.8, hx('#1B1C20')), (1, hx('#0E0F11'))]))
    c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()
    c.arc(0, 0, RB * .9, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(RB * .06); c.stroke()
    c.arc(0, 0, RV, 0, 2 * math.pi); c.set_source(_rg(-RV * .3, -RV * .3, RV * 1.3, [(0, hx('#F4F6F8')), (.6, hx('#C3C9D2')), (1, hx('#8A929E'))]))
    c.fill_preserve(); c.set_source_rgb(*hx('#5A616C')); c.set_line_width(4); c.stroke()
    c.arc(0, 0, RV * .62, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, .18); c.set_line_width(5); c.stroke()
    c.save(); c.rotate(sudut)
    for k in range(10):
        a = 2 * math.pi * k / 10; c.arc(RV * .78 * math.cos(a), RV * .78 * math.sin(a), RV * .07, 0, 2 * math.pi)
        c.set_source_rgb(*hx('#30343B')); c.fill()
    for k in range(5):
        a = 2 * math.pi * k / 5; c.arc(RV * .3 * math.cos(a), RV * .3 * math.sin(a), RV * .05, 0, 2 * math.pi)
        c.set_source_rgb(*hx('#4A505A')); c.fill()
    c.restore()
    c.arc(0, 0, RV * .2, 0, 2 * math.pi); c.set_source(_rg(-5, -5, RV * .25, [(0, hx('#5A616C')), (1, hx('#1E2126'))])); c.fill()
    c.restore()

def _kardus(c):
    for i, (x0, y0, w, h) in enumerate(((680, 200, 160, 118), (850, 210, 150, 108), (1010, 196, 170, 122), (1190, 214, 150, 104),
                                        (740, 96, 150, 104), (910, 104, 160, 106), (1090, 100, 150, 96))):
        _isi(c, [(x0, y0, 1), (x0 + w, y0, 1), (x0 + w, y0 + h, 1), (x0, y0 + h, 1)],
             _lg(0, y0, 0, y0 + h, [(0, hx('#E2B57A')), (1, hx('#B98A4E'))]), 5)
        _garis(c, [(x0 + w / 2, y0), (x0 + w / 2, y0 + h * .4)], 8, hx('#C8A06A'))
        _isi(c, [(x0 + 20, y0 + h * .5, 1), (x0 + w - 20, y0 + h * .5, 1), (x0 + w - 20, y0 + h * .5 + 22, 1), (x0 + 20, y0 + h * .5 + 22, 1)],
             hx('#D7141A') if i % 2 else hx('#2EAD6B'))

def _samping(c, t, warna, roda, sopir, cermin, muatan):
    W1, W2, W3, W4 = [hx(v) for v in WARNA.get(warna, WARNA['putih'])]
    lw = 9
    # kolong: rangka, tangki, roda belakang gelap
    _isi(c, [(640, 520, 1), (1300, 520, 1), (1300, 560, 1), (640, 560, 1)], hx('#1A1C20'))
    _isi(c, [(660, 556, 1), (1000, 556, 1), (990, 622, 1), (680, 622, 1)], _lg(0, 556, 0, 622, [(0, hx('#2A2D33')), (1, hx('#101113'))]), 4)
    c.save(); c.rectangle(980, 460, 300, 170); c.clip()
    c.arc(RD_B, RY, 160, 0, 2 * math.pi); c.set_source_rgb(*hx('#0D0E10')); c.fill(); c.restore()
    _isi(c, [(860, 500, 1), (912, 500, 1), (908, 612, 1), (896, 622), (880, 612, 1)], _lg(860, 0, 912, 0, [(0, hx('#E6E9EE')), (1, hx('#9AA1AB'))]), 4)
    # bak
    if muatan == 'kardus': _kardus(c)
    elif callable(muatan): muatan(c)
    _isi(c, [(634, 318, 1), (1440, 314, 1), (1440, 470, 1), (634, 472, 1)], _lg(0, 314, 0, 472, [(0, W1), (.5, W2), (1, W3)]), lw)
    _isi(c, [(634, 318, 1), (1440, 314, 1), (1440, 342, 1), (634, 346, 1)], _lg(0, 314, 0, 346, [(0, (1, 1, 1)), (1, W2)]), 4)
    for y0 in (368, 446): _garis(c, [(668, y0), (1404, y0 - 2)], 4, W3, .9)
    _garis(c, [(668, 372), (1404, 370)], 3, (1, 1, 1), .9)
    for x0 in (740, 926, 1126, 1326):
        _isi(c, [(x0 - 7, 344, 1), (x0 + 7, 344, 1), (x0 + 7, 368, 1), (x0 - 7, 368, 1)], _lg(x0 - 7, 0, x0 + 7, 0, [(0, W2), (1, W4)]), 3)
    for x0 in (634, 1412):
        _isi(c, [(x0, 312, 1), (x0 + 28, 312, 1), (x0 + 28, 474, 1), (x0, 474, 1)], _lg(x0, 0, x0 + 28, 0, [(0, W1), (1, W3)]), 5)
    _isi(c, [(634, 470, 1), (1440, 468, 1), (1440, 492, 1), (634, 494, 1)], _lg(0, 470, 0, 494, [(0, W2), (1, W4)]), 4)
    for x0 in (700, 880, 1060, 1240, 1340): _isi(c, [(x0, 492, 1), (x0 + 22, 492, 1), (x0 + 16, 512, 1), (x0 + 6, 512, 1)], W3, 3)
    _isi(c, [(1410, 492, 1), (1440, 492, 1), (1440, 520, 1), (1410, 520, 1)], W2, 4)
    _isi(c, [(640, 494, 1), (770, 494, 1), (770, 546, 1), (640, 546, 1)], _lg(0, 494, 0, 546, [(0, W1), (1, W3)]), 4)
    _isi(c, [(678, 500, 1), (746, 500, 1), (746, 530, 1), (678, 530, 1)], HIT)
    _isi(c, [(1250, 494, 1), (1282, 494, 1), (1300, 632, 1), (1268, 632, 1)], HIT, 3)                              # penahan lumpur
    # kabin
    c.save(); c.rectangle(-20, 380, 400, 270); c.clip()
    c.arc(RD_D, RY, 158, 0, 2 * math.pi); c.set_source_rgb(*hx('#0D0E10')); c.fill(); c.restore()
    _isi(c, KABIN, _lg(0, 10, 0, 640, [(0, W1), (.35, W2), (.75, W2), (.92, W3), (1, W4)]))
    c.save(); c.new_path(); _p(c, KABIN); c.clip()
    _isi(c, [(240, 280), (600, 270), (600, 300), (240, 312)], _lg(0, 270, 0, 312, [(0, (1, 1, 1, 0)), (.5, (1, 1, 1, .7)), (1, (1, 1, 1, 0))]))
    _isi(c, [(232, 470), (600, 450), (600, 640), (232, 640)], W4 + (.14,))
    _isi(c, [(0, 440), (70, 444), (64, 520), (48, 600), (54, 642), (0, 642)], _lg(0, 440, 0, 642, [(0, hx('#3A3E45')), (1, hx('#1A1C20'))]))   # bemper gelap
    _isi(c, [(616, 14), (632, 14), (632, 630), (616, 630)], W3 + (.6,))                                           # tepi belakang kabin
    c.restore()
    c.new_path(); _p(c, KABIN); c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    _garis(c, [(0, 442), (70, 444)], 4, OUT, .8)
    _isi(c, [(345, 626, 1), (600, 624, 1), (598, 650, 1), (400, 652, 1), (345, 646, 1)], HIT)                         # tangga bawah pintu
    # kaca
    _isi(c, [(232, 258, 1), (296, 144), (348, 74), (378, 56), (564, 56, 1), (572, 80), (560, 212), (532, 240, 1), (256, 262, 1)], HIT)
    _isi(c, [(152, 250, 1), (240, 144), (328, 58), (342, 64), (250, 160), (174, 252, 1)], _lg(0, 60, 0, 250, [(0, KACA[0]), (1, KACA[2])]))
    if sopir: _sopir(c, sopir, 440, 140, 1.05, t, True, KACA_P)
    _isi(c, KACA_P, _lg(0, 64, 0, 254, [(0, KACA[0] + (.92 if sopir else 1,)), (.6, KACA[1] + (.7 if sopir else 1,)), (1, KACA[2] + (.75 if sopir else 1,))]))
    c.save(); c.new_path(); _p(c, KACA_P); c.clip()
    for x0, w in ((330, 70), (450, 26)):
        c.new_path(); c.move_to(x0, 260); c.line_to(x0 + w, 260); c.line_to(x0 + w + 130, 60); c.line_to(x0 + 130, 60); c.close_path()
        c.set_source_rgba(1, 1, 1, .15); c.fill()
    c.restore()
    # garis pintu, gagang, spion
    for pts in ([(226, 262), (220, 400), (222, 620)], [(598, 30), (600, 616)], [(226, 618), (598, 616)]): _garis(c, pts, 4, OUT, .8)
    _isi(c, [(508, 298, 1), (570, 298, 1), (570, 318, 1), (508, 318, 1)], HIT, 3)
    _isi(c, [(514, 302, 1), (564, 302, 1), (564, 312, 1), (514, 312, 1)], hx('#4A4F58'))
    _isi(c, [(228, 236, 1), (258, 232, 1), (258, 250, 1), (228, 254, 1)], HIT)
    _isi(c, [(250, 176), (298, 168), (306, 204), (300, 238), (258, 246)], _lg(0, 168, 0, 246, [(0, hx('#4A4F58')), (1, hx('#15171B'))]), 5)
    # lampu depan & sein
    _isi(c, [(28, 372, 1), (112, 370, 1), (110, 410), (98, 440, 1), (30, 446, 1), (24, 410)],
         _lg(24, 370, 112, 446, [(0, hx('#F2F5FA')), (.5, hx('#B6C0CE')), (1, hx('#4A5260'))]), 5)
    _isi(c, [(50, 400), (78, 396), (80, 428), (52, 432)], hx('#FFA21A'))
    _garis(c, [(40, 386), (100, 382)], 4, (1, 1, 1), .9)
    for cx in (RD_D, RD_B): _velg_baja(c, cx, RY, roda, lw)


def granmax(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0.0, warna='putih', muatan=None, bayang=True):
    c.save(); c.translate(x, y)
    if bayang:
        c.save(); c.scale(1, .12); r = 1050 * s
        c.arc(0, 0, r * .55, 0, 2 * math.pi); c.set_source(_rg(0, 0, r * .55, [(0, (0, 0, 0, .45)), (.7, (0, 0, 0, .25)), (1, (0, 0, 0, 0))])); c.fill()
        c.restore()
    k = 245.0 / 342.0 * s; cermin = arah > 0
    c.scale(-k if cermin else k, k); c.translate(-725, -752)
    _tekan(c, lambda: _samping(c, t, warna, roda * (-1 if cermin else 1), sopir, cermin, muatan), 468, .80)   # tinggi asli 1,89 m
    c.restore()
