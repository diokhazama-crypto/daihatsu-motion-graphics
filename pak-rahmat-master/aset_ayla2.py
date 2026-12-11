"""Daihatsu Ayla 1.2 R ADS kartun HALUS (vektor kode, dijiplak dari foto referensi pengguna, tanpa logo merek).
Dua tampak yang digambar teliti dengan kurva Bezier + gradasi + kilap:
  tampak='samping'  (profil, dimensi asli: panjang 3,66 m, sumbu roda 2,525 m)
  tampak='serong'   (3/4 depan, seperti foto utama)
    from aset_ayla2 import ayla
    ayla(c, x, y, s=1.0, tampak='samping', arah=1, roda=0.0, sopir=None, t=0, warna='merah')
x, y = titik tanah di bawah pusat mobil. s=1 -> 245 px per meter (sama dengan aset_ayla.ayla25).
arah=1: moncong menghadap KANAN layar, arah=-1: ke KIRI. roda = sudut putar velg (radian).
sopir = dict tokoh (who, expr, eyes, ...) yang terlihat lewat kaca."""
import math
import cairo
import aset_dasar as lib
from aset_dasar import hx, OUT

WARNA = dict(merah=('#FF6A5E', '#E3161F', '#B00C14', '#6E050B'), putih=('#FFFFFF', '#EEF0F3', '#C3C8CF', '#858B95'),
             hitam=('#6A707A', '#30343B', '#191B1F', '#0A0B0D'), silver=('#F7F8FA', '#CDD2D9', '#959CA7', '#5E646E'))
HIT = hx('#16171A'); KACA = (hx('#1D2530'), hx('#3A4656'), hx('#56657A'))
KROM = (hx('#FFFFFF'), hx('#B9C0CA'), hx('#6E7682'), hx('#D9DEE5'))


def _p(c, pts, tutup=True):
    """kurva halus (Catmull-Rom -> Bezier). Titik (x, y, 1) = sudut tajam."""
    n = len(pts)
    P = [(q[0], q[1]) for q in pts]; tajam = [len(q) > 2 for q in pts]
    def tg(i):
        if tajam[i] or (not tutup and (i == 0 or i == n - 1)): return (0.0, 0.0)
        a = P[(i - 1) % n]; b = P[(i + 1) % n]; return ((b[0] - a[0]) / 6, (b[1] - a[1]) / 6)
    c.move_to(*P[0])
    for i in range(n if tutup else n - 1):
        j = (i + 1) % n; t1 = tg(i); t2 = tg(j)
        c.curve_to(P[i][0] + t1[0], P[i][1] + t1[1], P[j][0] - t2[0], P[j][1] - t2[1], *P[j])
    if tutup: c.close_path()

def _lg(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *col[:3], col[3] if len(col) > 3 else 1)
    return g

def _rg(x, y, r, stops):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, col in stops: g.add_color_stop_rgba(o, *col[:3], col[3] if len(col) > 3 else 1)
    return g

def _isi(c, pts, src, lw=0, tutup=True, col=OUT):
    c.new_path(); _p(c, pts, tutup)
    if isinstance(src, tuple): c.set_source_rgba(*src[:3], src[3] if len(src) > 3 else 1)
    else: c.set_source(src)
    c.fill_preserve()
    if lw: c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.new_path()

def _garis(c, pts, lw, col, a=1.0, tutup=False):
    c.new_path(); _p(c, pts, tutup); c.set_source_rgba(*col[:3], a); c.set_line_width(lw)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def _teks(c, s, x, y, size, col, cermin, sx=1.0, miring=.25, berat=True):
    c.save(); c.translate(x, y)
    if cermin: c.scale(-1, 1)
    c.scale(sx, 1); c.transform(cairo.Matrix(1, 0, -miring, 1, 0, 0))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if berat else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e = c.text_extents(s)
    c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); c.set_source_rgb(*col); c.show_text(s); c.restore()

def _velg(c, cx, cy, rb, rv, sudut, sx=1.0, lw=8):
    """ban + velg 5 palang ganda (ADS), sx<1 = roda dilihat serong (elips)."""
    c.save(); c.translate(cx, cy); c.scale(sx, 1)
    c.arc(0, 0, rb, 0, 2 * math.pi); c.set_source(_rg(0, 0, rb, [(0, hx('#2C2E33')), (.8, hx('#1B1C20')), (1, hx('#0E0F11'))]))
    c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw / sx if sx < 1 else lw); c.stroke()
    c.arc(0, 0, rb * .9, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(rb * .06); c.stroke()
    c.arc(0, 0, rv, 0, 2 * math.pi); c.set_source(_rg(0, 0, rv, [(0, hx('#3B3F47')), (1, hx('#23262C'))])); c.fill()
    c.save(); c.rotate(sudut)
    for k in range(5):
        c.save(); c.rotate(2 * math.pi * k / 5)
        for sg in (-1, 1):
            c.new_path(); c.move_to(sg * rv * .07, -rv * .2); c.line_to(sg * rv * .30, -rv * .94); c.line_to(sg * rv * .13, -rv * .96)
            c.line_to(sg * rv * .025, -rv * .22); c.close_path()
            c.set_source(_lg(0, -rv, 0, 0, [(0, hx('#F4F6F8')), (.6, hx('#B8BFC9')), (1, hx('#8A929E'))])); c.fill()
        c.restore()
    c.restore()
    c.arc(0, 0, rv, 0, 2 * math.pi); c.set_source_rgb(*hx('#C9CFD7')); c.set_line_width(rv * .07); c.stroke()
    c.arc(0, 0, rv * .22, 0, 2 * math.pi); c.set_source(_lg(-rv * .2, -rv * .2, rv * .2, rv * .2, [(0, KROM[0]), (.5, KROM[1]), (1, KROM[2])]))
    c.fill_preserve(); c.set_source_rgb(*hx('#4A505A')); c.set_line_width(rv * .03); c.stroke()
    c.restore()

def _sopir(c, sopir, hx_, hy, ps, t, flip, klip):
    p = dict(sopir); who = p.pop('who', 'mama'); sk = p.pop('skala', 1.0)
    c.save(); c.new_path(); _p(c, klip); c.clip()
    lib.person(c, hx_, hy + 300 * ps * sk, who, p, s=ps * sk, t=t, flip=flip)
    c.restore()


# =================================================================== TAMPAK SAMPING (dijiplak 3x, moncong di kiri)
def _ars(cx, cy, r, a0, a1, n=9):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]

RD_D, RD_B, RY = 285, 1385, 512
BODI_S = ([(30, 548, 1), (20, 480), (24, 400), (32, 345), (45, 302), (90, 262), (190, 222), (300, 198), (420, 170, 1),
           (540, 100), (650, 48), (720, 30), (850, 19), (1050, 13), (1250, 13), (1392, 17), (1500, 28), (1524, 40, 1), (1518, 58),
           (1530, 92), (1550, 128), (1582, 178), (1603, 222), (1618, 285), (1632, 352), (1645, 420), (1648, 492, 1),
           (1612, 510), (1546, 516, 1)]
          + [q + (1,) if i in (0, 8) else q for i, q in enumerate(_ars(RD_B, RY, 154, 6, -186))]
          + [(1216, 556, 1), (452, 562, 1)]
          + [q + (1,) if i in (0, 8) else q for i, q in enumerate(_ars(RD_D, RY, 154, 6, -186))]
          + [(96, 556), (30, 548, 1)][:1])
KACA_S = [(455, 224, 1), (560, 140), (662, 62), (722, 40, 1), (1240, 33, 1), (1290, 88), (1312, 128, 1), (1268, 192, 1), (900, 206), (455, 224, 1)][:-1]

def _samping(c, s, t, warna, roda, sopir, cermin):
    W1, W2, W3, W4 = [hx(v) for v in WARNA.get(warna, WARNA['merah'])]
    lw = 9
    for cx in (RD_D, RD_B):                                       # rumah roda gelap
        c.save(); c.rectangle(cx - 200, 300, 400, 245); c.clip()
        c.arc(cx, RY, 150, 0, 2 * math.pi); c.set_source_rgb(*hx('#0D0E10')); c.fill(); c.restore()
    # bodi
    _isi(c, BODI_S, _lg(0, 10, 0, 560, [(0, W1), (.30, W2), (.62, W2), (.85, W3), (1, W4)]))
    c.save(); c.new_path(); _p(c, BODI_S); c.clip()
    _isi(c, [(470, 478), (720, 430), (960, 382), (1228, 330), (1300, 360), (1250, 440), (1215, 500), (470, 512)],
         _lg(0, 330, 0, 520, [(0, W4 + (0,)), (.4, W4 + (.28,)), (1, W4 + (.45,))]))                      # cekungan bawah pintu
    _isi(c, [(30, 360), (160, 330), (300, 318), (450, 300), (450, 330), (300, 360), (150, 380), (30, 400)], W4 + (.18,))
    _isi(c, [(180, 262), (700, 238), (1250, 205), (1510, 192), (1515, 212), (1250, 228), (700, 262), (180, 290)],
         _lg(0, 190, 0, 290, [(0, (1, 1, 1, .0)), (.5, (1, 1, 1, .32)), (1, (1, 1, 1, 0))]))               # kilap bahu
    _garis(c, [(200, 292), (700, 268), (1250, 236), (1500, 214)], 3.5, W4, .55)
    _isi(c, [(560, 22), (1380, 14), (1380, 26), (560, 40)], (1, 1, 1, .22))                                 # kilap atap
    c.restore()
    c.new_path(); _p(c, BODI_S); c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # bibir depan & rok samping hitam (ADS)
    _isi(c, [(30, 538, 1), (150, 541, 1), (148, 560, 1), (96, 562), (36, 556, 1)], HIT, lw * .6)
    _isi(c, [(452, 528, 1), (960, 523, 1), (1214, 470, 1), (1218, 556, 1), (452, 563, 1)], _lg(0, 470, 0, 560, [(0, hx('#2A2C31')), (1, hx('#0E0F11'))]), lw * .6)
    _garis(c, [(1002, 532), (1205, 522)], 5, hx('#E3161F'))
    _teks(c, "ADS", 1098, 497, 34, (1, 1, 1), cermin, sx=1.15)
    _isi(c, [(1548, 498, 1), (1640, 488, 1), (1646, 512, 1), (1552, 520, 1)], HIT, lw * .5)
    # kaca jendela
    _isi(c, [(445, 230, 1), (555, 134), (657, 54), (720, 30, 1), (1246, 24, 1), (1300, 86), (1324, 128, 1), (1274, 200, 1), (900, 214)], HIT)
    if sopir: _sopir(c, sopir, 800, 140, .98, t, True, KACA_S)
    _isi(c, KACA_S, _lg(0, 30, 0, 225, [(0, KACA[0] + (.92 if sopir else 1,)), (.6, KACA[1] + (.7 if sopir else 1,)), (1, KACA[2] + (.75 if sopir else 1,))]))
    c.save(); c.new_path(); _p(c, KACA_S); c.clip()
    for x0, w in ((560, 70), (700, 26), (1010, 80), (1150, 24)):
        c.new_path(); c.move_to(x0, 230); c.line_to(x0 + w, 230); c.line_to(x0 + w + 120, 20); c.line_to(x0 + 120, 20); c.close_path()
        c.set_source_rgba(1, 1, 1, .16); c.fill()
    c.restore()
    _isi(c, [(912, 34, 1), (968, 32, 1), (962, 208, 1), (914, 210, 1)], HIT)                                # pilar B
    _garis(c, [(1182, 36), (1182, 196)], 7, HIT)
    _garis(c, [(452, 226), (900, 210), (1270, 196)], 5, HIT)
    # garis pintu, gagang, tutup bensin
    for pts in ([(458, 230), (449, 300), (452, 420), (470, 505)], [(924, 214), (920, 505)],
                [(1312, 132), (1336, 196), (1302, 300), (1255, 372), (1236, 440)], [(470, 506), (1215, 496)]):
        _garis(c, pts, 4, OUT, .85)
    for x0, y0 in ((790, 262), (1192, 232)):
        _isi(c, [(x0 - 8, y0 + 4, 1), (x0 + 96, y0 + 4, 1), (x0 + 96, y0 + 22, 1), (x0 - 8, y0 + 22, 1)], W4 + (.5,))
        _isi(c, [(x0, y0, 1), (x0 + 92, y0, 1), (x0 + 100, y0 + 8), (x0 + 92, y0 + 16, 1), (x0, y0 + 16, 1), (x0 - 8, y0 + 8)],
             _lg(0, y0, 0, y0 + 16, [(0, W1), (1, W3)]), 3.5)
    c.arc(1440, 266, 42, 0, 2 * math.pi); c.set_source_rgba(*OUT, .7); c.set_line_width(3.5); c.stroke()
    # spion
    _isi(c, [(468, 212, 1), (503, 206, 1), (506, 226, 1), (470, 228, 1)], HIT, 4)
    _isi(c, [(480, 206), (492, 166), (530, 150), (575, 154), (590, 172), (582, 196), (530, 210)],
         _lg(0, 150, 0, 210, [(0, W1), (.5, W2), (1, W3)]), 5)
    _garis(c, [(500, 170), (560, 160)], 4, (1, 1, 1), .5)
    # lampu depan, DRL, lampu belakang
    _isi(c, [(42, 302, 1), (110, 270), (205, 254, 1), (165, 300), (120, 330), (58, 348, 1)],
         _lg(40, 260, 200, 340, [(0, hx('#E9EEF5')), (.5, hx('#8C96A6')), (1, hx('#2A3038'))]), 5)
    _garis(c, [(62, 318), (120, 296), (190, 262)], 4, (1, 1, 1), .95)
    _isi(c, [(48, 386, 1), (78, 380, 1), (84, 468, 1), (58, 460, 1)], HIT, 4)
    _garis(c, [(64, 396), (70, 452)], 5, (1, 1, 1), .95)
    _isi(c, [(1478, 214, 1), (1560, 190), (1598, 198, 1), (1617, 290, 1), (1578, 282), (1520, 244)],
         _lg(1480, 190, 1610, 290, [(0, hx('#FF4A4A')), (.5, hx('#C3101A')), (1, hx('#6E050B'))]), 5)
    _garis(c, [(1520, 220), (1590, 206)], 4, (1, 1, 1), .55)
    _garis(c, [(1612, 330), (1626, 450)], 6, hx('#7A0A10'))
    # roda
    for cx in (RD_D, RD_B): _velg(c, cx, RY, 128, 90, roda, 1.0, lw)


# =================================================================== TAMPAK SERONG 3/4 DEPAN (dijiplak 2x, moncong ke kiri)
BODI_Q = [(552, 44, 1), (700, 28), (850, 18), (1000, 14), (1150, 20), (1300, 54), (1356, 74, 1), (1366, 106, 1), (1352, 126),
          (1395, 172), (1440, 250), (1456, 330), (1461, 430), (1459, 515, 1), (1432, 462), (1386, 440), (1332, 460), (1302, 512),
          (1292, 600, 1), (1294, 626, 1), (1010, 692, 1), (1005, 640), (995, 560), (960, 502), (905, 480), (850, 500), (815, 550),
          (800, 620), (798, 712, 1), (580, 752), (300, 740), (100, 726), (40, 708, 1), (20, 690, 1), (24, 560), (36, 488), (60, 428),
          (86, 352, 1), (150, 305), (250, 265), (332, 240, 1), (360, 232, 1), (450, 140)]
KACA_Q = [(366, 236, 1), (552, 50, 1), (990, 32, 1), (968, 120), (900, 232, 1), (640, 242)]

def _serong(c, s, t, warna, roda, sopir, cermin):
    W1, W2, W3, W4 = [hx(v) for v in WARNA.get(warna, WARNA['merah'])]
    lw = 8
    # roda jauh / tersembunyi + rumah roda
    for cx, cy, rx, ry in ((1395, 575, 74, 122), (915, 660, 108, 135)):
        c.save(); c.translate(cx, cy); c.scale(rx / ry, 1); c.arc(0, -ry * .12, ry * 1.32, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*hx('#0D0E10')); c.fill()
    _velg(c, 182, 712, 84, 58, roda, .9, lw)
    # bodi
    _isi(c, BODI_Q, _lg(0, 20, 0, 760, [(0, W1), (.3, W2), (.65, W2), (.88, W3), (1, W4)]))
    c.save(); c.new_path(); _p(c, BODI_Q); c.clip()
    _isi(c, [(1000, 250), (1350, 220), (1460, 260), (1460, 300), (1000, 300)], (1, 1, 1, .16))                 # kilap bahu samping
    _isi(c, [(1010, 470), (1240, 420), (1300, 450), (1290, 600), (1010, 660)], _lg(0, 420, 0, 660, [(0, W4 + (.0,)), (1, W4 + (.45,))]))
    _isi(c, [(160, 300), (330, 245), (640, 245), (900, 236), (850, 300), (600, 372), (330, 360)],
         _rg(470, 285, 380, [(0, (1, 1, 1, .42)), (.6, (1, 1, 1, .12)), (1, (1, 1, 1, 0))]))                   # kilap kap
    _garis(c, [(300, 252), (220, 300), (175, 330)], 3, W4, .45); _garis(c, [(560, 246), (560, 330)], 3, W4, .3)
    _isi(c, [(860, 300), (990, 255), (1005, 400), (900, 470), (840, 410)], W4 + (.22,))                         # sisi spatbor
    _isi(c, [(560, 30), (1000, 16), (1000, 28), (560, 42)], (1, 1, 1, .25))
    _isi(c, [(20, 520), (130, 560), (190, 640), (300, 700), (40, 700)], W4 + (.25,))                             # bayang bemper
    _isi(c, [(560, 560), (700, 500), (760, 600), (790, 700), (560, 700)], W4 + (.25,))
    c.restore()
    c.new_path(); _p(c, BODI_Q); c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for pts in ([(166, 442), (120, 480), (96, 520)], [(150, 690), (100, 650), (86, 642)], [(614, 442), (660, 470), (706, 490)],
                [(548, 700), (640, 660), (718, 612)], [(30, 490), (60, 560), (40, 700)]):
        _garis(c, pts, 4, OUT, .8)
    _isi(c, [(180, 470), (230, 520), (150, 600), (110, 540)], (1, 1, 1, .18))
    _isi(c, [(600, 470), (690, 500), (650, 560), (580, 520)], (1, 1, 1, .18))
    # bibir bawah hitam
    _isi(c, [(42, 708, 1), (300, 742), (580, 754), (798, 716, 1), (806, 736, 1), (580, 776), (300, 762), (60, 730, 1)], HIT, lw * .6)
    # gril bawah + plat
    _isi(c, [(128, 462, 1), (345, 470), (570, 476, 1), (556, 560), (520, 650), (470, 700, 1), (230, 694, 1), (176, 640), (146, 560)], _lg(0, 470, 0, 700, [(0, hx('#2A2C31')), (1, hx('#0E0F11'))]), lw * .5)
    c.save(); c.new_path(); _p(c, [(128, 462, 1), (345, 470), (570, 476, 1), (556, 560), (520, 650), (470, 700, 1), (230, 694, 1), (176, 640), (146, 560)]); c.clip()
    for k in range(10):
        for j in range(12):
            x0 = 130 + j * 38 + (k % 2) * 19; y0 = 482 + k * 22
            _isi(c, [(x0, y0), (x0 + 14, y0 - 7), (x0 + 28, y0), (x0 + 28, y0 + 12), (x0 + 14, y0 + 19), (x0, y0 + 12)], hx('#34373E'))
    c.restore()
    _isi(c, [(242, 530, 1), (480, 534, 1), (478, 630, 1), (240, 626, 1)], _lg(0, 528, 0, 634, [(0, hx('#1E2024')), (1, hx('#0C0D0F'))]), 3, col=hx('#6E7682'))
    _teks(c, "ALL NEW", 330, 550, 18, (1, 1, 1), cermin, miring=.3)
    _teks(c, "AYLA", 360, 580, 46, (1, 1, 1), cermin, sx=1.2, miring=.3)
    _teks(c, "1.2 R ADS", 360, 614, 22, hx('#FF4A4A'), cermin, miring=.3)
    # gril atas + bilah krom + emblem polos
    _isi(c, [(160, 366, 1), (330, 376), (600, 384, 1), (596, 420), (566, 446, 1), (330, 462), (150, 444, 1), (150, 410)], HIT, lw * .4)
    _garis(c, [(180, 432), (330, 432), (604, 418)], 9, hx('#DCE1E8'))
    c.save(); c.translate(352, 438); c.scale(1, .72); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
    c.set_source(_lg(320, 410, 390, 470, [(0, KROM[0]), (.5, KROM[1]), (1, KROM[2])])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    c.save(); c.translate(352, 438); c.scale(1, .72); c.arc(0, 0, 32, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*HIT); c.fill()
    # lampu depan
    for pts in ([(84, 340, 1), (140, 316), (176, 368), (170, 420, 1), (118, 430), (86, 392)],
                [(590, 386, 1), (700, 350), (846, 304, 1), (800, 404), (700, 442), (614, 442, 1), (584, 412)]):
        x0 = min(q[0] for q in pts); x1 = max(q[0] for q in pts)
        _isi(c, pts, _lg(x0, 300, x1, 440, [(0, hx('#F2F5FA')), (.45, hx('#8D97A7')), (1, hx('#262B33'))]), 5)
    for cx, cy, r in ((126, 376, 19), (748, 372, 24)):
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source(_rg(cx - 6, cy - 6, r, [(0, (1, 1, 1)), (.5, hx('#9FB4D8')), (1, hx('#28303C'))])); c.fill()
    _isi(c, [(640, 392), (676, 380), (680, 396), (646, 404)], hx('#FFA21A'))
    _garis(c, [(612, 420), (700, 410), (800, 380), (836, 318)], 5, (1, 1, 1), .95)
    _garis(c, [(100, 412), (150, 430)], 5, (1, 1, 1), .9)
    # lubang samping + DRL vertikal
    for pts, led in (([(30, 490, 1), (96, 520, 1), (86, 642, 1), (38, 646, 1)], [(50, 528), (56, 612)]),
                     ([(706, 490, 1), (780, 478, 1), (796, 666, 1), (718, 612, 1)], [(752, 500), (762, 612)])):
        _isi(c, pts, HIT, lw * .6); _garis(c, led, 9, (1, 1, 1), .95)
    # kaca depan + sopir
    _isi(c, [(356, 240, 1), (548, 42, 1), (996, 24, 1), (972, 124), (904, 240, 1), (640, 250)], HIT)
    if sopir: _sopir(c, dict(sopir, tq=sopir.get('tq', .9)), 560, 120, 1.05, t, False, KACA_Q)
    _isi(c, KACA_Q, _lg(0, 40, 0, 240, [(0, KACA[0] + (.9 if sopir else 1,)), (.6, KACA[1] + (.62 if sopir else 1,)), (1, KACA[2] + (.7 if sopir else 1,))]))
    c.save(); c.new_path(); _p(c, KACA_Q); c.clip()
    for x0, w in ((420, 120), (600, 40), (820, 70)):
        c.new_path(); c.move_to(x0, 245); c.line_to(x0 + w, 245); c.line_to(x0 + w + 190, 20); c.line_to(x0 + 190, 20); c.close_path()
        c.set_source_rgba(1, 1, 1, .14); c.fill()
    c.restore()
    _isi(c, [(360, 236, 1), (902, 232, 1), (896, 250, 1), (380, 254, 1)], HIT)                                  # kisi wiper
    _garis(c, [(420, 240), (600, 222)], 5, hx('#2E3238')); _garis(c, [(640, 238), (830, 220)], 5, hx('#2E3238'))
    # jendela samping
    _isi(c, [(990, 34, 1), (1312, 56, 1), (1348, 222, 1), (986, 260, 1), (974, 236, 1)], HIT)
    _isi(c, [(1004, 50, 1), (1146, 44, 1), (1170, 228, 1), (1000, 252, 1), (982, 236, 1)], _lg(0, 40, 0, 250, [(0, KACA[0]), (.6, KACA[1]), (1, KACA[2])]))
    _isi(c, [(1182, 46, 1), (1300, 64, 1), (1334, 216, 1), (1188, 230, 1)], _lg(0, 40, 0, 250, [(0, KACA[0]), (.6, KACA[1]), (1, KACA[2])]))
    for x0 in (1040, 1210): _isi(c, [(x0, 240, 1), (x0 + 40, 240, 1), (x0 + 80, 50, 1), (x0 + 40, 50, 1)], (1, 1, 1, .14))
    # garis pintu, gagang, rok ADS
    for pts in ([(986, 258), (1004, 400), (1010, 646)], [(1180, 236), (1234, 450), (1250, 606)], [(1342, 222), (1344, 330), (1312, 440)]):
        _garis(c, pts, 3.5, OUT, .85)
    for x0, y0, w in ((1168, 316, 56), (1326, 282, 44)):
        _isi(c, [(x0, y0, 1), (x0 + w, y0 - 4, 1), (x0 + w + 4, y0 + 6), (x0 + w, y0 + 14, 1), (x0, y0 + 16, 1)], _lg(0, y0, 0, y0 + 16, [(0, W1), (1, W3)]), 3)
    _isi(c, [(1010, 652, 1), (1240, 606, 1), (1346, 538, 1), (1296, 626, 1), (1010, 694, 1)], _lg(0, 540, 0, 690, [(0, hx('#2A2C31')), (1, hx('#0E0F11'))]), lw * .6)
    _teks(c, "ADS", 1296, 578, 30, (1, 1, 1), cermin, sx=1.05)
    # spion
    _isi(c, [(1000, 244, 1), (1032, 238, 1), (1032, 262, 1), (1000, 264, 1)], HIT, 3)
    _isi(c, [(1020, 182), (1080, 172), (1150, 190), (1166, 214), (1150, 236), (1060, 246), (1024, 238)], _lg(0, 172, 0, 246, [(0, W1), (.5, W2), (1, W3)]), 5)
    _isi(c, [(280, 200), (322, 184), (362, 184), (364, 212), (302, 246), (278, 234)], _lg(0, 184, 0, 246, [(0, W1), (1, W3)]), 5)
    # roda dekat
    _velg(c, 1395, 575, 116, 82, roda, .62, lw)
    _velg(c, 915, 662, 130, 94, roda, .78, lw)


# =================================================================== PEMANGGIL
def ayla(c, x, y, s=1.0, tampak='samping', arah=1, roda=0.0, sopir=None, t=0.0, warna='merah', bayang=True):
    c.save(); c.translate(x, y)
    if bayang:
        c.save(); c.scale(1, .12); r = 900 * s
        c.arc(0, 0, r * .55, 0, 2 * math.pi); c.set_source(_rg(0, 0, r * .55, [(0, (0, 0, 0, .45)), (.7, (0, 0, 0, .25)), (1, (0, 0, 0, 0))])); c.fill()
        c.restore()
    if tampak == 'samping':
        k = .551 * s; cermin = arah > 0
        c.scale(-k if cermin else k, k); c.translate(-834, -640)
        _samping(c, s, t, warna, roda * (-1 if cermin else 1), sopir, cermin)
    else:
        k = .448 * s; cermin = arah > 0
        c.scale(-k if cermin else k, k); c.translate(-740, -770)
        _serong(c, s, t, warna, roda * (-1 if cermin else 1), sopir, cermin)
    c.restore()


def _tekan(c, gambar, yb, f):
    """gambar() dua kali: bagian bawah (y > yb) apa adanya, bagian atas dipendekkan f (roda tetap bulat).
    Dipakai Terios/Gran Max supaya TINGGI sesuai dimensi asli (jiplakan foto terlalu tinggi)."""
    if f >= .999: gambar(); return
    c.save(); c.rectangle(-9999, yb - 1, 20000, 19999); c.clip(); gambar(); c.restore()
    c.save(); c.translate(0, yb); c.scale(1, f); c.translate(0, -yb)
    c.rectangle(-9999, -19999, 20000, 19999 + yb); c.clip(); gambar(); c.restore()
