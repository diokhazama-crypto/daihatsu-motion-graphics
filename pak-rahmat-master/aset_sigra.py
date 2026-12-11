"""Daihatsu Sigra kartun HALUS (vektor kode, gaya DIO SERIES, dijiplak dari gambar referensi pengguna, tanpa logo merek).
    from aset_sigra import sigra
    sigra(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0, warna='marun')
x, y = titik tanah di bawah pusat mobil. s=1 -> 245 px per meter (skala sama dengan Ayla/Terios/Gran Max).
Dimensi asli: panjang 4,110 m, tinggi 1,600 m, sumbu roda 2,525 m (Ayla 3,66 < Sigra 4,11 < Gran Max 4,195 < Terios 4,435).
arah=1 moncong ke KANAN layar, -1 ke KIRI. warna: marun/merah/putih/silver/hitam/abu."""
import math
import cairo
import aset_dasar as lib
from aset_dasar import hx, OUT
from aset_ayla2 import _p, _isi, _garis, _lg, _rg, _ars, _sopir, KACA, HIT, _tekan

WARNA = dict(marun=('#C8344A', '#8E1428', '#6A0C1C', '#3E0510'), merah=('#FF6A5E', '#E3161F', '#B00C14', '#6E050B'),
             putih=('#FFFFFF', '#F1F3F6', '#C6CCD5', '#8A929E'), silver=('#F7F8FA', '#CDD2D9', '#959CA7', '#5E646E'),
             hitam=('#6A707A', '#30343B', '#191B1F', '#0A0B0D'), abu=('#B8BEC8', '#7E8691', '#565D68', '#2E333A'))

RD_D, RD_B, RY, RB, RV = 355, 1510, 668, 138, 98          # roda depan/belakang (jiplakan 2x), tanah y 806
BODI = ([(48, 694, 1), (38, 640), (40, 560), (52, 480), (72, 420), (104, 376), (150, 344), (230, 318), (330, 292), (420, 274), (462, 266, 1),
         (560, 192), (650, 134), (760, 88), (900, 62), (1100, 48), (1400, 40), (1560, 32, 1), (1600, 14), (1640, 8, 1), (1660, 26, 1),
         (1790, 44, 1), (1798, 58, 1), (1742, 102, 1), (1772, 160), (1810, 222), (1840, 268), (1854, 330), (1862, 430), (1864, 530),
         (1862, 610), (1852, 648), (1836, 668, 1), (1690, 672, 1)]
        + [q + (1,) if i in (0, 10) else q for i, q in enumerate(_ars(RD_B, RY, 166, 4, -184, 11))]
        + [(1340, 664, 1), (525, 668, 1)]
        + [q + (1,) if i in (0, 10) else q for i, q in enumerate(_ars(RD_D, RY, 166, 4, -184, 11))]
        + [(150, 694)])
DLO = [(540, 330, 1), (620, 250), (700, 178), (790, 110), (900, 86), (1100, 74), (1400, 74, 1), (1560, 76), (1700, 104, 1), (1716, 126, 1),
       (1610, 262, 1), (1300, 272), (1000, 290), (560, 334, 1)]
KACA_D = [(640, 312, 1), (700, 232), (780, 160), (880, 118), (1000, 108, 1), (1004, 296, 1)]
KACA_B = [(1068, 106, 1), (1300, 104, 1), (1306, 266, 1), (1068, 288, 1)]
KACA_C = [(1326, 104, 1), (1396, 104, 1), (1430, 262, 1), (1328, 266, 1)]
KACA_Q = [(1418, 100, 1), (1660, 112, 1), (1690, 130), (1594, 256, 1), (1450, 262, 1)]

def _velg_s(c, cx, cy, sudut, lw):
    """ban + velg 10 palang melengkung (silver + celah hitam) seperti referensi."""
    c.save(); c.translate(cx, cy)
    c.arc(0, 0, RB, 0, 2 * math.pi); c.set_source(_rg(0, 0, RB, [(0, hx('#2C2E33')), (.8, hx('#1B1C20')), (1, hx('#0E0F11'))]))
    c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()
    c.arc(0, 0, RB * .9, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(RB * .06); c.stroke()
    c.arc(0, 0, RV, 0, 2 * math.pi); c.set_source(_rg(0, 0, RV, [(0, hx('#2A2D33')), (1, hx('#141619'))])); c.fill()
    c.save(); c.rotate(sudut)
    for k in range(10):
        c.save(); c.rotate(2 * math.pi * k / 10)
        c.new_path(); c.move_to(-RV * .07, -RV * .22); c.curve_to(-RV * .02, -RV * .55, RV * .16, -RV * .8, RV * .3, -RV * .95)
        c.line_to(RV * .12, -RV * .98); c.curve_to(RV * .02, -RV * .8, -RV * .14, -RV * .52, -RV * .19, -RV * .2); c.close_path()
        c.set_source(_lg(0, -RV, 0, 0, [(0, hx('#F4F6F8')), (.6, hx('#C2C8D1')), (1, hx('#8A929E'))])); c.fill()
        c.restore()
    c.restore()
    c.arc(0, 0, RV, 0, 2 * math.pi); c.set_source_rgb(*hx('#C9CFD7')); c.set_line_width(RV * .06); c.stroke()
    c.arc(0, 0, RV * .24, 0, 2 * math.pi); c.set_source(_lg(-RV * .2, -RV * .2, RV * .2, RV * .2, [(0, (1, 1, 1)), (.5, hx('#B9C0CA')), (1, hx('#6E7682'))]))
    c.fill_preserve(); c.set_source_rgb(*hx('#4A505A')); c.set_line_width(RV * .03); c.stroke()
    c.arc(0, 0, RV * .1, 0, 2 * math.pi); c.set_source_rgb(*hx('#C3101A')); c.fill()
    c.restore()

def _samping(c, t, warna, roda, sopir, cermin):
    W1, W2, W3, W4 = [hx(v) for v in WARNA.get(warna, WARNA['marun'])]
    lw = 9
    for cx in (RD_D, RD_B):                                             # rumah roda gelap
        c.save(); c.rectangle(cx - 220, 470, 440, 205); c.clip()
        c.arc(cx, RY, 162, 0, 2 * math.pi); c.set_source_rgb(*hx('#0D0E10')); c.fill(); c.restore()
    # bodi
    _isi(c, BODI, _lg(0, 40, 0, 690, [(0, W1), (.3, W2), (.62, W2), (.85, W3), (1, W4)]))
    c.save(); c.new_path(); _p(c, BODI); c.clip()
    _isi(c, [(200, 470), (700, 440), (1300, 470), (1700, 520), (1700, 600), (1300, 560), (700, 520), (200, 560)],
         _lg(0, 440, 0, 600, [(0, W4 + (0,)), (.5, W4 + (.28,)), (1, W4 + (0,))]))                              # lekukan samping
    _isi(c, [(300, 360), (900, 330), (1500, 290), (1800, 268), (1800, 292), (1500, 318), (900, 362), (300, 392)],
         _lg(0, 280, 0, 390, [(0, (1, 1, 1, 0)), (.5, (1, 1, 1, .32)), (1, (1, 1, 1, 0))]))                   # kilap bahu
    _isi(c, [(560, 420), (1000, 395), (1450, 360), (1460, 380), (1000, 420), (560, 446)], (1, 1, 1, .12))
    _garis(c, [(430, 338), (900, 318), (1400, 290), (1760, 268)], 3.5, W4, .55)                               # garis karakter
    _garis(c, [(240, 470), (700, 450), (1200, 470), (1500, 510)], 3, W4, .35)
    c.restore()
    c.new_path(); _p(c, BODI); c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # bemper bawah & rok samping
    _isi(c, [(530, 640, 1), (1340, 636, 1), (1340, 664, 1), (530, 668, 1)], _lg(0, 636, 0, 668, [(0, W3), (1, W4)]), lw * .5)
    _garis(c, [(560, 650), (1320, 646)], 3, (1, 1, 1), .25)
    _isi(c, [(1820, 600, 1), (1862, 596, 1), (1858, 640, 1), (1830, 646, 1)], _lg(0, 596, 0, 646, [(0, (1, 1, 1)), (1, hx('#9AA1AB'))]), 4)
    # kaca (bingkai hitam) + sopir
    _isi(c, DLO, HIT)
    if sopir: _sopir(c, sopir, 830, 196, 1.15, t, True, KACA_D)
    for kc in (KACA_D, KACA_B, KACA_C, KACA_Q):
        _isi(c, kc, _lg(0, 100, 0, 300, [(0, KACA[0] + (.9 if (sopir and kc is KACA_D) else 1,)), (.6, KACA[1] + (.7 if (sopir and kc is KACA_D) else 1,)),
                                         (1, KACA[2] + (.75 if (sopir and kc is KACA_D) else 1,))]))
    c.save(); c.new_path(); _p(c, DLO); c.clip()
    for x0, w in ((650, 80), (820, 26), (1100, 90), (1250, 26), (1480, 70)):
        c.new_path(); c.move_to(x0, 330); c.line_to(x0 + w, 330); c.line_to(x0 + w + 150, 80); c.line_to(x0 + 150, 80); c.close_path()
        c.set_source_rgba(1, 1, 1, .13); c.fill()
    c.restore()
    _garis(c, [(560, 334), (1000, 290), (1300, 272), (1610, 262)], 5, HIT)
    _isi(c, [(760, 92, 1), (1400, 70, 1), (1404, 82, 1), (770, 104, 1)], (0, 0, 0, .5))                            # talang
    # garis pintu & gagang, tutup bensin
    for pts in ([(548, 332), (536, 460), (548, 640)], [(1028, 290), (1022, 470), (1030, 640)],
                [(1446, 262), (1482, 340), (1474, 440), (1400, 560), (1350, 638)]):
        _garis(c, pts, 4, OUT, .8)
    for x0, y0 in ((890, 356), (1360, 316)):
        _isi(c, [(x0 - 8, y0 + 4, 1), (x0 + 100, y0, 1), (x0 + 100, y0 + 18, 1), (x0 - 8, y0 + 22, 1)], W4 + (.45,))
        _isi(c, [(x0, y0, 1), (x0 + 92, y0 - 4, 1), (x0 + 100, y0 + 4), (x0 + 92, y0 + 14, 1), (x0, y0 + 18, 1), (x0 - 8, y0 + 9)],
             _lg(0, y0, 0, y0 + 18, [(0, W1), (1, W3)]), 3.5)
    _isi(c, [(1534, 336, 1), (1616, 332, 1), (1622, 404, 1), (1540, 410, 1)], (0, 0, 0, 0), 3)
    # spion hitam + sein oranye
    _isi(c, [(560, 312, 1), (600, 302, 1), (604, 326, 1), (562, 330, 1)], HIT, 4)
    _isi(c, [(566, 300), (572, 256), (604, 240), (660, 240), (676, 262), (672, 294), (610, 304)],
         _lg(0, 240, 0, 304, [(0, hx('#4A4F58')), (1, hx('#15171B'))]), 5)
    _garis(c, [(600, 290), (668, 284)], 6, hx('#FFA21A'), .95)
    # lampu depan, DRL, grill & lampu kabut, lampu belakang
    _isi(c, [(80, 432, 1), (110, 398), (200, 358), (306, 336, 1), (262, 372), (200, 418), (130, 448), (86, 458, 1)],
         _lg(80, 340, 300, 460, [(0, hx('#E9EEF5')), (.5, hx('#8C96A6')), (1, hx('#2A3038'))]), 5)
    _garis(c, [(100, 446), (180, 420), (260, 370)], 4, (1, 1, 1), .95)
    _isi(c, [(42, 430, 1), (78, 438, 1), (74, 470, 1), (44, 470, 1)], hx('#C3101A'), 3)                          # aksen merah grill
    _isi(c, [(40, 480, 1), (66, 476, 1), (70, 600, 1), (44, 600, 1)], HIT, 4)
    _isi(c, [(92, 520, 1), (126, 512, 1), (138, 640, 1), (100, 648, 1)], HIT, 4)
    c.arc(116, 600, 14, 0, 2 * math.pi); c.set_source(_rg(116, 600, 14, [(0, (1, 1, .9)), (1, hx('#B9A86A'))])); c.fill()
    _isi(c, [(1752, 268, 1), (1820, 252), (1846, 282), (1852, 340), (1844, 388, 1), (1822, 390), (1796, 330)],
         _lg(1750, 250, 1852, 390, [(0, hx('#FF4A4A')), (.5, hx('#C3101A')), (1, hx('#6E050B'))]), 5)
    _isi(c, [(1828, 346, 1), (1850, 344, 1), (1848, 380, 1), (1830, 382, 1)], hx('#FFB347'))
    _garis(c, [(1770, 280), (1830, 266)], 4, (1, 1, 1), .5)
    _isi(c, [(1700, 20, 1), (1760, 30, 1), (1756, 40, 1), (1700, 32, 1)], hx('#C3101A'))                         # lampu rem spoiler
    for cx in (RD_D, RD_B): _velg_s(c, cx, RY, roda, lw)


def sigra(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0.0, warna='marun', bayang=True):
    c.save(); c.translate(x, y)
    if bayang:
        c.save(); c.scale(1, .12); r = 1030 * s
        c.arc(0, 0, r * .55, 0, 2 * math.pi); c.set_source(_rg(0, 0, r * .55, [(0, (0, 0, 0, .45)), (.7, (0, 0, 0, .25)), (1, (0, 0, 0, 0))])); c.fill()
        c.restore()
    k = 245.0 / 443.0 * s; cermin = arah > 0                      # panjang asli 4,110 m
    c.scale(-k if cermin else k, k); c.translate(-952, -806)
    _tekan(c, lambda: _samping(c, t, warna, roda * (-1 if cermin else 1), sopir, cermin), 470, .82)   # tinggi asli 1,60 m
    c.restore()
