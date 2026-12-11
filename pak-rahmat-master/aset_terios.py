"""Daihatsu Terios kartun HALUS (vektor kode, gaya DIO SERIES, dijiplak dari gambar referensi pengguna, tanpa logo merek).
    from aset_terios import terios
    terios(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0, warna='putih')
x, y = titik tanah di bawah pusat mobil. s=1 -> 245 px per meter (sama dengan aset_ayla2: Ayla & Terios bisa disandingkan).
Dimensi asli: panjang 4,435 m, tinggi 1,705 m, sumbu roda 2,685 m. arah=1 moncong ke KANAN layar, -1 ke KIRI."""
import math
import cairo
import aset_dasar as lib
from aset_dasar import hx, OUT
from aset_ayla2 import _p, _isi, _garis, _lg, _rg, _ars, _sopir, KACA, HIT, _tekan

WARNA = dict(putih=('#FFFFFF', '#F1F3F6', '#C6CCD5', '#8A929E'), merah=('#FF6A5E', '#E3161F', '#B00C14', '#6E050B'),
             hitam=('#6A707A', '#30343B', '#191B1F', '#0A0B0D'), silver=('#F7F8FA', '#CDD2D9', '#959CA7', '#5E646E'),
             abu=('#B8BEC8', '#7E8691', '#565D68', '#2E333A'))
KLADING = hx('#1E2024')

RD_D, RD_B, RY, RB, RV = 282, 1240, 590, 125, 90           # roda depan/belakang (jiplakan 2x), tanah y 715
BODI = ([(26, 612, 1), (18, 560), (18, 470), (26, 410), (42, 356), (70, 330), (150, 296), (300, 264), (430, 250, 1),
         (530, 176), (640, 116), (720, 96), (850, 86), (1050, 80), (1300, 74), (1372, 84, 1), (1472, 104, 1), (1466, 122, 1),
         (1495, 150), (1515, 205), (1534, 252), (1546, 330), (1552, 410), (1556, 480), (1552, 560), (1540, 596, 1), (1440, 604, 1)]
        + [q + (1,) if i in (0, 10) else q for i, q in enumerate(_ars(RD_B, RY, 172, 8, -188, 11))]
        + [(1060, 600, 1), (470, 604, 1)]
        + [q + (1,) if i in (0, 10) else q for i, q in enumerate(_ars(RD_D, RY, 172, 8, -188, 11))]
        + [(100, 612)])
KACA_T = [(474, 274, 1), (540, 210), (640, 152), (724, 116, 1), (1126, 104, 1), (1172, 114), (1408, 192, 1), (1398, 206, 1),
          (1200, 240), (820, 262), (474, 286, 1)]

def _velg_t(c, cx, cy, sudut, lw):
    """velg 5 palang melengkung dua warna (hitam + silver) seperti referensi."""
    c.save(); c.translate(cx, cy)
    c.arc(0, 0, RB, 0, 2 * math.pi); c.set_source(_rg(0, 0, RB, [(0, hx('#2C2E33')), (.8, hx('#1B1C20')), (1, hx('#0E0F11'))]))
    c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()
    c.arc(0, 0, RB * .9, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(RB * .06); c.stroke()
    c.arc(0, 0, RV, 0, 2 * math.pi); c.set_source(_rg(0, 0, RV, [(0, hx('#3B3F47')), (1, hx('#1E2126'))])); c.fill()
    c.save(); c.rotate(sudut)
    for k in range(5):
        c.save(); c.rotate(2 * math.pi * k / 5)
        c.new_path(); c.move_to(-RV * .1, -RV * .2); c.curve_to(-RV * .05, -RV * .55, RV * .25, -RV * .75, RV * .42, -RV * .9)
        c.line_to(RV * .12, -RV * .96); c.curve_to(-RV * .1, -RV * .75, -RV * .28, -RV * .5, -RV * .26, -RV * .16); c.close_path()
        c.set_source(_lg(0, -RV, 0, 0, [(0, hx('#F4F6F8')), (.6, hx('#B8BFC9')), (1, hx('#8A929E'))])); c.fill()
        c.new_path(); c.move_to(RV * .02, -RV * .22); c.curve_to(RV * .12, -RV * .5, RV * .35, -RV * .68, RV * .55, -RV * .8)
        c.line_to(RV * .45, -RV * .9); c.curve_to(RV * .25, -RV * .72, RV * .05, -RV * .5, -RV * .08, -RV * .24); c.close_path()
        c.set_source_rgb(*hx('#15171B')); c.fill()
        c.restore()
    c.restore()
    c.arc(0, 0, RV, 0, 2 * math.pi); c.set_source_rgb(*hx('#C9CFD7')); c.set_line_width(RV * .07); c.stroke()
    c.arc(0, 0, RV * .2, 0, 2 * math.pi); c.set_source(_lg(-RV * .2, -RV * .2, RV * .2, RV * .2, [(0, (1, 1, 1)), (.5, hx('#B9C0CA')), (1, hx('#6E7682'))]))
    c.fill_preserve(); c.set_source_rgb(*hx('#4A505A')); c.set_line_width(RV * .03); c.stroke()
    c.restore()

def _samping(c, t, warna, roda, sopir, cermin):
    W1, W2, W3, W4 = [hx(v) for v in WARNA.get(warna, WARNA['putih'])]
    lw = 9
    for cx in (RD_D, RD_B):                                             # rumah roda gelap
        c.save(); c.rectangle(cx - 220, 380, 440, 220); c.clip()
        c.arc(cx, RY, 168, 0, 2 * math.pi); c.set_source_rgb(*hx('#0D0E10')); c.fill(); c.restore()
    # bodi
    _isi(c, BODI, _lg(0, 70, 0, 610, [(0, W1), (.35, W2), (.7, W2), (.9, W3), (1, W4)]))
    c.save(); c.new_path(); _p(c, BODI); c.clip()
    _isi(c, [(460, 470), (800, 430), (1100, 400), (1210, 380), (1200, 470), (1090, 540), (470, 560)],
         _lg(0, 380, 0, 560, [(0, W4 + (0,)), (.5, W4 + (.18,)), (1, W4 + (.32,))]))                         # cekungan pintu
    _isi(c, [(150, 300), (700, 290), (1300, 255), (1540, 250), (1540, 272), (1300, 280), (700, 316), (150, 330)],
         _lg(0, 250, 0, 330, [(0, (1, 1, 1, 0)), (.5, (1, 1, 1, .6)), (1, (1, 1, 1, 0))]))                    # kilap bahu
    _garis(c, [(160, 336), (700, 318), (1300, 284), (1540, 274)], 3.5, W4, .5)
    _garis(c, [(60, 405), (160, 395), (300, 392)], 3, W4, .4)
    c.restore()
    c.new_path(); _p(c, BODI); c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # kladding hitam: spatbor, rok, bemper
    for cx in (RD_D, RD_B):
        pts = _ars(cx, RY, 172, 8, -188, 15); dalam = _ars(cx, RY, 150, -188, 8, 15)
        _isi(c, [q + (1,) if i in (0, 14) else q for i, q in enumerate(pts)] + [q + (1,) if i in (0, 14) else q for i, q in enumerate(dalam)],
             _lg(0, 400, 0, 600, [(0, hx('#2C2F35')), (1, KLADING)]), lw * .6)
    _isi(c, [(466, 566, 1), (1072, 560, 1), (1070, 604, 1), (468, 606, 1)], KLADING, lw * .6)
    _isi(c, [(500, 596, 1), (900, 594), (1030, 598, 1), (1000, 616, 1), (520, 616, 1)],
         _lg(0, 594, 0, 616, [(0, (1, 1, 1)), (1, hx('#9AA1AB'))]), 4)                                            # list krom bawah
    _isi(c, [(20, 556, 1), (110, 560, 1), (112, 612, 1), (26, 612, 1)], KLADING, lw * .6)
    _isi(c, [(1440, 566, 1), (1552, 556, 1), (1540, 598, 1), (1440, 604, 1)], KLADING, lw * .6)
    _isi(c, [(1528, 478, 1), (1544, 474, 1), (1540, 540, 1), (1526, 536, 1)], hx('#C3101A'), 3)
    # rel atap
    _isi(c, [(700, 96, 1), (1336, 62, 1), (1352, 72, 1), (708, 108, 1)], HIT, 4)
    for x0 in (730, 1310): _isi(c, [(x0, 96, 1), (x0 + 24, 94, 1), (x0 + 24, 104, 1), (x0, 106, 1)], HIT)
    # kaca + pilar hitam
    _isi(c, [(464, 280, 1), (536, 202), (636, 144), (720, 106, 1), (1130, 94, 1), (1180, 104), (1420, 188, 1), (1404, 214, 1),
             (1200, 250), (820, 272), (464, 294, 1)], HIT)
    if sopir: _sopir(c, sopir, 690, 172, 1.05, t, True, KACA_T)
    _isi(c, KACA_T, _lg(0, 100, 0, 285, [(0, KACA[0] + (.92 if sopir else 1,)), (.6, KACA[1] + (.7 if sopir else 1,)), (1, KACA[2] + (.75 if sopir else 1,))]))
    c.save(); c.new_path(); _p(c, KACA_T); c.clip()
    for x0, w in ((560, 70), (700, 24), (900, 90), (1060, 26), (1250, 60)):
        c.new_path(); c.move_to(x0, 290); c.line_to(x0 + w, 290); c.line_to(x0 + w + 130, 90); c.line_to(x0 + 130, 90); c.close_path()
        c.set_source_rgba(1, 1, 1, .15); c.fill()
    c.restore()
    _isi(c, [(808, 112, 1), (850, 110, 1), (846, 268, 1), (806, 270, 1)], HIT)                                      # pilar B
    _isi(c, [(1122, 100, 1), (1198, 110, 1), (1206, 246, 1), (1136, 254, 1)], HIT)                                  # pilar C
    _garis(c, [(470, 288), (820, 268), (1200, 246), (1404, 210)], 5, HIT)
    _isi(c, [(700, 112, 1), (1140, 96, 1), (1150, 108, 1), (710, 124, 1)], (0, 0, 0, .55))                          # talang hujan
    # garis pintu & gagang
    for pts in ([(458, 292), (450, 420), (466, 562)], [(836, 270), (840, 562)], [(1200, 250), (1210, 330), (1192, 400), (1140, 440)]):
        _garis(c, pts, 4, OUT, .8)
    for x0, y0 in ((728, 320), (1090, 290)):
        _isi(c, [(x0 - 8, y0 + 4, 1), (x0 + 92, y0 + 8, 1), (x0 + 92, y0 + 24, 1), (x0 - 8, y0 + 20, 1)], W4 + (.45,))
        _isi(c, [(x0, y0, 1), (x0 + 84, y0 + 4, 1), (x0 + 92, y0 + 12), (x0 + 84, y0 + 20, 1), (x0, y0 + 16, 1), (x0 - 8, y0 + 8)],
             _lg(0, y0, 0, y0 + 20, [(0, (1, 1, 1)), (1, hx('#AEB5BF'))]), 3.5)
    # spion hitam
    _isi(c, [(470, 286, 1), (500, 278, 1), (504, 296, 1), (472, 300, 1)], HIT, 4)
    _isi(c, [(478, 276), (486, 236), (520, 220), (552, 224), (556, 250), (536, 272), (500, 284)],
         _lg(0, 220, 0, 284, [(0, hx('#4A4F58')), (1, hx('#15171B'))]), 5)
    _garis(c, [(500, 236), (540, 228)], 4, (1, 1, 1), .35)
    # lampu depan, kabut/DRL, lampu belakang
    _isi(c, [(58, 344, 1), (120, 326), (222, 318, 1), (170, 350), (110, 370), (54, 384, 1)],
         _lg(40, 320, 220, 390, [(0, hx('#E9EEF5')), (.5, hx('#8C96A6')), (1, hx('#2A3038'))]), 5)
    _garis(c, [(64, 372), (120, 352), (206, 324)], 4, (1, 1, 1), .95)
    _garis(c, [(66, 380), (130, 362)], 3, hx('#E3161F'), .9)
    _isi(c, [(46, 430, 1), (80, 426, 1), (86, 548, 1), (58, 540, 1)], HIT, 4)
    _garis(c, [(64, 442), (70, 530)], 5, (1, 1, 1), .95)
    _isi(c, [(1386, 270, 1), (1470, 256), (1528, 252, 1), (1546, 282, 1), (1530, 322, 1), (1470, 314), (1420, 292)],
         _lg(1390, 250, 1546, 320, [(0, hx('#FF4A4A')), (.5, hx('#C3101A')), (1, hx('#6E050B'))]), 5)
    _garis(c, [(1420, 276), (1520, 264)], 4, (1, 1, 1), .5)
    for cx in (RD_D, RD_B): _velg_t(c, cx, RY, roda, lw)


def terios(c, x, y, s=1.0, arah=1, roda=0.0, sopir=None, t=0.0, warna='putih', bayang=True):
    c.save(); c.translate(x, y)
    if bayang:
        c.save(); c.scale(1, .12); r = 1100 * s
        c.arc(0, 0, r * .55, 0, 2 * math.pi); c.set_source(_rg(0, 0, r * .55, [(0, (0, 0, 0, .45)), (.7, (0, 0, 0, .25)), (1, (0, 0, 0, 0))])); c.fill()
        c.restore()
    k = 245.0 / 347.0 * s; cermin = arah > 0                      # panjang asli 4,435 m
    c.scale(-k if cermin else k, k); c.translate(-786, -715)
    _tekan(c, lambda: _samping(c, t, warna, roda * (-1 if cermin else 1), sopir, cermin), 425, .85)   # tinggi asli 1,70 m (+rel)
    c.restore()
